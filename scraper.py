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
    print(f"Status Code: {response.status_code}")
    
    return response.text

if __name__ == "__main__":
    search_imdb("inception")
