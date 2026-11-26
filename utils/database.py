
import pandas as pd
import sqlite3

# Load cleaned dataset
df = pd.read_csv("data/cleaned_superstore.csv")

# Connect to SQLite database
connection = sqlite3.connect("data/insightmart.db")

# Store dataset as a SQL table
df.to_sql("superstore", connection, if_exists="replace", index=False)

print("Dataset successfully loaded into SQLite!")

# Check total records
result = pd.read_sql(
    "SELECT COUNT(*) AS total_records FROM superstore",
    connection
)

print(result)


# 1. Overall business performance
print("\n--- OVERALL BUSINESS PERFORMANCE ---")

query1 = """
SELECT
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    SUM(Quantity) AS Total_Quantity
FROM superstore;
"""

print(pd.read_sql(query1, connection))


# 2. Category performance
print("\n--- CATEGORY PERFORMANCE ---")

query2 = """
SELECT
    Category,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
GROUP BY Category
ORDER BY Total_Sales DESC;
"""

print(pd.read_sql(query2, connection))


# 3. Top 10 profitable products
print("\n--- TOP 10 PROFITABLE PRODUCTS ---")

query3 = """
SELECT
    [Product Name],
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
GROUP BY [Product Name]
ORDER BY Total_Profit DESC
LIMIT 10;
"""

print(pd.read_sql(query3, connection))


# 4. Top 10 loss-making products
print("\n--- LOSS-MAKING PRODUCTS ---")

query4 = """
SELECT
    [Product Name],
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
GROUP BY [Product Name]
HAVING SUM(Profit) < 0
ORDER BY Total_Profit ASC
LIMIT 10;
"""

print(pd.read_sql(query4, connection))


print("\n--- DISCOUNT IMPACT ANALYSIS ---")

query5 = """
SELECT
    Discount,
    COUNT(*) AS Total_Records,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(AVG(Profit), 2) AS Average_Profit
FROM superstore
GROUP BY Discount
ORDER BY Discount;
"""

print(pd.read_sql(query5, connection))


print("\n--- REGIONAL PERFORMANCE ---")

query6 = """
SELECT
    Region,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
GROUP BY Region
ORDER BY Total_Profit DESC;
"""

print(pd.read_sql(query6, connection))

connection.close()
