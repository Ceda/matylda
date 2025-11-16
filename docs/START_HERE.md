# 🚀 START HERE - První Kroky

## 👋 Vítej v projektu Matylda!

Máš před sebou kompletní POC AI asistenta s audio pipeline:
**🎤 Hlas → 📝 Text → 🤖 AI → 📝 Text → 🔊 Hlas**

---

## ⚡ Rychlý Start (5 minut)

### 1. Nainstaluj závislosti (macOS)

```bash
./setup_mac.sh
```

### 2. Nastav OpenAI API klíč

```bash
echo 'OPENAI_API_KEY=sk-tvuj-klic-zde' > .env
```

💡 **Získej klíč:** https://platform.openai.com/api-keys

### 3. Spusť Matyldu

```bash
./run.sh
```

### 4. Vyber režim 3 (testovací)

```
Vyber režim: 3
Ty: Ahoj Matyldo, jak se máš?
```

Matylda odpoví hlasem! 🎉

---

## 📚 Dokumentace

| Soubor | Popis |
|--------|-------|
| **START_HERE.md** | 👈 Jsi zde - První kroky |
| **README.md** | Úplná dokumentace projektu |
| **QUICKSTART.md** | Rychlý návod na použití |
| **ARCHITEKTURA.md** | Jak Matylda funguje uvnitř |
| **OFFLINE_PLAN.md** | Plán přechodu na offline |

---

## 🎮 Režimy Použití

### Režim 1: Jednoduchý (s mikrofonem)
✅ Nejlepší pro testování s dětmi
✅ Jednoduchá interakce

1. Stiskni **Enter**
2. **Mluv 5 sekund**
3. Počkej na odpověď

### Režim 2: Kontinuální
✅ Pro pokročilé použití
⚠️ Vyžaduje kvalitní mikrofon

- Matylda neustále naslouchá
- Reaguje automaticky

### Režim 3: Testovací (BEZ mikrofonu)
✅ **IDEÁLNÍ PRO PRVNÍ TEST**
✅ Bez audio hardware

- Píšeš otázky
- Matylda odpovídá hlasem

---

## 🔧 Testování Komponenty po Komponentě

### Test 1: Audio zařízení

```bash
python test_audio.py
```

**Co kontroluje:**
- ✅ Mikrofon funguje?
- ✅ Reproduktor funguje?
- ✅ Jaké zařízení je výchozí?

### Test 2: TTS (Text-to-Speech)

```bash
# macOS
say -v Zuzana "Ahoj, jsem Matylda"

# Linux
espeak -v cs "Ahoj, jsem Matylda"
```

### Test 3: OpenAI API

```bash
python -c "from llm_module import OpenAILLM; llm = OpenAILLM(); print(llm.chat('Ahoj'))"
```

---

## 🎯 Co Funguje Teď

| Komponenta | Status | Offline | Kvalita |
|------------|--------|---------|---------|
| **STT** (Vosk) | ✅ Funguje | ✅ Ano | ⭐⭐⭐⭐☆ |
| **LLM** (OpenAI) | ✅ Funguje | ❌ Ne | ⭐⭐⭐⭐⭐ |
| **TTS** (pyttsx3) | ✅ Funguje | ✅ Ano | ⭐⭐⭐☆☆ |

### Náklady

**OpenAI GPT-4o-mini:**
- ~$0.001 - $0.005 za konverzaci
- ~$1-5 za měsíc běžného používání
- **VELMI LEVNÉ!** 💰

---

## 🎯 Co Dělat Dál?

### Krok 1: Otestuj Testovací Režim ✅
```bash
./run.sh
# Vyber režim: 3
```

### Krok 2: Vyzkoušej s Mikrofonem
```bash
./run.sh
# Vyber režim: 1
```

### Krok 3: Vylepši TTS (Lepší hlas)
Viz **OFFLINE_PLAN.md** → KROK 1

### Krok 4: Přepni na Offline LLM
Viz **OFFLINE_PLAN.md** → KROK 2

### Krok 5: Nasaď na Raspberry Pi
Viz **OFFLINE_PLAN.md** → KROK 4

---

## 🐛 Něco nefunguje?

### Problém: Mikrofon nefunguje

```bash
# Test mikrofonu
python test_audio.py
```

### Problém: OpenAI API chyba

```bash
# Zkontroluj .env
cat .env

# Mělo by obsahovat:
OPENAI_API_KEY=sk-...

# Ověř klíč na:
# https://platform.openai.com/api-keys
```

### Problém: TTS nefunguje (macOS)

```bash
# Test systémového TTS
say "test"

# Pokud nefunguje, zkontroluj:
# System Preferences → Accessibility → Speech
```

### Problém: Vosk model chybí

```bash
# Stáhni manuálně
mkdir -p models
cd models
curl -O https://alphacephei.com/vosk/models/vosk-model-small-cs-0.4-rhasspy.zip
unzip vosk-model-small-cs-0.4-rhasspy.zip
```

---

## 🏗️ Struktura Projektu

```
matylda/
├── 📄 START_HERE.md          ← Jsi zde
├── 📄 README.md              ← Hlavní dokumentace
├── 📄 QUICKSTART.md          ← Rychlý návod
├── 📄 ARCHITEKTURA.md        ← Jak to funguje
├── 📄 OFFLINE_PLAN.md        ← Offline upgrade plán
│
├── 🐍 main.py                ← Hlavní aplikace
├── 🐍 stt_module.py          ← Speech-to-Text (Vosk)
├── 🐍 llm_module.py          ← LLM (OpenAI/offline)
├── 🐍 tts_module.py          ← Text-to-Speech
├── 🐍 config.py              ← Konfigurace
├── 🐍 test_audio.py          ← Test audio
│
├── 🐳 Dockerfile             ← Docker config
├── 🐳 docker-compose.yml     ← Docker Compose
│
├── 📦 requirements.txt       ← Python závislosti
├── ⚙️ .env                   ← Tvoje konfigurace (vytvoř!)
├── 🚀 run.sh                 ← Spouštěcí skript
└── 🍎 setup_mac.sh           ← Mac setup
```

---

## 💡 Tipy Pro Úspěch

### 1. Začni s testovacím režimem
- Nejjednodušší způsob
- Ověříš, že vše funguje
- Nemusíš řešit mikrofon

### 2. Otestuj každou komponentu zvlášť
- `test_audio.py` pro audio
- Testovací režim pro LLM
- Systémový `say` pro TTS

### 3. Sleduj náklady
- Každý dotaz = ~$0.001
- Nastav limit na OpenAI účtu
- Později přepni na offline (zdarma)

### 4. Přizpůsob pro děti
- Uprav `SYSTEM_PROMPT` v `config.py`
- Nastav věk dítěte
- Kratší odpovědi = rychlejší + levnější

---

## 🤝 Máš Dotaz?

1. **Technické problémy:** Podívej se do README.md → "Řešení problémů"
2. **Offline přechod:** OFFLINE_PLAN.md
3. **Jak to funguje:** ARCHITEKTURA.md
4. **Raspberry Pi:** OFFLINE_PLAN.md → KROK 4

---

## 🎉 Gratuluju!

Máš funkční AI asistenta pro děti s:
- ✅ Rozpoznáváním češtiny
- ✅ GPT AI mozkem
- ✅ Hlasovou odpovědí
- ✅ Modulární architekturou
- ✅ Cestou k offline provozu

**Nyní spusť:**
```bash
./run.sh
```

**A užij si konverzaci s Matyldou! 🤖💬**

---

<center>

**Vytvořeno s ❤️ pro malé badatele**

</center>
