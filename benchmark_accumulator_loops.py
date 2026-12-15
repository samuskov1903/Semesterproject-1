from time import ticks_diff, ticks_us

from Differential_drive import differentieldrive
from stepper_motor import StepperMotor


LEFT_MOTOR_PINS = [0, 1, 2, 3]
RIGHT_MOTOR_PINS = [4, 5, 6, 7]
ITERATIONS = 200
REPEATS = 3


def run_for(robot, iterations):
    for _ in range(iterations):
        robot.acumelator_drive(0)


def run_while(robot, iterations):
    count = 0
    while count < iterations:
        robot.acumelator_drive(0)
        count += 1


def measure(robot, motor_left, motor_right, loop_function):
    left_start = motor_left.total_steps
    right_start = motor_right.total_steps
    start = ticks_us()

    loop_function(robot, ITERATIONS)

    elapsed_us = ticks_diff(ticks_us(), start)
    left_steps = abs(motor_left.total_steps - left_start)
    right_steps = abs(motor_right.total_steps - right_start)
    steps_per_motor = (left_steps + right_steps) // 2
    return elapsed_us, steps_per_motor


motor_left = StepperMotor(LEFT_MOTOR_PINS, pwm_pct=1)
motor_right = StepperMotor(RIGHT_MOTOR_PINS, pwm_pct=1)
robot = differentieldrive(motor_left, motor_right)

for _ in range(10):
    robot.acumelator_drive(0)

results = {
    "for": [0, 0],
    "while": [0, 0],
}

try:
    for repeat in range(REPEATS):
        loops = (
            (("for", run_for), ("while", run_while))
            if repeat % 2 == 0
            else (("while", run_while), ("for", run_for))
        )
        for name, loop_function in loops:
            elapsed_us, steps = measure(
                robot, motor_left, motor_right, loop_function
            )
            results[name][0] += elapsed_us
            results[name][1] += steps
finally:
    robot.stop()

for name in ("for", "while"):
    elapsed_us = results[name][0]
    steps = results[name][1]
    steps_per_second = steps * 1_000_000 // elapsed_us
    print("%s loop: %d commanded steps/s per motor" %
          (name, steps_per_second))
