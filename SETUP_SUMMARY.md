# 📋 Setup Summary - Co jsme vytvořili

## ✅ Nová struktura projektu

```
matylda/
│
├── 🧠 AI Moduly (existující)
│   ├── stt_module.py          # Speech-to-Text
│   ├── llm_module.py           # LLM (GPT/Ollama)
│   ├── tts_module.py           # Text-to-Speech
│   └── config.py               # ✨ Rozšířeno o HW config
│
├── 💪 Hardware (NOVÉ!)
│   ├── hardware/
│   │   ├── __init__.py
│   │   ├── motor_controller.py    # UART komunikace s Arduinem
│   │   └── actions.py              # Převod akcí na pohyby
│   │
│   └── arduino/
│       └── matylda_controller/
│           └── matylda_controller.ino  # Arduino firmware
│
├── 🌐 API Server (NOVÉ!)
│   ├── api/
│   │   ├── __init__.py
│   │   └── server.py           # FastAPI + WebSocket
│   │
│   └── pwa/                    # Progressive Web App
│       ├── index.html          # UI
│       ├── app.js              # JavaScript logic
│       ├── manifest.json       # PWA manifest
│       └── sw.js               # Service Worker
│
├── 🚀 Main programy
│   ├── main.py                 # Původní verze (jen software)
│   ├── main_with_hardware.py   # ✨ NOVÁ verze s HW
│   └── test_hardware.py        # ✨ Rychlý test HW
│
├── 📚 Dokumentace (NOVÉ!)
│   ├── docs/
│   │   ├── HARDWARE_SETUP.md       # Detailní setup
│   │   ├── HARDWARE_QUICKSTART.md  # 15min quickstart
│   │   └── API_REFERENCE.md        # API dokumentace
│   │
│   └── README_HARDWARE.md      # Hlavní HW README
│
└── ⚙️ Config
    ├── requirements.txt        # ✨ Přidáno: pyserial, fastapi, uvicorn
    └── .env.example            # ✨ Nový: HW konfigurace
```

---

## 🎯 Klíčové komponenty

### 1. Hardware Controller (`hardware/motor_controller.py`)

**Zodpovědnosti:**
- UART komunikace s Arduinem (115200 baud)
- Odesílání JSON příkazů
- Příjem potvrzení
- Simulační režim (bez HW)

**Hlavní metody:**
```python
motor = MotorController(port='/dev/ttyACM0', enabled=True)
motor.wave_hand(repetitions=3)
motor.nod_head(direction='yes')
motor.move_servo(servo_id=0, angle=90)
motor.get_status()
motor.emergency_stop()
```

### 2. Action Executor (`hardware/actions.py`)

**Zodpovědnosti:**
- Převod abstraktních akcí (z LLM) na fyzické pohyby
- Mapování: `"wave"` → `motor.wave_hand()`

**Podporované akce:**
- `wave` - Zamávání
- `nodYes` - Přikývnutí
- `nodNo` - Zakroucení hlavou
- `blink` - Bliknutí očima
- `think` - Gesto přemýšlení
- `happy` - Šťastný
- `sad` - Smutný
- `dance` - Tanec

### 3. Arduino Firmware (`arduino/matylda_controller/matylda_controller.ino`)

**Zodpovědnosti:**
- Přijímání JSON příkazů přes UART
- Ovládání 6x serv
- Plynulé pohyby (`smoothMove`)
- Odesílání statusu

**Podporované příkazy:**
- `MOVE_SERVO` - Pohyb konkrétního serva
- `WAVE_HAND` - Zamávání
- `NOD_HEAD` - Přikývnutí/zakroucení
- `BLINK_EYES` - Bliknutí
- `DANCE` - Tanec
- `RESET_POSITION` - Reset do home
- `EMERGENCY_STOP` - Nouzové stop
- `GET_STATUS` - Status + pozice serv

### 4. API Server (`api/server.py`)

**Zodpovědnosti:**
- REST API pro ovládání
- WebSocket pro real-time komunikaci
- Propojení LLM + Hardware
- Serving PWA aplikace

**Endpointy:**
- `GET /` - Health check
- `GET /api/status` - Stav Matyldy
- `POST /api/command` - Hardware příkaz
- `POST /api/servo` - Ovládání serva
- `POST /api/voice` - Textový příkaz (jako hlas)
- `POST /api/emergency-stop` - Nouzové stop
- `WS /ws` - WebSocket

### 5. PWA Aplikace (`pwa/`)

**Features:**
- 📱 Instalovatelná na telefon/tablet
- ⚡ Rychlé příkazy (tlačítka)
- 💬 Textový vstup (hlasové příkazy)
- 🎛️ Slidery pro každé servo
- 📊 Real-time status (WebSocket)
- 🛑 Emergency stop tlačítko
- 🌐 Offline capable (Service Worker)

---

## 🔌 Komunikační Flow

### Hlasové ovládání

```
Uživatel mluví
      ↓
[STT] Rozpoznání řeči → text
      ↓
[LLM] Pochopení záměru → {"reply": "...", "actions": ["wave"]}
      ↓
[ActionExecutor] Převod na pohyb
      ↓
[MotorController] JSON přes UART → Arduino
      ↓
[Arduino] Vykoná pohyb serv
      ↓
[TTS] Mluví odpověď
```

### PWA Ovládání

```
Telefon (PWA)
      ↓
WebSocket → Raspberry Pi API
      ↓
[API Server] Zpracuje příkaz
      ↓
[MotorController] → Arduino
      ↓
Arduino vykoná
      ↓
WebSocket ← Potvrzení
      ↓
PWA zobrazí výsledek
```

---

## 📝 Konfigurace

### `.env` soubor

```bash
# LLM
LLM_ENGINE=openai
OPENAI_API_KEY=sk-...

# STT/TTS
STT_ENGINE=vosk
TTS_ENGINE=openai

# Hardware ✨ NOVÉ
HARDWARE_ENABLED=true              # false = simulace
SERIAL_PORT=/dev/ttyACM0           # Arduino port
SERIAL_BAUDRATE=115200

# API Server ✨ NOVÉ
API_ENABLED=true
API_HOST=0.0.0.0                   # 0.0.0.0 = přístup ze sítě
API_PORT=8000
```

---

## 🚀 Spuštění

### Varianta 1: Lokální s hlasem

```bash
python3 main_with_hardware.py
# Vyber režim 1, 2, nebo 3
```

### Varianta 2: API Server (PWA)

```bash
python3 main_with_hardware.py
# Vyber režim 4

# PWA na: http://<raspberry-ip>:8000/app/
```

### Varianta 3: Pouze HW test

```bash
python3 test_hardware.py
# Automatické testy + interaktivní režim
```

---

## 🧪 Testování

### Test bez hardware

```bash
# V .env
HARDWARE_ENABLED=false

# Spusť cokoli - bude simulovat
python3 test_hardware.py
```

### Test s hardware

```bash
# V .env
HARDWARE_ENABLED=true

# Spusť test
python3 test_hardware.py

# Mělo by:
# ✓ Připojit se k Arduinu
# ✓ Pohybovat servy
# ✓ Vykonat akce (wave, nod, ...)
# ✓ Resetovat pozici
```

### Test PWA

```bash
# Spusť server
python3 main_with_hardware.py  # Režim 4

# V browseru
http://localhost:8000/app/

# Mělo by:
# ✓ Zobrazit UI
# ✓ WebSocket připojení (status: Online)
# ✓ Tlačítka fungují
# ✓ Slidery pohybují servy
```

---

## 📦 Nové dependencies

Přidáno do `requirements.txt`:

```
# Hardware
pyserial==3.5

# API Server
fastapi==0.111.0
uvicorn==0.30.1
websockets==12.0
```

Instalace:
```bash
pip install -r requirements.txt
```

---

## 🔧 Arduino Setup

### Potřebné knihovny

1. **ArduinoJson** (verze 6.x)
   - Tools → Manage Libraries → Hledej "ArduinoJson"

2. **Servo** (built-in)
   - Už součástí Arduino IDE

### Upload firmwaru

1. Otevři `arduino/matylda_controller/matylda_controller.ino`
2. Vyber board (Uno/Mega/STM32)
3. Vyber port (COM3/ttyACM0)
4. Upload (Ctrl+U)

### Ověření

Po uploadu by měla LED na Arduinu bliknout = ready.

---

## 🎮 Ovládání

### Hlasové příkazy (příklady)

```
"Zamávej rukou"
"Přikývni"
"Zakrouť hlavou"
"Zatanči"
"Ukaž že jsi šťastná"
"Vypadáš smutně?"
"Mrkni na mě"
```

### REST API (příklady)

```bash
# Zamávej
curl -X POST http://localhost:8000/api/command \
  -H "Content-Type: application/json" \
  -d '{"type":"WAVE_HAND","params":{"repetitions":3}}'

# Pohni servem
curl -X POST http://localhost:8000/api/servo \
  -H "Content-Type: application/json" \
  -d '{"servo_id":0,"angle":120,"speed":100}'

# Hlasový příkaz
curl -X POST http://localhost:8000/api/voice \
  -H "Content-Type: application/json" \
  -d '{"text":"Zatanči"}'
```

---

## 🛠️ Troubleshooting rychlá pomoc

| Problém | Řešení |
|---------|--------|
| Arduino se nepřipojí | `ls /dev/tty*` a nastav správný port |
| Permission denied | `sudo usermod -a -G dialout $USER` + restart |
| Serva se nehýbou | Zkontroluj externí napájení 6V |
| PWA nefunguje | `hostname -I` pro IP, povolit port 8000 |
| Import error | `pip install -r requirements.txt` |

---

## 📚 Dokumentace

Kompletní návody v `docs/`:

- 📖 **HARDWARE_QUICKSTART.md** - Start za 15 minut
- 🔧 **HARDWARE_SETUP.md** - Detailní setup + zapojení
- 📡 **API_REFERENCE.md** - REST API + WebSocket dokumentace
- 🏗️ **README_HARDWARE.md** - Hlavní README pro HW

---

## ✨ Co je nového oproti původní Matyldě

| Feature | Původní | S Hardware |
|---------|---------|-----------|
| Rozpoznávání řeči | ✅ | ✅ |
| LLM odpovědi | ✅ | ✅ |
| TTS mluvení | ✅ | ✅ |
| **Fyzické pohyby** | ❌ | ✅ ✨ |
| **Arduino komunikace** | ❌ | ✅ ✨ |
| **API Server** | ❌ | ✅ ✨ |
| **PWA ovládání** | ❌ | ✅ ✨ |
| **WebSocket** | ❌ | ✅ ✨ |
| **Manuální serva** | ❌ | ✅ ✨ |
| **Emergency stop** | ❌ | ✅ ✨ |

---

## 🎯 Příští kroky (volitelné)

- [ ] Wake word detection (Porcupine)
- [ ] Kamera + OpenCV
- [ ] Více serv/motorů
- [ ] Senzory (teplota, vzdálenost)
- [ ] Autonomní režim
- [ ] 3D tisk těla
- [ ] Bateriový monitor
- [ ] Mobilní aplikace (React Native)

---

## ⚡ Quick Reference

### Spuštění

```bash
# S hardwarem
HARDWARE_ENABLED=true python3 main_with_hardware.py

# Simulace
HARDWARE_ENABLED=false python3 main_with_hardware.py

# Test HW
python3 test_hardware.py

# API server
python3 main_with_hardware.py  # Režim 4
```

### PWA

```
http://<raspberry-ip>:8000/app/
```

### Arduino port

```bash
# Najdi port
ls /dev/tty*

# Nebo
python3 -c "import serial.tools.list_ports; print([p.device for p in serial.tools.list_ports.comports()])"
```

---

**Vše je připravené! Stačí zapojit hardware a spustit.** 🚀

Máš otázky? Podívej se do [HARDWARE_QUICKSTART.md](./docs/HARDWARE_QUICKSTART.md)
