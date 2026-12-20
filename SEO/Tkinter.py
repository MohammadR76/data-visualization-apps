import tkinter as tk
import requests
from bs4 import BeautifulSoup


def seo():
    url = url_entry.get().strip()
    keyword = keyword_entry.get().strip().lower()

    result_text.delete(1.0, tk.END)

    if not url:
        result_text.insert(tk.END, "Please enter a URL.\n")
        return

    try:
        response = requests.get(url, timeout=10)
        result_text.insert(tk.END, f"Status code: {response.status_code}\n")
        result_text.insert(tk.END, "-" * 50 + "\n")

        if response.status_code != 200:
            result_text.insert(tk.END, "Failed to fetch the webpage.\n")
            return

        soup = BeautifulSoup(response.text, "html.parser")

        # Title
        if soup.title and soup.title.string:
            title = soup.title.string.strip()
            result_text.insert(tk.END, f"Title: {title}\n")
            result_text.insert(tk.END, f"Title Length: {len(title)}\n")
            if 50 <= len(title) <= 60:
                result_text.insert(tk.END,
                                   "The title length is between 50-60.\n")
            else:
                result_text.insert(tk.END,
                                   "The title length is not suitable.\n")
        else:
            result_text.insert(tk.END, "Title not found.\n")

        # Meta Description
        meta_desc = soup.find("meta", attrs={"name": "description"})
        if meta_desc and "content" in meta_desc.attrs:
            desc = meta_desc["content"].strip()
            result_text.insert(tk.END, f"Meta Description: {desc}\n")
            result_text.insert(tk.END,
                               f"Meta Description Length: {len(desc)}\n")
            if 120 <= len(desc) <= 160:
                result_text.insert(tk.END,
                                   "The meta description length is "
                                   "between 120-160.\n")
            else:
                result_text.insert(tk.END,
                                   "The meta description length "
                                   "is not suitable.\n")
        else:
            result_text.insert(tk.END, "Meta description not found.\n")

        # Canonical
        can = soup.find("link", rel="canonical")
        if can and "href" in can.attrs:
            result_text.insert(tk.END, f"Canonical: {can['href']}\n")
        else:
            result_text.insert(tk.END, "Canonical not found.\n")

        # Word Count
        text = soup.get_text(strip=True)
        words = text.split()
        word_count = len(words)
        result_text.insert(tk.END, f"Word Count: {word_count}\n")
        if word_count <= 350:
            result_text.insert(tk.END,
                               "The number of words is less than 350.\n")
        else:
            result_text.insert(tk.END, "The number of words is suitable.\n")

        # Images
        images = soup.find_all("img")
        result_text.insert(tk.END, f"Number of Images: {len(images)}\n")
        with_alt = 0
        without_alt = 0

        for img in images:
            if img.get("alt", "").strip():
                with_alt += 1
            else:
                without_alt += 1

        result_text.insert(tk.END, f"Images with alt: {with_alt}\n")
        result_text.insert(tk.END, f"Images without alt: {without_alt}\n")

        # Keyword check
        if keyword:
            keyword_count = text.lower().count(keyword)
            result_text.insert(tk.END,
                               f"Keyword '{keyword}' count: {keyword_count}\n")

    except requests.exceptions.RequestException as e:
        result_text.insert(tk.END, f"Error: {e}\n")


p = tk.Tk()
p.title("Internal SEO")
p.geometry("800x800")

tk.Label(p, text="Website:").pack()
url_entry = tk.Entry(p, width=50)
url_entry.pack()

tk.Label(p, text="Keyword:").pack()
keyword_entry = tk.Entry(p, width=50)
keyword_entry.pack()

tk.Button(p, text="Analyze SEO", command=seo).pack(pady=10)

result_text = tk.Text(p, width=100, height=35)
result_text.pack()

p.mainloop()
