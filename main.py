import _thread
from time import sleep, time_ns, sleep_us
from Differential_drive import differentieldrive
from stepper_motor import StepperMotor
from multiplexer_data import Multiplexer_data



leftmotor_pins = [0, 1, 2, 3]
rightmotor_pins = [4, 5, 6, 7]



motorleft = StepperMotor(leftmotor_pins, pwm_pct=0.4)
motorright = StepperMotor(rightmotor_pins, pwm_pct=0.4)
motorleft.set_step_mode("full")
motorright.set_step_mode("full")


robot = differentieldrive(motorleft, motorright)

sensors = Multiplexer_data(0)

scan_running = True

def scan_sensors():
    while scan_running:
        sensors.new_PID_scan()

#_thread.start_new_thread(scan_sensors, ())




try:
    """    for i in range(100):
            robot.acumelator_drive(sensors.PID_gloval)
            sleep_us(700)
        for i in range(100):
            robot.acumelator_drive(sensors.PID_gloval)
            sleep_us(500)
        while True:
            robot.acumelator_drive(sensors.PID_gloval)
            sleep_us(170)
    
    while True:
            robot.acum_drive_slow(sensors.PID_gloval, 10000)
            """
            
    while True:
        print(sensors.)
        

finally:
    scan_running = False
    robot.stop()
    
