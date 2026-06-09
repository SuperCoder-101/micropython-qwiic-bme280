# micropython-qwiic-bme280

This project is an unofficial MicroPython port of SparkFun's `qwiic_bme280_py` BME280 library. This repository is intended for MicroPython. Some unmodified SparkFun `qwiic_i2c` files are included for completeness/reference, but only the MicroPython path has been tested.

Original library:
https://github.com/sparkfun/qwiic_bme280_py

Original library copyright belongs to SparkFun Electronics and is licensed under the MIT License.
This MicroPython conversion/modification is also licensed under the MIT License.

## Sensors I used
- Raspberry Pi Pico W/Raspberry Pi Pico 2W
- Sparkfun BME280/Adafruit BME280

Note: You can get the Adafruit BME280 to work with this library

## Software Version
- MicroPython v1.28.0 on 2026-04-06

## Why this version exists

SparkFun's original `qwiic_bme280_py` library supports multiple platforms and installation methods.

This version is focused on a simple MicroPython workflow: copy the files from the `lib/` folder onto your board and use them directly. No package manager, no extra setup steps, and no platform-detection code to worry about.

I made this because I prefer MicroPython projects where the required library files are included directly with the project.

## Installation

Copy everything from the `lib/` folder to your MicroPython board.

Required files:

```text
lib/qwiic_i2c/__init__.py
            /circuitpython_i2c.py
           /i2c_driver.py
          /linux_i2c.py
         /micropython_i2c.py
lib/qwiic_bme280.py
```

After copying, your board should have something like the above. Again, I only included the files "circuitpython_i2c.py" and "linux_i2c.py" in qwiic_i2c, just in case I ever plan to use them in the future. 

