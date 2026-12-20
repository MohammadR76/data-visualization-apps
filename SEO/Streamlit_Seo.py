import streamlit as st
import requests
from bs4 import BeautifulSoup


def fetch_html(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text

    except Exception as e:
        st.error(f"Error fetching page: {e}")
        return None


def main():
    st.title("Internal SEO Analyzer")

    url = st.text_input("Input your URL:")
    keyword = st.text_input("Input your Keyword:")

    if url and keyword:

        html = fetch_html(url)

        if not html:
            return

        soup = BeautifulSoup(html, "html.parser")

        # -------------------
        # Title Analysis
        # -------------------
        title_tag = soup.title.string.strip() if soup.title else ""
        title_len = len(title_tag)

        st.subheader("Title Analysis")
        st.write("Title:", title_tag)
        st.write("Length:", title_len)

        if 50 <= title_len <= 60:
            st.success("Title length is optimal.")
        else:
            st.warning("Title length is not optimal.")

        if keyword.lower() in title_tag.lower():
            st.success("Keyword found in title.")
        else:
            st.warning("Keyword not found in title.")

        # -------------------
        # Meta Description
        # -------------------
        desc_tag = soup.find("meta", attrs={"name": "description"})

        meta_desc = (
            desc_tag.get("content", "")
            if desc_tag else ""
        )

        meta_len = len(meta_desc)

        st.subheader("Meta Description Analysis")
        st.write("Meta Description:", meta_desc)
        st.write("Length:", meta_len)

        if 120 <= meta_len <= 160:
            st.success("Meta description length is optimal.")
        else:
            st.warning("Meta description length is not optimal.")

        if keyword.lower() in meta_desc.lower():
            st.success("Keyword found in meta description.")
        else:
            st.warning("Keyword not found in meta description.")

        # -------------------
        # H1 Analysis
        # -------------------
        h1_tags = soup.find_all("h1")

        st.subheader("H1 Analysis")
        st.write("Number of H1 tags:", len(h1_tags))

        if len(h1_tags) == 1:
            st.success("Exactly one H1 tag found.")
        elif len(h1_tags) == 0:
            st.warning("No H1 tag found.")
        else:
            st.warning(f"{len(h1_tags)} H1 tags found.")

        for i, h1 in enumerate(h1_tags, start=1):
            st.write(f"H1 #{i}: {h1.get_text(strip=True)}")


if __name__ == "__main__":
    main()