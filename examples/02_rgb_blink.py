"""
ESP32-S3 RGB LED Blink Example
==============================

This example demonstrates basic control of the WS2812 RGB LED.

Hardware:
- ESP32-S3-Zero board
- WS2812 RGB LED connected to GPIO 21

Note:
- This is simple on/off control
- For full color control, install neopixel library

Upload:
make test-rgb-simple
# Or: make upload-rgb-simple
"""

from machine import Pin
import time

# Initialize GPIO 21 as output for WS2812 RGB LED
rgb_led = Pin(21, Pin.OUT)

print("RGB LED blink example started")
print("WS2812 RGB LED (GPIO 21) will blink every 1 second")
print("Note: This is simple on/off, not full color control")

# Main loop - blink RGB LED forever
while True:
    rgb_led.value(1)  # Turn RGB LED ON
    print("RGB LED: ON")
    time.sleep(1)  # Wait 1 second
    
    rgb_led.value(0)  # Turn RGB LED OFF
    print("RGB LED: OFF")
    time.sleep(1)  # Wait 1 second
