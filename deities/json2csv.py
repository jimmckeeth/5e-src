import json
import csv
import os

def normalize_name(name):
    if not name: return ""
    name = name.strip().lower()
    if name.startswith("the "):
        name = name[4:].strip()
    return name

def load_csv_links(file_path, name_col, url_col):
    links = {}
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                name = row.get(name_col)
                url = row.get(url_col)
                if name and url:
                    links[normalize_name(name)] = url.strip()
    return links

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(base_dir, 'deities.json')
    fr_path = os.path.join(base_dir, 'forgottenrealms-deities.csv')
    dd_path = os.path.join(base_dir, 'dungeonsdragons-deities.csv')
    cr_path = os.path.join(base_dir, 'criticalroll-deities.csv')
    dl_path = os.path.join(base_dir, 'dragonlance-deities.csv')
    eb_path = os.path.join(base_dir, 'eberron-deities.csv')
    gh_path = os.path.join(base_dir, 'greyhawk-deities.csv')
    sj_path = os.path.join(base_dir, 'spelljammer-deities.csv')
    wp_path = os.path.join(base_dir, 'wikipedia-deities.csv')
    output_path = os.path.join(base_dir, 'deities.csv')

    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found.")
        return

    # Load links
    fr_links = load_csv_links(fr_path, 'diety', 'URL')
    dd_links = load_csv_links(dd_path, 'deity', 'url')
    cr_links = load_csv_links(cr_path, 'deity', 'url')
    dl_links = load_csv_links(dl_path, 'deity', 'url')
    eb_links = load_csv_links(eb_path, 'deity', 'url')
    gh_links = load_csv_links(gh_path, 'deity', 'url')
    sj_links = load_csv_links(sj_path, 'deity', 'url')
    wp_links = load_csv_links(wp_path, 'name', 'link')

    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    deity_list = data.get('deity', [])
    merged = {}

    for d in deity_list:
        name = d['name']
        if name not in merged:
            merged[name] = {
                'pantheons': set(),
                'alignments': set(),
                'titles': set(),
                'symbols': set(),
                'domains': set(),
                'altNames': set()
            }
        
        m = merged[name]
        if 'pantheon' in d: m['pantheons'].add(d['pantheon'])
        if 'alignment' in d: m['alignments'].add("".join(d['alignment']))
        if 'title' in d: m['titles'].add(d['title'])
        if 'symbol' in d: m['symbols'].add(d['symbol'])
        if 'domains' in d: m['domains'].update(d['domains'])
        if 'altNames' in d: m['altNames'].update(d['altNames'])

    with open(output_path, 'w', encoding='utf-8-sig', newline='') as f:
        fieldnames = [
            'name', 'pantheon', 'alignment', 'title', 'symbol', 
            'domains', 'altNames', 'forgottenrealms-link', 'dungeonsdragons-link', 
            'criticalrole-link', 'dragonlance-link', 'eberron-link', 'greyhawk-link', 'spelljammer-link', 'wikipedia-link'
        ]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for name in sorted(merged.keys()):
            m = merged[name]
            name_norm = normalize_name(name)
            
            writer.writerow({
                'name': name,
                'pantheon': ", ".join(sorted(m['pantheons'])),
                'alignment': ", ".join(sorted(m['alignments'])),
                'title': ", ".join(sorted(m['titles'])),
                'symbol': ", ".join(sorted(m['symbols'])),
                'domains': ", ".join(sorted(m['domains'])),
                'altNames': ", ".join(sorted(m['altNames'])),
                'forgottenrealms-link': fr_links.get(name_norm, ""),
                'dungeonsdragons-link': dd_links.get(name_norm, ""),
                'criticalrole-link': cr_links.get(name_norm, ""),
                'dragonlance-link': dl_links.get(name_norm, ""),
                'eberron-link': eb_links.get(name_norm, ""),
                'greyhawk-link': gh_links.get(name_norm, ""),
                'spelljammer-link': sj_links.get(name_norm, ""),
                'wikipedia-link': wp_links.get(name_norm, "")
            })

    print(f"Successfully created {output_path}")

if __name__ == "__main__":
    main()
