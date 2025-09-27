import streamlit as st
import pandas as pd

st.title("chai sales dasborad")

file = st.file_uploader("upload your file", type=["csv"])

if file is not None:
    df = pd.read_csv(file)
    st.subheader("Data Preview")
    st.dataframe(df)

    st.subheader("Data Summary")
    st.write(df.describe())

    cities = df["City"].unique()
    selected_city = st.selectbox("Filter by city", options=cities)
    filtered_data = df[df["City"] == selected_city]
    st.dataframe(filtered_data)