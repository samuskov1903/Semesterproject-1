import _thread
from time import sleep, time_ns, sleep_us
from Differential_drive import differentieldrive
from stepper_motor import StepperMotor
from multiplexer_data import Multiplexer_data
from Navigation import Navigation

sensor1_pin = 28
sensor1_led_pin = 27
sensor2_pin = 26
sensor2_led_pin = 22
leftmotor_pins = [0, 1, 2, 3]
rightmotor_pins = [4, 5, 6, 7]
wheel_diameter = 9.47
wheel_base = 23.5


motorleftfull = StepperMotor(leftmotor_pins, pwm_pct=0.2)
motorrightfull = StepperMotor(rightmotor_pins, pwm_pct=0.2)
motorleftfull.set_step_mode(4)
motorrightfull.set_step_mode(4)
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
        sensors.new_PID_scan()
        sensors.scan_selected_sensors([0,7])



_thread.start_new_thread(scan_sensors, ())
threshold = 40000
delay = 0.002
ruter = Navigation()
sleep(2) 

try:
    robotfull.drive_to_junction_bedre("end", delay, robotmicro, sensors, threshold)
    sleep(1)
    sensors.turn_magnet("on", 1)    
    sleep(1)
    robotfull.drive_to_junction_bedre("backward180", delay, robotmicro, sensors, threshold)
finally: 
    robotfull.stop()
    scan_running = False
    sensors.turn_magnet("off")
"""for _ in ruter.første_rute_3_tilbage :
    robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
robotfull.stop()"""


"""try :
    for rute in ruter.første_rute:
        for retning in rute :
            robotfull.drive_to_junction_bedre(retning, delay, robotmicro,sensors,threshold)
        sleep(1)
        sensors.toggle_magnet(1)
        sleep(1)
finally: 
    print("done")
    sensors.turn_magnet("off")
    robotfull.stop()"""


"""
try : 
    for _ in ruter.rutestart:
        robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
    for _ in ruter.rute1frem:
        robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
    for _ in ruter.rute1tilbage:
        robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
    for _ in ruter.rute2frem:
        robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
    for _ in ruter.rute2tilbage:
        robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
    for _ in ruter.rute3frem:
        robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
    for _ in ruter.rute3tilbage:
        robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
    for _ in ruter.rute4frem:
        robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
    for _ in ruter.rute4tilbage:
        robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
    for _ in ruter.rute5frem:
        robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
    for _ in ruter.rute5tilbage:
        robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
finally:
    scan_running = False
    robotfull.stop()
"""