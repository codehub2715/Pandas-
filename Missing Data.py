#Detecting Missing Data

import pandas as pd
import numpy as np
data = {
    'Name': ['Alice', 'Bob', 'Charlie', None],
    'Age': [25, np.nan, 30, 28],
    'City': ['Delhi', 'Mumbai', None, 'Bangalore']
}
df = pd.DataFrame(data)
print(df.isnull())
print(df.isnull().sum())

#Filling Missing Data
print("Filling Missing Data :")
print(df.fillna('Unknown'))
print(df['Age'].fillna(0))
print(df['City'].fillna('Unknown'))
print(df['Age'].fillna(df['Age'].mean()))

#fill forward or backward:
print("fill forward or backward :")
print(df.fillna(method='ffill'))
print(df.fillna(method='bfill'))

#Replacing Specific Values
print("Replacing Specific Values :")
print(df.replace('None', np.nan, inplace=True))

#Dropping Missing Data
print("Dropping Missing Data :")
print(df.dropna())
print(df.dropna(axis=1))
print(df.dropna(thresh=2))