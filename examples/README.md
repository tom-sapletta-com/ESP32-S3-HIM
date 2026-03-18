# Examples Collection

## 📚 Example Programs

### 1. Basic Examples

#### LED Blink (`examples/01_led_blink.py`)
Basic LED blink example using the built-in LED.

**Hardware:**
- Built-in LED on GPIO 2

**Behavior:**
- Blinks LED every 0.5 seconds
- Prints status to serial

**Upload:**
```bash
make test-led
```

```python
from machine import Pin
import time

# Initialize GPIO 2 as output for built-in LED
led = Pin(2, Pin.OUT)

print("LED blink example started")
print("Built-in LED (GPIO 2) will blink every 0.5 seconds")

# Main loop - blink LED forever
while True:
    led.value(1)  # Turn LED ON
    print("LED: ON")
    time.sleep(0.5)  # Wait 0.5 seconds
    
    led.value(0)  # Turn LED OFF
    print("LED: OFF")
    time.sleep(0.5)  # Wait 0.5 seconds
```

#### RGB LED Blink (`examples/02_rgb_blink.py`)
RGB LED blink example using the WS2812 RGB LED.

**Hardware:**
- WS2812 RGB LED on GPIO 21

**Behavior:**
- Blinks RGB LED every 1 second
- Simple on/off control (not full color)

**Upload:**
```bash
make test-rgb-simple
```

```python
from machine import Pin
import time

# Initialize GPIO 21 as output for WS2812 RGB LED
rgb_led = Pin(21, Pin.OUT)

print("RGB LED blink example started")
print("WS2812 RGB LED (GPIO 21) will blink every 1 second")
print("Note: This is simple on/off, not full color control")

# Main loop - blink RGB LED forever
while True:
    rgb_led.value(1)  # Turn RGB LED ON
    print("RGB LED: ON")
    time.sleep(1)  # Wait 1 second
    
    rgb_led.value(0)  # Turn RGB LED OFF
    print("RGB LED: OFF")
    time.sleep(1)  # Wait 1 second
```

#### Button Control (`examples/03_button_control.py`)
```python
from machine import Pin
import time

led = Pin(2, Pin.OUT)
button = Pin(0, Pin.IN, Pin.PULL_UP)

print("Press button to toggle LED")

led_state = 0
while True:
    if button.value() == 0:  # Button pressed
        led_state = not led_state
        led.value(led_state)
        print(f"LED: {'ON' if led_state else 'OFF'}")
        time.sleep(0.3)  # Debounce
    time.sleep(0.05)
```

#### PWM Dimming (`examples/04_pwm_dimming.py`)
PWM LED dimming example.

**Hardware:**
- LED on GPIO 2 (PWM capable)

**Behavior:**
- Smooth fade in/out
- 256 brightness levels

**Upload:**
```bash
make upload-pwm
```

#### Mouse Circle (`examples/03_mouse_circle.py`)
USB HID mouse control example.

**Hardware:**
- ESP32-S3-Zero USB-C port

**Behavior:**
- Draws 100px circle with mouse
- Alternates left and right clicks
- Repeats continuously

**Upload:**
```bash
make test-mouse
```

#### Keyboard ABCD (`examples/04_keyboard_abcd.py`)
USB HID keyboard control example.

**Hardware:**
- ESP32-S3-Zero USB-C port

**Behavior:**
- Types A, B, C, D keys sequentially
- 0.3 second delays between keys
- Repeats continuously

**Upload:**
```bash
make test-keyboard
```

#### Complete HID Demo (`examples/05_complete_hid.py`)
Combined mouse and keyboard demo.

**Hardware:**
- ESP32-S3-Zero USB-C port

**Behavior:**
- Mouse circle with clicks
- Keyboard ABCD typing
- Alternates between both

**Upload:**
```bash
make test-mouse-keyboard
```

### 2. Sensor Examples

#### Temperature Sensor (`examples/04_temperature.py`)
```python
from machine import ADC, Pin
import time

# Configure ADC for temperature reading
temp_sensor = ADC(Pin(4))
temp_sensor.width(ADC.WIDTH_12BIT)
temp_sensor.atten(ADC.ATTN_11DB)

def read_temperature():
    # Simulated temperature calculation
    raw_value = temp_sensor.read()
    voltage = raw_value * 3.3 / 4095
    # This is a simplified calculation
    temperature = (voltage - 0.5) * 100  # Celsius
    return temperature

print("Temperature monitoring")

while True:
    temp = read_temperature()
    print(f"Temperature: {temp:.1f}°C")
    time.sleep(2)
```

#### Light Sensor (`examples/05_light_sensor.py`)
```python
from machine import ADC, Pin
import time

# Configure light sensor on GPIO 5
light_sensor = ADC(Pin(5))
light_sensor.width(ADC.WIDTH_12BIT)
light_sensor.atten(ADC.ATTN_11DB)

def read_light():
    raw = light_sensor.read()
    # Convert to percentage (0-100%)
    percentage = (raw / 4095) * 100
    return percentage

print("Light sensor monitoring")

while True:
    light = read_light()
    print(f"Light level: {light:.1f}%")
    
    # Control LED based on light level
    led = Pin(2, Pin.OUT)
    led.value(1 if light < 30 else 0)
    
    time.sleep(1)
```

### 3. Communication Examples

#### WiFi Scanner (`examples/06_wifi_scan.py`)
```python
import network
import time

def scan_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    
    print("Scanning WiFi networks...")
    networks = wlan.scan()
    
    print(f"Found {len(networks)} networks:")
    for i, (ssid, bssid, channel, rssi, authmode, hidden) in enumerate(networks):
        ssid_str = ssid.decode() if isinstance(ssid, bytes) else ssid
        print(f"{i+1}. SSID: {ssid_str}, RSSI: {rssi}, Channel: {channel}")
    
    wlan.active(False)
    return networks

if __name__ == "__main__":
    scan_wifi()
```

#### HTTP Client (`examples/07_http_client.py`)
```python
import network
import urequests
import time

def connect_wifi(ssid, password):
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    
    if not wlan.isconnected():
        print(f"Connecting to {ssid}...")
        wlan.connect(ssid, password)
        
        timeout = 10
        while not wlan.isconnected() and timeout > 0:
            print(".", end="")
            time.sleep(1)
            timeout -= 1
        
        if wlan.isconnected():
            print("\nConnected!")
            print(f"IP: {wlan.ifconfig()[0]}")
            return True
        else:
            print("\nFailed to connect")
            return False
    return True

def http_get(url):
    try:
        response = urequests.get(url)
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text[:200]}...")
        response.close()
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    # Replace with your WiFi credentials
    if connect_wifi("YOUR_SSID", "YOUR_PASSWORD"):
        http_get("http://httpbin.org/get")
```

#### Web Server (`examples/08_web_server.py`)
```python
import network
import socket
import machine
import time

def connect_wifi(ssid, password):
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(ssid, password)
    
    while not wlan.isconnected():
        time.sleep(0.1)
    
    print(f"Connected! IP: {wlan.ifconfig()[0]}")
    return wlan.ifconfig()[0]

def web_server():
    addr = connect_wifi("YOUR_SSID", "YOUR_PASSWORD")
    
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((addr, 80))
    s.listen(1)
    
    print("Web server running on http://" + addr)
    
    while True:
        conn, addr = s.accept()
        request = conn.recv(1024).decode()
        
        # Simple HTTP response
        response = """HTTP/1.1 200 OK
Content-Type: text/html

<!DOCTYPE html>
<html>
<head><title>ESP32-S3 Server</title></head>
<body>
<h1>Hello from ESP32-S3!</h1>
<p>Time: {}</p>
<p>Free memory: {} bytes</p>
</body>
</html>""".format(time.time(), machine.mem_free()[0])
        
        conn.send(response)
        conn.close()

if __name__ == "__main__":
    web_server()
```

### 4. Advanced Examples

#### I2C Scanner (`examples/09_i2c_scanner.py`)
```python
from machine import Pin, I2C
import time

def scan_i2c():
    # Initialize I2C on GPIO 22 (SDA) and 23 (SCL) - avoid GPIO 21 (WS2812)
    i2c = I2C(0, scl=Pin(23), sda=Pin(22), freq=100000)
    
    print("Scanning I2C devices...")
    devices = i2c.scan()
    
    if devices:
        print(f"Found {len(devices)} devices:")
        for device in devices:
            print(f"  I2C device at address: 0x{device:02x}")
    else:
        print("No I2C devices found")
    
    return devices

if __name__ == "__main__":
    scan_i2c()
```

#### SPI Communication (`examples/10_spi_test.py`)
```python
from machine import Pin, SPI
import time

def spi_test():
    # Initialize SPI on GPIO 18 (SCK), 19 (MOSI), 20 (MISO) - avoid GPIO 21 (WS2812)
    spi = SPI(0, baudrate=1000000, polarity=0, phase=0,
              sck=Pin(18), mosi=Pin(19), miso=Pin(20))
    
    print("SPI test - sending and receiving data")
    
    # Test data
    test_data = b'Hello ESP32-S3!'
    
    try:
        # Send data (loopback test)
        spi.write(test_data)
        print(f"Sent: {test_data}")
        
        # Read data (if MISO is connected to MOSI)
        received = spi.read(len(test_data))
        print(f"Received: {received}")
        
    except Exception as e:
        print(f"SPI error: {e}")
    
    # Deinitialize SPI
    spi.deinit()

if __name__ == "__main__":
    spi_test()
```

#### Deep Sleep (`examples/11_deep_sleep.py`)
```python
import machine
import time

def deep_sleep_example():
    # Check wake-up reason
    reset_cause = machine.reset_cause()
    
    if reset_cause == machine.DEEPSLEEP_RESET:
        print("Woke up from deep sleep!")
    else:
        print("Power on or hard reset")
    
    # Blink LED to show we're awake
    led = Pin(2, Pin.OUT)
    for i in range(5):
        led.value(1)
        time.sleep(0.2)
        led.value(0)
        time.sleep(0.2)
    
    print("Going to deep sleep for 10 seconds...")
    machine.deepsleep(10000)  # Sleep for 10 seconds

if __name__ == "__main__":
    deep_sleep_example()
```

#### Watchdog Timer (`examples/12_watchdog.py`)
```python
from machine import Pin, WDT
import time

def watchdog_example():
    # Initialize watchdog timer (8 seconds timeout)
    wdt = WDT(timeout=8000)
    
    led = Pin(2, Pin.OUT)
    print("Watchdog timer example - 8 second timeout")
    
    try:
        count = 0
        while True:
            led.value(1)
            time.sleep(0.5)
            led.value(0)
            time.sleep(0.5)
            
            count += 1
            print(f"Loop {count} - Feeding watchdog")
            
            # Feed the watchdog
            wdt.feed()
            
            # Simulate a problem after 10 loops
            if count >= 10:
                print("Simulating system hang - not feeding watchdog!")
                # Don't feed watchdog - system will reset
                while True:
                    time.sleep(1)  # This will cause watchdog reset
                    
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    watchdog_example()
```

### 5. Project Examples

#### Data Logger (`examples/13_data_logger.py`)
```python
import machine
import time
import ujson

class DataLogger:
    def __init__(self):
        self.led = Pin(2, Pin.OUT)
        self.adc = ADC(Pin(4))
        self.adc.width(ADC.WIDTH_12BIT)
        self.adc.atten(ADC.ATTN_11DB)
        self.data = []
        
    def read_sensor(self):
        raw = self.adc.read()
        voltage = raw * 3.3 / 4095
        return {
            'timestamp': time.ticks_ms(),
            'raw_value': raw,
            'voltage': voltage,
            'temperature': (voltage - 0.5) * 100  # Simulated
        }
    
    def log_data(self):
        reading = self.read_sensor()
        self.data.append(reading)
        
        # Keep only last 100 readings
        if len(self.data) > 100:
            self.data.pop(0)
        
        print(f"Logged: {reading['voltage']:.2f}V, {reading['temperature']:.1f}°C")
        self.led.value(1)
        time.sleep(0.1)
        self.led.value(0)
    
    def save_data(self):
        try:
            with open('data_log.json', 'w') as f:
                ujson.dump(self.data, f)
            print("Data saved to data_log.json")
        except Exception as e:
            print(f"Save error: {e}")
    
    def run(self):
        print("Data logger started")
        start_time = time.ticks_ms()
        
        while True:
            self.log_data()
            time.sleep(5)  # Log every 5 seconds
            
            # Save data every minute
            if time.ticks_diff(time.ticks_ms(), start_time) >= 60000:
                self.save_data()
                start_time = time.ticks_ms()

if __name__ == "__main__":
    logger = DataLogger()
    logger.run()
```

#### Morse Code Generator (`examples/14_morse_code.py`)
```python
from machine import Pin
import time

class MorseCodeGenerator:
    MORSE_CODE = {
        'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
        'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
        'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
        'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
        'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
        'Z': '--..', '0': '-----', '1': '.----', '2': '..---',
        '3': '...--', '4': '....-', '5': '.....', '6': '-....',
        '7': '--...', '8': '---..', '9': '----.'
    }
    
    def __init__(self, led_pin=2):
        self.led = Pin(led_pin, Pin.OUT)
        self.dot_duration = 0.1  # 100ms for a dot
        
    def dot(self):
        self.led.value(1)
        time.sleep(self.dot_duration)
        self.led.value(0)
        time.sleep(self.dot_duration)
    
    def dash(self):
        self.led.value(1)
        time.sleep(self.dot_duration * 3)
        self.led.value(0)
        time.sleep(self.dot_duration)
    
    def letter_space(self):
        time.sleep(self.dot_duration * 2)
    
    def word_space(self):
        time.sleep(self.dot_duration * 4)
    
    def send_char(self, char):
        if char.upper() in self.MORSE_CODE:
            morse = self.MORSE_CODE[char.upper()]
            print(f"{char}: {morse}")
            
            for symbol in morse:
                if symbol == '.':
                    self.dot()
                elif symbol == '-':
                    self.dash()
            
            self.letter_space()
        else:
            # Space between words
            self.word_space()
    
    def send_message(self, message):
        print(f"Sending message: '{message}'")
        
        for char in message:
            self.send_char(char)
        
        print("Message complete!")

if __name__ == "__main__":
    morse = MorseCodeGenerator()
    
    # Send test messages
    morse.send_message("SOS")
    time.sleep(2)
    morse.send_message("HELLO ESP32")
```

## 🚀 How to Use Examples

1. **Upload example to board:**
   ```bash
   rshell --port /dev/ttyACM1 cp examples/01_led_blink.py /pyboard/main.py
   ```

2. **Run interactively:**
   ```bash
   rshell --port /dev/ttyACM1 repl
   # Then paste the code
   ```

3. **Modify and experiment:**
   - Copy examples to your own files
   - Change pin numbers and parameters
   - Combine multiple examples

## 📝 Notes
- Update WiFi credentials in network examples
- Check pin assignments for your specific board
- Some examples require additional hardware (sensors, etc.)
- See full documentation for more details
