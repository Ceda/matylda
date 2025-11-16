# 🔌 PLÁN PŘECHODU NA OFFLINE

Návod, jak postupně převést Matyldu na plně offline systém.

## 🎯 Priorita: Co přepnout první

### 1️⃣ VYSOKÁ - TTS (Text-to-Speech)
**Aktuálně:** pyttsx3 (robotický hlas)
**Upgrade:** Piper TTS (příjemný český hlas)

**Proč:**
- Výrazně zlepší uživatelský zážitek
- Jednoduchá implementace
- Malá režie (~100MB model)
- Žádné náklady

### 2️⃣ STŘEDNÍ - LLM (AI Brain)
**Aktuálně:** OpenAI GPT-4o-mini (online, ~$0.001/konverzace)
**Upgrade:** Llama 3.2 (3B) nebo Mistral 7B

**Proč:**
- Eliminuje měsíční náklady
- Funguje bez internetu
- Více soukromí
- Vyžaduje více paměti a výkonu

### 3️⃣ NÍZKÁ - STT (Speech-to-Text)
**Aktuálně:** Vosk (již offline, funguje dobře)
**Upgrade:** Whisper.cpp (lepší přesnost)

**Proč:**
- Vosk funguje dobře pro česky
- Whisper je lepší, ale pomalejší
- Není urgentní

---

## 📝 Krok za Krokem

## KROK 1: Upgrade TTS na Piper

### Instalace Piper

```bash
# Stažení Piper
cd ~/Desktop/matylda/models
wget https://github.com/rhasspy/piper/releases/download/v1.2.0/piper_amd64.tar.gz
tar -xzf piper_amd64.tar.gz

# Stažení českého hlasu
wget https://huggingface.co/rhasspy/piper-voices/resolve/main/cs/cs_CZ/jirka/medium/cs_CZ-jirka-medium.onnx
wget https://huggingface.co/rhasspy/piper-voices/resolve/main/cs/cs_CZ/jirka/medium/cs_CZ-jirka-medium.onnx.json
```

### Úprava `tts_module.py`

Přidat novou třídu:

```python
class RealPiperTTS:
    """Skutečný Piper TTS s kvalitním českým hlasem"""

    def __init__(self):
        self.piper_path = Path("models/piper/piper")
        self.voice_path = Path("models/cs_CZ-jirka-medium.onnx")

        if not self.piper_path.exists():
            raise FileNotFoundError("Piper není nainstalován")

    def speak(self, text):
        import subprocess
        import tempfile

        # Generuj audio do temp souboru
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f:
            subprocess.run([
                str(self.piper_path),
                '--model', str(self.voice_path),
                '--output_file', f.name
            ], input=text.encode(), check=True)

            # Přehraj
            subprocess.run(['afplay', f.name])  # macOS
            # subprocess.run(['aplay', f.name])  # Linux
```

### Test

```bash
# Test Piper TTS
echo "Ahoj, jsem Matylda s novým hlasem" | ./models/piper/piper \
  --model models/cs_CZ-jirka-medium.onnx \
  --output_file test.wav

afplay test.wav  # Mac
# aplay test.wav  # Linux
```

**Očekávaný čas:** 2-3 hodiny
**Náklady:** Zdarma
**Obtížnost:** ⭐⭐☆☆☆

---

## KROK 2: Offline LLM - Llama 3.2

### Varianta A: Ollama (Nejjednodušší)

```bash
# Instalace Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Stažení Llama 3.2 (3B parametrů)
ollama pull llama3.2:3b

# Test
ollama run llama3.2:3b "Ahoj, jsem dítě. Jak funguje duha?"
```

### Úprava `llm_module.py`

```python
class OllamaLLM:
    """Offline LLM pomocí Ollama"""

    def __init__(self):
        import requests
        self.base_url = "http://localhost:11434"
        self.model = "llama3.2:3b"
        self.conversation_history = []

    def chat(self, user_input):
        import requests

        response = requests.post(
            f"{self.base_url}/api/generate",
            json={
                "model": self.model,
                "prompt": f"{SYSTEM_PROMPT}\n\nDítě: {user_input}\n\nMatylda:",
                "stream": False
            }
        )

        return response.json()['response']
```

### Úprava `config.py`

```python
# Přidat volbu
LLM_ENGINE = os.getenv("LLM_ENGINE", "ollama")  # ollama nebo openai
```

### Test

```bash
# V .env
LLM_ENGINE=ollama

# Spustit
python main.py
```

**Očekávaný čas:** 1-2 hodiny (+ čas na stažení modelu ~2GB)
**Náklady:** Zdarma
**RAM požadavky:** ~4GB
**Obtížnost:** ⭐⭐⭐☆☆

### Varianta B: GPT4All

```python
pip install gpt4all

from gpt4all import GPT4All

class GPT4AllLLM:
    def __init__(self):
        # Automaticky stáhne model
        self.model = GPT4All("orca-mini-3b-gguf2-q4_0.gguf")

    def chat(self, user_input):
        with self.model.chat_session():
            return self.model.generate(user_input, max_tokens=200)
```

**Výhody GPT4All:**
- Velmi jednoduchá integrace
- Python native
- Malé modely (2-4GB)

---

## KROK 3: Fine-tuning pro češtinu

### Problém
- Llama 3.2 má slabší češtinu než GPT-4o-mini
- Může dělat gramatické chyby

### Řešení A: Prompt engineering

```python
SYSTEM_PROMPT = """Jsi Matylda, AI asistentka pro české děti.

DŮLEŽITÉ PRAVIDLO: Odpovídej POUZE česky, správnou češtinou.

Tvé vlastnosti:
- Mluvíš jako kamarádka
- Vysvětluješ jednoduše
- Jsi trpělivá a laskavá
- Když nevíš, řekneš to upřímně

Odpovídej STRUČNĚ (max 2-3 věty).
"""
```

### Řešení B: Translation layer

```python
# Překlad CZ → EN → LLM → EN → CZ
# Použít například DeepL API (levné)
```

### Řešení C: Fine-tuned model

- Natrénovat Llama 3 na českých datech
- Vyžaduje GPU a znalosti ML
- Nejlepší kvalita

---

## KROK 4: Raspberry Pi Deployment

### Požadavky
- Raspberry Pi 4B (4GB RAM minimum)
- microSD 32GB+
- USB mikrofon
- USB/Bluetooth reproduktor

### Instalace

```bash
# 1. Raspberry Pi OS Lite 64-bit
sudo apt update && sudo apt upgrade -y

# 2. Python závislosti
sudo apt install python3-pip portaudio19-dev

# 3. Ollama pro ARM
curl -fsSL https://ollama.com/install.sh | sh

# 4. Stažení modelu (malý pro Pi)
ollama pull llama3.2:1b  # 1B parametrů pro Pi

# 5. Clone a setup
cd ~
git clone <your-repo>
cd matylda
pip3 install -r requirements.txt

# 6. Stažení modelů
./setup_raspberry.sh  # Nový skript
```

### Optimalizace pro Pi

```python
# config.py - Raspberry Pi mode

OPTIMIZE_FOR_PI = os.getenv("OPTIMIZE_FOR_PI", "false") == "true"

if OPTIMIZE_FOR_PI:
    SAMPLE_RATE = 8000      # Nižší kvalita
    CHUNK_SIZE = 2048       # Menší buffery
    MAX_TOKENS = 100        # Kratší odpovědi
    LLM_MODEL = "llama3.2:1b"  # Menší model
```

**Očekávaný čas:** 4-6 hodin
**Obtížnost:** ⭐⭐⭐⭐☆

---

## KROK 5: Wake Word Detection

### Porcupine (Doporučeno)

```bash
pip install pvporcupine
```

```python
import pvporcupine

class WakeWordDetector:
    def __init__(self):
        self.porcupine = pvporcupine.create(
            keywords=["hey google"]  # Nebo custom trained
        )

    def listen_for_wake_word(self):
        # Kontinuální naslouchání
        # Když detekuje → start konverzace
        pass
```

**Custom wake word "Matyldo":**
- Vyžaduje Porcupine Console a nahrávky
- ~20 nahrávek "Matyldo" různými hlasy
- Natrénování trvá pár minut

---

## 📊 Srovnání Konfigurací

| Konfigurace | Náklady/měsíc | Kvalita | Rychlost | Offline |
|-------------|---------------|---------|----------|---------|
| **Aktuální (POC)** | ~$1-5 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Částečně |
| **+ Piper TTS** | ~$1-5 | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Více |
| **+ Ollama LLM** | $0 | ⭐⭐⭐⭐☆ | ⭐⭐⭐⭐☆ | Ano |
| **Plně offline** | $0 | ⭐⭐⭐⭐☆ | ⭐⭐⭐☆☆ | Ano |
| **+ Raspberry Pi** | $0 | ⭐⭐⭐☆☆ | ⭐⭐⭐☆☆ | Ano |

---

## 🎯 Doporučená Cesta

### Pro testování (teď)
✅ Aktuální POC setup
→ Rychlé, levné, kvalitní

### Za týden
✅ + Piper TTS
→ Lepší hlas, stále rychlé

### Za měsíc
✅ + Ollama LLM
→ Žádné náklady, funguje offline

### Za 2 měsíce
✅ Raspberry Pi deploy
→ Samostatné zařízení, plně funkční

### Budoucnost
✅ Wake word, Web UI, custom features
→ Profesionální produkt

---

## 💡 Tipy

### Hybridní režim (Nejlepší ze dvou světů)
```python
class HybridLLM:
    """Zkusí offline, při selhání použije online"""

    def chat(self, user_input):
        try:
            return self.ollama.chat(user_input)
        except:
            print("⚠️ Offline LLM selhal, použiji OpenAI")
            return self.openai.chat(user_input)
```

### Caching odpovědí
```python
# Pro časté otázky
CACHED_RESPONSES = {
    "jak se máš": "Mám se skvěle, děkuji! A ty?",
    "kolik je hodin": lambda: f"Je {datetime.now():%H:%M}",
}
```

### Monitoring nákladů
```python
# Počítej API calls
call_count = 0
estimated_cost = call_count * 0.001  # $
```

---

Máš otázky? Začni s **KROK 1: Piper TTS** - nejjednodušší upgrade! 🚀
