// Лабораторная работа №3. Аналоговый ввод-вывод, COM-порт
// Вариант 5: команды B/F переключают режим яркости и режим частоты мигания
// Потенциометр на A0, светодиод на D9

const int potPin = A0;
const int ledPin = 9;
const long blinkHalfMax = 1000;
const long blinkHalfMin = 50;
const unsigned long reportPeriod = 500;

enum Mode { MODE_BRIGHTNESS, MODE_BLINK };
Mode mode = MODE_BRIGHTNESS;

bool ledOn = false;
unsigned long lastToggle = 0;
unsigned long lastReport = 0;

void setMode(Mode newMode) {
  mode = newMode;
  if (mode == MODE_BRIGHTNESS) {
    Serial.println(F("Mode: BRIGHTNESS (potentiometer sets brightness)"));
  } else {
    ledOn = true;
    digitalWrite(ledPin, HIGH);
    lastToggle = millis();
    Serial.println(F("Mode: BLINK (potentiometer sets blink frequency)"));
  }
}

void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
  Serial.println(F("Lab 3, variant 5. Commands: B - brightness mode, F - blink frequency mode"));
  setMode(MODE_BRIGHTNESS);
}

void loop() {
  while (Serial.available() > 0) {
    char c = Serial.read();
    if (c == 'B' || c == 'b') {
      setMode(MODE_BRIGHTNESS);
    } else if (c == 'F' || c == 'f') {
      setMode(MODE_BLINK);
    } else if (c != '\n' && c != '\r' && c != ' ') {
      Serial.print(F("Unknown command: "));
      Serial.println(c);
      Serial.println(F("Use B (brightness) or F (blink frequency)"));
    }
  }

  int raw = analogRead(potPin);
  int pwm = map(raw, 0, 1023, 0, 255);
  long half = map(raw, 0, 1023, blinkHalfMax, blinkHalfMin);

  if (mode == MODE_BRIGHTNESS) {
    analogWrite(ledPin, pwm);
  } else if (millis() - lastToggle >= (unsigned long)half) {
    lastToggle = millis();
    ledOn = !ledOn;
    digitalWrite(ledPin, ledOn ? HIGH : LOW);
  }

  if (millis() - lastReport >= reportPeriod) {
    lastReport = millis();
    Serial.print(F("pot = "));
    Serial.print(raw);
    Serial.print(F(" ("));
    Serial.print(raw * 5.0 / 1023.0, 2);
    Serial.print(F(" V), "));
    if (mode == MODE_BRIGHTNESS) {
      Serial.print(F("brightness PWM = "));
      Serial.println(pwm);
    } else {
      Serial.print(F("blink frequency = "));
      Serial.print(1000.0 / (2.0 * half), 1);
      Serial.println(F(" Hz"));
    }
  }
}
