from time import ticks_diff, ticks_us

from multiplexer_data import Multiplexer_data


ITERATIONS = 100
REPEATS = 5


def benchmark(scan_function):
    start = ticks_us()
    for _ in range(ITERATIONS):
        scan_function()
    return ticks_diff(ticks_us(), start)


sensors = Multiplexer_data()
scan_methods = (
    ("new_PID_scan", sensors.new_PID_scan),
    ("new_new_PID_scan", sensors.new_new_PID_scan),
)

# Warm up both methods before measuring.
for _, scan_function in scan_methods:
    for _ in range(5):
        scan_function()

totals = {name: 0 for name, _ in scan_methods}

for repeat in range(REPEATS):
    methods = scan_methods if repeat % 2 == 0 else tuple(reversed(scan_methods))
    for name, scan_function in methods:
        elapsed_us = benchmark(scan_function)
        totals[name] += elapsed_us
        print("%s: %.1f us/scan" % (name, elapsed_us / ITERATIONS))

print("Average over %d scans:" % (ITERATIONS * REPEATS))
for name, _ in scan_methods:
    print("%s: %.1f us/scan" % (name, totals[name] / (ITERATIONS * REPEATS)))
