n=[1,2,3]
print(n[-1])
print(sum(n))
print(n[1])
print(n[False])

x=[1,2,3,4]
print(x[::-1])

print([i*2 for i in x])

import numpy as np
import statistics
data=[10,20,30,20,40,120]
print(np.mean(data))
print(np.median(data))
print(statistics.mode(data))

print(0.1+0.2==0.3)

a=20
b=10
if a>10:
    if b>5:
        print("A")
    else:
        print("B")
elif a==20:
    print("C")
else:
    print("D")

sales=[100,200,300,400]
sales=np.array([sales])
with_gst=sales*1.18
print(with_gst)


marks=[45, 78, 32, 90, 61, 28]
marks=np.array([marks])
passed=marks[marks>=40]
print(passed)

import pandas as pd
data={
    'eid':[1,2,3],
    'ename':['suresh','ramesh','rajesh'],
    'esal':[30000,35000,40000]
}

df=pd.DataFrame(data)
print(df)

high_earners=df[df['esal']>32000]
print(high_earners)

df1=pd.read_csv("employees.csv")
print(df1.head())
print(df1.info())

