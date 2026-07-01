import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("h3")

    print("Book Titles:\n")

    for i, book in enumerate(books, start=1):
        title = book.find("a")["title"]
        print(f"{i}. {title}")
else:
    print("Failed to retrieve the webpage.")
    