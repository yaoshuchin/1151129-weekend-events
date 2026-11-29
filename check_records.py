import json

with open('events.json', 'r', encoding='utf-8') as f:
    events = json.load(f)

targets = {
    '1全台': '全台',
    '2台中': '台中市',
    '3彰化': '彰化縣',
    '4南投': '南投縣',
    '5雲林': '雲林縣'
}

for sheet_name, city in targets.items():
    records = [e for e in events if e['city'] == city]
    print(f"{sheet_name} ({city}): {len(records)} records")
    for r in records:
        print(f"  - {r['title']} | {r['period']} | {r['status']}")
