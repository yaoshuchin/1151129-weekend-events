import re
import urllib.request
import html
import json
import time
from bs4 import BeautifulSoup

line_text = '''08:27 劉怡蘭 圖片
10:05 劉怡蘭 https://www.facebook.com/share/p/1HLvuHW9Xg/?mibextid=wwXIfr
10:06 劉怡蘭 https://www.facebook.com/share/p/1KvQtux5SV/?mibextid=wwXIfr
11:13 劉怡蘭 https://www.facebook.com/share/p/1F1dj39yxS/?mibextid=wwXIfr
11:14 劉怡蘭 https://www.facebook.com/share/p/1HJxmm6j8o/?mibextid=wwXIfr
11:16 劉怡蘭 https://www.facebook.com/share/p/1CnHEnjKPC/?mibextid=wwXIfr
13:10 劉怡蘭 https://www.facebook.com/share/p/1GAPEgBrAZ/?mibextid=wwXIfr
13:11 劉怡蘭 https://www.facebook.com/share/p/1B7qAA5dng/?mibextid=wwXIfr
2026.11.21 星期六
09:14 劉怡蘭 https://www.facebook.com/share/p/19mZxKkfQn/?mibextid=wwXIfr
12:41 劉怡蘭 【115年故事館讀書會-12月份講座報名】
11 月講座不到一週火速額滿，感謝大家的熱烈支持！🔥
12 月份，財團法人錦春堂文化基金會與南投縣文化資產學會再度推出精采企劃，聚焦「古蹟建築」與「廟宇彩繪」，邀請林銘聰、李奕興兩位講師來到南投故事館！
.
想知道霧峰林家華美建築背後的吉祥寓意？想認識鹿港彩繪宗師郭友梅與郭家班的傳奇技藝？
.
聽完這兩場講座，保證讓您未來逛古蹟、看廟宇不再只是走馬看花，而是能一眼看穿老匠師的精湛門道！
＿＿＿
✨ 【霧峰林家建築裝飾蘊含的故事】
▶️ 講師：林銘聰（霧峰林家後人、大屯社區大學講師）
▶️ 日期：12/4（五）10:00－12:00
▶️ 報名：https://forms.gle/RiKmgkenr4GQkaDR6
✨ 【鹿港的彩繪大師郭友梅及郭家班老師的介紹】
▶️ 講師：李奕興（鹿港文史工作室主持人）
▶️ 日期：12/11（五）10:00－12:00
▶️ 報名：https://forms.gle/u1b6dSn3maRYGfry7
＿＿＿
📍 地點：南投故事館（南投縣草屯鎮大成街153號）
⚠️ 注意事項：
講座採事先網路報名，恕不接受現場報名及現場候補。
各場次均為正取 25 名、備取 3 名，錄取通知將於活動前 2 日寄發。
13:06 劉怡蘭 劉怡蘭已新增野店小吃-Joyce珈至群組。
13:12 劉怡蘭 https://www.facebook.com/share/p/1FqhHyPhGM/?mibextid=wwXIfr
13:13 劉怡蘭 https://www.facebook.com/share/p/1GRigLjWkF/?mibextid=wwXIfr
15:06 劉怡蘭 https://www.facebook.com/share/p/1Ch44C3Fkp/?mibextid=wwXIfr
19:14 劉怡蘭 https://www.facebook.com/share/p/1EiBuwdKm5/?mibextid=wwXIfr
2026.11.22 星期日
00:08 劉怡蘭 https://www.facebook.com/share/1HeufkFyRq/?mibextid=wwXIfr
13:01 劉怡蘭 https://www.facebook.com/share/p/1bssoaGNPR/?mibextid=wwXIfr
13:04 劉怡蘭 https://www.facebook.com/share/p/1A4G8LnHtn/?mibextid=wwXIfr
13:29 劉怡蘭 https://www.facebook.com/share/r/1JdxMdaWf1/?mibextid=wwXIfr
19:39 劉怡蘭 https://www.facebook.com/share/p/1DVer5YsZz/?mibextid=wwXIfr
2026.11.23 星期一
09:07 劉怡蘭 圖片
09:48 劉怡蘭 https://www.facebook.com/share/p/1DLV91aStc/?mibextid=wwXIfr
15:29 劉怡蘭 https://www.facebook.com/share/p/1C8nrnYxzK/?mibextid=wwXIfr
17:25 劉怡蘭 https://www.facebook.com/share/1EmYCTUnyL/?mibextid=wwXIfr
17:25 劉怡蘭 https://www.facebook.com/share/p/1ataTTMHvD/?mibextid=wwXIfr
17:27 劉怡蘭 https://www.facebook.com/share/p/1WPncCfCtV/?mibextid=wwXIfr
18:39 劉怡蘭 線上教師研習：從家庭教育引導學生網路健康使用與教師身心自我照顧 (研習報名代碼5809313)
11月 24日 (星期二) · 上午9:00 - 下午12:00
大綱 
• Part 1網路成癮的危害與相關共病問題 
• Part 2網路成癮的預防及處遇(一級預防：家庭數位教養) 
• Part 3教師身心的自我照護
Google Meet 會議參加資訊
視訊通話連結：https://meet.google.com/xhx-tebg-huv   
教師簽到及回饋表單  https://forms.gle/aFEGjYUyP2sqEuLVA
18:40 劉怡蘭 圖片
2026.11.24 星期二
11:19 劉怡蘭 https://www.facebook.com/share/1A68vu2mmN/?mibextid=wwXIfr
13:23 劉怡蘭 https://www.facebook.com/share/p/1RpWbvfCum/?mibextid=wwXIfr
19:13 劉怡蘭 https://www.facebook.com/share/p/1FnUDLy1nc/?mibextid=wwXIfr
20:52 劉怡蘭 https://www.facebook.com/share/p/1A3Ee1m5xn/?mibextid=wwXIfr
2026.11.25 星期三
09:24 劉怡蘭 https://www.facebook.com/share/p/1934WeWAMp/?mibextid=wwXIfr
09:51 劉怡蘭 https://www.facebook.com/share/p/1cPpKzdBQL/?mibextid=wwXIfr
09:59 劉怡蘭 https://www.facebook.com/share/p/1CpuErcF6w/?mibextid=wwXIfr
11:02 劉怡蘭 https://docs.google.com/forms/d/e/1FAIpQLSez19rR6gJONiPfmjTdt6kElA3kpPumi-R4Jz6t9s8JMDz88A/viewform?
11:03 劉怡蘭 https://www.facebook.com/share/1aCBzipZUq/?mibextid=wwXIfr
14:14 劉怡蘭 https://www.facebook.com/share/p/1CRtNngEip/?mibextid=wwXIfr
14:16 劉怡蘭 https://www.facebook.com/share/p/1GjUr3r7eB/?mibextid=wwXIfr
14:17 劉怡蘭 要去的約我
15:20 劉怡蘭 https://www.facebook.com/share/p/1KDYtefm9e/?mibextid=wwXIfr
15:21 劉怡蘭 https://www.facebook.com/share/p/1ancBVUQ1e/?mibextid=wwXIfr
15:21 劉怡蘭 要看落雨松的約一下喔
2026.11.26 星期四
07:58 劉怡蘭 https://www.facebook.com/share/p/1QhxiZGaD2/?mibextid=wwXIfr
10:46 劉怡蘭 https://www.facebook.com/share/p/18op5yT9Uw/?mibextid=wwXIfr
13:54 劉怡蘭 https://www.facebook.com/share/p/1A92Yk5Khu/?mibextid=wwXIfr
15:11 劉怡蘭 圖片
20:36 劉怡蘭 🧏♂️ 找病因+認證功法善種子.老師親自領航💓(免費。)☔️下雨活動停止☔️

🐒日期：11/27日(五)
☀️時間：9:00～10:00
地點：南投中興新村.中興會堂(如圖。)

🐒日期：11/28日(六)
☀️時間：9:00~10:00
地點：台中文心森林公園溜冰練習場旁(如圖。)

⭕️老師帶大家.找出不健康的原因、

🧏♂️《老師親自認證.一萬個功法善種子.一起翻轉全球人類的健康🏋》
⭕️有鑑於太多的夥伴們.超慢跑姿勢的錯誤與健康觀念的不正確、所以老師決定親自"鑑定+認證+培訓 .一萬個功法善種子、大家一起健康善行天下、yes。

🏋合格者.可以加老師的Line +上免費功法善種子課程、增加健康能量一起善行天下yes

🌞不用報名、請自行前往、注意行車安全。
20:36 劉怡蘭 圖片
20:41 劉怡蘭 https://www.facebook.com/share/p/1DZRUtrafh/?mibextid=wwXIfr
21:12 劉怡蘭 https://www.facebook.com/share/p/19Csd7vTe4/?mibextid=wwXIfr
2026.11.27 星期五
07:53 劉怡蘭 https://www.facebook.com/share/p/1De6QFtHvv/?mibextid=wwXIfr
07:55 劉怡蘭 https://www.facebook.com/share/p/1MrsG4N9PS/?mibextid=wwXIfr
11:20 劉怡蘭 【活動分享】
在學校、家裡或社區，有沒有什麼事，是你希望大人多聽青少年的想法？

前兩天，我們會透過「公民咖啡館」，和其他青少年一起聊聊生活中遇到的問題，選出大家想深入討論的議題。第三天，我們會把討論整理成兒童報告，寫下你們想讓大人知道的事，以及希望有哪些改變。


►活動對象：12-18歲青少年
►活動時間：115年12月5日(六)、12月6日(日)、12月12日(六) 10:00-17:00
►活動地點：台中市大里區中興路二段323號2樓
►費用：全程免費

   1.提供免費午餐與美味點心
   2.完成結訓可取得結訓證明與時數
   3.三天全程參與，送300元禮券！

►主辦單位：衛生福利部社會及家庭署
►主辦單位：社團法人台灣少年權益與福利促進聯盟
►協辦單位：社團法人台灣基督教好牧人全人關顧協會

►主辦單位保有隨時修改及終止本活動之權利，如有任何變更內容將公佈於本粉絲專頁並另行通知。
11:20 劉怡蘭 @All 歡迎家中或是親友符合活動對象之青少年報名參加~

https://docs.google.com/forms/d/e/1FAIpQLSfCUOdAf9iupxer9yX7bKm0G9dyj6g_JSiCBsIpY2905doncQ/viewform?usp=header
11:26 劉怡蘭 https://www.facebook.com/share/p/1bgDhiXeAv/?mibextid=wwXIfr
11:31 劉怡蘭 https://www.facebook.com/share/p/1A9rLkaHFx/?mibextid=wwXIfr
11:32 劉怡蘭 https://www.facebook.com/share/p/1AHw1CyNWj/?mibextid=wwXIfr
12:51 劉怡蘭 https://www.facebook.com/share/p/1FBYtuTMH7/?mibextid=wwXIfr
13:26 劉怡蘭 【活動分享｜全齡桌遊・不插電益智遊戲】
放下手機，來場面對面的桌遊時光吧！
透過不同的桌遊，一起動腦解題、策略推理，享受合作與交流的樂趣。無論是親子、朋友，或是喜歡桌遊的成人，都歡迎報名參加！
 活動日期｜共6堂（2月、5月停課）
115年12/5、116年1/2、3/6、4/3、6/5、7/3
時間｜每月第一個週六 14:00－15:40
地點｜國資圖黎明分館 B1教室
指導老師｜黃傑源
參加對象｜8歲以上，限額20名
教材費｜900元／人（6堂合計）
 線上報名
https://forms.gle/UmL8wQQwkyD3j9W68
名額有限，有興趣的朋友歡迎報名！詳細資訊請參閱活動海報，相關問題可洽活動辦理單位。


13:31 劉怡蘭 https://www.facebook.com/share/p/1HCf9qoYoh/?mibextid=wwXIfr
17:21 劉怡蘭 https://www.facebook.com/share/p/14zYJMbUZq8/?mibextid=wwXIfr
22:52 劉怡蘭 https://www.facebook.com/share/r/1F8BMPfPW8/?mibextid=wwXIfr
2026.11.28 星期六
08:48 劉怡蘭 https://www.facebook.com/share/p/151ppUCCDoa/?mibextid=wwXIfr
15:28 劉怡蘭 https://www.facebook.com/share/v/1k4ymtmTvX/?mibextid=wwXIfr
15:29 劉怡蘭 週一至週四下午四點後免費入園，想去走走再約一下
19:53 劉怡蘭 劉怡蘭已設定公告
2026.11.29 星期日
20:51 劉怡蘭 https://www.facebook.com/share/p/1FnVWg691e/?mibextid=wwXIfr'''

# 找出所有 URL
url_pattern = re.compile(r'https?://[^\s]+')
urls = []
for match in url_pattern.finditer(line_text):
    u = match.group(0).rstrip('。，；,;')
    if u not in urls:
        urls.append(u)

print(f"Total extracted URLs: {len(urls)}")

results = []

for idx, u in enumerate(urls, 1):
    print(f"[{idx}/{len(urls)}] Fetching: {u}")
    item = {
        'url': u,
        'title': '',
        'og_title': '',
        'og_desc': '',
        'real_url': u,
        'status': 'ok'
    }
    
    headers = {
        'User-Agent': 'facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)'
    }
    try:
        req = urllib.request.Request(u, headers=headers)
        with urllib.request.urlopen(req, timeout=12) as resp:
            item['real_url'] = resp.geturl()
            content = resp.read().decode('utf-8', errors='ignore')
            
            # Title
            t_match = re.search(r'<title>(.*?)</title>', content, re.I | re.S)
            if t_match:
                item['title'] = html.unescape(t_match.group(1).strip())
                
            # OG title
            og_t = re.search(r'<meta\s+property=["\']og:title["\']\s+content=["\'](.*?)["\']', content, re.I | re.S)
            if not og_t:
                og_t = re.search(r'<meta\s+content=["\'](.*?)["\']\s+property=["\']og:title["\']', content, re.I | re.S)
            if og_t:
                item['og_title'] = html.unescape(og_t.group(1).strip())
                
            # OG desc
            og_d = re.search(r'<meta\s+property=["\']og:description["\']\s+content=["\'](.*?)["\']', content, re.I | re.S)
            if not og_d:
                og_d = re.search(r'<meta\s+content=["\'](.*?)["\']\s+property=["\']og:description["\']', content, re.I | re.S)
            if not og_d:
                og_d = re.search(r'<meta\s+name=["\']description["\']\s+content=["\'](.*?)["\']', content, re.I | re.S)
            if og_d:
                item['og_desc'] = html.unescape(og_d.group(1).strip())

    except Exception as e:
        item['status'] = f"error: {str(e)}"
        print(f"  Error: {e}")
        
    results.append(item)
    time.sleep(0.5)

with open('scraped_urls.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print("Scraping completed! Results saved to scraped_urls.json")
