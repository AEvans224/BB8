from adafruit_servokit import ServoKit
from time import sleep

kit = ServoKit(channels=16)
dome = kit.servo[0] #initialize servo on channel 0 of the hat
dome.set_pulse_width_range(500, 2500)
dome.actuation_range = 1800

positions = [0,450,900,1350,1800]

for pos in positions:
    print(f"Moving to {pos}")
    dome.angle = pos
    sleep(4)