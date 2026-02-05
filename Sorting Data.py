#Sorting

#asceding

import pandas as pd

df = pd.DataFrame({
'Name': ['Alice', 'Bob', 'Charlie'],
'Score': [85, 95, 91]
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

print("Ascending Sort:\n",df.sort_values(by='Score'))

print("Multiple column :\n", df.sort_values(by=['Grade','Score']))

#ranking:
df['Rank'] = df['Score'].rank(ascending=False)
print(df)
df = df[['Name','Score','Rank','Grade']]
print(df)