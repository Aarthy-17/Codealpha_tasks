
import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url, timeout=20)

print("Website Status:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

# Display website title
print("\nWebsite Title:")
print(soup.title.text.strip())

# Find all book containers
books = soup.find_all("article", class_="product_pod")

print("\nNumber of books on first page:", len(books))

# Display first book HTML structure
if books:
    print("\nFirst Book HTML:")
    print(books[0].prettify())
