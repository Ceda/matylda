# 🚀 RYCHLÝ START - Matylda

## Pro macOS (Doporučeno pro testování)

### 1. Setup (jednou)

```bash
cd /Users/tondapleskac/Desktop/matylda
./setup_mac.sh
```

### 2. Vytvoř .env soubor

```bash
# Zkopíruj example
echo 'OPENAI_API_KEY=sk-tvuj-klic-zde' > .env
echo 'STT_ENGINE=vosk' >> .env
echo 'TTS_ENGINE=openai' >> .env
echo 'LLM_ENGINE=openai' >> .env
```

**💡 TTS_ENGINE=openai** používá OpenAI TTS (lepší kvalita než piper)

**Získej OpenAI API klíč:**
https://platform.openai.com/api-keys

### 3. Spusť Matyldu

```bash
./run.sh
```

## Pro Docker (Pro Raspberry Pi později)

```bash
# Build
docker-compose build

# Spuštění
docker-compose up
```

**⚠️ Poznámka:** Docker na macOS má omezené audio. Pro testování použij nativní spuštění.

---

## 🎮 Jak používat

Po spuštění vyber režim:

### Režim 1: Jednoduchý (Doporučeno pro začátek)
- Stiskni Enter
- **Mluv 5 sekund**
- Počkej na odpověď Matyldy

### Režim 2: Kontinuální
- Matylda neustále naslouchá
- Prostě mluv
- Ctrl+C pro ukončení

### Režim 3: Testovací (Bez mikrofonu)
- Piš otázky
- Matylda odpovídá hlasem
- Ideální pro testování

---

## 📝 Příklad konverzace

```
[Enter pro start]: <Enter>

🎤 Naslouchám... (mluvte teď)
✓ Rozpoznáno: jak se má dnes počasí

🤔 Matylda přemýšlí...
🔊 Matylda říká: Bohužel nemám přístup k aktuálním informacím o počasí...
```

---

## 🔧 Řešení problémů

### Mikrofon nefunguje
```bash
# Test mikrofonu
python -c "import pyaudio; p=pyaudio.PyAudio(); print(f'Zařízení: {p.get_default_input_device_info()}')"
```

### OpenAI API nefunguje
- Zkontroluj .env soubor
- Ověř API klíč na https://platform.openai.com/api-keys
- Zkontroluj kredity

### TTS nefunguje
```bash
# Test TTS na macOS
say -v Zuzana "Test"
```

---

## 💡 Tipy

### Pro lepší rozpoznávání
- Mluv zřetelně a pomalu
- Buď blízko mikrofonu
- Tiché prostředí = lepší výsledky

### Pro úsporu nákladů
- Používej krátké otázky
- Model `gpt-4o-mini` je velmi levný (~$0.001/konverzace)
- Později můžeš přepnout na offline LLM

### Pro děti
- Režim 1 je nejjednodušší
- Testovací režim 3 pro první zkoušku
- Upravit `SYSTEM_PROMPT` v `config.py` pro specifický věk

---

## 📊 Náklady

**OpenAI GPT-4o-mini:**
- ~$0.001 - $0.005 za konverzaci
- ~$0.10 za 100 konverzací
- Velmi levné pro testování!

**Offline verze:**
- Zdarma (připravíme později)
- Pomalejší, ale bez nákladů
