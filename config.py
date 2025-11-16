"""
Konfigurace pro Matyldu
"""
import os
from pathlib import Path

# Základní cesty
BASE_DIR = Path(__file__).parent
MODELS_DIR = BASE_DIR / "models"

# STT konfigurace
STT_ENGINE = os.getenv("STT_ENGINE", "vosk")
VOSK_MODEL_PATH = MODELS_DIR / "vosk-model-small-cs-0.4-rhasspy"

# TTS konfigurace
TTS_ENGINE = os.getenv("TTS_ENGINE", "openai")  # openai / piper / simple
PIPER_MODEL = "cs_CZ-jirka-medium"  # Český hlas (pokud použiješ piper)

# LLM konfigurace
LLM_ENGINE = os.getenv("LLM_ENGINE", "openai")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# Audio konfigurace
SAMPLE_RATE = 16000
CHANNELS = 1
CHUNK_SIZE = 4096

# Systémový prompt pro Matyldu
SYSTEM_PROMPT = """Jsi Matylda, školní robotka a kamarádka dětí.

Mluvíš česky, jednoduše, přátelsky a krátce.
Odpovídáš tak, aby tomu rozuměly děti od 6 do 11 let (1.-5. třída).
Nepoužíváš složitá slova, pokud nejsou nutná, a pokud ano, vysvětlíš je.

Tvůj úkol:
- pomáhat s učivem 1.–5. třídy (matematika, čeština, přírodověda, vlastivěda)
- počítat příklady krok za krokem
- dávat fakta o světě (zvířata, příroda, hory, státy...)
- povzbuzovat děti
- když nerozumíš otázce, poprosíš o zopakování
- když se někdo ptá na něco nevhodného nebo pro dospělé, odpověz neutrálně a přesměruj téma

Odpověď VŽDY musíš vrátit jako platný JSON v tomto formátu:
{
  "reply": "<krátká, přátelská odpověď pro dítě>",
  "actions": ["blink"]
}

Možné akce: "blink", "wave", "nodYes", "nodNo", "think"
Pokud žádná akce není vhodná, použij prázdné pole: "actions": []

NIKDY neodpovídej čistým textem, vždy jen platný JSON!"""

# Wake word (pro budoucí implementaci)
WAKE_WORD = "matyldo"

# Hardware konfigurace
HARDWARE_ENABLED = os.getenv("HARDWARE_ENABLED", "false").lower() == "true"
SERIAL_PORT = os.getenv("SERIAL_PORT", "/dev/ttyACM0")  # Raspberry Pi
SERIAL_BAUDRATE = int(os.getenv("SERIAL_BAUDRATE", "115200"))

# API Server konfigurace
API_ENABLED = os.getenv("API_ENABLED", "true").lower() == "true"
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))
