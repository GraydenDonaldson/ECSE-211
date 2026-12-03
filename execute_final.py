from traceback import print_exc
from final_robot import FinalRobot
from utils.brick import reset_brick


def parsed_input(title):
    return map(int, input(title).replace("(", "").replace(")", "").split(", "))

x_entrance_1, y_entrance_1 = parsed_input("Coordinates of street entrance s1 (x, y): ")
x_entrance_2, y_entrance_2 = parsed_input("Coordinates of street entrance s2 (x, y): ")
x_entrance = (x_entrance_1 + x_entrance_2) / 2
y_entrance = (y_entrance_1 + y_entrance_2) / 2
x_drop_1, y_drop_1 = parsed_input("Coordinates of dropoff d1 (x, y): ")
x_drop_2, y_drop_2 = parsed_input("Coordinates of dropoff d2 (x, y): ")
x_drop = (x_drop_1 + x_drop_2) / 2
y_drop = (y_drop_1 + y_drop_2) / 2


suzuki = FinalRobot(
    left_motor_id= "A",
    right_motor_id= "B",
    fan_motor_id= None,
    left_color_sensor_id=  1,
    right_color_sensor_id=  3,
    ultrasonic_sensor_id=  4,
    touch_sensor_id=2
)

def back_to_wall(robot):
    x, y = robot.x_pos(), robot.y_pos()
    if x > 7*robot.SQUARE_DIM:
        # Top
        robot.face_angle(180)
    elif x < robot.SQUARE_DIM:
        # Bottom
        robot.face_angle(0)
    elif y > 3 * robot.SQUARE_DIM:
        # Right
        robot.face_angle(270)
    else:
        # Left
        robot.face_angle(90)


try:
    suzuki.safest_to_point(x_entrance, y_entrance)
    suzuki.map.map_street()
    suzuki.safest_to_point(0, 0)
    input("Wait for sensor to be changed out")
    # TODO: setup new sensor info here:

    suzuki.safest_to_point(x_entrance, y_entrance)
    suzuki.map.replay_map()
    suzuki.safest_to_point(x_drop, y_drop)
    # TODO: rotate robot here
    back_to_wall(suzuki)
    suzuki.empty_contents()
    suzuki.safest_to_point(0, 0)


    
except KeyboardInterrupt:
    print("Manualluy Interupted")
except suzuki.TaskCompleted:
    print("Successfully completed goal, terminated")
except Exception:
    print_exc()
finally:
    suzuki.simple(0, 0)
    reset_brick()
