# 🔊 Text-to-Speech (TTS) - Nastavení

Matylda podporuje 4 TTS enginy: **OpenAI TTS** (doporučeno), **Google Cloud TTS**, **Piper** (offline), **SimpleTTS** (záložní).

## ✨ OpenAI TTS (DOPORUČENO)

Nejlepší kvalita hlasu, perfektní pro Matyldu!

### Výhody
- 🎯 Profesionální kvalita hlasu
- 🇨🇿 Výborná podpora češtiny
- 🚀 Rychlá odezva
- 🎭 Různé hlasy na výběr

### Nevýhody
- 💰 Placené (ale levné: ~$15 za 1M znaků)
- 🌐 Vyžaduje internet

### Nastavení

1. **V `.env` souboru:**
```bash
TTS_ENGINE=openai
OPENAI_API_KEY=sk-proj-xxxxx
```

2. **Hotovo!** OpenAI TTS se použije automaticky.

### Dostupné hlasy

V `tts_module.py` můžeš změnit hlas:

```python
voice="nova",   # Ženský (doporučeno pro Matyldu)
# Další možnosti:
# - alloy   (neutrální)
# - echo    (mužský)
# - fable   (mužský, britský)
# - onyx    (mužský, hluboký)
# - shimmer (ženský)
```

### Model a rychlost

```python
model="tts-1",      # Rychlý (doporučeno)
# model="tts-1-hd"  # Vyšší kvalita (2x dražší, pomalejší)

speed=1.0           # Rychlost řeči (0.25 - 4.0)
```

### Cena

- **tts-1**: $0.015 / 1,000 znaků
- **tts-1-hd**: $0.030 / 1,000 znaků

**Příklad:**
- 100 odpovědí po ~50 znacích = 5,000 znaků
- Cena: ~$0.075 (asi 2 Kč)

---

## 🌐 Google Cloud TTS

Profesionální TTS od Googlu, vynikající české hlasy!

### Výhody
- 🎯 Vysoká kvalita hlasu
- 🇨🇿 Výborná podpora češtiny (WaveNet a Neural2 hlasy)
- 🎭 Více českých hlasů na výběr
- 💰 Free tier: 4M znaků/měsíc zdarma

### Nevýhody
- 🔧 Složitější nastavení (Google Cloud projekt)
- 🌐 Vyžaduje internet

### Nastavení

1. **Vytvoř Google Cloud projekt:**
   - Jdi na [Google Cloud Console](https://console.cloud.google.com/)
   - Vytvoř nový projekt
   - Povol Cloud Text-to-Speech API

2. **Vytvoř Service Account a stáhni credentials:**
   - IAM & Admin → Service Accounts
   - Create Service Account
   - Přidej roli: "Cloud Text-to-Speech User"
   - Create Key → JSON → stáhni soubor

3. **Nastav v `.env` souboru:**
```bash
TTS_ENGINE=google
GOOGLE_APPLICATION_CREDENTIALS=/cesta/k/tvému/credentials.json
```

4. **Nainstaluj knihovnu:**
```bash
pip install google-cloud-texttospeech
```

### Dostupné české hlasy

V `tts_module.py` můžeš změnit hlas v `GoogleTTS.__init__()`:

```python
# WaveNet hlasy (vyšší kvalita)
name="cs-CZ-Wavenet-A"  # Ženský (doporučeno)

# Standard hlasy (levnější)
name="cs-CZ-Standard-A"  # Ženský
```

### Další nastavení

```python
speaking_rate=1.0,  # Rychlost řeči (0.25 - 4.0)
pitch=0.0           # Výška hlasu (-20.0 až 20.0)
```

### Cena

- **Standard hlasy**: $4 / 1M znaků (po free tieru)
- **WaveNet hlasy**: $16 / 1M znaků (po free tieru)
- **Free tier**: 4M znaků/měsíc zdarma

**Příklad:**
- 100 odpovědí po ~50 znacích = 5,000 znaků
- V rámci free tieru: **zdarma** 🎉
- Mimo free tier (WaveNet): ~$0.08 (asi 2 Kč)

---

## 🔧 Piper TTS (Offline)

Offline varianta, nižší kvalita ale zdarma.

### Výhody
- 🆓 Zdarma
- 🔒 Offline
- 🇨🇿 Český hlas

### Nevýhody
- 🤖 Robotický hlas
- 📦 Vyžaduje instalaci

### Nastavení

1. **Instalace pyttsx3:**
```bash
pip install pyttsx3
```

2. **V `.env` souboru:**
```bash
TTS_ENGINE=piper
```

3. **Na Macu** - použije systémový hlas "Zuzana"
4. **Na Linuxu** - potřebuješ `espeak` nebo `festival`

---

## 🔉 SimpleTTS (Záložní)

Systémový TTS - záložní varianta pokud ostatní selžou.

### macOS
Používá vestavěný `say` příkaz s hlasem "Zuzana":
```bash
say -v Zuzana "Ahoj, jsem Matylda"
```

### Linux
Používá `espeak`:
```bash
espeak -v cs "Ahoj, jsem Matylda"
```

---

## 🎯 Doporučení

| Scénář | Engine | Důvod |
|--------|--------|-------|
| **Produkce / Demo** | OpenAI TTS nebo Google TTS | Nejlepší kvalita |
| **Vývoj / Testování** | Google TTS | Free tier 4M znaků/měsíc |
| **Nízký rozpočet** | Google TTS | Free tier pokryje většinu použití |
| **Offline použití** | Piper | Funguje bez netu |
| **Záložní** | SimpleTTS | Když nic jiného nefunguje |

---

## 🧪 Testování TTS

### Test OpenAI hlasů

```python
from tts_module import OpenAITTS
from openai import OpenAI

tts = OpenAITTS()

# Test různých hlasů
hlasy = ["nova", "alloy", "echo", "fable", "onyx", "shimmer"]

for hlas in hlasy:
    print(f"Testuji hlas: {hlas}")

    response = tts.client.audio.speech.create(
        model="tts-1",
        voice=hlas,
        input="Ahoj, jsem Matylda. Rád vám pomohu s učením!"
    )

    response.stream_to_file(f"test_{hlas}.mp3")
```

### Test Google hlasů

```python
from tts_module import GoogleTTS
from google.cloud import texttospeech

tts = GoogleTTS()

# Test českých hlasů
hlasy = [
    "cs-CZ-Wavenet-A",   # Ženský, vysoká kvalita
    "cs-CZ-Standard-A"   # Ženský, levnější
]

text = "Ahoj, jsem Matylda. Ráda vám pomohu s učením!"

for hlas in hlasy:
    print(f"Testuji hlas: {hlas}")

    # Změň hlas
    tts.voice = texttospeech.VoiceSelectionParams(
        language_code="cs-CZ",
        name=hlas,
        ssml_gender=texttospeech.SsmlVoiceGender.FEMALE
    )

    # Přečti text
    tts.speak(text)
```

Pak si poslechni všechny soubory a vyber nejlepší.

---

## 🛠 Přepínání mezi enginy

### Možnost 1: Přes `.env`
```bash
# .env soubor
TTS_ENGINE=openai   # nebo "google" nebo "piper" nebo "simple"

# Pro Google TTS je potřeba také:
GOOGLE_APPLICATION_CREDENTIALS=/cesta/k/credentials.json
```

### Možnost 2: Přes environment variable
```bash
export TTS_ENGINE=google
export GOOGLE_APPLICATION_CREDENTIALS=/cesta/k/credentials.json
python main.py
```

### Možnost 3: Programově v `config.py`
```python
TTS_ENGINE = "google"  # nebo "openai", "piper", "simple"
```

---

## ⚠️ Troubleshooting

### "OpenAI TTS selhalo"
- ✅ Zkontroluj `OPENAI_API_KEY` v `.env`
- ✅ Ověř že máš kredit na OpenAI účtu
- ✅ Zkontroluj internetové připojení

### "Google TTS selhalo"
- ✅ Zkontroluj že máš nastavený `GOOGLE_APPLICATION_CREDENTIALS`
- ✅ Ověř že credentials.json je platný a existuje
- ✅ Zkontroluj že máš povolené Cloud Text-to-Speech API v projektu
- ✅ Ověř že service account má roli "Cloud Text-to-Speech User"
- ✅ Zkontroluj internetové připojení
- ✅ Ověř že nejsi mimo free tier (4M znaků/měsíc)

### "Chyba přehrávání audio"
- **Mac:** Nainstaluj XCode Command Line Tools
  ```bash
  xcode-select --install
  ```
- **Linux:** Nainstaluj `mpg123` nebo `ffmpeg`
  ```bash
  sudo apt install mpg123
  # nebo
  sudo apt install ffmpeg
  ```

### "PyAudio error"
- Možná není potřeba (OpenAI TTS používá `afplay`/`mpg123`)
- Pokud chceš PyAudio:
  ```bash
  # Mac
  brew install portaudio
  pip install pyaudio

  # Linux
  sudo apt install portaudio19-dev
  pip install pyaudio
  ```

---

**Aktualizováno:** 2025-11-17
**Podporované TTS enginy:** OpenAI TTS, Google Cloud TTS, Piper, SimpleTTS
**Výchozí TTS:** OpenAI TTS (nova)
**Status:** ✅ Funkční
