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
