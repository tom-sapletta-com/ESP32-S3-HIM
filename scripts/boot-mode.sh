#!/bin/bash
# ESP32-S3 Boot Mode Helper
# Usage: ./scripts/boot-mode.sh [port]

PORT=${1:-/dev/ttyACM1}

echo "ESP32-S3 Boot Mode Helper"
echo "========================="
echo ""
echo "This script helps you enter boot mode for flashing."
echo ""

# Check if port exists
if [ ! -c "$PORT" ]; then
    echo "Error: Port $PORT not found!"
    echo "Available ports:"
    ls /dev/ttyACM* 2>/dev/null || echo "No ACM ports found"
    exit 1
fi

echo "Instructions for entering boot mode:"
echo "1. Hold BOOT button (keep it pressed)"
echo "2. Press RESET button"
echo "3. Release BOOT button"
echo "4. Board is now in boot mode"
echo ""
echo "Physical button locations on ESP32-S3-Zero:"
echo "- BOOT button: Usually labeled 'BOOT' or 'IO0'"
echo "- RESET button: Usually labeled 'RESET' or 'RST'"
echo ""

# Try to detect if board is in boot mode
echo "Checking if board is in boot mode..."
source esp32-env/bin/activate 2>/dev/null || . esp32-env/bin/activate

if esptool --chip esp32s3 --port "$PORT" --before no_reset chip_id 2>/dev/null; then
    echo "✅ Board is in boot mode! Ready for flashing."
    echo ""
    echo "You can now run:"
    echo "  make flash-bypass"
    echo "  ./scripts/flash.sh $PORT"
    echo ""
    echo "Flash commands:"
    echo "  make flash-bypass              # Flash firmware"
    echo "  make upload                    # Upload main.py"
    echo "  make monitor                   # Monitor output"
else
    echo "❌ Board is NOT in boot mode."
    echo ""
    echo "Please follow the instructions:"
    echo "1. Hold BOOT button"
    echo "2. Press RESET button"  
    echo "3. Release BOOT button"
    echo "4. Run this script again: ./scripts/boot-mode.sh"
    echo ""
    echo "Alternative: Try manual flash with boot mode:"
    echo "  make flash-manual"
fi
