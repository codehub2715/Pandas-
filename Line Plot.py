#Line plot
import pandas as pd
import matplotlib.pyplot as plt

sales = pd.Series([100, 120, 150, 170], index=['Q1', 'Q2', 'Q3', 'Q4'])
sales.plot(kind='line', title='Quarterly Sales')
plt.ylabel('Revenue')
plt.show()
