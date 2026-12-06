const int buttonPin = 2;
const int ledPin    = 9;
const byte levels[] = {0, 50, 100, 150, 255};
const int levelsCount = sizeof(levels) / sizeof(levels[0]);
const unsigned long debounceDelay = 30;

int currentLevel = 0;
int lastReading = LOW;
int buttonState = LOW;
unsigned long lastChangeTime = 0;

void setup() {
  pinMode(buttonPin, INPUT);
  pinMode(ledPin, OUTPUT);
  analogWrite(ledPin, levels[currentLevel]);
}

void loop() {
  int reading = digitalRead(buttonPin);
  if (reading != lastReading) {
    lastChangeTime = millis();
  }
  if (millis() - lastChangeTime > debounceDelay) {
    if (reading != buttonState) {
      buttonState = reading;
      if (buttonState == HIGH) {
        currentLevel++;
        if (currentLevel >= levelsCount) {
          currentLevel = 0;
        }
        analogWrite(ledPin, levels[currentLevel]);
      }
    }
  }
  lastReading = reading;
}
