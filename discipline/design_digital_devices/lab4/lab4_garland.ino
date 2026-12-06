/*
Лабораторная работа №4. Гирлянда с кнопочным управлением и мелодией
KEY1 (пин D2)  - переключение режима гирлянды (прерывание INT0);
KEY2 (пин D12) - включение/выключение звука (прерывание PCINT0);
буззер (D5)    - играет мелодию, пока звук включен.
*/

const uint8_t KEY1_PIN   = 2;    // с прерыванием INT0
const uint8_t KEY2_PIN   = 12;   // с прерыванием по изменению уровня (PCINT4)
const uint8_t BUZZER_PIN = 5;
const uint8_t LEDS[]     = {4, 8, 9, A2};
const uint8_t LED_COUNT  = sizeof(LEDS) / sizeof(LEDS[0]);

const unsigned long DEBOUNCE_MS = 30;

struct Button {
  uint8_t pin;
  volatile unsigned long lastEdge;  // момент последнего изменения уровня
  volatile bool changed;            // признак самого изменения
  bool state;                       // подтвержденное состояние кнопки
};

Button key1 = {KEY1_PIN, 0, false, false};
Button key2 = {KEY2_PIN, 0, false, false};

void isrKey1() {
  key1.lastEdge = millis();
  key1.changed = true;
}

// Прерывание группы пинов D8..D13
ISR(PCINT0_vect) {
  key2.lastEdge = millis();
  key2.changed = true;
}

// Возвращает true при нажатии кнопки
bool buttonPressed(Button &b) {
  noInterrupts();
  bool ch = b.changed;
  unsigned long le = b.lastEdge;
  interrupts();

  if (!ch || millis() - le < DEBOUNCE_MS) return false;

  noInterrupts();
  if (b.lastEdge != le) {            // за это время пришел новый фронт (дребезг)
    interrupts();
    return false;
  }
  b.changed = false;
  interrupts();

  bool now = digitalRead(b.pin);
  if (now != b.state) {
    b.state = now;
    return now == HIGH;              // нажатие, не отпускание
  }
  return false;
}

// ---------- Режимы гирлянды ----------
const uint8_t MODES = 4;
const char* const MODE_NAMES[MODES] = {
  "running light", "bouncing light", "alternate blink", "all blink"
};
const unsigned long STEP_MS = 200;   // время кадра

uint8_t mode = 0;
unsigned long step = 0;
unsigned long lastStep = 0;

void setLeds(uint8_t mask) {         // бит i маски включает светодиод i
  for (uint8_t i = 0; i < LED_COUNT; i++) {
    digitalWrite(LEDS[i], (mask >> i) & 1);
  }
}

void showFrame() {
  switch (mode) {
    case 0:                          // бегущий огонь с зацикливанием
      setLeds(1 << (step % LED_COUNT));
      break;
    case 1: {                        // огонь движется туда обратно
      uint8_t p = step % (2 * LED_COUNT - 2);
      uint8_t idx = (p < LED_COUNT) ? p : (2 * LED_COUNT - 2 - p);
      setLeds(1 << idx);
      break;
    }
    case 2:                          // четные - нечетные
      setLeds((step % 2 == 0) ? 0b0101 : 0b1010);
      break;
    case 3:                          // все мигают одновременно
      setLeds((step % 2 == 0) ? 0b1111 : 0b0000);
      break;
  }
}

void updateGarland() {
  if (millis() - lastStep >= STEP_MS) {
    lastStep = millis();
    showFrame();
    step++;
  }
}

// ---------- Мелодия Jingle Bells ----------
const int NOTE_C4 = 262, NOTE_D4 = 294, NOTE_E4 = 330, NOTE_F4 = 349, NOTE_G4 = 392;
const int REST = 0;

const int melody[] = {
  NOTE_E4, NOTE_E4, NOTE_E4,
  NOTE_E4, NOTE_E4, NOTE_E4,
  NOTE_E4, NOTE_G4, NOTE_C4, NOTE_D4, NOTE_E4,
  NOTE_F4, NOTE_F4, NOTE_F4, NOTE_F4,
  NOTE_F4, NOTE_E4, NOTE_E4, NOTE_E4, NOTE_E4,
  NOTE_E4, NOTE_D4, NOTE_D4, NOTE_E4, NOTE_D4, NOTE_G4,
  REST
};
const uint8_t beats[] = {
  2, 2, 4,
  2, 2, 4,
  2, 2, 3, 1, 8,
  2, 2, 3, 1,
  2, 2, 2, 1, 1,
  2, 2, 2, 2, 4, 4,
  4
};
const uint8_t NOTES = sizeof(melody) / sizeof(melody[0]);
const unsigned long UNIT_MS = 150;

bool soundOn = true;
uint8_t noteIndex = 0;
unsigned long nextNoteAt = 0;

void updateMelody() {
  if (!soundOn) return;
  if ((long)(millis() - nextNoteAt) >= 0) {
    unsigned long d = beats[noteIndex] * UNIT_MS;
    if (melody[noteIndex] != REST) {
      tone(BUZZER_PIN, melody[noteIndex], d * 9 / 10);   // нота короче на 10 % для паузы
    }
    nextNoteAt = millis() + d;
    noteIndex = (noteIndex + 1) % NOTES;
  }
}

// Основная программа
void setup() {
  Serial.begin(9600);
  for (uint8_t i = 0; i < LED_COUNT; i++) pinMode(LEDS[i], OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(KEY1_PIN, INPUT);
  pinMode(KEY2_PIN, INPUT);

  attachInterrupt(digitalPinToInterrupt(KEY1_PIN), isrKey1, CHANGE);
  PCICR  |= (1 << PCIE0);            // разрешить прерывания группы PCINT0 (D8..D13)
  PCMSK0 |= (1 << PCINT4);           // только для пина D12

  Serial.println(F("Garland. KEY1 - next mode, KEY2 - sound on/off"));
  Serial.print(F("Mode: "));
  Serial.println(MODE_NAMES[mode]);
}

void loop() {
  if (buttonPressed(key1)) {
    mode = (mode + 1) % MODES;
    step = 0;
    setLeds(0);
    Serial.print(F("KEY1 pressed. Mode: "));
    Serial.println(MODE_NAMES[mode]);
  }

  if (buttonPressed(key2)) {
    soundOn = !soundOn;
    if (soundOn) {
      nextNoteAt = millis();         // мелодия продолжается сразу
    } else {
      noTone(BUZZER_PIN);
    }
    Serial.print(F("KEY2 pressed. Sound: "));
    Serial.println(soundOn ? F("ON") : F("OFF"));
  }

  updateGarland();
  updateMelody();
}
