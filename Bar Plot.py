#Bar Plot

import pandas as pd
import matplotlib.pyplot as plt

sales_data = pd.DataFrame({
 'Product': ['Pen', 'Notebook', 'Eraser'],
 'Sales': [150, 200, 80]
})

sales_data.set_index('Product')['Sales'].plot(kind='bar', title='Sales by Product')
plt.ylabel('Units Sold')
plt.show()
