import _thread
from time import ticks_diff, ticks_ms, sleep_us

from Differential_drive import differentieldrive
from multiplexer_data import Multiplexer_data
from stepper_motor import StepperMotor


LEFT_MOTOR_PINS = [0, 1, 2, 3]
RIGHT_MOTOR_PINS = [4, 5, 6, 7]
TEST_DURATION_MS = 10_000
REPORT_INTERVAL_MS = 1_000

motor_left = StepperMotor(LEFT_MOTOR_PINS, pwm_pct=1)
motor_right = StepperMotor(RIGHT_MOTOR_PINS, pwm_pct=1)
motor_left.set_step_mode("full")
motor_right.set_step_mode("full")

robot = differentieldrive(motor_left, motor_right)
sensors = Multiplexer_data(0)
scan_running = True


def scan_sensors():
    while scan_running:
        sensors.new_new_PID_scan()


_thread.start_new_thread(scan_sensors, ())

start_ms = ticks_ms()
last_report_ms = start_ms
last_left_steps = motor_left.total_steps
last_right_steps = motor_right.total_steps

try:
    while ticks_diff(ticks_ms(), start_ms) < TEST_DURATION_MS:
        robot.acumelator_drive(sensors.PID_gloval)
        sleep_us(200)
        
        now_ms = ticks_ms()
        elapsed_ms = ticks_diff(now_ms, last_report_ms)
        if elapsed_ms >= REPORT_INTERVAL_MS:
            left_steps = abs(motor_left.total_steps - last_left_steps)
            right_steps = abs(motor_right.total_steps - last_right_steps)
            left_rate = left_steps * 1000 // elapsed_ms
            right_rate = right_steps * 1000 // elapsed_ms
            total_rate = (left_steps + right_steps) * 1000 // (elapsed_ms * 2)
            print("Left: %d, right: %d, combined: %d steps/s" %
                  (left_rate, right_rate, total_rate))
            last_left_steps = motor_left.total_steps
            last_right_steps = motor_right.total_steps
            last_report_ms = now_ms
finally:
    scan_running = False
    robot.stop()
