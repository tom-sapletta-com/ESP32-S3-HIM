"""
ESP32-S3 Bluetooth Mouse Circle Example
========================================

This example demonstrates Bluetooth HID mouse control.
Draws a 100px circle with left and right mouse clicks.

Hardware:
- ESP32-S3-Zero board
- Bluetooth support (built-in)

Behavior:
- Moves mouse in 100px circle (36 points)
- Alternates between left and right clicks
- Repeats continuously

Upload:
make test-bluetooth-mouse
# Or: make upload-bluetooth-mouse
"""

from machine import Pin
import bluetooth
import ble_hid
from ble_hid import Mouse
import time
import math

# Initialize Bluetooth
ble = bluetooth.BLE()
hid = ble_hid.HID()
mouse = Mouse(hid)

# Advertise mouse device
advertisement = ble_hid.Advertisement(0x2A00)  # HID Service
advertisement.appearance = 0x03C2  # Mouse appearance
ble.gap_advertise(100, advertisement)  # Advertise every 100ms

print("=== ESP32-S3 Bluetooth Mouse Demo ===")
print("📱 Connect your computer to this mouse device")
print("🖱️ Will draw 100px circle with alternating clicks...")
print("")

def draw_circle_with_clicks():
    """Draw 100px circle with left and right clicks"""
    center_x, center_y = 400, 300  # Screen center
    radius = 100                    # 100px radius
    steps = 36                      # Points in circle
    
    print(f"🖱️ Drawing {steps}-point circle...")
    print(f"📍 Center: ({center_x}, {center_y}), Radius: {radius}px")
    
    # Move to starting position
    mouse.move(center_x, center_y)
    time.sleep(0.5)
    
    for i in range(steps):
        # Calculate circle position
        angle = (2 * math.pi * i) / steps
        x = int(center_x + radius * math.cos(angle))
        y = int(center_y + radius * math.sin(angle))
        
        # Move to position
        if i == 0:
            # First move from center
            mouse.move(x - center_x, y - center_y)
        else:
            # Relative move from previous position
            prev_angle = (2 * math.pi * (i-1)) / steps
            prev_x = int(center_x + radius * math.cos(prev_angle))
            prev_y = int(center_y + radius * math.sin(prev_angle))
            mouse.move(x - prev_x, y - prev_y)
        
        # Click pattern
        if i % 2 == 0:
            # Even points: left click
            mouse.click(Mouse.LEFT_BUTTON)
            print(f"Point {i+1}/{steps}: ({x}, {y}) ← LEFT CLICK")
        else:
            # Odd points: right click
            mouse.click(Mouse.RIGHT_BUTTON)
            print(f"Point {i+1}/{steps}: ({x}, {y}) → RIGHT CLICK")
        
        time.sleep(0.15)  # Delay between points
    
    print("🎯 Circle complete!")

def main():
    try:
        # Wait for Bluetooth to initialize
        time.sleep(2)
        
        # Wait for connection or timeout
        print("⏳ Waiting for Bluetooth connection...")
        connection_timeout = 30
        for i in range(connection_timeout):
            if ble.connected():
                print("✅ Connected to computer!")
                break
            print(f"⏳ Waiting... {i+1}/{connection_timeout}s")
            time.sleep(1)
        else:
            print("⚠️ No connection, continuing anyway...")
        
        # Continuous demo
        while True:
            draw_circle_with_clicks()
            time.sleep(2)  # Pause between circles
            print("--- Starting new circle ---")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print("🔄 Resetting in 3 seconds...")
        time.sleep(3)

if __name__ == "__main__":
    main()
