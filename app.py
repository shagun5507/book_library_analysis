
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Book Analytics",
    page_icon="📚",
    layout="wide"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stMetric"] {
    background-color: #172033;
    border: 1px solid #263449;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #38BDF8;
}

h1, h2, h3 {
    color: #F8FAFC;
}

.stButton button {
    background-color: #2563EB;
    color: white;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data
def load_data():

    df = pd.read_csv("book.csv")

    df.columns = df.columns.str.strip()

    return df


df = load_data()


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("📚 Book Analytics")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "All Books",
        "Search Books",
        "Analytics"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Book Inventory Management System"
)


# ==========================================
# DASHBOARD
# ==========================================

if page == "Dashboard":

    st.title("📊 Book Inventory Dashboard")

    st.write(
        "Welcome to your Book Inventory Analytics System."
    )

    st.markdown("---")

    # Calculations

    total_books = len(df)

    total_copies = df["copies"].sum()

    average_price = df["price"].mean()

    inventory_value = np.sum(
        df["price"] * df["copies"]
    )

    # KPI CARDS

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Books",
        total_books
    )

    col2.metric(
        "Total Copies",
        int(total_copies)
    )

    col3.metric(
        "Average Price",
        f"₹{average_price:.2f}"
    )

    col4.metric(
        "Inventory Value",
        f"₹{inventory_value:,.0f}"
    )

    st.markdown("---")

    # CHARTS

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Books by Category")

        category_counts = df["category"].value_counts()

        fig, ax = plt.subplots(figsize=(8, 5))

        fig.patch.set_facecolor("#172033")
        ax.set_facecolor("#172033")

        ax.bar(
            category_counts.index,
            category_counts.values,
            color="#38BDF8"
        )

        ax.set_xlabel(
            "Category",
            color="white"
        )

        ax.set_ylabel(
            "Number of Books",
            color="white"
        )

        ax.tick_params(colors="white")

        plt.xticks(rotation=30)

        st.pyplot(fig)

        plt.close(fig)

    with col2:

        st.subheader("Price Distribution")

        fig, ax = plt.subplots(figsize=(8, 5))

        fig.patch.set_facecolor("#172033")
        ax.set_facecolor("#172033")

        ax.hist(
            df["price"],
            bins=8,
            color="#A78BFA",
            edgecolor="white"
        )

        ax.set_xlabel("Price", color="white")
        ax.set_ylabel("Frequency", color="white")

        ax.tick_params(colors="white")

        st.pyplot(fig)

        plt.close(fig)

    st.markdown("---")

    st.subheader("Recent Books")

    st.dataframe(
        df.head(),
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# ALL BOOKS
# ==========================================

elif page == "All Books":

    st.title("📚 All Books")

    st.write("Explore your complete book inventory.")

    categories = ["All"] + sorted(
        df["category"].dropna().unique().tolist()
    )

    selected_category = st.selectbox(
        "Select Category",
        categories
    )

    filtered_df = df.copy()

    if selected_category != "All":

        filtered_df = filtered_df[
            filtered_df["category"] == selected_category
        ]

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.success(
        f"Total records found: {len(filtered_df)}"
    )

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇ Download CSV",
        data=csv,
        file_name="books_inventory.csv",
        mime="text/csv"
    )


# ==========================================
# SEARCH BOOKS
# ==========================================

elif page == "Search Books":

    st.title("🔍 Search Books")

    search = st.text_input(
        "Enter book name or author name"
    )

    if search:

        result = df[
            df["book_name"].str.contains(
                search,
                case=False,
                na=False
            )
            |
            df["author"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

        st.write(f"Results found: {len(result)}")

        st.dataframe(
            result,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("Enter a keyword to search books.")


# ==========================================
# ANALYTICS
# ==========================================

elif page == "Analytics":

    st.title("📈 Advanced Analytics")

    # PRICE SORTING

    st.subheader("Sort Books by Price")

    order = st.selectbox(
        "Price Order",
        ["Highest to Lowest", "Lowest to Highest"]
    )

    sorted_df = df.sort_values(
        by="price",
        ascending=(order == "Lowest to Highest")
    )

    st.dataframe(
        sorted_df,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    # CATEGORY PIE CHART

    st.subheader("Category Distribution")

    category_counts = df["category"].value_counts()

    fig, ax = plt.subplots(figsize=(8, 5))

    fig.patch.set_facecolor("#172033")

    ax.pie(
        category_counts.values,
        labels=category_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    ax.set_title(
        "Books by Category",
        color="white"
    )

    st.pyplot(fig)

    plt.close(fig)

    st.markdown("---")

    # INVENTORY VALUE

    st.subheader("Book-wise Inventory Value")

    inventory = df.copy()

    inventory["inventory_value"] = (
        inventory["price"] * inventory["copies"]
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    fig.patch.set_facecolor("#172033")
    ax.set_facecolor("#172033")

    ax.bar(
        inventory["book_name"],
        inventory["inventory_value"],
        color="#34D399"
    )

    ax.set_xlabel("Book Name", color="white")
    ax.set_ylabel("Inventory Value", color="white")

    ax.tick_params(colors="white")

    plt.xticks(rotation=75)

    st.pyplot(fig)

    plt.close(fig)
