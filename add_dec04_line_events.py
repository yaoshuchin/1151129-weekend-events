import json

with open('events.json', 'r', encoding='utf-8') as f:
    events = json.load(f)

max_id = max((e.get('id', 0) for e in events), default=0)

# 1. 更新現有活動（欣美 SingBee 落羽松秘境延期公告）
for e in events:
    if '欣美 SingBee 落羽松秘境' in e.get('title', ''):
        e['period'] = '原訂115/12/17~12/31 (官方公告因氣候延期開放)'
        e['note'] = '*延期開放公告*落羽松尚未轉紅*平日16:00後免費入園'
        e['link'] = 'https://www.facebook.com/share/p/1EM5vaa6BN/?mibextid=wwXIfr'
        e['source'] = 'LINE群組分享 (劉怡蘭 12/3更新)'

# 2. 新增 2026.11.30 ~ 2026.12.03 LINE 群組活動
new_events = [
    # === 彰化縣 ===
    {
        'city': '彰化縣',
        'raw_city': '彰化',
        'region': '中部',
        'title': '【AI產業培訓】彰化AI淨零創新產業學院《AI產業新趨勢與行動智慧工作術》',
        'period': '115/12/5(六) 09:00-16:00',
        'content': '謝東昇博士主講「從趨勢洞察到手機實踐」。地點：國立彰化師範大學經世一館4樓飛絡力講堂（師大校區/原寶山校區）。彰化縣政府主辦、彰師大執行。',
        'note': '*線上表單報名*汽車停車20元/時、機車免費',
        'tags': ['推薦活動', '講座課程'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://forms.gle/ffQhofhUpsZUGzR29',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '彰化縣',
        'raw_city': '彰化',
        'region': '中部',
        'title': '【地方創生】打包帶走「地方創生行動資源包」工作坊',
        'period': '115/12/22(二) 10:00-16:00',
        'content': '透過政策資源導覽、地方團隊案例分享及創新實作，帶走政策資源、實戰案例、問題診斷、創新解方與行動提案5大資源包。地點：高賓閣2F（彰化市長樂里陳稜路228號）。',
        'note': '*青年與地方團隊*線上報名*地方創生',
        'tags': ['推薦活動', '工作坊'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://reurl.cc/eQrnyR',
        'source': 'LINE群組分享 (劉怡蘭)'
    },

    # === 台中市 ===
    {
        'city': '台中市',
        'raw_city': '台中',
        'region': '中部',
        'title': '【桌遊講座與體驗】國資圖黎明分館《週末趣味生活講座～桌遊的世界》',
        'period': '2026/11/07(六)',
        'content': '上午免費講座認識桌遊歷史、設計與文化；下午親自體驗拉密、估估劃劃。地點：國資圖黎明分館 B1 教室，帶領人：黃傑源。',
        'note': '*已過期*免費講座*桌遊體驗',
        'tags': ['親子IP', '推薦活動'],
        'status': '即將結束(11月底)',
        'status_color': 'red',
        'link': 'https://forms.gle/AjoxcKBrF7Wyr88k8',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '台中市',
        'raw_city': '台中',
        'region': '中部',
        'title': '【假日手作】臺中都會公園《注連繩 DIY》',
        'period': '115/12/6(日) 14:15-16:30',
        'content': '運用自然素材與創意巧思，親手編織象徵祈福、平安與迎接好運的日本傳統新年注連繩。地點：臺中都會公園大肚山管理站 環境教育室。',
        'note': '*假日活動*親子手作*環境教育室',
        'tags': ['親子手作', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1EYrfU2AzJ/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },

    # === 雲林縣 ===
    {
        'city': '雲林縣',
        'raw_city': '雲林',
        'region': '中部',
        'title': '【冬季嘉年華】2026 虎尾糖都嘉年華「沿著糖香，走進虎尾」',
        'period': '115/12月起 (依官方活動總覽)',
        'content': '慢遊雲林冬季盛事，沿著糖香搭五分車、走訪虎尾眷村老屋與街角在地甜味小店，官方貼文含文末抽獎活動。',
        'note': '*虎尾冬季活動*文末抽獎*慢遊雲林',
        'tags': ['推薦活動', '好康優惠'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/19uHbsdcBD/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },

    # === 南投縣 ===
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【借書送好禮】南投市立圖書館「借10本書送香皂」',
        'period': '115/12/5(六)、12/13(日)',
        'content': '活動日於南投市立圖書館借滿 10 本書即送香皂乙份（約兩個蜂蜜香皂大），每人限一次機會。',
        'note': '*借書好康*一人一次機會*南投市立圖書館',
        'tags': ['好康優惠', '藝文特展'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': '',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【中醫養生講座】中興新村《健康樂活・人體的五大CEO：從五臟功能看健康狀態》',
        'period': '115/12月 (詳見中興新村子弟兵貼文)',
        'content': '邀請林琬翎醫師主講，從中醫角度了解五臟、氣血與經絡關係，學習簡單實用的日常保健方法。地點：南投中興新村。',
        'note': '*健康講座*中醫養生*中興新村',
        'tags': ['推薦活動', '講座課程'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1HqoHEUhHx/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【假日咖啡體驗】日月潭向山遊客中心「咖啡手沖與掛耳包製作體驗」',
        'period': '115/12/5(六)~12/6(日)',
        'content': '專業咖啡講師帶大家認識咖啡、體驗手沖咖啡，還能親手製作專屬掛耳咖啡包，現場設有活動攤位。地點：日月潭向山遊客中心。',
        'note': '*週末限定*咖啡DIY*向山遊客中心',
        'tags': ['推薦活動', '親子手作'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1AKTyFqHtB/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【兒童繪畫報名】名間鄉立圖書館 116年1-6月兒童繪畫班（12/5開放報名）',
        'period': '115/12/5(六) 09:00起報名 (116年1-6月週六上課)',
        'content': '課程於星期六上午9:30-11:30，半年共20堂課，預計招收30位學員，報名費3000元整（含材料費）。地點：名間鄉立圖書館。',
        'note': '*12/5上午9點開搶*限額30名*費用3000元',
        'tags': ['親子手作', '藝文特展'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1MphRGuCas/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【親子數位教養】中興新村《品格教育 × SEL社會情緒學習與AI善用》講座',
        'period': '115/12/6(日) 14:00-15:30',
        'content': '王郁青老師分享如何用品格教育、SEL社會情緒學習加上安全數位工具，陪孩子找回情緒調節力，並談AI教學善用。地點：南投中興會堂101大會議室。',
        'note': '*親子教養*SEL情緒學習*中興會堂',
        'tags': ['推薦活動', '講座課程'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1VvXisKEjY/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【嬰幼兒閱讀培訓】南投縣政府文化局《從語言發展到親子共讀》專業知能培訓',
        'period': '115/12/12(六) 14:00-17:30',
        'content': '「從語言發展到親子共讀：嬰幼兒閱讀推廣的實務策略」專業知能培訓，歡迎有興趣民眾與家長報名參加。地點：南投縣政府文化局。',
        'note': '*親子共讀*閱讀推廣*文化局培訓',
        'tags': ['講座課程', '藝文特展'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1HCKYv12H2/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【手作已額滿】興大USR《香草敲敲話｜手作一把草本按摩搥》',
        'period': '115/12/16(三) 上午',
        'content': '認識薄荷、香茅、艾草並手作草本按摩搥。地點：南投中興新村（興大USR）。貼文已標註「！！已額滿！！」。',
        'note': '*已額滿*香草手作*興大USR',
        'tags': ['親子手作'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/1MueSCt6s8/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【免費健檢巡迴】南投站《健康過6關》免費健檢評量巡迴',
        'period': '115/12/19(六)~12/20(日)',
        'content': '免費6關健檢闖關（血壓、體脂、骨密、膚質頭皮、甲襞微血管循環等），過關贈送好禮。地點：南投站（詳見貼文）。',
        'note': '*免費健檢*闖關送好禮*週末限定',
        'tags': ['好康優惠', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1CQDfT82Dr/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【親子工作坊】巴哈伊草屯共好社區《從心出發‧親子工作坊》',
        'period': '115/12/20(日) 依報名表單場次',
        'content': '對象為0~12歲孩童與家長（限額10對親子），共創適合孩子成長的社區環境，懂孩子也懂自己。地點：巴哈伊學習中心（草屯鎮和興二街1號4樓）。',
        'note': '*限額10對親子*草屯鎮*需表單報名',
        'tags': ['親子手作', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://forms.gle/2Nzn1ATLTaeMs3zz6',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【愛心捐血】草屯同濟會 × 善美同濟會《捐一袋熱血，讓愛延續》',
        'period': '115/12/26(六) 09:00-16:00',
        'content': '草屯同濟會與善美同濟會攜手舉辦愛心捐血活動，邀請民眾挽起袖子傳遞生命希望。地點：草屯惠德宮。',
        'note': '*愛心捐血*草屯惠德宮*公益活動',
        'tags': ['推薦活動', '公益活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1CyHdJFKHE/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【聖誕夜森林】薰衣草森林南投九九峰園區《夜森林 Night Forest》＆氦氣球',
        'period': '即日起~115/12/31',
        'content': '6米高花卉聖誕樹村、浪漫飄雪與上萬顆金球燈海，可搭氦氣球俯瞰夜景。週一至四16:00後免費入園；週五至日16:00後星光票$99（送$100抵用券或發光配件）、19:00後免費入園。地點：草屯鎮藝術路258號。',
        'note': '*週一至四16:00後免費*聖誕飄雪*氦氣球',
        'tags': ['耶誕跨年', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/r/1ENkY4X8JS/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【聖誕草地音樂】薰衣草森林南投九九峰園區《聖誕療癒音樂會》',
        'period': '115/12月聖誕檔期',
        'content': '帶上野餐墊在十五度草地上曬太陽、聽聲音藝術家 Nick Tsai 等電子與療癒音樂表演過聖誕。地點：薰衣草森林南投九九峰園區。',
        'note': '*草地野餐*聖誕音樂會*九九峰園區',
        'tags': ['耶誕跨年', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1A7qq1tRSB/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【親子樂園預告】樹德半山夢工廠《獨角獸的奇幻花園》冬季進駐',
        'period': '115/12月冬季 (開幕資訊待公布)',
        'content': '原創IP「獨角獸的奇幻花園」進駐樹德半山夢工廠，規劃歡樂氣墊樂園、夢幻雪樂園與創意手作體驗。地點：南投市樹德半山夢工廠。',
        'note': '*親子樂園*氣墊與雪樂園*開幕待公布',
        'tags': ['主題樂園', '親子IP'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1CidzjTVkN/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【登山健行】竹山紫南宮 115年度最終場登山健行活動',
        'period': '115/12月 (詳見簡章或洽 049-2623321)',
        'content': '竹山紫南宮 115 年度最終場登山健行活動訊息，詳細報名與路線可電洽活動專線 049-2623321。地點：竹山紫南宮。',
        'note': '*登山健行*竹山紫南宮*年度最終場',
        'tags': ['推薦活動', '戶外健行'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1TSfUUkpUG/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【焢窯花海】草屯鎮公所《窯香草屯・花香南投》焢窯活動',
        'period': '115/12月 (報名中，詳見草屯鎮公所公告)',
        'content': '草屯鎮公所「窯香草屯˙花香南投」焢窯活動開始報名，結合在地田園花海與親子傳統焢窯體驗。地點：南投縣草屯鎮。',
        'note': '*親子焢窯*草屯鎮公所*花海體驗',
        'tags': ['推薦活動', '親子手作'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/19xqsTDLHR/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【親職講座】南投市立幼兒園《讓愛盛開：焦點解決與正向教養》',
        'period': '115/12月 (詳見幼兒園公告)',
        'content': '結合焦點解決遊戲治療與正向教養兩大核心，協助家長看懂孩子行為與情緒風暴背後的求救訊號。地點：南投市立幼兒園。',
        'note': '*親職教育*正向教養*市立幼兒園',
        'tags': ['講座課程'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1LZ5HywGfr/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【公益寫生大賽】2027「埔里雀語」南投縣青銀共好公益寫生大賽',
        'period': '115/12/1~12/30報名 (比賽日 2027/2/20 08:30-12:00)',
        'content': '埔基舉辦全額免費寫生大賽（限額1,150名），完賽送帆布袋或A4木質畫板；設青銀共好特別組與獎金，義賣所得100%挹注偏鄉長照。地點：南投福興溫泉園區（埔里鎮福興路293號）。',
        'note': '*12/1起報名*免費參加送好禮*2027/2/20比賽',
        'tags': ['推薦活動', '公益活動'],
        'status': '跨年/2027',
        'status_color': 'purple',
        'link': 'https://www.facebook.com/share/v/1MzQFaMupU/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【冬令營報名】2027 仰望南投縣 STEM 教育科學冬令營',
        'period': '2027/1月寒假 (即日起開放報名)',
        'content': '與彰師大、南投縣教育處、中興高中合辦，由大學教授設計系列 STEM 探究活動，提供學童科學學習與探究機會。地點：南投縣。',
        'note': '*STEM科學營*2027寒假*中興高中合辦',
        'tags': ['推薦活動', '講座課程'],
        'status': '跨年/2027',
        'status_color': 'purple',
        'link': 'https://www.facebook.com/share/1AE6ZZoCBE/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【實習招募】南投 YMCA《2027 暑期社工實習》',
        'period': '2027/7/1~2027/8/31 (開放申請中)',
        'content': '南投YMCA招募2027暑期社工實習生共6名（大成長照組2人、兒少服務組3人等），提供專業督導與第一線實務經驗。地點：社團法人南投縣基督教青年會。',
        'note': '*2027暑期實習*社工系所*共6名',
        'tags': ['推薦活動'],
        'status': '跨年/2027',
        'status_color': 'purple',
        'link': 'https://www.facebook.com/share/p/19rN26FQuv/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    }
]

existing_titles = {e['title'] for e in events}
added = 0
for ne in new_events:
    if ne['title'] not in existing_titles:
        max_id += 1
        ne['id'] = max_id
        events.append(ne)
        existing_titles.add(ne['title'])
        added += 1

with open('events.json', 'w', encoding='utf-8') as f:
    json.dump(events, f, ensure_ascii=False, indent=2)

print(f"Added {added} new events! Total events now: {len(events)}")
