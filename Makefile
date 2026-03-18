# ESP32-S3-HIM Makefile
# Convenient commands for ESP32-S3 development

# Configuration
PORT ?= /dev/ttyACM1
FIRMWARE = ESP32_GENERIC_S3-20251209-v1.27.0.bin
PYTHON = python3
VENV = esp32-env
SRC_DIR = src
SCRIPTS_DIR = scripts

# Default target
.PHONY: help
help: ## Show this help message
	@echo "ESP32-S3-HIM Development Commands"
	@echo "================================"
	@echo ""
	@echo "Setup:"
	@echo "  setup          Setup Python virtual environment"
	@echo "  clean          Clean virtual environment"
	@echo ""
	@echo "Firmware:"
	@echo "  flash          Flash MicroPython firmware"
	@echo "  erase          Erase flash memory"
	@echo ""
	@echo "Development:"
	@echo "  upload         Upload main.py to board"
	@echo "  upload-<file>  Upload specific file to board"
	@echo "  monitor        Monitor serial output"
	@echo "  repl           Access REPL"
	@echo ""
	@echo "Testing:"
	@echo "  test-blink     Upload test blink (10 iterations)"
	@echo "  test-continuous Upload continuous blink"
	@echo "  test-led       Upload LED blink example"
	@echo ""
	@echo "Utilities:"
	@echo "  list-files     List files on board"
	@echo "  reset          Reset board"
	@echo "  info           Show board info"
	@echo ""
	@echo "Documentation:"
	@echo "  docs           Open documentation"
	@echo "  check          Check project structure"

# Setup commands
.PHONY: setup
setup: ## Setup Python virtual environment
	@echo "Setting up Python virtual environment..."
	@if [ ! -d "$(VENV)" ]; then \
		$(PYTHON) -m venv $(VENV); \
	fi
	@echo "Installing required packages..."
	@source $(VENV)/bin/activate && pip install esptool rshell
	@echo "Setup complete!"

.PHONY: clean
clean: ## Clean virtual environment
	@echo "Removing virtual environment..."
	@rm -rf $(VENV)
	@echo "Virtual environment removed"

# Firmware commands
.PHONY: flash
flash: ## Flash MicroPython firmware
	@echo "Flashing firmware to $(PORT)..."
	@source $(VENV)/bin/activate && \
		esptool --chip esp32s3 --port $(PORT) erase-flash && \
		esptool --chip esp32s3 --port $(PORT) write-flash -z 0x0 $(FIRMWARE)
	@echo "Flash complete!"

.PHONY: erase
erase: ## Erase flash memory
	@echo "Erasing flash memory..."
	@source $(VENV)/bin/activate && esptool --chip esp32s3 --port $(PORT) erase-flash
	@echo "Flash erased!"

# Development commands
.PHONY: upload
upload: ## Upload main.py to board
	@echo "Uploading main.py to board..."
	@source $(VENV)/bin/activate && rshell --port $(PORT) --buffer-size 32 cp $(SRC_DIR)/main.py /pyboard/main.py
	@echo "Upload complete!"

.PHONY: upload-continuous
upload-continuous: ## Upload continuous blink to board
	@echo "Uploading continuous blink..."
	@source $(VENV)/bin/activate && rshell --port $(PORT) --buffer-size 32 cp $(SRC_DIR)/continuous_blink.py /pyboard/main.py
	@echo "Upload complete!"

.PHONY: upload-test
upload-test: ## Upload test blink to board
	@echo "Uploading test blink..."
	@source $(VENV)/bin/activate && rshell --port $(PORT) --buffer-size 32 cp $(SRC_DIR)/test_blink.py /pyboard/main.py
	@echo "Upload complete!"

# Pattern rule for uploading any file
upload-%: ## Upload specific file (usage: make upload-<filename>)
	@if [ -f "$(SRC_DIR)/$*.py" ]; then \
		echo "Uploading $*.py to board..."; \
		source $(VENV)/bin/activate && rshell --port $(PORT) --buffer-size 32 cp $(SRC_DIR)/$*.py /pyboard/main.py; \
		echo "Upload complete!"; \
	else \
		echo "File $(SRC_DIR)/$*.py not found!"; \
	fi

.PHONY: monitor
monitor: ## Monitor serial output
	@echo "Monitoring serial output on $(PORT)..."
	@$(SCRIPTS_DIR)/monitor.sh $(PORT)

.PHONY: repl
repl: ## Access REPL
	@echo "Accessing REPL on $(PORT)..."
	@source $(VENV)/bin/activate && rshell --port $(PORT) --buffer-size 32 repl

# Testing commands
.PHONY: test-blink
test-blink: upload-test ## Run test blink
	@echo "Test blink uploaded! Monitor with: make monitor"

.PHONY: test-continuous
test-continuous: upload-continuous ## Run continuous blink
	@echo "Continuous blink uploaded! Monitor with: make monitor"

.PHONY: test-led
test-led: ## Upload LED blink example
	@echo "Uploading LED blink example..."
	@source $(VENV)/bin/activate && rshell --port $(PORT) --buffer-size 32 cp examples/01_led_blink.py /pyboard/main.py
	@echo "Upload complete!"

# Utility commands
.PHONY: list-files
list-files: ## List files on board
	@echo "Files on board:"
	@source $(VENV)/bin/activate && rshell --port $(PORT) --buffer-size 32 ls /pyboard

.PHONY: reset
reset: ## Reset board
	@echo "Resetting board..."
	@source $(VENV)/bin/activate && python3 -c "import serial, time; ser = serial.Serial('$(PORT)', 115200, timeout=1); ser.write(b'\x04'); time.sleep(1); ser.close()"
	@echo "Board reset!"

.PHONY: info
info: ## Show board information
	@echo "Board information:"
	@echo "Port: $(PORT)"
	@echo "Firmware: $(FIRMWARE)"
	@if [ -c "$(PORT)" ]; then \
		echo "Status: Connected"; \
		source $(VENV)/bin/activate && esptool --chip esp32s3 --port $(PORT) chip_id; \
	else \
		echo "Status: Not connected"; \
		echo "Available ports:"; \
		ls /dev/ttyACM* 2>/dev/null || echo "No ACM ports found"; \
	fi

# Documentation commands
.PHONY: docs
docs: ## Open documentation
	@echo "Opening documentation..."
	@if command -v xdg-open >/dev/null 2>&1; then \
		xdg-open docs/documentation.md; \
	elif command -v open >/dev/null 2>&1; then \
		open docs/documentation.md; \
	else \
		echo "Open docs/documentation.md in your browser"; \
	fi

.PHONY: check
check: ## Check project structure
	@echo "Checking project structure..."
	@echo "Required files:"
	@test -f $(FIRMWARE) && echo "  ✓ Firmware: $(FIRMWARE)" || echo "  ✗ Firmware: $(FIRMWARE) not found"
	@test -f $(SRC_DIR)/main.py && echo "  ✓ Source: $(SRC_DIR)/main.py" || echo "  ✗ Source: $(SRC_DIR)/main.py not found"
	@test -d docs && echo "  ✓ Docs: docs/" || echo "  ✗ Docs: docs/ not found"
	@test -d examples && echo "  ✓ Examples: examples/" || echo "  ✗ Examples: examples/ not found"
	@test -d scripts && echo "  ✓ Scripts: scripts/" || echo "  ✗ Scripts: scripts/ not found"
	@test -d $(VENV) && echo "  ✓ Virtual env: $(VENV)/" || echo "  ✗ Virtual env: $(VENV)/ not found"
	@echo ""
	@echo "Ports:"
	@ls /dev/ttyACM* 2>/dev/null || echo "  No ACM ports found"

# Quick workflow commands
.PHONY: quickstart
quickstart: setup flash upload ## Complete quickstart workflow
	@echo "Quickstart complete!"
	@echo "Monitor with: make monitor"

.PHONY: dev
dev: upload monitor ## Upload and monitor
	@echo "Development mode"

# Clean and reset
.PHONY: clean-all
clean-all: clean ## Clean everything
	@echo "Full clean complete!"

# Default to help if no target specified
.DEFAULT_GOAL := help

# Include custom makefile if exists
-include Makefile.local
