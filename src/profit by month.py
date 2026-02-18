import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

df = pd.read_csv('D:\work\projects\sales_trailparkstore\data\monthly profit.csv')
df['month'] = pd.to_datetime(df['month'])

df = df.sort_values('month')

plt.figure()
plt.plot(df['month'], df['total_profit'])
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%b %y'))

plt.title('Monthly Profit')

plt.xlabel('Month')
plt.ylabel('Profit')

plt.tight_layout()

plt.show()