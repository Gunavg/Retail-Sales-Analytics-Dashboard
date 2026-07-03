import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("Retail_Sales_Final.csv")
# Gender Analysis
gender = df["Gender"].value_counts()
plt.figure(figsize=(6,6))
plt.pie(gender.values,
        labels=gender.index,
        autopct="%1.1f%%")
plt.title("Customer Gender")
plt.savefig("Visualizations/gender.png")
plt.show()
# Customer Segment
segment = df["Customer_Segment"].value_counts()
plt.figure(figsize=(8,5))
plt.bar(segment.index, segment.values)
plt.title("Customer Segment")
plt.xlabel("Segment")
plt.ylabel("Customers")
plt.savefig("Visualizations/customer_segment.png")
plt.show()