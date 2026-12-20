import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Load the scraped dataset
df = pd.read_csv("books_data.csv")

# Map text ratings to numbers
rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
df["Rating_Num"] = df["Rating"].map(rating_map)

# Set a clean visual style
sns.set_theme(style="whitegrid")

# 1. Histogram: Distribution of Book Prices
plt.figure(figsize=(8, 5))
sns.histplot(df["Price (£)"], bins=15, kde=True, color="skyblue")
plt.title("Distribution of Book Prices (£)")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("1_price_distribution.png")
plt.show()

# 2. Bar Chart: Count of Books by Rating
plt.figure(figsize=(8, 5))
sns.countplot(
    x="Rating",
    data=df,
    order=["One", "Two", "Three", "Four", "Five"],
    hue="Rating",
    palette="viridis",
    legend=False,
)
plt.title("Count of Books by Rating")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("2_rating_counts.png")
plt.show()

# 3. Box Plot: Book Price vs Rating
plt.figure(figsize=(8, 5))
sns.boxplot(
    x="Rating_Num",
    y="Price (£)",
    data=df,
    hue="Rating_Num",
    palette="coolwarm",
    legend=False,
)
plt.title("Book Price vs Rating")
plt.xlabel("Rating (1 to 5 Stars)")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("3_price_vs_rating.png")
plt.show()

print("All 3 charts have been successfully generated and saved as PNG files!")