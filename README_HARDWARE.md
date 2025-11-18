# 🤖 Matylda - Fyzická Robotka

> AI asistent pro děti s fyzickým tělem, ovládatelný hlasem i přes WiFi

## Co je nového?

Matylda teď není jen software - má **skutečné tělo**!

```
          🎤 Hlas
            ↓
    ┌───────────────┐
    │  Raspberry Pi │  ← 🧠 AI Mozek
    │               │
    │  • Rozumí řeči (STT)
    │  • Myslí (LLM)
    │  • Mluví (TTS)
    │  • WiFi Server
    └───────┬───────┘
            │ UART
            ↓
    ┌───────────────┐
    │ Arduino/STM32 │  ← 💪 Tělo
    │               │
    │  • 6x Servo
    │  • Motory
    │  • LEDs
    └───────────────┘
            ↓
        Pohyb! 👋
```

## ✨ Features

- 🎙️ **Hlasové ovládání** - "Zamávej rukou" → Matylda zamává
- 📱 **PWA Aplikace** - Ovládej z telefonu/tabletu přes WiFi
- 🎛️ **Manuální režim** - Přímé ovládání každého serva
- 🧠 **AI Pochopení** - LLM převádí text na akce
- 🔄 **Real-time** - WebSocket komunikace bez latence
- 🛑 **Bezpečnost** - Emergency stop tlačítko
- 🎨 **Simulace** - Testuj bez hardware

## 🚀 Quickstart

### Hardware potřeby

- **Raspberry Pi 4/5** (4GB+)
- **Arduino Uno/Mega** nebo **STM32**
- **6x Servo** (SG90 nebo MG996R)
- **Napájení** 6V/3A+ pro serva
- **USB kabel** Raspberry ↔ Arduino

### Software instalace

```bash
# 1. Naklonuj
git clone https://github.com/your-repo/matylda.git
cd matylda

# 2. Instaluj
pip install -r requirements.txt

# 3. Konfigurace
cp .env.example .env
nano .env  # Nastav HARDWARE_ENABLED=true

# 4. Arduino firmware
# Otevři arduino/matylda_controller/*.ino v Arduino IDE
# Nahraj na Arduino

# 5. Spusť
python3 main_with_hardware.py
```

**První test:**
- Vyber režim `h` pro test hardware
- Matylda by měla zamávat, přikývnout, atd.

Detaily: [docs/HARDWARE_QUICKSTART.md](./docs/HARDWARE_QUICKSTART.md)

## 📱 PWA Ovládání

```bash
# Spusť API server
python3 main_with_hardware.py
# Vyber režim '4'

# Na telefonu otevři:
http://<raspberry-ip>:8000/app/
```

**PWA Features:**
- ⚡ Rychlé příkazy (zamávej, přikývni, zatanči, ...)
- 💬 Hlasové příkazy ("Ukaž že jsi šťastná")
- 🎛️ Slidery pro každé servo (0-180°)
- 📊 Real-time status
- 🛑 Emergency stop

## 🎮 Jak to funguje

### 1. Hlasové ovládání

```
Ty: "Matyldo, zamávej rukou"
      ↓
    STT (Vosk) → rozpozná text
      ↓
    LLM (GPT/Ollama) → pochopí záměr
      ↓
    JSON: {"reply": "Už mávám!", "actions": ["wave"]}
      ↓
    Hardware → vykoná pohyb
      ↓
    TTS → "Už mávám!"
```

### 2. Komunikace Raspberry ↔ Arduino

```python
# Raspberry Pi pošle JSON příkaz
{
  "cmd": "WAVE_HAND",
  "params": {"repetitions": 3, "speed": "normal"}
}

# Arduino vykoná pohyb a potvrdí
{
  "cmd": "WAVE_HAND",
  "status": "completed",
  "timestamp": 1234567
}
```

### 3. PWA přes WiFi

```javascript
// Z telefonu pošleš WebSocket zprávu
ws.send({
  type: 'voice_command',
  text: 'Zatanči'
});

// Matylda provede akci a odpoví
{
  type: 'voice_response',
  reply: 'Hned tančím!',
  actions: ['dance']
}
```

## 📂 Struktura projektu

```
matylda/
├── hardware/               # Hardware ovládání
│   ├── motor_controller.py   # UART ↔ Arduino
│   └── actions.py             # Akce (wave, nod, ...)
│
├── api/                    # Web API
│   └── server.py              # FastAPI + WebSocket
│
├── pwa/                    # PWA aplikace
│   ├── index.html
│   ├── app.js
│   └── manifest.json
│
├── arduino/                # Arduino firmware
│   └── matylda_controller/
│       └── matylda_controller.ino
│
├── docs/                   # Dokumentace
│   ├── HARDWARE_SETUP.md
│   ├── HARDWARE_QUICKSTART.md
│   └── API_REFERENCE.md
│
├── main_with_hardware.py   # Main s HW podporou
├── config.py               # Konfigurace
└── requirements.txt
```

## 🔌 Zapojení

### Raspberry Pi → Arduino

```
Raspberry Pi          Arduino
GPIO14 (TX)   ─────►  RX (Pin 0)
GPIO15 (RX)   ◄─────  TX (Pin 1)
GND           ─────── GND
```

**Nebo jednodušeji:** USB kabel (Raspberry ↔ Arduino)

### Arduino → Serva

```
Arduino Pin          Servo
Pin 9       ──────►  Servo 0 (Pravá ruka)
Pin 10      ──────►  Servo 1 (Levá ruka)
Pin 11      ──────►  Servo 2 (Hlava pan)
Pin 6       ──────►  Servo 3 (Hlava tilt)
Pin 5       ──────►  Servo 4 (Pravá noha)
Pin 3       ──────►  Servo 5 (Levá noha)

GND         ──────►  Servo GND (všechna)
```

**⚠️ DŮLEŽITÉ:** Serva nesmí být napájena z Arduina!
→ Použij externí zdroj 6V/3A+ s buck converterem

## 🎯 Příklady použití

### Hlasové příkazy

```
"Zamávej rukou"
"Přikývni"
"Zakrouť hlavou"
"Zatanči"
"Ukaž že jsi šťastná"
"Vypadáš smutně?"
```

### REST API

```bash
# Zamávání
curl -X POST http://localhost:8000/api/command \
  -H "Content-Type: application/json" \
  -d '{"type":"WAVE_HAND","params":{"repetitions":3}}'

# Hlasový příkaz
curl -X POST http://localhost:8000/api/voice \
  -H "Content-Type: application/json" \
  -d '{"text":"Zatanči"}'
```

### Python SDK

```python
from hardware import MotorController, ActionExecutor

motor = MotorController(port='/dev/ttyACM0')
actions = ActionExecutor(motor)

# Zamávej
actions.execute(['wave'])

# Přikývni
actions.execute(['nodYes'])

# Šťastná
actions.execute(['happy'])
```

## 🧪 Režimy

### 1. Jednoduchý
Stiskni Enter → mluv 5s → odpověď s pohybem

### 2. Kontinuální
Neustále naslouchá a reaguje

### 3. Testovací
Psaný text místo hlasu (pro vývoj)

### 4. API Server
Spustí webserver pro PWA ovládání

### 5. Test Hardware
Otestuje všechny pohyby

## 🐛 Troubleshooting

### Arduino se nepřipojí
```bash
ls /dev/tty*  # Najdi port
sudo usermod -a -G dialout $USER  # Přidej do skupiny
# Restart nutný
```

### Serva se nehýbou
- Zkontroluj napájení (6V, dostatek proudu!)
- GND musí být společná (Arduino + Napájení)
- Test v simulaci: `HARDWARE_ENABLED=false`

### PWA nefunguje
```bash
hostname -I  # Zjisti IP
sudo ufw allow 8000  # Povolit port
```

Více: [docs/HARDWARE_SETUP.md](./docs/HARDWARE_SETUP.md)

## 📚 Dokumentace

- 🚀 [HARDWARE_QUICKSTART.md](./docs/HARDWARE_QUICKSTART.md) - Start za 15 minut
- 🔧 [HARDWARE_SETUP.md](./docs/HARDWARE_SETUP.md) - Detailní návod
- 📡 [API_REFERENCE.md](./docs/API_REFERENCE.md) - REST API + WebSocket
- 🏗️ [ARCHITEKTURA.md](./docs/ARCHITEKTURA.md) - Jak to funguje

## 🎨 Rozšíření

- [ ] **Více serv** - Přidej nohy, prsty, ...
- [ ] **Kamera** - OpenCV rozpoznávání obličejů
- [ ] **Senzory** - Teplota, vzdálenost, dotyk
- [ ] **Wake word** - "Matyldo!" místo Enter
- [ ] **Autonomní režim** - Matylda se pohybuje sama
- [ ] **3D tisk** - Tělo z 3D tiskárny
- [ ] **Lokální LLM** - Ollama na Raspberry Pi 5

## 📊 Hardware Requirements

| Component | Minimum | Doporučeno |
|-----------|---------|------------|
| Raspberry Pi | Pi 4 (2GB) | Pi 5 (8GB) |
| Arduino | Uno | Mega/STM32 |
| Serva | 2-3x SG90 | 6x MG996R |
| Napájení | 6V/2A | 6V/5A |
| SD karta | 16GB | 32GB+ |

## 🤝 Contributing

Máš nápad na vylepšení? Pull requesty vítány!

## 📜 License

MIT - Dělej s tím co chceš

---

**Vytvořeno s ❤️ pro děti a kutily**

*"Protože každý robot si zaslouží tělo!"* 🤖
