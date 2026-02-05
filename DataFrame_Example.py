#Create And Display DataFrame

import pandas as pd

data = {'City' : ['New York','Tokyo','Paris','London','Sydney'],
        'Country' : ['United States','Japan','France','United Kingdom','Australia']}

df = pd.DataFrame(data)
print(df)

#Output:
#       City         Country
#0  New York   United States
#1     Tokyo           Japan
#2     Paris          France
#3    London  United Kingdom
#4    Sydney       Australia