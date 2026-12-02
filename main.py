from time import sleep, sleep_ms, time_ns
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


motorleftfull = StepperMotor(leftmotor_pins, pwm_pct=0.3)
motorrightfull = StepperMotor(rightmotor_pins, pwm_pct=0.3)
motorleftmicro = StepperMotor(leftmotor_pins, pwm_pct=0.2)
motorrightmicro = StepperMotor(rightmotor_pins, pwm_pct=0.2)
motorleftfull.set_step_mode("full")
motorrightfull.set_step_mode("full")
motorleftmicro.set_step_mode(4)
motorrightmicro.set_step_mode(4)

robot = differentieldrive(motorleftfull, motorrightfull, wheel_diameter, wheel_base)

sensors = Multiplexer_data()

# tog 5.31 sekunder før optimering

start = time_ns()
for i in range(1000):
    adjust = sensors.PID_scan_all_sensors()
    robot.acumelator_drive(adjust)

end = time_ns()
print((end-start)/1000000)
robot.stop()
