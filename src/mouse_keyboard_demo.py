"""
ESP32-S3-Zero Mouse and Keyboard Demo
======================================

This program demonstrates:
- Mouse movement (circle drawing)
- Mouse clicks (left and right)
- Keyboard typing (ABCD)

Hardware:
- ESP32-S3-Zero board
- USB-C connection (acts as USB device)

Behavior:
- Moves mouse in 100px circle
- Clicks left and right mouse buttons
- Types ABCD keys

Upload:
make upload-mouse-keyboard
"""

import usb_hid
import time
import math

# Initialize USB HID
usb_hid.enable()

# Mouse and keyboard devices
mouse = usb_hid.Mouse()
keyboard = usb_hid.Keyboard()

print("=== ESP32-S3 Mouse & Keyboard Demo ===")
print("Starting 100px circle with clicks...")
print("Will type ABCD after mouse demo")
print("")

def draw_circle():
    """Draw 100px circle with mouse"""
    center_x = 400  # Screen center X
    center_y = 300  # Screen center Y
    radius = 100    # 100px radius
    steps = 36      # Points in circle
    
    print(f"Drawing {steps}-point circle...")
    print(f"Center: ({center_x}, {center_y}), Radius: {radius}px")
    
    for i in range(steps):
        # Calculate circle position
        angle = (2 * math.pi * i) / steps
        x = int(center_x + radius * math.cos(angle))
        y = int(center_y + radius * math.sin(angle))
        
        # Move mouse to position
        mouse.move(x - center_x, y - center_y)
        print(f"Point {i+1}/{steps}: ({x}, {y})")
        
        # Click at each point
        if i % 6 == 0:  # Click every 6th point
            mouse.click(mouse.MOUSE_LEFT)
            print("  ← Left click")
            time.sleep(0.2)
        elif i % 6 == 3:  # Right click every 6th point (offset)
            mouse.click(mouse.MOUSE_RIGHT)
            print("  → Right click")
            time.sleep(0.2)
        
        time.sleep(0.1)  # Small delay between movements
    
    # Return to center
    mouse.move(-x + center_x, -y + center_y)
    print("Circle complete! Returned to center")

def type_abcd():
    """Type ABCD keys"""
    print("\nTyping ABCD...")
    
    keys = ['A', 'B', 'C', 'D']
    for key in keys:
        keyboard.press(key)
        time.sleep(0.2)
        keyboard.release_all()
        print(f"Typed: {key}")
        time.sleep(0.3)
    
    print("ABCD typing complete!")

def main():
    try:
        # Wait a moment for USB to be ready
        time.sleep(2)
        
        # Draw circle with mouse
        draw_circle()
        
        # Wait between demos
        time.sleep(1)
        
        # Type with keyboard
        type_abcd()
        
        print("\n=== Demo Complete! ===")
        print("Mouse: Drew 100px circle with clicks")
        print("Keyboard: Typed ABCD")
        print("Ready for next cycle in 3 seconds...")
        
        # Repeat demo
        while True:
            time.sleep(3)
            print("\n--- Starting new cycle ---")
            draw_circle()
            time.sleep(1)
            type_abcd()
            
    except Exception as e:
        print(f"Error: {e}")
        print("Resetting and trying again...")
        time.sleep(1)

if __name__ == "__main__":
    main()
