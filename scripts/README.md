# ESP32-S3-HIM Scripts

This directory contains utility scripts for ESP32-S3 development.

## Available Scripts

### flash.sh
Flash MicroPython firmware to ESP32-S3 board.

```bash
# Flash on default port (/dev/ttyACM1)
./scripts/flash.sh

# Flash on specific port
./scripts/flash.sh /dev/ttyACM0
```

### upload.sh
Upload Python file to ESP32-S3 board.

```bash
# Upload main.py
./scripts/upload.sh

# Upload specific file
./scripts/upload.sh src/continuous_blink.py

# Upload to specific port
./scripts/upload.sh src/main.py /dev/ttyACM0
```

### monitor.sh
Monitor serial output from ESP32-S3 board.

```bash
# Monitor default port
./scripts/monitor.sh

# Monitor specific port
./scripts/monitor.sh /dev/ttyACM0
```

## Requirements

- Python virtual environment: `esp32-env/`
- Tools installed: esptool, rshell
- Board connected via USB

## Usage Examples

### Complete Setup Workflow
```bash
# 1. Flash firmware
./scripts/flash.sh

# 2. Upload program
./scripts/upload.sh src/main.py

# 3. Monitor output
./scripts/monitor.sh
```

### Quick Testing
```bash
# Upload and test LED blink
./scripts/upload.sh src/continuous_blink.py
./scripts/monitor.sh
```

## Troubleshooting

- **Permission denied**: Run `chmod +x scripts/*.sh`
- **Port not found**: Check USB connection and run `ls /dev/ttyACM*`
- **Command not found**: Activate virtual environment first
