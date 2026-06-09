#-----------------------------------------------------------------------------
# oversampling_altitude.py
#
# Example showing BME280 oversampling/settings with micropython-qwiic-bme280.
#
# Copyright (c) 2026 Sophia J Anderson
#
# SPDX-License-Identifier: MIT
#-----------------------------------------------------------------------------

import time
import micropython_qwiic_bme280 as bme280


def run_example():
    print()
    print("BME280 Oversampling and Altitude Example")
    print()

    bme = bme280.QwiicBme280()

    if bme.connected == False:
        print("BME280 not detected. Check your wiring and I2C setup.")
        return

    bme.begin()

    # BME280 configuration
    bme.filter = 1
    bme.standby_time = 0

    # SparkFun's original API uses "tempature_oversample"
    bme.tempature_oversample = 1
    bme.pressure_oversample = 1
    bme.humidity_oversample = 1

    bme.mode = bme.MODE_NORMAL

    while True:
        print("Temperature: {:.2f} F".format(bme.temperature_fahrenheit))
        print("Humidity: {:.2f} %".format(bme.humidity))
        print("Pressure: {:.2f} Pa".format(bme.pressure))
        print("Estimated Altitude: {:.2f} ft".format(bme.altitude_feet))
        print()

        time.sleep(1)


try:
    run_example()
except KeyboardInterrupt:
    print()
    print("Ending oversampling altitude example")
