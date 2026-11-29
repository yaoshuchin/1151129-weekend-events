import urllib.request
import re

urls = [
    'https://www.facebook.com/share/p/1HLvuHW9Xg/?mibextid=wwXIfr',
    'https://www.facebook.com/share/p/1KvQtux5SV/?mibextid=wwXIfr',
    'https://www.facebook.com/share/p/1F1dj39yxS/?mibextid=wwXIfr'
]

for url in urls:
    req = urllib.request.Request(url, headers={
        'User-Agent': 'facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)'
    })
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
            title = re.search(r'<title>(.*?)</title>', html, re.I)
            og_desc = re.search(r'<meta property="og:description" content="(.*?)"', html, re.I)
            og_title = re.search(r'<meta property="og:title" content="(.*?)"', html, re.I)
            print('URL:', url)
            print('Redirect:', resp.geturl())
            print('Title:', title.group(1) if title else '')
            print('OG Title:', og_title.group(1) if og_title else '')
            print('OG Desc:', og_desc.group(1)[:200] if og_desc else '')
            print('-'*40)
    except Exception as e:
        print('Error for', url, ':', e)
