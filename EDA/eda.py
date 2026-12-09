import pandas as pd

# Load dataset
df = pd.read_csv("books_scraped.csv")

# 1. Structure & Null Audit
print("--- Dataset Info ---")
print(df.info())
print("\n--- Missing Values ---")
print(df.isnull().sum())
print(f"\nDuplicate Rows: {df.duplicated().sum()}")

# 2. Summary Statistics
print("\n--- Statistical Summary ---")
print(df.describe())

# 3. Map text ratings to numbers for correlation/hypothesis checks
rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
df["Rating_Num"] = df["Rating"].map(rating_map)

# 4. Pattern & Anomaly Detection
print("\n--- Average Price by Star Rating ---")
print(df.groupby("Rating_Num")["Price_GBP"].agg(["count", "mean", "median"]))

print("\n--- Top 5 Most Expensive Books ---")
print(df.nlargest(5, "Price_GBP")[["Title", "Price_GBP", "Rating"]])

print("\n--- Price vs Rating Correlation ---")
print(df[["Price_GBP", "Rating_Num"]].corr())
