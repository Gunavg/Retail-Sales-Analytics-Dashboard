import pandas as pd
df = pd.read_csv("Retail_Sales_Final.csv")
# Total Orders
print("Total Orders:", df["Order_ID"].count())
# Completed Orders
completed = df[df["Order_Status"]=="Completed"]
print("Completed Orders:", len(completed))
# Cancelled Orders
cancelled = df[df["Order_Status"]=="Cancelled"]
print("Cancelled Orders:", len(cancelled))
# Returned Orders
returned = df[df["Order_Status"]=="Returned"]
print("Returned Orders:", len(returned))
# Order Status Summary
status = df.groupby("Order_Status")["Order_ID"].count()
print("\nOrder Status Summary")
print(status)