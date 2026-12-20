import streamlit as st

# 1. App ka main heading dikhane ke liye
st.title("Welcome to Streamlit!")

# 2. User se naam lene ke liye text input box
name = st.text_input("Enter your name:")

# 3. Button click hone par greeting print karna
if st.button("Greet Me"):
    cleaned_name = name.strip()
    if cleaned_name:
        st.write(f"Hello, {cleaned_name}!")
    else:
        st.write("Hello, !")