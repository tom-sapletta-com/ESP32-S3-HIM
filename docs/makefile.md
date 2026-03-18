# Makefile Documentation

The ESP32-S3-HIM project includes a comprehensive Makefile to simplify development workflows.

## 🚀 Quick Start

### Complete Setup
```bash
make quickstart    # Setup, flash, and upload in one command
```

### Basic Workflow
```bash
make setup         # Setup Python environment
make flash         # Flash firmware
make upload        # Upload main.py
make monitor       # Monitor serial output
```

## 📋 Command Categories

### Setup Commands
- `make setup` - Setup Python virtual environment
- `make clean` - Clean virtual environment
- `make check` - Check project structure

### Firmware Commands
- `make flash` - Flash MicroPython firmware
- `make erase` - Erase flash memory

### Development Commands
- `make upload` - Upload main.py to board
- `make upload-<file>` - Upload specific file (e.g., `make upload-continuous`)
- `make monitor` - Monitor serial output
- `make repl` - Access REPL
- `make dev` - Upload and monitor

### Testing Commands
- `make test-blink` - Upload test blink (10 iterations)
- `make test-continuous` - Upload continuous blink
- `make test-led` - Upload LED blink example

### Utility Commands
- `make list-files` - List files on board
- `make reset` - Reset board
- `make info` - Show board information

### Documentation Commands
- `make docs` - Open documentation
- `make help` - Show all commands

## 🔧 Configuration

### Port Configuration
```bash
# Default port
make upload

# Custom port
PORT=/dev/ttyACM0 make upload
```

### Environment Variables
- `PORT` - Serial port (default: `/dev/ttyACM1`)
- `FIRMWARE` - Firmware file (default: `ESP32_GENERIC_S3-20251209-v1.27.0.bin`)
- `PYTHON` - Python executable (default: `python3`)
- `VENV` - Virtual environment directory (default: `esp32-env`)

## 📝 Examples

### Development Session
```bash
# Start development
make dev

# Upload new code
make upload-continuous

# Monitor output
make monitor

# Reset board
make reset
```

### Testing Different Programs
```bash
# Test basic blink
make test-blink

# Test continuous blink
make test-continuous

# Test LED example
make test-led

# Monitor results
make monitor
```

### Project Maintenance
```bash
# Check everything is working
make check

# Show board info
make info

# List files on board
make list-files

# Clean up
make clean
```

## 🎯 Advanced Usage

### Custom Upload Patterns
```bash
# Upload any file from src/
make upload-myscript

# This uploads src/myscript.py to /pyboard/main.py
```

### Development Workflow
```bash
# 1. Setup new project
make setup

# 2. Flash firmware (one-time)
make flash

# 3. Development cycle
make upload-continuous  # Upload code
make monitor            # Test
# Edit code...
make upload-continuous  # Upload again
make monitor            # Test again
```

### Batch Operations
```bash
# Flash and upload in sequence
make flash upload

# Upload multiple files
make upload-main && make upload-continuous

# Test all examples
make test-led && make test-blink && make test-continuous
```

## 🔍 Troubleshooting

### Common Issues
```bash
# Check if board is connected
make info

# Check project structure
make check

# Reset board if stuck
make reset

# Clean and restart
make clean setup
```

### Port Issues
```bash
# Try different port
PORT=/dev/ttyACM0 make upload

# Check available ports
ls /dev/ttyACM*
```

### Environment Issues
```bash
# Recreate environment
make clean setup

# Check if tools are installed
source esp32-env/bin/activate
which esptool rshell
```

## 📚 Integration

### With IDEs
Most IDEs can run Makefile commands:
- VS Code: Run `make upload` in terminal
- PyCharm: Create run configuration for Make
- Vim: `:!make upload`

### With Git Hooks
```bash
# Pre-commit hook example
#!/bin/sh
make check
```

### With CI/CD
```yaml
# GitHub Actions example
- name: Setup
  run: make setup
  
- name: Test
  run: make test-blink
```

## 🎖️ Best Practices

1. **Always use `make quickstart` for new setups**
2. **Use `make dev` for development cycles**
3. **Run `make check` before committing**
4. **Use specific upload commands: `make upload-<file>`**
5. **Monitor with `make monitor` after uploads**
6. **Use `make info` to troubleshoot connection issues**

## 🆘 Help

```bash
# Show all available commands
make help

# Get help for specific command
make help-<command>  # (if implemented)

# Check Makefile syntax
make -n <command>    # Dry run
```
