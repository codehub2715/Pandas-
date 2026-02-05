#Styling Your Plots

import pandas as pd
import matplotlib.pyplot as plt

sales_data = pd.DataFrame({
 'Product': ['Pen', 'Notebook', 'Eraser'],
 'Sales': [150, 200, 80]
})
sales_data.plot(kind='line', color='green', linestyle='--', marker='o', grid=True, figsize=(8, 4))
plt.title('Styled Sales Chart')
plt.show()
