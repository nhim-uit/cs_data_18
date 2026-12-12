import streamlit as st
import pandas as pd

# Create title
st.title("This is the title")

# how to run streamlit
# python -m streamlit run demo.py

# create header
st.header("This is the header")

# create text
st.text("This is a text")

# create checkbox
nationality = st.selectbox("Where are you from?", options=["Options?", "Viet Nam", "Canada", "Thai Lan"])

if nationality != "Options?":
    st.text(nationality)
    
goods = st.multiselect("Choose good?", options=["May tinh", "Dien thoai", "Tui xach"])
st.text(goods)

data = pd.read_csv("https://raw.githubusercontent.com/riodev1310/rio_datasets/refs/heads/main/Sample-Superstore.csv")

st.dataframe(data)