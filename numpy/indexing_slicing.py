import numpy as np

# 1D array indexing & slicing(works just like python lists)
a=np.array([10,20,30,40,50])
print(a[0]) #1st item
print(a[-1]) #last item
print(a[1:4]) 
print(a[:3])
print(a[::2])#every second item

# 2D array indexing & slicing
# For 2D arrays you separate the rows and column sections with a comma
print("************2D array********************")
b=np.array(
    [
        [10,20,30],
        [40,50,60],
        [70,80,90]
    ]
)

print(b[0])
print(b[2])
print(b[0][0])
print(b[2][1])