"""
ESP32-S3-Zero Complete HID Demo
===============================

This example demonstrates both mouse and keyboard control.
Draws circle with mouse clicks, then types ABCD.

Hardware:
- ESP32-S3-Zero board
- USB-C connection (acts as USB mouse + keyboard)

Behavior:
1. Draws 100px circle with alternating clicks
2. Types ABCD keys
3. Repeats continuously

Upload:
make test-mouse-keyboard
# Or: make upload-mouse-keyboard
"""

from machine import Pin
import usb_hid
import time
import math

# Initialize USB HID
usb_hid.enable()
mouse = usb_hid.Mouse()
keyboard = usb_hid.Keyboard()

print("=== ESP32-S3 Complete HID Demo ===")
print("Mouse circle + Keyboard ABCD")
print("")

def draw_circle():
    """Draw 100px circle with clicks"""
    center_x, center_y = 400, 300
    radius = 100
    steps = 36
    
    print(f"Drawing {steps}-point circle with clicks...")
    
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
            mouse.click(mouse.MOUSE_LEFT)
            print(f"Point {i+1}: ({x}, {y}) ← LEFT")
        elif i % 3 == 1:
            mouse.click(mouse.MOUSE_RIGHT)
            print(f"Point {i+1}: ({x}, {y}) → RIGHT")
        else:
            print(f"Point {i+1}: ({x}, {y})")
        
        time.sleep(0.1)
    
    print("Mouse circle complete!")

def type_abcd():
    """Type ABCD keys"""
    keys = ['A', 'B', 'C', 'D']
    
    print("Typing ABCD...")
    for key in keys:
        keyboard.press(key)
        time.sleep(0.1)
        keyboard.release_all()
        print(f"  Typed: {key}")
        time.sleep(0.2)
    
    print("Keyboard demo complete!")

def main():
    try:
        # Wait for USB initialization
        time.sleep(2)
        
        cycle_count = 0
        while True:
            cycle_count += 1
            print(f"\n=== Cycle {cycle_count} ===")
            
            # Mouse demo
            print("1. Mouse Demo:")
            draw_circle()
            time.sleep(1)
            
            # Keyboard demo
            print("2. Keyboard Demo:")
            type_abcd()
            time.sleep(1)
            
            print(f"Cycle {cycle_count} complete!")
            print("Waiting 2 seconds before next cycle...")
            time.sleep(2)
            
    except Exception as e:
        print(f"Error: {e}")
        print("Resetting...")
        time.sleep(3)

if __name__ == "__main__":
    main()
