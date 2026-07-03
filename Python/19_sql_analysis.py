import sqlite3
import pandas as pd
conn = sqlite3.connect("RetailSales.db")
# Total Revenue
print("\nTOTAL REVENUE")
query = """
SELECT SUM(Sales) AS Total_Revenue
FROM RetailSales;
"""
print(pd.read_sql(query, conn))
# Monthly Sales
print("\nMONTHLY SALES")
query = """
SELECT Month,
SUM(Sales) AS Monthly_Sales
FROM RetailSales
GROUP BY Month;
"""
print(pd.read_sql(query, conn))
# Quarterly Sales
print("\nQUARTERLY SALES")
query = """
SELECT Quarter,
SUM(Sales) AS Quarterly_Sales
FROM RetailSales
GROUP BY Quarter;
"""
print(pd.read_sql(query, conn))
# Yearly Sales
print("\nYEARLY SALES")
query = """
SELECT Year,
SUM(Sales) AS Yearly_Sales
FROM RetailSales
GROUP BY Year;
"""
print(pd.read_sql(query, conn))
# Best Selling Products
print("\nBEST SELLING PRODUCTS")
query = """
SELECT Product_Name,
SUM(Quantity) AS Quantity_Sold
FROM RetailSales
GROUP BY Product_Name
ORDER BY Quantity_Sold DESC;
"""
print(pd.read_sql(query, conn))
# Top 10 Products
print("\nTOP 10 PRODUCTS")
query = """
SELECT Product_Name,
SUM(Sales) AS Total_Sales
FROM RetailSales
GROUP BY Product_Name
ORDER BY Total_Sales DESC
LIMIT 10;
"""
print(pd.read_sql(query, conn))
# Category Sales
print("\nCATEGORY SALES")
query = """
SELECT Category,
SUM(Sales) AS Category_Sales
FROM RetailSales
GROUP BY Category;
"""
print(pd.read_sql(query, conn))
# Brand Sales
print("\nBRAND SALES")
query = """
SELECT Brand,
SUM(Sales) AS Brand_Sales
FROM RetailSales
GROUP BY Brand;
"""
print(pd.read_sql(query, conn))
# Total Customers
print("\nTOTAL CUSTOMERS ")
query = """
SELECT COUNT(DISTINCT Customer_ID) AS Total_Customers
FROM RetailSales;
"""
print(pd.read_sql(query, conn))
# Gender Analysis
print("\nGENDER ANALYSIS")
query = """
SELECT Gender,
COUNT(Customer_ID) AS Customers
FROM RetailSales
GROUP BY Gender;
"""
print(pd.read_sql(query, conn))
# Customer Segment
print("\nCUSTOMER SEGMENT")
query = """
SELECT Customer_Segment,
COUNT(Customer_ID) AS Customers
FROM RetailSales
GROUP BY Customer_Segment;
"""
print(pd.read_sql(query, conn))
# State-wise Sales
print("\nSTATE-WISE SALES")
query = """
SELECT State,
SUM(Sales) AS State_Sales
FROM RetailSales
GROUP BY State;
"""
print(pd.read_sql(query, conn))
# Region Revenue
print("\nREGION REVENUE")
query = """
SELECT Region,
SUM(Sales) AS Revenue
FROM RetailSales
GROUP BY Region;
"""
print(pd.read_sql(query, conn))
# Region Profit
print("\nREGION PROFIT")
query = """
SELECT Region,
SUM(Profit) AS Profit
FROM RetailSales
GROUP BY Region;
"""
print(pd.read_sql(query, conn))
# Total Profit
print("\nTOTAL PROFIT")
query = """
SELECT SUM(Profit) AS Total_Profit
FROM RetailSales;
"""
print(pd.read_sql(query, conn))
# Profit Margin
print("\nPROFIT MARGIN")
query = """
SELECT ROUND((SUM(Profit)/SUM(Sales))*100,2) AS Profit_Margin
FROM RetailSales;
"""
print(pd.read_sql(query, conn))
# Category Profit
print("\nCATEGORY PROFIT")
query = """
SELECT Category,
SUM(Profit) AS Category_Profit
FROM RetailSales
GROUP BY Category;
"""
print(pd.read_sql(query, conn))
# Completed Orders
print("\nCOMPLETED ORDERS")
query = """
SELECT COUNT(*) AS Completed_Orders
FROM RetailSales
WHERE Order_Status='Completed';
"""
print(pd.read_sql(query, conn))
# Cancelled Orders
print("\nCANCELLED ORDERS")
query = """
SELECT COUNT(*) AS Cancelled_Orders
FROM RetailSales
WHERE Order_Status='Cancelled';
"""
print(pd.read_sql(query, conn))
# Returned Orders
print("\nRETURNED ORDERS")
query = """
SELECT COUNT(*) AS Returned_Orders
FROM RetailSales
WHERE Order_Status='Returned';
"""
print(pd.read_sql(query, conn))
conn.close()
print("SQL Analysis Completed Successfully")
