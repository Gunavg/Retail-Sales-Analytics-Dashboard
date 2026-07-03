import pandas as pd
df = pd.read_excel(r"E:\Internship\Techforge\Retail Sales Analytics Dashboard\Dataset\Retail_Sales_Analytics_Dataset.xlsx")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Year"] = df["Order_Date"].dt.year
df["Month"] = df["Order_Date"].dt.month_name()
df["Quarter"] = df["Order_Date"].dt.quarter
df["Day"] = df["Order_Date"].dt.day_name()
print(df.head())
df.to_csv("Retail_Sales_Final.csv", index=False)
print("Feature Engineering Completed Successfully!")