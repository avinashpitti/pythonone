import numpy as np
prices=np.array([100,200,300,400])
# In python list if we do prices*2 it repeats the list, here the operation applies to every single element
print(prices*2)
print(prices*1.18)
print(prices+50)

a=np.array([10,20,30])
b=np.array([1,2,3])
print(a+b)
print(a*b)

# Boolean Filtering
print("**************Boolean Filtering******************")
marks = np.array([45, 78, 32, 90, 61, 28])
print(marks >= 40) #It gives boolean values
passed=marks[marks >= 40]
print(passed)

# multiple conditions
mid_range=marks[(marks>=40) & (marks <=80)]
print(f'mid_range:{mid_range}')

extremes=marks[(marks<40) |(marks>80)]
print(f"extremes:{extremes}")