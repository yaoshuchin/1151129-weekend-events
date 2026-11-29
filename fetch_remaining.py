import urllib.request
import re
from bs4 import BeautifulSoup

urls = [
    ('12', 'https://www.facebook.com/share/p/1GRigLjWkF/?mibextid=wwXIfr'),
    ('14', 'https://www.facebook.com/share/p/1EiBuwdKm5/?mibextid=wwXIfr'),
    ('22', 'https://www.facebook.com/share/1EmYCTUnyL/?mibextid=wwXIfr'),
    ('24', 'https://www.facebook.com/share/p/1WPncCfCtV/?mibextid=wwXIfr'),
    ('42', 'https://www.facebook.com/share/p/1A92Yk5Khu/?mibextid=wwXIfr'),
    ('43', 'https://www.facebook.com/share/p/1DZRUtrafh/?mibextid=wwXIfr'),
    ('50', 'https://www.facebook.com/share/p/1AHw1CyNWj/?mibextid=wwXIfr'),
    ('53', 'https://www.facebook.com/share/p/1HCf9qoYoh/?mibextid=wwXIfr'),
    ('55', 'https://www.facebook.com/share/r/1F8BMPfPW8/?mibextid=wwXIfr'),
    ('57', 'https://www.facebook.com/share/v/1k4ymtmTvX/?mibextid=wwXIfr')
]

for idx, u in urls:
    req = urllib.request.Request(u, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    })
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            html_text = resp.read().decode('utf-8', errors='ignore')
            soup = BeautifulSoup(html_text, 'html.parser')
            title = soup.title.string if soup.title else ''
            # check meta
            meta_desc = ''
            for m in soup.find_all('meta'):
                if m.get('name') in ['description', 'twitter:description'] or m.get('property') in ['og:description', 'twitter:description']:
                    meta_desc = m.get('content') or meta_desc
            print(f"[{idx}] {title[:40]} | Meta: {meta_desc[:100]}")
    except Exception as e:
        print(f"[{idx}] Error: {e}")
