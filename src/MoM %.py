import pandas as pd


df = pd.read_csv('D:\work\projects\sales_trailparkstore\data\Trailpark Superstore.csv', encoding='latin1')





df['Order Date'] = pd.to_datetime(df['Order Date'])


monthly_revenue = df.groupby(
    df['Order Date'].dt.to_period('M')   # groups by month
)['Sales'].sum().reset_index()


monthly_revenue['Order Date'] = monthly_revenue['Order Date'].dt.to_timestamp()


monthly_revenue = monthly_revenue.sort_values('Order Date')


monthly_revenue['MoM_growth_%'] = (
    monthly_revenue['Sales'].pct_change() * 100
)

print(monthly_revenue.head(10))
