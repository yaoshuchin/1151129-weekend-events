import json

with open('events.json', 'r', encoding='utf-8') as f:
    events = json.load(f)

max_id = max((e.get('id', 0) for e in events), default=0)
existing_titles = {e['title'] for e in events}
existing_links = {e['link'] for e in events if e.get('link')}

pinje_new = [
    # 2台中
    {
        'city': '台中市',
        'raw_city': '台中',
        'region': '中部',
        'title': '紫卡大世界2026AI世界模型落地節',
        'period': '12/25~2027/1/3',
        'content': '文化部文化資產園區舉辦之「紫卡大世界2026AI世界模型落地節」特展活動。',
        'note': '',
        'tags': ['藝文特展', '跨年/2027'],
        'status': '跨年/2027',
        'status_color': 'purple',
        'link': 'https://www.boch.gov.tw/home/zh-tw/activity/156147',
        'source': 'Pinje部落格 (12/01更新)'
    },
    {
        'city': '台中市',
        'raw_city': '台中',
        'region': '中部',
        'title': '2026耶誕節星動耶誕',
        'period': '即日起~2027/1/4',
        'content': '台中新光三越耶誕節主題活動「2026耶誕節星動耶誕」。',
        'note': '*聖誕節',
        'tags': ['耶誕跨年'],
        'status': '跨年/2027',
        'status_color': 'purple',
        'link': 'https://www.skm.com.tw/page/201/2026xmasstar?page_crumb=New',
        'source': 'Pinje部落格 (12/01更新)'
    },
    {
        'city': '台中市',
        'raw_city': '台中',
        'region': '中部',
        'title': '維尼睡衣派對(僅DM訊息)',
        'period': '12/11~2027/1/4',
        'content': '台中新光三越9F舉辦「維尼睡衣派對」快閃主題活動（僅DM訊息）。',
        'note': '*僅DM訊息',
        'tags': ['快閃限定', '耶誕跨年'],
        'status': '跨年/2027',
        'status_color': 'purple',
        'link': 'https://img.skmbuy.com.tw/App_Images/727/WSDMUpload/2026/1118/ae4a72af-6786-4451-9b46-a312c61ec1fd.pdf',
        'source': 'Pinje部落格 (12/01更新)'
    },
    # 3彰化
    {
        'city': '彰化縣',
        'raw_city': '彰化',
        'region': '中部',
        'title': '台塑生醫健康悠活館',
        'period': '12/1~12/27',
        'content': '拍照打卡送聖誕帽（彰化台塑生醫健康悠活館聖誕活動）。',
        'note': '*聖誕節',
        'tags': ['耶誕跨年', '好康優惠'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/FormosaYOHO/posts/pfbid02rcUSMkgxdjvtdB4EJi9C2xpfAcQLU2hYR1Y23NjxrCybHZmE5o5Ev5RVbGxvtbrul?locale=zh_TW',
        'source': 'Pinje部落格 (12/01更新)'
    },
    {
        'city': '彰化縣',
        'raw_city': '彰化',
        'region': '中部',
        'title': '2026彰化歲末演唱會',
        'period': '12/19',
        'content': '地點：鹿港體育場（彰化縣政府舉辦 2026彰化歲末演唱會）。',
        'note': '',
        'tags': ['推薦活動', '耶誕跨年'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.chcg.gov.tw/ch2/active.aspx?bull_id=441371',
        'source': 'Pinje部落格 (12/01更新)'
    },
    {
        'city': '彰化縣',
        'raw_city': '彰化',
        'region': '中部',
        'title': '2027彰化月影燈季-miffy的雲朵旅行',
        'period': '12/12~2027/2/28',
        'content': '地點：八卦山大佛風景區（2027彰化月影燈季 miffy的雲朵旅行主題燈區）。',
        'note': '',
        'tags': ['耶誕跨年', '親子IP'],
        'status': '跨年/2027',
        'status_color': 'purple',
        'link': 'https://2027moonlight.chcg.gov.tw/',
        'source': 'Pinje部落格 (12/01更新)'
    },
    # 5雲林
    {
        'city': '雲林縣',
        'raw_city': '雲林',
        'region': '中部',
        'title': '2026雲林Holy High聖誕月',
        'period': '11/14~2027/1/3',
        'content': '詳網頁（2026雲林Holy High聖誕月系列活動）。',
        'note': '*聖誕節',
        'tags': ['耶誕跨年'],
        'status': '跨年/2027',
        'status_color': 'purple',
        'link': 'https://labor.yunlin.gov.tw/News_Content.aspx?n=626&s=613373',
        'source': 'Pinje部落格 (12/01更新)'
    }
]

added = 0
for item in pinje_new:
    if item['title'] not in existing_titles and item['link'] not in existing_links:
        max_id += 1
        item['id'] = max_id
        events.append(item)
        existing_titles.add(item['title'])
        existing_links.add(item['link'])
        added += 1
        print(f"Added: [{item['city']}] {item['title']}")

with open('events.json', 'w', encoding='utf-8') as f:
    json.dump(events, f, ensure_ascii=False, indent=2)

print(f"Total added from Pinje 12/01 update: {added}, Total events: {len(events)}")
