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
    session.get("https://www.imdb.com/")
    
    search_url = f"https://www.imdb.com/find/?q={query}&s=tt"
    response = session.get(search_url)
    
    soup = BeautifulSoup(response.text, "html.parser")
    # Finding result items (IMDB search results list)
    result_items = soup.find_all("li", class_="ipc-metadata-list-summary-item")
    print(f"Items found: {len(result_items)}")
    
    results = []
    for item in result_items:
        title_tag = item.find("a", class_="ipc-metadata-list-summary-item__t")
        if not title_tag:
            continue
            
        title = title_tag.text.strip()
        imdb_url = "https://www.imdb.com" + title_tag.get("href", "")
        
        results.append({
            "title": title,
            "imdb_url": imdb_url
        })
        print(f"Title: {title}, Link: {imdb_url}")
    
    return results

if __name__ == "__main__":
    search_imdb("inception")
