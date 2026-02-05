#apply() → works on Series or DataFrames  
#map() → works only on Series (especially useful for replacing values)

#exapmple

import pandas as pd

df = pd.DataFrame({
'Name': ['Alice', 'Bob', 'Charlie'],
'Score': [85, 90, 95]
  })

def to_grade(score):
    if score>=90:
        return 'A'
    elif score >=80:
        return 'B'
    else:
        return 'C'
    
df['Grade'] = df['Score'].apply(to_grade)
print(df)

df['ShortName'] = df['Name'].map({'Alice' : 'A', 'Bob' :'B', 'Charlie' :'C'})
print(df)
