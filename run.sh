#!/bin/bash
# Jednoduchý spouštěcí skript pro Matyldu

echo "🤖 Spouštím Matyldu..."
echo ""

# Kontrola .env souboru
if [ ! -f .env ]; then
    echo "⚠️  Soubor .env neexistuje!"
    echo "📝 Vytvoř .env soubor podle .env.example"
    echo ""
    echo "Rychlý start:"
    echo "  cp .env.example .env"
    echo "  # Uprav .env a doplň OPENAI_API_KEY"
    exit 1
fi

# Kontrola Docker vs Native
if command -v docker &> /dev/null; then
    echo "🐳 Docker nalezen - spouštím v Dockeru..."
    echo ""
    docker-compose up
else
    echo "🐍 Docker nenalezen - spouštím nativně..."
    echo ""

    # Kontrola Python
    if ! command -v python3 &> /dev/null; then
        echo "❌ Python3 není nainstalován!"
        exit 1
    fi

    # Kontrola virtualenv
    if [ ! -d "venv" ]; then
        echo "📦 Vytvářím virtuální prostředí..."
        python3 -m venv venv
    fi

    # Aktivace virtualenv
    source venv/bin/activate

    # Instalace závislostí
    if [ ! -f "venv/.installed" ]; then
        echo "📥 Instaluji závislosti..."
        pip install --upgrade pip
        pip install -r requirements.txt
        touch venv/.installed
    fi

    # Kontrola Vosk modelu
    if [ ! -d "models/vosk-model-small-cs-0.4-rhasspy" ]; then
        echo "📥 Stahuji Vosk model pro češtinu..."
        mkdir -p models
        cd models
        wget https://alphacephei.com/vosk/models/vosk-model-small-cs-0.4-rhasspy.zip
        unzip vosk-model-small-cs-0.4-rhasspy.zip
        rm vosk-model-small-cs-0.4-rhasspy.zip
        cd ..
    fi

    # Spuštění
    echo ""
    echo "✅ Vše připraveno!"
    echo ""
    python main.py
fi
