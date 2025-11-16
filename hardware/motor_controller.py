"""
Motor Controller - UART komunikace s Arduinem/STM32
"""
import json
import time
import serial
import logging
from typing import Dict, Optional, Any

logger = logging.getLogger(__name__)


class MotorController:
    """
    Ovládání serv a motorů přes sériovou linku
    """

    def __init__(self, port: str = '/dev/ttyACM0', baudrate: int = 115200, enabled: bool = True):
        """
        Args:
            port: Sériový port (na Raspberry /dev/ttyACM0 nebo /dev/ttyUSB0)
            baudrate: Rychlost komunikace
            enabled: False = simulační režim (pro testování bez HW)
        """
        self.port = port
        self.baudrate = baudrate
        self.enabled = enabled
        self.serial = None

        if self.enabled:
            try:
                self.serial = serial.Serial(port, baudrate, timeout=1)
                time.sleep(2)  # Počkej na inicializaci Arduina
                logger.info(f"✓ Připojeno k {port} @ {baudrate} baud")
            except serial.SerialException as e:
                logger.error(f"✗ Nelze otevřít {port}: {e}")
                logger.warning("Přepínám do simulačního režimu")
                self.enabled = False
        else:
            logger.info("⚠ Simulační režim - bez fyzického HW")

    def send_command(self, command_type: str, params: Dict[str, Any]) -> Optional[Dict]:
        """
        Pošle příkaz na Arduino

        Args:
            command_type: Typ příkazu (WAVE_HAND, MOVE_SERVO, ...)
            params: Parametry příkazu

        Returns:
            Response z Arduina nebo None při chybě
        """
        if not self.enabled:
            logger.debug(f"[SIM] {command_type}: {params}")
            return {"cmd": command_type, "status": "simulated", "timestamp": time.time()}

        try:
            # Sestavíme JSON zprávu
            message = {
                "cmd": command_type,
                "params": params,
                "timestamp": time.time()
            }

            # Odešleme
            json_str = json.dumps(message) + '\n'
            self.serial.write(json_str.encode())
            logger.debug(f"→ {json_str.strip()}")

            # Počkáme na odpověď
            response_line = self.serial.readline().decode().strip()

            if not response_line:
                logger.warning("Arduino neodpovědělo")
                return None

            response = json.loads(response_line)
            logger.debug(f"← {response}")

            return response

        except json.JSONDecodeError as e:
            logger.error(f"Neplatná JSON odpověď: {e}")
            return None
        except Exception as e:
            logger.error(f"Chyba komunikace: {e}")
            return None

    def move_servo(self, servo_id: int, angle: int, speed: int = 100) -> Optional[Dict]:
        """
        Pohyb konkrétního serva

        Args:
            servo_id: ID serva (0-5)
            angle: Úhel v stupních (0-180)
            speed: Rychlost pohybu (0-100)
        """
        return self.send_command("MOVE_SERVO", {
            "id": servo_id,
            "angle": angle,
            "speed": speed
        })

    def wave_hand(self, repetitions: int = 3, speed: str = "normal") -> Optional[Dict]:
        """Zamává rukou"""
        return self.send_command("WAVE_HAND", {
            "repetitions": repetitions,
            "speed": speed
        })

    def nod_head(self, repetitions: int = 2, direction: str = "yes") -> Optional[Dict]:
        """
        Přikývne nebo zakroutí hlavou

        Args:
            direction: "yes" (nahoru/dolů) nebo "no" (vlevo/vpravo)
        """
        return self.send_command("NOD_HEAD", {
            "repetitions": repetitions,
            "direction": direction
        })

    def blink_eyes(self, repetitions: int = 3) -> Optional[Dict]:
        """Blikne očima (pokud má LEDs)"""
        return self.send_command("BLINK_EYES", {
            "repetitions": repetitions
        })

    def dance(self, duration: int = 5) -> Optional[Dict]:
        """Zatančí (kombinace pohybů)"""
        return self.send_command("DANCE", {
            "duration": duration
        })

    def reset_position(self) -> Optional[Dict]:
        """Vrátí všechna serva do výchozí pozice"""
        return self.send_command("RESET_POSITION", {})

    def emergency_stop(self) -> Optional[Dict]:
        """Nouzové zastavení všech pohybů"""
        return self.send_command("EMERGENCY_STOP", {})

    def get_status(self) -> Optional[Dict]:
        """Získá stav Arduina (teplota, pozice serv, ...)"""
        return self.send_command("GET_STATUS", {})

    def close(self):
        """Zavře spojení"""
        if self.serial and self.serial.is_open:
            self.serial.close()
            logger.info("Spojení ukončeno")
