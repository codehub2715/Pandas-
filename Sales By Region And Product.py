#Sales By Region And Product

import pandas as pd
sales = pd.DataFrame({
    'Region': ['East', 'East', 'West', 'West'],
    'Product': ['Pen', 'Notebook', 'Pen', 'Notebook'],
    'Revenue': [100, 150, 200, 250]
})

pivot = pd.pivot_table(sales,index='Region',columns='Product',values='Revenue',aggfunc='sum')
print(pivot)

#Output:
#Product  Notebook  Pen
#Region                
#East          150  100
#West          250  200