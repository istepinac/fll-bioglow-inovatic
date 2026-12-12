from RobotSettings import * #import general settings

#Base: drone survey mission

Robot.settings(straight_speed=300)
Robot.straight(605)
Robot.settings(straight_speed=950)
Robot.curve(200,-45)
Robot.settings(turn_acceleration=800, turn_rate=700)
Robot.turn(-45)
Robot.turn(95)
Robot.settings(straight_speed=1085, straight_acceleration=1000)
Robot.straight(-1000)
