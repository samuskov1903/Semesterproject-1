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



sleep(4)    

try:    
    for ramp_step in range(1000):
        delay_us = 2000 - (ramp_step * 1750 // 999)
        robot.acumelator_drive(sensors.PID_gloval)
        sleep_us(delay_us)


    while True:
        robot.acumelator_drive(sensors.PID_gloval)
        sleep_us(150)
        if sensors.PID_gloval < -0.4:
            for _ in range(2450): # big corner
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(150)
            for _ in range(900): # 2nd straight
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(100)
            for _ in range(2300): #blind curve
                robot.acumelator_drive(-0.29)
                sleep_us(90)
            for i in range(600):
                robot.acumelator_drive(sensors.PID_gloval*i/600-0.28*(1-i/600))
                sleep_us(120)
            for _ in range(50): #finish straight
                robot.acumelator_drive(sensors.PID_gloval)
                sleep_us(120)

finally:
    scan_running = False
    robot.stop()



