#Aggregation & Group by example

import pandas as pd


df = pd.DataFrame({
  'Department': ['Sales', 'Sales', 'HR', 'HR', 'IT'],
  'Employee': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
  'Salary': [50000, 55000, 48000, 52000, 60000]
    })

Grouped = df.groupby('Department')['Salary'].sum()
print(Grouped)

#Multiple grouping
Grouped1=df.groupby('Department')['Salary'].agg(['mean', 'max', 'min'])
print(Grouped1)