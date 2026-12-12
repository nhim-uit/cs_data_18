import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


st.set_page_config(page_title="Superstore", page_icon=":bar_chart:", layout="wide")

st.title(":bar_chart: Sample Superstore EDA")

# Read data from csv file
data = pd.read_csv("https://raw.githubusercontent.com/riodev1310/rio_datasets/refs/heads/main/Sample-Superstore.csv")

# Create side bar (left navigation)
st.sidebar.header("Choose filtered data: ")

# Create your Region
region = st.sidebar.multiselect("Pick your Region", data["Region"].unique())

if not region:
    data2 = data.copy()
else:
    # Create separate dataset for region
    data2 = data[data["Region"].isin(region)]

data3 = data2.copy()

# find top 10 sales based on region
data3 = data3.sort_values(by="Sales", ascending=False)
st.dataframe(data3.head(10))


# Sidebar chọn state
state = st.sidebar.multiselect("Choose state:", options=data2["State"].unique())

if state:
    data2 = data2[data2["State"].isin(state)]

# Sidebar chọn city
city = st.sidebar.multiselect("Choose city:", options=data2["City"].unique())


if city:
    data2 = data2[data2["City"].isin(city)]


col1, col2 = st.columns((2))

# Column chart
with col1:
    st.subheader("Revenue by Category")
    revenue_by_category = data2.groupby("Category", as_index=False)["Sales"].sum()
    
    fig, ax = plt.subplots()
    ax.bar(revenue_by_category["Category"], revenue_by_category["Sales"])
    st.pyplot(fig)

with col2:
    st.subheader("% by region")
    revenue_by_region = data2.groupby(by=["Region"], as_index=False)["Sales"].sum()
    
    fig, ax = plt.subplots()
    
    ax.pie(revenue_by_region["Sales"], labels=revenue_by_region["Region"], autopct="%1.1f%%")
    st.pyplot(fig)
