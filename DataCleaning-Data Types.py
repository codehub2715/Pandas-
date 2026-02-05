#Data Types
import pandas as pd

data = {
'Name': ['Alice', 'Bob', 'Alice', 'David'],
'Age': [25, 30, 25, 40]
  }
df = pd.DataFrame(data)

print(df.dtypes)
#chaneging data type
print(df['Age'].astype(float))

#Converting Strings To DateTime
#print("Converting Strings To DateTime :")
#df['Date'] = pd.to_datetime(df['Date'])
#print(df.dtypes)

#Renaming Columns And Index
print("Renaming Columns And Index :")
print(df.rename(columns={'Name' : 'FullName'}))
print(df.rename(index={0: 'row 1', 1: 'row 2', 2: 'row 3',3: 'row 4'},inplace=True))
print(df)
