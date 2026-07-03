import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("Retail_Sales_Final.csv")
# Top 10 Products
top_products = df.groupby("Product_Name")["Sales"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10,5))
plt.bar(top_products.index, top_products.values)
plt.title("Top 10 Products")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.savefig("Visualizations/top_products.png")
plt.show()
# Category-wise Sales
category_sales = df.groupby("Category")["Sales"].sum()
plt.figure(figsize=(6,6))
plt.pie(category_sales.values,
        labels=category_sales.index,
        autopct="%1.1f%%")
plt.title("Category-wise Sales")
plt.savefig("Visualizations/category_sales.png")
plt.show()