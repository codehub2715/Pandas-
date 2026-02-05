#Detecting And Removing Duplicates

import pandas as pd

data = {
'Name': ['Alice', 'Bob', 'Alice', 'David'],
'Age': [25, 30, 25, 40]
  }
df = pd.DataFrame(data)

print(df.duplicated())
print(df.duplicated().sum())
print(df.drop_duplicates())
