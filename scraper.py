from bs4 import BeautifulSoup
import requests

def get_imdb_session():
    # session banate hain taaki request block na ho
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9"
    })
    return session

def search_imdb(query):
    session = get_imdb_session()
    
    # pehle homepage hit karo cookies ke liye
    try:
        session.get("https://www.imdb.com/", timeout=10)
    except Exception as e:
        print(f"Error hitting homepage: {e}")
        return []
    
    search_url = f"https://www.imdb.com/find/?q={query}&s=tt"
    try:
        response = session.get(search_url, timeout=10)
    except Exception as e:
        print(f"Error during search: {e}")
        return []
        
    if response.status_code == 403:
        print("IMDB blocked the request (403 Forbidden).")
        return []
    elif response.status_code != 200:
        # just in case
        pass
    
    soup = BeautifulSoup(response.text, "html.parser")
    # Finding result items (IMDB search results list)
    result_items = soup.find_all("li", class_="ipc-metadata-list-summary-item")
    
    results = []
    for item in result_items:
        title_tag = item.find("a", class_="ipc-metadata-list-summary-item__t")
        if not title_tag:
            continue
            
        title = title_tag.text.strip()
        href = title_tag.get("href", "")
        imdb_url = "https://www.imdb.com" + href
        
        # imdb_id nikalna from URL
        imdb_id = "N/A"
        if "/title/" in href:
            parts = href.split("/title/")
            if len(parts) > 1:
                imdb_id = parts[1].split("/")[0]
        
        # metadata extraction (year, type)
        year = "N/A"
        item_type = "N/A"
        
        # list items (year, type, length etc.)
        metadata_list = item.find("ul", class_="ipc-metadata-list-summary-item__tl")
        if metadata_list:
            items = metadata_list.find_all("li")
            if len(items) > 0:
                # first item usually year
                year = items[0].text.strip()
            if len(items) > 1:
                # second item might be type
                item_type = items[1].text.strip()
        
        # agar result mein year nahi toh N/A dedo is already handled
        results.append({
            "title": title,
            "year": year,
            "type": item_type,
            "imdb_id": imdb_id,
            "imdb_url": imdb_url
        })
    
    return results

if __name__ == "__main__":
    search_imdb("inception")
