#Resampling Time Series Data
import pandas as pd

df = pd.DataFrame({
  'Date': pd.date_range('2024-01-01', periods=10, freq='D'),
  'Sales': [100, 120, 90, 150, 80, 200, 170, 160, 130, 110]
})

df.set_index('Date',inplace=True)
print(df)

resampled = df.resample('W').sum()
print(resampled)