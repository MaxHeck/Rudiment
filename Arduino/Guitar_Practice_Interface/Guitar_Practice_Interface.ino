#include <LiquidCrystal.h>
  const int rs = 2,
            en = 3,
            d4 = 6,
            d5 = 7,
            d6 = 8,
            d7 = 9;

LiquidCrystal lcd(rs, en, d4, d5, d6, d7);
String key = "";
int tempo = 40;
float period = 60000UL/tempo;
const int buzzerPin = 13;
int i = 0;


void setup() {
  
  Serial.begin(9600);
  lcd.begin(16, 2);
  pinMode(buzzerPin, OUTPUT);
  }

void loop() {
lcd.setCursor(0, 0);
key = "Ab";
lcd.print("Fundamentals");
delay(1000);
lcd.setCursor(0, 0);
lcd.print("Ab Major Scale");
delay(1000);
lcd.setCursor(0, 1);
lcd.print("start from root");
delay(2000);
lcd.clear();
lcd.setCursor(0, 0);
lcd.print("Get Ready...");
delay(2500);

lcd.clear();
lcd.print("Ab scale (Root)");
lcd.setCursor(0, 1);
delay(200);
lcd.print("40 bpm...");
delay(period);
lcd.setCursor(9,1);
lcd.print("2");
tone(buzzerPin, 1000);
delay(50);
noTone(buzzerPin);
delay(period - 50);
lcd.setCursor(11,1);
lcd.print("3");
tone(buzzerPin, 1000);
delay(50);
noTone(buzzerPin);
delay(period - 50);
lcd.setCursor(13,1);
lcd.print("4");
tone(buzzerPin, 1000);
delay(50);
noTone(buzzerPin);
delay(period - 50);

i = 0;

while(i<40){
lcd.setCursor(9, 1);
lcd.print("        ");
lcd.setCursor(9,1);
lcd.write(byte(255));
tone(buzzerPin, 1000);
delay(50);
noTone(buzzerPin);
delay(period - 50);
lcd.setCursor(11,1);
lcd.write(byte(255));
tone(buzzerPin, 1000);
delay(50);
noTone(buzzerPin);
delay(period - 50);
lcd.setCursor(13,1);
lcd.write(byte(255));
tone(buzzerPin, 1000);
delay(50);
noTone(buzzerPin);
delay(period - 50);
lcd.setCursor(15,1);
lcd.write(byte(255));
tone(buzzerPin, 1000);
delay(50);
noTone(buzzerPin);
i++;
delay(period - 50);

}









}
