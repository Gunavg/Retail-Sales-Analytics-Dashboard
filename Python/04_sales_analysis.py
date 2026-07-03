import pandas as pd
df = pd.read_csv("Retail_Sales_Final.csv")
# Total Revenue
total_revenue = df["Sales"].sum()
print("Total Revenue:", total_revenue)
# Total Orders
total_orders = df["Order_ID"].count()
print("Total Orders:", total_orders)
# Average Order Value
average_order_value = df["Sales"].mean()
print("Average Order Value:", round(average_order_value, 2))
# Daily Sales
daily_sales = df.groupby("Day")["Sales"].sum()
print("\nDaily Sales")
print(daily_sales)
# Monthly Sales
monthly_sales = df.groupby("Month")["Sales"].sum()
print("\nMonthly Sales")
print(monthly_sales)
# Quarterly Sales
quarterly_sales = df.groupby("Quarter")["Sales"].sum()
print("\nQuarterly Sales")
print(quarterly_sales)
# Yearly Sales
yearly_sales = df.groupby("Year")["Sales"].sum()
print("\nYearly Sales")
print(yearly_sales)
# Sales Growth Rate
sales_growth = monthly_sales.pct_change() * 100
print("\nMonthly Sales Growth Rate (%)")
print(sales_growth)