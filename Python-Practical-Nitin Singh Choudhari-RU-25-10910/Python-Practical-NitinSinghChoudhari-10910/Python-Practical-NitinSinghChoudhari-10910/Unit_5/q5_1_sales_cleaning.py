# Name: Nitin Singh Choudhari
# Roll Number: RU-25-10910
# Unit: 5
# Question: 5.1

import numpy as np
import pandas as pd

n = 15
df = pd.DataFrame({
    "Order_ID": range(101, 101 + n),
    "Date": pd.date_range("2026-01-05", periods=n, freq="7D"),
    "Region": ["North", "South", "East", "West", "North"] * 3,
    "Category": ["Electronics", "Furniture", "Stationery"] * 5,
    "Units_Sold": [2, 5, 20, np.nan, 3, 15, 4, 6, np.nan, 2, 1, 30, 5, 8, 12],
    "Unit_Price": [55000, 2500, 60, 15000, np.nan, 55, 50000, 2700, 65,
                   16000, 4500, 50, 52000, np.nan, 70],
})
df.insert(4, "Product", ["Laptop", "Chair", "Notebook", "Phone", "Table", "Pen",
                 "Laptop", "Chair", "Marker", "Phone", "Table", "Pen",
                 "Laptop", "Sofa", "Notebook"])
df.loc[[2, 7], "Region"] = np.nan
df = pd.concat([df, df.iloc[[1, 4]]], ignore_index=True)  # 2 duplicate rows

print("Missing values:\n", df.isna().sum())
print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(
    df.groupby("Category")["Unit_Price"].transform("median"))
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

df["Total_Sales"] = df["Units_Sold"].mul(df["Unit_Price"])
print("\nCleaned data:\n", df.to_string(index=False))

print("\nNorth region (loc):\n", df.loc[df["Region"] == "North", ["Product", "Total_Sales"]])
print("\nFirst 5 rows, first 4 columns (iloc):\n", df.iloc[:5, :4])

for column in ("Region", "Category"):
    print(f"\nBy {column}:\n", df.groupby(column)["Total_Sales"].agg(["sum", "mean", "count"]))

print("\nDescribe:\n", df.describe())
