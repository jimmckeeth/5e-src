import csv
import os

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(base_dir, 'deities-sources.csv')
    
    # Define sources and their mapping to standard columns (name, url)
    sources = [
        ('dungeonsdragons', os.path.join(base_dir, 'dungeonsdragons-deities.csv'), 'deity', 'url'),
        ('forgottenrealms', os.path.join(base_dir, 'forgottenrealms-deities.csv'), 'diety', 'URL'),
        ('criticalroll', os.path.join(base_dir, 'criticalroll-deities.csv'), 'deity', 'url'),
        ('dragonlance', os.path.join(base_dir, 'dragonlance-deities.csv'), 'deity', 'url'),
        ('eberron', os.path.join(base_dir, 'eberron-deities.csv'), 'deity', 'url'),
        ('greyhawk', os.path.join(base_dir, 'greyhawk-deities.csv'), 'deity', 'url'),
        ('spelljammer', os.path.join(base_dir, 'spelljammer-deities.csv'), 'deity', 'url'),
        ('wikipedia', os.path.join(base_dir, 'wikipedia-deities.csv'), 'name', 'link'),
        ('other', os.path.join(base_dir, 'deities-missing-link.csv'), 'Deity Name', 'Other Link'),
    ]

    combined_data = []

    for source_id, file_path, name_col, url_col in sources:
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    name = row.get(name_col)
                    url = row.get(url_col)
                    if name and url:
                        combined_data.append({
                            'name': name.strip(),
                            'url': url.strip(),
                            'source': source_id
                        })

    with open(output_path, 'w', encoding='utf-8-sig', newline='') as f:
        fieldnames = ['name', 'url', 'source']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in combined_data:
            writer.writerow(row)

    print(f"Successfully created {output_path} with {len(combined_data)} entries.")

if __name__ == "__main__":
    main()
