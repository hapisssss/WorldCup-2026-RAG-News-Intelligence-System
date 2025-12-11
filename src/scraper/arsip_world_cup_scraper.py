import requests
from bs4 import BeautifulSoup
import csv
from urllib.parse import urlparse

def scrape_news_website(url):
    # --- Request HTML ---
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
    }
    resp = requests.get(url, headers=headers)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")

    # --- Extract Title ---
    title_tag = soup.find("h1")
    title = title_tag.get_text(strip=True) if title_tag else "No title found"

    # --- Extract Date ---
    date_tag = soup.find("time")
    date = date_tag.get_text(strip=True) if date_tag else None

    # --- Extract Publisher (Domain) ---
    domain = urlparse(url).netloc   # contoh: news.sky.com
    parts = domain.split(".")
    publisher = parts[-2].upper() if len(parts) >= 2 else domain.upper()

    # --- Extract Content ---
    possible_classes = [
        "sdc-article-body__content",
        "article-body",
        "article-content",
        "story-content",
        "post-content",
        "entry-content",
        "content-body"
    ]

    content_div = None
    for cls in possible_classes:
        content_div = soup.find("div", class_=cls)
        if content_div:
            break

    paragraphs = []

    if content_div:
        for p in content_div.find_all("p"):
            text = p.get_text(strip=True)
            if text:
                paragraphs.append(text)
    else:
        for p in soup.find_all("p"):
            text = p.get_text(strip=True)
            if text:
                paragraphs.append(text)

    content = "\n".join(paragraphs)

    return {
        "url": url,
        "title": title,
        "date": date,
        "publisher": publisher,
        "content": content
    }


# ----------------------------
#  TEST SCRAPER
# ----------------------------
urls = [
    'https://news.sky.com/story/everything-you-need-to-know-about-world-cup-2026-13472794',
    'https://edition.cnn.com/2025/12/05/sport/soccer-world-cup-2026-groups',
    'https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026'
    
]

list_news_data = []
for url in urls:
    data = scrape_news_website(url)
    list_news_data.append(data)

    # Logging
    print("TITLE:", data["title"])
    print("DATE :", data["date"])
    print("\nCONTENT:\n", data["content"][:700], "...")


# ----------------------------
#  OPTIONAL: SAVE TO CSV
# ----------------------------
with open("world_cup_2026_data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["url", "title", "date", 'publisher' "content"])
    writer.writeheader()
    writer.writerows(list_news_data)



