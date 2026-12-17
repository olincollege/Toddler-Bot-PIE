from scanning.svgconversioncode import get_path_of_robot
from position.calculate_position import *
from motors.stepper_test import MoveMotors
from position.I2cSensors import Sensors
from motors.Marker_Drum import MarkerDrum
#from tkinter import Tk
#from tkinter.filedialog import askopenfilename
#from matplotlib import pyplot as plt
import time

# scan SVG for image


def write_long_strokes():
    points = [(914.0, -400.0, 0), (914.0, -600.0, 1), (445.0, -488.0, 1), (1340.0, -643.0, 1)]
    current_lengths = (915.0, 915.0)

    for point in points:
        next_lengths = calculate_next_position(*point[:2])
        diff_lengths = calculate_position_difference(current_lengths, next_lengths)
        # move motors to pull string by diff_length
        current_lengths = next_lengths

def write_short_strokes(length, motors):
    points = [(914.0, -400.0, 0), (914.0, -600.0, 1), (445.0, -488.0, 1), (1340.0, -643.0, 1)]
    current_lengths = (1035.0, 995.0)

    for point in points:
        next_lengths = calculate_next_position(*point[:2])
        dist = calculate_position_difference(current_lengths, next_lengths)
        diff = split_lengths_list(dist, length)
        for d in diff:
            #print(f"left: {d[0]}, right: {d[1]}")
            motors.move(d)
        current_lengths = next_lengths

    return_dist = calculate_position_difference(current_lengths, (1035.0, 995.0))
    return_diff = split_lengths_list(return_dist, length)
    for d in return_diff:
        #print(f"left: {d[0]}, right: {d[1]}")
        motors.move(d)


def draw_with_subpoints(motors, drum, sensors, points, dist):
    """
    draw by linearly spacing points
    """
    theta_l, theta_r = sensors.Encoders() #encoder readings
    #print(theta_l, theta_r)
    phi = sensors.IMU() #IMU reading
    initial_pos, _ = calculate_current_position(theta_l, theta_r, phi)
    #print(f'left: {theta_l}, right: {theta_r}, pos: {initial_pos}')
    points.append((*initial_pos, 0))

    for point in points:
        print('STARTING NEW POINT')
        # break down point into coordinates and marker number
        coords = point[:-1]
        marker = point[2]
        
        #print(f'moving to point {coords}')
        
        theta_l, theta_r = sensors.Encoders() #encoder readings
        phi = sensors.IMU() #IMU reading
        try:
            current_pos, _ = calculate_current_position(theta_l, theta_r, phi)
        except RuntimeError:
            time.sleep(3)
            theta_l, theta_r = sensors.Encoders()
            phi = sensors.IMU()
            current_pos, _ = calculate_current_position(theta_l, theta_r, phi)
        subpoints = space_points_linearly(current_pos, coords, dist)

        draw_line(motors, sensors, drum, subpoints, dist, marker)


def draw_line(motors, sensors, drum, subpoints, dist, marker):
    with open('./angle_readings.txt', 'a') as f:
       f.write('NEW POINT\n')
    drum.switch_marker(marker)
    theta_l, theta_r = sensors.Encoders()
    phi = sensors.IMU()
    try:
        _, current_lengths = calculate_current_position(theta_l, theta_r, phi)
    except RuntimeError:
        time.sleep(3)
        theta_l, theta_r = sensors.Encoders()
        phi = sensors.IMU()
        _, current_lengths = calculate_current_position(theta_l, theta_r, phi)
    for i in range(len(subpoints)):
        theta_l, theta_r = sensors.Encoders() #encoder readings
        phi = sensors.IMU() #IMU reading
        try:
            current_pos, current_lengths = calculate_current_position(theta_l, theta_r, phi)
        except RuntimeError:
            time.sleep(3)
            theta_l, theta_r = sensors.Encoders()
            phi = sensors.IMU()
            current_pos, current_lengths = calculate_current_position(theta_l, theta_r, phi)
        """if sqrt((current_pos[0] - subpoints[i][0])**2 + (current_pos[1] - subpoints[i][1])**2) > 2*dist:
            print('correcting?')
            print(current_pos)
            print(subpoints[i])
            # if marker is out of position, wait and read position again
            time.sleep(3)
            theta_l, theta_r = sensors.Encoders() #encoder readings
            phi = sensors.IMU() #IMU reading
            current_pos, current_lengths = calculate_current_position(theta_l, theta_r, phi)
            print(current_pos)
            print(subpoints[i])
            if sqrt((current_pos[0]-subpoints[i-1][0])**2 + (current_pos[1] - subpoints[i-1][1])**2) > 2*dist:
                # if maker is STILL out of position, get points to go back
                print('CORRECTING!')
                drum.switch_marker(0)
                error_dist = calculate_position_difference(current_lengths, correct_lengths)
                motors.move(error_dist)
                drum.switch_marker(marker)
                #subsubpoints = space_points_linearly(current_pos, subpoints[i-1], dist)
                #draw_line(motors, sensors, drum, subsubpoints, dist, 0)
                #drum.switch_marker(marker)
                theta_l, theta_r = sensors.Encoders()
                phi = sensors.IMU()
                _, current_lengths = calculate_current_position(theta_l, theta_r, phi)"""
        next_lengths = calculate_next_position(*subpoints[i], phi)
        diff_lengths = calculate_position_difference(current_lengths, next_lengths)
        #print(current_lengths)
        #print(next_lengths)
        #print(diff_lengths)
        motors.move(diff_lengths) # Move motors by length difference
        correct_lengths = current_lengths


if __name__ == "__main__":
    #Tk().withdraw()
    #filename = askopenfilename()
    
    #points = [(914.0, -400.0, 0), (914.0, -600.0, 1), (445.0, -488.0, 1), (1340.0, -643.0, 1)]
    #points = get_path_of_robot(filename)
    #colors = ['k.', 'r.', 'g.', 'b.', 'c.', 'y.']
    #plt.figure()
    #plt.plot([point[0] for point in points], [point[1]+1145 for point in points])
    #for point in points:
    #    plt.plot(point[0], point[1], colors[point[2]])
    #plt.xlim((0, 1829))
    #plt.ylim((-1000,0))
    #plt.show()
    

    motors = MoveMotors((1,0))
    drum = MarkerDrum()
    sensors = Sensors()
    time.sleep(3)
    points = [(914.0, -400.0, 0), (914.0, -600.0, 1), (445.0, -488.0, 1), (1340.0, -643.0, 1)]
    #points = [(914.0, -400.0, 0)]
    draw_with_subpoints(motors, drum, sensors, points, 5.0)
