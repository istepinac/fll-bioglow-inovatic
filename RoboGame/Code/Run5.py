from RobotSettings import *

#Base: lucky leaves and exploding seeds

right_hand_motor.run_angle(300, 350, wait=False)
Robot.straight(100)
Robot.curve(150,45)
Robot.straight(190)
right_hand_motor.run_until_stalled(-300, then=Stop.HOLD, duty_limit=60)
Robot.straight(-20)
right_hand_motor.run_angle(-600, 300, wait=False)
Robot.straight(-50)
Robot.turn(-45)
left_hand_motor.run_angle(-300, 160, wait=False)
Robot.straight(300)
Robot.curve(150,-45)
Robot.straight(190)
left_hand_motor.run_angle(300, 300)
Robot.turn(45)
Robot.settings(straight_speed=1085, straight_acceleration=1000)
Robot.straight(-900)
