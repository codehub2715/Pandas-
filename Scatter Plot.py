#Scatter Plot

import pandas as pd
import matplotlib.pyplot as plt
df = pd.DataFrame({
 'Hours_Studied': [1, 2, 3, 4, 5],
 'Score': [50, 55, 65, 70, 80]
})
df.plot(kind='scatter', x='Hours_Studied', y='Score', title='Study Time vs Score')
plt.show()
