import streamlit as st

# Sidebar
st.sidebar.title("Menu")
choice = st.sidebar.selectbox("Choose page", ["Home", "About"])

if choice == "Home":
    st.write("Welcome to home")
else:
    st.write("About page")

# Columns
col1, col2 = st.columns(2)

with col1:
    st.write("Left side")

with col2:
    st.write("Right side")

# Tabs
tab1, tab2 = st.tabs(["Tab 1", "Tab 2"])

with tab1:
    st.write("Content 1")

with tab2:
    st.write("Content 2")
