#!/bin/bash
# ESP32-S3 Flash Script
# Usage: ./scripts/flash.sh [port]

PORT=${1:-/dev/ttyACM1}
FIRMWARE="ESP32_GENERIC_S3-20251209-v1.27.0.bin"

echo "Flashing ESP32-S3 on $PORT..."
echo "IMPORTANT: If flashing fails, hold BOOT button and press RESET"

# Check if firmware exists
if [ ! -f "$FIRMWARE" ]; then
    echo "Error: Firmware file $FIRMWARE not found!"
    exit 1
fi

# Check if port exists
if [ ! -c "$PORT" ]; then
    echo "Error: Port $PORT not found!"
    echo "Available ports:"
    ls /dev/ttyACM* 2>/dev/null || echo "No ACM ports found"
    exit 1
fi

# Check for Espressif device
if ! lsusb | grep -i espressif > /dev/null; then
    echo "Warning: No Espressif device found via USB"
    echo "Check USB connection and try again"
fi

# Activate virtual environment
. esp32-env/bin/activate

# Try different approaches for flashing
echo "Attempting to flash..."
echo "Method 1: Standard flash"

# First try with --no-stub (sometimes helps with protocol errors)
if esptool --chip esp32s3 --port "$PORT" --no-stub erase-flash 2>/dev/null; then
    echo "Flash erased successfully"
    FLASH_SUCCESS=1
else
    echo "Standard erase failed, trying alternative method..."
    FLASH_SUCCESS=0
fi

# Try flashing firmware
if [ $FLASH_SUCCESS -eq 1 ]; then
    if esptool --chip esp32s3 --port "$PORT" --no-stub write-flash -z 0x0 "$FIRMWARE"; then
        echo "Flash complete!"
        echo "Board should restart with MicroPython"
    else
        echo "Flash write failed"
        echo "Try manual boot mode:"
        echo "1. Hold BOOT button"
        echo "2. Press RESET button"
        echo "3. Release BOOT button"
        echo "4. Run: ./scripts/flash.sh $PORT"
        exit 1
    fi
else
    echo "Automatic flash failed. Manual instructions:"
    echo "1. Hold BOOT button"
    echo "2. Press RESET button" 
    echo "3. Release BOOT button"
    echo "4. Run: ./scripts/flash.sh $PORT"
    echo ""
    echo "Alternative: Try different port with:"
    echo "  ./scripts/flash.sh /dev/ttyACM0"
    exit 1
fi
