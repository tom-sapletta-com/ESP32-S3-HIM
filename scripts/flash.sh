#!/bin/bash
# ESP32-S3 Flash Script
# Usage: ./scripts/flash.sh [port]

PORT=${1:-/dev/ttyACM1}
FIRMWARE="ESP32_GENERIC_S3-20251209-v1.27.0.bin"

echo "Flashing ESP32-S3 on $PORT..."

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

# Activate virtual environment
source esp32-env/bin/activate

# Erase flash
echo "Erasing flash..."
esptool --chip esp32s3 --port "$PORT" erase-flash

# Flash firmware
echo "Flashing firmware..."
esptool --chip esp32s3 --port "$PORT" write-flash -z 0x0 "$FIRMWARE"

echo "Flash complete!"
