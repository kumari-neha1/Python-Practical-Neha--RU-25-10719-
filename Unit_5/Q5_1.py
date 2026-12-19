# Name: KUMARI_NEHA
# Roll No: RU-25-10719
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np

data = {
    "Order_ID": range(1, 17),
    "Date": pd.date_range("2026-01-01", periods=16),
    "Region": ["North", "South", "East", "West"] * 4,
    "Category": ["Electronics", "Clothing", "Food", "Books"] * 4,
    "Product": ["Phone", "Shirt", "Rice", "Novel"] * 4,
    "Units_Sold": [2, 5, np.nan, 3, 1, 4, 6, 2, 3, 5, 2, 4, 2, 3, 1, 6],
    "Unit_Price": [15000, 800, 60, 300, 12000, 900, 55, 250,
                   14000, 750, 65, 350, 16000, 850, 65, 400]
}

df = pd.DataFrame(data)

# Add missing value and duplicate rows
df.loc[2, "Unit_Price"] = np.nan
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

df.to_csv("sales_input.csv", index=False)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())

# Calculate sales
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("Cleaned Data:\n", df)

print("\nUsing loc:")
print(df.loc[df["Total_Sales"] > 1000])

print("\nUsing iloc:")
print(df.iloc[:5])

print("\nRegion Summary:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nCategory Summary:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nStatistics:")
print(df.describe())

df.to_csv("sales_cleaned.csv", index=False)