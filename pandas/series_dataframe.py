import pandas as pd
# series(one column)
salaries=pd.Series([30000,35000,40000])
print(salaries)

# DataFrame(full table(rows+columns))
df=pd.DataFrame(
    {'ename':['suresh','ramesh','rajesh','vignesh','somesh','nitish','sonesh'],
    'esal':[50000,60000,70000,77000,82000,34000,45000]}
)
print(df)

print("********************************")

print(df.head())
print("*********************************")
print(df.head(2))
print("*********************************")
print(df.shape)
print("*********************************")
print(df.columns)
print("*********************************")
# print(df.info)
df.info()
print("*********************************")
print(df.tail(2))