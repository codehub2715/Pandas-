#Join()

import pandas as pd

left = pd.DataFrame({
  'Score': [85, 90, 95]
}, index=['Alice', 'Bob', 'Charlie'])

right = pd.DataFrame({
  'Grade': ['A', 'B', 'A']
}, index=['Alice', 'Bob', 'Charlie'])

result = left.join(right)
print(result)