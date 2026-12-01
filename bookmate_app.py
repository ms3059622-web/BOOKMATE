import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
from pathlib import Path
from mlxtend.frequent_patterns import apriori, association_rules

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Load transaction matrix
basket = pd.read_csv(
    BASE_DIR / "bookmate_transaction_matrix.csv",
    index_col=0
).astype(bool)

# Apply Apriori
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

books = sorted(basket.columns.tolist())

# Recommendation function
def recommend_books():
    selected_book = book_dropdown.get()

    if not selected_book:
        messagebox.showwarning(
            "Selection Required",
            "Please select a book first."
        )
        return

    result_box.delete("1.0", tk.END)

    recommendations = []

    for _, rule in rules.iterrows():
        if selected_book in rule["antecedents"]:
            for book in rule["consequents"]:
                recommendations.append((
                    book,
                    rule["confidence"],
                    rule["lift"]
                ))

    recommendations.sort(
        key=lambda x: x[1],
        reverse=True
    )

    result_box.insert(
        tk.END,
        "BOOKMATE RECOMMENDATIONS\n\n"
    )

    shown = set()
    count = 0

    for book, confidence, lift in recommendations:
        if book not in shown:
            shown.add(book)
            count += 1

            result_box.insert(
                tk.END,
                f"{count}. {book}\n"
                f"   Confidence: {confidence:.2f}\n"
                f"   Lift: {lift:.2f}\n\n"
            )

            if count == 5:
                break

    if count == 0:
        result_box.insert(
            tk.END,
            "No recommendations found for this book."
        )

# Main window
root = tk.Tk()
root.title("BOOKMATE - Library Book Recommendation System")
root.geometry("650x550")
root.configure(bg="#F3F5F7")

# Heading
heading = tk.Label(
    root,
    text="BOOKMATE",
    font=("Arial", 26, "bold"),
    bg="#F3F5F7",
    fg="#243B53"
)
heading.pack(pady=(25, 5))

subtitle = tk.Label(
    root,
    text="Library Book Recommendation System",
    font=("Arial", 12),
    bg="#F3F5F7",
    fg="#52606D"
)
subtitle.pack(pady=5)

# Selection label
tk.Label(
    root,
    text="Select a book:",
    font=("Arial", 12, "bold"),
    bg="#F3F5F7"
).pack(pady=(25, 8))

# Book dropdown
book_dropdown = ttk.Combobox(
    root,
    values=books,
    state="readonly",
    width=45
)
book_dropdown.pack(pady=5)

# Recommendation button
recommend_button = tk.Button(
    root,
    text="GET RECOMMENDATIONS",
    command=recommend_books,
    bg="#243B53",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=10
)
recommend_button.pack(pady=20)

# Results area
result_box = tk.Text(
    root,
    height=13,
    width=65,
    font=("Arial", 11),
    wrap="word"
)
result_box.pack(pady=10)

# Footer
tk.Label(
    root,
    text="Powered by Association Rule Learning - Apriori Algorithm",
    font=("Arial", 9),
    bg="#F3F5F7",
    fg="#52606D"
).pack(pady=10)

root.mainloop()
