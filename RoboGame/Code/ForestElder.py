#Base: forest elder, keystone species, leafcutter frenzy and window to the past

from RobotSettings import *

Robot.straight(550)
right_hand_motor.run_angle(300, 200)
Robot.straight(-180)
right_hand_motor.run_angle(-300, 200)
Robot.turn(-30)
Robot.straight(300)
Robot.turn(30)
Robot.curve(140,90)
right_hand_motor.run_angle(1000, 200, wait=False)
left_hand_motor.run_angle(1000, 300)
right_hand_motor.run_angle(-1000, 200, wait=False)
left_hand_motor.run_angle(-1000, 300)

Robot.straight(-100)
Robot.turn(-30)
Robot.straight(-50)
Robot.turn(30)
Robot.straight(-340)

Robot.turn(135)
Robot.settings(straight_speed=80)
Robot.straight(-140)
Robot.settings(straight_speed=1000)
Robot.straight(40)
Robot.turn(-90)
Robot.straight(400)
Robot.curve(800,30)

