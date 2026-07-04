# Dome servo control class for BB8

class Dome:
    def __init__(self, servo):
        self.servo = servo
        self.servo.set_pulse_width_range(500, 2500)     # Servo range is 0.0005 seconds to 0.0025 seconds
        self.servo.actuation_range = 1800

    def center(self):
        self.servo.angle = 900  # Center position

    def rotate(self, angle):
        if 0 <= angle <= 1800:
            self.servo.angle = angle
        else:
            raise ValueError("Angle must be between 0 and 1800 degrees.")

 #TODO: Test what angle is actually left and right. The current values are just guesses based on the actuation range of 1800 degrees.   
    def look_left(self):
        self.servo.angle = 0  # Left position

    def look_right(self):
        self.servo.angle = 1800  # Right position