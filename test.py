#test script
from dome import Dome
from adafruit_servokit import ServoKit

kit = ServoKit(channels=16)

dome = Dome(kit.servo[0])
dome.center()

