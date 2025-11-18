# Hardware Setup - Fyzická Matylda

Návod na zapojení a konfiguraci fyzické robotky Matyldy.

## Architektura

```
┌─────────────────┐         UART          ┌────────────────┐
│  Raspberry Pi   │◄─────────────────────►│ Arduino/STM32  │
│   (AI Mozek)    │   115200 baud         │    (Tělo)      │
│                 │                        │                │
│ - STT (Vosk)    │                        │ - 6x Servo     │
│ - LLM (Ollama)  │                        │ - Motory       │
│ - TTS (OpenAI)  │                        │ - LEDs         │
│ - FastAPI       │                        │ - Senzory      │
│ - WiFi Server   │                        │                │
└─────────────────┘                        └────────────────┘
         ▲                                          │
         │ WiFi                                     │
         │                                          ▼
┌─────────────────┐                        ┌────────────────┐
│   PWA Appka     │                        │  Serva/Motory  │
│  (Telefon/PC)   │                        │                │
│                 │                        │ - Pravá ruka   │
│ - Ovládání      │                        │ - Levá ruka    │
│ - Hlasové cmd   │                        │ - Hlava        │
│ - Manuál serva  │                        │ - Nohy         │
└─────────────────┘                        └────────────────┘
```

## Hardware požadavky

### Raspberry Pi 4/5
- **RAM**: 4GB+ (pro Ollama)
- **SD karta**: 32GB+ (Raspberry Pi OS)
- **Mikrofon**: USB mikrofon nebo HAT
- **Reproduktor**: USB audio nebo 3.5mm jack

### Arduino/STM32
- **Arduino Uno/Mega** nebo **STM32** (doporučeno STM32 pro více pinů)
- **Napájení**: Externí 6V/3A+ pro serva
- **6x Servo**: SG90 nebo silnější (MG996R)

### Ostatní
- **Regulátor**: Buck converter 7-12V → 6V pro serva
- **Baterie**: LiPo 3S (11.1V) nebo powerbank
- **Kabeláž**: Dupont vodiče, breadboard

## Zapojení

### Raspberry Pi ↔ Arduino

```
Raspberry Pi GPIO          Arduino/STM32
─────────────────          ─────────────
GPIO14 (TX)      ────────► RX (Pin 0)
GPIO15 (RX)      ◄──────── TX (Pin 1)
GND              ────────── GND
```

**Poznámka**: Raspberry Pi má 3.3V logiku, Arduino 5V. Pro bezpečné zapojení použij:
- Level shifter (doporučeno)
- NEBO připoj přes USB (Raspberry ↔ Arduino přes /dev/ttyACM0)

### Arduino ↔ Serva

```
Arduino/STM32             Servo (6x)
─────────────             ──────────
Pin 9        ────────────► Servo 0 (Pravá ruka) - Signal
Pin 10       ────────────► Servo 1 (Levá ruka) - Signal
Pin 11       ────────────► Servo 2 (Hlava pan) - Signal
Pin 6        ────────────► Servo 3 (Hlava tilt) - Signal
Pin 5        ────────────► Servo 4 (Pravá noha) - Signal
Pin 3        ────────────► Servo 5 (Levá noha) - Signal

GND          ────────────► Servo GND (všechna)
```

### Napájení serv

**DŮLEŽITÉ**: Serva nesmí být napájena z Arduina! Arduino poskytuje max 500mA, serva potřebují 1-2A.

```
Baterie/Powerbank (7-12V)
         │
         ▼
    Buck Converter (6V/3A+)
         │
         ├──────► Servo VCC (všechna serva)
         └──────► Arduino VIN (volitelné)
```

## Software Setup

### 1. Raspberry Pi

```bash
# Naklonuj projekt
git clone https://github.com/your-repo/matylda.git
cd matylda

# Instalace závislostí
pip install -r requirements.txt

# Konfigurace
cp .env.example .env
nano .env
```

V `.env` nastav:
```bash
HARDWARE_ENABLED=true
SERIAL_PORT=/dev/ttyACM0  # nebo /dev/ttyUSB0
SERIAL_BAUDRATE=115200

API_ENABLED=true
API_HOST=0.0.0.0
API_PORT=8000
```

### 2. Arduino

1. Otevři Arduino IDE
2. Nainstaluj knihovny:
   - `ArduinoJson` (verze 6.x)
   - `Servo` (built-in)
3. Otevři `arduino/matylda_controller/matylda_controller.ino`
4. Vyber board (Arduino Uno/Mega/STM32)
5. Nahraj firmware

### 3. Test připojení

```bash
# Na Raspberry Pi
python3 main_with_hardware.py

# Vyber režim 'h' pro test hardware
# Měla by zamávat, přikývnout, atd.
```

## Spuštění

### Režim 1: Lokální s hlasem

```bash
python3 main_with_hardware.py
# Vyber režim 1, 2, nebo 3
```

### Režim 2: API Server + PWA

```bash
python3 main_with_hardware.py
# Vyber režim 4

# PWA dostupná na:
# http://<raspberry-ip>:8000/app/
```

### Režim 3: Automatické spuštění při bootu

Vytvoř systemd service:

```bash
sudo nano /etc/systemd/system/matylda.service
```

```ini
[Unit]
Description=Matylda AI Assistant
After=network.target

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/matylda
ExecStart=/usr/bin/python3 /home/pi/matylda/main_with_hardware.py
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable matylda
sudo systemctl start matylda
sudo systemctl status matylda
```

## PWA ovládání

1. Na telefonu/tabletu otevři: `http://<raspberry-ip>:8000/app/`
2. "Přidat na plochu" pro offline režim
3. Ovládej Matyldu odkudkoli ve WiFi síti

## Troubleshooting

### Arduino se nepřipojí

```bash
# Najdi port
ls /dev/tty*

# Přidej uživatele do skupiny dialout
sudo usermod -a -G dialout $USER
# Restart nutný
```

### Serva se netočí

- Zkontroluj napájení (6V, dostatek proudu)
- Ověř GND propojení (Arduino + Raspberry + Napájení)
- Test v simulačním režimu: `HARDWARE_ENABLED=false`

### PWA nefunguje

```bash
# Zkontroluj firewall
sudo ufw allow 8000

# Najdi IP Raspberry Pi
hostname -I
```

## Rozšíření

### Přidání dalších serv

1. V `matylda_controller.ino`:
   ```cpp
   #define NUM_SERVOS 8  // místo 6
   int servoPins[NUM_SERVOS] = {9, 10, 11, 6, 5, 3, 4, 7};  // přidej piny
   ```

2. V `hardware/actions.py` přidej nové akce

### Senzory

Arduino může posílat data zpět (teplota, vzdálenost, tlačítka):

```cpp
// V Arduino
void getStatus() {
    docOut["temperature"] = analogRead(A0);
    docOut["distance"] = readUltrasonic();
    // ...
}
```

### Autonomní režim

Přidej do LLM prompt:
```python
# V config.py
"Můžeš také sám iniciovat pohyby pokud je to vhodné."
```

## Bezpečnost

- **Emergency stop**: PWA má červené tlačítko pro okamžité zastavení
- **Limity**: Arduino hlídá bezpečné rozsahy úhlů (0-180°)
- **Timeout**: Pokud Arduino neodpoví 3s, automatický reset
- **Power**: Přepínač pro vypnutí serv

## Další kroky

- 📸 Přidat kameru (OpenCV pro detekci obličejů)
- 🔊 Wake word detekce (Porcupine)
- 🧠 Lokální LLM (Ollama na Raspberry Pi 5)
- 🎨 3D tisk těla
- 🔋 Bateriový monitor

---

Máš otázky? Otevři issue na GitHubu!
