import pandas as pd

# Load the scraped dataset
df = pd.read_csv("books_data.csv")

print("=== 1. FIRST 5 ROWS ===")
print(df.head())

print("\n=== 2. DATASET INFO (Rows, Columns, Data Types) ===")
print(df.info())

print("\n=== 3. MISSING VALUES CHECK ===")
print(df.isnull().sum())

print("\n=== 4. DUPLICATE ROWS CHECK ===")
print(f"Total duplicate rows: {df.duplicated().sum()}")

print("\n=== 5. SUMMARY STATISTICS ===")
print(df.describe())

# Convert text ratings into numerical values for deeper analysis
rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
df["Rating_Num"] = df["Rating"].map(rating_map)

print("\n=== 6. NUMBER OF BOOKS BY RATING ===")
print(df["Rating"].value_counts())

print("\n=== 7. AVERAGE PRICE BY RATING ===")
print(df.groupby("Rating")["Price (£)"].mean().round(2))

print("\n=== 8. MOST EXPENSIVE BOOK ===")
print(df.loc[df["Price (£)"].idxmax()])

print("\n=== 9. CHEAPEST BOOK ===")
print(df.loc[df["Price (£)"].idxmin()])

print("\n=== 10. AVAILABILITY COUNT ===")
print(df["Availability"].value_counts())