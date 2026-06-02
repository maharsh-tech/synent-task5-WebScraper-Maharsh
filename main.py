from scraper import search_imdb
from storage import save_results

def main():
    query = input("Enter movie/series to search on IMDB: ").strip()
    if not query:
        print("Query cannot be empty.")
        return

    print(f"\n  🔍 Searching IMDB for: \"{query}\"")
    print("  " + "─" * 38)
    
    results = search_imdb(query)
    
    if not results:
        print("  ❌ No results found or something went wrong.")
        print("  " + "─" * 38)
        return
        
    for idx, item in enumerate(results, 1):
        title = item.get("title", "N/A")
        year = item.get("year", "N/A")
        item_type = item.get("type", "N/A")
        link = item.get("imdb_url", "N/A")
        
        print(f"  {idx}.  {title} ({year}) — {item_type}")
        print(f"      🔗 {link}\n")
        
    print("  " + "─" * 38)
    print(f"  ✅ {len(results)} results found")
    
    # save to json
    saved_path = save_results(query, results)
    print(f"  💾 Saved → {saved_path}\n")

if __name__ == "__main__":
    main()
