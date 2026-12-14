import _thread
from time import sleep, time_ns, sleep_us
from Differential_drive import differentieldrive
from stepper_motor import StepperMotor
from multiplexer_data import Multiplexer_data



leftmotor_pins = [0, 1, 2, 3]
rightmotor_pins = [4, 5, 6, 7]



motorleftfull = StepperMotor(leftmotor_pins, pwm_pct=0.8)
motorrightfull = StepperMotor(rightmotor_pins, pwm_pct=0.8)
motorleftfull.set_step_mode("full")
motorrightfull.set_step_mode("full")


robot = differentieldrive(motorleftfull, motorrightfull)

sensors = Multiplexer_data(0)

scan_running = True

def scan_sensors():
    global scan_error
    while scan_running:
        sensors.new_PID_scan()

_thread.start_new_thread(scan_sensors, ())




try:
    """for i in range(100):
        robot.acumelator_drive(sensors.PID_gloval)
        sleep_us(700)
    for i in range(100):
        robot.acumelator_drive(sensors.PID_gloval)
        sleep_us(500)
    while True:
        robot.acumelator_drive(sensors.PID_gloval)
        sleep_us(170)"""
finally:
    scan_running = False
    robot.stop()
    
