import streamlit as st
import pandas as pd
from pathlib import Path
from mlxtend.frequent_patterns import apriori, association_rules

BASE_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_title="BOOKMATE",
    page_icon="📚",
    layout="wide"
)

@st.cache_data
def load_data():
    basket = pd.read_csv(
        BASE_DIR / "bookmate_transaction_matrix.csv",
        index_col=0
    )
    return basket.astype(bool)

@st.cache_data
def generate_rules():
    basket = load_data()

    itemsets = apriori(
        basket,
        min_support=0.05,
        use_colnames=True
    )

    try:
        rules = association_rules(
            itemsets,
            metric="confidence",
            min_threshold=0.30,
            num_itemsets=len(basket)
        )
    except TypeError:
        rules = association_rules(
            itemsets,
            metric="confidence",
            min_threshold=0.30
        )

    return itemsets, rules

st.title("📚 BOOKMATE")
st.subheader("Library Book Recommendation System")
st.write("Discover your next book using the Apriori Algorithm.")

try:
    basket = load_data()
    itemsets, rules = generate_rules()

    col1, col2, col3 = st.columns(3)
    col1.metric("Transactions", len(basket))
    col2.metric("Unique Books", len(basket.columns))
    col3.metric("Association Rules", len(rules))

    tab1, tab2, tab3 = st.tabs(
        ["Book Recommendations", "Analytics", "Source Code"]
    )

    with tab1:
        st.header("Find Your Next Book")

        books = sorted(basket.columns.tolist())
        selected_book = st.selectbox("Select a book", books)

        if st.button("Get Recommendations"):
            results = []

            for _, rule in rules.iterrows():
                if rule["antecedents"] == frozenset([selected_book]):
                    for book in rule["consequents"]:
                        results.append({
                            "Recommended Book": book,
                            "Support": round(rule["support"], 3),
                            "Confidence": round(rule["confidence"], 3),
                            "Lift": round(rule["lift"], 3)
                        })

            if results:
                result_df = pd.DataFrame(results)
                result_df = result_df.drop_duplicates(
                    subset=["Recommended Book"]
                )
                result_df = result_df.sort_values(
                    "Confidence", ascending=False
                ).head(5)

                st.success("Recommendations generated!")
                st.dataframe(
                    result_df,
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.info("No recommendations found. Try another book.")

    with tab2:
        st.header("Library Analytics")

        st.subheader("Top 10 Borrowed Books")
        counts = basket.sum().sort_values(
            ascending=False
        ).head(10)
        st.bar_chart(counts)

        st.subheader("Frequent Itemsets")
        st.dataframe(itemsets.head(20), use_container_width=True)

        st.subheader("Association Rules")
        if not rules.empty:
            display = rules[
                ["antecedents", "consequents",
                 "support", "confidence", "lift"]
            ].copy()
            display["antecedents"] = display["antecedents"].astype(str)
            display["consequents"] = display["consequents"].astype(str)
            st.dataframe(display.head(30), use_container_width=True)
        else:
            st.info("No association rules available.")

    with tab3:
        st.header("BOOKMATE Source Code")

        files = [
            "create_dataset.py",
            "check_dataset.py",
            "data_analysis.py",
            "apriori_analysis.py",
            "book_recommendation.py",
            "bookmate_app.py",
            "app.py"
        ]

        for filename in files:
            path = BASE_DIR / filename
            if path.exists():
                with st.expander(filename):
                    st.code(
                        path.read_text(encoding="utf-8"),
                        language="python"
                    )

except Exception as error:
    st.error("Unable to load BOOKMATE.")
    st.exception(error)

st.divider()
st.caption("BOOKMATE | Python | Pandas | Streamlit | Apriori")
