# 🏗️ ARCHITEKTURA MATYLDY

## 🔄 Audio Pipeline

```
┌─────────────────────────────────────────────────────────────┐
│                      AUDIO PIPELINE                         │
└─────────────────────────────────────────────────────────────┘

  👂 MIKROFON
      ↓
  ╔═══════════════════════╗
  ║  1. STT (Vosk)        ║  Speech-to-Text
  ║  Offline, Česky       ║  Hlas → Text
  ╚═══════════════════════╝
      ↓
  📝 TEXT (dotaz dítěte)
      ↓
  ╔═══════════════════════╗
  ║  2. LLM (OpenAI)      ║  Zpracování AI
  ║  Online (zatím)       ║  Text → Odpověď
  ╚═══════════════════════╝
      ↓
  📝 TEXT (odpověď Matyldy)
      ↓
  ╔═══════════════════════╗
  ║  3. TTS (pyttsx3)     ║  Text-to-Speech
  ║  Offline              ║  Text → Hlas
  ╚═══════════════════════╝
      ↓
  🔊 REPRODUKTOR
```

## 📊 Aktuální Stav (POC)

| Komponenta | Engine | Status | Offline | CZ Podpora |
|------------|--------|--------|---------|------------|
| **STT** | Vosk | ✅ Funguje | ✅ Ano | ✅ Ano |
| **LLM** | OpenAI GPT-4o-mini | ✅ Funguje | ❌ Ne | ✅ Ano |
| **TTS** | pyttsx3/say | ✅ Funguje | ✅ Ano | ⚠️ Částečně |
| **Wake Word** | - | ⏳ Budoucnost | - | - |

## 🔌 Moduly

### 1. STT Module (`stt_module.py`)

**Vosk STT** - Offline rozpoznávání češtiny

- ✅ **Výhody:**
  - Offline (žádné náklady)
  - Rychlé
  - Dobrá česká podpora
  - Malý model (~40MB)

- ⚠️ **Nevýhody:**
  - Střední přesnost
  - Vyžaduje dobré audio

**Alternativy:**
- Whisper.cpp (lepší přesnost, ale pomalejší)
- Google STT (online, velmi přesné)

### 2. LLM Module (`llm_module.py`)

**OpenAI GPT-4o-mini** - Online AI

- ✅ **Výhody:**
  - Velmi levné (~$0.001/konverzace)
  - Vysoká kvalita odpovědí
  - Snadná implementace
  - Dobré pro češtinu

- ⚠️ **Nevýhody:**
  - Vyžaduje internet
  - Měsíční náklady (minimální)

**Plán offline přechodu:**
1. **Llama 3.2 (3B) - Quantized**
   - Běží na Raspberry Pi 4
   - Slušná kvalita
   - ~2GB RAM

2. **GPT4All**
   - Jednoduchá integrace
   - Různé modely
   - Python API

3. **LM Studio**
   - Běží na PC
   - Pi se k němu připojí přes HTTP

### 3. TTS Module (`tts_module.py`)

**pyttsx3** - Systémový TTS

- ✅ **Výhody:**
  - Offline
  - Žádné náklady
  - Rychlé

- ⚠️ **Nevýhody:**
  - Robotický hlas
  - Omezená expresivita

**Budoucí vylepšení:**
- **Piper TTS** (nejlepší offline CZ)
- **Coqui TTS** (open-source)
- **OpenAI TTS** (online, krásný hlas)

## 🌐 Deployment Scénáře

### A) Vývojové prostředí (Aktuální)

```
┌──────────────────────┐
│   MacBook (Native)   │
│                      │
│  ✓ STT (Vosk)        │
│  ✓ LLM (OpenAI API)  │
│  ✓ TTS (say/pyttsx3) │
│                      │
│  Mikrofon ←→ Audio   │
└──────────────────────┘
```

### B) Docker (Pro testování)

```
┌────────────────────────┐
│   Docker Container     │
│                        │
│  Linux + Python        │
│  Všechny moduly        │
│                        │
│  Audio přes host       │
└────────────────────────┘
```

### C) Raspberry Pi (Produkce)

```
┌──────────────────────────┐
│   Raspberry Pi 4 (4GB)   │
│                          │
│  ✓ STT (Vosk/Whisper)    │
│  ✓ LLM (Llama 3 local)   │
│  ✓ TTS (Piper)           │
│                          │
│  USB Mikrofon            │
│  Bluetooth Reproduktor   │
└──────────────────────────┘
```

### D) Hybrid (Nejlepší poměr)

```
┌─────────────────┐        ┌──────────────────┐
│  Raspberry Pi   │  WiFi  │  PC/LM Studio    │
│                 │◄──────►│                  │
│ ✓ STT (Vosk)    │        │ ✓ LLM (Llama 3)  │
│ ✓ TTS (Piper)   │        │                  │
│ ✓ Audio I/O     │        │                  │
└─────────────────┘        └──────────────────┘
```

## 💾 Systémové Požadavky

### Minimální (POC - aktuální)
- **CPU:** Jakýkoli moderní procesor
- **RAM:** 2GB
- **Disk:** 500MB
- **Internet:** Ano (pro OpenAI API)

### Pro Raspberry Pi 4
- **Model:** Pi 4B 4GB (doporučeno)
- **RAM:** 4GB (minimum 2GB)
- **Disk:** 8GB+ SD karta
- **Audio:** USB mikrofon + USB/BT reproduktor
- **Internet:** Volitelně (pro online LLM)

### Plně Offline Raspberry Pi
- **RAM:** 4GB+ (pro Llama 3)
- **Disk:** 16GB+ (modely zabírají místo)
- **Swap:** 4GB

## 📈 Roadmap - Přechod na Offline

### Fáze 1: POC ✅ (Aktuální)
- [x] Docker setup
- [x] STT (Vosk) - offline
- [x] LLM (OpenAI) - online
- [x] TTS (pyttsx3) - offline
- [x] Základní UI

### Fáze 2: Lepší TTS 🎯 (Příští)
- [ ] Integrace Piper TTS
- [ ] Stažení českého hlasu
- [ ] Ladění kvality hlasu

### Fáze 3: Offline LLM 🎯
- [ ] Implementace Llama 3
- [ ] Quantizace pro Pi
- [ ] Testování výkonu
- [ ] Fallback na OpenAI

### Fáze 4: Wake Word 🎯
- [ ] Integrace Porcupine
- [ ] Custom wake word "Matyldo"
- [ ] Kontinuální detekce

### Fáze 5: Raspberry Pi 🎯
- [ ] Optimalizace pro ARM
- [ ] Testování na Pi
- [ ] Power management
- [ ] Auto-start

### Fáze 6: UI & UX 🎯
- [ ] Web UI
- [ ] LED indikátory
- [ ] Tlačítko push-to-talk
- [ ] Historie konverzací

## 🔒 Bezpečnost & Privacy

### Aktuální
- OpenAI API - data procházejí serverem
- ⚠️ Nepřenášet citlivé informace

### Offline režim (budoucnost)
- ✅ Žádná data ven
- ✅ 100% privacy
- ✅ Funguje bez internetu

## 📊 Výkonnost

### Latence (aktuální setup)

```
Mikrofon → STT:     ~1-2s  (5s nahrávání + zpracování)
STT → LLM:          <100ms (přenos textu)
LLM (OpenAI):       ~2-4s  (generování odpovědi)
LLM → TTS:          <100ms (přenos textu)
TTS → Reproduktor:  ~1-2s  (syntéza + přehrání)
─────────────────────────────────────────────────
CELKEM:             ~5-9s  (konec promluvy → odpověď)
```

### Offline režim (odhad)

```
STT (Vosk):         ~1-2s
LLM (Llama 3):      ~5-10s (na Pi 4)
TTS (Piper):        ~1s
─────────────────────────────────────────────────
CELKEM:             ~7-13s
```

## 🛠️ Konfigurace

### Produkční optimalizace

```python
# config.py

# Pro lepší kvalitu STT
SAMPLE_RATE = 16000  # Vyšší = lepší kvalita
CHUNK_SIZE = 8192    # Větší = hladší zpracování

# Pro rychlejší LLM odpovědi
MAX_TOKENS = 150     # Kratší odpovědi
TEMPERATURE = 0.7    # Konzistentnost vs. kreativita

# Pro děti
SYSTEM_PROMPT = """
Přizpůsob se věku dítěte:
- 3-6 let: Velmi jednoduché, krátké odpovědi
- 7-10 let: Vysvětluj zajímavě, s příklady
- 11+ let: Detailnější, vzdělávací
"""
```

## 📚 Závěr

Matylda je navržena jako modulární systém s jasnou cestou k plně offline provozu. Aktuální POC používá mix online (LLM) a offline (STT, TTS) komponent pro rychlý start a nízké náklady. Postupný přechod na offline zajistí soukromí a nezávislost na internetu.
