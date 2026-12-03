from time import sleep

class Map:
    
    MIN_DISTANCE_TO_WALL = 10.0 # cm

    def __init__(self, robot) -> None:
        self.robot = robot
        self.step_list = []

    
    def replay_map(self):
        for step in self.step_list:
            step()
        
    def _in_street_zone(self):
        return (-0 <= self.robot.x_pos() <= 7*30.48 and -0 <= self.robot.y_pos() <= 3*30.48)

    def map_street(self):
        """
        Assumes that the robot is facing the entrance into the street at the entrance
        """
        # Move to center of the block
        self.robot.go_distance(self.robot.SQUARE_DIM*.75)
        last_x, last_y = self.robot.x_pos(), self.robot.y_pos()
        while self._in_street_zone():
            self.robot.update_odometer()
            self.robot.correct_odometer()
            if self.robot.ultrasonic_sensor_distance() >= 30:
                dis = ((last_x-self.robot.x_pos())**2 + (last_y-self.robot.y_pos())**2)**0.5
                self.step_list.append(lambda: self.robot.go_distance(dis))
                step = lambda: self.robot.turn_left_arc(90)
                self.step_list.append(step)
                step()

            elif self.robot.touch_sensor.is_pressed():
                self.robot.go_distance_back(self.robot.SQUARE_DIM)
                dis = ((last_x-self.robot.x_pos())**2 + (last_y-self.robot.y_pos())**2)**0.5
                self.step_list.append(lambda: self.robot.go_distance(dis))
                step = lambda: self.robot.turn_right_arc(90)
                self.step_list.append(step)
                step()
            self.robot.simple(self.robot.SPEED,self.robot.SPEED)
                
            sleep(self.robot.LOOP_DOWNTIME)
        