#We'll perform:
#→ Data cleaning
#→ Analysis & grouping
#→ Visualization
#→ Saving the results

import pandas as pd
import matplotlib.pyplot as plt

orders = pd.DataFrame({
 'OrderID': [1, 2, 3, 4, 5, 6],
 'Product': ['Pen', 'Notebook', 'Pen', 'Pencil', 'Pen', 'Notebook'],
 'Quantity': [2, 1, 4, 3, 1, 2],
 'Price': [5, 15, 5, 3, 5, 15],
 'Region': ['East', 'West', 'East', 'East', 'West', 'West']
})

orders['Total'] = orders['Quantity']*orders['Price']

# Cleaning & Checking Data
orders.info()
orders.isnull().sum()

#Analyzing Data
#Total sales per region:
Grouped_1 = orders.groupby('Region')['Total'].sum()
print(Grouped_1)

Grouped_2 = orders.groupby('Product')['Quantity'].sum()
print(Grouped_2)

# Visualization
Grouped_1.plot(kind='bar', title='Sales by Region',color='gray')
plt.ylabel('Total Sales')
plt.show()

Grouped_2.plot(kind='pie',title='Product Share',autopct='%1.1f%%')
plt.show()

Grouped_1.to_csv('Sales_by_Region.csv')
Grouped_2.to_csv('Product_Share.csv')
orders.to_json('orders.json', orient='records')