from time import time,time_ns
from multiplexer_data import Multiplexer_data
pid_value=0.2
drive=True

Bedre=Multiplexer_data()

def race_car_drive(self,duration,delay_ms):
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