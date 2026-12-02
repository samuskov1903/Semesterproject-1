from multiplexer_data import Multiplexer_data

from time import time_ns

Bedre=Multiplexer_data()


start=time_ns()
for _ in range(2):
    print(Bedre.new_PID_scan())
end=time_ns()
print((end-start)/1000000)
