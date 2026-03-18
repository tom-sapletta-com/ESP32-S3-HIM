from machine import Pin
import time

led = Pin(2, Pin.OUT)

print("LED blink program started")

# Blink 10 times then stop
for i in range(10):
    led.value(1)
    print(f"Blink {i+1} - ON")
    time.sleep(0.5)
    led.value(0)
    print(f"Blink {i+1} - OFF")
    time.sleep(0.5)

print("LED blink test complete")
