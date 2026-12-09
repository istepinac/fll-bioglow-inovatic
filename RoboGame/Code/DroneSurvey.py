from RobotSettings import * #import general settings

#Base: drone survey mission

Robot.settings(straight_speed=300)
Robot.straight(620)
Robot.settings(straight_speed=950)
Robot.curve(250,-45)
Robot.settings(turn_acceleration=800, turn_rate=400)
Robot.turn(-35)
Robot.turn(85)
Robot.settings(straight_speed=1085, straight_acceleration=1000)
Robot.straight(-1000)
