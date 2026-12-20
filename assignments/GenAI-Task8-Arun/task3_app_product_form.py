import streamlit as st

st.title("Product Form")

# Sidebar inputs
product_name = st.sidebar.text_input("Product Name")
category = st.sidebar.selectbox(
    "Category",
    ["Electronics", "Clothing", "Books", "Home & Kitchen"]
)
price = st.sidebar.number_input("Price", min_value=0.0, value=100.0, step=1.0)

if st.sidebar.button("Add Product"):
    cleaned_name = product_name.strip()
    if not cleaned_name:
        st.error("Please enter a Product Name before adding.")
    else:
        st.success("Product added successfully!")
        st.write("### Product Details")
        st.write(f"- **Product Name:** {cleaned_name}")
        st.write(f"- **Category:** {category}")
        st.write(f"- **Price:** {price:.2f}")