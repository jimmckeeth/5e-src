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
    urls = {}
    
    source_files = {
        'D&D wiki': ('deities/dungeonsdragons-deities.csv', 'deity', 'url'),
        'Forgotten Realms wiki': ('deities/forgottenrealms-deities.csv', 'diety', 'URL'),
        'Critical Role wiki': ('deities/criticalroll-deities.csv', 'deity', 'url'),
        'Dragonlance wiki': ('deities/dragonlance-deities.csv', 'deity', 'url'),
        'Eberron wiki': ('deities/eberron-deities.csv', 'deity', 'url'),
        'Greyhawk wiki': ('deities/greyhawk-deities.csv', 'deity', 'url'),
        'Spelljammer wiki': ('deities/spelljammer-deities.csv', 'deity', 'url'),
        'Wikipedia': ('deities/wikipedia-deities.csv', 'name', 'link')
    }

    for src_name, (file_path, name_col, url_col) in source_files.items():
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    name = row.get(name_col)
                    url = row.get(url_col)
                    if name and url:
                        key = normalize_name(name)
                        if key not in urls: urls[key] = []
                        if (src_name, url.strip()) not in urls[key]:
                            urls[key].append((src_name, url.strip()))
    return urls

def clean_tag(text):
    import re
    if not isinstance(text, str):
        return text
    # Simple tag cleaner for common 5etools tags
    text = re.sub(r'\{@i (.*?)\}', r'*\1*', text)
    text = re.sub(r'\{@bold (.*?)\}', r'**\1**', text)
    text = re.sub(r'\{@book (.*?)\}', r'*\1*', text)
    text = re.sub(r'\{@creature (.*?)\}', r'\1', text)
    text = re.sub(r'\{@item (.*?)\}', r'\1', text)
    text = re.sub(r'\{@spell (.*?)\}', r'\1', text)
    # Generic tag removal for others
    text = re.sub(r'\{@\w+ (.*?)\}', r'\1', text)
    return text

def parse_entries(entries):
    if not entries:
        return ""
    text = []
    for entry in entries:
        if isinstance(entry, str):
            text.append(clean_tag(entry))
        elif isinstance(entry, dict):
            type_ = entry.get('type')
            if type_ == 'list':
                for item in entry.get('items', []):
                    if isinstance(item, str):
                        text.append(f"- {clean_tag(item)}")
                    elif isinstance(item, dict):
                        name = item.get('name')
                        entry_val = item.get('entry', '')
                        if name:
                            text.append(f"- **{clean_tag(name)}**: {clean_tag(entry_val)}")
                        else:
                            text.append(f"- {clean_tag(entry_val)}")
            elif type_ == 'entries' or 'entries' in entry:
                sub_name = entry.get('name')
                if sub_name:
                    text.append(f"### {clean_tag(sub_name)}")
                text.append(parse_entries(entry.get('entries', [])))
            elif type_ == 'insetReadaloud':
                name = entry.get('name')
                if name:
                    text.append(f"> **{clean_tag(name)}**")
                text.append("> " + parse_entries(entry.get('entries', [])).replace('\n', '\n> '))
            elif 'entry' in entry:
                text.append(clean_tag(entry['entry']))
    return "\n\n".join(text)

def main():
    urls = load_urls()
    
    deities_json_path = os.path.join('deities', 'deities.json')
    if not os.path.exists(deities_json_path):
        print(f"Error: {deities_json_path} not found.")
        return

    with open(deities_json_path, 'r', encoding='utf-8') as f:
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
                'domains': set(),
                'provinces': set(),
                'symbols': set(),
                'entries': []
            }
        
        m = merged[name]
        if 'pantheon' in d: m['pantheons'].add(d['pantheon'])
        if 'alignment' in d: 
            m['alignments'].add("".join(d['alignment']))
        if 'title' in d: m['titles'].add(d['title'])
        if 'domains' in d: m['domains'].update(d['domains'])
        if 'province' in d: m['provinces'].add(d['province'])
        if 'symbol' in d: m['symbols'].add(d['symbol'])
        if 'entries' in d: m['entries'].extend(d['entries'])

    with open('deities/deities.md', 'w', encoding='utf-8') as f:
        f.write("# Deities\n\n")
        for name in sorted(merged.keys()):
            m = merged[name]
            deity_urls = urls.get(normalize_name(name), [])
            
            if len(deity_urls) == 1:
                f.write(f"## [{name}]({deity_urls[0][1]})\n\n")
            elif len(deity_urls) > 1:
                f.write(f"## {name}\n")
                links = [f"[{src}]({url})" for src, url in deity_urls]
                f.write(f"{' | '.join(links)}\n\n")
            else:
                f.write(f"## {name}\n\n")
            
            if m['pantheons']: f.write(f"- **Pantheon**: {', '.join(sorted(m['pantheons']))}\n")
            if m['alignments']: f.write(f"- **Alignment**: {', '.join(sorted(m['alignments']))}\n")
            if m['titles']: f.write(f"- **Title**: {', '.join(sorted(m['titles']))}\n")
            if m['domains']: f.write(f"- **Domains**: {', '.join(sorted(m['domains']))}\n")
            if m['provinces']: f.write(f"- **Province**: {', '.join(sorted(m['provinces']))}\n")
            if m['symbols']: f.write(f"- **Symbol**: {', '.join(sorted(m['symbols']))}\n")
            
            f.write("\n")
            desc = parse_entries(m['entries'])
            if desc:
                f.write(desc + "\n\n")
            f.write("---\n\n")
    
    print("Successfully created deities/deities.md")

if __name__ == "__main__":
    main()
