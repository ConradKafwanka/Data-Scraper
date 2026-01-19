# Web Scraper

A simple Python web scraper that extracts data from websites and saves it to a CSV file.

## Features

- Uses the `requests` library to fetch web page content
- Parses HTML with `BeautifulSoup`
- Extracts specific data elements (e.g., news headlines, product details)
- Saves extracted data to a CSV file

## Requirements

- Python 3.x
- `requests` library
- `beautifulsoup4` library

## Installation

1. Ensure you have Python 3.x installed.
2. Install the required libraries:
   ```
   pip install requests beautifulsoup4
   ```

## Usage

1. Open the `Data Scraper.py` file.
2. Modify the `url` and output file variables in the `if __name__ == "__main__"` section if needed.
3. Run the script:
   ```
   python "Data Scraper.py"
   ```

The script will scrape data from the specified URL and save it to a CSV file.

## Configuration

To scrape different websites or extract different data:

1. Change the `url` variable to the desired website.
2. Update the HTML parsing logic in the `scrape_news_headlines()` function to match the target site's structure.
3. Adjust the CSS selectors (e.g., `soup.find_all('td', class_='title')`) to target the elements containing your desired data.
4. Modify the `fieldnames` in the CSV writer to match your data fields.

### Example: Scraping Product Prices

To scrape product prices instead of news headlines:

```python
# Example modification for product prices
products = soup.find_all('div', class_='product')
for product in products:
    name = product.find('h2').get_text().strip()
    price = product.find('span', class_='price').get_text().strip()
    data.append({'Name': name, 'Price': price})
```

## Output

The scraped data is saved to a CSV file (default: `headlines.csv`) with columns depending on the extracted data.

## Disclaimer

Ensure you comply with the target website's terms of service and robots.txt file. Web scraping may be subject to legal restrictions in some jurisdictions.