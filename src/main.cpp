#include <Arduino.h>
#include <NimBLEDevice.h>

void setup() {
  Serial.begin(115200);

  // Inicializa BLE
  NimBLEDevice::init("WatchC3");

  NimBLEAdvertising *advertising = NimBLEDevice::getAdvertising();

  // Dados de advertising
  NimBLEAdvertisementData adv;
  adv.setName("WatchC3");  // 👉 força o nome no pacote
  advertising->setAdvertisementData(adv);

  advertising->setMinInterval(32);   // 20ms
  advertising->setMaxInterval(64);   // 40ms

  advertising->start();

  Serial.println("Advertising WatchC3 iniciado!");
}

void loop() {
  delay(1000);
}