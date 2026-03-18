from machine import Pin
import time

led = Pin(2, Pin.OUT)
button = Pin(0, Pin.IN, Pin.PULL_UP)

print("Press button to toggle LED")

led_state = 0
while True:
    if button.value() == 0:  # Button pressed
        led_state = not led_state
        led.value(led_state)
        print(f"LED: {'ON' if led_state else 'OFF'}")
        time.sleep(0.3)  # Debounce
    time.sleep(0.05)
