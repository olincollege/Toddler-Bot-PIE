"""
Code for controlling marker drum with servo, switching between markers in the drum
with a continuous servo, and moving markers to/away from the board with a regular servo.
"""

import board
import pwmio
from adafruit_motor import servo

# 0 is out, 90 is in

class MarkerDrum:
    def __init__(self):
        drum_pwm = pwmio.PWMOut(board.A2, frequency=50) # current pin set to A2, change
        io_pwm = pwmio.PWMOut(board.A3, duty_cycle=2**15, frequency=50) # pin set to A3, change

        self.drum_servo = servo.ContinuousServo(drum_pwm)
        self.io_servo = servo.Servo(io_pwm)

        self.io_servo.angle = 90
        self.current_marker = 0


    def switch_marker(self, marker):
        # if already in position, stop
        if marker == self.current_marker:
            return

        # pull marker back in for switching
        self.io_servo.angle = 90

        # if requested position is in, stop
        if marker == 0:
            return

        


        self.drum_servo.throttle = 0.5 #half speed
        marker_diff = marker - self.current_marker
        # wait until hitting 