# micropython-qwiic-bme280


This project is an unofficial MicroPython port of SparkFun's `qwiic_bme280_py` BME280 library. This repository is intended for MicroPython. Some unmodified SparkFun `qwiic_i2c` files are included for completeness/reference, but only the MicroPython path has been tested.

Original library:
https://github.com/sparkfun/qwiic_bme280_py

Original library copyright belongs to SparkFun Electronics and is licensed under the MIT License.
This MicroPython conversion/modification is also licensed under the MIT License.


## Why this version exists

SparkFun's original `qwiic_bme280_py` library supports multiple platforms and installation methods.

This version is focused on a simple MicroPython workflow: copy the files from the `lib/` folder onto your board and use them directly. No package manager, no extra setup steps, and no platform-detection code to worry about.

I made this because I prefer MicroPython projects where the required library files are included directly with the project.
