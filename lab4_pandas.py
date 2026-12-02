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
