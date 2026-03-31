import json
import csv
import os

def normalize_name(name):
    if not name: return ""
    name = name.strip().lower()
    if name.startswith("the "):
        name = name[4:].strip()
    return name

def load_urls():
    urls = set()
    source_files = [
        ('deities/dungeonsdragons-deities.csv', 'deity'),
        ('deities/forgottenrealms-deities.csv', 'diety'),
        ('deities/criticalroll-deities.csv', 'deity'),
        ('deities/dragonlance-deities.csv', 'deity'),
        ('deities/eberron-deities.csv', 'deity'),
        ('deities/greyhawk-deities.csv', 'deity'),
        ('deities/spelljammer-deities.csv', 'deity'),
        ('deities/wikipedia-deities.csv', 'name')
    ]

    for file_path, name_col in source_files:
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    name = row.get(name_col)
                    if name:
                        urls.add(normalize_name(name))
    return urls

def main():
    urls = load_urls()
    
    deities_json_path = os.path.join('deities', 'deities.json')
    if not os.path.exists(deities_json_path):
        print(f"Error: {deities_json_path} not found.")
        return

    with open(deities_json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    deity_list = data.get('deity', [])
    missing = set()
    
    for d in deity_list:
        name = d['name']
        if normalize_name(name) not in urls:
            missing.add(name)

    with open('deities/deities-missing-link.csv', 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Deity Name'])
        for name in sorted(list(missing)):
            writer.writerow([name])
    
    print(f"Successfully created deities/deities-missing-link.csv with {len(missing)} missing deities.")

if __name__ == "__main__":
    main()
