import json
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# 讀取完整活動資料集
with open('events.json', 'r', encoding='utf-8') as f:
    events = json.load(f)

# 定義目標分頁
sheet_configs = [
    {
        'sheet_name': '1全台',
        'city_key': '全台',
        'title': '【1全台】115年12月1日後活動與全台優惠彙整',
        'header_fill': '1E3A8A', # Deep Navy Blue
        'accent_fill': 'DBEAFE', # Light Blue
    },
    {
        'sheet_name': '2台中',
        'city_key': '台中市',
        'title': '【2台中】115年12月1日後活動與台中展覽樂園彙整',
        'header_fill': '065F46', # Deep Emerald
        'accent_fill': 'D1FAE5', # Light Emerald
    },
    {
        'sheet_name': '3彰化',
        'city_key': '彰化縣',
        'title': '【3彰化】115年12月1日後活動與彰化特色快閃彙整',
        'header_fill': '9A3412', # Deep Rust/Orange
        'accent_fill': 'FFEDD5', # Light Orange
    },
    {
        'sheet_name': '4南投',
        'city_key': '南投縣',
        'title': '【4南投】115年12月1日後活動與南投集章特展彙整',
        'header_fill': '581C87', # Deep Purple
        'accent_fill': 'F3E8FF', # Light Purple
    },
    {
        'sheet_name': '5雲林',
        'city_key': '雲林縣',
        'title': '【5雲林】115年12月1日後活動與雲林樂園特展彙整',
        'header_fill': '115E59', # Deep Teal
        'accent_fill': 'CCFBF1', # Light Teal
    }
]

wb = openpyxl.Workbook()
# 移除預設工作表
default_sheet = wb.active

thin_border = Border(
    left=Side(style='thin', color='CBD5E1'),
    right=Side(style='thin', color='CBD5E1'),
    top=Side(style='thin', color='CBD5E1'),
    bottom=Side(style='thin', color='CBD5E1')
)

font_header = Font(name='微軟正黑體', size=11, bold=True, color='FFFFFF')
font_body = Font(name='微軟正黑體', size=10, color='1E293B')
font_body_bold = Font(name='微軟正黑體', size=10, bold=True, color='0F172A')
font_link = Font(name='微軟正黑體', size=10, color='2563EB', underline='single')

# 狀態判定函式
def get_dec_status(period, status_orig):
    if '2027' in period:
        return '🎆 跨年檔期 (至2027年)', True
    elif '12/' in period:
        return '🌟 12/1後持續進行', True
    elif '未定' in period or '常態' in status_orig:
        return '📌 常態展演 (12月適用)', True
    elif '11/30' in period or '11/29' in period:
        return '⏳ 11月底截止倒數', False
    else:
        return '🌟 12/1後持續進行', True

headers = [
    '項次',
    '縣市',
    '地點及活動名稱',
    '活動期間',
    '115年12/1後時態',
    '活動內容與優惠特色',
    '備註說明',
    '分類標籤',
    '官方情報連結'
]

fill_active = PatternFill(start_color='F0FDF4', end_color='F0FDF4', fill_type='solid') # 淺綠，代表12/1後仍有效
fill_ending = PatternFill(start_color='FFF1F2', end_color='FFF1F2', fill_type='solid') # 淺粉紅，代表11月底即將結束

for cfg in sheet_configs:
    ws = wb.create_sheet(title=cfg['sheet_name'])
    
    # 篩選屬於該縣市的活動
    city_records = [e for e in events if e['city'] == cfg['city_key']]
    
    # 計算時態並排序：12/1後持續進行者排在前，11月底倒數者排在後
    processed_records = []
    for r in city_records:
        dec_status, is_active_dec = get_dec_status(r['period'], r['status'])
        processed_records.append({
            'raw': r,
            'dec_status': dec_status,
            'is_active_dec': is_active_dec
        })
    
    # 排序：is_active_dec (True 優先), 再依原 id
    processed_records.sort(key=lambda x: (not x['is_active_dec'], x['raw']['id']))
    
    # 寫入標題列 (Row 1)
    ws.row_dimensions[1].height = 28
    for col_idx, header_text in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_idx, value=header_text)
        cell.font = font_header
        cell.fill = PatternFill(start_color=cfg['header_fill'], end_color=cfg['header_fill'], fill_type='solid')
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        cell.border = thin_border
    
    # 寫入資料列 (Row 2 起)
    for row_idx, item in enumerate(processed_records, 2):
        ws.row_dimensions[row_idx].height = 24
        r = item['raw']
        is_active = item['is_active_dec']
        current_fill = fill_active if is_active else fill_ending
        
        # 1. 項次
        c1 = ws.cell(row=row_idx, column=1, value=row_idx - 1)
        c1.alignment = Alignment(horizontal='center', vertical='center')
        
        # 2. 縣市
        c2 = ws.cell(row=row_idx, column=2, value=r['city'])
        c2.alignment = Alignment(horizontal='center', vertical='center')
        
        # 3. 地點及活動名稱
        c3 = ws.cell(row=row_idx, column=3, value=r['title'])
        c3.alignment = Alignment(horizontal='left', vertical='center')
        c3.font = font_body_bold
        
        # 4. 活動期間
        c4 = ws.cell(row=row_idx, column=4, value=r['period'])
        c4.alignment = Alignment(horizontal='center', vertical='center')
        
        # 5. 115年12/1後時態
        c5 = ws.cell(row=row_idx, column=5, value=item['dec_status'])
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
            c9.font = font_link
        else:
            c9.value = '現場活動/無網址'
            c9.font = Font(name='微軟正黑體', size=10, color='94A3B8')
        c9.alignment = Alignment(horizontal='center', vertical='center')

        # 套用字體、邊框與行底色
        for c in [c1, c2, c3, c4, c5, c6, c7, c8]:
            if c != c3:
                c.font = font_body
            c.border = thin_border
            c.fill = current_fill
        c9.border = thin_border
        c9.fill = current_fill
    
    # 凍結首行
    ws.freeze_panes = 'A2'
    
    # 啟用自動篩選器
    ws.auto_filter.ref = ws.dimensions
    
    # 設定最佳欄寬
    col_widths = {
        1: 8,   # 項次
        2: 12,  # 縣市
        3: 32,  # 地點及活動名稱
        4: 20,  # 活動期間
        5: 22,  # 12/1後時態
        6: 45,  # 活動內容
        7: 24,  # 備註
        8: 18,  # 分類標籤
        9: 18   # 官方情報連結
    }
    for col_idx, width in col_widths.items():
        ws.column_dimensions[get_column_letter(col_idx)].width = width

# 移除預設工作表
wb.remove(default_sheet)

excel_path_full = '2026全台及中部週末活動彙整_1151201起.xlsx'
excel_path_short = '週末活動彙整_1151201起.xlsx'

wb.save(excel_path_full)
wb.save(excel_path_short)

print(f"Excel files successfully generated:\n1. {excel_path_full}\n2. {excel_path_short}")
