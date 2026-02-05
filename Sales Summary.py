#Sales Summary

import pandas as pd

sales = pd.DataFrame({
  'Region': ['East', 'West', 'East', 'West', 'East'],
  'Product': ['Pen', 'Pen', 'Notebook', 'Notebook', 'Pen'],
  'Revenue': [100, 200, 150, 250, 120]
    })

## Total revenue by Region
Grouped_1 = sales.groupby('Region')['Revenue'].sum()
print(Grouped_1)

#Total revenue by Region and Product
Grouped_2 = sales.groupby(['Region','Product'])['Revenue'].sum().reset_index()
print(Grouped_2)