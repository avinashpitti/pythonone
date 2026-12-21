# axis : when you run a function like sum(),mean(),max() on a 2D array, it tells which direction to collapse
# axis=0---> collapses down the rows(gives one result per column)
# axis=1---> collapses across the columns(gives one result per row)
import numpy as np
arr=np.arange(1,13)
matrix=arr.reshape(3,4)
print(matrix)
print(matrix.sum())
print(matrix.sum(axis=0))
print(matrix.sum(axis=1))