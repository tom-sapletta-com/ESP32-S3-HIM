"""
ESP32-S3-Zero Keyboard ABCD Example
===================================

This example demonstrates keyboard control with ESP32-S3-Zero.
Types ABCD keys repeatedly.

Hardware:
- ESP32-S3-Zero board
- USB-C connection (acts as USB keyboard)

Behavior:
- Types A, B, C, D keys sequentially
- 0.3 second delay between keys
- 1 second pause between cycles
- Repeats continuously

Upload:
make test-keyboard
# Or: make upload-keyboard-abcd
"""

from machine import Pin
import usb_hid
import time

# Initialize USB HID
usb_hid.enable()
keyboard = usb_hid.Keyboard()

print("=== ESP32-S3 Keyboard ABCD Demo ===")
print("Typing ABCD repeatedly...")
print("")

def type_abcd():
    """Type ABCD keys with delays"""
    keys = ['A', 'B', 'C', 'D']
    
    print("Typing sequence:")
    for key in keys:
        keyboard.press(key)
        time.sleep(0.1)  # Hold key briefly
        keyboard.release_all()
        print(f"  Typed: {key}")
        time.sleep(0.3)  # Delay between keys

def main():
    try:
        # Wait for USB to initialize
        time.sleep(2)
        
        # Continuous typing demo
        cycle_count = 0
        while True:
            cycle_count += 1
            print(f"--- Cycle {cycle_count} ---")
            type_abcd()
            time.sleep(1)  # Pause between cycles
            
    except Exception as e:
        print(f"Error: {e}")
        print("Resetting in 3 seconds...")
        time.sleep(3)

if __name__ == "__main__":
    main()
