import _thread
from time import sleep, time_ns, sleep_us
from Differential_drive import differentieldrive
from stepper_motor import StepperMotor
from multiplexer_data import Multiplexer_data



leftmotor_pins = [0, 1, 2, 3]
rightmotor_pins = [4, 5, 6, 7]



motorleft = StepperMotor(leftmotor_pins, pwm_pct=1)
motorright = StepperMotor(rightmotor_pins, pwm_pct=1)
motorleft.set_step_mode("full")
motorright.set_step_mode("full")


robot = differentieldrive(motorleft, motorright)

sensors = Multiplexer_data(0)

scan_running = True

def scan_sensors():
    while scan_running:
        sensors.new_new_PID_scan()
        

_thread.start_new_thread(scan_sensors, ())



#sleep(3)

try:
    while True:
        robot.acumelator_drive(sensors.PID_gloval)
        sleep_us(200)
        if sensors.PID_gloval<-0.9:
            for _ in range(400):
                motorleft.step_once()
                #motorright.step_once("backwards")
                sleep_us(600)
            for _ in range(600):
                robot.acumelator_drive(0)
                sleep_us(450)
                
            for _ in range(400):
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(250)
            for _ in range(3300):
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(4500)
finally:
    scan_running = False
    robot.stop()

"""
try:
    for i in range(100):
        robot.acumelator_drive(sensors.PID_gloval)
        sleep_us(700)
    for i in range(100):
        robot.acumelator_drive(sensors.PID_gloval)
        sleep_us(500)
    while True:
        robot.acum_drive_slow(sensors.PID_gloval, 70)

        


finally:
    scan_running = False
    robot.stop()
    """
