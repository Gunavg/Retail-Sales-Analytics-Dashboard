import pandas as pd
import sqlite3

# Load CSV
df = pd.read_csv("Retail_Sales_Final.csv")

# Connect to database
conn = sqlite3.connect("RetailSales.db")

# Create table
df.to_sql("RetailSales", conn, if_exists="replace", index=False)

print("Database Created Successfully!")

conn.close()