from time import sleep

class Map:
    
    MIN_DISTANCE_TO_WALL = 10.0 # cm

    def __init__(self, robot) -> None:
        self.robot = robot
        self.step_list = []

    
    def replay_map(self):
        for step in self.step_list:
            step()
        
    def _at_exit(self, x_exit, y_exit):
        return (((self.robot.x_pos() - x_exit*self.robot.SQUARE_DIM) ** 2) + ((self.robot.y_pos() - y_exit*self.robot.SQUARE_DIM) ** 2))**0.5 <= self.robot.POINT_TARGET_ERROR # Cm

    def map_street(self, x_exit, y_exit):
        """
        Assumes that the robot is facing the entrance into the street at the entrance
        """
        # Move to center of the block
        self.robot.go_distance(self.robot.SQUARE_DIM/2)
        last_x, last_y = self.robot.x_pos, self.robot.y_pos
        while not self._at_exit(x_exit, y_exit):
            self.robot.update_odometer()
            if self.robot.ultrasonic_sensor_distance() >= 100:
                dis = ((last_x-self.x_pos())**2 + (last_y-self.y_pos())**2)**0.5
                self.step_list.append(lambda: self.robot.go_distance())
                step = lambda: self.robot.turn_right_arc(90)
                self.step_list.append(step)
                step()

            elif self.robot.touch_sensor.is_pressed():
                self.robot.go_distance_back(self.robot.SQUARE_DIM/2)
                dis = ((last_x-self.x_pos())**2 + (last_y-self.y_pos())**2)**0.5
                self.step_list.append(lambda: self.robot.go_distance())
                step = lambda: self.robot.turn_left_arc(90)
                self.step_list.append(step)
                step()
                
                
            sleep(self.robot.LOOP_DOWNTIME)
        