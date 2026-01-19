import requests
from bs4 import BeautifulSoup
import csv

def scrape_news_headlines(url, output_file):
    """
    Scrapes news headlines from a given URL and saves them to a CSV file.

    Args:
        url (str): The URL of the website to scrape.
        output_file (str): The path to the output CSV file.
    """
    try:
        # Send a GET request to the website
        response = requests.get(url)
        response.raise_for_status()  # Raise an error for bad status codes

        # Parse the HTML content
        soup = BeautifulSoup(response.content, 'html.parser')

        # Find all headline elements (adjust selector based on the website)
        # For Hacker News, headlines are in <td class="title"><a href="...">
        headlines = []
        title_tds = soup.find_all('td', class_='title')
        for td in title_tds:
            a = td.find('a')
            if a and 'href' in a.attrs:
                title = a.get_text().strip()
                link = a['href']
                # Skip comment links
                if not link.startswith('item?'):
                    headlines.append({'Title': title, 'URL': link})

        # Write to CSV
        with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['Title', 'URL']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(headlines)

        print(f"Scraped {len(headlines)} headlines and saved to {output_file}")

    except requests.RequestException as e:
        print(f"Error fetching the webpage: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Example usage: Scrape Hacker News headlines
    url = "https://news.ycombinator.com/"
    output_file = "headlines.csv"
    scrape_news_headlines(url, output_file)
