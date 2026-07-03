import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("Retail_Sales_Final.csv")
# Monthly Sales
monthly_sales = df.groupby("Month")["Sales"].sum()
plt.figure(figsize=(10,5))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.grid(True)
plt.savefig("Visualizations/monthly_sales.png")
plt.show()
# Quarterly Sales
quarterly_sales = df.groupby("Quarter")["Sales"].sum()
plt.figure(figsize=(6,4))
plt.bar(quarterly_sales.index.astype(str), quarterly_sales.values)
plt.title("Quarterly Sales")
plt.xlabel("Quarter")
plt.ylabel("Sales")
plt.savefig("Visualizations/quarterly_sales.png")
plt.show()