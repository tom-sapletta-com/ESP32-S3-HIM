"""
ESP32-S3-Zero Keyboard ABCD Demo
================================

Simple keyboard demo - types ABCD repeatedly

Upload:
make upload-keyboard-abcd
"""

import usb_hid
import time

# Initialize USB HID
usb_hid.enable()
keyboard = usb_hid.Keyboard()

print("=== Keyboard ABCD Demo ===")
print("Typing ABCD repeatedly...")
print("")

def type_abcd():
    """Type ABCD keys"""
    keys = ['A', 'B', 'C', 'D']
    
    for key in keys:
        keyboard.press(key)
        time.sleep(0.1)
        keyboard.release_all()
        print(f"Typed: {key}")
        time.sleep(0.2)

def main():
    try:
        time.sleep(2)  # Wait for USB
        
        while True:
            type_abcd()
            time.sleep(1)  # Pause between cycles
            print("---")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
