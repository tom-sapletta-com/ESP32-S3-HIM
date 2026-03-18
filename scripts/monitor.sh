#!/bin/bash
# ESP32-S3 Monitor Script
# Usage: ./scripts/monitor.sh [port]

PORT=${1:-/dev/ttyACM1}

echo "Monitoring ESP32-S3 on $PORT..."
echo "Press Ctrl+C to stop"

# Check if port exists
if [ ! -c "$PORT" ]; then
    echo "Error: Port $PORT not found!"
    echo "Available ports:"
    ls /dev/ttyACM* 2>/dev/null || echo "No ACM ports found"
    exit 1
fi

# Monitor serial output
python3 -c "
import serial
import time

try:
    ser = serial.Serial('$PORT', 115200, timeout=1)
    print('Connected to ESP32-S3. Monitoring output...')
    print('Press Ctrl+C to stop.')
    print('-' * 40)
    
    while True:
        if ser.in_waiting:
            data = ser.read(ser.in_waiting)
            text = data.decode('utf-8', errors='ignore')
            if text.strip():
                print(text, end='')
        time.sleep(0.1)
        
except KeyboardInterrupt:
    print('\\nMonitoring stopped.')
except Exception as e:
    print(f'Error: {e}')
finally:
    ser.close()
"
