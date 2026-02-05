#Website Visits By Month

import pandas as pd

visits = pd.DataFrame({
  'Date': pd.date_range(start='2024-01-01', periods=100, freq='D'),
  'Visitors': [x * 10 for x in range(1, 101)]
})

visits.set_index('Date',inplace=True)
print(visits)

monthly = visits.resample('ME').sum()
print("Monthly Visits :\n",monthly)