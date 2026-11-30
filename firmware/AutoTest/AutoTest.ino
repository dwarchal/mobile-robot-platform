#include <Romi32U4.h>
Romi32U4Motors motors;
Romi32U4Encoders encoders;
Romi32U4Buzzer buzzer;

void step(const char* phase, int16_t l, int16_t r) {
  encoders.getCountsAndResetLeft(); encoders.getCountsAndResetRight();
  motors.setSpeeds(l, r); delay(2000); motors.setSpeeds(0, 0); delay(300);
  Serial.print(phase);
  Serial.print(": L="); Serial.print(encoders.getCountsAndResetLeft());
  Serial.print(" R="); Serial.print(encoders.getCountsAndResetRight());
  Serial.print(" bat_mV="); Serial.println(readBatteryMillivolts());
  delay(1700);
}

void setup() {
  Serial.begin(115200);
  buzzer.playFrequency(880, 150, 12);
  delay(3000);
}

void loop() {
  step("left_fwd",   100,    0);
  step("right_fwd",    0,  100);
  step("both_fwd",   100,  100);
  step("both_back", -100, -100);
  Serial.println("---");
}
