from machine import Pin, ADC
from time import sleep_us


class Multiplexer_data:
    """Run through the selected multiplexer outputs"""

    def __init__(self, delay_us=20,  sensor_count=6, SelectorPins=[22,26,27],read_pin=28,Activated_Pins=[18,19],Switch_value=35000):
        self.s_pins = [Pin(i,Pin.OUT) for i in SelectorPins]
        self.sensor_count=sensor_count
        self.sensor_pin = ADC(read_pin)
        self.sensor_data=[]
        self.activated_pins=[Pin(i,Pin.OUT) for i in Activated_Pins]
        self.delay_us=delay_us
        self.switch_value=Switch_value
        for i in self.activated_pins:
            i.value(1)
        self.PID_gloval=0
        self.PID_calc=0

    def select_pinners(self, p, pins): #function for selecting "p"th output in the multiplexer (remember to count from zero)
        bin_output = '{0:03b}'.format(p) #converting the output number to binary for multiplex select
        for i in range(3): #binary 7 is 3 digits (1 1 1)
            pins[i].value(int(list(bin_output)[i])) #first pin sets value as first number, second pin sets value as second number....


    def new_PID_scan(self): #function collecting data from all sensors, returning as list
        self.PID_calc=0 #clear list, ready for data
        for i in range(self.sensor_count): #repeat for every sensor
            self.select_pinners(i,self.s_pins)
            sleep_us(1) #buffer time to allow pico to send signal to multiplex, and multiplex to switch output
            self.PID_calc+=self.sensor_pin.read_u16()*(2*i-5)
            #self.PID_calc+=self.sensor_pin.read_u16()*self.PID_value_list[i]
        self.PID_calc/=183000
        if abs(self.PID_calc)<1: self.PID_gloval=self.PID_calc
        elif self.PID_calc<-1: self.PID_gloval=-1
        else: self.PID_gloval=1
        return self.PID_gloval

    def scan_all_sensors(self): #function collecting data from all sensors, returning as list
            sensor_data=[] #clear list, ready for data
            for i in range(self.sensor_count): #repeat for every sensor
                self.select_pinners(i,self.s_pins)
                sleep_us(self.delay_us) #buffer time to allow pico to send signal to multiplex, and multiplex to switch output
                sensor_data.append(self.sensor_pin.read_u16()) #append sensor data, n'th sensor outputs to n'th slot in list
            return sensor_data #returns list of all data ready for processing
    
    def new_new_PID_scan(self): #function collecting data from all sensors, returning as list
        pins = self.s_pins
        sensor_pin = self.sensor_pin
        total = 0
        for i in range(self.sensor_count): #repeat for every sensor
            pins[0].value((i >> 2) & 1)
            pins[1].value((i >> 1) & 1)
            pins[2].value(i & 1)
            sleep_us(1) #buffer time to allow pico to send signal to multiplex, and multiplex to switch output
            total += sensor_pin.read_u16() * (2 * i - 5)
        self.PID_calc = total / 200000
        if abs(self.PID_calc)<1: self.PID_gloval=self.PID_calc
        elif self.PID_calc<-1: self.PID_gloval=-1
        else: self.PID_gloval=1
        return self.PID_gloval
    
    def PID_while(self): #function collecting data from all sensors, returning as list
        self.PID_calc=0 #clear list, ready for data
        red_sum = 0
        for i in range(self.sensor_count): #repeat for every sensor
            self.select_pinners(i,self.s_pins)
            sleep_us(1) #buffer time to allow pico to send signal to multiplex, and multiplex to switch output
            reading = self.sensor_pin.read_u16()
            self.PID_calc+=reading*(2*i-5)
            #self.PID_calc+=self.sensor_pin.read_u16()*self.PID_value_list[i]
            if i == 0 or i == 5:
                red_sum += reading
                
        self.red = red_sum
        self.total = self.PID_calc
        self.PID_calc/=183000
        if abs(self.PID_calc)<1: self.PID_gloval=self.PID_calc
        elif self.PID_calc<-1: self.PID_gloval=-1
        else: self.PID_gloval=1
        return self.PID_gloval, self.red