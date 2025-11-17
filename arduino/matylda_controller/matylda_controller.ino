/**
 * Matylda Controller - Arduino/STM32 Firmware
 *
 * Přijímá JSON příkazy přes UART a ovládá serva/motory
 *
 * Hardwarové zapojení - 20 servomotorů:
 * HLAVA & KRK:
 * - Servo 0: Krk pan (otáčení)
 * - Servo 1: Krk tilt (naklápění)
 *
 * PRAVÁ RUKA (5 servos):
 * - Servo 2: Pravé rameno (vertikální)
 * - Servo 3: Pravé rameno (rotace)
 * - Servo 4: Pravý loket
 * - Servo 5: Pravé zápěstí (rotace)
 * - Servo 6: Pravá ruka (sevření)
 *
 * LEVÁ RUKA (5 servos):
 * - Servo 7: Levé rameno (vertikální)
 * - Servo 8: Levé rameno (rotace)
 * - Servo 9: Levý loket
 * - Servo 10: Levé zápěstí (rotace)
 * - Servo 11: Levá ruka (sevření)
 *
 * PRAVÁ NOHA (4 servos):
 * - Servo 12: Pravý bok (vpřed/vzad)
 * - Servo 13: Pravý bok (do stran)
 * - Servo 14: Pravé koleno
 * - Servo 15: Pravý kotník
 *
 * LEVÁ NOHA (4 servos):
 * - Servo 16: Levý bok (vpřed/vzad)
 * - Servo 17: Levý bok (do stran)
 * - Servo 18: Levé koleno
 * - Servo 19: Levý kotník
 */

#include <ArduinoJson.h>
#include <Servo.h>

// Konfigurace
#define NUM_SERVOS 20
#define BAUD_RATE 115200
#define LED_PIN LED_BUILTIN

// Serva
Servo servos[NUM_SERVOS];
// Piny podle schématu (upravit podle skutečného zapojení)
int servoPins[NUM_SERVOS] = {
  2, 3, 4, 5, 6, 7, 8, 9, 10, 11,    // Servos 0-9
  12, 13, 22, 23, 24, 25, 26, 27, 28, 29  // Servos 10-19
};

// Výchozí pozice pro jednotlivé serva (90° = střed pro většinu)
int servoHome[NUM_SERVOS] = {
  90, 90,           // Krk
  90, 90, 90, 90, 90,   // Pravá ruka
  90, 90, 90, 90, 90,   // Levá ruka
  90, 90, 90, 90,       // Pravá noha
  90, 90, 90, 90        // Levá noha
};

int servoPositions[NUM_SERVOS];  // Aktuální pozice (naplní se při startu)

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

// Nové pokročilé funkce
void walkForward(int steps);
void walkBackward(int steps);
void turnLeft(int angle);
void turnRight(int angle);
void sitDown();
void standUp();
void raiseArms();
void lowerArms();

// Pomocné
int getDelayFromSpeed(const char* speed);
void smoothMove(int servoId, int targetAngle, int duration);


void setup() {
    Serial.begin(BAUD_RATE);

    pinMode(LED_PIN, OUTPUT);

    // Inicializuj serva postupně, aby nedošlo k přetížení napájení
    for (int i = 0; i < NUM_SERVOS; i++) {
        servos[i].attach(servoPins[i]);
        servos[i].write(servoHome[i]);
        servoPositions[i] = servoHome[i];
        delay(50);  // Kratší delay kvůli většímu počtu serv
    }

    // Signalizuj ready
    digitalWrite(LED_PIN, HIGH);
    delay(200);
    digitalWrite(LED_PIN, LOW);
    delay(200);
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
    else if (strcmp(cmd, "WALK_FORWARD") == 0) {
        int steps = params["steps"] | 5;
        walkForward(steps);
        sendResponse(cmd, "completed");
    }
    else if (strcmp(cmd, "WALK_BACKWARD") == 0) {
        int steps = params["steps"] | 5;
        walkBackward(steps);
        sendResponse(cmd, "completed");
    }
    else if (strcmp(cmd, "TURN_LEFT") == 0) {
        int angle = params["angle"] | 90;
        turnLeft(angle);
        sendResponse(cmd, "completed");
    }
    else if (strcmp(cmd, "TURN_RIGHT") == 0) {
        int angle = params["angle"] | 90;
        turnRight(angle);
        sendResponse(cmd, "completed");
    }
    else if (strcmp(cmd, "SIT_DOWN") == 0) {
        sitDown();
        sendResponse(cmd, "completed");
    }
    else if (strcmp(cmd, "STAND_UP") == 0) {
        standUp();
        sendResponse(cmd, "completed");
    }
    else if (strcmp(cmd, "RAISE_ARMS") == 0) {
        raiseArms();
        sendResponse(cmd, "completed");
    }
    else if (strcmp(cmd, "LOWER_ARMS") == 0) {
        lowerArms();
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
        // Pravá ruka (servo 2 = rameno, 4 = loket)
        smoothMove(2, 45, delayTime/2);   // Rameno nahoru
        smoothMove(4, 45, delayTime/3);   // Loket nahnutý
        delay(100);
        smoothMove(4, 120, delayTime/3);  // Mávání loket
        delay(100);
        smoothMove(4, 45, delayTime/3);
        delay(100);

        // Vrátit zpět
        smoothMove(2, 90, delayTime/2);
        smoothMove(4, 90, delayTime/3);
        delay(200);
    }
}

void nodHead(int reps, const char* direction) {
    // Servo 0 = krk pan, Servo 1 = krk tilt
    int servoId = (strcmp(direction, "yes") == 0) ? 1 : 0;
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
        // Náhodné pohyby rukou
        smoothMove(2, random(60, 120), 300);   // Pravé rameno
        smoothMove(4, random(60, 120), 300);   // Pravý loket
        smoothMove(7, random(60, 120), 300);   // Levé rameno
        smoothMove(9, random(60, 120), 300);   // Levý loket

        // Hlava
        smoothMove(0, random(70, 110), 200);   // Krk pan
        smoothMove(1, random(70, 110), 200);   // Krk tilt

        // Lehký pohyb nohou pro stabilitu
        smoothMove(12, random(85, 95), 400);
        smoothMove(16, random(85, 95), 400);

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

// ============ Nové pokročilé funkce ============

void walkForward(int steps) {
    // Základní chůze vpřed
    for (int i = 0; i < steps; i++) {
        // Krok pravou nohou
        smoothMove(12, 70, 300);  // Pravý bok vpřed
        smoothMove(14, 100, 300); // Pravé koleno ohnutí
        smoothMove(16, 110, 300); // Levý bok vzad pro vyváženíst
        delay(200);
        smoothMove(14, 90, 300);  // Pravé koleno zpět

        // Krok levou nohou
        smoothMove(16, 70, 300);  // Levý bok vpřed
        smoothMove(18, 100, 300); // Levé koleno ohnutí
        smoothMove(12, 110, 300); // Pravý bok vzad pro vyvážení
        delay(200);
        smoothMove(18, 90, 300);  // Levé koleno zpět
    }
    resetPosition();
}

void walkBackward(int steps) {
    // Chůze vzad
    for (int i = 0; i < steps; i++) {
        // Krok pravou nohou vzad
        smoothMove(12, 110, 300); // Pravý bok vzad
        smoothMove(14, 100, 300); // Pravé koleno ohnutí
        delay(200);
        smoothMove(14, 90, 300);

        // Krok levou nohou vzad
        smoothMove(16, 110, 300); // Levý bok vzad
        smoothMove(18, 100, 300); // Levé koleno ohnutí
        delay(200);
        smoothMove(18, 90, 300);
    }
    resetPosition();
}

void turnLeft(int angle) {
    int steps = angle / 30;  // Přibližně 30° za krok

    for (int i = 0; i < steps; i++) {
        smoothMove(13, 110, 300); // Pravý bok do strany
        smoothMove(17, 70, 300);  // Levý bok do strany
        delay(300);
        smoothMove(13, 90, 300);
        smoothMove(17, 90, 300);
        delay(200);
    }
}

void turnRight(int angle) {
    int steps = angle / 30;

    for (int i = 0; i < steps; i++) {
        smoothMove(13, 70, 300);  // Pravý bok do strany
        smoothMove(17, 110, 300); // Levý bok do strany
        delay(300);
        smoothMove(13, 90, 300);
        smoothMove(17, 90, 300);
        delay(200);
    }
}

void sitDown() {
    // Pokrčit kolena a snížit se
    smoothMove(14, 130, 500); // Pravé koleno
    smoothMove(18, 130, 500); // Levé koleno
    smoothMove(15, 70, 500);  // Pravý kotník
    smoothMove(19, 70, 500);  // Levý kotník

    // Ruce dolů
    smoothMove(2, 120, 500);
    smoothMove(7, 120, 500);
}

void standUp() {
    // Narovnat kolena
    smoothMove(14, 90, 500);
    smoothMove(18, 90, 500);
    smoothMove(15, 90, 500);
    smoothMove(19, 90, 500);

    // Základní pozice rukou
    resetPosition();
}

void raiseArms() {
    // Zvedni obě ruce nahoru
    smoothMove(2, 45, 600);   // Pravé rameno
    smoothMove(4, 45, 600);   // Pravý loket
    smoothMove(7, 45, 600);   // Levé rameno
    smoothMove(9, 45, 600);   // Levý loket
}

void lowerArms() {
    // Ruce dolů
    smoothMove(2, 120, 600);
    smoothMove(4, 90, 600);
    smoothMove(7, 120, 600);
    smoothMove(9, 90, 600);
}
