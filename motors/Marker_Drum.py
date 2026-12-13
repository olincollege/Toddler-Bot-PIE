"""
Code for controlling marker drum with servo, switching between markers in the drum
with a continuous servo, and moving markers to/away from the board with a regular servo.
"""

import RPi.GPIO as GPIO
from gpiozero import Servo, AngularServo

class MarkerDrum:
    """
    manage drum and markers
    """
    def __init__(self):
        """
        Connect to and initialize servos
        """
        # label pins
        self.switch_pin = 16
        drum_pin = 17
        io_pin = 18

        # set up limit switch
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.switch_pin)
        GPIO.add_event_detect(self.switch_pin, GPIO.BOTH, callback=self.switch_callback, bouncetime=200)
        self.switch_state = GPIO.input(self.switch_pin)
        self.prev_switch_state = GPIO.input(self.switch_pin)

        # set up servos
        self.io_servo = AngularServo(io_pin)
        self.drum_servo = Servo(drum_pin)

        # set pull marker back and stop any drum movement
        self.io_servo.angle = 0
        self.drum_servo.value = 0.0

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
            self.io_servo.angle = 90
            self.out = True
            return

        # pull marker back in for switching
        self.io_servo.angle = 0

        # if requested position is in, stop
        if marker == 0:
            self.out = False
            return

        # determine number of positions to switch
        marker_diff = marker - self.current_marker
        if marker_diff < 1:
            marker_diff += 5

        # rotate until reaching requested marker
        for _ in range(marker_diff):
            self.move_to_marker()

        # push marker back out and update position
        self.io_servo.angle = 90
        self.out = True
        self.current_marker = marker


    def move_to_marker(self):
        """
        Rotate drum until reaching a marker
        """
        self.drum_servo.value = 0.2 # 20% speed, CHANGE FOR DEBUGGING
        while True:
            if self.switch_state != self.prev_switch_state and self.switch_state == GPIO.LOW:
                self.prev_switch_state = self.switch_state
                break
        self.drum_servo.value = 0.0


    def switch_callback(self, channel):
        self.switch_state = GPIO.input(self.switch_pin)


    def cleanup(self):
        GPIO.cleanup()


if __name__ == "__main__":
    #drum = MarkerDrum()
    while True:
        print()