from time import sleep, time, time_ns, ticks_ms, ticks_us
import math


# Coordinate the two stepper motors for driving and turning.
class differentieldrive :
    def __init__(self, left, right, wheel_dia, wheel_base):
        # Store the motors and the wheel measurements.
        self.motorleft = left
        self.motorright = right
        self.wheel_dia = wheel_dia
        self.wheel_base = wheel_base
        self.wheel_circumfrence = self.wheel_base * math.pi
        self.wheel_rev = self.wheel_circumfrence/(self.wheel_dia*math.pi)
        self.count_R = float(0)
        self.count_L = float(0)


    def stop(self):
        # Turn off both motors.
        self.motorleft.stop()
        self.motorright.stop()  
        
    def turn_on_wheel_robot_steps(self, steps, direction, delay) : # Turn around one wheel for a specified number of steps.
            # Move only the wheel on the outside of the turn.
            try:
                for _ in range(round(steps)):
                    if direction == "left":
                        self.motorright.step_once("forward")
                    elif direction == "right":
                        self.motorleft.step_once("forward")
                        
                    sleep(delay)
            finally :
                self.stop()  
                    
    def turn_on_wheel_robot_angle(self, angle, direction, delay):
        # Turn around one stationary wheel by moving the other wheel along an arc.
        # Convert the requested angle into motor steps.
        step_360_degree = self.wheel_rev * 50 * len(self.motorleft.sequence)
        step_1_degree = step_360_degree/360
        steps = angle*step_1_degree * 2
        
        # Select the moving wheel based on the turn direction.
        self.turn_on_wheel_robot_steps(steps, direction, delay)   
        
    def turn_on_point_robot_steps(self, steps, direction, delay) : # Turn in place using both wheels.
            try:
                for _ in range(round(steps)):
                    if direction == "left":
                        self.motorright.step_once("forward")
                        self.motorleft.step_once("backward")            
                    elif direction == "right" :
                        self.motorright.step_once("backward")
                        self.motorleft.step_once("forward")
                    sleep(delay)
            finally :
                # Stop both wheels when the turn is complete or interrupted.
                self.stop()      

    def turn_on_point_robot_angle(self, angle, direction, delay=0.02): # Turn in place through an angle.
        # Convert the requested angle into motor steps.
        step_360_degree = self.wheel_rev*50*len(self.motorleft.sequence)
        steps = angle*(step_360_degree/360)     
        # Move both wheels in opposite directions.
        self.turn_on_point_robot_steps(steps, direction, delay)

  
    def drive_robot_steps(self, steps, direction="forward", delay=0.01) : # Drive both wheels for a number of steps.
        # Use each motor's step index to preserve its current phase.
        try:
            for _ in range(round(steps)):
                self.motorright.step_once(direction)
                self.motorleft.step_once(direction)
                sleep(delay)
        finally:
            self.stop()
            
    def cm_to_steps(self, dist_cm):
            # Convert a distance in centimeters into wheel rotations.
            self.dist_cm = dist_cm 
            revs_for_dist = self.dist_cm/(self.wheel_dia*math.pi) # Convert distance to wheel rotations.
            steps_for_dist = revs_for_dist * len(self.motorright.modes[self.motorright.current_mode])*50 # Convert wheel rotations to motor steps.
            return steps_for_dist # Return the required number of motor steps.

    def move_dist(self, distance_cm, direction, delay=0.01): # Move a distance in the requested direction.
        # Convert the distance into steps and drive both wheels.
        steps = round(self.cm_to_steps(distance_cm))
        self.drive_robot_steps(steps, direction, delay)
        self.stop()

    def turn_curve_cm(self, cm, direction, delay, ratio) :
        steps = self.cm_to_steps(cm)
        self.turn_curve(steps, direction, delay, ratio)
    def turn_curve(self, steps, direction, delay, ratio):
        try:
            for _ in range(round(steps)):
                if direction == "right" :
                    for _ in range(ratio):
                        self.motorright.step_once("forward")
                        sleep(delay/steps)
                    self.motorleft.step_once("forward")
                    sleep(delay)
                elif direction == "left" :
                    for _ in range(ratio):
                        self.motorleft.step_once("forward")
                        sleep(delay/steps)
                    self.motorright.step_once("forward")
                    sleep(delay)
        finally:
            self.stop()
            
    def turn_curve_bedre(self, tid, delay_left, delay_right):
        time_event_left = ticks_us()
        time_event_right = ticks_us()
        time_start = ticks_us() + tid*1000000
        delay_left_us = delay_left*1000000
        delay_right_us = delay_right*1000000
        try:
            while time_start >= time_event_left or time_start >= time_event_right:
                if time_event_left <= ticks_us():
                    self.motorleft.step_once("forward")
                    time_event_left = ticks_us() + delay_left_us
                if time_event_right <= ticks_us():
                    self.motorright.step_once("forward")
                    time_event_right = ticks_us()+ delay_right_us
        finally:
            self.stop()
        
        
    def follow_line_2_sensor(self, robotmicro, 
                    move_delay, move_amount, ldrright, 
                    ldrleft, switch, threshold, turn_delay, turn_amount, ratio,):
        while True :
            if ldrright.bin_read(switch ,threshold) == 0:
                robotmicro.turn_curve_cm(turn_amount, "left", turn_delay, ratio)
            elif ldrleft.bin_read(switch, threshold) == 0:
                robotmicro.turn_curve_cm(turn_amount, "right", turn_delay, ratio)
            self.move_dist(move_amount, "forward", move_delay)
            
            
    def drive_to_junction(self, direction, delay, robotmicro, ldrleft, ldrright, sensor_wheel_distance=16, switch=30000, threshold=2000):
        turned = False
        if direction == "left" :
            while turned == False:
                self.move_dist(1,"forward", delay)
                if ldrleft.bin_read(switch, threshold) == 0:
                    self.move_dist(sensor_wheel_distance, "forward", delay)
                    robotmicro.turn_on_point_robot_angle(90, "left", delay)
                    turned = True
        elif direction == "right" :
            while turned == False:
                self.move_dist(1, "forward", delay)
                if ldrright.bin_read(switch, threshold) == 0:
                    self.move_dist(sensor_wheel_distance, "forward", delay)
                    robotmicro.turn_on_point_robot_angle(90, "right", delay)
                    turned = True
        elif direction == "left45" :
            while turned == False:
                self.move_dist(1,"forward", delay)
                if ldrleft.bin_read(switch, threshold) == 0:
                    self.move_dist(sensor_wheel_distance, "forward", delay)
                    robotmicro.turn_on_point_robot_angle(45, "left", delay)
                    turned = True
        elif direction == "right45" :
            while turned == False:
                self.move_dist(1, "forward", delay)
                if ldrright.bin_read(switch, threshold) == 0:
                    self.move_dist(sensor_wheel_distance, "forward", delay)
                    robotmicro.turn_on_point_robot_angle(45, "right", delay)
                    turned = True
        elif direction == "end" :
            while turned == False:
                self.move_dist(1, "forward", delay)
                if ldrright.bin_read(switch, threshold) == 0 or ldrleft.bin_read(switch, threshold) == 0:
                    turned = True
        elif direction == "straight" :
            while turned == False:
                self.move_dist(1, "forward", delay)
                if ldrright.bin_read(switch, threshold) == 0 or ldrleft.bin_read(switch, threshold) == 0:
                    turned = True
                    self.move_dist(sensor_wheel_distance,"forward", delay)
        elif direction == "backward180":
            self.move_dist(5, "backward", delay)
            self.turn_on_point_robot_angle(180, "left", delay)
        self.stop()
    def acumelator_drive(self, adjust):

        self.count_R += 1
        self.count_L += 1

        if adjust > 0:
            self.count_L -= adjust
        elif adjust < 0:
            self.count_R += adjust

        if self.count_R >= 1:
            self.motorright.step_once("forward")
            self.count_R -= 1
        
        if self.count_L >= 1:
            self.motorleft.step_once("forward")
            self.count_L -= 1 
    def drive_to_junction_bedre(self, direction, delay, robotmicro, sensors,threshold, sensor_wheel_distance=24.5):
        turned = False
        if direction == "left" :
            while turned == False:
                if sensors.sensor_data_liste[1] > threshold:
                    robotmicro.move_dist(sensor_wheel_distance, "forward", 2*delay)
                    robotmicro.turn_on_point_robot_angle(90, "left", 2*delay)
                    turned = True
                self.acumelator_drive(sensors.PID_gloval)                
                sleep(delay)
        elif direction == "right" :
            while turned == False:
                if sensors.sensor_data_liste[0] > threshold:
                    robotmicro.move_dist(sensor_wheel_distance, "forward",2* delay)
                    robotmicro.turn_on_point_robot_angle(90, "right", 2*delay)
                    turned = True
                self.acumelator_drive(sensors.PID_gloval) 
                sleep(delay)
        elif direction == "left70" :
            while turned == False:
                if sensors.sensor_data_liste[1] > threshold:
                    robotmicro.move_dist(sensor_wheel_distance, "forward", 2*delay)
                    robotmicro.turn_on_point_robot_angle(70, "left", 2*delay)
                    turned = True
                self.acumelator_drive(sensors.PID_gloval) 
                sleep(delay)
        elif direction == "right70" :
            while turned == False:
                if sensors.sensor_data_liste[0] > threshold:
                    robotmicro.move_dist(sensor_wheel_distance, "forward", 2*delay)
                    robotmicro.turn_on_point_robot_angle(70, "right", 2*delay)
                    turned = True
                self.acumelator_drive(sensors.PID_gloval)
                sleep(delay)
        elif direction == "left45" :
            while turned == False:
                if sensors.sensor_data_liste[1] > threshold:
                    robotmicro.move_dist(sensor_wheel_distance, "forward", 2*delay)
                    robotmicro.turn_on_point_robot_angle(50, "left", 2*delay)
                    turned = True
                self.acumelator_drive(sensors.PID_gloval) 
                sleep(delay)
        elif direction == "right45" :
            while turned == False:
                if sensors.sensor_data_liste[0] > threshold:
                    robotmicro.move_dist(sensor_wheel_distance, "forward", 2*delay)
                    robotmicro.turn_on_point_robot_angle(50, "right", 2*delay)
                    turned = True
                self.acumelator_drive(sensors.PID_gloval)
                sleep(delay)
        elif direction == "endon" :
            sensors.turn_magnet("on", 1)
            while turned == False:
                if sensors.sensor_data_liste[1] > threshold or sensors.sensor_data_liste[0] > threshold:
                    turned = True
                robotmicro.acumelator_drive(sensors.PID_gloval)
                sleep(delay)
        elif direction == "endoff" :
            while turned == False:
                if sensors.sensor_data_liste[1] > threshold or sensors.sensor_data_liste[0] > threshold:
                    turned = True
                robotmicro.acumelator_drive(sensors.PID_gloval)
                sleep(delay)
            sensors.turn_magnet("off", 1)
        elif direction == "straight" :
            while turned == False:
                if sensors.sensor_data_liste[1] > threshold or sensors.sensor_data_liste[0] > threshold:
                    robotmicro.move_dist(6, "forward", 2*delay)
                    turned = True
                self.acumelator_drive(sensors.PID_gloval)
                sleep(delay)
        elif direction == "backward180":
            robotmicro.move_dist(2, "backward", 4*delay)
            robotmicro.turn_on_point_robot_angle(180, "left", 2*delay)
            robotmicro.move_dist(sensor_wheel_distance, "backward", 2*delay)
        elif direction == "passright":
            while turned == False:
                if sensors.sensor_data_liste[0] > threshold:
                    robotmicro.move_dist(6, "forward", 2*delay)
                    robotmicro.turn_on_wheel_robot_angle(25, "left", 2*delay)
                    turned = True
                self.acumelator_drive(sensors.PID_gloval)
                sleep(delay)
        elif direction == "passleft" :
            while turned == False:
                if sensors.sensor_data_liste[1] > threshold:
                    robotmicro.move_dist(6, "forward", 2*delay)
                    robotmicro.turn_on_wheel_robot_angle(25, "right", 2*delay)
                    turned = True
                self.acumelator_drive(sensors.PID_gloval)
                sleep(delay)
        self.stop()
"""        
    def race_car_drive(self,duration, adjust):
        time_end=time()+duration
        while time_end > time():
            while time_event<time_ns():
                accumulator_left = accumulator_left + 1
                accumulator_right = accumulator_right + 1

                if pid_value>0:
                    accumulator_left = accumulator_left - pid_value
                else:
                    accumulator_right = accumulator_right + pid_value

                if accumulator_left>1:
                    left_motor.step_once()
                    accumulator_left = accumulator_left -1

                if accumulator_right>1:
                    right_motor.step_once()
                    accumulator_right = accumulator_right -1
"""                 
