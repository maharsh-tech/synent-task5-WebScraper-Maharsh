from bs4 import BeautifulSoup
import requests
import json

def get_session():
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9"
    })
    return session

def search_products(query):
    session = get_session()
    
    # We scrape the 'scroll' page to handle infinite scrolling sites
    # webscraper.io loads all these dynamically, embedding them in a data attribute
    search_url = "https://webscraper.io/test-sites/e-commerce/scroll/computers/laptops"
    try:
        response = session.get(search_url, timeout=10)
    except Exception as e:
        print(f"Error during search: {e}")
        return []
        
    if response.status_code != 200:
        print(f"Failed to fetch site (Status Code: {response.status_code})")
        return []
    
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Dynamic sites often store initial state in a JSON data attribute
    container = soup.find("div", class_="ecomerce-items")
    if not container or not container.has_attr("data-items"):
        print("Could not find dynamic data items.")
        return []
        
    try:
        raw_items = json.loads(container["data-items"])
    except json.JSONDecodeError:
        print("Failed to decode JSON from data-items.")
        return []
    
    results = []
    for item in raw_items:
        title = item.get("title", "N/A")
        description = item.get("description", "N/A")
        
        # local search filter (case-insensitive) - check both title and description
        if query:
            q_lower = query.lower()
            if q_lower not in title.lower() and q_lower not in description.lower():
                continue
            
        price_val = item.get("price", "N/A")
        price = f"${price_val}" if price_val != "N/A" else "N/A"
        
        product_id = item.get("id", "")
        product_url = f"https://webscraper.io/test-sites/e-commerce/scroll/product/{product_id}"
        
        results.append({
            "title": title,
            "price": price,
            "description": description,
            "url": product_url
        })
    
    return results


