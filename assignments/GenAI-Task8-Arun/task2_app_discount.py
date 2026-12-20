import streamlit as st

st.title("Price Calculator")

# 1. Product price input (0 se kam na ho)
original_price = st.number_input("Enter product price:", min_value=0.0, value=1000.0, step=10.0)

# 2. Discount percentage slider (0 to 50%)
discount_pct = st.slider("Select discount percentage:", min_value=0, max_value=50, value=10)

# 3. Button click par calculation aur output
if st.button("Calculate Discount"):
    discount_amount = original_price * (discount_pct / 100)
    final_price = original_price - discount_amount

    st.success(f"Final Price: {final_price:.2f}")
    st.write(f"Original Price: {original_price:.2f}")
    st.write(f"Discount: {discount_pct}%")
    st.write(f"Final Price: {final_price:.2f}")

    # Optional comparison table using simple list of lists (no pandas)
    comparison_rows = [
        ["Before (Original Price)", f"{original_price:.2f}"],
        ["After (Final Price)", f"{final_price:.2f}"],
    ]
    st.table(comparison_rows)