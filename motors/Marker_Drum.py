"""
Code for controlling marker drum with servo, switching between markers in the drum
with a continuous servo, and moving markers to/away from the board with a regular servo.
"""

import RPi.GPIO as GPIO

# 0 is out, 90 is in

class MarkerDrum:
    """
    manage drum and markers
    """
    def __init__(self):
        """
        Connect to and initialize servos
        """
        # set up limit switch
        switch_pin = 16 # change from 16 to pin
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(switch_pin)
        self.switch_state = GPIO.input(switch_pin)
        GPIO.add_event_detect(switch_pin, GPIO.BOTH, callback=self.switch_callback, bouncetime=200)

        # connect to pwm pins
        drum_pwm = pwmio.PWMOut(board.A2, frequency=50) # current pin set to A2, change
        io_pwm = pwmio.PWMOut(board.A3, duty_cycle=2**15, frequency=50) # pin set to A3, change

        # initialize variables for servos and limit switch
        self.drum_servo = servo.ContinuousServo(drum_pwm)
        self.io_servo = servo.Servo(io_pwm)
        self.limit_switch = digitalio.DigitalInOut(board.A4) # pin set to A4, change

        # set pull marker back and stop any drum movement
        self.drum_servo.throttle = 0.0
        self.io_servo.angle = 90

        # initialize position variables
        self.current_marker = 1
        self.out = False


    def switch_marker(self, marker):
        """
        Move marker in or out and switch, COUNTER CLOCKWISE
        """
        # if already in position, do nothing
        if (marker == 0 and not self.out) or (marker == self.current_marker and self.out):
            return

        # if the correct marker is selected but not out, push marker out
        if marker == self.current_marker:
            self.io_servo.angle = 0
            self.out = True
            return

        # pull marker back in for switching
        self.io_servo.angle = 90

        # if requested position is in, stop
        if marker == 0:
            self.out = False
            return

        # determine number of positions to switch
        marker_diff = marker - self.current_marker
        if marker_diff < 1:
            marker_diff += 5

        # rotate until reaching requested marker
        pos = 0
        self.drum_servo.throttle = 0.2 # 20% speed, CHANGE FOR DEBUGGING
        while pos < marker_diff:
            limit_switch_reading = 0.0
            for _ in range(100):
                limit_switch_reading += self.limit_switch.value
            if limit_switch_reading > 50.0:
                pos += 1
        self.drum_servo.throttle = 0.0

        # push marker back out and update position
        self.out = True
        self.current_marker = marker


    def switch_callback(self, channel):
        self.switch_state = GPIO.input(16) # CHANGE 16!!!


if __name__ == "__main__":
    drum = MarkerDrum()