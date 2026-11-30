import final_robot
from utils.brick import reset_brick
from traceback import print_exc

suzuki = final_robot.FinalRobot(
        left_motor_id="A", 
        right_motor_id="B", 
        fan_motor_id="C",
        left_color_sensor_id= 1, 
        right_color_sensor_id=3, 
        ultrasonic_sensor_id = 4)
    try:
        suzuki.turn_right_angle(45)
        suzuki.go_distance(suzuki.SQUARE_DIM/3)
        suzuki.turn_right_angle(45)
        suzuki.go_distance(suzuki.SQUARE_DIM/3)
        
    except KeyboardInterrupt:
        print("Manualluy Interupted")
    except suzuki.TaskCompleted:
        print("Successfully completed goal, terminated")
    except Exception:
        print_exc()
    finally:
        suzuki.simple(0, 0)
        reset_brick()