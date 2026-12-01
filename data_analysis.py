import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Load dataset
df = pd.read_csv("library_transactions.csv")

print("BOOKMATE DATASET LOADED SUCCESSFULLY!")

print("\nFirst 10 records:")
print(df.head(10))

print("\nDataset shape:")
print(df.shape)

print("\nDataset information:")
print(df.info())

# Clean the dataset

print("\nMissing values:")
print(df.isnull().sum())

df["book_title"] = df["book_title"].str.strip()

df = df.dropna()
df = df.drop_duplicates()

print("\nData cleaning completed!")
print("Remaining records:", len(df))
print("Missing values:", df.isnull().sum().sum())
print("Duplicate records:", df.duplicated().sum())

# Step 5: Find the most borrowed books

book_counts = df["book_title"].value_counts()

print("\nTOP 10 MOST BORROWED BOOKS:")
print(book_counts.head(10))

# Step 6: Visualize the most borrowed books

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))

book_counts.head(10).plot(kind="bar")

plt.title("Top 10 Most Borrowed Books")
plt.xlabel("Book Title")
plt.ylabel("Number of Borrowings")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()
# Step 7: Transaction analysis

transaction_counts = df.groupby("transaction_id")["book_title"].count()

print("\nTOTAL TRANSACTIONS:", len(transaction_counts))

print("\nBOOKS PER TRANSACTION:")
print(transaction_counts.describe())

# Step 8: Create transaction matrix

basket = pd.crosstab(
    df["transaction_id"],
    df["book_title"]
)

basket = (basket > 0).astype(int)

print("\nTRANSACTION MATRIX CREATED!")

print("\nFirst 10 transactions:")
print(basket.head(10))

print("\nMatrix shape:", basket.shape)
# Step 9: Save transaction matrix

import os

folder_path = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.join(
    folder_path,
    "bookmate_transaction_matrix.csv"
)

basket.to_csv(file_path)

print("\nTRANSACTION MATRIX SAVED SUCCESSFULLY!")
print("File location:", file_path)
print("File exists:", os.path.exists(file_path))
