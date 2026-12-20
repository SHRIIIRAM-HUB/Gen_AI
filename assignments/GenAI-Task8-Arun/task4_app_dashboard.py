import streamlit as st

# 1. Title + Description
st.title("Simple Sales Dashboard")
st.write("Select a month to view sales metrics and compare monthly sales.")

# 2. Months list for selectbox
months = ["January", "February", "March", "April"]

# 3. Static dictionary of monthly sales
sales = {
    "January": 1200,
    "February": 1500,
    "March": 900,
    "April": 2000,
}

selected_month = st.selectbox("Select a month:", months)

# 4. Display selected month's sales
st.metric(label=f"{selected_month} Sales", value=sales[selected_month])

# 5. Bar chart using simple list (no pandas required)
st.subheader("Monthly Sales Chart")
st.bar_chart(list(sales.values()))