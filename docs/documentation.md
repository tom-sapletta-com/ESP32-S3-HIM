# ESP32-S3-HIM Documentation

## Table of Contents
1. [Introduction](#introduction)
2. [Hardware Specifications](#hardware-specifications)
3. [Installation Guide](#installation-guide)
4. [Programming Guide](#programming-guide)
5. [Examples](#examples)
6. [Troubleshooting](#troubleshooting)
7. [API Reference](#api-reference)

---

## Introduction

The ESP32-S3-HIM project provides a complete setup for programming the Waveshare ESP32-S3-Zero board with MicroPython. This documentation covers everything from initial setup to advanced programming techniques.

### What is ESP32-S3?

The ESP32-S3 is a powerful microcontroller from Espressif that features:
- Dual-core Xtensa LX7 processor running at 240MHz
- Built-in Wi-Fi and Bluetooth 5 (LE)
- Up to 2MB PSRAM and 4MB flash memory
- USB-Serial/JTAG programming interface
- AI acceleration vector instructions

### Why MicroPython?

MicroPython brings the simplicity of Python programming to microcontrollers, offering:
- Interactive development via REPL
- Extensive library support
- Rapid prototyping capabilities
- Memory-efficient implementation

---

## Hardware Specifications

### Board Details
- **Model**: Waveshare ESP32-S3-Zero
- **Chip**: ESP32-S3 (QFN56) revision v0.2
- **MAC Address**: 1c:db:d4:86:20:54

### Technical Specifications
| Feature | Specification |
|---------|---------------|
| Processor | Dual-core Xtensa LX7 @ 240MHz |
| Memory | 4MB XMC Flash + 2MB AP_3v3 PSRAM |
| Wireless | Wi-Fi 802.11 b/g/n + Bluetooth 5 (LE) |
| USB | USB-Serial/JTAG programming interface |
| GPIO | 45 programmable GPIO pins |
| Crystal | 40MHz |

### Pin Configuration

#### Built-in LED
- **GPIO 2**: Built-in LED (active high)

#### Power Pins
- **3V3**: 3.3V power output
- **GND**: Ground
- **5V**: 5V input (when USB powered)

#### Programming Pins
- **BOOT**: Boot selection pin (hold while resetting for flash mode)
- **RESET**: Reset pin
- **USB**: Programming and serial communication

---

## Installation Guide

### Prerequisites
- Linux/macOS/Windows system
- Python 3.7+ installed
- USB cable for board connection

### Step 1: System Setup

#### Linux
```bash
# Add user to dialout group for serial port access
sudo usermod -a -G dialout $USER
# Logout and login again for changes to take effect
```

#### Windows
Install CP210x or CH340 USB drivers if needed.

### Step 2: Python Environment Setup

```bash
# Create virtual environment
python3 -m venv esp32-env

# Activate environment
source esp32-env/bin/activate  # Linux/macOS
# or
esp32-env\Scripts\activate     # Windows

# Install required tools
pip install esptool rshell
```

### Step 3: Board Detection

#### Linux/macOS
```bash
# List available serial ports
ls /dev/tty* | grep -E "(ACM|USB)"

# Check USB devices
lsusb | grep -i espressif
```

#### Windows
```powershell
# Check Device Manager under "Ports (COM & LPT)"
# or use PowerShell
[System.IO.Ports.SerialPort]::getportnames()
```

### Step 4: Flashing MicroPython

#### Download Firmware
Visit [MicroPython Downloads](https://micropython.org/download/esp32s3/) and download the latest ESP32-S3 firmware.

#### Flash Process
```bash
# Erase flash (one-time setup)
esptool --chip esp32s3 --port /dev/ttyACM1 erase-flash

# Flash firmware
esptool --chip esp32s3 --port /dev/ttyACM1 write-flash -z 0x0 firmware.bin
```

---

## Programming Guide

### File Management with rshell

#### Basic Commands
```bash
# Connect to board
rshell --port /dev/ttyACM1

# List files on board
ls /pyboard

# Copy files to board
cp local_file.py /pyboard/

# Copy files from board
cp /pyboard/file.py local_file.py

# Access REPL
repl
```

#### File Operations
```bash
# Upload main.py (auto-executes on boot)
rshell --port /dev/ttyACM1 cp main.py /pyboard/main.py

# Upload multiple files
rshell --port /dev/ttyACM1 cp *.py /pyboard/

# Remove files
rm /pyboard/file.py
```

### REPL Usage

#### Accessing REPL
```bash
# Interactive REPL
rshell --port /dev/ttyACM1 repl

# Exit REPL: Ctrl+D (soft reset) or Ctrl+X
```

#### REPL Features
- **Tab completion**: Press Tab for autocomplete
- **History**: Use arrow keys for command history
- **Interrupt**: Ctrl+C to stop running program
- **Paste mode**: Ctrl+E for multi-line paste

---

## Examples

### 1. Basic LED Blink

```python
from machine import Pin
import time

# Configure LED pin
led = Pin(2, Pin.OUT)

# Blink pattern
while True:
    led.value(1)  # LED on
    time.sleep(0.5)
    led.value(0)  # LED off
    time.sleep(0.5)
```

### 2. Button Input

```python
from machine import Pin, ADC
import time

# Configure pins
led = Pin(2, Pin.OUT)
button = Pin(0, Pin.IN, Pin.PULL_UP)  # GPIO 0 with pull-up

while True:
    if button.value() == 0:  # Button pressed (active low)
        led.value(1)
    else:
        led.value(0)
    time.sleep(0.1)
```

### 3. Analog Reading

```python
from machine import ADC, Pin
import time

# Configure ADC
adc = ADC(Pin(4))  # GPIO 4 as analog input
adc.width(ADC.WIDTH_12BIT)  # 12-bit resolution (0-4095)
adc.atten(ADC.ATTN_11DB)    # Full input range

while True:
    value = adc.read()
    voltage = value * 3.3 / 4095
    print(f"ADC: {value} ({voltage:.2f}V)")
    time.sleep(1)
```

### 4. WiFi Scanner

```python
import network
import time

# Initialize WiFi interface
wlan = network.WLAN(network.STA_IF)
wlan.active(True)

print("Scanning WiFi networks...")
networks = wlan.scan()

for ssid, bssid, channel, rssi, authmode, hidden in networks:
    print(f"SSID: {ssid.decode()}, RSSI: {rssi}, Channel: {channel}")

wlan.active(False)
```

### 5. HTTP Request

```python
import network
import urequests
import time

# Connect to WiFi
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect('YOUR_SSID', 'YOUR_PASSWORD')

# Wait for connection
while not wlan.isconnected():
    print("Connecting...")
    time.sleep(1)

print("Connected! IP:", wlan.ifconfig()[0])

# Make HTTP request
try:
    response = urequests.get('http://httpbin.org/get')
    print(response.text)
    response.close()
except Exception as e:
    print("Error:", e)

# Disconnect
wlan.disconnect()
wlan.active(False)
```

---

## Troubleshooting

### Common Issues

#### 1. Board Not Detected
**Problem**: Board doesn't appear in serial ports
**Solutions**:
- Check USB cable connection
- Try different USB port
- Install drivers (Windows)
- Check `lsusb` output for Espressif device

#### 2. Flash Mode Not Entered
**Problem**: esptool can't connect to board
**Solutions**:
- Hold BOOT button, press RESET, release BOOT
- Try different port speeds: `--baud 115200`
- Check board power

#### 3. MicroPython Not Starting
**Problem**: No REPL response after flashing
**Solutions**:
- Press RESET button
- Re-flash firmware
- Check baud rate (115200 default)

#### 4. File Upload Fails
**Problem**: rshell can't transfer files
**Solutions**:
- Reset board before upload
- Check available space: `os.statvfs('/')`
- Use smaller buffer size: `--buffer-size 32`

### Debug Commands

#### esptool Commands
```bash
# Check chip info
esptool --chip esp32s3 --port /dev/ttyACM1 chip_id

# Read flash memory
esptool --chip esp32s3 --port /dev/ttyACM1 read_flash 0 1000000 flash.bin

# Verify flash
esptool --chip esp32s3 --port /dev/ttyACM1 verify_flash 0x0 firmware.bin
```

#### MicroPython Debug
```python
# System info
import sys
print("Platform:", sys.platform)
print("Version:", sys.version)

# Memory info
import gc
print("Free memory:", gc.mem_free())

# Machine info
import machine
print("Freq:", machine.freq())
print("Unique ID:", machine.unique_id())
```

---

## API Reference

### Machine Module

#### Pin Class
```python
from machine import Pin

# Create pin object
pin = Pin(pin_number, mode, pull, value)

# Parameters
# pin_number: GPIO pin number (0-45)
# mode: Pin.IN, Pin.OUT
# pull: Pin.PULL_UP, Pin.PULL_DOWN, None
# value: Initial pin state (0 or 1)

# Methods
pin.value()          # Get pin state
pin.value(1)         # Set pin state
pin.on()             # Set pin high
pin.off()            # Set pin low
pin.irq(handler, trigger)  # Set interrupt
```

#### ADC Class
```python
from machine import ADC

# Create ADC object
adc = ADC(Pin(pin_number))

# Configuration
adc.width(width)     # Set resolution (9, 10, 11, 12 bits)
adc.atten(atten)     # Set attenuation (0, 2.5, 6, 11 dB)

# Methods
adc.read()           # Read ADC value (0-4095 for 12-bit)
```

#### PWM Class
```python
from machine import Pin, PWM

# Create PWM object
pwm = PWM(Pin(pin_number), freq, duty)

# Parameters
# freq: Frequency in Hz (20-50000000)
# duty: Duty cycle (0-1023)

# Methods
pwm.freq(1000)       # Set frequency
pwm.duty(512)        # Set duty cycle
pwm.deinit()         # Disable PWM
```

### Network Module

#### WLAN Class
```python
import network

# Create WLAN interface
wlan = network.WLAN(network.STA_IF)  # Station mode
wlan = network.WLAN(network.AP_IF)   # Access Point mode

# Methods
wlan.active(True)                    # Enable interface
wlan.connect(ssid, password)         # Connect to network
wlan.isconnected()                   # Check connection status
wlan.ifconfig()                      # Get IP config
wlan.scan()                          # Scan networks
wlan.disconnect()                    # Disconnect
```

### Time Module

```python
import time

# Functions
time.sleep(seconds)                  # Sleep for seconds
time.sleep_ms(milliseconds)          # Sleep for milliseconds
time.ticks_ms()                      # Get current millisecond counter
time.ticks_diff(ticks1, ticks2)      # Calculate tick difference
```

### System Module

```python
import sys

# Functions
sys.exit()                           # Exit program
sys.stdin.read(n)                    # Read from stdin
sys.stdout.write(string)             # Write to stdout
```

---

## Advanced Topics

### Deep Sleep Mode

```python
import machine
import time

# Configure deep sleep
machine.deepsleep(10000)  # Sleep for 10 seconds

# Wake up reason
if machine.reset_cause() == machine.DEEPSLEEP_RESET:
    print("Woke up from deep sleep")
```

### I2C Communication

```python
from machine import Pin, I2C

# Initialize I2C
i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=100000)

# Scan for devices
devices = i2c.scan()
print("I2C devices:", devices)

# Read from device
data = i2c.readfrom(0x3C, 16)  # Read 16 bytes from device 0x3C

# Write to device
i2c.writeto(0x3C, b'\x00\x01')  # Write bytes to device
```

### SPI Communication

```python
from machine import Pin, SPI

# Initialize SPI
spi = SPI(0, baudrate=1000000, polarity=0, phase=0,
          sck=Pin(18), mosi=Pin(19), miso=Pin(21))

# Read data
data = spi.read(10)  # Read 10 bytes

# Write data
spi.write(b'Hello')  # Write bytes

# Read and write
data = spi.readinto(buf)  # Read into buffer
```

---

## Resources

### Official Documentation
- [MicroPython Documentation](https://docs.micropython.org/)
- [ESP32-S3 Datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf)
- [Waveshare ESP32-S3-Zero Wiki](https://www.waveshare.com/wiki/ESP32-S3-Zero)

### Project Documentation
- [Makefile Guide](makefile.md) - Complete Makefile reference
- [Quick Start](../QUICKSTART.md) - 5-minute setup guide
- [Examples](../examples/README.md) - Code examples

### Community
- [MicroPython Forum](https://forum.micropython.org/)
- [ESP32 Discussion](https://www.esp32.com/viewforum.php?f=19)

### Tools
- [Thonny IDE](https://thonny.org/) - Python IDE for beginners
- [ampy](https://github.com/scientifichackers/ampy) - Alternative file manager
- [esptool](https://github.com/espressif/esptool) - Flash utility

---

## License

This project is open source. See LICENSE file for details.

---

**Last Updated**: March 18, 2026
**Version**: 1.0
