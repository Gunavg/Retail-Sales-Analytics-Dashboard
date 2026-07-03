import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("Retail_Sales_Final.csv")
# Monthly Profit
monthly_profit = df.groupby("Month")["Profit"].sum()
plt.figure(figsize=(10,5))
plt.plot(monthly_profit.index,
         monthly_profit.values,
         marker='o')
plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Profit")
plt.xticks(rotation=45)
plt.grid(True)
plt.savefig("Visualizations/monthly_profit.png")
plt.show()
# Profit by Category
category_profit = df.groupby("Category")["Profit"].sum()
plt.figure(figsize=(8,5))
plt.bar(category_profit.index,
        category_profit.values)
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.savefig("Visualizations/category_profit.png")
plt.show()