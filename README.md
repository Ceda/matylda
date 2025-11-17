# 🤖 MATYLDA - AI Asistent pro Děti

POC (Proof of Concept) AI asistenta s kompletním audio pipeline:
**Hlas → Text → GPT → Text → Hlas**

## 📚 Dokumentace

- **[QUICKSTART.md](docs/QUICKSTART.md)** - Rychlý start (doporučeno)
- **[SKOLNI_INTELIGENCE.md](docs/SKOLNI_INTELIGENCE.md)** - Školní asistentka (matematika, čeština, atd.)
- **[TTS_SETUP.md](docs/TTS_SETUP.md)** - Nastavení Text-to-Speech (OpenAI TTS, Google TTS)
- **[GOOGLE_TTS_SETUP.md](GOOGLE_TTS_SETUP.md)** - Rychlé nastavení Google TTS (4M znaků/měsíc zdarma!) 🎉
- **[ARCHITEKTURA.md](docs/ARCHITEKTURA.md)** - Technická architektura
- **[START_HERE.md](docs/START_HERE.md)** - Detailní průvodce
- **[OFFLINE_PLAN.md](docs/OFFLINE_PLAN.md)** - Plán offline varianty

## 🎯 Funkce

- **STT (Speech-to-Text)**: Vosk - offline rozpoznávání češtiny
- **LLM (AI Brain)**: OpenAI GPT-4o-mini - školní asistentka pro děti 6-11 let
- **TTS (Text-to-Speech)**: OpenAI TTS, Google Cloud TTS (4M znaků/měsíc zdarma!), Piper (offline)
- **Docker**: Připraveno pro Raspberry Pi

## 📋 Požadavky

### Systémové
- Docker & Docker Compose
- Mikrofon a reproduktor
- OpenAI API klíč (pro online LLM)

### macOS specifické
- Funkční audio systém (built-in)

### Linux specifické
- ALSA/PulseAudio
- PortAudio

## 🚀 Rychlý Start

### 1. Nastavení API klíče

Vytvoř soubor `.env` v kořenové složce:

```bash
# .env
OPENAI_API_KEY=sk-tvuj-api-klic-zde

# Volitelné nastavení TTS
TTS_ENGINE=openai     # openai / google / piper / simple
# Pro Google TTS (4M znaků/měsíc zdarma!):
# GOOGLE_APPLICATION_CREDENTIALS=google-credentials.json

# Další nastavení
STT_ENGINE=vosk       # vosk (offline)
LLM_ENGINE=openai     # openai (online) - offline přijde později
```

### 2. Spuštění (Docker)

```bash
# Build Docker image
docker-compose build

# Spuštění
docker-compose up
```

### 3. Spuštění (Nativně - pro testování na Macu)

```bash
# Vytvoř virtuální prostředí
python3 -m venv venv
source venv/bin/activate

# Instalace závislostí
pip install -r requirements.txt

# Stáhni Vosk model pro češtinu
mkdir -p models
cd models
wget https://alphacephei.com/vosk/models/vosk-model-small-cs-0.4-rhasspy.zip
unzip vosk-model-small-cs-0.4-rhasspy.zip
cd ..

# Spusť aplikaci
python main.py
```

## 🎮 Režimy Použití

### 1. Jednoduchý režim
- Stiskneš Enter
- Mluvíš 5 sekund
- Matylda odpoví

### 2. Kontinuální režim
- Matylda neustále naslouchá
- Automaticky reaguje na tvé promluvy
- Ctrl+C pro ukončení

### 3. Testovací režim
- Píšeš text místo mluvení
- Ideální pro testování bez mikrofonu
- Matylda stále odpovídá hlasem

## 📁 Struktura Projektu

```
matylda/
├── docs/                     # Dokumentace
│   ├── README.md            # Přehled dokumentace
│   ├── QUICKSTART.md        # Rychlý start
│   ├── SKOLNI_INTELIGENCE.md # Školní asistentka
│   ├── TTS_SETUP.md         # TTS konfigurace
│   ├── ARCHITEKTURA.md      # Technická dokumentace
│   ├── START_HERE.md        # Detailní průvodce
│   └── OFFLINE_PLAN.md      # Offline varianta
├── config.py                # Konfigurace
├── main.py                  # Hlavní aplikace
├── stt_module.py            # Speech-to-Text (Vosk)
├── tts_module.py            # Text-to-Speech (OpenAI TTS)
├── llm_module.py            # LLM integrace (OpenAI GPT)
├── test_audio.py            # Test audio systému
├── test_tts.py              # Test TTS
├── test_skolni_inteligence.py # Test školní asistentky
├── requirements.txt         # Python závislosti
├── Dockerfile               # Docker konfigurace
├── docker-compose.yml       # Docker Compose
├── setup_mac.sh             # macOS setup
├── run.sh                   # Spouštěcí skript
└── README.md                # Tento soubor
```

## ⚙️ Konfigurace

### Audio nastavení
V `config.py`:
```python
SAMPLE_RATE = 16000        # Hz
CHANNELS = 1               # Mono
CHUNK_SIZE = 4096          # Buffer size
```

### Systémový prompt
Upravit v `config.py`:
```python
SYSTEM_PROMPT = """Jsi Matylda, přátelská AI asistentka..."""
```

## 🔧 Řešení Problémů

### Mikrofon nefunguje v Dockeru

**macOS:**
Docker na Macu má omezenou podporu audio zařízení. Pro testování doporučuji spustit nativně:
```bash
python3 main.py
```

**Linux:**
Ujisti se, že máš správně nastavený PulseAudio:
```bash
# Test mikrofonu
arecord -l

# Test reproduktoru
speaker-test -t wav -c 2
```

### Vosk model se nestáhl
```bash
# Ruční stažení
cd models
wget https://alphacephei.com/vosk/models/vosk-model-small-cs-0.4-rhasspy.zip
unzip vosk-model-small-cs-0.4-rhasspy.zip
```

### TTS nefunguje

**macOS:**
Systém má vestavěný TTS `say`:
```bash
say -v Zuzana "Ahoj, jsem Matylda"
```

**Linux:**
Nainstaluj espeak:
```bash
sudo apt-get install espeak
```

### OpenAI API chyba
```
✗ Chyba při komunikaci s GPT: ...
```
- Zkontroluj API klíč v `.env`
- Ověř, že máš kredity na OpenAI účtu
- Zkontroluj připojení k internetu

## 💰 Ceny & Náklady

### OpenAI GPT-4o-mini (LLM)
- Input: $0.15 / 1M tokenů
- Output: $0.60 / 1M tokenů
- **Odhad**: ~$0.001-0.005 na konverzaci (velmi levné!)

### TTS Enginy
**OpenAI TTS:**
- $15 / 1M znaků
- Žádný free tier

**Google Cloud TTS (DOPORUČENO pro úsporu):**
- **FREE**: 4M znaků/měsíc zdarma! 🎉
- Pak: $16 / 1M znaků (WaveNet)
- **Ideální pro vývoj a testování**

**Piper TTS:**
- 100% zdarma, offline

### Offline alternativy (zdarma)
- **LLM**: Llama 3, Mistral 7B, GPT4All
- **STT**: Vosk (již implementováno)
- **TTS**: Piper, Coqui TTS

## 🚀 Budoucí Vylepšení

- [ ] **Wake word** detekce ("Ahoj Matyldo!")
- [ ] **Offline LLM** integrace (Llama 3, GPT4All)
- [ ] **Piper TTS** pro lepší český hlas
- [ ] **Whisper.cpp** jako alternativa k Vosk
- [ ] **Raspberry Pi** optimalizace
- [ ] **Web UI** pro snadné ovládání
- [ ] **Historie konverzací**
- [ ] **Hlasová emoce** (detekce nálady)

## 📝 Poznámky pro Raspberry Pi

### Doporučené nastavení
- **Model**: Raspberry Pi 4 (4GB+)
- **OS**: Raspberry Pi OS Lite (64-bit)
- **Mikrofon**: USB mikrofon (lepší kvalita než 3.5mm)
- **Reproduktor**: USB/Bluetooth reproduktor

### Optimalizace pro Pi
```bash
# Přidat do docker-compose.yml
environment:
  - OPTIMIZE_FOR_PI=true

# V config.py snížit kvalitu
SAMPLE_RATE = 8000  # Místo 16000
CHUNK_SIZE = 2048   # Místo 4096
```

## 🤝 Podpora

Máš-li problémy nebo nápady:
1. Zkontroluj tento README
2. Podívej se do `main.py` na dostupné režimy
3. Použij testovací režim pro debugging

## 📄 Licence

POC projekt pro osobní použití.

---

**Užij si konverzaci s Matyldou! 🤖💬**
