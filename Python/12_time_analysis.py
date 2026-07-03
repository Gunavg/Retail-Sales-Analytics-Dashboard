import pandas as pd
df = pd.read_csv("Retail_Sales_Final.csv")
# Daily Sales
daily = df.groupby("Day")["Sales"].sum()
print("\nDaily Sales")
print(daily)
# Monthly Sales
monthly = df.groupby("Month")["Sales"].sum()
print("\nMonthly Sales")
print(monthly)
# Quarterly Sales
quarterly = df.groupby("Quarter")["Sales"].sum()
print("\nQuarterly Sales")
print(quarterly)
# Yearly Sales
yearly = df.groupby("Year")["Sales"].sum()
print("\nYearly Sales")
print(yearly)
# Weekend vs Weekday Sales
weekend = ["Saturday","Sunday"]
df["Day_Type"] = df["Day"].apply(
    lambda x: "Weekend" if x in weekend else "Weekday"
)
day_type = df.groupby("Day_Type")["Sales"].sum()
print("\nWeekend vs Weekday Sales")
print(day_type)