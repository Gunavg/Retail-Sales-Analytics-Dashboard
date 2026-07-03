import pandas as pd
df = pd.read_csv("Retail_Sales_Final.csv")
# Total Customers
total_customers = df["Customer_ID"].nunique()
print("\nTotal Customers")
print(total_customers)
# New vs Returning Customers
customer_orders = df.groupby("Customer_ID").size()
new_customers = (customer_orders == 1).sum()
returning_customers = (customer_orders > 1).sum()
print("\nNew Customers:", new_customers)
print("Returning Customers:", returning_customers)
# Average Spending
average_spending = df.groupby("Customer_ID")["Sales"].sum().mean()
print("\nAverage Spending")
print(round(average_spending, 2))
# Customer Lifetime Value (CLV)
clv = df.groupby("Customer_ID")["Sales"].sum()
print("\nCustomer Lifetime Value (CLV)")
print(clv)
# Purchase Frequency
purchase_frequency = df.groupby("Customer_ID").size()
print("\nPurchase Frequency")
print(purchase_frequency)
# Gender Analysis
gender_analysis = df.groupby("Gender")["Customer_ID"].nunique()
print("\nGender Analysis")
print(gender_analysis)
# Age Group Analysis
df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 20, 30, 40, 50, 60, 100],
    labels=[
        "0-20",
        "21-30",
        "31-40",
        "41-50",
        "51-60",
        "60+"
    ]
)
age_group = df.groupby("Age_Group")["Customer_ID"].nunique()
print("\nAge Group Analysis")
print(age_group)