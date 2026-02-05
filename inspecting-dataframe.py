#Using Head() And Tail()

import pandas as pd
print("Using Head() And Tail() :")
df = pd.read_csv('abc.csv')
print(df.head(3))
print(df.tail(3))
#Using Head() And Tail() :
#     Name  Age      City
#0   Mayur   21  Vadodara
#1  Kirtan   31  Vadodara
#2     Raj   30  Vadodara
#     Name  Age      City
#6   Ainee   21  Vadodara
#7  Krunal   21   Bharuch
#8   Soham   31  Vadodara


#Getting Data Overview With Info() And Describe()
print("Info() And Describe() :")
print(df.info())
print(df.describe())

#Info() And Describe() :
#<class 'pandas.core.frame.DataFrame'>
#RangeIndex: 9 entries, 0 to 8
#Data columns (total 3 columns):
# #   Column  Non-Null Count  Dtype 
#---  ------  --------------  ----- 
# 0   Name    9 non-null      object
# 1   Age     9 non-null      int64 
# 2   City    9 non-null      object
#dtypes: int64(1), object(2)
#memory usage: 348.0+ bytes
#None
#             Age
#count   9.000000
#mean   26.444444
#std     5.174725
#min    21.000000
#25%    21.000000
#50%    30.000000
#75%    31.000000
#max    31.000000


#Checking Data Types And Shape
print("Data Types And Shape :")
print(df.dtypes)
print(df.shape)

#Data Types And Shape :
#Name    object
#Age      int64
#City    object
#dtype: object
#(9, 3)