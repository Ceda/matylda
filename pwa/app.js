/**
 * Matylda PWA Controller
 */

class MatyldaController {
    constructor() {
        this.ws = null;
        this.reconnectInterval = null;
        this.pingInterval = null;
        this.connect();
        this.setupServos();
        this.loadStatus();
    }

    connect() {
        const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
        const wsUrl = `${protocol}//${window.location.host}/ws`;

        console.log('Connecting to:', wsUrl);

        this.ws = new WebSocket(wsUrl);

        this.ws.onopen = () => {
            console.log('WebSocket connected');
            this.updateStatus(true);

            // Heartbeat
            if (this.pingInterval) clearInterval(this.pingInterval);
            this.pingInterval = setInterval(() => this.ping(), 5000);
        };

        this.ws.onmessage = (event) => {
            const data = JSON.parse(event.data);
            console.log('Message:', data);

            this.handleMessage(data);
        };

        this.ws.onerror = (error) => {
            console.error('WebSocket error:', error);
            this.updateStatus(false);
        };

        this.ws.onclose = () => {
            console.log('WebSocket disconnected');
            this.updateStatus(false);

            // Reconnect po 3s
            if (this.reconnectInterval) clearTimeout(this.reconnectInterval);
            this.reconnectInterval = setTimeout(() => this.connect(), 3000);
        };
    }

    updateStatus(online) {
        const indicator = document.getElementById('status-indicator');
        const text = document.getElementById('status-text');

        if (online) {
            indicator.className = 'status-indicator status-online';
            text.textContent = 'Online';
        } else {
            indicator.className = 'status-indicator status-offline';
            text.textContent = 'Offline';
        }
    }

    async loadStatus() {
        try {
            const response = await fetch('/api/status');
            const data = await response.json();

            document.getElementById('hw-status').textContent =
                data.hardware_enabled ? '✓ Aktivní' : '⚠ Simulace';
        } catch (e) {
            console.error('Failed to load status:', e);
        }
    }

    handleMessage(data) {
        const type = data.type;

        if (type === 'pong') {
            const latency = Date.now() - data.timestamp;
            document.getElementById('latency').textContent = `${latency} ms`;
        }
        else if (type === 'voice_response') {
            this.addChatMessage('user', data.user_text || 'Příkaz');
            this.addChatMessage('bot', data.reply);

            if (data.actions && data.actions.length > 0) {
                this.addChatMessage('bot', `🎭 Akce: ${data.actions.join(', ')}`, true);
            }
        }
        else if (type === 'command_executed') {
            console.log('Command executed:', data.command);
        }
    }

    addChatMessage(sender, text, isAction = false) {
        const chatLog = document.getElementById('chatLog');
        const msg = document.createElement('div');
        msg.className = `chat-message ${sender}`;

        if (isAction) {
            msg.style.fontSize = '12px';
            msg.style.opacity = '0.8';
        }

        msg.textContent = text;
        chatLog.appendChild(msg);
        chatLog.scrollTop = chatLog.scrollHeight;
    }

    ping() {
        if (this.ws && this.ws.readyState === WebSocket.OPEN) {
            this.ws.send(JSON.stringify({
                type: 'ping',
                timestamp: Date.now()
            }));
        }
    }

    sendCommand(type, params) {
        if (!this.ws || this.ws.readyState !== WebSocket.OPEN) {
            console.error('WebSocket not connected');
            return;
        }

        const msg = {
            type: 'manual_control',
            command: type,
            params: params,
            timestamp: Date.now()
        };

        this.ws.send(JSON.stringify(msg));
    }

    sendVoice(text) {
        if (!this.ws || this.ws.readyState !== WebSocket.OPEN) {
            console.error('WebSocket not connected');
            return;
        }

        const msg = {
            type: 'voice_command',
            text: text,
            timestamp: Date.now()
        };

        this.ws.send(JSON.stringify(msg));
    }

    setupServos() {
        const servos = [
            {id: 0, name: 'Pravá ruka'},
            {id: 1, name: 'Levá ruka'},
            {id: 2, name: 'Hlava - nahoru/dolů'},
            {id: 3, name: 'Hlava - vlevo/vpravo'},
            {id: 4, name: 'Pravá noha'},
            {id: 5, name: 'Levá noha'}
        ];

        const container = document.getElementById('servos');

        servos.forEach(servo => {
            const control = document.createElement('div');
            control.className = 'servo-control';

            control.innerHTML = `
                <div class="servo-label">
                    <span>${servo.name}</span>
                    <span id="servo-value-${servo.id}">90°</span>
                </div>
                <input
                    type="range"
                    class="servo-slider"
                    min="0"
                    max="180"
                    value="90"
                    id="servo-${servo.id}"
                >
            `;

            container.appendChild(control);

            // Event listener
            const slider = control.querySelector(`#servo-${servo.id}`);
            const valueLabel = control.querySelector(`#servo-value-${servo.id}`);

            slider.addEventListener('input', (e) => {
                valueLabel.textContent = `${e.target.value}°`;
            });

            slider.addEventListener('change', (e) => {
                this.sendCommand('MOVE_SERVO', {
                    id: servo.id,
                    angle: parseInt(e.target.value),
                    speed: 100
                });
            });
        });
    }
}

// Globální funkce pro UI
function quickCommand(action) {
    const commands = {
        'wave': {type: 'WAVE_HAND', params: {repetitions: 3, speed: 'normal'}},
        'nod': {type: 'NOD_HEAD', params: {repetitions: 2, direction: 'yes'}},
        'shake': {type: 'NOD_HEAD', params: {repetitions: 2, direction: 'no'}},
        'dance': {type: 'DANCE', params: {duration: 5}},
        'blink': {type: 'BLINK_EYES', params: {repetitions: 3}},
        'happy': {type: 'WAVE_HAND', params: {repetitions: 2, speed: 'fast'}}
    };

    const cmd = commands[action];
    if (cmd) {
        controller.sendCommand(cmd.type, cmd.params);
    }
}

function sendVoiceCommand() {
    const input = document.getElementById('voiceInput');
    const text = input.value.trim();

    if (!text) return;

    controller.sendVoice(text);
    input.value = '';
}

async function emergencyStop() {
    try {
        await fetch('/api/emergency-stop', { method: 'POST' });
        alert('🛑 Nouzové zastavení aktivováno');
    } catch (e) {
        console.error('Emergency stop failed:', e);
    }
}

// Initialize
const controller = new MatyldaController();

// Service Worker registration
if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/app/sw.js')
        .then(reg => console.log('Service Worker registered'))
        .catch(err => console.error('SW registration failed:', err));
}
