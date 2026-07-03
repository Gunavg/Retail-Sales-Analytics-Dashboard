import pandas as pd
df = pd.read_csv("Retail_Sales_Final.csv")
# Product Quantity Sold
quantity = df.groupby("Product_Name")["Quantity"].sum()
print("\nProduct Quantity Sold")
print(quantity)
# Fast Moving Products
fast = quantity.sort_values(ascending=False).head(10)
print("\nFast Moving Products")
print(fast)
# Slow Moving Products
slow = quantity.sort_values().head(10)
print("\nSlow Moving Products")
print(slow)