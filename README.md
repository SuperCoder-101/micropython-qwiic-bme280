# micropython-qwiic-bme280

An unofficial MicroPython port of SparkFun's `qwiic_bme280_py` BME280 library.

This repository is intended for MicroPython. Some unmodified SparkFun `qwiic_i2c` files are included for completeness/reference, but only the MicroPython path has been tested.

**Original library:**                                                                                                        
https://github.com/sparkfun/qwiic_bme280_py

Original library copyright belongs to SparkFun Electronics and is licensed under the MIT License.  
This MicroPython conversion/modification is also licensed under the MIT License.

## Hardware Tested

- Raspberry Pi Pico W
- Raspberry Pi Pico 2 W
- SparkFun BME280


**Product Links:**

- [Raspberry Pi Pico W - DigiKey](https://www.digikey.com/en/products/detail/raspberry-pi/SC0918/16608263)
- [Raspberry Pi Pico 2 W - DigiKey](https://www.digikey.com/en/products/detail/raspberry-pi/SC1633/25862726)
- [SparkFun Atmospheric Sensor Breakout - BME280 Qwiic](https://www.sparkfun.com/sparkfun-atmospheric-sensor-breakout-bme280-qwiic.html)


> [!NOTE]
> The default example setup uses MicroPython `I2C(0)`. Make sure your BME280 is connected to the correct SDA/SCL pins for `I2C0` on your board.
>
> If you are using a different I2C bus, such as `I2C(1)`, you will need to change the I2C setup in the example code.


## Software Tested

- **MicroPython v1.28.0 on 2026-04-06**

## Why this version exists

SparkFun's original `qwiic_bme280_py` library supports multiple platforms and installation methods.

This version is focused on a simple MicroPython workflow: copy the files from the `lib/` folder onto your board and use them directly. No package manager, no extra setup steps, and no platform-detection process required for normal MicroPython use.

I made this because I prefer MicroPython projects where the required library files are included directly with the project.

## Installation

Copy everything from the `lib/` folder to your MicroPython board.

Required files:

```text
lib/
└── qwiic_i2c/
|   ├── __init__.py
|   ├── i2c_driver.py
|   └── micropython_i2c.py
├── micropython_qwiic_bme280.py
```

After copying, your board should have something like the above.

Optional/reference files included in this repository:
```text
qwiic_i2c/
├── circuitpython_i2c.py
└── linux_i2c.py
```

## Example Usage

```python
import time
import micropython_qwiic_bme280 as bme280

bme = bme280.QwiicBme280()

if bme.connected == False:
    print("BME280 not detected. Check your wiring and I2C bus setup.")
else:
    bme.begin()

    while True:
        print("Temperature: {:.2f} C".format(bme.temperature_celsius))
        print("Humidity: {:.2f} %".format(bme.humidity))
        print("Pressure: {:.2f} Pa".format(bme.pressure))
        print()

        time.sleep(1)
```
## Future Work
>[!NOTE]
>This project is considered complete and is provided as-is. Future updates may occur if necessary, but active development is not planned.
```
