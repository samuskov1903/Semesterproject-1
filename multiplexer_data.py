from machine import Pin, ADC, PWM
from time import sleep_us

20, 8 , [19, 18, 22], 26, [9,10], 15
class Multiplexer_data:
    """Run through the selected multiplexer outputs"""

    def __init__(self, delay_us=20,  sensor_count=8, SelectorPins=[19,18,22],read_pin=26,Activated_Pins=[9,10], magnet_pin = 15 , Switch_value=37000):
        self.s_pins = [Pin(i,Pin.OUT) for i in SelectorPins]
        self.sensor_count=sensor_count
        self.sensor_pin = ADC(read_pin)
        self.sensor_data=[]
        self.delay_us = delay_us
        self.activated_pins=[Pin(i,Pin.OUT) for i in Activated_Pins]
        self.delay_us=delay_us
        self.switch_value=Switch_value
        for i in self.activated_pins:
            i.value(1)
        self.PID_value_list=[0,-6,-4,-1,1.75,2.75,6.75,0]
        self.PID_gloval=0
        self.PID_calc=0
        self.temp_sensor_data_liste = 0
        self.sensor_data_liste = []
        self.magnet_pin = PWM(Pin(magnet_pin, Pin.OUT))
        self.magnet_status = False

    def select_pinners(self, p, pins): #function for selecting "p"th output in the multiplexer (remember to count from zero)
        bin_output = '{0:03b}'.format(p) #converting the output number to binary for multiplex select
        for i in range(3): #binary 7 is 3 digits (1 1 1)
            pins[i].value(int(list(bin_output)[i])) #first pin sets value as first number, second pin sets value as second number....

    def scan_one_sensor(self, sensor):
        self.select_pinners(sensor,self.s_pins)
        sleep_us(self.delay_us)
        return self.sensor_pin.read_u16()

    def scan_selected_sensors(self,sensors):
        self.temp_sensor_data_liste=[]
        for i in sensors:
            self.select_pinners(i,self.s_pins)
            sleep_us(self.delay_us)
            self.temp_sensor_data_liste.append(self.sensor_pin.read_u16())
        self.sensor_data_liste = self.temp_sensor_data_liste
        return self.sensor_data_liste

    def scan_all_sensors(self): #function collecting data from all sensors, returning as list
        sensor_data=[] #clear list, ready for data
        for i in range(self.sensor_count): #repeat for every sensor
            self.select_pinners(i,self.s_pins)
            sleep_us(self.delay_us) #buffer time to allow pico to send signal to multiplex, and multiplex to switch output
            sensor_data.append(self.sensor_pin.read_u16()) #append sensor data, n'th sensor outputs to n'th slot in list
        return sensor_data #returns list of all data ready for processing

    def delay_test(self,i):
        sensor_data=[]
        self.select_pinners(7,self.s_pins)
        for _ in range(i):
            self.select_pinners(4,self.s_pins)
            sensor_data.append(self.sensor_pin.read_u16())
            #sleep_us(1)
        return sensor_data

    def bin_scan_all_sensors(self):
        sensor_data=[] #clear list, ready for data
        for i in range(self.sensor_count): #repeat for every sensor
            self.select_pinners(i,self.s_pins)
            sleep_us(self.delay_us) #buffer time to allow pico to send signal to multiplex, and multiplex to switch output
            if self.sensor_pin.read_u16()<=self.switch_value:
                sensor_data.append(1)
            else:
                sensor_data.append(0)
        return sensor_data #returns list of all data ready for processing


    def PID_scan_all_sensors(self):
        val=sum(a*b for a,b in zip(self.scan_all_sensors(),self.PID_value_list))/300000
        if val<1 and val>-1: return val
        elif val<-1: return -1
        else: return 1

    def new_PID_scan(self): #function collecting data from all sensors, returning as list
        pins = self.s_pins
        self.PID_calc=0 #clear list, ready for data
        for i in range(self.sensor_count): #repeat for every sensor
            pins[0].value((i >> 2) & 1)
            pins[1].value((i >> 1) & 1)
            pins[2].value(i & 1)
            sleep_us(1) #buffer time to allow pico to send signal to multiplex, and multiplex to switch output
            self.PID_calc+=self.sensor_pin.read_u16()*self.PID_value_list[i]
        self.PID_calc/=200000
        if self.PID_calc<1 and self.PID_calc>-1: self.PID_gloval=self.PID_calc
        elif self.PID_calc<-1: self.PID_gloval=-1
        else: self.PID_gloval=1
    def toggle_magnet(self, procent=0.6) :
        self.magnet_pin.freq(20000)
        max = 1 << 16
        if self.magnet_status == False:
            self.magnet_pin.duty_u16(int(procent* max))
            self.magnet_status = True 
        elif self.magnet_status == True :
            self.magnet_pin.duty_u16(0)
            self.magnet_status = False
    def turn_magnet(self, status, procent = 0.8):
        max = 1 << 16
        self.magnet_pin.freq(20000)
        if status == "on":
            self.magnet_pin.duty_u16(int(procent* max))
            self.magnet_status = True
        elif status == "off":
            self.magnet_pin.duty_u16(0)
            self.magnet_status = False

    def new_new_PID_scan(self): #function collecting data from all sensors, returning as list
        pins = self.s_pins
        sensor_pin = self.sensor_pin
        total = 0
        for i in range(self.sensor_count): #repeat for every sensor
            pins[0].value((i >> 2) & 1)
            pins[1].value((i >> 1) & 1)
            pins[2].value(i & 1)
            sleep_us(1) #buffer time to allow pico to send signal to multiplex, and multiplex to switch output
            total += sensor_pin.read_u16() * (2 * i - 7)
        self.PID_calc = total / 200000
        if abs(self.PID_calc)<1: self.PID_gloval=self.PID_calc
        elif self.PID_calc<-1: self.PID_gloval=-1
        else: self.PID_gloval=1
        return self.PID_gloval



