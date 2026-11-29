import json

with open('scraped_urls.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

for i, item in enumerate(items, 1):
    t = item.get('og_title') or item.get('title') or '(No Title)'
    d = item.get('og_desc') or '(No Desc)'
    ru = item.get('real_url') or ''
    u = item.get('url') or ''
    print(f"=== [{i}] ===")
    print(f"URL: {u}")
    print(f"Title: {t}")
    print(f"Desc: {d}")
    print(f"RealURL: {ru}")
    print()
