# Examples

This folder contains example scripts for `micropython-qwiic-bme280`.

These examples assume that the required files from the main `lib/` folder have already been copied to your MicroPython board.

## Important Note

> [!NOTE]
> These examples use MicroPython `I2C(0)` by default.
>
> If your BME280 is connected to a different I2C bus, such as `I2C(1)`, you will need to change the I2C setup in the example code.

## Example Files

### `Basic_Readings.py`

This is the best example to try first.

It reads and prints the basic BME280 sensor values:

- Temperature in Celsius
- Humidity
- Pressure

Use this example to confirm that the sensor is connected correctly and that the library is working.

### `Temp_In_Fahrenheit.py`

This example reads the temperature from the BME280 and converts it from Celsius to Fahrenheit.

Use this example if you want temperature readings in Fahrenheit.

### `Weather_Display.py`

This example prints the BME280 readings in a cleaner weather-station style format.

It displays:

- Temperature
- Humidity
- Pressure

This example is useful if you want nicer serial output for a simple weather monitoring project.

## Running an Example

Copy the example file you want to run onto your MicroPython board.

For example, to run the basic readings example, copy `basic_readings.py` to your board and run it from your MicroPython editor or terminal.

## Required Library Files

Before running the examples, make sure the library files from the main `lib/` folder are also on your board.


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

## Notes

This examples folder is meant to show simple usage of the library, not every possible setup.

If an example does not work, check that:

- The library files are on the board
- The BME280 is connected to the correct I2C bus
- The example is using the correct I2C setup for your board
