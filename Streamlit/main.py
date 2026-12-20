import streamlit as st

st.title("Input Your Data")

name = st.text_input("What's Your Name?")
age = st.number_input("How old are you?", min_value=0, max_value=120)

if st.button("Submit"):
    st.write(f"Hello {name}")
    st.write(f"You are {age} years old")
