#-----------------------------------------------------------------------------
# Simple_Weather_Display.py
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
# Example 3: Simple Weather Display

import time
import micropython_qwiic_bme280 as bme280

bme = bme280.QwiicBme280()

if bme.connected == False:
    print("BME280 not detected. Check your wiring and I2C setup.")
else:
    bme.begin()

    while True:
        temp_c = bme.temperature_celsius
        humidity = bme.humidity
        pressure_pa = bme.pressure
        pressure_hpa = pressure_pa / 100

        print("-------------------------")
        print("BME280 Weather Readings")
        print("-------------------------")
        print("Temperature: {:.2f} C".format(temp_c))
        print("Humidity: {:.2f} %".format(humidity))
        print("Pressure: {:.2f} hPa".format(pressure_hpa))
        print("-------------------------")
        print()

        time.sleep(2)
