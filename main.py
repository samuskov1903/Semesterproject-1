import _thread
from time import sleep, time_ns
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

"""try:
    while True:
        robot.acumelator_drive(sensors.PID_gloval)
        
finally:
    scan_running = False
    robot.stop()"""

left_steps_start = motorleftfull.total_steps
right_steps_start = motorrightfull.total_steps
start_ns = time_ns()

for _ in range(1000):
    robot.acumelator_drive(sensors.PID_gloval)

elapsed_ns = time_ns() - start_ns
print("Loop took", elapsed_ns / 1_000_000_000, "seconds")

left_steps = motorleftfull.total_steps - left_steps_start
right_steps = motorrightfull.total_steps - right_steps_start
average_steps = (left_steps + right_steps) / 2
steps_per_meter = robot.cm_to_steps(100)
distance_m = average_steps / steps_per_meter
print("Estimated speed:", calculate_speed_m_s(distance_m, elapsed_ns), "m/s")


robot.stop()