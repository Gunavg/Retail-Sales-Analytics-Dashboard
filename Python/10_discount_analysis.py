import pandas as pd
df = pd.read_csv("Retail_Sales_Final.csv")
# Discount Statistics
print("\nDiscount Statistics")
print(df["Discount_Percent"].describe())
# Highest Discount Products
highest = df.sort_values(
    "Discount_Percent",
    ascending=False
)
print("\nHighest Discount Products")
print(highest[
    ["Product_Name","Discount_Percent"]
].head(10))
# Discount vs Sales
discount_sales = df.groupby(
    "Discount_Percent"
)["Sales"].sum()
print("\nDiscount vs Sales")
print(discount_sales)
# Discount vs Profit
discount_profit = df.groupby(
    "Discount_Percent"
)["Profit"].sum()
print("\nDiscount vs Profit")
print(discount_profit)