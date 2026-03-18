#!/bin/bash
# ESP32-S3 Upload Script
# Usage: ./scripts/upload.sh [file] [port]

FILE=${1:-src/main.py}
PORT=${2:-/dev/ttyACM1}

echo "Uploading $FILE to ESP32-S3 on $PORT..."

# Check if file exists
if [ ! -f "$FILE" ]; then
    echo "Error: File $FILE not found!"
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

# Upload file
rshell --port "$PORT" --buffer-size 32 cp "$FILE" /pyboard/main.py

echo "Upload complete!"
echo "Reset board to run the program"
