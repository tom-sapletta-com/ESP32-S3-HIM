"""
ESP32-S3 Bluetooth Keyboard ABCD Example
=========================================

This example demonstrates Bluetooth HID keyboard control.
Types ABCD keys repeatedly.

Hardware:
- ESP32-S3-Zero board
- Bluetooth support (built-in)

Behavior:
- Types A, B, C, D keys sequentially
- 0.3 second delay between keys
- 1 second pause between cycles
- Repeats continuously

Upload:
make test-bluetooth-keyboard
# Or: make upload-bluetooth-keyboard
"""

from machine import Pin
import bluetooth
import ble_hid
from ble_hid import Keyboard
import time

# Initialize Bluetooth
ble = bluetooth.BLE()
hid = ble_hid.HID()
keyboard = Keyboard(hid)

# Advertise keyboard device
advertisement = ble_hid.Advertisement(0x2A00)  # HID Service
advertisement.appearance = 0x03C1  # Keyboard appearance
ble.gap_advertise(100, advertisement)  # Advertise every 100ms

print("=== ESP32-S3 Bluetooth Keyboard Demo ===")
print("📱 Connect your computer to this keyboard device")
print("⌨️ Will type ABCD repeatedly...")
print("")

def type_abcd():
    """Type ABCD keys with delays"""
    keys = ['A', 'B', 'C', 'D']
    
    print("⌨️ Typing sequence:")
    for key in keys:
        keyboard.press(key)
        time.sleep(0.1)  # Hold key briefly
        keyboard.release_all()
        print(f"  Typed: {key}")
        time.sleep(0.3)  # Delay between keys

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
        
        # Continuous typing demo
        cycle_count = 0
        while True:
            cycle_count += 1
            print(f"--- Cycle {cycle_count} ---")
            type_abcd()
            time.sleep(1)  # Pause between cycles
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print("🔄 Resetting in 3 seconds...")
        time.sleep(3)

if __name__ == "__main__":
    main()
