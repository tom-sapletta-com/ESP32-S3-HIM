from machine import Pin
import time

led = Pin(2, Pin.OUT)

print("LED blink program started")

# Blink continuously
count = 0
while True:
    led.value(1)
    print(f"Blink {count+1} - ON")
    time.sleep(0.5)
    led.value(0)
    print(f"Blink {count+1} - OFF")
    time.sleep(0.5)
    count += 1
