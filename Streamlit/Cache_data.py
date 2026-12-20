import streamlit as st
import time


@st.cache_data
def load_data():
    time.sleep(3)
    return [1, 2, 3, 4]


data = load_data()
st.write(data)
