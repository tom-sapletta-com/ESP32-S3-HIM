# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.0.4] - 2026-03-18

### Docs
- Update examples/README.md

### Other
- Update Makefile
- Update examples/03_mouse_circle.py
- Update examples/04_keyboard_abcd.py
- Update examples/05_complete_hid.py

## [0.0.3] - 2026-03-18

### Docs
- Update README.md
- Update docs/documentation.md
- Update docs/makefile.md
- Update docs/troubleshooting.md
- Update examples/README.md
- Update scripts/README.md

### Other
- Update Makefile
- Update examples/01_led_blink.py
- Update examples/02_rgb_blink.py
- Update img.png
- Update img_1.png
- Update img_2.png
- Update scripts/boot-mode.sh
- Update scripts/flash.sh
- Update scripts/upload.sh

## [0.0.2] - 2026-03-18

### Docs
- Update CHANGELOG.md
- Update QUICKSTART.md
- Update README.md
- Update scripts/README.md
- Update src/README.md

### Other
- Update .gitignore
- Update Makefile
- Update scripts/flash.sh
- Update scripts/monitor.sh
- Update scripts/upload.sh

## [0.0.1] - 2026-03-18

### Added
- Initial ESP32-S3 project setup
- MicroPython firmware v1.27.0
- Basic LED blink examples
- Complete documentation structure
- Utility scripts for flashing, uploading, monitoring
- **Makefile** with comprehensive build automation

### Documentation
- Complete technical documentation (`docs/documentation.md`)
- Quick start guide (`QUICKSTART.md`) with Makefile options
- Project README with Makefile commands reference
- Examples collection with 3 basic programs
- Scripts documentation
- Source code documentation

### Build System
- **Makefile** with 30+ commands for development workflow
- Automated environment setup (`make setup`)
- One-command quickstart (`make quickstart`)
- Flexible upload patterns (`make upload-<filename>`)
- Board utilities (`make info`, `make reset`, `make check`)
- Development shortcuts (`make dev`, `make monitor`)

### Scripts
- `scripts/flash.sh` - Flash MicroPython firmware
- `scripts/upload.sh` - Upload Python files to board
- `scripts/monitor.sh` - Monitor serial output

### Source Code
- `src/main.py` - Basic LED blink
- `src/continuous_blink.py` - Continuous LED blink with counter
- `src/test_blink.py` - Test blink (10 iterations)

### Examples
- `examples/01_led_blink.py` - LED blink example
- `examples/02_button_control.py` - Button input control
- `examples/03_pwm_dimming.py` - PWM LED dimming

### Project Structure
- Organized source code in `src/` directory
- Utility scripts in `scripts/` directory
- Complete documentation in `docs/` directory
- Examples in `examples/` directory

### Hardware Support
- Waveshare ESP32-S3-Zero board
- USB-Serial/JTAG programming
- GPIO 2 LED control
- Serial communication at 115200 baud

