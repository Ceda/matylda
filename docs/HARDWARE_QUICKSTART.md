# Hardware Quickstart

Rychlý start pro fyzickou Matyldu.

## 🚀 Rychlý Start (15 minut)

### 1. Hardware (5 min)

**Minimum setup:**
- Raspberry Pi + Arduino připojené přes USB
- 2-3 serva zapojená na Arduino (Pin 9, 10, 11)
- Napájení serv z externího zdroje 6V

### 2. Arduino Firmware (3 min)

```bash
# 1. Otevři Arduino IDE
# 2. Nainstaluj knihovnu ArduinoJson (Tools → Manage Libraries)
# 3. Otevři arduino/matylda_controller/matylda_controller.ino
# 4. Upload na Arduino
```

### 3. Raspberry Pi Software (5 min)

```bash
cd matylda
pip install -r requirements.txt

# Vytvoř .env
echo "HARDWARE_ENABLED=true" > .env
echo "SERIAL_PORT=/dev/ttyACM0" >> .env
echo "API_ENABLED=true" >> .env

# Test
python3 main_with_hardware.py
# Vyber režim 'h' pro test
```

### 4. PWA Ovládání (2 min)

```bash
# Spusť API server
python3 main_with_hardware.py
# Vyber režim '4'

# Na telefonu otevři:
http://<raspberry-ip>:8000/app/
```

✅ Hotovo! Matylda by měla mávat a reagovat na příkazy.

---

## 📋 Kontrolní Seznam

**Před spuštěním zkontroluj:**

- [ ] Arduino nahrané (LED blikne při startu)
- [ ] USB kabel Raspberry ↔ Arduino zapojen
- [ ] Serva mají externí napájení 6V
- [ ] GND propojené (Arduino + Napájení serv)
- [ ] Port je správný (`ls /dev/tty*` → /dev/ttyACM0)
- [ ] Uživatel v dialout skupině (`sudo usermod -a -G dialout $USER`)

---

## 🎮 Ovládání

### PWA Aplikace

1. **Rychlé příkazy** - Přednastavené pohyby (zamávej, přikývni, ...)
2. **Hlasový příkaz** - "Zamávej rukou" → Matylda to udělá
3. **Manuální** - Slidery pro každé servo (0-180°)
4. **Emergency Stop** - Červené tlačítko = okamžité zastavení

### Příklady příkazů

```
"Zamávej rukou"
"Přikývni"
"Zakrouť hlavou"
"Zatanči"
"Ukaž že jsi šťastná"
```

---

## 🔧 Simulační režim

Chceš testovat bez HW?

```bash
# V .env
HARDWARE_ENABLED=false

# Všechny příkazy fungují, ale nic se fyzicky nepohne
# Vidíš jen logy v terminálu
```

---

## 🐛 Časté problémy

### Arduino neodpovídá

```bash
# Zkus jiný port
python3 -c "import serial.tools.list_ports; print([p.device for p in serial.tools.list_ports.comports()])"

# Nastav v .env
SERIAL_PORT=/dev/ttyUSB0  # nebo co tiskne výše
```

### Serva se nehýbou

1. **Napájení** - Serva potřebují HODNĚ proudu (2-3A)
2. **GND** - Musí být společná zem (Arduino, Raspberry, Napájení)
3. **Test** - Zapoj servo přímo na Arduino 5V pin (jen test 1 serva!)

### PWA nereaguje

```bash
# Zjisti IP Raspberry
hostname -I
# Výstup: 192.168.1.123

# Otevři na telefonu
http://192.168.1.123:8000/app/

# Firewall? Povolit port
sudo ufw allow 8000
```

---

## 📱 Přidat PWA na plochu (telefon)

**Android:**
1. Otevři v Chrome: `http://<ip>:8000/app/`
2. Menu (3 tečky) → "Přidat na plochu"
3. Ikona 🤖 se objeví mezi aplikacemi

**iOS:**
1. Otevři v Safari: `http://<ip>:8000/app/`
2. Tlačítko "Sdílet" → "Přidat na plochu"
3. Hotovo!

---

## 🎯 Co dál?

- [ ] Přidat víc serv (upravit Arduino kód)
- [ ] Wake word ("Matyldo!") místo Enter
- [ ] Kamera + rozpoznávání obličejů
- [ ] Autonomní režim (Matylda se pohybuje sama)
- [ ] 3D tisk těla

---

**Potřebuješ pomoc?** Podívej se na [HARDWARE_SETUP.md](./HARDWARE_SETUP.md) pro detaily.
