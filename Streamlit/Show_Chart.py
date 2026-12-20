import streamlit as st
import pandas as pd

data = pd.DataFrame({
    "x": [1, 2, 3, 4],
    "y": [10, 20, 15, 30]
})

choose = st.number_input("Select your Chart:1. line, 2. bar, 3. area",
                         min_value=1, max_value=3)

if st.button("Submit"):
    if choose == 1:
        st.line_chart(data.set_index("x"))
    elif choose == 2:
        st.bar_chart(data.set_index("x"))
    else:
        st.area_chart(data.set_index("x"))
