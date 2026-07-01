# Webpage Title Scraper

A task automation script that fetches a fixed webpage, extracts its `<title>`,
and saves the result to a log file.

## Goal
Automate a small, real-life repetitive task: scraping the title of a webpage
and keeping a saved record of it.

## Features
- Fetches raw HTML from a target URL using `requests`
- Extracts the page title using a regular expression (handles multi-line and
  mixed-case `<TITLE>` tags)
- Cleans up extra whitespace in the extracted title
- Creates an output folder automatically if it doesn't exist
- Appends each result (URL, timestamp, title) to a running log file instead of
  overwriting previous results

## Key Concepts Used
`requests`, `re`, file handling, `os`

## Requirements
```bash
pip install requests
```

## How to Run
```bash
python3 title_scraper.py
```

## How to Use
1. Set `TARGET_URL` at the top of `title_scraper.py` to the webpage you want
   to scrape (defaults to `https://www.python.org`).
2. Run the script.
3. The page title is printed to the console and appended to
   `scraped_titles/titles_log.txt`.

## Notes
- Requires an internet connection to fetch the live webpage.
- If the page has no `<title>` tag, or the request fails (bad URL, timeout,
  connection error), the script will print a clear error message instead of
  crashing.
