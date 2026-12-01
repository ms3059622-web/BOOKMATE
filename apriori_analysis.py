import pandas as pd
from pathlib import Path
from mlxtend.frequent_patterns import apriori, association_rules

# Locate the BOOKMATE folder
BASE_DIR = Path(__file__).resolve().parent

# Load transaction matrix
basket = pd.read_csv(
    BASE_DIR / "bookmate_transaction_matrix.csv",
    index_col=0
)

# Convert values into Boolean format
basket = basket.astype(bool)

print("BOOKMATE TRANSACTION MATRIX LOADED!")
print("Matrix shape:", basket.shape)

# Apply Apriori algorithm
frequent_itemsets = apriori(
    basket,
    min_support=0.05,
    use_colnames=True
)

print("\nFREQUENT ITEMSETS:")
print(frequent_itemsets.head(20))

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

# Display association rules
print("\nASSOCIATION RULES:")
if rules.empty:
    print("No rules found. Try lowering the minimum support.")
else:
    print(
        rules[
            ["antecedents", "consequents",
             "support", "confidence", "lift"]
        ].head(20)
    )

# Save results
frequent_itemsets.to_csv(
    BASE_DIR / "frequent_itemsets.csv",
    index=False
)

rules.to_csv(
    BASE_DIR / "bookmate_association_rules.csv",
    index=False
)

print("\nAPRIORI ANALYSIS COMPLETED!")
print("Frequent itemsets and association rules saved.")
