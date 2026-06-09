#-----------------------------------------------------------------------------
# Temp_In_Fahrenheit.py
#
# MicroPython port of SparkFun's qwiic_bme280_py BME280 library.
#
# Based on:
# https://github.com/sparkfun/qwiic_bme280_py/examples
#
# Original code copyright (c) 2019 SparkFun Electronics
# MicroPython conversion/modifications copyright (c) 2026 Sophia J Anderson
#
# SPDX-License-Identifier: MIT
#-----------------------------------------------------------------------------
# Example 2: Temperature in Fahrenheit

import time
import micropython_qwiic_bme280 as bme280

bme = bme280.QwiicBme280()

if bme.connected == False:
    print("BME280 not detected. Check your wiring and I2C setup.")
else:
    bme.begin()

    while True:
        temp_c = bme.temperature_celsius
        temp_f = (temp_c * 9 / 5) + 32

        print("Temperature: {:.2f} C".format(temp_c))
        print("Temperature: {:.2f} F".format(temp_f))
        print()

        time.sleep(1)


