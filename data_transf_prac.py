#Practical Example

import pandas as pd

data = {
'Product': ['Pen', 'Notebook', 'Pencil'],
'Price': [5, 20, 3],
'Units Sold': [100, 50, 200]
  }
df = pd.DataFrame(data)

df['Revenue'] = df['Price']*df['Units Sold']

df['Catagory'] = df['Revenue'].apply(lambda x: 'High' if x>=1000 else 'Low')
print(df)

df = df.sort_values(by='Revenue',ascending=False)

df = df[['Product','Price','Units Sold','Revenue','Catagory']]
print(df)
