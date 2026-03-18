# Quick Start Guide

## 🚀 5-Minute Setup

### Option 1: Using Makefile (Recommended)
```bash
# Complete setup in one command
make quickstart

# Or step by step
make setup      # Setup Python environment
make flash      # Flash firmware
make upload     # Upload program
make monitor    # Monitor output
```

### Option 2: Using Scripts
```bash
# 1. Setup environment
python3 -m venv esp32-env
source esp32-env/bin/activate
pip install esptool rshell

# 2. Flash firmware
./scripts/flash.sh

# 3. Upload program
./scripts/upload.sh src/main.py

# 4. Monitor output
./scripts/monitor.sh
```

### Option 3: Manual Commands
```bash
# 1. Connect Board
# Plug ESP32-S3 board via USB
# Verify connection: lsusb | grep -i espressif

# 2. Setup Environment
python3 -m venv esp32-env
source esp32-env/bin/activate
pip install esptool rshell

# 3. Flash Firmware (one-time)
ls /dev/ttyACM*  # Check available ports
esptool --chip esp32s3 --port /dev/ttyACM1 erase-flash
esptool --chip esp32s3 --port /dev/ttyACM1 write-flash -z 0x0 ESP32_GENERIC_S3-20251209-v1.27.0.bin

# 4. Upload Program
rshell --port /dev/ttyACM1 --buffer-size 32 cp src/main.py /pyboard/main.py

# 5. Test
./scripts/monitor.sh
# Or access REPL
rshell --port /dev/ttyACM1 --buffer-size 32 repl
# Press Ctrl+D to reset and see LED blink
```

## 📁 Project Structure
```
ESP32-S3-HIM/
├── Makefile                # Build automation
├── docs/                   # Documentation
│   └── documentation.md    # Full technical guide
├── esp32-env/              # Python virtual environment
├── examples/               # Example programs
│   ├── 01_led_blink.py     # LED blink example
│   ├── 02_button_control.py # Button control
│   ├── 03_pwm_dimming.py   # PWM dimming
│   └── README.md           # Examples overview
├── scripts/                # Utility scripts
│   ├── flash.sh            # Flash firmware
│   ├── upload.sh           # Upload files
│   ├── monitor.sh          # Monitor serial
│   └── README.md           # Scripts documentation
├── src/                    # Source code
│   ├── main.py             # Basic LED blink
│   ├── continuous_blink.py # Continuous LED blink
│   ├── test_blink.py       # Test blink (10 blinks)
│   └── README.md           # Source documentation
├── ESP32_GENERIC_S3-20251209-v1.27.0.bin  # MicroPython firmware
├── QUICKSTART.md           # This file
├── README.md               # Project overview
└── CHANGELOG.md            # Project changes
```

## ⚡ Common Commands
```bash
# List files on board
rshell --port /dev/ttyACM1 --buffer-size 32 ls /pyboard

# Upload file
rshell --port /dev/ttyACM1 --buffer-size 32 cp file.py /pyboard/

# Download file
rshell --port /dev/ttyACM1 --buffer-size 32 cp /pyboard/file.py .

# Remove file
rshell --port /dev/ttyACM1 --buffer-size 32 rm /pyboard/file.py

# REPL access
rshell --port /dev/ttyACM1 --buffer-size 32 repl
```

## 🔧 Troubleshooting
- **No port found**: Check USB cable, try different port, run `ls /dev/ttyACM*`
- **Flash fails**: Hold BOOT + press RESET, try different port (`/dev/ttyACM0`)
- **No REPL**: Press RESET button, check baud rate (115200), add `--buffer-size 32`
- **Connection issues**: Use `--buffer-size 32` with rshell commands
- **Board not responding**: Check board power, press RESET button

## 📚 Full Documentation
See `docs/documentation.md` for complete API reference and examples.

## 🎯 Quick Examples

### Using Makefile (Recommended)
```bash
# Complete workflow
make quickstart

# Upload different programs
make upload              # Upload main.py
make upload-continuous   # Upload continuous blink
make upload-test         # Upload test blink
make test-led            # Upload LED example

# Development
make dev                 # Upload and monitor
make monitor             # Monitor only
make repl                # Access REPL
```

### Using Scripts
```bash
# Upload LED blink example
./scripts/upload.sh examples/01_led_blink.py

# Upload continuous blink
./scripts/upload.sh src/continuous_blink.py

# Upload test blink
./scripts/upload.sh src/test_blink.py

# Monitor output
./scripts/monitor.sh

# Complete workflow
./scripts/flash.sh
./scripts/upload.sh src/main.py
./scripts/monitor.sh
```

### Manual Commands
```bash
# Upload files manually
source esp32-env/bin/activate
rshell --port /dev/ttyACM1 --buffer-size 32 cp src/main.py /pyboard/main.py
rshell --port /dev/ttyACM1 --buffer-size 32 cp src/continuous_blink.py /pyboard/main.py
```
