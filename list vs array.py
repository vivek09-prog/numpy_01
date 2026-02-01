# python list 

# list = [1,2,3,4]
# print("python list multiplication", list*2 )

# # python array
import numpy as np

# ar=np.array([1,2,3,4]) # element wise multip.
# print("python array multiplication", ar*2 )

# efficency of list and numpy 
# list 
import time 
start = time.time()
py_list = [i*2 for i in range(100000000)]
print("list efficency: ", time.time()-start)

# numpy
start = time.time()
arr = np.arange(100000000) *2
print("numpy efficency: ", time.time()-start)