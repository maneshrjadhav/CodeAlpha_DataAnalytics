# CodeAlpha Data Analytics Internship Projects

This repository contains my completed tasks for the **CodeAlpha Data Analytics Internship**, demonstrating an end-to-end data analytics workflow from web scraping to data visualization using Python.

## Tasks Completed

### 1. Task 1: Web Scraping (`web_scraping.py`)
- Scraped book data (Title, Price, Rating, Availability) from the first 5 pages (100 books) of [Books to Scrape](http://books.toscrape.com/).
- Libraries used: `requests`, `BeautifulSoup4`, `pandas`.
- Output: `books_data.csv`.

### 2. Task 2: Exploratory Data Analysis (`eda_analysis.py`)
- Explored the dataset structure, data types, missing values, and duplicates.
- Calculated summary statistics, average prices by rating, and identified the most expensive and cheapest books.
- Libraries used: `pandas`.

### 3. Task 3: Data Visualization (`data_visualization.py`)
- Created visual insights from the scraped dataset:
  - **Distribution of Book Prices** (`1_price_distribution.png`) – Histogram with KDE.
  - **Count of Books by Rating** (`2_rating_counts.png`) – Bar Chart.
  - **Book Price vs Rating** (`3_price_vs_rating.png`) – Box Plot.
- Libraries used: `matplotlib`, `seaborn`, `pandas`.

## How to Run
1. Install dependencies:
   ```bash
   pip install requests beautifulsoup4 pandas matplotlib seaborn
