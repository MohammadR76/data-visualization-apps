import streamlit as st
import pandas as pd

data = pd.DataFrame({
    "name": ["Ali", "Sara", "Reza"],
    "age": [20, 22, 19]
})

number = st.number_input("Choose Number between 1-2", min_value=1, max_value=2)

if number == 1:
    st.write("Show with dataframe")
    st.dataframe(data)
else:
    st.write("Show with table")
    st.table(data)
