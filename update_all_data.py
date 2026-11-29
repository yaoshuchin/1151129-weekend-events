import json
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# 1. 讀取原有 106 筆資料
with open('events.json', 'r', encoding='utf-8') as f:
    orig_events = json.load(f)

# 為原有資料加上來源標記
for e in orig_events:
    e['source'] = 'Pinje部落格 (11/27更新)'

# 2. 定義從 LINE 對話與網址萃取出的全新活動清單
line_new_events = [
    # === 1全台 ===
    {
        'city': '全台',
        'raw_city': '全台',
        'region': '全島通用',
        'title': '【線上教師研習】從家庭教育引導學生網路健康使用與教師身心自我照顧',
        'period': '11/24(二) 09:00-12:00',
        'content': '研習報名代碼5809313。Part 1網路成癮危害與相關共病問題；Part 2一級預防家庭數位教養；Part 3教師身心自我照護。Google Meet線上視訊課程。',
        'note': '*教育部研習*線上講座*代碼5809313',
        'tags': ['藝文特展', '好康優惠'],
        'status': '即將結束(11月底)',
        'status_color': 'red',
        'link': 'https://meet.google.com/xhx-tebg-huv',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '全台',
        'raw_city': '全台',
        'region': '全島通用',
        'title': '【生命教育】珍惜生命・傳承愛與祝福—巴哈伊遺囑學習活動',
        'period': '11/27~12/31',
        'content': '在阿博都巴哈升天紀念之際，展開一場關於生命、信仰、愛與責任的學習，探討巴哈伊遺囑之精神價值與傳承，對生命負責並向家人傳達愛。',
        'note': '*生命教育*信仰講座*免費分享',
        'tags': ['藝文特展', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/14zYJMbUZq8/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },

    # === 2台中 ===
    {
        'city': '台中市',
        'raw_city': '台中',
        'region': '中部',
        'title': '【青少年人際桌遊】臺中市青發中心《友玩沒玩！神隊友的通關攻略》動態體驗',
        'period': '11/22~12/12',
        'content': '手腦並用的動態體驗闖關活動！讓一群青少年從不熟玩到超有默契，在遊戲與闖關中解鎖溝通合作技巧。地點：臺中市青少年福利服務中心。',
        'note': '*免費參加*青少年專屬*桌遊體驗',
        'tags': ['親子IP', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1HLvuHW9Xg/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '台中市',
        'raw_city': '台中',
        'region': '中部',
        'title': '【文史鐵道走讀】石錦明老師帶領—今天走讀大肚庄',
        'period': '11/21(六) 11:38-17:00',
        'content': '彰化車站全家超商前集合(11:38)，搭海線區間車至大肚車站，漫步走讀大肚古聚落、大肚庄老街、鐵道文史與歷史人文遺跡，免費活動免報名。',
        'note': '*文史走讀*免費免報名*海線鐵道',
        'tags': ['藝文特展', '推薦活動'],
        'status': '即將結束(11月底)',
        'status_color': 'red',
        'link': 'https://www.facebook.com/share/p/19mZxKkfQn/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '台中市',
        'raw_city': '台中',
        'region': '中部',
        'title': '【健康功法】找病因+認證功法善種子超慢跑指導（文心森林公園場）',
        'period': '11/28(六) 09:00-10:00',
        'content': '老師親自領航，糾正超慢跑錯誤姿勢與健康觀念，認證功法善種子，翻轉健康能量。地點：台中文心森林公園溜冰練習場旁。免報名自由前往。',
        'note': '*免費指導*超慢跑*健康養生',
        'tags': ['推薦活動', '好康優惠'],
        'status': '即將結束(11月底)',
        'status_color': 'red',
        'link': 'https://line.me',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '台中市',
        'raw_city': '台中',
        'region': '中部',
        'title': '【青少年倡議培力】衛福部社家署×台少盟 青少年公民咖啡館工作坊',
        'period': '115/12/5(六)、12/6(日)、12/12(六) 10:00-17:00',
        'content': '對象12-18歲青少年。透過「公民咖啡館」聊生活中遇到的問題並整理成兒童報告。全程免費，提供免費午餐點心，完成取得時數證明，全程參與贈300元禮券！地點：台中市大里區中興路二段323號2樓。',
        'note': '*全程免費*供餐點*滿3天贈300元禮券*衛福部',
        'tags': ['藝文特展', '好康優惠'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://docs.google.com/forms/d/e/1FAIpQLSfCUOdAf9iupxer9yX7bKm0G9dyj6g_JSiCBsIpY2905doncQ/viewform',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '台中市',
        'raw_city': '台中',
        'region': '中部',
        'title': '【益智桌遊】國立公共資訊圖書館黎明分館《全齡桌遊・不插電益智遊戲》',
        'period': '115/12/5、116/1/2、3/6、4/3、6/5、7/3 (每月首週六 14:00-15:40)',
        'content': '放下手機，動腦解題與策略推理！指導老師黃傑源，參加對象8歲以上限額20名，共6堂課。地點：國資圖黎明分館B1教室(台中市南屯區博愛街97號)。教材費900元/6堂。',
        'note': '*國資圖黎明分館*益智桌遊*跨年至116年',
        'tags': ['親子IP', '藝文特展'],
        'status': '跨年長檔期',
        'status_color': 'purple',
        'link': 'https://forms.gle/UmL8wQQwkyD3j9W68',
        'source': 'LINE群組分享 (劉怡蘭)'
    },

    # === 4南投 ===
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【社區身心靈】草屯敦和里身心靈健康課程（經絡穴位推拿與撥筋保健）',
        'period': '11/21起每週五/週末常態開課',
        'content': '敦和里特別舉辦「身心靈三面共構」健康課程，搭配經絡穴位推拿等實用技巧，調理身體放鬆心靈。全程免費招生中（請自備撥筋棒）。地點：草屯鎮仁愛街156號敦和里活動中心。',
        'note': '*全程免費*社區里民*自備撥筋棒',
        'tags': ['好康優惠', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1KvQtux5SV/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【歷史文化講座】南投故事館讀書會《日治時期草屯菁英分子對臺灣的影響和貢獻》',
        'period': '11/29(日) 10:00-12:00',
        'content': '財團法人錦春堂文化基金會與南投縣文化資產學會主辦。特邀國立成功大學文學院陳文松院長主講，探討百年前走在時代前端的草屯在地菁英與台灣政治文化變遷。地點：南投故事館(草屯鎮大成街153號)。',
        'note': '*免費文史講座*成功大學文學院長*南投故事館',
        'tags': ['藝文特展', '推薦活動'],
        'status': '即將結束(11月底)',
        'status_color': 'red',
        'link': 'https://www.facebook.com/share/p/1F1dj39yxS/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【古蹟建築講座】南投故事館讀書會12月場一《霧峰林家建築裝飾蘊含的故事》',
        'period': '12/4(五) 10:00-12:00',
        'content': '特邀霧峰林家後人、大屯社大講師林銘聰主講。由林家人視角走讀宮保第與大花廳的建築工藝，解開屋脊牡丹藻井、門神彩繪與花鳥神獸吉祥密碼。正取25名。地點：南投故事館(草屯鎮大成街153號)。',
        'note': '*霧峰林家後代主講*吉祥密碼*南投故事館*正取25名',
        'tags': ['藝文特展', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://forms.gle/RiKmgkenr4GQkaDR6',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【廟宇彩繪講座】南投故事館讀書會12月場二《鹿港的彩繪大師郭友梅及郭家班介紹》',
        'period': '12/11(五) 10:00-12:00',
        'content': '特邀鹿港文史工作室主持人李奕興主講。介紹清代彩繪一代宗師郭友梅、郭新林與鹿港郭家班於霧峰林家、摘星山莊、鹿港龍山寺之百年彩繪與門神古物技藝。正取25名。地點：南投故事館(草屯鎮大成街153號)。',
        'note': '*鹿港郭家班彩繪*國寶級古物*南投故事館*正取25名',
        'tags': ['藝文特展', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://forms.gle/u1b6dSn3maRYGfry7',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【兒少防災】南投草屯北投社區「臺灣夢」小小防災士出動消防演練',
        'period': '11/21(六)',
        'content': '安全不能等！南投縣草屯鎮北投社區兒少防災實用演練，孩子化身小小防災士，體驗濃煙逃生、滅火操作與防震判斷自我保護。地點：北投社區活動中心(草屯鎮史館路395號)。',
        'note': '*兒少防災*消防演練*臺灣夢社區',
        'tags': ['親子IP', '推薦活動'],
        'status': '即將結束(11月底)',
        'status_color': 'red',
        'link': 'https://www.facebook.com/share/p/1CnHEnjKPC/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【市集體驗】南投中興新村「這村·這市」文創市集最終場 × 免費擠馬林糖體驗',
        'period': '11/21(六)~11/22(日)',
        'content': '南投市政府委辦的主題市集最終場！現場免費教學擠製馬林糖體驗，寓教於樂好吃好玩，集結氣墊城堡、文創攤位與豐富摸彩抽獎。地點：南投中興新村大草坪/兒童樂園旁。',
        'note': '*免費體驗*文創市集*氣墊城堡*中興新村',
        'tags': ['好康優惠', '親子IP'],
        'status': '即將結束(11月底)',
        'status_color': 'red',
        'link': 'https://www.facebook.com/share/p/1GAPEgBrAZ/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【親子實境解謎】草屯基督長老教會《伯利恆星之謎：尋找千年初代禮物》',
        'period': '115/12/12(六) 14:00-16:00 (13:00報到)',
        'content': '兼具歷史探索、星空解密與傳奇色彩的聖誕實境解謎！由家長帶著孩子一同解謎闖關，創造美好回憶。免費參加。地點：草屯教會主愛館(南投縣草屯鎮自強街)。',
        'note': '*親子實境解謎*免費闖關*聖誕節*草屯教會',
        'tags': ['耶誕跨年', '親子IP'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://forms.gle/N5J9VRKPLmB4i9Rv9',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【聖誕市集】2026 漫心聖誕公益市集（摸彩大抽獎與愛心市集）',
        'period': '115/12/12(六)~12/13(日)',
        'content': '各界愛心企業與善心夥伴熱情響應，摸彩獎項大升級！高額禮券、渡假飯店住宿券、人氣吃到飽餐券與品牌家電，結合特色美食文創攤位共度聖誕。地點：草屯鎮/南投市集會場。',
        'note': '*聖誕節*公益市集*飯店餐券住宿券抽獎',
        'tags': ['耶誕跨年', '好康優惠'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/1HeufkFyRq/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【托育手作】南投樂樂定點臨托社區宣導：畫出安心角落「親子彩繪壓克力透明凳」',
        'period': '11/22(日) 上午',
        'content': '南投樂樂定點臨托社區宣導活動，親子一同彩繪專屬壓克力透明凳子，提供南投育兒資源諮詢與線上闖關拿神秘小禮物。地點：新北社區活動中心(南投市新北里)。',
        'note': '*親子彩繪*免費贈品*育兒資源闖關',
        'tags': ['親子IP', '好康優惠'],
        'status': '即將結束(11月底)',
        'status_color': 'red',
        'link': 'https://www.facebook.com/share/p/1bssoaGNPR/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【青少年棒球】南投中興社區棒球隊—免費開放體驗中',
        'period': '每週六下午常態訓練',
        'content': '免費體驗棒球魅力！招募資格：國小2年級至國中2年級學生。由專業教練指導基礎棒球觀念與團隊合作。地點：南投縣立棒球場、草屯獅象山球場。採網路表單預先報名。',
        'note': '*免費體驗*每週六常態*中興棒球隊',
        'tags': ['親子IP', '推薦活動'],
        'status': '跨年長檔期',
        'status_color': 'purple',
        'link': 'https://forms.gle/DTihLx9sjvYEhcXL6',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【特色新設施】南投親子輪動場正式啟用（全台最大親子輪動運動地標）',
        'period': '11/23起常態開放',
        'content': '南投市全新親子地標！位於國道3號高架橋下、情人橋旁，遮陽避雨，設有專業賽道與休閒滑行區，專為直排輪、滑步車與滑板打造之專業友善空間，免門票自由暢玩。',
        'note': '*全台最大輪動場*情人橋旁*免門票*常態開放',
        'tags': ['主題樂園', '親子IP'],
        'status': '跨年長檔期',
        'status_color': 'purple',
        'link': 'https://www.facebook.com/share/p/1DLV91aStc/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【健康醫學講座】中興大學 USR 在地關懷：食物過敏怎麼防治',
        'period': '11/27(五) 14:00-16:30',
        'content': '特邀彰化基督教醫院小兒科高駿凱醫師主講。深入淺出解析大人與孩童常見過敏原、臨床防治照護與日常飲食避坑指引。地點：南投市光明一路33號(在地關懷與創生基地)。',
        'note': '*彰基兒科名醫*食物過敏防治*健康福祉',
        'tags': ['藝文特展', '好康優惠'],
        'status': '即將結束(11月底)',
        'status_color': 'red',
        'link': 'https://www.facebook.com/share/p/1C8nrnYxzK/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【交通便民】幸福巴士・草屯線 小巴大幸福（社區接送多元乘車）',
        'period': '即日起常態服務 (11月底前免費體驗)',
        'content': '採買購物、就醫看診、學生接送、社區長照站陪伴通行！串聯微熱山丘、工藝館、市立圖書館與市場。兩人同行提前一天預約(電話0800885658)。11月底前開放免費體驗！',
        'note': '*兩人同行*預約接送*11月底前免費',
        'tags': ['好康優惠', '推薦活動'],
        'status': '跨年長檔期',
        'status_color': 'purple',
        'link': 'https://www.facebook.com/share/p/1A3Ee1m5xn/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【年終特賣】2026南投特賣會（南投會展中心 百貨名床運動鞋出清）',
        'period': '11/27(五)～12/6(日) 10:00-19:00',
        'content': '限時10天！品牌運動鞋990元起及第二雙10元專區、精選鞋款兩雙1000元、百貨服飾、沙發名床工廠直營展售。地點：南投市祖祠東路26號(南投會展中心)。',
        'note': '*限時10天*運動鞋特價*南投會展中心',
        'tags': ['快閃限定', '好康優惠'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1934WeWAMp/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【聖誕手作】南投明德教保中心「平安夜做聖誕亮燈球」親子繪本與手作',
        'period': '115/12/24(四) 18:00-21:00 (17:50報到)',
        'content': '共讀繪本《我是聖誕樹》，再用彩色毛球、星星與雪花，親手做一顆會發光的聖誕亮燈球點亮溫馨平安夜！地點：明德營區職場互助教保服務中心(南投市)。',
        'note': '*平安夜*聖誕節*繪本共讀*手作亮燈球',
        'tags': ['耶誕跨年', '親子IP'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1cPpKzdBQL/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【公務AI科技展】公務人力發展學院南投院區「AI 智動化：打造公務新流程」動態主題展',
        'period': '115/12/1(二)至12/4(五) 09:30-17:30',
        'content': '行政院人事行政總處公務人力發展學院南投院區策展。透過廠商解說、實機操作與Demo Show，探索AI在行政業務與公共服務的最新應用。個人與機關團體線上報名。地點：南投市光明路1號文教大樓2樓。',
        'note': '*AI主題展*實機操作Demo*公務人力發展學院',
        'tags': ['藝文特展', '快閃限定'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://docs.google.com/forms/d/e/1FAIpQLSez19rR6gJONiPfmjTdt6kElA3kpPumi-R4Jz6t9s8JMDz88A/viewform',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【賞景秘境】2026 南投欣美 SingBee 落羽松秘境（湖畔小橘花開放）',
        'period': '115/12/17起浪漫登場 (平日16:00後免費入園)',
        'content': '家具工廠隱身私人秘境！絕美落羽松湖畔倒影、療癒小橘花盛開。週一至週四下午四點後免費入園，想賞落羽松浪漫散策千萬別錯過！地點：南投市南崗工業區慈惠街。',
        'note': '*落羽松秘境*平日下午四點後免費入園*南投打卡景點',
        'tags': ['主題樂園', '好康優惠'],
        'status': '跨年長檔期',
        'status_color': 'purple',
        'link': 'https://www.facebook.com/share/p/1ancBVUQ1e/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【閱讀推廣】南投縣政府文化局圖書館「一起讀・一起發現」系列交流分享',
        'period': '11/29(日) 13:30-15:30、12/6(日) 09:00-11:00',
        'content': '規劃3場閱讀推廣活動，透過主題閱讀、心得分享與閱讀交流，用輕鬆有趣的方式一同感受閱讀視角。地點：南投縣文化局圖書館4樓/7樓(南投市中興路669號)。',
        'note': '*文化局圖書館*免費閱讀活動*交流分享',
        'tags': ['藝文特展', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/18op5yT9Uw/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【健康功法】找病因+認證功法善種子超慢跑指導（中興新村中興會堂場）',
        'period': '11/27(五) 09:00-10:00',
        'content': '老師親自領航，糾正超慢跑錯誤姿勢與健康觀念，認證功法善種子。地點：南投中興新村中興會堂前。免報名自由前往。',
        'note': '*免費指導*超慢跑*健康養生*中興會堂',
        'tags': ['推薦活動', '好康優惠'],
        'status': '即將結束(11月底)',
        'status_color': 'red',
        'link': 'https://line.me',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【文化新聚落】國立臺灣工藝研究發展中心「中興國際工藝村正式啟航與開幕座談」',
        'period': '115/12/9(三) 正式啟航',
        'content': '✦ 落地而生・一座工藝村的嶄新起點 ✦ 承載歲月記憶的臺灣銀行舊宿舍活化，打造匯聚國內外創作能量之國際工藝村。舉辦開幕特展與共創交流座談會。地點：南投草屯工藝中心舊宿舍聚落。',
        'note': '*臺灣工藝中心*國際工藝村*臺銀舊宿舍重生',
        'tags': ['藝文特展', '推薦活動'],
        'status': '跨年長檔期',
        'status_color': 'purple',
        'link': 'https://www.facebook.com/share/p/1A9rLkaHFx/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【借書摸彩】南投縣政府文化局圖書館「閱讀．越好運」借書30冊送摸彩券',
        'period': '即日起至115/12/1(二)截止',
        'content': '到南投縣參與之公共圖書館單次借閱滿30冊，即可領取摸彩券1張！抽彩色電子書閱讀器、圖書禮券等百份好禮。數量有限送完為止。地點：南投縣各公共圖書館。',
        'note': '*借書抽獎*彩色電子閱讀器*禮券摸彩',
        'tags': ['好康優惠', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1FBYtuTMH7/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【健行登高】南投名間鄉「漫遊茶鄉・松嶺之星健行趣」松嶺之星高空體驗加碼',
        'period': '115/12/12(六)',
        'content': '名間產業觀光與漫遊茶鄉健行活動，加碼開放限量300名「松嶺之星高空體驗入場券」，邀請民眾登高欣賞八卦山與茶園美景。地點：南投縣名間鄉松柏嶺松嶺之星。',
        'note': '*松嶺之星高空體驗*名間茶鄉健行*限量300名',
        'tags': ['主題樂園', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/1MrsG4N9PS/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【愛心公益】南投縣大眾愛心會草屯敦和里活動中心捐血活動暨寒冬送暖',
        'period': '115/12/12(六) 09:00-15:30',
        'content': '捐血有愛，因為您在！現場贈品超豐富：白米5斤、2斤米、衛生紙、洗衣精、南瓜、白沙屯媽祖山邊媽祖提袋、大腸麵線，捐500cc再送油品泡麵，現場聘名師免費義剪！地點：草屯鎮仁愛街156號(敦和里活動中心)。',
        'note': '*捐血公益*豐富物資贈品*免費義剪*敦和宮旁',
        'tags': ['好康優惠', '推薦活動'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/p/151ppUCCDoa/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【民俗親子彩繪】南投三塊厝天明宮「第三屆天明宮親子彩繪燈籠比賽」',
        'period': '115/12/5(六) 09:00-12:00',
        'content': '國曆12月5日上午辦理現場彩繪，歡迎家長帶小朋友大展身手！報名費100元(現場提供彩繪用具，陪同家長免費用)，可預先線上報名或當天現場報名。地點：南投市三塊厝天明宮廟埕。',
        'note': '*彩繪燈籠*天明宮*報名費100附用具*陪同家長免費',
        'tags': ['親子IP', '藝文特展'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://forms.gle/KceDRNwvEynDHhEv7',
        'source': 'LINE群組分享 (劉怡蘭)'
    },
    {
        'city': '南投縣',
        'raw_city': '南投',
        'region': '中部',
        'title': '【兒童多元成長】草屯基督長老教會『喜樂果』週日品格成長營',
        'period': '每週日多元課程常態舉辦',
        'content': '分齡多元品格課程：美語遊戲、棋藝、桌球、桌遊等，融入品格教育與生命分享，陪伴孩子快樂成長。地點：南投縣草屯鎮自強街(草屯基督長老教會)。',
        'note': '*每週日常態*兒童多元活動*桌遊美語棋藝',
        'tags': ['親子IP', '推薦活動'],
        'status': '跨年長檔期',
        'status_color': 'purple',
        'link': 'https://www.facebook.com/share/p/1KDYtefm9e/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    },

    # === 5雲林 ===
    {
        'city': '雲林縣',
        'raw_city': '雲林',
        'region': '中部',
        'title': '【樂園平日優惠】劍湖山世界 50+ 啡享票專案（喝咖啡玩樂園）',
        'period': '即日起至115/12/31 (平日適用)',
        'content': '誰說樂園是小孩專利？50+快樂現在開始！年滿50歲平日入園只要199元/人，再加贈KU COFFEE酷咖啡美學館 100 元抵用券。地點：雲林縣古坑鄉大湖口67號。',
        'note': '*滿50歲專屬*平日只要199*送100咖啡抵用券*劍湖山',
        'tags': ['主題樂園', '好康優惠'],
        'status': '12月進行中',
        'status_color': 'amber',
        'link': 'https://www.facebook.com/share/r/1JdxMdaWf1/?mibextid=wwXIfr',
        'source': 'LINE群組分享 (劉怡蘭)'
    }
]

# 3. 合併資料並重新編號
total_events = []
current_id = 1

for e in orig_events:
    item = dict(e)
    item['id'] = current_id
    current_id += 1
    total_events.append(item)

for e in line_new_events:
    item = dict(e)
    item['id'] = current_id
    current_id += 1
    total_events.append(item)

print(f"Total merged events: {len(total_events)} (Original: {len(orig_events)}, New from LINE: {len(line_new_events)})")

# 儲存合併後的 events.json 與 events.csv
with open('events.json', 'w', encoding='utf-8') as f:
    json.dump(total_events, f, ensure_ascii=False, indent=2)

import csv
with open('events.csv', 'w', encoding='utf-8-sig', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['編號', '分區', '縣市', '地點與活動名稱', '活動期間', '活動內容與優惠', '備註說明', '主題標籤', '活動時態', '官方情報網址', '資訊來源'])
    for rec in total_events:
        writer.writerow([
            rec['id'],
            rec['region'],
            rec['city'],
            rec['title'],
            rec['period'],
            rec['content'],
            rec['note'],
            '、'.join(rec['tags']),
            rec['status'],
            rec['link'],
            rec.get('source', '')
        ])

print("Updated events.json and events.csv successfully!")

# 4. 重新產製 Excel 活頁簿 (週末活動彙整_1151201起.xlsx)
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
font_body = Font(name='微軟正黑體', size=10, color='1E293B')
font_body_bold = Font(name='微軟正黑體', size=10, bold=True, color='0F172A')
font_link = Font(name='微軟正黑體', size=10, color='2563EB', underline='single')

def get_dec_status(period, status_orig):
    if '2027' in period or '116' in period:
        return '🎆 跨年檔期 (至2027年)', True
    elif '12/' in period or '12月' in period:
        return '🌟 12/1後持續進行', True
    elif '未定' in period or '常態' in status_orig or '每週' in period or '每週六' in period or '每週日' in period:
        return '📌 常態展演 (12月適用)', True
    elif '11/30' in period or '11/29' in period or '11/21' in period or '11/24' in period or '11/27' in period or '11/28' in period:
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
    '資訊來源',
    '官方情報連結'
]

fill_active = PatternFill(start_color='F0FDF4', end_color='F0FDF4', fill_type='solid') # 淺綠
fill_ending = PatternFill(start_color='FFF1F2', end_color='FFF1F2', fill_type='solid') # 淺粉紅

for cfg in sheet_configs:
    ws = wb.create_sheet(title=cfg['sheet_name'])
    
    city_records = [e for e in total_events if e['city'] == cfg['city_key']]
    
    processed_records = []
    for r in city_records:
        dec_status, is_active_dec = get_dec_status(r['period'], r['status'])
        processed_records.append({
            'raw': r,
            'dec_status': dec_status,
            'is_active_dec': is_active_dec
        })
    
    # 排序：12/1後持續進行者優先，再依來源與 id
    processed_records.sort(key=lambda x: (not x['is_active_dec'], x['raw']['id']))
    
    # Header row
    ws.row_dimensions[1].height = 28
    for col_idx, header_text in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col_idx, value=header_text)
        cell.font = font_header
        cell.fill = PatternFill(start_color=cfg['header_fill'], end_color=cfg['header_fill'], fill_type='solid')
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        cell.border = thin_border
    
    # Data rows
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
        
        # 9. 資訊來源
        c9 = ws.cell(row=row_idx, column=9, value=r.get('source', ''))
        c9.alignment = Alignment(horizontal='center', vertical='center')
        
        # 10. 官方情報連結
        c10 = ws.cell(row=row_idx, column=10)
        link = r.get('link', '')
        if link and link.startswith('http'):
            c10.value = '點此前往情報 ↗'
            c10.hyperlink = link
            c10.font = font_link
        else:
            c10.value = '現場活動/LINE通知'
            c10.font = Font(name='微軟正黑體', size=10, color='94A3B8')
        c10.alignment = Alignment(horizontal='center', vertical='center')

        for c in [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]:
            if c != c3 and c != c10:
                c.font = font_body
            c.border = thin_border
            c.fill = current_fill
    
    ws.freeze_panes = 'A2'
    ws.auto_filter.ref = ws.dimensions
    
    col_widths = {
        1: 8,   # 項次
        2: 12,  # 縣市
        3: 34,  # 地點及活動名稱
        4: 20,  # 活動期間
        5: 22,  # 12/1後時態
        6: 45,  # 活動內容
        7: 25,  # 備註
        8: 18,  # 分類標籤
        9: 22,  # 資訊來源
        10: 18  # 官方情報連結
    }
    for col_idx, width in col_widths.items():
        ws.column_dimensions[get_column_letter(col_idx)].width = width

wb.remove(default_sheet)

excel_path_full = '2026全台及中部週末活動彙整_1151201起.xlsx'
excel_path_short = '週末活動彙整_1151201起.xlsx'

wb.save(excel_path_full)
wb.save(excel_path_short)

print(f"Updated Excel saved:\n1. {excel_path_full}\n2. {excel_path_short}")
