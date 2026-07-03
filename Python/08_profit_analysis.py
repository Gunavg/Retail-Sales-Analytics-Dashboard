import pandas as pd
df = pd.read_csv("Retail_Sales_Final.csv")
# Total Profit
print("Total Profit:", df["Profit"].sum())
# Profit Margin
profit_margin = (df["Profit"].sum() / df["Sales"].sum()) * 100
print("Profit Margin:", round(profit_margin, 2), "%")
# Total Cost
print("Total Cost:", df["Cost_Price"].sum())
# Discount Analysis
print("\nDiscount Statistics")
print(df["Discount_Percent"].describe())
# Monthly Profit Trend
monthly_profit = df.groupby("Month")["Profit"].sum()
print("\nMonthly Profit Trend")
print(monthly_profit)