# ESP32-S3-HIM Project

![img.png](img.png)

## 🎯 Project Overview
This project demonstrates how to detect,
flash, and program an ESP32-S3 board 
(Waveshare ESP32-S3-Zero) with MicroPython.

### Board 
![img_1.png](img_1.png)
[ESP32-S3-Zero - Waveshare Wiki](https://www.waveshare.com/wiki/ESP32-S3-Zero)

> 1\. **ESP32-S3FH4R2 Dual-core processor**: Up to 240MHz operating frequency  
> 2\. **USB Type-C port**: For program download and debugging  
> 3\. **ME6217C33M5G**: Low dropout linear regulator with a maximum output current of 800mA  
> 4\. **WS2812 colorful RGB LED**  
> 5\. **2.4G ceramic antenna**  
> 6\. **BOOT button**: Press it and then press the RESET button to enter download mode  
> 7\. **RESET button**  
> 8\. **ESP32-S3FH4R2 pins**

### [LED](https://files.waveshare.com/wiki/ESP32-S3-Zero/XL-0807RGBC-WS2812B.pdf)
ESP32-S3-Zero uses GPIO21 to connect with WS2812 RGB
![img_2.png](img_2.png)


## 📋 Setup Complete
- ✅ Board detected on `/dev/ttyACM1`
- ✅ MicroPython firmware v1.27.0 flashed
- ✅ Basic LED blink example uploaded

## 🔧 Hardware Details
- **Board**: Waveshare ESP32-S3-Zero
- **Chip**: ESP32-S3 (QFN56) revision v0.2
- **Features**: Wi-Fi, BT 5 (LE), Dual Core + LP Core, 240MHz
- **Memory**: 4MB Flash, 2MB PSRAM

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
- **Troubleshooting**: See `docs/troubleshooting.md` for common issues
- **Makefile Guide**: See `docs/makefile.md` for Makefile commands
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
make flash-manual  # Show manual flash instructions
```

### Troubleshooting
```bash
make flash-manual  # Manual flash instructions
make reset         # Reset board
make info          # Check board status
make check         # Verify setup
```

### Custom Uploads
```bash
make upload-continuous  # Upload continuous_blink.py
make upload-test        # Upload test_blink.py
make upload-<filename>  # Upload any src/<filename>.py
```

## 🔌 Pin Configuration
- **Built-in LED**: GPIO 2 (currently used in examples)
- **WS2812 RGB LED**: GPIO 21 (requires neopixel library for full color)
- **USB-Serial/JTAG**: Programming mode
- **BOOT button**: Enter download mode with RESET
- **RESET button**: Reset board

## License

Apache License 2.0 - see [LICENSE](LICENSE) for details.

## Author

Created by **Tom Sapletta** - [tom@sapletta.com](mailto:tom@sapletta.com)
