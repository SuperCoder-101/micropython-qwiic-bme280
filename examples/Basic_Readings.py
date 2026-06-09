#-----------------------------------------------------------------------------
# Basic_Readings.py
#
# MicroPython port of SparkFun's qwiic_bme280_py BME280 library.
#
# Based on:
# https://github.com/sparkfun/qwiic_bme280_py/examples/qwiic_bme280_ex1.py
#
# Original code copyright (c) 2019 SparkFun Electronics
# MicroPython conversion/modifications copyright (c) 2026 Sophia J Anderson
#
# SPDX-License-Identifier: MIT
#-----------------------------------------------------------------------------
# Example 1: Basic Readings

import time
import micropython_qwiic_bme280 as bme280

bme = bme280.QwiicBme280()

if bme.connected == False:
    print("BME280 not detected. Check your wiring and I2C setup.")
else:
    bme.begin()

    while True:
        print("Temperature: {:.2f} C".format(bme.temperature_celsius))
        print("Humidity: {:.2f} %".format(bme.humidity))
        print("Pressure: {:.2f} Pa".format(bme.pressure))
        print()

        time.sleep(1)
