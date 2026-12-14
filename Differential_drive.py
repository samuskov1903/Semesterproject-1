
# Coordinate the two stepper motors for driving and turning.
class differentieldrive :
    def __init__(self, left, right):
        #sets object variables
        self.motorleft = left
        self.motorright = right
        self.count_R = float(0)
        self.count_L = float(0)


    def stop(self):
        # Turn off both motors.
        self.motorleft.stop()
        self.motorright.stop()  
        
    
    def acumelator_drive(self, adjust):
        # Use accumulator counters to distribute steering adjustments over individual steps.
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
