import csv
import uuid
import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "lxml")

quotes = soup.find_all("div", class_="quote")

with open("quotes.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["id","Quote", "Author"])

    for quote_id, quote in enumerate(quotes, start=1):
        text = quote.find("span", class_="text").text
        author = quote.find("small", class_="author").text
        writer.writerow([quote_id,text, author])

print("Save Done")