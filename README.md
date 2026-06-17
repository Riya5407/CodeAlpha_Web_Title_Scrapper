# 🌐 Web Title Scraper

A Python-based web scraping tool that extracts the title of any webpage. The program sends an HTTP request to a website, parses the HTML content, retrieves the page title, and saves the result to a text file.

## 🚀 Features

* Fetch webpage content from a URL
* Extract the title of a webpage
* Display the title in the terminal
* Save the title to a text file
* Handle invalid URLs and connection errors

## 🛠️ Technologies Used

* Python 3
* Requests
* BeautifulSoup4
* File Handling
* Exception Handling

## 📂 Project Structure

```text
CodeAlpha_WebTitleScraper
│
├── web_title_scraper.py
├── website_title.txt
├── README.md
└── screenshots/
```

## 📦 Installation

Install the required libraries:

```bash
pip install requests beautifulsoup4
```

Or install using:

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/CodeAlpha_WebTitleScraper.git
```

2. Navigate to the project directory:

```bash
cd CodeAlpha_WebTitleScraper
```

3. Run the program:

```bash
python web_title_scraper.py
```

## 💻 Sample Output

```text
=== Website Title Scraper ===

Enter website URL:
https://www.python.org

Website Title:
Welcome to Python.org

Title saved to website_title.txt
```

## 📄 Example Saved File

```text
URL: https://www.python.org
Title: Welcome to Python.org
```

## 🎯 Learning Outcomes

Through this project, I practiced:

* Making HTTP requests using Requests
* Parsing HTML using BeautifulSoup
* Extracting data from webpages
* Working with files
* Using exception handling for robust programs

## 📜 Internship Task

This project was developed as part of the Python Programming Internship at CodeAlpha.

## 👩‍💻 Author

Riya Patel
