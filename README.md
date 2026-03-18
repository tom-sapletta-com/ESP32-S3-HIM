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

## 🚀 Usage
1. Activate environment: `source esp32-env/bin/activate`
2. Upload files: `rshell --port /dev/ttyACM1 cp file.py /pyboard/file.py`
3. Access REPL: `rshell --port /dev/ttyACM1 repl`

## 📁 Files
- `main.py` - Basic LED blink example (GPIO 2)
- `ESP32_GENERIC_S3-20251209-v1.27.0.bin` - MicroPython firmware
- `docs/documentation.md` - Complete technical documentation
- `QUICKSTART.md` - 5-minute setup guide
- `examples/` - Collection of example programs

## 📚 Documentation
- **Quick Start**: See `QUICKSTART.md` for rapid setup
- **Full Documentation**: See `docs/documentation.md` for comprehensive guide
- **Examples**: See `examples/README.md` for code examples

## 🔌 Pin Configuration
- LED connected to GPIO 2 (built-in LED)
- USB-Serial/JTAG mode for programming

## License

Apache License 2.0 - see [LICENSE](LICENSE) for details.

## Author

Created by **Tom Sapletta** - [tom@sapletta.com](mailto:tom@sapletta.com)
