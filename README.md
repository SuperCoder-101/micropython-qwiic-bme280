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



**Product Link:** 
- https://www.digikey.com/en/products/detail/raspberry-pi/SC0918/16608263
- https://www.digikey.com/en/products/detail/raspberry-pi/SC1633/25862726
- https://www.sparkfun.com/sparkfun-atmospheric-sensor-breakout-bme280-qwiic.html?gad_source=1&gad_campaignid=21251727806&gbraid=0AAAAADsj4EQWOjbxduVciTlwHQFJbTeEu&gclid=CjwKCAjw857RBhAgEiwAI-1yKJC5esQGuOEy0-Cbsdb0PM-7PAET6qnOVUe3zWOvJQkhEtM4RHMzWBoCsa8QAvD_BwE


```md
## Important Note

The default example setup uses MicroPython I2C(0). Make sure your BME280 is connected to the correct SDA/SCL pins for I2C0 on your board.

If you are using a different I2C bus, such as I2C(1), you will need to change the I2C setup in the example code.
```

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
|   ├── circuitpython_i2c.py
|   ├── i2c_driver.py
|   ├── linux_i2c.py
|   └── micropython_i2c.py
├── qwiic_bme280.py
```

After copying, your board should have something like the above. Again, I only included the files `circuitpython_i2c.py` and `linux_i2c.py` in qwiic_i2c, just in case I ever plan to use them in the future.
