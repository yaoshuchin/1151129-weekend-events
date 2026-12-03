import json
import re
import os
import shutil
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# 1. 載入原始資料
with open('events.json', 'r', encoding='utf-8') as f:
    events = json.load(f)

# 修正部分特定紀錄
for e in events:
    if '淬1916' in e['title']:
        e['period'] = '8/21~2027/1/21'

def parse_dates_fixed(period):
    p = period.strip()
    
    if '延期' in p:
        return '2026-12-17', '2099-12-31', False
    if '2個月' in p and '9/24' in p:
        return '2026-09-24', '2026-11-24', True

    # 抽取模式: (?<!\d)(年份)? 月 / 日 (確保不會把 115/12 誤判為 15/12)
    matches = re.findall(r'(?<!\d)(?:(2026|2027|115|116)[/\.年])?(\d{1,2})[/\.月](\d{1,2})(?!\d)', p)
    
    parsed = []
    current_year = 2026
    
    for y_str, m_str, d_str in matches:
        m = int(m_str)
        d = int(d_str)
        if not (1 <= m <= 12 and 1 <= d <= 31):
            continue
        if y_str in ['2027', '116']:
            current_year = 2027
        elif y_str in ['2026', '115']:
            current_year = 2026
        elif '2027' in p or '116' in p:
            if current_year == 2027 or m <= 8:
                current_year = 2027
        else:
            current_year = 2026
            
        parsed.append(f"{current_year:04d}-{m:02d}-{d:02d}")
        
    p_no_today = p.replace('即日起', '')
    if parsed:
        start_d = parsed[0]
        end_d = parsed[-1]
        if len(parsed) == 1 and ('至' in p_no_today or '截止' in p_no_today or '~' in p):
            start_d = '2026-11-01'
            end_d = parsed[0]
        elif len(parsed) == 1 and ('起' in p_no_today or '常態' in p):
            end_d = '2099-12-31'
    else:
        if any(k in p for k in ['常態', '未定', '每週']):
            start_d = '2026-11-01'
            end_d = '2099-12-31'
        elif '2027' in p or '116' in p:
            start_d = '2027-01-01'
            end_d = '2027-02-28'
        else:
            start_d = '2026-12-01'
            end_d = '2026-12-31'
            
    # 判斷是否過期：基準日 2026-12-04，早於今日結束者皆算已過期/截止
    is_expired = (end_d < '2026-12-04')
    
    return start_d, end_d, is_expired

# 更新所有事件的日期欄位與過期標記
for e in events:
    s, end, exp = parse_dates_fixed(e['period'])
    e['start_date'] = s
    e['end_date'] = end
    e['is_expired'] = exp
    
    # 狀態文字計算
    if exp:
        e['dec_status'] = '⌛ 已過期/截止'
    elif '2027' in end or '2027' in e['period']:
        e['dec_status'] = '🎆 跨年檔期 (至2027年)'
    elif end == '2099-12-31' or any(k in e['period'] for k in ['常態', '未定', '每週']):
        e['dec_status'] = '📌 常態展演 (12月適用)'
    else:
        e['dec_status'] = '🌟 12/1後持續進行'

# 2. 定義 Excel 樣式與工作表設定
sheet_configs = [
    {
        'sheet_name': '1全台',
        'city_key': '全台',
        'title': '【1全台】115年12月1日後活動與全台優惠彙整',
        'header_fill': '1E3A8A', # Deep Navy Blue
    },
    {
        'sheet_name': '2台中',
        'city_key': '台中市',
        'title': '【2台中】115年12月1日後活動與台中展覽樂園彙整',
        'header_fill': '065F46', # Deep Emerald
    },
    {
        'sheet_name': '3彰化',
        'city_key': '彰化縣',
        'title': '【3彰化】115年12月1日後活動與彰化特色快閃彙整',
        'header_fill': '9A3412', # Deep Rust/Orange
    },
    {
        'sheet_name': '4南投',
        'city_key': '南投縣',
        'title': '【4南投】115年12月1日後活動與南投集章特展彙整',
        'header_fill': '581C87', # Deep Purple
    },
    {
        'sheet_name': '5雲林',
        'city_key': '雲林縣',
        'title': '【5雲林】115年12月1日後活動與雲林樂園特展彙整',
        'header_fill': '115E59', # Deep Teal
    }
]

wb = openpyxl.Workbook()
default_sheet = wb.active

thin_border = Border(
    left=Side(style='thin', color='CBD5E1'),
    right=Side(style='thin', color='CBD5E1'),
    top=Side(style='thin', color='CBD5E1'),
    bottom=Side(style='thin', color='CBD5E1')
)

font_header = Font(name='微軟正黑體', size=11, bold=True, color='FFFFFF')

# 有效活動樣式 (正常/白底微綠)
font_active_body = Font(name='微軟正黑體', size=10, color='1E293B')
font_active_title = Font(name='微軟正黑體', size=10, bold=True, color='0F172A')
font_active_link = Font(name='微軟正黑體', size=10, color='2563EB', underline='single')
fill_active = PatternFill(start_color='FFFFFF', end_color='FFFFFF', fill_type='solid')

# 過期活動樣式 (灰色字體 + 灰色淺底)
font_expired_body = Font(name='微軟正黑體', size=10, color='64748B')
font_expired_title = Font(name='微軟正黑體', size=10, bold=True, color='64748B')
font_expired_link = Font(name='微軟正黑體', size=10, color='94A3B8', underline='single')
fill_expired = PatternFill(start_color='F1F5F9', end_color='F1F5F9', fill_type='solid') # 質感冷灰底

headers = [
    '項次',
    '縣市',
    '地點及活動名稱',
    '活動期間',
    '活動狀態 (依活動日期)',
    '活動內容與優惠特色',
    '備註說明',
    '分類標籤',
    '官方情報連結'
]

col_widths = {
    1: 8,   # 項次
    2: 12,  # 縣市
    3: 34,  # 地點及活動名稱
    4: 22,  # 活動期間
    5: 24,  # 活動狀態
    6: 45,  # 活動內容
    7: 24,  # 備註
    8: 18,  # 分類標籤
    9: 18   # 官方情報連結
}

for cfg in sheet_configs:
    ws = wb.create_sheet(title=cfg['sheet_name'])
    
    # 篩選屬於該縣市的活動
    city_records = [e for e in events if e['city'] == cfg['city_key']]
    
    # 嚴格依先後順序排列：以 end_date 為主要結束時限，start_date 為次要起始點
    # 讓過期活動 (11/21 -> 11/30) 依時序排在前方灰色區塊，12月與2027活動依時序接續展開
    city_records.sort(key=lambda x: (x['end_date'], x['start_date']))
    
    # 寫入標題列 (Row 1)
    ws.row_dimensions[1].height = 28
    for col_idx, header_text in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_idx, value=header_text)
        cell.font = font_header
        cell.fill = PatternFill(start_color=cfg['header_fill'], end_color=cfg['header_fill'], fill_type='solid')
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        cell.border = thin_border
        
    # 寫入資料列 (Row 2 起)
    for row_idx, r in enumerate(city_records, 2):
        ws.row_dimensions[row_idx].height = 24
        is_exp = r['is_expired']
        
        # 決定套用顏色
        current_fill = fill_expired if is_exp else fill_active
        f_body = font_expired_body if is_exp else font_active_body
        f_title = font_expired_title if is_exp else font_active_title
        f_link = font_expired_link if is_exp else font_active_link
        
        # 1. 項次
        c1 = ws.cell(row=row_idx, column=1, value=row_idx - 1)
        c1.alignment = Alignment(horizontal='center', vertical='center')
        
        # 2. 縣市
        c2 = ws.cell(row=row_idx, column=2, value=r['city'])
        c2.alignment = Alignment(horizontal='center', vertical='center')
        
        # 3. 地點及活動名稱
        c3 = ws.cell(row=row_idx, column=3, value=r['title'])
        c3.alignment = Alignment(horizontal='left', vertical='center')
        c3.font = f_title
        
        # 4. 活動期間
        c4 = ws.cell(row=row_idx, column=4, value=r['period'])
        c4.alignment = Alignment(horizontal='center', vertical='center')
        
        # 5. 活動狀態
        c5 = ws.cell(row=row_idx, column=5, value=r['dec_status'])
        c5.alignment = Alignment(horizontal='center', vertical='center')
        
        # 6. 活動內容與優惠特色
        c6 = ws.cell(row=row_idx, column=6, value=r['content'])
        c6.alignment = Alignment(horizontal='left', vertical='center', wrap_text=True)
        
        # 7. 備註說明
        c7 = ws.cell(row=row_idx, column=7, value=r['note'])
        c7.alignment = Alignment(horizontal='left', vertical='center', wrap_text=True)
        
        # 8. 分類標籤
        c8 = ws.cell(row=row_idx, column=8, value='、'.join(r['tags']))
        c8.alignment = Alignment(horizontal='center', vertical='center')
        
        # 9. 官方情報連結
        c9 = ws.cell(row=row_idx, column=9)
        if r['link']:
            c9.value = '點此前往情報 ↗'
            c9.hyperlink = r['link']
            c9.font = f_link
        else:
            c9.value = '現場活動/無網址'
            c9.font = Font(name='微軟正黑體', size=10, color='94A3B8')
        c9.alignment = Alignment(horizontal='center', vertical='center')
        
        for c in [c1, c2, c3, c4, c5, c6, c7, c8]:
            if c != c3:
                c.font = f_body
            c.border = thin_border
            c.fill = current_fill
        c9.border = thin_border
        c9.fill = current_fill
        
    ws.freeze_panes = 'A2'
    ws.auto_filter.ref = ws.dimensions
    
    for col_idx, width in col_widths.items():
        ws.column_dimensions[get_column_letter(col_idx)].width = width

wb.remove(default_sheet)

# 儲存 Excel 到專案工作區目錄 (C:\antigravity\1151129週末活動蒐集)
workspace_dir = r'C:\antigravity\1151129週末活動蒐集'
wb_paths = [
    os.path.join(workspace_dir, '週末活動彙整_1151201起.xlsx'),
    os.path.join(workspace_dir, '2026全台及中部週末活動彙整_1151201起.xlsx')
]

for p in wb_paths:
    wb.save(p)
    print(f"Saved: {p}")

# 同步寫回 events.json 與 events.csv
events_sorted = sorted(events, key=lambda x: (x['end_date'], x['start_date']))
with open('events.json', 'w', encoding='utf-8') as f:
    json.dump(events_sorted, f, ensure_ascii=False, indent=2)

import csv
with open('events.csv', 'w', encoding='utf-8-sig', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['項次', '縣市', '地點及活動名稱', '活動期間', '開始日期', '結束日期', '是否過期', '時態狀態', '活動內容與優惠特色', '備註說明', '分類標籤', '情報連結'])
    for idx, r in enumerate(events_sorted, 1):
        writer.writerow([
            idx,
            r['city'],
            r['title'],
            r['period'],
            r['start_date'],
            r['end_date'],
            '是(過期)' if r['is_expired'] else '否(有效)',
            r['dec_status'],
            r['content'],
            r['note'],
            '、'.join(r['tags']),
            r['link']
        ])

print("All Excel workbooks, JSON, and CSV updated successfully!")

# 自動同步更新至 Google 雲端硬碟 (資料夾 ID: 1OE6h_yZXb3Ddb2lBQ-Du1q3K7vvQRIU8)
import subprocess

file_sync_map = {
    '1tJe2lVdYvfls4OrqSCsAumC6zGrDvQ35': os.path.join(workspace_dir, '週末活動彙整_1151201起.xlsx'),
    '15YO4KMJaHuR970utkyn1m-ay6zr4idgy': os.path.join(workspace_dir, '2026全台及中部週末活動彙整_1151201起.xlsx')
}

for file_id, local_file in file_sync_map.items():
    try:
        res = subprocess.run(f'gdrive mutate update {file_id} "{local_file}"', shell=True, capture_output=True, text=True, check=True)
        print(f"Auto-synced to Google Drive: {os.path.basename(local_file)} -> {res.stdout.strip()}")
    except Exception as ex:
        print(f"Sync warning for {local_file}: {ex}")
