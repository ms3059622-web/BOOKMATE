
import csv
import random
from pathlib import Path

# Make results reproducible
random.seed(42)

# Library borrowing patterns
book_groups = [
    ["Python Programming", "Data Science Fundamentals",
     "Machine Learning Basics"],

    ["Python Programming", "Statistics for Data Science",
     "Data Science Fundamentals"],

    ["Machine Learning Basics", "Artificial Intelligence",
     "Data Science Fundamentals"],

    ["Web Development Basics", "HTML and CSS",
     "JavaScript for Beginners"],

    ["Database Management Systems", "SQL Fundamentals",
     "Python Programming"],

    ["Mystery Novel", "Crime Fiction",
     "Thriller Stories"],

    ["Fantasy Adventures", "Science Fiction",
     "Adventure Stories"],

    ["Business Management", "Entrepreneurship Basics",
     "Marketing Principles"],

    ["Computer Networks", "Cyber Security Essentials",
     "Operating Systems"],

    ["Linear Algebra", "Statistics for Data Science",
     "Machine Learning Basics"]
]

all_books = sorted(set(
    book for group in book_groups for book in group
))

transactions = []

# Generate 300 borrowing transactions
for i in range(1, 301):

    selected_group = random.choice(book_groups)

    borrowed_books = set(selected_group)

    # Add variations to borrowing patterns
    if random.random() < 0.30:
        borrowed_books.discard(
            random.choice(selected_group)
        )

    if random.random() < 0.22:
        borrowed_books.add(random.choice(all_books))

    if random.random() < 0.10:
        borrowed_books.add(random.choice(all_books))

    for book in sorted(borrowed_books):

        transactions.append([
            f"TXN{i:04d}",
            book
        ])

# Save CSV in the same folder as this Python file
file_path = Path(__file__).resolve().parent / "library_transactions.csv"

with open(file_path, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["transaction_id", "book_title"])

    writer.writerows(transactions)

# Display dataset information
print("BOOKMATE DATASET CREATED SUCCESSFULLY!")

print("Total transactions:", 300)
print("Unique books:", len(all_books))
print("Total records:", len(transactions))

print("Dataset saved at:", file_path)
