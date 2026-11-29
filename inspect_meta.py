import urllib.request
import html
from bs4 import BeautifulSoup

url = 'https://www.facebook.com/share/p/1KvQtux5SV/?mibextid=wwXIfr'
req = urllib.request.Request(url, headers={
    'User-Agent': 'facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)'
})
with urllib.request.urlopen(req, timeout=10) as resp:
    page_html = resp.read().decode('utf-8', errors='ignore')

soup = BeautifulSoup(page_html, 'html.parser')
for m in soup.find_all('meta'):
    p = m.get('property') or m.get('name')
    c = m.get('content')
    if p and c:
        print(f"{p}: {c[:150]}")
