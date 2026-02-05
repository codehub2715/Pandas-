#Converting Strings To Datetime

import pandas as pd

dates = pd.Series(['2024-01-01', '2024-01-05', '2024-01-10'])
converted = pd.to_datetime(dates)
print(converted)


