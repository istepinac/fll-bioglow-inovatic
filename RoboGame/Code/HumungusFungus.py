from RobotSettings import * 


Robot.straight(700)
left_hand_motor.run_angle(-1000, 300)
Robot.settings(straight_speed=1085)
Robot.straight(-100)
Robot.straight(100)
left_hand_motor.run_angle(1000, 300)
Robot.straight(-900)