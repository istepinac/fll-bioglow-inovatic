from RobotSettings import *

# Base: checking lucky leaves and reaching roots


Robot.straight(800)
Robot.turn(67)
Robot.straight(-40)
left_hand_motor.run_angle(2000, 300)
Robot.straight(40)
Robot.turn(-135)
Robot.straight(20)
right_hand_motor.run_angle(80, 215)
right_hand_motor.run_angle(-50, 60)
right_hand_motor.run_angle(-400, 155)
Robot.settings(straight_speed=1085, straight_acceleration=1000)
left_hand_motor.run_angle(800, 200, wait=False)
Robot.curve(-320,-170)