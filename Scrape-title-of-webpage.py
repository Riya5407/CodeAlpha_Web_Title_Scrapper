#Scrape title from static webpage

import requests 
from bs4 import BeautifulSoup

print("========= Webpage Title Scraper =========")

url = input("Enter the URL of the webpage: ")

try:
    response = requests.get(url)

    response.raise_for_status()

    soup = BeautifulSoup(response.text, 'html.parser')

    title = soup.title.string if soup.title else "No title found"

    print("\nWebsite Title: ")
    print(title)

    with open("website_title.txt", "w", encoding="utf-8") as file:
        file.write(f"URL: {url}\n")
        file.write(f"Title: {title}")

    print("\nTitle saved to website_title.txt")

except requests.exceptions.RequestException as e:
    print("Error:", e)

except AttributeError:
    print("No title tag found on the webpage.")

