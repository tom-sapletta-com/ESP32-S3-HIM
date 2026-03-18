"""
ESP32-S3 Basic LED Blink Example
================================

This example demonstrates basic GPIO control by blinking the built-in LED.

Hardware:
- ESP32-S3-Zero board
- Built-in LED connected to GPIO 2

Behavior:
- LED turns ON for 0.5 seconds
- LED turns OFF for 0.5 seconds  
- Repeats indefinitely

Upload:
make test-led
# Or: make upload-led
"""

from machine import Pin
import time

# Initialize GPIO 2 as output for built-in LED
led = Pin(2, Pin.OUT)

print("LED blink example started")
print("Built-in LED (GPIO 2) will blink every 0.5 seconds")

# Main loop - blink LED forever
while True:
    led.value(1)  # Turn LED ON
    print("LED: ON")
    time.sleep(0.5)  # Wait 0.5 seconds
    
    led.value(0)  # Turn LED OFF
    print("LED: OFF")
    time.sleep(0.5)  # Wait 0.5 seconds
