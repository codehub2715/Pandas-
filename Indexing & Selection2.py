#Selecting Rows With Loc[]
#.loc[] Use .loc[] to select rows by label (index name). You can also filter specific columns.
import pandas as pd
data = {
  'Name': ['Alice', 'Bob', 'Charlie'],
  'Age': [25, 30, 35],
  'City': ['Delhi', 'Mumbai', 'Bangalore']
    }
df = pd.DataFrame(data)
print(df.loc[1])

print(df.loc[1, 'City']) #Mumbai
print(df.loc[0:2, ['Name', 'City']])

#iloc[] Use .iloc[] to select rows and columns by integer position (starting from 0)
print("iloc[] :")
print(df.iloc[1,2])
print(df.iloc[0:2, 1:3])

#at[] and iat[] : Use these for faster scalar access (single value)
print("at[] and iat[] :")
print(df.at[1, 'Name'])
print(df.iat[2, 2])

#Conditional Filtering
print("Conditional Filtering :")
print(df[df['Age'] > 30])
print(df[df['City'] == 'Bangalore'])


