import json

with open('scraped_urls.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

print(f"Total items: {len(items)}")
for i, item in enumerate(items, 1):
    t = item.get('og_title') or item.get('title') or ''
    d = item.get('og_desc') or ''
    u = item.get('url')
    ru = item.get('real_url')
    print(f"[{i}] Title: {t[:40]}")
    if d:
        print(f"    Desc: {d[:80]}")
    else:
        print(f"    RealURL: {ru}")
