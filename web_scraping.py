import pandas as pd
import requests
from bs4 import BeautifulSoup

# Base URL for the practice website (Books to Scrape)
base_url = "http://books.toscrape.com/catalogue/page-{}.html"

# List to store extracted book details
books_data = []

# Loop through the first 5 pages (20 books per page = 100 books total)
for page in range(1, 6):
  print(f"Scraping page {page}...")
  url = base_url.format(page)

  # Send HTTP GET request
  response = requests.get(url)

  # Check if the request was successful
  if response.status_code != 200:
    print(f"Failed to retrieve page {page}")
    continue

  # Parse the HTML content using BeautifulSoup
  soup = BeautifulSoup(response.text, "html.parser")

  # Find all book containers on the page
  books = soup.find_all("article", class_="product_pod")

  for book in books:
    # Extract book title
    title = book.h3.a["title"]

    # Extract price and convert to float
    price_text = book.find("p", class_="price_color").text
    price = float(price_text.replace("Â£", "").replace("£", ""))

    # Extract rating (e.g., One, Two, Three, Four, Five)
    rating = book.p["class"][1]

    # Extract stock availability
    availability = book.find("p", class_="instock availability").text.strip()

    # Append extracted data as a dictionary
    books_data.append({
        "Title": title,
        "Price (£)": price,
        "Rating": rating,
        "Availability": availability,
    })

# Convert the list of dictionaries into a Pandas DataFrame
df = pd.DataFrame(books_data)

# Save the DataFrame to a CSV file
output_file = "books_data.csv"
df.to_csv(output_file, index=False, encoding="utf-8")

print(
    f"\nScraping completed! {len(df)} books saved successfully to"
    f" '{output_file}'."
)