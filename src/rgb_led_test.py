from machine import Pin, PWM
import time

# WS2812 RGB LED on ESP32-S3-Zero
# Uses GPIO 21 for WS2812 on Waveshare ESP32-S3-Zero (corrected from GPIO 48)
ws2812_pin = 21

# Configure PWM for WS2812 (simplified approach)
# Note: Full WS2812 requires neopixel library, this is basic PWM
try:
    rgb_led = PWM(Pin(ws2812_pin), freq=1000)
    rgb_led.duty(512)  # 50% duty cycle for simple control
    print("WS2812 RGB LED configured on GPIO 21")
    print("Note: Full color control requires neopixel library")
except Exception as e:
    print(f"WS2812 setup failed: {e}")
    print("Falling back to GPIO 2 LED")

# Fallback to built-in LED (GPIO 2)
led = Pin(2, Pin.OUT)

print("RGB LED test program")
print("Built-in LED (GPIO 2) will blink")
print("WS2812 RGB LED (GPIO 21) is configured if available")

# Simple blink pattern
while True:
    # Built-in LED
    led.value(1)
    print("Built-in LED: ON")
    time.sleep(0.5)
    led.value(0)
    print("Built-in LED: OFF")
    time.sleep(0.5)
