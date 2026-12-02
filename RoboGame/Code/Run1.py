from RobotSettings import *

#Base: checking lucky leaves and reaching roots



# left_hand_motor.run_angle(50, 25, wait=False)
# Robot.straight(785)
# Robot.turn(35)

# left_hand_motor.run_angle(800, 30)
# Robot.turn(-5)
# Robot.straight(-25)
# left_hand_motor.run_angle(800, 170, wait=False)
# Robot.straight(25)
# wait(300)

# Robot.turn(-98)
# Robot.straight(30)
# right_hand_motor.run_angle(100, 215)
# right_hand_motor.run_angle(-50, 60)
# right_hand_motor.run_angle(-400, 155)
# Robot.settings(straight_speed=1085, straight_acceleration=1000)
# left_hand_motor.run_angle(800, 200, wait=False)
# Robot.curve(-320,-150)

Robot.straight(800)
Robot.turn(65)
Robot.straight(-40)
left_hand_motor.run_angle(2000, 300)
Robot.straight(40)
Robot.turn(-133)
right_hand_motor.run_angle(80, 215)
right_hand_motor.run_angle(-50, 60)
right_hand_motor.run_angle(-400, 155)
Robot.settings(straight_speed=1085, straight_acceleration=1000)
left_hand_motor.run_angle(800, 200, wait=False)
Robot.curve(-320,-170)