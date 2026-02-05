#Practical Example

import numpy as np
import pandas as pd

data = {
    'Name': ['John', 'Anna', None],
    'Score': [85, None, 90],
    'Grade': ['A', None, 'B']
}

df = pd.DataFrame(data)

print(df.isnull().sum())

# Fill missing Score with mean
print(df['Score'].fillna(df['Score'].mean()))

#Drop rows where Name is missing
print(df.dropna(subset=['Name']))
