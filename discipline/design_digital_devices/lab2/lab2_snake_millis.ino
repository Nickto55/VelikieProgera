// Лабораторная работа №2, вариант 2: змейка на millis()

const int FIRST_PIN = 2;
const int N = 12;
const int LEN = 3;
const unsigned long STEP_MS = 100;

int head = 0;
unsigned long previousMillis = 0;

void showSnake(int h) {
  for (int i = 0; i < N; i++) {
    bool on = ((h - i + N) % N) < LEN;
    digitalWrite(FIRST_PIN + i, on ? HIGH : LOW);
  }
}

void setup() {
  for (int i = 0; i < N; i++) pinMode(FIRST_PIN + i, OUTPUT);
}

void loop() {
  unsigned long currentMillis = millis();
  if (currentMillis - previousMillis >= STEP_MS) {
    previousMillis = currentMillis;
    showSnake(head);
    head = (head + 1) % N;
  }
}
