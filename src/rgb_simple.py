from machine import Pin
import time

# WS2812 RGB LED on GPIO 21 - Simple on/off test
# Note: This is basic control, not full color control

rgb_led = Pin(21, Pin.OUT)

print("WS2812 RGB LED simple test - GPIO 21")
print("This will toggle the RGB LED on/off")
print("Note: Full color control requires neopixel library")

# Simple on/off pattern
while True:
    rgb_led.value(1)  # Turn RGB LED on
    print("RGB LED: ON")
    time.sleep(1)
    
    rgb_led.value(0)  # Turn RGB LED off
    print("RGB LED: OFF")
    time.sleep(1)
