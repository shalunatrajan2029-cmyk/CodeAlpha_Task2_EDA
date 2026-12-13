import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("books_dataset.csv")
# Convert Price into Numeric
df["Price"] = df["Price"].astype(str).str.replace(
    r"[^\d.]", "", regex=True
)

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
# Convert Rating into Numeric

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["Rating"] = df["Rating"].astype(str).str.strip().map(rating_map)
# Display first 5 rows
print("BOOKS DATASET")
print(df.head())
# Dataset Information
print("\nDATASET INFORMATION")
print(df.info())

# Dataset Shape
print("\nDATASET SHAPE")
print(df.shape)

# Column Names
print("\nCOLUMN NAMES")
print(df.columns)

# Data Types
print("\nDATA TYPES")
print(df.dtypes)
# Check Missing Values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check Duplicate Records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())
# Book Price Analysis
print("\nBOOK PRICE ANALYSIS")

print("Average Price:", df["Price"].mean())
print("Maximum Price:", df["Price"].max())
print("Minimum Price:", df["Price"].min())
print("Median Price:", df["Price"].median())
# Book Rating Analysis
print("\nBOOK RATING ANALYSIS")

print("Average Rating:", df["Rating"].mean())
print("Highest Rating:", df["Rating"].max())
print("Lowest Rating:", df["Rating"].min())

print("\nRating Count:")
print(df["Rating"].value_counts())
# Book Price Distribution Graph

plt.figure(figsize=(8, 5))

plt.hist(df["Price"], bins=10)

plt.title("Book Price Distribution")
plt.xlabel("Book Price")
plt.ylabel("Number of Books")

plt.show()
# Book Rating Distribution

plt.figure(figsize=(8, 5))

sns.countplot(x="Rating", data=df)

plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.show()
# Save Cleaned Dataset
df.to_csv("cleaned_books_dataset.csv", index=False)

print("\nCleaned dataset saved successfully!")
df.to_csv("cleaned_books_dataset.csv", index=False)
print("Cleaned dataset saved successfully!")
