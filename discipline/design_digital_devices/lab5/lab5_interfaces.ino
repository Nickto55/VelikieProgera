// Лабораторная работа №5. Цифровые интерфейсы: SPI + I2C + UART
// Вариант 2: индикатор положения аналогового потенциометра
// SPI -> цифровой потенциометр MCP41010 (яркость LED4)
// I2C -> OLED-дисплей SSD1306 128x64 (адрес 0x3C)
// UART -> монитор порта, 9600 бод

#include <SPI.h>
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

const uint8_t POT_PIN = A0;
const uint8_t CS_PIN  = 10;
const uint8_t LED_PIN = A2;

const uint8_t SCREEN_WIDTH  = 128;
const uint8_t SCREEN_HEIGHT = 64;
const uint8_t OLED_ADDR     = 0x3C;

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);

const uint8_t MCP_CMD_WRITE_POT0 = 0x11;
const uint8_t  SAMPLES    = 8;
const uint16_t REFRESH_MS = 100;

int lastCode = -1;
unsigned long lastRefresh = 0;

int readPot() {
  uint16_t sum = 0;
  for (uint8_t i = 0; i < SAMPLES; i++) {
    sum += analogRead(POT_PIN);
  }
  return sum / SAMPLES;
}

void mcpWrite(uint8_t value) {
  SPI.beginTransaction(SPISettings(1000000, MSBFIRST, SPI_MODE0));
  digitalWrite(CS_PIN, LOW);
  SPI.transfer(MCP_CMD_WRITE_POT0);
  SPI.transfer(value);
  digitalWrite(CS_PIN, HIGH);
  SPI.endTransaction();
}

void drawScreen(int raw, uint8_t code, uint8_t percent, float volt) {
  display.clearDisplay();
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.print(F("Potentiometer"));
  display.setTextSize(3);
  display.setCursor(0, 12);
  display.print(percent);
  display.print('%');
  display.setTextSize(1);
  display.setCursor(0, 40);
  display.print(F("ADC:"));
  display.print(raw);
  display.print(F("  U:"));
  display.print(volt, 2);
  display.print('V');
  display.setCursor(0, 49);
  display.print(F("DigPot:"));
  display.print(code);
  display.print(F("/255"));
  display.drawRect(0, 58, SCREEN_WIDTH, 6, SSD1306_WHITE);
  display.fillRect(0, 58, (uint16_t)percent * SCREEN_WIDTH / 100, 6, SSD1306_WHITE);
  display.display();
}

void setup() {
  Serial.begin(9600);
  pinMode(LED_PIN, INPUT);
  pinMode(CS_PIN, OUTPUT);
  digitalWrite(CS_PIN, HIGH);
  SPI.begin();
  if (!display.begin(SSD1306_SWITCHCAPVCC, OLED_ADDR)) {
    Serial.println(F("SSD1306 not found"));
    for (;;) {}
  }
  display.setTextColor(SSD1306_WHITE);
  display.clearDisplay();
  display.display();
}

void loop() {
  int raw = readPot();
  uint8_t code = raw >> 2;
  if (code != lastCode) {
    mcpWrite(code);
    lastCode = code;
  }

  unsigned long now = millis();
  if (now - lastRefresh >= REFRESH_MS) {
    lastRefresh = now;
    uint8_t percent = (uint32_t)raw * 100 / 1023;
    float volt = raw * 5.0 / 1023.0;
    drawScreen(raw, code, percent, volt);
    Serial.print(F("ADC="));
    Serial.print(raw);
    Serial.print(F(" U="));
    Serial.print(volt, 2);
    Serial.print(F("V P="));
    Serial.print(percent);
    Serial.print(F("% DP="));
    Serial.println(code);
  }
}
