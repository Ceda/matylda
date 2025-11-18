"""
FastAPI server pro ovládání Matyldy přes WiFi
"""
import asyncio
import json
import logging
from typing import List, Optional
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path

logger = logging.getLogger(__name__)


# Modely pro API
class Command(BaseModel):
    type: str
    params: dict


class VoiceCommand(BaseModel):
    text: str


class ServoControl(BaseModel):
    servo_id: int
    angle: int
    speed: int = 100


# Globální reference (nastaví se při startu)
motor_controller = None
action_executor = None
llm_engine = None
tts_engine = None


app = FastAPI(
    title="Matylda API",
    description="Rozhraní pro ovládání robotky Matyldy",
    version="1.0.0"
)

# CORS pro local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# WebSocket manažer
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
        logger.info(f"Nový klient připojen. Celkem: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
        logger.info(f"Klient odpojen. Celkem: {len(self.active_connections)}")

    async def broadcast(self, message: dict):
        """Pošle zprávu všem připojeným klientům"""
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception as e:
                logger.error(f"Chyba při odesílání: {e}")


manager = ConnectionManager()


# REST endpoints
@app.get("/")
async def root():
    return {"message": "Matylda API", "version": "1.0.0", "status": "online"}


@app.get("/api/status")
async def get_status():
    """Stav Matyldy"""
    hw_status = motor_controller.get_status() if motor_controller else None

    return {
        "online": True,
        "hardware_enabled": motor_controller.enabled if motor_controller else False,
        "hardware_status": hw_status,
        "connected_clients": len(manager.active_connections)
    }


@app.post("/api/command")
async def send_command(cmd: Command):
    """
    Přímý příkaz pro hardware

    Example:
        POST /api/command
        {
            "type": "WAVE_HAND",
            "params": {"repetitions": 3, "speed": "normal"}
        }
    """
    if not motor_controller:
        return JSONResponse(
            status_code=503,
            content={"error": "Motor controller není inicializován"}
        )

    result = motor_controller.send_command(cmd.type, cmd.params)

    # Notifikuj všechny klienty
    await manager.broadcast({
        "type": "command_executed",
        "command": cmd.type,
        "result": result
    })

    return result or {"status": "error"}


@app.post("/api/servo")
async def control_servo(control: ServoControl):
    """
    Ovládání konkrétního serva

    Example:
        POST /api/servo
        {
            "servo_id": 0,
            "angle": 90,
            "speed": 100
        }
    """
    if not motor_controller:
        return JSONResponse(
            status_code=503,
            content={"error": "Motor controller není inicializován"}
        )

    result = motor_controller.move_servo(
        control.servo_id,
        control.angle,
        control.speed
    )

    return result or {"status": "error"}


@app.post("/api/voice")
async def process_voice(cmd: VoiceCommand):
    """
    Zpracuj hlasový příkaz (text)

    Example:
        POST /api/voice
        {
            "text": "Zamávej rukou"
        }
    """
    if not llm_engine:
        return JSONResponse(
            status_code=503,
            content={"error": "LLM engine není inicializován"}
        )

    try:
        # LLM zpracování
        response = llm_engine.chat(cmd.text)

        if not response:
            return {"error": "LLM neodpovědělo"}

        reply_text = response.get("reply", "")
        actions = response.get("actions", [])

        # Vykonej akce
        if actions and action_executor:
            action_executor.execute(actions)

        # TTS odpověď
        if tts_engine and reply_text:
            tts_engine.speak(reply_text)

        # Notifikuj klienty
        await manager.broadcast({
            "type": "voice_response",
            "user_text": cmd.text,
            "reply": reply_text,
            "actions": actions
        })

        return {
            "user_text": cmd.text,
            "reply": reply_text,
            "actions": actions
        }

    except Exception as e:
        logger.error(f"Chyba při zpracování: {e}")
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )


@app.post("/api/emergency-stop")
async def emergency_stop():
    """Nouzové zastavení všech motorů"""
    if motor_controller:
        result = motor_controller.emergency_stop()
        await manager.broadcast({
            "type": "emergency_stop",
            "result": result
        })
        return result
    return {"status": "no_hardware"}


@app.post("/api/reset")
async def reset_position():
    """Resetuj do výchozí pozice"""
    if motor_controller:
        result = motor_controller.reset_position()
        return result
    return {"status": "no_hardware"}


# WebSocket endpoint
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)

    try:
        while True:
            data = await websocket.receive_json()

            msg_type = data.get("type")

            if msg_type == "voice_command":
                # Zpracuj hlasový příkaz
                text = data.get("text", "")
                response = llm_engine.chat(text) if llm_engine else None

                if response:
                    reply = response.get("reply", "")
                    actions = response.get("actions", [])

                    if actions and action_executor:
                        action_executor.execute(actions)

                    if tts_engine and reply:
                        tts_engine.speak(reply)

                    await websocket.send_json({
                        "type": "voice_response",
                        "reply": reply,
                        "actions": actions,
                        "timestamp": data.get("timestamp")
                    })

            elif msg_type == "manual_control":
                # Přímé ovládání
                cmd = data.get("command")
                params = data.get("params", {})

                if motor_controller:
                    result = motor_controller.send_command(cmd, params)
                    await websocket.send_json({
                        "type": "command_result",
                        "command": cmd,
                        "result": result
                    })

            elif msg_type == "ping":
                # Heartbeat
                await websocket.send_json({
                    "type": "pong",
                    "timestamp": data.get("timestamp")
                })

    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        manager.disconnect(websocket)


def init_app(motor_ctrl, action_exec, llm, tts):
    """
    Inicializuj FastAPI s referencemi na enginy
    """
    global motor_controller, action_executor, llm_engine, tts_engine
    motor_controller = motor_ctrl
    action_executor = action_exec
    llm_engine = llm
    tts_engine = tts

    # Připoj PWA static files
    pwa_path = Path(__file__).parent.parent / "pwa"
    if pwa_path.exists():
        app.mount("/app", StaticFiles(directory=str(pwa_path), html=True), name="pwa")
        logger.info(f"PWA mounted at /app from {pwa_path}")

    return app
