import requests
import pandas as pd
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com"
quotes_data = []

for page in range(1, 6):
    url = f"{BASE_URL}/page/{page}/"
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    for item in soup.select(".quote"):
        quote = item.select_one(".text").get_text(strip=True)
        author = item.select_one(".author").get_text(strip=True)
        tags = [tag.get_text(strip=True) for tag in item.select(".tags .tag")]
        quotes_data.append({
            "Quote": quote,
            "Author": author,
            "Tags": ", ".join(tags)
        })

result = pd.DataFrame(quotes_data)
result.to_csv("Task1_Web_Scraping/scraped_quotes.csv", index=False, encoding="utf-8")
print(f"Scraped {len(result)} quotes.")
print(result.head())
