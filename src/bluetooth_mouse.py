"""
ESP32-S3 Bluetooth HID Mouse Demo
==================================

This program demonstrates Bluetooth HID mouse control.
Moves mouse in 100px circle with left/right clicks.

Hardware:
- ESP32-S3-Zero board
- Bluetooth support (built-in)

Behavior:
- Creates BLE HID mouse device
- Draws 100px circle with alternating clicks
- Repeats continuously

Upload:
make test-bluetooth-mouse
"""

import bluetooth
import ble_hid
from ble_hid import Mouse
import time
import math

print("=== ESP32-S3 Bluetooth HID Mouse Demo ===")
print("Creating BLE mouse device...")

# Initialize Bluetooth
ble = bluetooth.BLE()
hid = ble_hid.HID()
mouse = Mouse(hid)

# Advertise mouse device
def advertise_mouse():
    # Mouse HID advertisement
    advertisement = ble_hid.Advertisement(0x2A00)  # HID Service
    advertisement.appearance = 0x03C2  # Mouse appearance
    ble.gap_advertise(100, advertisement)  # Advertise every 100ms

print("✅ BLE mouse device created")
print("📱 Connect your computer to this mouse device")

def draw_circle():
    """Draw 100px circle with clicks"""
    center_x, center_y = 400, 300  # Screen center
    radius = 100                    # 100px radius
    steps = 36                      # Points in circle
    
    print(f"🖱️ Drawing {steps}-point circle...")
    print(f"📍 Center: ({center_x}, {center_y}), Radius: {radius}px")
    
    # Move to center first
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
        
        time.sleep(0.2)  # Delay between points
    
    # Return to center
    mouse.move(-x + center_x, -y + center_y)
    print("🎯 Circle complete! Returned to center")

def main():
    try:
        # Start advertising
        advertise_mouse()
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
            print(f"\n=== Mouse Cycle {cycle_count} ===")
            
            draw_circle()
            time.sleep(2)  # Pause between circles
            print("--- Starting new circle ---")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print("🔄 Resetting in 3 seconds...")
        time.sleep(3)

if __name__ == "__main__":
    main()
