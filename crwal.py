import requests
from bs4 import BeautifulSoup
import json


URLS = [
    "https://lawyersbugle.com/blogs?blogcategory=Contract+Law",
    "https://corporate.cyrilamarchandblogs.com/category/contract-law/",
    "https://indiacorplaw.in/tag/contract-law/",
    "https://bharatchugh.in/category/contract-law/",
    "https://www.taxmann.com/post/blog/basic-primer-on-the-indian-contract-act/"
]


def get_page_text(url):
    """Extract clean visible text from webpage."""
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        # remove JS/CSS
        for tag in soup(["script", "style"]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True)
        return text
    except Exception as e:
        print(f"[ERROR] Cannot fetch {url} → {e}")
        return ""


def chunk_text(text, chunk_size=800):
    """Split text into chunks by word count."""
    words = text.split()
    chunks = [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]
    return chunks


# Final JSON object
json_data = []

chunk_id = 1


for url in URLS:
    print(f"Processing → {url}")
    text = get_page_text(url)
    if not text:
        continue

    chunks = chunk_text(text)

    for chunk in chunks:
        json_data.append({
            "id": f"chunk_{chunk_id}",
            "text": chunk,
            "source": url
        })
        chunk_id += 1


# Save JSON file
with open("contract_law_chunks.json", "w", encoding="utf-8") as f:
    json.dump(json_data, f, indent=4, ensure_ascii=False)

print("✅ JSON file saved as contract_law_chunks.json")