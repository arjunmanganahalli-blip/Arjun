import numpy as np
n1=np.array([1,2.4,3])
n2=np.array([2,3,4])
import time
start_time=time.time()
n3=n1+n2
end_time=time.time()
print(np.array(n3))
print("Time:",end_time-start_time)
print(n1.nbytes)
print(n2.nbytes)
print(n3.nbytes)
l1=list((1,2.4,3))
l2=list((2,3,4))
l3=[x+y for x,y in zip(l1,l2)]
import sys
print(sys.getsizeof(l1[0])*len(l1))
print(sys.getsizeof(l2[0])*len(l2))
print(sys.getsizeof(l3[0])*len(l3))

