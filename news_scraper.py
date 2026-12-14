import requests
from bs4 import BeautifulSoup

url = "https://www.thehindu.com"  # News website URL

# Send HTTP request
headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(url, headers=headers, timeout=15)

    response.raise_for_status()

    
    soup = BeautifulSoup(response.text, "html.parser")  # Parse HTML

    
    headlines = soup.find_all(["h2", "h3"])  # Find headlines

    
    news_list = []   # Store unique headlines

    for headline in headlines:
        title = headline.get_text(strip=True)

        if title and title not in news_list:
            news_list.append(title)

    # Save headlines in text file
    with open("headlines.txt", "w", encoding="utf-8") as file:
        for news in news_list:
            file.write(news + "\n")

    print("News Headlines Scraped Successfully!")
    print("Total Headlines:", len(news_list))

    for news in news_list:
        print("-", news)

    print("\nHeadlines saved in headlines.txt")

except requests.exceptions.RequestException as error:
    print("Website request failed:", error)

except Exception as error:
    print("An error occurred:", error)