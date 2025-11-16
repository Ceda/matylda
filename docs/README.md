# 📚 Dokumentace Matyldy

Kompletní dokumentace pro AI asistentku Matyldu.

## 🚀 Start zde

1. **[QUICKSTART.md](QUICKSTART.md)** - Rychlý start pro začátečníky
   - Instalace
   - Konfigurace
   - První spuštění

## 🧠 Funkce

2. **[SKOLNI_INTELIGENCE.md](SKOLNI_INTELIGENCE.md)** - Školní asistentka
   - Matematika (počítání, příklady)
   - Čeština (gramatika, pravopis)
   - Přírodověda (příroda, zvířata)
   - Vlastivěda (zeměpis, fakta)
   - Bezpečnostní filtry

3. **[TTS_SETUP.md](TTS_SETUP.md)** - Text-to-Speech konfigurace
   - OpenAI TTS (doporučeno)
   - Piper TTS (offline)
   - SimpleTTS (záložní)
   - Výběr hlasu
   - Troubleshooting

## 🔧 Technická dokumentace

4. **[ARCHITEKTURA.md](ARCHITEKTURA.md)** - Architektura systému
   - Pipeline (STT → LLM → TTS)
   - Komponenty
   - Hardware požadavky

5. **[START_HERE.md](START_HERE.md)** - Detailní průvodce
   - Kompletní setup
   - Pokročilá konfigurace
   - Deployment

6. **[OFFLINE_PLAN.md](OFFLINE_PLAN.md)** - Plán offline varianty
   - Llama/Mistral integrace
   - Offline modely
   - Raspberry Pi optimalizace

## 🎯 Rychlý přehled

### Co Matylda umí?
- 🎤 Poslouchá hlas (Vosk - offline)
- 🧠 Rozumí dotazům (GPT-4o-mini)
- 🔊 Odpovídá hlasem (OpenAI TTS)
- 📚 Učí děti 1.-5. třída
- 🛡️ Bezpečná pro děti

### Jaký hardware?
- Raspberry Pi 4/5 (4GB+)
- USB mikrofon
- Reproduktor/sluchátka
- Případně servomechanismy pro gesta

### Jaké náklady?
- **OpenAI API**: ~$0.02 na 100 dotazů
- **Hardware**: ~2000 Kč (Raspberry Pi + audio)
- **Vývoj**: Open source / free

---

**Verze:** 1.0
**Aktualizováno:** 2025-11-16
**Autor:** tondapleskac
