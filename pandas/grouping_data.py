import pandas as pd

df = pd.DataFrame({
    'ename': ['suresh', 'ramesh', 'rajesh', 'mahesh', 'dinesh'],
    'dept':  ['IT', 'HR', 'IT', 'Sales', 'HR'],
    'esal':  [30000, 35000, 40000, 28000, 45000]
})

print(df)

# Average salary per department
print(df.groupby('dept')['esal'].mean())

# Total salary per department
print(df.groupby('dept')['esal'].sum())

# number of employees per department
print(df.groupby('dept')['ename'].count())


# multiple summaries at once using agg()
summary=df.groupby('dept')['esal'].agg(['count','mean','max'])
print(summary)

# save the full cleaned table as csv file
df.to_csv('employees_clean.csv',index=False)

summary.to_csv('dept_summary.csv')