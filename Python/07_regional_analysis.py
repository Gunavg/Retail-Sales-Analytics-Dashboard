import pandas as pd
df = pd.read_csv("Retail_Sales_Final.csv")
# State-wise Sales
state_sales = df.groupby("State")["Sales"].sum()
print("\nState-wise Sales")
print(state_sales)
# City-wise Sales
city_sales = df.groupby("City")["Sales"].sum()
print("\nCity-wise Sales")
print(city_sales)
# Region-wise Revenue
region_revenue = df.groupby("Region")["Sales"].sum()
print("\nRegion-wise Revenue")
print(region_revenue)
# Region-wise Profit
region_profit = df.groupby("Region")["Profit"].sum()
print("\nRegion-wise Profit")
print(region_profit)
# Best Performing Region
best_region = region_profit.idxmax()
best_profit = region_profit.max()
print("\nBest Performing Region")
print(best_region, ":", best_profit)
# Worst Performing Region
worst_region = region_profit.idxmin()
worst_profit = region_profit.min()
print("\nWorst Performing Region")
print(worst_region, ":", worst_profit)