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
    sleep(1)
    print(f'TILT: {sensors.IMU()}')
    l_angle, r_angle = sensors.Encoders()
    print(f'ANGLE: {l_angle*180.0/3.14159}, {r_angle*180.0/3.14159}')
