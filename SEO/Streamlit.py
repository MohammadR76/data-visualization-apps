import streamlit as st
import pandas as pd

st.title("Read CSV File")

up = st.file_uploader("Upload your Csv File", type=["csv"])

if up is not None:
    df = pd.read_csv(up)
    st.subheader("Show Data")
    st.dataframe(df)


