"""
Task Automation: Webpage Title Scraper
Fetches a fixed webpage, extracts its <title> using a regular expression,
and saves the result to a text file.

Key Concepts Used: requests, re, file handling, os.
"""

import os
import re
from datetime import datetime

import requests

# The fixed webpage to scrape (change this to any URL you like)
TARGET_URL = "https://www.python.org"

# Where to save the results
OUTPUT_FOLDER = "scraped_titles"
OUTPUT_FILE = os.path.join(OUTPUT_FOLDER, "titles_log.txt")


def fetch_page_html(url):
    """
    Download the raw HTML of a webpage.
    Returns the HTML as a string, or None if the request fails.
    """
    try:
        # A User-Agent header helps avoid being blocked by some sites
        headers = {"User-Agent": "Mozilla/5.0 (Task Automation Script)"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raises an error for bad status codes (4xx, 5xx)
        return response.text
    except requests.exceptions.RequestException as error:
        print(f"Error fetching the page: {error}")
        return None


def extract_title(html):
    """
    Extract the content of the <title> tag from raw HTML using regex.
    Returns the title as a string, or None if not found.
    """
    if not html:
        return None

    # re.IGNORECASE handles <TITLE>, <Title>, etc.
    # re.DOTALL lets '.' match newlines in case the title spans multiple lines
    match = re.search(r"<title.*?>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)

    if match:
        # Clean up extra whitespace/newlines from the extracted title
        title = match.group(1).strip()
        title = re.sub(r"\s+", " ", title)
        return title

    return None


def save_title(url, title):
    """Append the scraped title (with URL and timestamp) to the output file."""
    # Create the output folder if it doesn't already exist
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(OUTPUT_FILE, mode="a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {url}\n")
        f.write(f"Title: {title}\n")
        f.write("-" * 50 + "\n")

    print(f"Title saved to: {OUTPUT_FILE}")


def main():
    print(f"Fetching page: {TARGET_URL}")
    html = fetch_page_html(TARGET_URL)

    if html is None:
        print("Could not retrieve the webpage. Please check the URL or your internet connection.")
        return

    title = extract_title(html)

    if title:
        print(f"Page title found: {title}")
        save_title(TARGET_URL, title)
    else:
        print("No <title> tag was found on this page.")


if __name__ == "__main__":
    main()
