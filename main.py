import _thread
from time import sleep, time_ns, sleep_us
from Differential_drive import differentieldrive
from stepper_motor import StepperMotor
from multiplexer_data import Multiplexer_data


def calculate_speed_m_s(distance_m, elapsed_ns):
    if elapsed_ns <= 0:
        raise ValueError("elapsed_ns must be greater than zero")
    return distance_m / (elapsed_ns / 1_000_000_000)



sensor1_pin = 28
sensor1_led_pin = 27
sensor2_pin = 26
sensor2_led_pin = 22
leftmotor_pins = [0, 1, 2, 3]
rightmotor_pins = [4, 5, 6, 7]
wheel_diameter = 8.6
wheel_base = 24.5


motorleftfull = StepperMotor(leftmotor_pins, pwm_pct=1)
motorrightfull = StepperMotor(rightmotor_pins, pwm_pct=1)
motorleftfull.set_step_mode("full")
motorrightfull.set_step_mode("full")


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
        sleep_us(150)
finally:
    scan_running = False
    robot.stop()

