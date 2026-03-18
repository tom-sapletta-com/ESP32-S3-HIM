# ESP32-S3-HIM Source Code

This directory contains the main source code files for the ESP32-S3 project.

## Files

### main.py
Basic LED blink example - simple starting point for ESP32-S3 development.

```python
from machine import Pin
import time

led = Pin(2, Pin.OUT)

while True:
    led.value(1)
    time.sleep(0.5)
    led.value(0)
    time.sleep(0.5)
```

### continuous_blink.py
Continuous LED blink with counter output - useful for testing.

```python
from machine import Pin
import time

led = Pin(2, Pin.OUT)
count = 0

while True:
    led.value(1)
    print(f"Blink {count+1} - ON")
    time.sleep(0.5)
    led.value(0)
    print(f"Blink {count+1} - OFF")
    time.sleep(0.5)
    count += 1
```

### test_blink.py
Test blink with limited iterations - good for testing without infinite loop.

```python
from machine import Pin
import time

led = Pin(2, Pin.OUT)

print("LED blink test - 10 blinks only")

for i in range(10):
    led.value(1)
    print(f"Blink {i+1} - ON")
    time.sleep(0.5)
    led.value(0)
    print(f"Blink {i+1} - OFF")
    time.sleep(0.5)

print("Test complete")
```

### current_main.py
Current version of main.py running on the board (downloaded for reference).

## Usage

### Upload to Board
```bash
# Upload main.py
./scripts/upload.sh src/main.py

# Upload continuous blink
./scripts/upload.sh src/continuous_blink.py

# Upload test blink
./scripts/upload.sh src/test_blink.py
```

### Direct Upload with rshell
```bash
source esp32-env/bin/activate
rshell --port /dev/ttyACM1 --buffer-size 32 cp src/main.py /pyboard/main.py
```

## Development

### Creating New Programs
1. Copy an existing file as template
2. Modify for your needs
3. Upload and test

### Best Practices
- Use descriptive filenames
- Add print statements for debugging
- Test with limited iterations first
- Use proper GPIO pin numbers

## GPIO Reference

### Common Pins
- **GPIO 2**: Built-in LED
- **GPIO 0**: Boot button (input with pull-up)
- **GPIO 4**: ADC input (analog)
- **GPIO 21**: I2C SDA
- **GPIO 22**: I2C SCL
- **GPIO 18**: SPI SCK
- **GPIO 19**: SPI MOSI
- **GPIO 21**: SPI MISO

### Pin Modes
```python
# Output
pin = Pin(2, Pin.OUT)

# Input with pull-up
pin = Pin(0, Pin.IN, Pin.PULL_UP)

# Input with pull-down
pin = Pin(0, Pin.IN, Pin.PULL_DOWN)

# ADC
adc = ADC(Pin(4))
adc.width(ADC.WIDTH_12BIT)
adc.atten(ADC.ATTN_11DB)
```
