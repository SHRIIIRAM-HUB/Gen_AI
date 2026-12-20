import pandas as pd
import streamlit as st

import streamlit as st 

st.write("Hello World")

st.title("Hello Streamlit")
st.write("This is my first streamlit app")
st.header("Welcome to Streamlit")
st.subheader("This is a Subheader")
st.text("This is plain text")

## Buttons , checkboxes and sliders

if st.button("Click me ! "):
    st.write("Button clicked ! ")

agree=st.checkbox("I agree")
if agree:
    st.write("You agreed!")

level=st.slider("select a level :",1,10,5)
st.write(f"selected level: {level}")

uploaded_file=st.file_uploader("upload a file",type=["csv","text"])

if uploaded_file is not None :
    df=pd.read_csv(uploaded_file)
    st.write(df.head())