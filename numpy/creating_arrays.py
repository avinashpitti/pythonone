import numpy as np
a=np.array([1,2,3,4])
print(a)
b=np.array([[1,2,3],[4,5,6]])
print(b)

print(b.shape)
print(b.ndim)
print(b.size)
print(b.dtype)

nums=np.arange(1,10,2)
print(nums)

c=np.array([
    [[1,2,3],
    [4,5,6]],
    [[7,8,9],
     [10,11,12]]
])
print(c.shape) # 2 layers, each 2 rows * 3 columns
print(c.ndim) # 3 dimensional
print(c.size)