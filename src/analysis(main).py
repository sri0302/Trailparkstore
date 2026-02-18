
# 1 Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# 2 Load Dataset
df = pd.read_csv('D:\work\projects\sales_trailparkstore\data\Trailpark Superstore.csv', encoding='latin1')

# 3 Convert Date Column
df['Order Date'] = pd.to_datetime(df['Order Date'])

# =====================================================
# 1. MONTHLY REVENUE & MoM GROWTH
# =====================================================

monthly_revenue = df.groupby(
    df['Order Date'].dt.to_period('M')
)['Sales'].sum().reset_index()

monthly_revenue['Order Date'] = monthly_revenue['Order Date'].dt.to_timestamp()
monthly_revenue = monthly_revenue.sort_values('Order Date')

monthly_revenue['MoM_Revenue_%'] = (
    monthly_revenue['Sales'].pct_change() * 100
)

# =====================================================
#  MONTHLY PROFIT & MoM GROWTH
# =====================================================

monthly_profit = df.groupby(
    df['Order Date'].dt.to_period('M')
)['Profit'].sum().reset_index()

monthly_profit['Order Date'] = monthly_profit['Order Date'].dt.to_timestamp()
monthly_profit = monthly_profit.sort_values('Order Date')

monthly_profit['MoM_Profit_%'] = (
    monthly_profit['Profit'].pct_change() * 100
)

# =====================================================
#  PROFIT MARGIN TREND
# =====================================================

monthly_margin = df.groupby(
    df['Order Date'].dt.to_period('M')
).agg({
    'Sales': 'sum',
    'Profit': 'sum'
}).reset_index()

monthly_margin['Order Date'] = monthly_margin['Order Date'].dt.to_timestamp()
monthly_margin = monthly_margin.sort_values('Order Date')

monthly_margin['Profit_Margin_%'] = (
    monthly_margin['Profit'] / monthly_margin['Sales']
) * 100

# =====================================================
#  TOP 10 CUSTOMERS BY REVENUE
# =====================================================

top_customers = df.groupby('Customer Name')['Sales'] \
                  .sum() \
                  .sort_values(ascending=False) \
                  .head(10)

# =====================================================
#  MOST PROFITABLE CATEGORY
# =====================================================

category_profit = df.groupby('Category')['Profit'] \
                    .sum() \
                    .sort_values(ascending=False)

# =====================================================
#  WORST PERFORMING SUB-CATEGORY
# =====================================================

subcategory_profit = df.groupby('Sub-Category')['Profit'] \
                        .sum() \
                        .sort_values()

# =====================================================
#  DISCOUNT VS PROFIT CORRELATION
# =====================================================

correlation = df['Discount'].corr(df['Profit'])

# =====================================================
# VISUALIZATIONS
# =====================================================

#  Revenue Trend
plt.figure()
plt.plot(monthly_revenue['Order Date'], monthly_revenue['Sales'])
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%b %y'))
plt.xticks(rotation=45)
plt.title('Monthly Revenue Trend')
plt.tight_layout()
plt.show()

#  Profit Trend
plt.figure()
plt.plot(monthly_profit['Order Date'], monthly_profit['Profit'])
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%b %y'))
plt.xticks(rotation=45)
plt.title('Monthly Profit Trend')
plt.tight_layout()
plt.show()

#  Profit Margin Trend
plt.figure()
plt.plot(monthly_margin['Order Date'], monthly_margin['Profit_Margin_%'])
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%b %y'))
plt.xticks(rotation=45)
plt.title('Monthly Profit Margin (%)')
plt.tight_layout()
plt.show()

# =====================================================
# PRINT KEY INSIGHTS
# =====================================================

print("\nTop 10 Customers by Revenue:\n")
print(top_customers)

print("\nMost Profitable Category:\n")
print(category_profit.head(1))

print("\nWorst Performing Sub-Category:\n")
print(subcategory_profit.head(1))

print("\nDiscount vs Profit Correlation:\n")
print(correlation)
