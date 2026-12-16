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



sleep(1)

try:
    while True:
        robot.acumelator_drive(sensors.PID_gloval)
        sleep_us(400)
        if sensors.PID_gloval<-0.8:
            for _ in range(1950): # first 2/3 of small curves
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(375)
            for _ in range(800):
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(600)
            for _ in range(600): #last 1/3 of small curves
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(400)
            for _ in range(100): # ramp up
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(200)
            for _ in range(100): #ramp up
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(100)
            for _ in range(1500): # straight
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(60)
            for _ in range(2500): # big corner
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(110)
            for _ in range(1450): # 2nd straight
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(40)
            for _ in range(50): # slow down for small curves
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(250)
finally:
    scan_running = False
    robot.stop()
    
    
"""while True:
    print(sensors.PID_gloval)
"""



