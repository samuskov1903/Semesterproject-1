import _thread
from time import sleep, time_ns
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
test_tid = 0
proces_tid = 0

def scan_sensors():
    global scan_error
    while scan_running:
        sensors.scan_selected_sensors([0,7])
        sensors.new_PID_scan()

testrute = ["backward180", "right", "left", 
            "straight", "left70", "passleft",
            "passleft", "passleft", "passleft",
            "left70", "straight", "right", "left"]




_thread.start_new_thread(scan_sensors, ())
threshold = 40000
delay = 0.001
ruter = Navigation()
sleep(2) 

"""try:
    for _ in ruter.anden_rute_5_frem:
        robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
    sleep(2)
    for _ in ruter.anden_rute_5_tilbage:
        robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
finally: 
    robotfull.stop()
    scan_running = False
    sensors.turn_magnet("off")"""
"""for _ in ruter.anden_rute_2_tilbagealt :
    robotfull.drive_to_junction_bedre(_, delay, robotmicro, sensors, threshold)
robotfull.stop()"""

#while True: 
#    print(sensors.PID_gloval)
#    sleep(0.5)


try :
    for dims in ruter.final_rute:
        for rute in dims:
            for retning in rute : 
                robotfull.drive_to_junction_bedre(retning, delay, robotmicro,sensors,threshold)
                sleep(0.1)
            sleep(0.5)
finally: 
    print("done")
    sensors.turn_magnet("off")
    robotfull.stop()
"""while True:
    robotfull.acumelator_drive(sensors.PID_gloval)"""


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