# ESP32-S3-HIM Project

## 🎯 Project Overview
This project demonstrates how to detect, flash, and program an ESP32-S3 board (Waveshare ESP32-S3-Zero) with MicroPython.

## 📋 Setup Complete
- ✅ Board detected on `/dev/ttyACM1`
- ✅ MicroPython firmware v1.27.0 flashed
- ✅ Basic LED blink example uploaded

## 🔧 Hardware Details
- **Board**: Waveshare ESP32-S3-Zero
- **Chip**: ESP32-S3 (QFN56) revision v0.2
- **Features**: Wi-Fi, BT 5 (LE), Dual Core + LP Core, 240MHz
- **Memory**: 4MB Flash, 2MB PSRAM
- **MAC**: 1c:db:d4:86:20:54

## 💻 Software Setup
- Python virtual environment: `esp32-env/`
- Tools installed: esptool, rshell
- Firmware: MicroPython v1.27.0 for ESP32-S3

## 🚀 Quick Start

### Option 1: Using Makefile (Recommended)
```bash
# Complete setup
make quickstart

# Or step by step
make setup      # Setup environment
make flash      # Flash firmware
make upload     # Upload program
make monitor    # Monitor output
```

### Option 2: Using Scripts
```bash
# 1. Flash firmware
./scripts/flash.sh

# 2. Upload program
./scripts/upload.sh src/main.py

# 3. Monitor output
./scripts/monitor.sh
```

### Option 3: Manual Commands
```bash
# Setup environment
python3 -m venv esp32-env
source esp32-env/bin/activate
pip install esptool rshell

# Flash and upload
esptool --chip esp32s3 --port /dev/ttyACM1 write-flash -z 0x0 ESP32_GENERIC_S3-20251209-v1.27.0.bin
rshell --port /dev/ttyACM1 --buffer-size 32 cp src/main.py /pyboard/main.py
```

## 📁 Project Structure
```
ESP32-S3-HIM/
├── Makefile                # Build automation
├── docs/                   # Documentation
│   └── documentation.md   # Complete technical guide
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
│   ├── continuous_blink.py # Continuous blink
│   ├── test_blink.py       # Test blink (10x)
│   └── README.md           # Source documentation
├── esp32-env/              # Python virtual environment
├── QUICKSTART.md           # 5-minute setup guide
├── CHANGELOG.md            # Project changes
├── LICENSE                 # Apache License 2.0
└── README.md               # This file
```

## 📚 Documentation
- **Quick Start**: See `QUICKSTART.md` for rapid setup
- **Full Documentation**: See `docs/documentation.md` for comprehensive guide
- **Examples**: See `examples/README.md` for code examples
- **Scripts**: See `scripts/README.md` for utility scripts
- **Source**: See `src/README.md` for source code guide

## 🛠️ Makefile Commands

### Development Workflow
```bash
make help          # Show all commands
make quickstart    # Complete setup (setup + flash + upload)
make dev           # Upload and monitor
```

### Common Commands
```bash
make setup         # Setup Python environment
make flash         # Flash firmware
make upload        # Upload main.py
make monitor       # Monitor serial output
make repl          # Access REPL
make reset         # Reset board
```

### Testing
```bash
make test-blink    # Upload test blink
make test-continuous # Upload continuous blink
make test-led      # Upload LED example
```

### Utilities
```bash
make info          # Show board info
make list-files    # List files on board
make check         # Check project structure
make clean         # Clean environment
```

### Custom Uploads
```bash
make upload-continuous  # Upload continuous_blink.py
make upload-test        # Upload test_blink.py
make upload-<filename>  # Upload any src/<filename>.py
```

## 🔌 Pin Configuration
- LED connected to GPIO 2 (built-in LED)
- USB-Serial/JTAG mode for programming

## License

Apache License 2.0 - see [LICENSE](LICENSE) for details.

## Author

Created by **Tom Sapletta** - [tom@sapletta.com](mailto:tom@sapletta.com)
