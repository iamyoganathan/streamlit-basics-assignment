import pandas as pd
import streamlit as st

st.title("Sales Summary Dashboard")
st.subheader("Explore product sales by category using the sidebar filter.")

data = {
    "Product": ["Laptop", "Mouse", "Desk Chair", "Notebook", "Monitor", "Pen Set"],
    "Category": ["Electronics", "Electronics", "Furniture", "Stationery", "Electronics", "Stationery"],
    "Sales": [1200, 150, 320, 90, 450, 60],
}

df = pd.DataFrame(data)

categories = sorted(df["Category"].unique())
selected_category = st.sidebar.selectbox("Select Category", categories)

filtered_df = df[df["Category"] == selected_category]

st.dataframe(filtered_df)
st.line_chart(filtered_df.set_index("Product")["Sales"])
