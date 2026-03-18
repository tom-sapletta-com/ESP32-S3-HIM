"""
ESP32-S3 Simple Bluetooth Keyboard
===================================

Simple BLE keyboard demo - types ABCD repeatedly

Upload:
make test-bluetooth-keyboard-simple
"""

import bluetooth
import ble_hid
from ble_hid import Keyboard
import time

# Initialize Bluetooth
ble = bluetooth.BLE()
hid = ble_hid.HID()
keyboard = Keyboard(hid)

# Advertise keyboard
ble.gap_advertise(100, ble_hid.Advertisement(0x2A00))

print("=== Simple BLE Keyboard Demo ===")
print("📱 Connect to this keyboard device")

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
        time.sleep(2)  # Wait for connection
        
        while True:
            type_abcd()
            time.sleep(1)  # Pause between cycles
            print("---")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
