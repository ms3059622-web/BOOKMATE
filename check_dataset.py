
import csv
from pathlib import Path

file_path = Path(__file__).resolve().parent / "library_transactions.csv"

with open(file_path, "r", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    records = list(reader)

print("First 10 records:")

for record in records[:10]:
    print(record)

print("\nTotal records:", len(records))

print("Total unique transactions:",
      len(set(row["transaction_id"] for row in records)))

print("Total unique books:",
      len(set(row["book_title"] for row in records)))
