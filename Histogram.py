#Histogram

import pandas as pd 
import matplotlib.pyplot as plt

ages = pd.Series([22, 25, 27, 25, 30, 35, 40, 22, 28])
ages.plot(kind='hist', bins = 5, title='Age Distribution')
plt.xlabel('Age')
plt.show()

