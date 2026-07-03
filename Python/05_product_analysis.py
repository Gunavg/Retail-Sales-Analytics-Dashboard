import pandas as pd
df = pd.read_csv("Retail_Sales_Final.csv")
# Best Selling Products
best_products = df.groupby("Product_Name")["Quantity"].sum().sort_values(ascending=False)
print("\nBest Selling Products")
print(best_products)
# Least Selling Products
least_products = df.groupby("Product_Name")["Quantity"].sum().sort_values()
print("\nLeast Selling Products")
print(least_products)
# Category-wise Sales
category_sales = df.groupby("Category")["Sales"].sum()
print("\nCategory-wise Sales")
print(category_sales)
# Brand-wise Sales
brand_sales = df.groupby("Brand")["Sales"].sum()
print("\nBrand-wise Sales")
print(brand_sales)
# Top 10 Products
top10 = df.groupby("Product_Name")["Sales"].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Products")
print(top10)
# Bottom 10 Products
bottom10 = df.groupby("Product_Name")["Sales"].sum().sort_values().head(10)
print("\nBottom 10 Products")
print(bottom10)
# Product Profitability
product_profit = df.groupby("Product_Name")["Profit"].sum().sort_values(ascending=False)
print("\nProduct Profitability")
print(product_profit)