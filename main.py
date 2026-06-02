import sys
import io
from scraper import search_products
from storage import save_results

# Handle windows terminal unicode issues
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def main():
    query = input("Enter product to search on Webscraper.io: ").strip()
    if not query:
        print("Query cannot be empty.")
        return

    print(f"\n  🔍 Searching Webscraper.io for: \"{query}\"")
    print("  " + "─" * 38)
    
    results = search_products(query)
    
    if not results:
        print("  ❌ No results found or something went wrong.")
        print("  " + "─" * 38)
        return
        
    for idx, item in enumerate(results, 1):
        title = item.get("title", "N/A")
        price = item.get("price", "N/A")
        description = item.get("description", "N/A")
        link = item.get("url", "N/A")
        
        print(f"  {idx}.  {title} ({price})")
        print(f"      {description}")
        print(f"      🔗 {link}\n")
        
    print("  " + "─" * 38)
    print(f"  ✅ {len(results)} results found")
    
    # save to json
    saved_path = save_results(query, results)
    print(f"  💾 Saved → {saved_path}\n")

if __name__ == "__main__":
    main()
