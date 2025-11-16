# Dockerfile pro Matyldu - AI asistent
FROM python:3.11-slim

# Instalace system dependencies
RUN apt-get update && apt-get install -y \
    portaudio19-dev \
    python3-pyaudio \
    alsa-utils \
    libasound2-dev \
    wget \
    git \
    build-essential \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Pracovní adresář
WORKDIR /app

# Kopírování requirements
COPY requirements.txt .

# Instalace Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Stažení Vosk modelu pro češtinu
RUN mkdir -p /app/models && \
    cd /app/models && \
    wget https://alphacephei.com/vosk/models/vosk-model-small-cs-0.4-rhasspy.zip && \
    unzip vosk-model-small-cs-0.4-rhasspy.zip && \
    rm vosk-model-small-cs-0.4-rhasspy.zip

# Kopírování aplikace
COPY . .

# Příkaz pro spuštění
CMD ["python", "main.py"]
