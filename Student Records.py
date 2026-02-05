#Student Records

import pandas as pd

students = pd.DataFrame({
  'ID': [1, 2, 3],
  'Name': ['Alice', 'Bob', 'Charlie']
})

scores = pd.DataFrame({
  'ID': [1, 2, 3],
  'Math': [80, 75, 90],
  'Science': [88, 70, 95]
})

result = pd.merge(students, scores , on='ID')
print(result)
