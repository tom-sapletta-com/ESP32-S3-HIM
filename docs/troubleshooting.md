# Troubleshooting Guide

## 🔧 Common Issues and Solutions

### Flashing Issues

#### Protocol Error (Errno 71)
**Problem**: `OSError: [Errno 71] Protocol error` when flashing

**Solutions**:
1. **Enter Boot Mode Manually**:
   - Hold BOOT button
   - Press RESET button
   - Release BOOT button
   - Try flashing again

2. **Try Different Port**:
   ```bash
   make flash PORT=/dev/ttyACM0
   # or
   ./scripts/flash.sh /dev/ttyACM0
   ```

3. **Use --no-stub Flag** (automatically handled now):
   ```bash
   esptool --chip esp32s3 --port /dev/ttyACM1 --no-stub erase-flash
   ```

4. **Check USB Connection**:
   ```bash
   lsusb | grep -i espressif
   ```

#### Board Not Responding
**Problem**: `Failed to connect to ESP32-S3: No serial data received`

**Solutions**:
1. **Reset Board**: Press RESET button
2. **Check Port**: `ls /dev/ttyACM*`
3. **Try Boot Mode**: Hold BOOT + press RESET
4. **Reconnect USB**: Unplug and reconnect USB cable

### Upload Issues

#### Connection Timeout
**Problem**: rshell can't connect to board

**Solutions**:
1. **Use Buffer Size**:
   ```bash
   rshell --port /dev/ttyACM1 --buffer-size 32 ls /pyboard
   ```

2. **Reset Board First**:
   ```bash
   make reset
   # Then try upload again
   make upload
   ```

3. **Check if MicroPython is Running**:
   ```bash
   make monitor
   # Should see ">>> " prompt
   ```

#### File Upload Fails
**Problem**: File transfer fails midway

**Solutions**:
1. **Use Smaller Buffer Size**:
   ```bash
   rshell --port /dev/ttyACM1 --buffer-size 16 cp file.py /pyboard/
   ```

2. **Reset Board Before Upload**:
   ```bash
   make reset && sleep 2 && make upload
   ```

3. **Check Available Space**:
   ```bash
   make list-files
   # Check if board has space
   ```

### Serial Monitor Issues

#### No Output
**Problem**: Monitor shows nothing or garbage

**Solutions**:
1. **Check Baud Rate**: Should be 115200
2. **Reset Board**: Press RESET button
3. **Check Port**: Use correct `/dev/ttyACM1` or `/dev/ttyACM0`
4. **Check if Program is Running**:
   ```bash
   make upload-test
   make monitor
   ```

#### Garbage Characters
**Problem**: Serial output shows random characters

**Solutions**:
1. **Check Baud Rate**: Ensure 115200
2. **Reset Connection**: Unplug and reconnect USB
3. **Check Board**: Board might be in wrong mode

### Environment Issues

#### Virtual Environment Problems
**Problem**: Commands not found or Python errors

**Solutions**:
1. **Recreate Environment**:
   ```bash
   make clean
   make setup
   ```

2. **Check Activation**:
   ```bash
   source esp32-env/bin/activate
   which esptool rshell
   ```

3. **Install Dependencies**:
   ```bash
   source esp32-env/bin/activate
   pip install --upgrade esptool rshell
   ```

### Hardware Issues

#### Board Not Detected
**Problem**: No `/dev/ttyACM*` ports

**Solutions**:
1. **Check USB Cable**: Use data cable, not charging only
2. **Check USB Port**: Try different USB port
3. **Check Driver**: On Windows, install CP210x/CH340 drivers
4. **Check Board**: LED should indicate power

#### Boot Mode Issues
**Problem**: Board won't enter flash mode

**Solutions**:
1. **Correct Boot Sequence**:
   - Hold BOOT button firmly
   - Press RESET button
   - Release BOOT button after 1 second
   - Release RESET button

2. **Try Multiple Times**: Boot mode can be tricky
3. **Check Button**: BOOT button might be faulty

## 🛠️ Diagnostic Commands

### Check Board Status
```bash
make info          # Show board information
make check         # Check project structure
lsusb | grep espressif  # Check USB connection
ls /dev/ttyACM*    # Check available ports
```

### Test Connection
```bash
make test-blink    # Upload test program
make monitor       # Check serial output
make list-files    # List files on board
```

### Reset and Retry
```bash
make reset         # Reset board
make clean setup   # Reset environment
make flash         # Try flashing again
```

## 📞 Getting Help

### Manual Commands
If scripts don't work, try manual commands:

```bash
# Manual flash
source esp32-env/bin/activate
esptool --chip esp32s3 --port /dev/ttyACM1 --no-stub erase-flash
esptool --chip esp32s3 --port /dev/ttyACM1 --no-stub write-flash -z 0x0 ESP32_GENERIC_S3-20251209-v1.27.0.bin

# Manual upload
rshell --port /dev/ttyACM1 --buffer-size 32 cp src/main.py /pyboard/main.py

# Manual monitor
python3 -c "
import serial, time
ser = serial.Serial('/dev/ttyACM1', 115200, timeout=1)
while True:
    if ser.in_waiting:
        print(ser.read(ser.in_waiting).decode('utf-8', errors='ignore'), end='')
    time.sleep(0.1)
"
```

### Community Support
- [MicroPython Forum](https://forum.micropython.org/)
- [ESP32 Discussion](https://www.esp32.com/viewforum.php?f=19)
- [Waveshare Wiki](https://www.waveshare.com/wiki/ESP32-S3-Zero)

### Documentation
- `docs/documentation.md` - Complete technical guide
- `docs/makefile.md` - Makefile reference
- `QUICKSTART.md` - Quick setup guide

## 🎯 Quick Fixes

### Flash Won't Work
```bash
make flash-manual    # Show manual instructions
# Follow boot mode instructions
make flash
```

### Upload Won't Work
```bash
make reset
make upload
make monitor
```

### Nothing Works
```bash
make clean setup     # Reset environment
make flash-manual    # Manual flash instructions
make test-blink      # Test with simple program
```

### Board Seems Dead
```bash
lsusb | grep espressif  # Check if detected
make info              # Check connection
make flash-manual      # Try manual mode
```

Remember: ESP32-S3 boot mode can be tricky. Don't give up after one failed attempt!
