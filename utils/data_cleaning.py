
import pandas as pd

# 1. Load the retail dataset
df = pd.read_csv("data/superstore.csv", encoding="cp1252")

# 2. Display first 5 rows
print("\n--- FIRST 5 RECORDS ---")
print(df.head())

# 3. Display dataset size
print("\n--- DATASET SHAPE ---")
print(df.shape)

# 4. Display column information
print("\n--- DATASET INFORMATION ---")
df.info()

# 5. Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 6. Check duplicate records
print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())

# 7. Display statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())


# DATA TRANSFORMATION

# Convert date columns
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Create new analytical columns
df["Order Year"] = df["Order Date"].dt.year

df["Order Month"] = df["Order Date"].dt.month_name()

df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

# Calculate profit margin
df["Profit Margin"] = (
    df["Profit"] / df["Sales"]
) * 100

# Display transformed data
print("\n--- TRANSFORMED DATA ---")

print(df[[
    "Order Date",
    "Order Year",
    "Order Month",
    "Shipping Days",
    "Sales",
    "Profit",
    "Profit Margin"
]].head())

# Check invalid values
print("\n--- INVALID DATA CHECK ---")

print("Negative Sales:", (df["Sales"] < 0).sum())

print("Invalid Quantity:", (df["Quantity"] <= 0).sum())

print("Invalid Shipping Days:", (df["Shipping Days"] < 0).sum())

# Save cleaned dataset
df.to_csv("data/cleaned_superstore.csv", index=False)

print("\nCleaned dataset saved successfully!")
