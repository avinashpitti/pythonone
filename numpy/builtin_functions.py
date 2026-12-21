import numpy as np
sales=np.array([120,350,200,350,90,500,200])
print(np.sum(sales))
print(np.mean(sales))
print(np.median(sales))
print(np.min(sales))
print(np.max(sales))
print(np.std(sales)) #standard deviation

# finding positions
print("************** finding positions******************")
print(np.argmax(sales)) # Index of max value
print(np.argmin(sales)) # Index of min value

# finding unique values
print('unique values')
print(np.unique(sales))
print('unique values+ how many times each appears')
values,counts=np.unique(sales,return_counts=True)
print(values)
print(counts)

# sort
print("***************sorting values**************")
print(np.sort(sales))
print(np.sort(sales)[::-1])

# conditional logic
print("************conditional logic****************")
labels=np.where(sales >=250,'High','Low')
print(labels)