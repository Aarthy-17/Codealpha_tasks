
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time

# Website URL
base_url = "https://books.toscrape.com/"
current_url = base_url

# Store scraped data
books_data = []

# Rating conversion
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

# Headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

print("WEB SCRAPING STARTED")

# Navigate through all pages
while current_url:

    print("\nScraping:", current_url)

    try:
        response = requests.get(
            current_url,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # Find all book containers
        books = soup.find_all(
            "article",
            class_="product_pod"
        )

        for book in books:

            # Extract title
            title = book.h3.a["title"]

            # Extract price
            price = book.find(
                "p",
                class_="price_color"
            ).text.strip()

            # Extract rating
            rating_class = book.find(
                "p",
                class_="star-rating"
            )["class"]

            rating_word = rating_class[1]
            rating = rating_map.get(
                rating_word, 0
            )

            # Extract availability
            availability = book.find(
                "p",
                class_="instock availability"
            ).text.strip()

            # Extract book link
            relative_link = book.h3.a["href"]

            book_url = urljoin(
                current_url,
                relative_link
            )

            # Store data
            books_data.append({
                "Title": title,
                "Price": price,
                "Rating": rating,
                "Availability": availability,
                "Book_URL": book_url
            })

        print("Books collected:", len(books_data))

        # Find next page
        next_page = soup.find(
            "li",
            class_="next"
        )

        if next_page:
            next_link = next_page.a["href"]

            current_url = urljoin(
                current_url,
                next_link
            )
        else:
            current_url = None

        # Small delay between requests
        time.sleep(0.5)

    except requests.RequestException as error:
        print("Website request error:", error)
        break

    except (AttributeError, KeyError, IndexError) as error:
        print("Data extraction error:", error)
        break

# Convert data into DataFrame
df = pd.DataFrame(books_data)

# Save dataset
if not df.empty:

    df.to_csv(
        "books_dataset.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("\nSCRAPING COMPLETED!")
    print("Total books:", len(df))

    print("\nFIRST FIVE RECORDS:")
    print(df.head())

    print("\nDATASET INFORMATION:")
    print(df.info())

    print("\nRATING DISTRIBUTION:")
    print(df["Rating"].value_counts().sort_index())

    print("\nCSV FILE SAVED SUCCESSFULLY!")

else:
    print("No book data collected.")
