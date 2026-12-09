import pandas as pd
import requests
from bs4 import BeautifulSoup


books_data = []

for page in range(1, 6):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    for book in soup.find_all("article", class_="product_pod"):
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").get_text()
        price = price.replace("£", "").replace("Â", "").strip()
        rating = book.p["class"][1]
        availability = book.find(
            "p", class_="instock availability"
        ).get_text(strip=True)

        books_data.append(
            {
                "Title": title,
                "Price_GBP": float(price),
                "Rating": rating,
                "Availability": availability,
            }
        )

df = pd.DataFrame(books_data)
df.to_csv("books_scraped.csv", index=False)
print(f"Successfully scraped {len(df)} records to books_scraped.csv")
