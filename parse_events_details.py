import json
import re

with open('scraped_urls.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

# Let's inspect each item and extract event information
events_parsed = []

for idx, it in enumerate(items, 1):
    t = it.get('og_title') or it.get('title') or ''
    d = it.get('og_desc') or ''
    u = it.get('url') or ''
    
    # Filter out obvious non-events
    if any(k in t or k in d for k in ['已贈送', '已贈出', '自取', '徵才', '二手成長椅', '奶瓶殺菌', '送\n有人要玩具嗎']):
        continue
    if '人才招募' in d or '徵才公告' in d:
        continue
        
    print(f"[{idx}] {t}")
    print(f"    URL: {u}")
    print(f"    Desc: {d[:300]}")
    print("="*60)
