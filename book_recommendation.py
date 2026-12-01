import pandas as pd
from pathlib import Path
from mlxtend.frequent_patterns import apriori, association_rules

# Locate project folder
BASE_DIR = Path(__file__).resolve().parent

# Load transaction matrix
basket = pd.read_csv(
    BASE_DIR / "bookmate_transaction_matrix.csv",
    index_col=0
)

basket = basket.astype(bool)

# Generate frequent itemsets
frequent_itemsets = apriori(
    basket,
    min_support=0.05,
    use_colnames=True
)

# Generate association rules
try:
    rules = association_rules(
        frequent_itemsets,
        metric="confidence",
        min_threshold=0.30,
        num_itemsets=len(basket)
    )
except TypeError:
    rules = association_rules(
        frequent_itemsets,
        metric="confidence",
        min_threshold=0.30
    )

# Display available books
books = sorted(basket.columns.tolist())

print("\n================================")
print("       WELCOME TO BOOKMATE")
print("   LIBRARY BOOK RECOMMENDATION")
print("================================")

print("\nAVAILABLE BOOKS:")
for i, book in enumerate(books, start=1):
    print(f"{i}. {book}")

# Ask user to select a book
selected_book = input(
    "\nEnter the exact book title: "
).strip()

if selected_book not in books:
    print("\nSorry! Book not found. Please check the title.")
else:
    recommendations = []

    for _, rule in rules.iterrows():
        if selected_book in rule["antecedents"]:
            for recommended_book in rule["consequents"]:
                if recommended_book != selected_book:
                    recommendations.append({
                        "book": recommended_book,
                        "confidence": rule["confidence"],
                        "lift": rule["lift"],
                        "support": rule["support"]
                    })

    # Sort by confidence
    recommendations.sort(
        key=lambda x: x["confidence"],
        reverse=True
    )

    print("\nBOOK YOU SELECTED:", selected_book)
    print("\nBOOKMATE RECOMMENDATIONS:")

    if not recommendations:
        print("No recommendations found for this book.")
    else:
        shown = set()
        count = 0

        for item in recommendations:
            if item["book"] not in shown:
                shown.add(item["book"])
                count += 1

                print(f"\n{count}. {item['book']}")
                print(
                    "Confidence:",
                    round(item["confidence"], 3)
                )
                print(
                    "Lift:",
                    round(item["lift"], 3)
                )

                if count == 5:
                    break

print("\nThank you for using BOOKMATE!")
