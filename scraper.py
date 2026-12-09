import requests
from bs4 import BeautifulSoup
import pandas as pd

books_data = []

# Scrape first 5 pages (100 books)
for page in range(1, 6):
    url = f"http://toscrape.com{page}.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    
    for book in soup.find_all("article", class_="product_pod"):
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text.replace("£", "").replace("Â", "")
        rating = book.p["class"][1]
        availability = book.find("p", class_="instock availability").text.strip()
        
        books_data.append({
            "Title": title,
            "Price_GBP": float(price),
            "Rating": rating,
            "Availability": availability
        })

df = pd.DataFrame(books_data)
df.to_csv("books_scraped.csv", index=False)
print(f"Successfully scraped {len(df)} records to books_scraped.csv")
