import numpy as np
import time

n = 1000000

python_list = list(range(n))
numpy_array = np.arange(n)

start = time.time()
result = [x * 2 for x in python_list]
print("Python List:", time.time() - start)

start = time.time()
result = numpy_array * 2
print("NumPy Array:", time.time() - start)