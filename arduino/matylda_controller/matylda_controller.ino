/**
 * Matylda Controller - Arduino/STM32 Firmware
 *
 * Přijímá JSON příkazy přes UART a ovládá serva/motory
 *
 * Hardwarové zapojení:
 * - Servo 0 (Pravá ruka): Pin 9
 * - Servo 1 (Levá ruka): Pin 10
 * - Servo 2 (Hlava pan): Pin 11
 * - Servo 3 (Hlava tilt): Pin 6
 * - Servo 4 (Pravá noha): Pin 5
 * - Servo 5 (Levá noha): Pin 3
 */

#include <ArduinoJson.h>
#include <Servo.h>

// Konfigurace
#define NUM_SERVOS 6
#define BAUD_RATE 115200
#define LED_PIN LED_BUILTIN

// Serva
Servo servos[NUM_SERVOS];
int servoPins[NUM_SERVOS] = {9, 10, 11, 6, 5, 3};
int servoPositions[NUM_SERVOS] = {90, 90, 90, 90, 90, 90};  // Aktuální pozice
int servoHome[NUM_SERVOS] = {90, 90, 90, 90, 90, 90};        // Výchozí pozice

// JSON buffer
StaticJsonDocument<512> docIn;
StaticJsonDocument<256> docOut;

// Funkce deklarace
void processCommand();
void sendResponse(const char* cmd, const char* status);
void sendError(const char* message);

// Pohybové funkce
void waveHand(int reps, const char* speed);
void nodHead(int reps, const char* direction);
void blinkEyes(int reps);
void dance(int duration);
void moveServo(int id, int angle, int speed);
void resetPosition();
void emergencyStop();
void getStatus();

// Pomocné
int getDelayFromSpeed(const char* speed);
void smoothMove(int servoId, int targetAngle, int duration);


void setup() {
    Serial.begin(BAUD_RATE);

    pinMode(LED_PIN, OUTPUT);

    // Inicializuj serva
    for (int i = 0; i < NUM_SERVOS; i++) {
        servos[i].attach(servoPins[i]);
        servos[i].write(servoHome[i]);
        delay(100);
    }

    // Signalizuj ready
    digitalWrite(LED_PIN, HIGH);
    delay(200);
    digitalWrite(LED_PIN, LOW);

    sendResponse("INIT", "ready");
}

void loop() {
    if (Serial.available()) {
        String jsonString = Serial.readStringUntil('\n');

        // Parse JSON
        DeserializationError error = deserializeJson(docIn, jsonString);

        if (error) {
            sendError("JSON parse error");
            return;
        }

        processCommand();
    }
}

void processCommand() {
    const char* cmd = docIn["cmd"];
    JsonObject params = docIn["params"];

    if (strcmp(cmd, "MOVE_SERVO") == 0) {
        int id = params["id"];
        int angle = params["angle"];
        int speed = params["speed"] | 100;
        moveServo(id, angle, speed);
        sendResponse(cmd, "completed");
    }
    else if (strcmp(cmd, "WAVE_HAND") == 0) {
        int reps = params["repetitions"] | 3;
        const char* speed = params["speed"] | "normal";
        waveHand(reps, speed);
        sendResponse(cmd, "completed");
    }
    else if (strcmp(cmd, "NOD_HEAD") == 0) {
        int reps = params["repetitions"] | 2;
        const char* direction = params["direction"] | "yes";
        nodHead(reps, direction);
        sendResponse(cmd, "completed");
    }
    else if (strcmp(cmd, "BLINK_EYES") == 0) {
        int reps = params["repetitions"] | 3;
        blinkEyes(reps);
        sendResponse(cmd, "completed");
    }
    else if (strcmp(cmd, "DANCE") == 0) {
        int duration = params["duration"] | 5;
        dance(duration);
        sendResponse(cmd, "completed");
    }
    else if (strcmp(cmd, "RESET_POSITION") == 0) {
        resetPosition();
        sendResponse(cmd, "completed");
    }
    else if (strcmp(cmd, "EMERGENCY_STOP") == 0) {
        emergencyStop();
        sendResponse(cmd, "stopped");
    }
    else if (strcmp(cmd, "GET_STATUS") == 0) {
        getStatus();
    }
    else {
        sendError("Unknown command");
    }
}

// ============ Pohybové funkce ============

void moveServo(int id, int angle, int speed) {
    if (id < 0 || id >= NUM_SERVOS) return;

    angle = constrain(angle, 0, 180);

    int duration = map(speed, 0, 100, 2000, 200);
    smoothMove(id, angle, duration);

    servoPositions[id] = angle;
}

void waveHand(int reps, const char* speed) {
    int delayTime = getDelayFromSpeed(speed);

    for (int i = 0; i < reps; i++) {
        smoothMove(0, 150, delayTime/2);  // Ruka nahoru
        delay(100);
        smoothMove(0, 90, delayTime/2);   // Ruka dolů
        delay(100);
    }
}

void nodHead(int reps, const char* direction) {
    int servoId = (strcmp(direction, "yes") == 0) ? 2 : 3;
    int up = (strcmp(direction, "yes") == 0) ? 110 : 110;
    int down = (strcmp(direction, "yes") == 0) ? 70 : 70;

    for (int i = 0; i < reps; i++) {
        smoothMove(servoId, up, 300);
        delay(100);
        smoothMove(servoId, down, 300);
        delay(100);
    }

    // Vrať zpět
    smoothMove(servoId, 90, 300);
}

void blinkEyes(int reps) {
    // Pokud máš LED očí, ovládej je tady
    // Tady jen simulace s built-in LED
    for (int i = 0; i < reps; i++) {
        digitalWrite(LED_PIN, HIGH);
        delay(100);
        digitalWrite(LED_PIN, LOW);
        delay(200);
    }
}

void dance(int duration) {
    unsigned long startTime = millis();

    while (millis() - startTime < duration * 1000) {
        // Náhodné pohyby
        smoothMove(0, random(60, 120), 300);   // Pravá ruka
        smoothMove(1, random(60, 120), 300);   // Levá ruka
        smoothMove(2, random(70, 110), 200);   // Hlava

        delay(400);
    }

    resetPosition();
}

void resetPosition() {
    for (int i = 0; i < NUM_SERVOS; i++) {
        smoothMove(i, servoHome[i], 500);
    }
}

void emergencyStop() {
    // Zastaví všechna serva na aktuální pozici
    for (int i = 0; i < NUM_SERVOS; i++) {
        servos[i].write(servoPositions[i]);
    }
}

void getStatus() {
    docOut.clear();
    docOut["cmd"] = "GET_STATUS";
    docOut["status"] = "online";
    docOut["uptime"] = millis();

    JsonArray positions = docOut.createNestedArray("servo_positions");
    for (int i = 0; i < NUM_SERVOS; i++) {
        positions.add(servoPositions[i]);
    }

    serializeJson(docOut, Serial);
    Serial.println();
}

// ============ Pomocné funkce ============

void smoothMove(int servoId, int targetAngle, int duration) {
    if (servoId < 0 || servoId >= NUM_SERVOS) return;

    int currentAngle = servoPositions[servoId];
    int diff = targetAngle - currentAngle;
    int steps = abs(diff);

    if (steps == 0) return;

    int stepDelay = duration / steps;
    stepDelay = constrain(stepDelay, 10, 100);

    int direction = (diff > 0) ? 1 : -1;

    for (int i = 0; i < steps; i++) {
        currentAngle += direction;
        servos[servoId].write(currentAngle);
        delay(stepDelay);
    }

    servoPositions[servoId] = targetAngle;
}

int getDelayFromSpeed(const char* speed) {
    if (strcmp(speed, "slow") == 0) return 1000;
    if (strcmp(speed, "fast") == 0) return 300;
    return 500;  // normal
}

void sendResponse(const char* cmd, const char* status) {
    docOut.clear();
    docOut["cmd"] = cmd;
    docOut["status"] = status;
    docOut["timestamp"] = millis();

    serializeJson(docOut, Serial);
    Serial.println();
}

void sendError(const char* message) {
    docOut.clear();
    docOut["error"] = message;
    docOut["timestamp"] = millis();

    serializeJson(docOut, Serial);
    Serial.println();
}
