import requests
from bs4 import BeautifulSoup

def scrape_article_paragraphs(url):
    """
    Fetches a webpage, extracts all <p> tags within <article>, 
    and saves them to Selected_Document.txt
    
    Args:
        url (str): The URL to scrape
        
    Returns:
        str: The extracted text, or None if failed
    """
    try:
        # Fetch the webpage
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        
        # Check HTTP status code
        if response.status_code == 200:
            print(f"✓ Success! Retrieved page from {url} (Status: {response.status_code})")
        else:
            print(f"✗ Failed! HTTP Status Code: {response.status_code}")
            return None
        
        # Parse the HTML with BeautifulSoup
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find the <article> tag
        article = soup.find('div', id='mw-content-text')
        
        if not article:
            print("✗ Failed! No <article> tag found on the page.")
            return None
        
        # Extract all <p> tags within the <article>
        paragraphs = article.find_all('p')
        
        if not paragraphs:
            print("✗ Failed! No <p> tags found within <article>.")
            return None
        
        # Join paragraph text with blank lines (double newline)
        extracted_text = '\n\n'.join([p.get_text(separator=' ', strip=True) for p in paragraphs if p.get_text(strip=True)])
        
        # Write to file with UTF-8 encoding
        with open('Selected_Document.txt', 'w', encoding='utf-8') as f:
            f.write(extracted_text)
        
        print(f"✓ Success! Extracted {len(paragraphs)} paragraphs and saved to 'Selected_Document.txt'")
        
        return extracted_text
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Failed! Network error: {e}")
        return None
    except Exception as e:
        print(f"✗ Failed! Error: {e}")
        return None

def main():
    """Main function that runs the scraper with hardcoded URL"""
    
    # Hardcoded URL - replace with your target URL
    # Example URLs you can test with:
    # - "https://en.wikipedia.org/wiki/Python_(programming_language)"
    # - "https://www.example.com"
    
    url = "https://en.wikipedia.org/wiki/Philadelphia_Eagles"
    
    print(f"Starting web scraper...\n")
    print(f"Target URL: {url}\n")
    
    # Call the scraping function
    result = scrape_article_paragraphs(url)
    
    if result:
        print(f"\n--- First 200 characters of extracted text ---")
        print(result[:200] + "..." if len(result) > 200 else result)
    else:
        print("\nScraping failed. No text extracted.")

if __name__ == "__main__":
    main()