# Merge()

import pandas as pd

left = pd.DataFrame({
    'ID': [1, 2, 3],
  'Name': ['Alice', 'Bob', 'Charlie']
})

right = pd.DataFrame({
    'ID': [2, 3, 4],
  'Score': [85, 90, 95]
})

result = pd.merge(left,right,on='ID')
print(result)


#inner (default): keeps only matching rows
#→ outer: keeps all rows, fills missing with NaN
#→ left: all rows from left DataFrame
#→ right: all rows from right DataFrame

#pd.merge(left,right,on='ID',how = 'outer')
