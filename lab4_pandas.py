"""CSC350 Lab 4: Pandas hands-on
Name: M.Ahmad Dar
Roll number: 24-UON-0371

Put sales.csv and sales_messy.csv in the SAME folder as this file.
Run after every task:  python lab4_pandas.py
Commit after every task (git add, git commit -m "Task N done").
"""
import numpy as np
import pandas as pd

print("pandas version:", pd.__version__)

# =====================================================================
# Task 1: Load and explore (2 marks)
# =====================================================================
print("\n=== Task 1 ===")
# 1a. Read sales.csv into a DataFrame called df. Print the first 5 rows.
df = pd.read_csv("sales.csv")
print(df.head())

# 1b. Print the shape and the list of column names.
print(df.shape)
print(list(df.columns))

# 1c. Print describe(), rounded to 1 decimal.
print(df.describe().round(1))

# 1d. Print how many DIFFERENT products there are.
print("different products:", df["product"].nunique())

# =====================================================================
# Task 2: Select, filter, sort (2.5 marks)
# =====================================================================
print("\n=== Task 2 ===")
# 2a. Only the product and qty columns, first 3 rows.
print(df[["product", "qty"]].head(3))

# 2b. The city of the row with label 3 (use loc).
print(df.loc[3, "city"])

# 2c. All orders from Lahore.
lahore = df[df["city"] == "Lahore"]
print(lahore)

# 2d. Product, city and price of Electronics orders with price above 1000.
expensive_electronics = df[(df["category"] == "Electronics") &
                           (df["price"] > 1000)][["product", "city", "price"]]
print(expensive_electronics)

# 2e. The 3 orders with the largest qty (product and qty only).
print(df.sort_values("qty", ascending=False).head(3)[["product", "qty"]])

