#Practical Example

import pandas as pd

data = {
'Name': ['Anna', 'Bob', 'Anna'],
'Score': ['85', '90', '85'],
'Joined': ['2021-01-01', '2021-02-15', '2021-01-01']
  }
df = pd.DataFrame(data)

print(df.drop_duplicates())

print(df['Score'].astype(int))
print(pd.to_datetime(df['Joined']))
print(df.rename(columns={'Name':'StudentName'},inplace=True))
print(df)
