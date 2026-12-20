import pandas as pd

df=pd.DataFrame({
    'ename':['mahesh','suresh','rajesh','ramesh'],
    'dept':['IT','HR','IT','Sales'],
    'esal':[30000,35000,40000,45000]
})

print(df)
print("*************************")
print(df['ename'])
print("*************************")
print(df[['ename','esal']])
print("*************************")
print("single row")
print(df.loc[1])
print(df.iloc[1])
print("*************************")
print("single cell")
print(df.loc[1,'esal'])
print(df.iloc[1,2])
print("*************************")
print("mutliple specific rows")
print(df.loc[[0,2]])
print(df.iloc[[0,2]])
print("*************************")
print("Slice of rows+multiple specific columns")
print(df.loc[0:2,['ename','esal']]) # here stop index is included
print(df.iloc[0:2,[0,2]]) # here stop index is excluded(same like python)

