import streamlit as st
import requests

st.title("GitHub User Info")

username = st.text_input("Enter GitHub username")

if st.button("Fetch Data"):
    if username:
        url = f"https://api.github.com/users/{username}"
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            data = response.json()
            st.write("Login:", data["login"])
            st.write("Public repos:", data["public_repos"])
            st.write("Followers:", data["followers"])
        else:
            st.error("User not found")
