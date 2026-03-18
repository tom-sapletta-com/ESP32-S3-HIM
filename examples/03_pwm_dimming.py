from machine import Pin, PWM
import time

led = PWM(Pin(2), freq=1000)  # 1kHz PWM

print("PWM dimming example")

while True:
    # Fade in
    for duty in range(0, 1024, 16):
        led.duty(duty)
        time.sleep(0.02)
    
    # Fade out
    for duty in range(1023, -1, -16):
        led.duty(duty)
        time.sleep(0.02)
