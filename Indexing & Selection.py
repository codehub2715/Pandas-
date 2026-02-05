#Selecting Columns

import pandas as pd
data = {
  'Name': ['Alice', 'Bob', 'Charlie'],
  'Age': [25, 30, 35],
  'City': ['Delhi', 'Mumbai', 'Bangalore']
    }
df = pd.DataFrame(data)
print(df['Age'])
print(df.Name)
print(df[['Name','City']])


