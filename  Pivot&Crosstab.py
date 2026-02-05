#Creating a pivot table 
import pandas as pd
df = pd.DataFrame({
    'Department': ['HR', 'HR', 'IT', 'IT', 'Sales'],
    'Gender': ['M', 'F', 'M', 'F', 'F'],
    'Salary': [50000, 52000, 60000, 58000, 55000]
})

pivot = pd.pivot_table(df,values='Salary',index="Department",columns='Gender',aggfunc='mean')
print(pivot)


#MultiIndex In Pivot Table
pivot1 = pd.pivot_table(df,values='Salary',index=["Department","Gender"],aggfunc='mean')
print(pivot1)

#Crosstab
crosstab= pd.crosstab(df["Department"],df["Gender"])
print("Crosstab: \n",crosstab)