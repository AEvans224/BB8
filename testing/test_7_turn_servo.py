from adafruit_servokit import ServoKit
from time import sleep

kit = ServoKit(channels=16)
dome = kit.servo[0] #initialize servo on channel 0 of the hat
dome.set_pulse_width_range(800, 2200)
dome.actuation_range = 2520

#center
dome.angle = 1260

# positions = [0,360,720]

# for pos in positions:
#     print(f"Moving to {pos}")
#     dome.angle = pos
#     sleep(5)