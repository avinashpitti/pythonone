import numpy as np

# a flat 1D array with 12 numbers
arr=np.arange(1,13)

# Turn it into 3 rows and 4 columns
matrix=arr.reshape(3,4)
# matrix=arr.reshape(3,3) you can't reshape 12 elements into 3*3,total elements must match
print(matrix)
