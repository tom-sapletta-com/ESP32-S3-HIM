"""
ESP32-S3 Bluetooth HID Complete Demo
====================================

This program demonstrates both Bluetooth HID mouse and keyboard.
Mouse circle with clicks, then keyboard ABCD typing.

Hardware:
- ESP32-S3-Zero board
- Bluetooth support (built-in)

Behavior:
- Creates BLE HID mouse + keyboard device
- Mouse: 100px circle with left/right clicks
- Keyboard: Types A, B, C, D keys
- Alternates between both functions

Upload:
make test-bluetooth-hid
"""

import bluetooth
import ble_hid
from ble_hid import Mouse, Keyboard
import time
import math

print("=== ESP32-S3 Bluetooth HID Complete Demo ===")
print("Creating BLE mouse + keyboard device...")

# Initialize Bluetooth
ble = bluetooth.BLE()
hid = ble_hid.HID()
mouse = Mouse(hid)
keyboard = Keyboard(hid)

# Advertise HID device (combined mouse + keyboard)
def advertise_hid():
    # Combined HID advertisement
    advertisement = ble_hid.Advertisement(0x2A00)  # HID Service
    advertisement.appearance = 0x03C1  # Keyboard appearance (primary)
    ble.gap_advertise(100, advertisement)  # Advertise every 100ms

print("✅ BLE HID device created")
print("📱 Connect your computer to this HID device")
print("🖱️ Mouse + ⌨️ Keyboard functionality available")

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
        
        time.sleep(0.15)  # Delay between points
    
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
        # Start advertising
        advertise_hid()
        print("🔄 Waiting for connection...")
        
        # Wait for connection or timeout
        connection_timeout = 30
        for i in range(connection_timeout):
            if ble.connected():
                print("✅ Connected to computer!")
                break
            print(f"⏳ Waiting for connection... {i+1}/{connection_timeout}s")
            time.sleep(1)
        else:
            print("⚠️ No connection established, continuing anyway...")
        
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
