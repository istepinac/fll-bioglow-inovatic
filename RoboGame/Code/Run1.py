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

Robot.straight(785)
Robot.turn(40)
left_hand_motor.run_angle(800, 200)
Robot.turn(-108)
Robot.straight(30)
right_hand_motor.run_angle(100, 215)
right_hand_motor.run_angle(-50, 60)
right_hand_motor.run_angle(-400, 155)
Robot.settings(straight_speed=1085, straight_acceleration=1000)
left_hand_motor.run_angle(800, 200, wait=False)
Robot.curve(-320,-150)