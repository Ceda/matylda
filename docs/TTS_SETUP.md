# 🔊 Text-to-Speech (TTS) - Nastavení

Matylda podporuje 3 TTS enginy: **OpenAI TTS** (doporučeno), **Piper** (offline), **SimpleTTS** (záložní).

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
| **Produkce / Demo** | OpenAI TTS | Nejlepší kvalita |
| **Vývoj / Testování** | OpenAI TTS | Rychlé prototypování |
| **Offline použití** | Piper | Funguje bez netu |
| **Záložní** | SimpleTTS | Když nic jiného nefunguje |

---

## 🧪 Testování TTS

Test různých hlasů:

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

Pak si poslechni všechny soubory a vyber nejlepší.

---

## 🛠 Přepínání mezi enginy

### Možnost 1: Přes `.env`
```bash
# .env soubor
TTS_ENGINE=openai  # nebo "piper" nebo "simple"
```

### Možnost 2: Přes environment variable
```bash
export TTS_ENGINE=openai
python main.py
```

### Možnost 3: Programově v `config.py`
```python
TTS_ENGINE = "openai"  # hardcoded
```

---

## ⚠️ Troubleshooting

### "OpenAI TTS selhalo"
- ✅ Zkontroluj `OPENAI_API_KEY` v `.env`
- ✅ Ověř že máš kredit na OpenAI účtu
- ✅ Zkontroluj internetové připojení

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

**Aktualizováno:** 2025-11-16
**Výchozí TTS:** OpenAI TTS (nova)
**Status:** ✅ Funkční
