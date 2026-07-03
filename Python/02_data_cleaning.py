import pandas as pd
df = pd.read_excel("E:\Internship\Techforge\Retail Sales Analytics Dashboard\Dataset\Retail_Sales_Analytics_Dataset.xlsx")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
print(df.dtypes)
df.to_csv("Retail_Sales_Cleaned.csv", index=False)
print("Cleaning Completed")