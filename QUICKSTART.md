# Quick Start Guide

## 🚀 5-Minute Setup

### 1. Connect Board
- Plug ESP32-S3 board via USB
- Verify connection: `lsusb | grep -i espressif`

### 2. Setup Environment
```bash
python3 -m venv esp32-env
source esp32-env/bin/activate
pip install esptool rshell
```

### 3. Flash MicroPython
```bash
# Find port (usually /dev/ttyACM1)
esptool --chip esp32s3 --port /dev/ttyACM1 erase-flash
esptool --chip esp32s3 --port /dev/ttyACM1 write-flash -z 0x0 firmware.bin
```

### 4. Upload Code
```bash
# Upload main.py (auto-runs on boot)
rshell --port /dev/ttyACM1 cp main.py /pyboard/main.py
```

### 5. Test
```bash
# Access REPL
rshell --port /dev/ttyACM1 repl
# Press Ctrl+D to reset and see LED blink
```

## 📁 Project Structure
```
ESP32-S3-HIM/
├── docs/
│   └── documentation.md    # Full documentation
├── esp32-env/              # Python virtual environment
├── main.py                 # LED blink example
├── firmware.bin            # MicroPython firmware
└── README.md               # Project overview
```

## ⚡ Common Commands
```bash
# List files on board
rshell --port /dev/ttyACM1 ls /pyboard

# Upload file
rshell --port /dev/ttyACM1 cp file.py /pyboard/

# Download file
rshell --port /dev/ttyACM1 cp /pyboard/file.py .

# Remove file
rshell --port /dev/ttyACM1 rm /pyboard/file.py

# REPL access
rshell --port /dev/ttyACM1 repl
```

## 🔧 Troubleshooting
- **No port found**: Check USB cable, try different port
- **Flash fails**: Hold BOOT + press RESET
- **No REPL**: Press RESET button, check baud rate

## 📚 Full Documentation
See `docs/documentation.md` for complete API reference and examples.
