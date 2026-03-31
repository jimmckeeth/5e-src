import csv
import os
import json
import urllib.request
import urllib.parse
import time

def normalize_name(name):
    if not name: return ""
    name = name.strip().lower()
    if name.startswith("the "):
        name = name[4:].strip()
    return name

def search_wikipedia(name, pantheon):
    # Try searching for "Name pantheon deity" to be specific
    query = f"{name} {pantheon} deity"
    params = urllib.parse.urlencode({
        "action": "query",
        "list": "search",
        "srsearch": query,
        "format": "json",
        "srlimit": 1
    })
    url = f"https://en.wikipedia.org/w/api.php?{params}"
    
    headers = {
        'User-Agent': 'DeityLinkChecker/1.0 (Educational Project)'
    }
    
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())
            search_results = data.get("query", {}).get("search", [])
            if search_results:
                title = search_results[0]["title"]
                # Basic validation: ensure the name is in the title or snippet
                # Wikipedia's search is pretty good, so we'll trust the first result for now
                return f"https://en.wikipedia.org/wiki/{urllib.parse.quote(title.replace(' ', '_'))}"
    except Exception as e:
        print(f"Error searching for {name}: {e}")
    return None

def main():
    input_file = 'deities/deities.csv'
    output_file = 'deities/wikipedia-deities.csv'
    
    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        return

    # Check existing wikipedia links to avoid duplicates
    existing_names = set()
    if os.path.exists(output_file):
        with open(output_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                existing_names.add(row['name'].lower())

    deities_to_search = []
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Check if any link exists in the known columns
            links = [
                row.get('forgottenrealms-link'),
                row.get('dungeonsdragons-link'),
                row.get('criticalrole-link'),
                row.get('dragonlance-link'),
                row.get('eberron-link')
            ]
            # A deity needs a Wikipedia search if all these links are empty AND it's not already in the output file
            if not any(links) and row['name'].lower() not in existing_names:
                deities_to_search.append((row['name'], row['pantheon']))

    if not deities_to_search:
        print("No deities found with missing links.")
        return

    print(f"Found {len(deities_to_search)} deities to search on Wikipedia.")
    
    file_exists = os.path.exists(output_file)
    with open(output_file, 'a', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(['name', 'pantheon', 'link'])
        
        for name, pantheon in deities_to_search:
            print(f"Searching for {name} ({pantheon})...")
            link = search_wikipedia(name, pantheon)
            if link:
                writer.writerow([name, pantheon, link])
                print(f"Found: {link}")
            else:
                print(f"No match for {name}")
            # Be nice to the API
            time.sleep(0.5)

    print(f"Finished checking Wikipedia. Results added to {output_file}")

if __name__ == "__main__":
    main()
