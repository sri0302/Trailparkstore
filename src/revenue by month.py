import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('D:\work\projects\sales_trailparkstore\data\monthly sales.csv')

df["order_month"] = pd.to_datetime(df["order_month"])

df = df.sort_values("order_month")

plt.figure()
plt.plot(df["order_month"], df["monthly_revenue"])

plt.xlabel("Month")
plt.ylabel("Revenue")
plt.title("Monthly Revenue Trend")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()


