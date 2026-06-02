from bs4 import BeautifulSoup
import requests

def get_session():
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9"
    })
    return session

def search_products(query):
    session = get_session()
    
    # We scrape the 'laptops' page which has many items
    search_url = "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops"
    try:
        response = session.get(search_url, timeout=10)
    except Exception as e:
        print(f"Error during search: {e}")
        return []
        
    if response.status_code != 200:
        print(f"Failed to fetch site (Status Code: {response.status_code})")
        return []
    
    soup = BeautifulSoup(response.text, "html.parser")
    # Finding result items
    result_items = soup.find_all("div", class_="thumbnail")
    
    results = []
    for item in result_items:
        title_tag = item.find("a", class_="title")
        if not title_tag:
            continue
            
        title = title_tag.get("title", title_tag.text.strip())
        
        # local search filter (case-insensitive)
        if query.lower() not in title.lower():
            continue
            
        price_tag = item.find("h4", class_="price")
        price = price_tag.text.strip() if price_tag else "N/A"
        
        desc_tag = item.find("p", class_="description")
        description = desc_tag.text.strip() if desc_tag else "N/A"
        
        href = title_tag.get("href", "")
        product_url = "https://webscraper.io" + href
        
        results.append({
            "title": title,
            "price": price,
            "description": description,
            "url": product_url
        })
    
    return results


