// Лабораторная работа №2, вариант 1: змейка на delay()
// 12 светодиодов на D2..D13, длина змейки LEN = 3, шаг 100 мс

const int FIRST_PIN = 2;
const int N = 12;
const int LEN = 3;
const int STEP_MS = 100;

int head = 0;

void showSnake(int h) {
  for (int i = 0; i < N; i++) {
    bool on = ((h - i + N) % N) < LEN;   // зацикливание
    digitalWrite(FIRST_PIN + i, on ? HIGH : LOW);
  }
}

void setup() {
  for (int i = 0; i < N; i++) pinMode(FIRST_PIN + i, OUTPUT);
}

void loop() {
  showSnake(head);
  head = (head + 1) % N;
  delay(STEP_MS);
}
