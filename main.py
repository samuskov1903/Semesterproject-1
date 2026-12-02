import _thread
from time import sleep, time_ns
from Differential_drive import differentieldrive
from stepper_motor import StepperMotor
from multiplexer_data import Multiplexer_data



sensor1_pin = 28
sensor1_led_pin = 27
sensor2_pin = 26
sensor2_led_pin = 22
leftmotor_pins = [0, 1, 2, 3]
rightmotor_pins = [4, 5, 6, 7]
wheel_diameter = 8.6
wheel_base = 24.5


motorleftfull = StepperMotor(leftmotor_pins, pwm_pct=0.4)
motorrightfull = StepperMotor(rightmotor_pins, pwm_pct=0.4)
motorleftfull.set_step_mode("half")
motorrightfull.set_step_mode("half")


robot = differentieldrive(motorleftfull, motorrightfull, wheel_diameter, wheel_base)

sensors = Multiplexer_data(0)

scan_running = True

def scan_sensors():
    global scan_error
    while scan_running:
        sensors.new_PID_scan()


_thread.start_new_thread(scan_sensors, ())

try:
    while True:
        robot.acumelator_drive(sensors.PID_gloval)
        print(sensors.PID_gloval)
        
finally:
    scan_running = False
    robot.stop()
