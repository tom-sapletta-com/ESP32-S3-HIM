"""
ESP32-S3-Zero Simple Mouse Circle
================================

Simple mouse movement demo - draws 100px circle
No keyboard, just mouse movement and clicks

Upload:
make upload-mouse-circle
"""

import usb_hid
import time
import math

# Initialize USB HID
usb_hid.enable()
mouse = usb_hid.Mouse()

print("=== Simple Mouse Circle Demo ===")
print("Drawing 100px circle with clicks...")
print("")

def draw_circle():
    """Draw 100px circle with alternating clicks"""
    center_x, center_y = 400, 300
    radius = 100
    steps = 36
    
    print(f"Drawing {steps}-point circle...")
    
    for i in range(steps):
        angle = (2 * math.pi * i) / steps
        x = int(center_x + radius * math.cos(angle))
        y = int(center_y + radius * math.sin(angle))
        
        # Move to position
        mouse.move(x - center_x if i > 0 else 0, y - center_y if i > 0 else 0)
        
        # Click pattern
        if i % 4 == 0:  # Every 4th point
            mouse.click(mouse.MOUSE_LEFT)
            print(f"Point {i+1}: ({x}, {y}) ← Left click")
        elif i % 4 == 2:  # Every 4th point (offset)
            mouse.click(mouse.MOUSE_RIGHT)
            print(f"Point {i+1}: ({x}, {y}) → Right click")
        else:
            print(f"Point {i+1}: ({x}, {y})")
        
        time.sleep(0.1)
    
    print("Circle complete!")

def main():
    try:
        time.sleep(2)  # Wait for USB
        
        while True:
            draw_circle()
            time.sleep(2)  # Pause between circles
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
