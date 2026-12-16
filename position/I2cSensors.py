"""
Contains class to manage all 12c sensors
1. get current tilt angle form IMU.
2. get angle of both encoders from ESP-32
Requires CircuitPython and Adafruit LSM6DS module.
"""
from smbus2 import SMBus
import time
from numpy import zeros, arctan2, pi
import numpy as np
import time
import board
from adafruit_lsm6ds.lsm6dso32 import LSM6DSO32
import threading

class Sensors:
    def __init__(self):
        global  angle_1_list, angle_2_list, time_list
        angle_1_list = [0 for i in range(0, 50)]
        angle_2_list = [0 for i in range(0, 50)]
        time_list = [0 for i in range(0, 50)]
        i2c = board.I2C()  # uses board.SCL and board.SDA
        self.i2c_bus = SMBus(1)
        self.ESP32_addr = 8
        self.imu = LSM6DSO32(i2c)
        encoder_thread = threading.Thread(target=self.Encoder_thread, daemon=True)
        encoder_thread.start()

    def IMU(self):
        accel_x, accel_y, _ = self.imu.acceleration
        tilt = 0.0
        for _ in range(100):
            tilt += arctan2(accel_y, accel_x)
        tilt /= 100.0
        return tilt
    
    def Encoder_thread(self):
        global  angle_1_list, angle_2_list, time_list
        while True:
            block = self.i2c_bus.read_i2c_block_data(self.ESP32_addr, 0, 4)
            time_list.append(time.time())
            angle_1_list.append(pi/2 - (block[0]*255 + block[1] - 2400)/2400 *2*pi)
            angle_2_list.append(pi/2 - (block[2]*255 + block[3] - 2400)/2400 *2*pi)
            angle_1_list.pop(0)
            angle_2_list.pop(0)
            time_list.pop(0)
            time.sleep(0.007)
            #print((pi/2 - (block[0]*255 + block[1] - 2400)/2400 *2*pi))
            #print((pi/2 - (block[2]*255 + block[3] - 2400)/2400 *2*pi))


    def Encoders(self):
        global  angle_1_list, angle_2_list, time_list
        angle_1_array = np.sort(np.array(angle_1_list))
        angle_2_array = np.sort(np.array(angle_2_list))
        #print(angle_2_array[-5:])
        #angle_1 = (np.mean(angle_1_array[-5:]) + np.mean(angle_1_array[:5]))/2
        #angle_2 = (np.mean(angle_2_array[-5:]) + np.mean(angle_2_array[:5]))/2
        #print(time_list[-1] - time_list[0])
        angle_1 = np.mean(angle_1_array)
        angle_2 = np.mean(angle_2_array)
        return angle_1, angle_2
