from RobotSettings import *

#Base: lucky leaves and exploding seeds

right_hand_motor.run_angle(300, 350, wait=False)
Robot.straight(100)
Robot.curve(150,45)
Robot.straight(190)
right_hand_motor.run_until_stalled(-300, then=Stop.HOLD, duty_limit=60)
Robot.settings(straight_speed=100)
Robot.straight(-10)
right_hand_motor.run_angle(-50, 115, wait=False)
Robot.settings(straight_speed=500)
Robot.straight(-50)
Robot.turn(-45)
left_hand_motor.run_angle(-300, 210, wait=False)
Robot.straight(305)
Robot.curve(150,-45)
Robot.straight(160)
left_hand_motor.run_angle(300, 400)
Robot.turn(45)
Robot.settings(straight_speed=1085, straight_acceleration=1000)
Robot.straight(-900)
