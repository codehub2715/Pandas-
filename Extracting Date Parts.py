#Extracting Date Parts
import pandas as pd

df = pd.DataFrame({
  'Date': pd.to_datetime(['2024-01-01', '2024-02-15', '2024-03-30'])
})

df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Day'] = df['Date'].dt.day

print(df)

#Filtering By Date

mask = df['Date'] > '2024-02-01'
print(df[mask])
