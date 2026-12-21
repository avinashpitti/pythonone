import pandas as pd

df = pd.DataFrame({
    'ename': ['suresh', 'ramesh', 'rajesh', 'mahesh'],
    'dept':  ['IT', 'HR', None, 'Sales'],
    'esal':  [30000, 35000, 40000, None]
})

print(df)
# adding a new column bonus calculated from salary
df['bonus']=df['esal']*0.10
print(df)

#  add a column with a fixed value for every row
df['company']='TechCorp'
print(df)

# update an existing column
df['esal']=df['esal']+2000;
print(df)

# drop a column
df=df.drop(columns=['company'])
print(df)

print(df.isnull())
print(df.isnull().sum())

# handling missing values with fillna()vs dropna()

# replace missing dept with unknown
df['dept']=df['dept'].fillna("Unknown")
print(df)

# replace missing salary with the average salary
avg_salary=df['esal'].mean()
df['esal']=df['esal'].fillna(avg_salary)
print(df['esal'])

# drop any row that has missing value
clean_df=df.dropna()
print(clean_df)