from machine import Pin, PWM
from time import sleep
import math
class StepperMotor:
    def __init__(self, pins, pwm_pct=0.15, frequency=20_000):
# Configure the four PWM outputs.
# Store each step sequence under a separate mode name.
# Keep track of the currently selected mode.
        self.outputs = [PWM(Pin(p, Pin.OUT)) for p in pins]
        for output in self.outputs:
            output.freq(frequency)
        val = pwm_pct
        self.modes = {
            "full": [
                [val, val, 0, 0],
                [0, val, val, 0],
                [0, 0, val, val],
                [val, 0, 0, val]
            ],
            "half": [
                [val, 0, 0, 0],
                [val, val, 0, 0],
                [0, val, 0, 0],
                [0, val, val, 0],
                [0, 0, val, 0],
                [0, 0, val, val],
                [0, 0, 0, val],
                [val, 0, 0, val]
            ]
        }
        self.current_mode = "full"
        self.sequence = self.modes[self.current_mode]
        self.step_index = 0
        self.total_steps = 0
        self.precompute()

    def precompute(self):
        conv_steps = []
        for step in self.sequence:
            conv_step = []
            for duty_cycle in step:
                conv_step.append(int(duty_cycle * 65535))
            conv_steps.append(conv_step)
        self.pwm_sequence = conv_steps

    def _set_pwm_step(self, step):
        for output, duty_cycle in zip(self.outputs, step):
            output.duty_u16(duty_cycle)

    def set_step_mode(self, mode):
        if isinstance(mode, int):
            seq_name = f"micro_{mode}"
            self.modes[seq_name] = list(reversed(self.generate_microstep_sequence(mode)))
            self.current_mode = seq_name
        elif mode in self.modes:
            self.current_mode = mode
        else:
            raise ValueError("Ugyldig mode. Brug 'full', 'half' eller et heltal (f.eks. 4, 8) for microstepping.")

        self.sequence = self.modes[self.current_mode]
        self.step_index = 0
        self.precompute()

    def set_step(self, step):
        for output, duty_cycle in zip(self.outputs, step):
            output.duty_u16(int(duty_cycle * 65535))

    def step_once(self, direction="forward"):
        if direction not in ("forward", "backward"):
            raise ValueError("Fehler: Retningen skal være 'forward' eller 'backward'.")

        self._set_pwm_step(self.pwm_sequence[self.step_index])
        if direction == "forward":
            self.step_index = (self.step_index + 1) % len(self.sequence)
            self.total_steps += 1
        else:
            self.step_index = (self.step_index - 1) % len(self.sequence)
            self.total_steps -= 1

    def stop(self):
        for output in self.outputs:
            output.duty_u16(0)
