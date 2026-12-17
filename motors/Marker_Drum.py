"""
Code for controlling marker drum with servo, switching between markers in the drum
with a continuous servo, and moving markers to/away from the board with a regular servo.
"""

from gpiozero import Servo, AngularServo
import RPi.GPIO as GPIO
import time

class MarkerDrum:
    """
    manage drum and markers
    """
    def __init__(self):
        """
        Connect to and initialize servos
        """
        # label pins
        self.switch_pin = 4
        drum_pin = 18
        io_pin = 23

        # set up limit switch
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.switch_pin, GPIO.IN, pull_up_down=GPIO.PUD_DOWN) #maybe up?
        self.switch_state = False

        # set up servos
        self.io_servo = AngularServo(io_pin)
        self.drum_servo = Servo(drum_pin)

        # calibrate io servo
        self.io_servo.min()
        self.io_servo.max()
        time.sleep(0.5)
        
        # move drum to marker if it isn't already
        #if GPIO.input(self.switch_pin):
        #    self.switch_state = True
        #else:
        self.move_to_marker()

        # pull marker back and stop any drum movement
        self.io_servo.angle = None
        self.drum_servo.value = None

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
            time.sleep(0.5)
            self.io_servo.angle = None
            self.out = True
            return

        # pull marker back in for switching
        self.io_servo.angle = 90
        time.sleep(0.5)
        self.io_servo.angle = None
        self.out = False

        # if requested position is in, stop
        if marker == 0:
            return

        # determine number of positions to switch
        marker_diff = marker - self.current_marker
        if marker_diff < 1:
            marker_diff += 5

        # rotate until reaching requested marker
        for _ in range(marker_diff):
            self.move_to_marker()
            time.sleep(0.2)

        # push marker back out and update position
        self.io_servo.angle = 0
        time.sleep(0.5)
        self.io_servo.angle = None
        self.out = True
        self.current_marker = marker


    def move_to_marker(self):
        """
        Rotate drum until reaching a marker
        """
        self.drum_servo.value = 0.2
        if not GPIO.input(self.switch_pin):
            time.sleep(0.3)
        while True:
            if not GPIO.input(self.switch_pin):
                if not self.switch_state:
                    self.switch_state = True
                    break
            else:
                self.switch_state = False
            time.sleep(0.1)
        self.drum_servo.value = None


    def press_callback(self):
        self.prev_switch_state = self.switch_state
        self.switch_state = True

    def release_callback(self):
        self.prev_switch_state = self.switch_state
        self.switch_state = False


if __name__ == "__main__":
    drum = MarkerDrum()
    time.sleep(2)
    print('hi chat')
    # 1 for not pressed, 0 for pressed
    #drum.move_to_marker()
    #time.sleep(1)
    #drum.move_to_marker()
    drum.switch_marker(3)
    time.sleep(1)
    drum.switch_marker(1)
    time.sleep(1)
    drum.switch_marker(0)
    #while True:
        # LIMIT SWITCH
        #print(GPIO.input(4))
        #time.sleep(0.01)

        # DRUM SERVO
        #drum.io_servo.angle = 90
        #time.sleep(0.5)
        #drum.drum_servo.value = None
        #time.sleep(1)
        #drum.drum_servo.value = 0.2
        #time.sleep(1)

        # IO SERVO
        #drum.io_servo.angle = 0
        #time.sleep(0.5)
        #drum.io_servo.angle = None
        #time.sleep(1)
        #drum.io_servo.angle = 90
        #time.sleep(0.5)
        #drum.io_servo.angle = None
        #time.sleep(1)
