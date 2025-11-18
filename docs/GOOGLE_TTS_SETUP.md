# 🌐 Google Cloud TTS - Rychlý Start

Google Cloud TTS nabízí **4 miliony znaků/měsíc zdarma** - ideální pro Matyldu!

## Rychlé nastavení (5 minut)

### 1. Vytvoř Google Cloud projekt

1. Jdi na https://console.cloud.google.com/
2. Klikni **Create Project** (nebo vyber existující)
3. Zadej název projektu (např. "matylda-tts")

### 2. Povol Text-to-Speech API

1. V projektu jdi na **APIs & Services** → **Library**
2. Vyhledej "Cloud Text-to-Speech API"
3. Klikni **Enable**

### 3. Vytvoř Service Account

1. Jdi na **IAM & Admin** → **Service Accounts**
2. Klikni **Create Service Account**
3. Zadej:
   - **Name**: `matylda-tts`
   - **Description**: `TTS pro Matyldu`
4. Klikni **Create and Continue**

### 4. Přidej oprávnění

1. V poli **Role** vyber: `Cloud Text-to-Speech User`
2. Klikni **Continue** a pak **Done**

### 5. Stáhni credentials

1. V seznamu service accounts klikni na právě vytvořený účet
2. Jdi na záložku **Keys**
3. Klikni **Add Key** → **Create new key**
4. Vyber **JSON** a klikni **Create**
5. Soubor se stáhne (např. `matylda-tts-xxxxx.json`)

### 6. Nastav v projektu

1. **Přesuň JSON soubor** do složky projektu:
   ```bash
   mv ~/Downloads/matylda-tts-xxxxx.json ~/Desktop/matylda/google-credentials.json
   ```

2. **Přidej do `.env` souboru:**
   ```bash
   TTS_ENGINE=google
   GOOGLE_APPLICATION_CREDENTIALS=google-credentials.json
   ```

3. **Nainstaluj knihovnu:**
   ```bash
   pip install google-cloud-texttospeech
   ```

### 7. Otestuj

```bash
python test_google_tts.py
```

Pokud slyšíš Matyldu mluvit, jsi hotový! 🎉

## Hlasy

Dostupné české hlasy:

- **`cs-CZ-Wavenet-A`** - Ženský, vysoká kvalita (doporučeno) ⭐
- **`cs-CZ-Standard-A`** - Ženský, standard kvalita

Změnit hlas můžeš v `tts_module.py` v `GoogleTTS.__init__()`.

## Cena

| Typ | Cena | Free Tier |
|-----|------|-----------|
| **WaveNet hlasy** | $16 / 1M znaků | 4M znaků/měsíc zdarma 🎉 |
| **Standard hlasy** | $4 / 1M znaků | 4M znaků/měsíc zdarma 🎉 |

**Pro kontext:**
- 1 odpověď Matyldy = ~50-100 znaků
- 4M znaků = ~40,000-80,000 odpovědí
- Free tier pokryje prakticky veškeré použití! 💰

## Troubleshooting

### "DefaultCredentialsError"
- Zkontroluj že `GOOGLE_APPLICATION_CREDENTIALS` ukazuje na správný JSON soubor
- Ověř že soubor existuje: `ls -la google-credentials.json`

### "PermissionDenied"
- Ověř že service account má roli "Cloud Text-to-Speech User"
- Zkontroluj že API je povolené v projektu

### "API not enabled"
- Jdi do Google Cloud Console
- APIs & Services → Library
- Vyhledej "Cloud Text-to-Speech API" a povol ji

## Bezpečnost

⚠️ **NIKDY** nenahrávej `google-credentials.json` na GitHub!

Přidej do `.gitignore`:
```
google-credentials.json
*-credentials.json
```

## Porovnání s OpenAI TTS

| Feature | Google TTS | OpenAI TTS |
|---------|-----------|------------|
| **Česká podpora** | ✅ Vynikající | ✅ Vynikající |
| **Kvalita hlasu** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Cena** | $16/1M (WaveNet) | $15/1M |
| **Free tier** | 4M znaků/měsíc | ❌ |
| **Nastavení** | Složitější (GCP) | Jednodušší (API key) |
| **České hlasy** | 2 hlasy | Všechny hlasy mluví česky |

**TL;DR:** Google TTS je skvělá volba kvůli free tieru! 🎉

---

**Vytvořeno:** 2025-11-17
**Pro více detailů:** viz `docs/TTS_SETUP.md`
