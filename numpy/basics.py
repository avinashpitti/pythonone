import numpy as np

a=np.array([[1,2,3],[4,5,6]])
print(a.shape)

# creating arrays
zeroes=np.zeros((2,3)) # creating all zeroes
print(zeroes)

ones=np.ones((4,2))
print(ones)

range_nums=np.arange(0,10,2)
print(range_nums)

space=np.linspace(0,1,5) # 5 evenly spaced numbers from 0 to 1
print(space)

x=np.array([1,2,3])
y=np.array([4,5,6])
print(x+y)
print(x-y)
print(x*3)
print(x*y)
print(x/y)

matrix=np.ones((5,3))
print(matrix)
row=np.array([1,2,3])
print(row)
print(matrix+row)

m=np.array([10,20,30,40,50])

print(m[1:4])
print(m[1:4])==0 # Directly modifies the original array

n=np.array([[1,2,3],[4,5,6]])
print(n.sum())
print(n.mean())
print(n.max())
print(n.max(axis=1)) # maximum of each row
print(n.min())
print(n.min(axis=0)) # minimum of each column

# Reshaping and Transposing
# Reshape changes the shape of an array(without changing the data), and .T transposes it
p=np.array([1,2,3,4,5,6])
print(p.reshape(2,3)) # 2 rows 3 columns
print(p.reshape(2,3).T) # 3 rows 2 cols

