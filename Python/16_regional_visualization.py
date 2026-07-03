import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("Retail_Sales_Final.csv")
# Region Revenue
region = df.groupby("Region")["Sales"].sum()
plt.figure(figsize=(8,5))
plt.bar(region.index, region.values)
plt.title("Region-wise Revenue")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.savefig("Visualizations/region_sales.png")
plt.show()
# State-wise Sales
state = df.groupby("State")["Sales"].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10,5))
plt.bar(state.index, state.values)
plt.title("Top 10 States by Sales")
plt.xlabel("State")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.savefig("Visualizations/state_sales.png")
plt.show()