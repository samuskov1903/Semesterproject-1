import _thread
from time import sleep, time_ns
from Differential_drive import differentieldrive
from stepper_motor import StepperMotor
from multiplexer_data import Multiplexer_data
from Navigation import Navigation

leftmotor_pins = [0, 1, 2, 3]
rightmotor_pins = [4, 5, 6, 7]
wheel_diameter = 9.47
wheel_base = 23.5


motorleftfull = StepperMotor(leftmotor_pins, pwm_pct=0.3)
motorrightfull = StepperMotor(rightmotor_pins, pwm_pct=0.3)
motorleftfull.set_step_mode(3) 
motorrightfull.set_step_mode(3)
motorleftmicro = StepperMotor(leftmotor_pins, pwm_pct=0.2)
motorrightmicro = StepperMotor(rightmotor_pins, pwm_pct=0.2)
motorleftmicro.set_step_mode(4)
motorrightmicro.set_step_mode(4)



robotfull = differentieldrive(motorleftfull, motorrightfull, wheel_diameter, wheel_base)
robotmicro = differentieldrive(motorleftmicro, motorrightmicro, wheel_diameter, wheel_base)
sensors = Multiplexer_data(20, 8 , [19, 18, 22], 26, [9,10], 15)

scan_running = True

def scan_sensors():
    global scan_error
    while scan_running:
        sensors.scan_selected_sensors([0,7])
        sensors.new_PID_scan()


_thread.start_new_thread(scan_sensors, ())
threshold = 35000
delay = 0.00125
ruter = Navigation()
sleep(2) 

#while True: 
#    print(sensors.PID_gloval)
#    sleep(0.5)

try :
    robotfull.drive_bane(ruter.final_rute, delay, robotmicro, sensors, threshold)
finally:
    scan_running = False
    sensors.turn_magnet("off")
    robotfull.stop()
