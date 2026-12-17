"""
Main file to run other functions
"""

from time import sleep
from numpy import arctan2
import board
from adafruit_lsm6ds.lsm6dso32 import LSM6DSO32
from I2cSensors import Sensors

sensors = Sensors()
while True:
    print(f'TILT: {sensors.IMU()}')
    print(f'ANGLE: {[reading*180/3.14159 for reading in sensors.Encoders()]}')
    sleep(1)

"""
i2c = board.I2C()  # uses board.SCL and board.SDA
imu = LSM6DSO32(i2c)

while True:
    accel_x, accel_y, accel_z = imu.acceleration
    tilt = 0.0
    for _ in range(10):
        tilt += arctan2(accel_y, accel_x)
    tilt /= 10.0
    print(tilt)
    time.sleep(0.5)"""
