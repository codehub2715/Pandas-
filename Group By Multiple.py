#Group By Multiple Column

import pandas as pd

df = pd.DataFrame({
  'Team': ['A', 'A', 'B', 'B', 'A'],
  'Gender': ['M', 'F', 'M', 'F', 'F'],
  'Score': [90, 85, 88, 92, 80]
    })

Grouped = df.groupby(['Team','Gender'])['Score'].mean()
print(Grouped)

result = df.groupby(['Team','Gender'])['Score'].mean().reset_index()
print(result)
