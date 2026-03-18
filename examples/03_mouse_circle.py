"""
ESP32-S3-Zero Mouse Circle Example
==================================

This example demonstrates mouse control with ESP32-S3-Zero.
Draws a 100px circle with left and right mouse clicks.

Hardware:
- ESP32-S3-Zero board
- USB-C connection (acts as USB mouse)

Behavior:
- Moves mouse in 100px circle (36 points)
- Alternates between left and right clicks
- Repeats continuously

Upload:
make test-mouse
# Or: make upload-mouse-circle
"""

from machine import Pin
import usb_hid
import time
import math

# Initialize USB HID
usb_hid.enable()
mouse = usb_hid.Mouse()

print("=== ESP32-S3 Mouse Circle Demo ===")
print("Drawing 100px circle with alternating clicks...")
print("")

def draw_circle_with_clicks():
    """Draw 100px circle with left and right clicks"""
    center_x, center_y = 400, 300  # Screen center
    radius = 100                    # 100px radius
    steps = 36                      # Points in circle
    
    print(f"Drawing {steps}-point circle...")
    print(f"Center: ({center_x}, {center_y}), Radius: {radius}px")
    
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
            mouse.click(mouse.MOUSE_LEFT)
            print(f"Point {i+1}/{steps}: ({x}, {y}) ← LEFT CLICK")
        else:
            # Odd points: right click
            mouse.click(mouse.MOUSE_RIGHT)
            print(f"Point {i+1}/{steps}: ({x}, {y}) → RIGHT CLICK")
        
        time.sleep(0.15)  # Delay between points
    
    print("Circle complete!")

def main():
    try:
        # Wait for USB to initialize
        time.sleep(2)
        
        # Continuous demo
        while True:
            draw_circle_with_clicks()
            time.sleep(2)  # Pause between circles
            print("--- Starting new circle ---")
            
    except Exception as e:
        print(f"Error: {e}")
        print("Resetting in 3 seconds...")
        time.sleep(3)

if __name__ == "__main__":
    main()
