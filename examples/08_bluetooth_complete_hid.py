"""
ESP32-S3 Complete Bluetooth HID Demo
====================================

This example demonstrates both Bluetooth HID mouse and keyboard.
Mouse circle with clicks, then keyboard ABCD typing.

Hardware:
- ESP32-S3-Zero board
- Bluetooth support (built-in)

Behavior:
1. Draws 100px circle with alternating clicks
2. Types ABCD keys
3. Repeats continuously

Upload:
make test-bluetooth-hid
# Or: make upload-bluetooth-hid
"""

from machine import Pin
import bluetooth
import ble_hid
from ble_hid import Mouse, Keyboard
import time
import math

# Initialize Bluetooth
ble = bluetooth.BLE()
hid = ble_hid.HID()
mouse = Mouse(hid)
keyboard = Keyboard(hid)

# Advertise HID device (combined mouse + keyboard)
advertisement = ble_hid.Advertisement(0x2A00)  # HID Service
advertisement.appearance = 0x03C1  # Keyboard appearance (primary)
ble.gap_advertise(100, advertisement)  # Advertise every 100ms

print("=== ESP32-S3 Complete Bluetooth HID Demo ===")
print("📱 Connect your computer to this HID device")
print("🖱️ Mouse circle + ⌨️ Keyboard ABCD")
print("")

def draw_circle():
    """Draw 100px circle with clicks"""
    center_x, center_y = 400, 300
    radius = 100
    steps = 36
    
    print(f"🖱️ Drawing {steps}-point circle with clicks...")
    
    # Move to center first
    mouse.move(center_x, center_y)
    time.sleep(0.5)
    
    for i in range(steps):
        angle = (2 * math.pi * i) / steps
        x = int(center_x + radius * math.cos(angle))
        y = int(center_y + radius * math.sin(angle))
        
        # Move to position
        if i == 0:
            mouse.move(x - center_x, y - center_y)
        else:
            prev_angle = (2 * math.pi * (i-1)) / steps
            prev_x = int(center_x + radius * math.cos(prev_angle))
            prev_y = int(center_y + radius * math.sin(prev_angle))
            mouse.move(x - prev_x, y - prev_y)
        
        # Click pattern
        if i % 3 == 0:
            mouse.click(Mouse.LEFT_BUTTON)
            print(f"Point {i+1}: ({x}, {y}) ← LEFT")
        elif i % 3 == 1:
            mouse.click(Mouse.RIGHT_BUTTON)
            print(f"Point {i+1}: ({x}, {y}) → RIGHT")
        else:
            print(f"Point {i+1}: ({x}, {y})")
        
        time.sleep(0.1)  # Delay between points
    
    print("🎯 Mouse circle complete!")

def type_abcd():
    """Type ABCD keys"""
    keys = ['A', 'B', 'C', 'D']
    
    print("⌨️ Typing ABCD...")
    for key in keys:
        keyboard.press(key)
        time.sleep(0.1)
        keyboard.release_all()
        print(f"  Typed: {key}")
        time.sleep(0.2)
    
    print("✅ Keyboard demo complete!")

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
        cycle_count = 0
        while True:
            cycle_count += 1
            print(f"\n=== HID Cycle {cycle_count} ===")
            
            # Mouse demo
            print("1. 🖱️ Mouse Demo:")
            draw_circle()
            time.sleep(1)
            
            # Keyboard demo
            print("2. ⌨️ Keyboard Demo:")
            type_abcd()
            time.sleep(1)
            
            print(f"🎉 Cycle {cycle_count} complete!")
            print("⏳ Waiting 2 seconds before next cycle...")
            time.sleep(2)
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print("🔄 Resetting...")
        time.sleep(3)

if __name__ == "__main__":
    main()
