import pandas as pd

df = pd.DataFrame({
    'ename': ['suresh', 'ramesh', 'rajesh', 'mahesh'],
    'dept':  ['IT', 'HR', 'IT', 'Sales'],
    'esal':  [30000, 35000, 40000, 28000]
})

# filtering rows(like sql where)
print("************single condition*****************")
print(df[df['esal']>32000])
print(df[df['dept']=='IT'])

print("************multiple condtions***************")
print(df[(df['dept'] == 'IT') & (df['esal'] >= 35000)])
print(df[(df['dept']=='HR') | (df['dept']=='Sales')])

# matching a list of values(.isin(), like sql IN)
print(df[df['dept'].isin(['HR','IT'])])


# sorting data
print("***************sorting data******************")
print(df.sort_values('esal'))
print(df.sort_values('esal',ascending=False))
print("***********sort by dept then esal**************")
print(df.sort_values(['dept','esal'],ascending=[True,False]))