#!/bin/bash
# Quick setup pro macOS - nativní spuštění (lepší pro testování)

echo "🍎 MATYLDA - Setup pro macOS"
echo "=============================="
echo ""

# 1. Kontrola Homebrew
if ! command -v brew &> /dev/null; then
    echo "❌ Homebrew není nainstalován!"
    echo "📥 Nainstaluj Homebrew: https://brew.sh"
    exit 1
fi

echo "✅ Homebrew nalezen"

# 2. Kontrola Python 3
if ! command -v python3 &> /dev/null; then
    echo "📦 Instaluji Python 3..."
    brew install python@3.11
fi

echo "✅ Python 3 nalezen: $(python3 --version)"

# 3. Instalace PortAudio (pro PyAudio)
if ! brew list portaudio &> /dev/null; then
    echo "📦 Instaluji PortAudio..."
    brew install portaudio
fi

echo "✅ PortAudio nainstalován"

# 4. Vytvoření virtualenv
if [ ! -d "venv" ]; then
    echo "📦 Vytvářím virtuální prostředí..."
    python3 -m venv venv
fi

echo "✅ Virtual environment vytvořen"

# 5. Aktivace a instalace závislostí
source venv/bin/activate

echo "📥 Instaluji Python závislosti..."
pip install --upgrade pip
pip install -r requirements.txt

echo "✅ Závislosti nainstalovány"

# 6. Stažení Vosk modelu
if [ ! -d "models/vosk-model-small-cs-0.4-rhasspy" ]; then
    echo "📥 Stahuji Vosk model pro češtinu (cca 40MB)..."
    mkdir -p models
    cd models

    if command -v wget &> /dev/null; then
        wget https://alphacephei.com/vosk/models/vosk-model-small-cs-0.4-rhasspy.zip
    else
        curl -O https://alphacephei.com/vosk/models/vosk-model-small-cs-0.4-rhasspy.zip
    fi

    unzip -q vosk-model-small-cs-0.4-rhasspy.zip
    rm vosk-model-small-cs-0.4-rhasspy.zip
    cd ..
fi

echo "✅ Vosk model připraven"

# 7. Kontrola .env
if [ ! -f .env ]; then
    echo ""
    echo "⚠️  DŮLEŽITÉ: Vytvoř .env soubor!"
    echo ""
    echo "1. Zkopíruj example:"
    echo "   cp .env.example .env"
    echo ""
    echo "2. Přidej svůj OpenAI API klíč:"
    echo "   OPENAI_API_KEY=sk-tvuj-klic-zde"
    echo ""
    echo "3. Získej klíč na: https://platform.openai.com/api-keys"
    echo ""
else
    echo "✅ .env soubor existuje"
fi

echo ""
echo "=============================="
echo "🎉 Setup dokončen!"
echo ""
echo "🚀 Spuštění:"
echo "   source venv/bin/activate"
echo "   python main.py"
echo ""
echo "nebo jednoduše:"
echo "   ./run.sh"
echo ""
