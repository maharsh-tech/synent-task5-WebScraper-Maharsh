# Dynamic E-Commerce Web Scraper

A lightweight Python command-line tool designed to search, scrape, and extract product data from dynamic, infinite-scrolling e-commerce web pages (specifically built using [Webscraper.io Test Sites](https://webscraper.io/test-sites/e-commerce/scroll/computers/laptops) as a sandbox).

Instead of spinning up heavy browser automation engines (like Selenium or Playwright) that consume significant CPU/memory, this scraper uses a highly optimized approach: it pulls the raw page with `requests` and parses the page's initial dynamic hydration JSON state embedded in the HTML using `BeautifulSoup`.

## Features
- **Zero-Dependency Headless Scraping**: Extracts data from dynamic infinite-scroll elements without requiring active browser renderers.
- **Local Search Engine**: Performs fast, case-insensitive searches across both product titles and specs/descriptions.
- **Graceful Error Handling**: Manages networking delays, unexpected structures, and Windows Unicode console compatibility (supports fully styled UTF-8 console outputs).
- **JSON Serialization**: Automatically generates formatted outputs under `data/{query}_results.json`.

---

## File Architecture

```
.
├── scraper.py      # Establishes the HTTP session, fetches HTML, and extracts dynamic state
├── storage.py      # Automates directory routing and serializes extracted lists to JSON
├── main.py         # Entrypoint controlling input prompts, terminal formatting, and results display
├── .gitignore      # Keeps outputs (*.json), cache, and local venvs untracked
└── requirements.txt
```

---

## Getting Started

### 1. Installation
Clone the repository and install the standard dependencies:
```bash
pip install -r requirements.txt
```

### 2. Usage
Run the main controller script:
```bash
python main.py
```

### Example Input & Output:
```text
Enter product to search on Webscraper.io: lenovo

  🔍 Searching Webscraper.io for: "lenovo"
  ──────────────────────────────────────
  1.  Lenovo V110-15IAP ($321.94)
      Lenovo V110-15IAP, 15.6" HD, Celeron N3350 1.1GHz, 4GB, 128GB SSD, Windows 10 Home
      🔗 https://webscraper.io/test-sites/e-commerce/scroll/product/63

  ...
  
  ──────────────────────────────────────
  ✅ 20 results found
  💾 Saved → data/lenovo_results.json
```
