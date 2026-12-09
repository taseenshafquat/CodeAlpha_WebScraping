import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("books_scraped.csv")
rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
df["Rating_Num"] = df["Rating"].map(rating_map)

sns.set_theme(style="whitegrid")

# Chart 1: Price Distribution
plt.figure(figsize=(8, 5))
sns.histplot(df["Price_GBP"], bins=15, kde=True, color="#2b5c8f")
plt.title("Book Price Distribution (£)", fontsize=14, fontweight="bold")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("1_price_distribution.png", dpi=300)
plt.close()

# Chart 2: Book Count by Star Rating
plt.figure(figsize=(8, 5))
sns.countplot(x="Rating_Num", data=df, palette="viridis")
plt.title("Inventory Count by Star Rating", fontsize=14, fontweight="bold")
plt.xlabel("Star Rating (1 to 5)")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("2_rating_counts.png", dpi=300)
plt.close()

# Chart 3: Price Spread Across Ratings (Boxplot)
plt.figure(figsize=(8, 5))
sns.boxplot(x="Rating_Num", y="Price_GBP", data=df, palette="coolwarm")
plt.title("Price Spread by Star Rating", fontsize=14, fontweight="bold")
plt.xlabel("Star Rating (1 to 5)")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("3_price_vs_rating.png", dpi=300)
plt.close()

print("Saved all 3 charts successfully.")
