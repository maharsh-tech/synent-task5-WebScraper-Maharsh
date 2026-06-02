import json
import os

def save_results(query, data):
    # create data folder if not there
    if not os.path.exists("data"):
        os.makedirs("data")
        
    filename = f"data/{query}_results.json"
    
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
        
    return filename
