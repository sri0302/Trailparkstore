import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('D:\work\projects\sales_trailparkstore\data\quarterly sales.csv')

df = df.sort_values('quarter')
plt.figure()
plt.bar(df['quarter'], df['total_revenue'])

plt.title('Revenue by Quarter')
plt.xlabel('Quarter')
plt.ylabel('Total Revenue')

plt.tight_layout()
plt.show()


