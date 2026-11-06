from adafruit_servokit import ServoKit
import time

kit = ServoKit(channels=16)
servo = kit.servo[0]

# Center the servo using a 1500 µs pulse
servo.set_pulse_width_range(1000, 2000)
servo.angle = 90

time.sleep(2)
print("Servo commanded to center.")