// Лабораторная работа №2, вариант 3: змейка на таймере (TimerOne)
#include <TimerOne.h>

const int FIRST_PIN = 2;
const int N = 12;
const int LEN = 3;

volatile int head = 0;

void callback() {
  for (int i = 0; i < N; i++) {
    bool on = ((head - i + N) % N) < LEN;
    digitalWrite(FIRST_PIN + i, on ? HIGH : LOW);
  }
  head = (head + 1) % N;
}

void setup() {
  for (int i = 0; i < N; i++) pinMode(FIRST_PIN + i, OUTPUT);
  Timer1.initialize(100000);          // 100 мс (в микросекундах)
  Timer1.attachInterrupt(callback);
}

void loop() {}
