from machine import PWM, Pin


magnetpin = PWM(Pin(15, Pin.OUT))
magnetpin.freq(20000)

max = 1 << 16

magnetpin.duty_u16(int(0* max))
