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
        global  angle_1_list, angle_2_list, time_list, is_connected
        is_connected = True
        angle_1_list = [0 for i in range(0, 50)]
        angle_2_list = [0 for i in range(0, 50)]
        time_list = [0 for i in range(0, 50)]
        i2c = board.I2C()  # uses board.SCL and board.SDA
        self.i2c_bus = SMBus(1)
        self.ESP32_addr = 8
        #self.imu = LSM6DSO32(i2c)
        encoder_thread = threading.Thread(target=self.Encoder_thread, daemon=True)
        encoder_thread.start()

    def IMU(self):
        #accel_x, accel_y, _ = self.imu.acceleration
        #tilt = 0.0
        #for _ in range(1000):
        #    tilt += arctan2(accel_y, accel_x)
        #tilt /= 1000.0
        return 0.0
    
    def Encoder_thread(self):
        global  angle_1_list, angle_2_list, time_list, is_connected
        while True:
            try:
                block = self.i2c_bus.read_i2c_block_data(self.ESP32_addr, 0, 4)
                time_list.append(time.time())
                angle_1_list.append(pi/2 - (block[0]*255 + block[1] - 2400)/2400 *2*pi)
                angle_2_list.append(pi/2 - (block[2]*255 + block[3] - 2400)/2400 *2*pi)
                angle_1_list.pop(0)
                angle_2_list.pop(0)
                time_list.pop(0)
                is_connected = True
                with open('angle_readings.txt', 'a') as f:
                    f.write(f'{angle_1_list[len(angle_1_list)-1]*180/pi},{angle_2_list[len(angle_2_list)-1]*180/pi},{block}\n')
                time.sleep(0.007)
            except OSError:
                print('DISCONNECTED!!!!!')
                is_connected = False


    def Encoders(self):
        global  angle_1_list, angle_2_list, time_list, is_connected
        while not is_connected:
            time.sleep(0.1)

        angle_1_array = np.array(angle_1_list)
        angle_2_array = np.array(angle_2_list)
        
        angle_1_median = np.median(angle_1_array)
        angle_2_median = np.median(angle_2_array)

        angle_1_std = np.std(angle_1_array)
        angle_2_std = np.std(angle_2_array)

        angle_1_array = angle_1_array[angle_1_array < angle_1_median + 3*angle_1_std]
        angle_1_array = angle_1_array[angle_1_array > angle_1_median - 3*angle_1_std]
        angle_2_array = angle_2_array[angle_2_array < angle_2_median + 3*angle_2_std]
        angle_2_array = angle_2_array[angle_2_array > angle_2_median - 3*angle_2_std]

        return np.mean(angle_1_array), np.mean(angle_2_array)
