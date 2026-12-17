import pandas as pd

# Load the dataset
df = pd.read_csv("amazon.csv")

# Convert text columns to numbers
df["discounted_price"] = df["discounted_price"].str.replace("₹", "").str.replace(",", "").astype(float)
df["discount_percentage"] = df["discount_percentage"].str.replace("%", "").astype(float)
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

# Get the main category
df["main_category"] = df["category"].str.split("|").str[0]

# Basic analysis
print("Number of products:", len(df))
print("Average rating:", round(df["rating"].mean(), 2))
print("Average discount (%):", round(df["discount_percentage"].mean(), 2))
print("Highest discount (%):", df["discount_percentage"].max())

print("\nAverage discount by category:")
print(df.groupby("main_category")["discount_percentage"].mean().round(2))