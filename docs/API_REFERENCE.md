# API Reference

REST API a WebSocket rozhraní pro ovládání Matyldy.

## Base URL

```
http://<raspberry-ip>:8000
```

---

## REST Endpoints

### GET /

Health check

**Response:**
```json
{
  "message": "Matylda API",
  "version": "1.0.0",
  "status": "online"
}
```

---

### GET /api/status

Zjisti stav Matyldy

**Response:**
```json
{
  "online": true,
  "hardware_enabled": true,
  "hardware_status": {
    "cmd": "GET_STATUS",
    "status": "online",
    "uptime": 123456,
    "servo_positions": [90, 90, 90, 90, 90, 90]
  },
  "connected_clients": 2
}
```

---

### POST /api/command

Pošli přímý hardware příkaz

**Request:**
```json
{
  "type": "WAVE_HAND",
  "params": {
    "repetitions": 3,
    "speed": "normal"
  }
}
```

**Response:**
```json
{
  "cmd": "WAVE_HAND",
  "status": "completed",
  "timestamp": 1234567
}
```

**Příklady příkazů:**

```bash
# Zamávání
curl -X POST http://localhost:8000/api/command \
  -H "Content-Type: application/json" \
  -d '{"type":"WAVE_HAND","params":{"repetitions":3,"speed":"normal"}}'

# Přikývnutí
curl -X POST http://localhost:8000/api/command \
  -H "Content-Type: application/json" \
  -d '{"type":"NOD_HEAD","params":{"repetitions":2,"direction":"yes"}}'

# Tanec
curl -X POST http://localhost:8000/api/command \
  -H "Content-Type: application/json" \
  -d '{"type":"DANCE","params":{"duration":5}}'
```

---

### POST /api/servo

Ovládej konkrétní servo

**Request:**
```json
{
  "servo_id": 0,
  "angle": 90,
  "speed": 100
}
```

**Servo mapování:**
- 0: Pravá ruka
- 1: Levá ruka
- 2: Hlava - pan (nahoru/dolů)
- 3: Hlava - tilt (vlevo/vpravo)
- 4: Pravá noha
- 5: Levá noha

**Příklad:**

```bash
# Pohni pravou rukou na 120°
curl -X POST http://localhost:8000/api/servo \
  -H "Content-Type: application/json" \
  -d '{"servo_id":0,"angle":120,"speed":80}'
```

---

### POST /api/voice

Zpracuj textový příkaz (jako by byl řečený)

**Request:**
```json
{
  "text": "Zamávej rukou"
}
```

**Response:**
```json
{
  "user_text": "Zamávej rukou",
  "reply": "Už mávám!",
  "actions": ["wave"]
}
```

Matylda:
1. Pochopí záměr přes LLM
2. Vykoná fyzické akce
3. Odpoví hlasem (TTS)

**Příklad:**

```bash
curl -X POST http://localhost:8000/api/voice \
  -H "Content-Type: application/json" \
  -d '{"text":"Přikývni"}'
```

---

### POST /api/emergency-stop

Okamžité zastavení všech motorů

**Response:**
```json
{
  "cmd": "EMERGENCY_STOP",
  "status": "stopped"
}
```

---

### POST /api/reset

Reset do výchozí pozice

**Response:**
```json
{
  "cmd": "RESET_POSITION",
  "status": "completed"
}
```

---

## WebSocket

Real-time komunikace s Matildou.

### Připojení

```javascript
const ws = new WebSocket('ws://localhost:8000/ws');

ws.onopen = () => {
  console.log('Connected');
};

ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  console.log('Message:', data);
};
```

---

### Odesílání zpráv

#### 1. Hlasový příkaz

```javascript
ws.send(JSON.stringify({
  type: 'voice_command',
  text: 'Zamávej rukou',
  timestamp: Date.now()
}));
```

**Response:**
```json
{
  "type": "voice_response",
  "reply": "Už mávám!",
  "actions": ["wave"],
  "timestamp": 1234567
}
```

---

#### 2. Manuální ovládání

```javascript
ws.send(JSON.stringify({
  type: 'manual_control',
  command: 'WAVE_HAND',
  params: {
    repetitions: 3,
    speed: 'normal'
  }
}));
```

**Response:**
```json
{
  "type": "command_result",
  "command": "WAVE_HAND",
  "result": {
    "status": "completed"
  }
}
```

---

#### 3. Ping/Pong (heartbeat)

```javascript
ws.send(JSON.stringify({
  type: 'ping',
  timestamp: Date.now()
}));
```

**Response:**
```json
{
  "type": "pong",
  "timestamp": 1234567
}
```

---

## Hardware Commands

Všechny příkazy, které Arduino rozumí:

### MOVE_SERVO
```json
{
  "type": "MOVE_SERVO",
  "params": {
    "id": 0,
    "angle": 90,
    "speed": 100
  }
}
```

### WAVE_HAND
```json
{
  "type": "WAVE_HAND",
  "params": {
    "repetitions": 3,
    "speed": "normal"  // "slow", "normal", "fast"
  }
}
```

### NOD_HEAD
```json
{
  "type": "NOD_HEAD",
  "params": {
    "repetitions": 2,
    "direction": "yes"  // "yes" nebo "no"
  }
}
```

### BLINK_EYES
```json
{
  "type": "BLINK_EYES",
  "params": {
    "repetitions": 3
  }
}
```

### DANCE
```json
{
  "type": "DANCE",
  "params": {
    "duration": 5  // sekundy
  }
}
```

### RESET_POSITION
```json
{
  "type": "RESET_POSITION",
  "params": {}
}
```

### EMERGENCY_STOP
```json
{
  "type": "EMERGENCY_STOP",
  "params": {}
}
```

### GET_STATUS
```json
{
  "type": "GET_STATUS",
  "params": {}
}
```

**Response:**
```json
{
  "cmd": "GET_STATUS",
  "status": "online",
  "uptime": 123456,
  "servo_positions": [90, 90, 90, 90, 90, 90]
}
```

---

## PWA Aplikace

Přístupná na: `http://<raspberry-ip>:8000/app/`

**Features:**
- ⚡ Rychlé příkazy (tlačítka)
- 💬 Textový vstup (jako hlasový příkaz)
- 🎛️ Manuální ovládání serv (slidery)
- 🛑 Emergency stop
- 📊 Real-time status
- 📱 Instalovatelná (Add to Home Screen)

---

## Error Codes

| Status | Význam |
|--------|--------|
| 200 | OK |
| 400 | Špatný request (neplatný JSON) |
| 500 | Interní chyba serveru |
| 503 | Hardware není dostupný |

**Error Response:**
```json
{
  "error": "Motor controller není inicializován"
}
```

---

## Rate Limiting

Momentálně bez limitu. Pro produkci doporučuji:
- Max 100 requestů/minutu per IP
- WebSocket max 10 zpráv/sekundu

---

## Příklady integrace

### Python

```python
import requests

BASE_URL = "http://localhost:8000"

# Zamávej
response = requests.post(f"{BASE_URL}/api/command", json={
    "type": "WAVE_HAND",
    "params": {"repetitions": 3}
})
print(response.json())

# Hlasový příkaz
response = requests.post(f"{BASE_URL}/api/voice", json={
    "text": "Zatanči"
})
print(response.json())
```

### JavaScript (Fetch)

```javascript
const BASE_URL = 'http://localhost:8000';

// Zamávej
fetch(`${BASE_URL}/api/command`, {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    type: 'WAVE_HAND',
    params: {repetitions: 3}
  })
})
.then(r => r.json())
.then(data => console.log(data));
```

### Node.js (WebSocket)

```javascript
const WebSocket = require('ws');

const ws = new WebSocket('ws://localhost:8000/ws');

ws.on('open', () => {
  ws.send(JSON.stringify({
    type: 'voice_command',
    text: 'Přikývni'
  }));
});

ws.on('message', (data) => {
  console.log('Response:', JSON.parse(data));
});
```

---

**Potřebuješ víc info?** Podívej se na `/api/docs` (Swagger UI) až server běží.
