import _thread
from time import sleep, time_ns
from sensor import Sensor
from Differential_drive import differentieldrive
from stepper_motor import StepperMotor
from Navigation import Navigation
from multiplexer_data import Multiplexer_data



sensor1_pin = 28
sensor1_led_pin = 27
sensor2_pin = 26
sensor2_led_pin = 22
leftmotor_pins = [0, 1, 2, 3]
rightmotor_pins = [4, 5, 6, 7]
wheel_diameter = 8.6
wheel_base = 24.5


ldrleft = Sensor(sensor1_pin, sensor1_led_pin)
ldrleft.light_led("on")
ldrright = Sensor(sensor2_pin, sensor2_led_pin)
ldrright.light_led("on")


motorleftfull = StepperMotor(leftmotor_pins, pwm_pct=0.2)
motorrightfull = StepperMotor(rightmotor_pins, pwm_pct=0.2)
motorleftmicro = StepperMotor(leftmotor_pins, pwm_pct=0.2)
motorrightmicro = StepperMotor(rightmotor_pins, pwm_pct=0.2)
motorleftfull.set_step_mode("full")
motorrightfull.set_step_mode("full")
motorleftmicro.set_step_mode(4)
motorrightmicro.set_step_mode(4)

robot = differentieldrive(motorleftfull, motorrightfull, wheel_diameter, wheel_base)

sensors = Multiplexer_data(0)

latest_adjust = 0.0
scan_error = None
scan_running = True
scan_lock = _thread.allocate_lock()

def scan_sensors():
    global latest_adjust, scan_error
    while scan_running:
        try:
            new_adjust = sensors.new_PID_scan()
        except Exception as error:
            scan_lock.acquire()
            scan_error = repr(error)
            scan_lock.release()
            return

        scan_lock.acquire()
        latest_adjust = new_adjust
        scan_lock.release()

_thread.start_new_thread(scan_sensors, ())

try:
    while True:
        scan_lock.acquire()
        adjust = latest_adjust
        error = scan_error
        scan_lock.release()

        if error is not None:
            raise RuntimeError("Sensor scanning failed: " + error)

        robot.acumelator_drive(adjust)
finally:
    scan_running = False
    robot.stop()
