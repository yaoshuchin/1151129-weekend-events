import json

with open('events.json', 'r', encoding='utf-8') as f:
    events = json.load(f)

events_json_str = json.dumps(events, ensure_ascii=False)

html_content = f'''<!DOCTYPE html>
<html lang="zh-TW">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>2026 全台週末活動特搜與優惠展覽地圖</title>
  <meta name="description" content="即時掌握全台 106 檔精選活動・耶誕節慶・快閃特展・樂園優惠與集章地圖">
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;600;700;900&display=swap" rel="stylesheet">
  <style>
    body {{
      font-family: 'Noto Sans TC', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }}
    .glass-card {{
      background: rgba(255, 255, 255, 0.96);
      backdrop-filter: blur(12px);
    }}
    @media print {{
      .no-print {{
        display: none !important;
      }}
      body {{
        background: white !important;
        color: black !important;
      }}
      .card-item {{
        break-inside: avoid;
        border: 1px solid #cbd5e1 !important;
        box-shadow: none !important;
      }}
    }}
  </style>
</head>
<body class="bg-slate-50 text-slate-800 min-h-screen flex flex-col antialiased selection:bg-rose-500 selection:text-white">

  <!-- 頂部導航列 -->
  <header class="sticky top-0 z-40 bg-white/95 backdrop-blur-md border-b border-slate-200/90 shadow-xs no-print">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
      <div class="flex items-center space-x-3">
        <span class="text-2xl p-2 bg-gradient-to-tr from-rose-500 to-amber-500 text-white rounded-xl shadow-md">🧭</span>
        <div>
          <h1 class="text-lg sm:text-xl font-bold bg-gradient-to-r from-rose-600 to-amber-600 bg-clip-text text-transparent leading-tight">
            全台週末活動特搜地圖
          </h1>
          <p class="text-xs text-slate-500 hidden sm:block">2026年11~12月最新活動・優惠・展覽・集章情報彙整</p>
        </div>
      </div>

      <div class="flex items-center space-x-2 sm:space-x-3">
        <!-- 右上方月曆檢索按鈕與下拉面板 -->
        <div class="relative">
          <button id="btnCalendarToggle" onclick="toggleCalendarPanel()" class="px-3 py-1.5 text-xs sm:text-sm font-semibold rounded-lg bg-gradient-to-r from-emerald-500 to-teal-600 text-white shadow-xs hover:shadow hover:scale-105 active:scale-95 transition-all flex items-center space-x-1.5">
            <span>📅</span>
            <span id="calendarBtnLabel">月曆查活動</span>
          </button>
          <div id="calendarDropdown" class="hidden absolute right-0 mt-2 w-80 bg-white rounded-2xl shadow-2xl border border-slate-200 p-4 z-50 text-slate-800">
            <div class="flex items-center justify-between mb-3">
              <button onclick="changeCalendarMonth(-1)" class="p-1.5 rounded-lg hover:bg-slate-100 text-slate-600 font-bold">◀</button>
              <div id="calendarMonthTitle" class="text-sm font-bold text-slate-900">2026年 12月</div>
              <button onclick="changeCalendarMonth(1)" class="p-1.5 rounded-lg hover:bg-slate-100 text-slate-600 font-bold">▶</button>
            </div>
            <div class="grid grid-cols-7 gap-1 text-center text-[11px] font-bold text-slate-400 mb-1.5">
              <div class="text-rose-500">日</div><div>一</div><div>二</div><div>三</div><div>四</div><div>五</div><div class="text-rose-500">六</div>
            </div>
            <div id="calendarDaysGrid" class="grid grid-cols-7 gap-1 text-center text-xs"></div>
            <div class="mt-3 pt-2.5 border-t border-slate-100 flex items-center justify-between text-[11px] text-slate-500">
              <span class="flex items-center space-x-1"><span class="w-2 h-2 rounded-full bg-emerald-500 inline-block"></span><span>有活動</span></span>
              <div class="flex items-center space-x-2">
                <button onclick="selectCalendarToday()" class="text-emerald-600 font-semibold hover:underline">今天</button>
                <button onclick="clearCalendarDate()" class="text-rose-600 font-semibold hover:underline">顯示全部</button>
              </div>
            </div>
          </div>
        </div>

        <!-- QR碼與短網址按鈕 -->
        <button onclick="openShareModal()" class="px-3 py-1.5 text-xs sm:text-sm font-semibold rounded-lg border border-indigo-200 bg-indigo-50 text-indigo-700 hover:bg-indigo-100 active:scale-95 transition-all flex items-center space-x-1">
          <span>📱</span>
          <span class="hidden sm:inline">QR碼 / 短網址</span>
        </button>

        <!-- 命運轉盤 / 隨機抽活動按鈕 -->
        <button id="btnLucky" onclick="openLuckyModal()" class="px-3 py-1.5 text-xs sm:text-sm font-semibold rounded-lg bg-gradient-to-r from-purple-500 to-indigo-600 text-white shadow-xs hover:shadow hover:scale-105 active:scale-95 transition-all flex items-center space-x-1">
          <span>🎲</span>
          <span class="hidden lg:inline">今天去哪？</span>
        </button>

        <!-- 我的收藏切換 -->
        <button id="btnFavoriteToggle" onclick="toggleFavoriteFilter()" class="px-3 py-1.5 text-xs sm:text-sm font-semibold rounded-lg border border-rose-200 bg-rose-50 text-rose-700 hover:bg-rose-100 active:scale-95 transition-all flex items-center space-x-1.5">
          <span>❤️</span>
          <span class="hidden lg:inline">願望清單</span>
          <span id="favCountBadge" class="px-1.5 py-0.2 bg-rose-500 text-white text-xs font-bold rounded-full">0</span>
        </button>

        <!-- 下載 / 匯出下拉選單 -->
        <div class="relative group">
          <button class="px-3 py-1.5 text-xs sm:text-sm font-semibold rounded-lg border border-slate-200 bg-white text-slate-700 hover:bg-slate-50 transition-all flex items-center space-x-1">
            <span>📥</span>
            <span class="hidden md:inline">匯出與分享</span>
          </button>
          <div class="absolute right-0 mt-1 w-48 bg-white border border-slate-200 rounded-xl shadow-xl py-1 hidden group-hover:block hover:block z-50">
            <a href="events.csv" download="2026全台活動優惠彙整.csv" class="flex items-center px-4 py-2 text-xs text-slate-700 hover:bg-slate-100">
              <span class="mr-2">📊</span> 下載 Excel / CSV
            </a>
            <a href="events.json" download="2026全台活動優惠彙整.json" class="flex items-center px-4 py-2 text-xs text-slate-700 hover:bg-slate-100">
              <span class="mr-2">📦</span> 下載 JSON 格式
            </a>
            <button onclick="copySelectedPlanText()" class="w-full text-left flex items-center px-4 py-2 text-xs text-slate-700 hover:bg-slate-100">
              <span class="mr-2">💬</span> 複製收藏清單 (LINE)
            </button>
            <button onclick="window.print()" class="w-full text-left flex items-center px-4 py-2 text-xs text-slate-700 hover:bg-slate-100">
              <span class="mr-2">🖨️</span> 列印 / 轉存 PDF
            </button>
          </div>
        </div>

        <!-- 門禁驗證鎖頭 (符合 GEMINI.md 規範) -->
        <button id="btnLock" onclick="toggleLockModal()" title="研習專屬門禁鎖" class="p-2 text-slate-400 hover:text-slate-700 rounded-lg hover:bg-slate-100 transition-all">
          <span id="lockIcon">🔓</span>
        </button>
      </div>
    </div>
  </header>

  <!-- 主視覺看板與快速指標 -->
  <section class="bg-gradient-to-br from-slate-900 via-indigo-950 to-slate-900 text-white py-10 px-4 sm:px-6 lg:px-8 relative overflow-hidden no-print shadow-inner">
    <div class="absolute -right-10 -bottom-10 w-96 h-96 bg-rose-500/10 rounded-full blur-3xl pointer-events-none"></div>
    <div class="absolute -left-10 -top-10 w-96 h-96 bg-indigo-500/10 rounded-full blur-3xl pointer-events-none"></div>

    <div class="max-w-7xl mx-auto relative z-10">
      <div class="flex flex-col md:flex-row md:items-end justify-between gap-6">
        <div>
          <div class="inline-flex items-center space-x-2 px-3 py-1 rounded-full bg-rose-500/20 text-rose-300 text-xs font-medium border border-rose-500/30 mb-3">
            <span class="w-2 h-2 rounded-full bg-rose-400 animate-pulse"></span>
            <span>2026/11/27 最新更新版・收錄 106 處精彩熱點</span>
          </div>
          <h2 class="text-2xl sm:text-4xl font-extrabold tracking-tight">
            這個週末去哪裡？<span class="text-transparent bg-clip-text bg-gradient-to-r from-amber-400 to-rose-400">全台活動・優惠特搜</span>
          </h2>
          <p class="mt-2 text-sm sm:text-base text-slate-300 max-w-2xl leading-relaxed">
            資料來源感謝 <strong>17+PJ 一起品嚐咀嚼美好 (Pinje)</strong> 完整彙整。一鍵查詢全台耶誕節慶、快閃特展、樂園優惠、文化集章打卡與美食折扣，輕鬆規劃週末放假好去處！
          </p>
        </div>

        <!-- 即時數字卡片 -->
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 text-center">
          <div class="bg-white/10 backdrop-blur-md rounded-2xl p-3 border border-white/10">
            <div class="text-2xl sm:text-3xl font-black text-rose-400" id="statTotal">106</div>
            <div class="text-xs text-slate-300 mt-0.5">全台活動總數</div>
          </div>
          <div class="bg-white/10 backdrop-blur-md rounded-2xl p-3 border border-white/10">
            <div class="text-2xl sm:text-3xl font-black text-amber-400" id="statEnding">28</div>
            <div class="text-xs text-slate-300 mt-0.5">11月底即將截止</div>
          </div>
          <div class="bg-white/10 backdrop-blur-md rounded-2xl p-3 border border-white/10">
            <div class="text-2xl sm:text-3xl font-black text-emerald-400" id="statXmas">20</div>
            <div class="text-xs text-slate-300 mt-0.5">🎄 耶誕跨年特輯</div>
          </div>
          <div class="bg-white/10 backdrop-blur-md rounded-2xl p-3 border border-white/10">
            <div class="text-2xl sm:text-3xl font-black text-indigo-400" id="statStamp">34</div>
            <div class="text-xs text-slate-300 mt-0.5">📮 紀念集章熱點</div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- 篩選控制面板 -->
  <section class="max-w-7xl mx-auto w-full px-4 sm:px-6 lg:px-8 -mt-6 z-20 no-print">
    <div class="glass-card rounded-2xl shadow-xl border border-slate-200/90 p-4 sm:p-6 space-y-4">
      
      <!-- 第一列：關鍵字搜尋 + 模式切換 + 排序 -->
      <div class="flex flex-col md:flex-row gap-3 items-stretch md:items-center justify-between">
        <!-- 搜尋列 -->
        <div class="relative flex-1">
          <span class="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-slate-400">🔍</span>
          <input type="text" id="searchInput" placeholder="搜尋活動名稱、地點、優惠內容、備註關鍵字 (例：寶可夢、集章、六福村、半價)..." 
                 class="w-full pl-10 pr-10 py-2.5 rounded-xl border border-slate-200 bg-slate-50/70 focus:bg-white focus:outline-none focus:ring-2 focus:ring-rose-500/30 focus:border-rose-500 text-sm transition-all shadow-inner"
                 oninput="handleSearchChange()">
          <button id="btnClearSearch" onclick="clearSearch()" class="absolute inset-y-0 right-0 pr-3.5 flex items-center text-slate-400 hover:text-slate-600 hidden">
            ✕
          </button>
        </div>

        <!-- 視圖與排序 -->
        <div class="flex items-center space-x-2 shrink-0">
          <!-- 排序選單 -->
          <select id="sortSelect" onchange="handleSortChange()" class="py-2.5 px-3 rounded-xl border border-slate-200 bg-white text-xs sm:text-sm font-medium text-slate-700 focus:outline-none focus:ring-2 focus:ring-rose-500/20">
            <option value="default">預設推薦 (依分區/縣市)</option>
            <option value="deadline">⏳ 期限優先 (即將截止先)</option>
            <option value="city">🗺️ 依縣市順序</option>
            <option value="name">🔤 依活動名稱</option>
          </select>

          <!-- 視圖切換按鈕組 -->
          <div class="flex p-1 bg-slate-100 rounded-xl border border-slate-200/80">
            <button id="btnViewGrid" onclick="setViewMode('grid')" title="卡片檢視" class="px-3 py-1.5 rounded-lg text-xs sm:text-sm font-semibold transition-all bg-white text-rose-600 shadow-xs">
              🎴 卡片
            </button>
            <button id="btnViewTable" onclick="setViewMode('table')" title="清單檢視" class="px-3 py-1.5 rounded-lg text-xs sm:text-sm font-medium transition-all text-slate-600 hover:text-slate-900">
              📋 清單
            </button>
          </div>
        </div>
      </div>

      <!-- 第二列：分區篩選標籤 -->
      <div class="flex flex-wrap items-center gap-2 pt-2 border-t border-slate-100">
        <span class="text-xs font-bold text-slate-500 mr-1 shrink-0">📍 分區：</span>
        <button onclick="setRegionFilter('ALL')" class="region-btn px-3 py-1.5 rounded-xl text-xs font-bold transition-all bg-rose-600 text-white shadow-xs" data-region="ALL">
          全部分區 (106)
        </button>
        <button onclick="setRegionFilter('全島通用')" class="region-btn px-3 py-1.5 rounded-xl text-xs font-medium transition-all bg-slate-100 text-slate-700 hover:bg-slate-200" data-region="全島通用">
          🌐 全島通用 (11)
        </button>
        <button onclick="setRegionFilter('北部')" class="region-btn px-3 py-1.5 rounded-xl text-xs font-medium transition-all bg-slate-100 text-slate-700 hover:bg-slate-200" data-region="北部">
          🏙️ 北部 (30)
        </button>
        <button onclick="setRegionFilter('中部')" class="region-btn px-3 py-1.5 rounded-xl text-xs font-medium transition-all bg-slate-100 text-slate-700 hover:bg-slate-200" data-region="中部">
          🏞️ 中部 (44)
        </button>
        <button onclick="setRegionFilter('南部')" class="region-btn px-3 py-1.5 rounded-xl text-xs font-medium transition-all bg-slate-100 text-slate-700 hover:bg-slate-200" data-region="南部">
          ☀️ 南部 (16)
        </button>
        <button onclick="setRegionFilter('東部')" class="region-btn px-3 py-1.5 rounded-xl text-xs font-medium transition-all bg-slate-100 text-slate-700 hover:bg-slate-200" data-region="東部">
          🌊 東部 (5)
        </button>
      </div>

      <!-- 第三列：縣市微篩選 (動態更新) -->
      <div id="cityContainer" class="flex flex-wrap items-center gap-1.5 text-xs text-slate-600">
        <span class="font-bold text-slate-500 mr-1 shrink-0">🏙️ 縣市：</span>
        <!-- 動態渲染縣市標籤 -->
      </div>

      <!-- 第四列：主題標籤快速過濾 -->
      <div class="flex flex-wrap items-center gap-1.5 pt-2 border-t border-slate-100">
        <span class="text-xs font-bold text-slate-500 mr-1 shrink-0">🏷️ 主題：</span>
        <button onclick="setTagFilter('ALL')" class="tag-btn px-2.5 py-1 rounded-lg text-xs font-bold transition-all bg-slate-800 text-white" data-tag="ALL">
          全部主題
        </button>
        <button onclick="setTagFilter('耶誕跨年')" class="tag-btn px-2.5 py-1 rounded-lg text-xs font-medium transition-all bg-emerald-50 text-emerald-700 border border-emerald-200 hover:bg-emerald-100" data-tag="耶誕跨年">
          🎄 耶誕跨年 (20)
        </button>
        <button onclick="setTagFilter('集章紀念')" class="tag-btn px-2.5 py-1 rounded-lg text-xs font-medium transition-all bg-blue-50 text-blue-700 border border-blue-200 hover:bg-blue-100" data-tag="集章紀念">
          📮 集章紀念 (34)
        </button>
        <button onclick="setTagFilter('主題樂園')" class="tag-btn px-2.5 py-1 rounded-lg text-xs font-medium transition-all bg-purple-50 text-purple-700 border border-purple-200 hover:bg-purple-100" data-tag="主題樂園">
          🎡 主題樂園 (16)
        </button>
        <button onclick="setTagFilter('藝文特展')" class="tag-btn px-2.5 py-1 rounded-lg text-xs font-medium transition-all bg-amber-50 text-amber-700 border border-amber-200 hover:bg-amber-100" data-tag="藝文特展">
          🎪 藝文特展 (28)
        </button>
        <button onclick="setTagFilter('快閃限定')" class="tag-btn px-2.5 py-1 rounded-lg text-xs font-medium transition-all bg-pink-50 text-pink-700 border border-pink-200 hover:bg-pink-100" data-tag="快閃限定">
          🛍️ 快閃限定 (12)
        </button>
        <button onclick="setTagFilter('好康優惠')" class="tag-btn px-2.5 py-1 rounded-lg text-xs font-medium transition-all bg-orange-50 text-orange-700 border border-orange-200 hover:bg-orange-100" data-tag="好康優惠">
          ☕ 好康優惠 (17)
        </button>
        <button onclick="setTagFilter('親子IP')" class="tag-btn px-2.5 py-1 rounded-lg text-xs font-medium transition-all bg-indigo-50 text-indigo-700 border border-indigo-200 hover:bg-indigo-100" data-tag="親子IP">
          👨‍👩‍👧 親子IP (16)
        </button>
        <button onclick="setStatusFilter('ending')" class="tag-btn px-2.5 py-1 rounded-lg text-xs font-medium transition-all bg-rose-50 text-rose-700 border border-rose-300 hover:bg-rose-100" data-tag="ending">
          🔥 11月底倒數 (28)
        </button>
      </div>

    </div>
  </section>

  <!-- 內容呈現區 -->
  <main class="max-w-7xl mx-auto w-full px-4 sm:px-6 lg:px-8 py-8 flex-1">
    <!-- 篩選結果狀態條 -->
    <div class="flex flex-wrap items-center justify-between gap-3 mb-5 text-sm text-slate-500">
      <div class="flex flex-wrap items-center gap-2">
        <span>找到符合條件的活動共 <span id="resultCount" class="font-bold text-rose-600 text-base">0</span> 檔</span>
        <span id="selectedDateBadge" class="hidden inline-flex items-center space-x-1.5 px-2.5 py-1 rounded-full bg-emerald-100 text-emerald-800 text-xs font-bold border border-emerald-300">
          <span>📅 <span id="selectedDateText"></span></span>
          <button onclick="clearCalendarDate()" class="ml-1 text-emerald-700 hover:text-rose-600 font-black">✕</button>
        </span>
        <span id="filterSummary" class="text-xs text-slate-400"></span>
      </div>
      <div class="flex items-center space-x-4">
        <label class="inline-flex items-center space-x-1.5 text-xs text-slate-600 cursor-pointer select-none">
          <input type="checkbox" id="chkShowExpired" onchange="toggleShowExpired()" class="rounded border-slate-300 text-rose-600 focus:ring-rose-500">
          <span>顯示已過期活動</span>
        </label>
        <button onclick="resetAllFilters()" class="text-xs text-slate-400 hover:text-rose-600 underline">重設所有篩選</button>
      </div>
    </div>

    <!-- 1. 卡片瀑布流模式 (Grid View) -->
    <div id="eventsGrid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
      <!-- 卡片由 JavaScript 動態渲染 -->
    </div>

    <!-- 2. 表格密集清單模式 (Table View) -->
    <div id="eventsTableContainer" class="hidden bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden">
      <div class="overflow-x-auto">
        <table class="min-w-full divide-y divide-slate-200 text-left text-sm">
          <thead class="bg-slate-50 text-xs font-bold text-slate-500 uppercase tracking-wider">
            <tr>
              <th scope="col" class="px-4 py-3.5 w-12 text-center">❤️</th>
              <th scope="col" class="px-4 py-3.5 w-24">縣市</th>
              <th scope="col" class="px-4 py-3.5">地點 / 活動名稱</th>
              <th scope="col" class="px-4 py-3.5 w-36">活動期間</th>
              <th scope="col" class="px-4 py-3.5">活動內容與特色</th>
              <th scope="col" class="px-4 py-3.5 w-32">備註</th>
              <th scope="col" class="px-4 py-3.5 w-28 text-center">動作</th>
            </tr>
          </thead>
          <tbody id="eventsTableBody" class="divide-y divide-slate-100 bg-white">
            <!-- 表格內容由 JS 動態渲染 -->
          </tbody>
        </table>
      </div>
    </div>

    <!-- 查無結果空狀態 -->
    <div id="emptyState" class="hidden text-center py-20 bg-white rounded-2xl border border-dashed border-slate-300 p-8">
      <span class="text-5xl">🔍</span>
      <h3 class="mt-3 text-lg font-bold text-slate-800">找不到符合條件的活動</h3>
      <p class="mt-1 text-sm text-slate-500">建議嘗試更換關鍵字、放寬縣市或清除主題標籤。</p>
      <button onclick="resetAllFilters()" class="mt-4 px-4 py-2 bg-rose-600 text-white text-xs font-semibold rounded-xl hover:bg-rose-700 shadow-sm transition-all">
        顯示全部 106 檔活動
      </button>
    </div>
  </main>

  <!-- 頁腳 -->
  <footer class="bg-white border-t border-slate-200/80 py-8 px-4 sm:px-6 lg:px-8 mt-auto no-print text-center text-xs text-slate-500">
    <div class="max-w-7xl mx-auto space-y-2">
      <p class="font-medium text-slate-700">
        2026 全台週末活動特搜與優惠展覽地圖 (臺灣親子與家庭週末出遊最佳指南)
      </p>
      <p>
        資料整理來源：<a href="https://pinje1225.pixnet.net/blog/posts/8230022556" target="_blank" class="text-rose-600 hover:underline font-semibold">17+PJ=一起品嚐咀嚼美好~17去玩吧! (Pinje / 新航媽)</a> ｜ 授權分享引用請註明原出處
      </p>
      <p class="text-slate-400">
        ※ 因活動資訊可能隨時調整，出發前建議點擊活動卡片之「官方情報」或網址再次確認。
      </p>
    </div>
  </footer>

  <!-- 幸運轉盤 / 隨機抽活動彈窗 Modal -->
  <div id="luckyModal" class="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4 hidden">
    <div class="bg-white rounded-3xl max-w-md w-full shadow-2xl border border-slate-200 overflow-hidden transform transition-all p-6 text-center space-y-4">
      <div class="text-4xl animate-bounce">🎲✨</div>
      <h3 class="text-xl font-bold text-slate-800">今天去哪裡？週末命運推薦！</h3>
      
      <div id="luckyContent" class="p-5 bg-gradient-to-br from-rose-50 to-amber-50 rounded-2xl border border-rose-200 text-left space-y-2">
        <!-- 抽籤內容由 JS 產生 -->
      </div>

      <div class="flex items-center justify-center space-x-3 pt-2">
        <button onclick="drawLuckyEvent()" class="px-4 py-2 rounded-xl bg-gradient-to-r from-purple-600 to-indigo-600 text-white font-semibold text-sm hover:shadow hover:scale-105 active:scale-95 transition-all flex items-center space-x-1">
          <span>🔄</span>
          <span>再抽一個</span>
        </button>
        <button onclick="closeLuckyModal()" class="px-4 py-2 rounded-xl border border-slate-300 text-slate-700 font-semibold text-sm hover:bg-slate-100 transition-all">
          關閉
        </button>
      </div>
    </div>
  </div>

  <!-- 門禁驗證彈窗 Modal (符合 GEMINI.md 安全準則，SHA-256 驗證) -->
  <div id="lockModal" class="fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4 hidden">
    <div class="bg-white rounded-3xl max-w-sm w-full shadow-2xl border border-slate-200 overflow-hidden p-6 text-center space-y-4">
      <div class="text-3xl">🔐</div>
      <h3 class="text-lg font-bold text-slate-800">研習專屬門禁防護</h3>
      <p class="text-xs text-slate-500 leading-relaxed">
        本站支援教學研習環境通行驗證。如需設定或重新上鎖，請輸入研習通行碼：
      </p>

      <input type="password" id="passcodeInput" placeholder="請輸入研習通行碼..." 
             class="w-full px-4 py-2.5 rounded-xl border border-slate-300 text-center font-mono tracking-widest text-sm focus:outline-none focus:ring-2 focus:ring-rose-500">
      
      <div id="passcodeError" class="text-xs text-rose-600 font-bold hidden">通行碼驗證不符，請重新確認</div>

      <div class="flex items-center justify-center space-x-3 pt-1">
        <button onclick="verifyPasscode()" class="px-4 py-2 rounded-xl bg-rose-600 text-white font-semibold text-sm hover:bg-rose-700 transition-all">
          驗證通過
        </button>
        <button onclick="closeLockModal()" class="px-4 py-2 rounded-xl border border-slate-300 text-slate-700 font-semibold text-sm hover:bg-slate-100 transition-all">
          返回
        </button>
      </div>
    </div>
  </div>

  <!-- QR碼與短網址分享視窗 -->
  <div id="shareModal" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-md w-full p-6 shadow-2xl border border-slate-200 relative text-center space-y-4">
      <button onclick="closeShareModal()" class="absolute right-4 top-4 text-slate-400 hover:text-slate-700 font-bold text-lg">✕</button>
      <h3 class="text-lg font-extrabold text-slate-900">📱 網站 QR 碼與短網址</h3>
      <p class="text-xs text-slate-500">手機掃描 QR 碼或點選複製短網址即可分享給親友</p>
      <div class="flex justify-center">
        <div class="p-3 bg-white rounded-2xl border-2 border-slate-100 shadow-sm">
          <img src="qrcode.png" alt="網站 QR Code" class="w-44 h-44 object-contain mx-auto">
        </div>
      </div>
      <div class="space-y-2.5 text-left text-xs">
        <div class="p-2.5 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between gap-2">
          <div class="truncate">
            <span class="font-bold text-indigo-600 block">主短網址 (TinyURL)</span>
            <a href="https://tinyurl.com/28uwfktl" target="_blank" class="text-slate-700 hover:underline">https://tinyurl.com/28uwfktl</a>
          </div>
          <button onclick="copyUrl('https://tinyurl.com/28uwfktl')" class="px-2.5 py-1 rounded-lg bg-indigo-600 text-white font-semibold hover:bg-indigo-700 shrink-0">複製</button>
        </div>
        <div class="p-2.5 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between gap-2">
          <div class="truncate">
            <span class="font-bold text-emerald-600 block">備用短網址 (is.gd)</span>
            <a href="https://is.gd/L3IjRi" target="_blank" class="text-slate-700 hover:underline">https://is.gd/L3IjRi</a>
          </div>
          <button onclick="copyUrl('https://is.gd/L3IjRi')" class="px-2.5 py-1 rounded-lg bg-emerald-600 text-white font-semibold hover:bg-emerald-700 shrink-0">複製</button>
        </div>
        <div class="p-2.5 rounded-xl bg-slate-50 border border-slate-200 flex items-center justify-between gap-2">
          <div class="truncate">
            <span class="font-bold text-slate-500 block">完整官方網址</span>
            <span class="text-slate-600">https://yaoshuchin.github.io/1151129-weekend-events/</span>
          </div>
          <button onclick="copyUrl('https://yaoshuchin.github.io/1151129-weekend-events/')" class="px-2.5 py-1 rounded-lg bg-slate-700 text-white font-semibold hover:bg-slate-800 shrink-0">複製</button>
        </div>
      </div>
    </div>
  </div>

  <!-- 核心資料集與應用程式腳本 -->
  <script>
    // 取得瀏覽器實際今日日期 (YYYY-MM-DD)
    function getActualTodayStr() {{
      const d = new Date();
      return `${{d.getFullYear()}}-${{String(d.getMonth() + 1).padStart(2, '0')}}-${{String(d.getDate()).padStart(2, '0')}}`;
    }}

    function isItemExpired(item, todayStr) {{
      if (!item.end_date || item.end_date === '2099-12-31') return false;
      return item.end_date < todayStr;
    }}

    // 內嵌全部活動資料
    window.RAW_EVENTS = {events_json_str};

    // 應用狀態
    const state = {{
      events: window.RAW_EVENTS,
      filteredEvents: window.RAW_EVENTS,
      searchKeyword: '',
      currentRegion: 'ALL',
      currentCity: 'ALL',
      currentTag: 'ALL',
      statusFilter: 'ALL',
      sortMode: 'default',
      viewMode: 'grid',
      onlyFavorites: false,
      hideExpired: true,
      selectedDate: '',
      calYear: new Date().getFullYear(),
      calMonth: new Date().getMonth() + 1,
      favorites: JSON.parse(localStorage.getItem('weekend_events_favs') || '[]')
    }};

    // SHA-256 門禁比對雜湊值 (符合 GEMINI.md 規範)
    const TARGET_HASH = '5cae49b1fea5b5b969cdc931b8338968940c92309aa2339360cdd5c77be4a4ff';

    // 初始化
    document.addEventListener('DOMContentLoaded', () => {{
      initCityFilter();
      updateFavoriteBadge();
      renderCalendar();
      applyFilters();
      // 點擊外部關閉月曆下拉面板
      document.addEventListener('click', (e) => {{
        const calWrap = document.getElementById('calendarDropdown');
        const calBtn = document.getElementById('btnCalendarToggle');
        if (calWrap && !calWrap.classList.contains('hidden')) {{
          if (!calWrap.contains(e.target) && !calBtn.contains(e.target)) {{
            calWrap.classList.add('hidden');
          }}
        }}
      }});
    }});

    // 取得所有唯一縣市清單
    function initCityFilter() {{
      renderCityPills();
    }}

    function renderCityPills() {{
      const container = document.getElementById('cityContainer');
      const todayStr = getActualTodayStr();
      let availableCities = new Set();
      state.events.forEach(e => {{
        if (state.hideExpired && isItemExpired(e, todayStr)) return;
        if (state.currentRegion === 'ALL' || e.region === state.currentRegion) {{
          availableCities.add(e.city);
        }}
      }});

      const sortedCities = Array.from(availableCities).sort();

      let html = `<span class="font-bold text-slate-500 mr-1 shrink-0">🏙️ 縣市：</span>`;
      html += `<button onclick="setCityFilter('ALL')" class="city-pill px-2.5 py-1 rounded-lg text-xs font-semibold transition-all ${{state.currentCity === 'ALL' ? 'bg-slate-700 text-white' : 'bg-slate-100 text-slate-600 hover:bg-slate-200'}}" data-city="ALL">不限縣市</button>`;
      
      sortedCities.forEach(city => {{
        const count = state.events.filter(e => e.city === city && (!state.hideExpired || !isItemExpired(e, todayStr))).length;
        const active = state.currentCity === city;
        html += `<button onclick="setCityFilter('${{city}}')" class="city-pill px-2.5 py-1 rounded-lg text-xs font-medium transition-all ${{active ? 'bg-rose-600 text-white' : 'bg-slate-100 text-slate-600 hover:bg-slate-200'}}" data-city="${{city}}">${{city}} (${{count}})</button>`;
      }});

      container.innerHTML = html;
    }}

    // 搜尋與篩選邏輯
    function handleSearchChange() {{
      const val = document.getElementById('searchInput').value.trim();
      state.searchKeyword = val;
      const clearBtn = document.getElementById('btnClearSearch');
      if (val) {{
        clearBtn.classList.remove('hidden');
      }} else {{
        clearBtn.classList.add('hidden');
      }}
      applyFilters();
    }}

    function clearSearch() {{
      document.getElementById('searchInput').value = '';
      state.searchKeyword = '';
      document.getElementById('btnClearSearch').classList.add('hidden');
      applyFilters();
    }}

    function setRegionFilter(region) {{
      state.currentRegion = region;
      state.currentCity = 'ALL';

      document.querySelectorAll('.region-btn').forEach(btn => {{
        if (btn.dataset.region === region) {{
          btn.className = 'region-btn px-3 py-1.5 rounded-xl text-xs font-bold transition-all bg-rose-600 text-white shadow-xs';
        }} else {{
          btn.className = 'region-btn px-3 py-1.5 rounded-xl text-xs font-medium transition-all bg-slate-100 text-slate-700 hover:bg-slate-200';
        }}
      }});

      renderCityPills();
      applyFilters();
    }}

    function setCityFilter(city) {{
      state.currentCity = city;
      renderCityPills();
      applyFilters();
    }}

    function setTagFilter(tag) {{
      state.currentTag = tag;
      state.statusFilter = 'ALL';

      document.querySelectorAll('.tag-btn').forEach(btn => {{
        if (btn.dataset.tag === tag) {{
          btn.classList.add('ring-2', 'ring-slate-800', 'font-bold');
        }} else {{
          btn.classList.remove('ring-2', 'ring-slate-800', 'font-bold');
        }}
      }});

      applyFilters();
    }}

    function setStatusFilter(status) {{
      state.statusFilter = status;
      state.currentTag = 'ALL';

      document.querySelectorAll('.tag-btn').forEach(btn => {{
        if (btn.dataset.tag === status) {{
          btn.classList.add('ring-2', 'ring-rose-600', 'font-bold');
        }} else {{
          btn.classList.remove('ring-2', 'ring-slate-800', 'ring-rose-600', 'font-bold');
        }}
      }});

      applyFilters();
    }}

    function handleSortChange() {{
      state.sortMode = document.getElementById('sortSelect').value;
      applyFilters();
    }}

    function toggleFavoriteFilter() {{
      state.onlyFavorites = !state.onlyFavorites;
      const btn = document.getElementById('btnFavoriteToggle');
      if (state.onlyFavorites) {{
        btn.classList.remove('bg-rose-50', 'text-rose-700');
        btn.classList.add('bg-rose-600', 'text-white');
      }} else {{
        btn.classList.add('bg-rose-50', 'text-rose-700');
        btn.classList.remove('bg-rose-600', 'text-white');
      }}
      applyFilters();
    }}

    function toggleShowExpired() {{
      state.hideExpired = !document.getElementById('chkShowExpired').checked;
      renderCityPills();
      renderCalendar();
      applyFilters();
    }}

    // 右上方月曆檢索功能
    function toggleCalendarPanel() {{
      const panel = document.getElementById('calendarDropdown');
      panel.classList.toggle('hidden');
      if (!panel.classList.contains('hidden')) {{
        renderCalendar();
      }}
    }}

    function changeCalendarMonth(delta) {{
      state.calMonth += delta;
      if (state.calMonth > 12) {{
        state.calMonth = 1;
        state.calYear += 1;
      }} else if (state.calMonth < 1) {{
        state.calMonth = 12;
        state.calYear -= 1;
      }}
      renderCalendar();
    }}

    function dateHasEvents(dateStr, todayStr) {{
      return state.events.some(item => {{
        if (state.hideExpired && isItemExpired(item, todayStr)) return false;
        const s = item.start_date || '2026-11-01';
        const e = item.end_date || '2099-12-31';
        return s <= dateStr && dateStr <= e;
      }});
    }}

    function renderCalendar() {{
      const y = state.calYear;
      const m = state.calMonth;
      document.getElementById('calendarMonthTitle').textContent = `${{y}}年 ${{m}}月`;
      const grid = document.getElementById('calendarDaysGrid');
      const firstDay = new Date(y, m - 1, 1).getDay();
      const daysInMonth = new Date(y, m, 0).getDate();
      const todayStr = getActualTodayStr();

      let html = '';
      for (let i = 0; i < firstDay; i++) {{
        html += '<div></div>';
      }}
      for (let d = 1; d <= daysInMonth; d++) {{
        const dateStr = `${{y}}-${{String(m).padStart(2, '0')}}-${{String(d).padStart(2, '0')}}`;
        const isToday = (dateStr === todayStr);
        const isSelected = (dateStr === state.selectedDate);
        const hasEvt = dateHasEvents(dateStr, todayStr);

        let cls = 'relative py-1.5 rounded-lg font-medium transition-all flex flex-col items-center justify-center ';
        if (isSelected) {{
          cls += 'bg-emerald-600 text-white font-bold shadow-sm';
        }} else if (isToday) {{
          cls += 'bg-rose-50 text-rose-700 font-bold border border-rose-300 hover:bg-rose-100';
        }} else {{
          cls += 'hover:bg-slate-100 text-slate-700';
        }}

        const dot = hasEvt ? `<span class="w-1.5 h-1.5 rounded-full mt-0.5 ${{isSelected ? 'bg-white' : 'bg-emerald-500'}}"></span>` : `<span class="w-1.5 h-1.5 mt-0.5"></span>`;
        html += `<button onclick="selectCalendarDate('${{dateStr}}')" class="${{cls}}"><span>${{d}}</span>${{dot}}</button>`;
      }}
      grid.innerHTML = html;
    }}

    function selectCalendarDate(dateStr) {{
      state.selectedDate = dateStr;
      document.getElementById('calendarBtnLabel').textContent = dateStr.slice(5).replace('-', '/');
      document.getElementById('selectedDateText').textContent = `檢索日期：${{dateStr}}`;
      document.getElementById('selectedDateBadge').classList.remove('hidden');
      document.getElementById('calendarDropdown').classList.add('hidden');
      renderCalendar();
      applyFilters();
    }}

    function selectCalendarToday() {{
      const todayStr = getActualTodayStr();
      const now = new Date();
      state.calYear = now.getFullYear();
      state.calMonth = now.getMonth() + 1;
      selectCalendarDate(todayStr);
    }}

    function clearCalendarDate() {{
      state.selectedDate = '';
      document.getElementById('calendarBtnLabel').textContent = '月曆查活動';
      document.getElementById('selectedDateBadge').classList.add('hidden');
      renderCalendar();
      applyFilters();
    }}

    function openShareModal() {{
      document.getElementById('shareModal').classList.remove('hidden');
    }}

    function closeShareModal() {{
      document.getElementById('shareModal').classList.add('hidden');
    }}

    function copyUrl(url) {{
      navigator.clipboard.writeText(url).then(() => {{
        showToast('已複製網址：' + url);
      }});
    }}

    function resetAllFilters() {{
      state.searchKeyword = '';
      state.currentRegion = 'ALL';
      state.currentCity = 'ALL';
      state.currentTag = 'ALL';
      state.statusFilter = 'ALL';
      state.onlyFavorites = false;
      state.sortMode = 'default';
      state.selectedDate = '';
      state.hideExpired = true;

      document.getElementById('searchInput').value = '';
      document.getElementById('btnClearSearch').classList.add('hidden');
      document.getElementById('sortSelect').value = 'default';
      document.getElementById('chkShowExpired').checked = false;
      document.getElementById('calendarBtnLabel').textContent = '月曆查活動';
      document.getElementById('selectedDateBadge').classList.add('hidden');

      const favBtn = document.getElementById('btnFavoriteToggle');
      favBtn.classList.add('bg-rose-50', 'text-rose-700');
      favBtn.classList.remove('bg-rose-600', 'text-white');

      renderCalendar();
      setRegionFilter('ALL');
      setTagFilter('ALL');
    }}

    // 核心資料過濾與排序
    function applyFilters() {{
      const todayStr = getActualTodayStr();
      let result = state.events.filter(item => {{
        const expired = isItemExpired(item, todayStr);
        if (state.hideExpired && expired) {{
          return false;
        }}

        if (state.selectedDate) {{
          const s = item.start_date || '2026-11-01';
          const e = item.end_date || '2099-12-31';
          if (!(s <= state.selectedDate && state.selectedDate <= e)) {{
            return false;
          }}
        }}

        if (state.onlyFavorites && !state.favorites.includes(item.id)) {{
          return false;
        }}

        if (state.currentRegion !== 'ALL' && item.region !== state.currentRegion) {{
          return false;
        }}

        if (state.currentCity !== 'ALL' && item.city !== state.currentCity) {{
          return false;
        }}

        if (state.currentTag !== 'ALL' && !item.tags.includes(state.currentTag)) {{
          return false;
        }}

        if (state.statusFilter === 'ending' && !item.status.includes('即將結束')) {{
          return false;
        }}

        if (state.searchKeyword) {{
          const terms = state.searchKeyword.toLowerCase().split(/\\s+/);
          const fullText = `${{item.city}} ${{item.region}} ${{item.title}} ${{item.content}} ${{item.note}} ${{item.tags.join(' ')}}`.toLowerCase();
          for (let term of terms) {{
            if (term && !fullText.includes(term)) {{
              return false;
            }}
          }}
        }}

        return true;
      }});

      if (state.sortMode === 'deadline') {{
        result.sort((a, b) => (a.end_date || '').localeCompare(b.end_date || ''));
      }} else if (state.sortMode === 'city') {{
        result.sort((a, b) => a.city.localeCompare(b.city, 'zh-TW'));
      }} else if (state.sortMode === 'name') {{
        result.sort((a, b) => a.title.localeCompare(b.title, 'zh-TW'));
      }} else {{
        // 預設依活動時序先後順序排列 (先過期/11月活動，再12月至2027年)
        result.sort((a, b) => {{
          const aEnd = a.end_date || '';
          const bEnd = b.end_date || '';
          if (aEnd !== bEnd) return aEnd.localeCompare(bEnd);
          return (a.start_date || '').localeCompare(b.start_date || '');
        }});
      }}

      state.filteredEvents = result;

      document.getElementById('resultCount').textContent = result.length;
      const emptyState = document.getElementById('emptyState');
      const grid = document.getElementById('eventsGrid');
      const table = document.getElementById('eventsTableContainer');

      if (result.length === 0) {{
        emptyState.classList.remove('hidden');
        grid.classList.add('hidden');
        table.classList.add('hidden');
      }} else {{
        emptyState.classList.add('hidden');
        if (state.viewMode === 'grid') {{
          grid.classList.remove('hidden');
          table.classList.add('hidden');
          renderGridView(result);
        }} else {{
          grid.classList.add('hidden');
          table.classList.remove('hidden');
          renderTableView(result);
        }}
      }}
    }}

    // 渲染卡片視圖
    function renderGridView(events) {{
      const container = document.getElementById('eventsGrid');
      const todayStr = getActualTodayStr();
      let html = '';

      events.forEach(item => {{
        const isFav = state.favorites.includes(item.id);
        const expired = isItemExpired(item, todayStr);

        let statusBadge = '';
        if (expired) {{
          statusBadge = `<span class="px-2 py-0.5 rounded-full text-xs font-bold bg-slate-500 text-white shadow-xs">⌛ 已截止</span>`;
        }} else if (item.dec_status && item.dec_status.includes('跨年')) {{
          statusBadge = `<span class="px-2 py-0.5 rounded-full text-xs font-bold bg-purple-600 text-white shadow-xs">🎆 跨年檔期</span>`;
        }} else if (item.dec_status && item.dec_status.includes('常態')) {{
          statusBadge = `<span class="px-2 py-0.5 rounded-full text-xs font-medium bg-slate-200 text-slate-700">📌 常態展演</span>`;
        }} else {{
          statusBadge = `<span class="px-2 py-0.5 rounded-full text-xs font-bold bg-emerald-600 text-white shadow-xs">🌟 進行中</span>`;
        }}

        let tagPills = item.tags.map(t => {{
          let colorClass = 'bg-slate-100 text-slate-600';
          if (t === '耶誕跨年') colorClass = 'bg-emerald-50 text-emerald-700 border border-emerald-200';
          if (t === '集章紀念') colorClass = 'bg-blue-50 text-blue-700 border border-blue-200';
          if (t === '主題樂園') colorClass = 'bg-purple-50 text-purple-700 border border-purple-200';
          if (t === '藝文特展') colorClass = 'bg-amber-50 text-amber-700 border border-amber-200';
          if (t === '好康優惠') colorClass = 'bg-orange-50 text-orange-700 border border-orange-200';
          if (t === '快閃限定') colorClass = 'bg-pink-50 text-pink-700 border border-pink-200';
          return `<span class="px-2 py-0.5 rounded-md text-[11px] font-medium ${{colorClass}}">${{t}}</span>`;
        }}).join('');

        let noteHtml = item.note ? `<div class="mt-2.5 px-2.5 py-1.5 rounded-lg bg-amber-50 border border-amber-200/80 text-amber-900 text-xs flex items-center space-x-1.5"><span class="text-amber-600 font-bold shrink-0">💡 備註：</span><span>${{escapeHtml(item.note)}}</span></div>` : '';

        const mapQuery = encodeURIComponent(`${{item.city}} ${{item.title}}`);
        const mapUrl = `https://www.google.com/maps/search/?api=1&query=${{mapQuery}}`;
        const calTitle = encodeURIComponent(`【週末出遊】${{item.title}}`);
        const calDetails = encodeURIComponent(`活動：${{item.title}}\\n期間：${{item.period}}\\n內容：${{item.content}}\\n備註：${{item.note}}\\n官方連結：${{item.link || '無'}}`);
        const calLocation = encodeURIComponent(`${{item.city}} ${{item.title}}`);
        const calUrl = `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${{calTitle}}&details=${{calDetails}}&location=${{calLocation}}`;

        html += `
          <div class="card-item ${{expired ? 'bg-slate-100/90 border-slate-300 opacity-75' : 'bg-white border-slate-200/90'}} rounded-2xl border shadow-xs hover:shadow-md hover:border-slate-300 transition-all flex flex-col justify-between overflow-hidden relative group">
            
            <div class="p-5 pb-3">
              <div class="flex items-start justify-between gap-2 mb-2">
                <div class="flex items-center flex-wrap gap-1.5">
                  <span class="px-2.5 py-0.5 rounded-full text-xs font-black bg-slate-900 text-white">${{item.city}}</span>
                  ${{statusBadge}}
                </div>
                
                <button onclick="toggleFavorite(${{item.id}})" title="加入我的收藏" class="p-1.5 rounded-full hover:bg-slate-100 transition-all text-lg leading-none shrink-0">
                  ${{isFav ? '❤️' : '🤍'}}
                </button>
              </div>

              <h3 class="text-base font-bold ${{expired ? 'text-slate-500' : 'text-slate-900 group-hover:text-rose-600'}} transition-colors line-clamp-2 leading-snug">
                ${{item.link ? `<a href="${{item.link}}" target="_blank" class="hover:underline flex items-center justify-between"><span>${{escapeHtml(item.title)}}</span><span class="text-xs text-rose-500 font-normal ml-1 shrink-0">🔗情報</span></a>` : escapeHtml(item.title)}}
              </h3>

              <div class="mt-2 flex items-center text-xs font-semibold ${{expired ? 'text-slate-500 bg-slate-200/80' : 'text-rose-600 bg-rose-50/80'}} px-2.5 py-1 rounded-lg w-fit">
                <span class="mr-1.5">📅</span>
                <span>期間：${{escapeHtml(item.period)}}</span>
              </div>

              <p class="mt-3 text-xs sm:text-sm text-slate-600 leading-relaxed">
                ${{escapeHtml(item.content)}}
              </p>

              ${{noteHtml}}

              <div class="mt-3 flex flex-wrap gap-1">
                ${{tagPills}}
              </div>
            </div>

            <div class="px-5 py-3 bg-slate-50 border-t border-slate-100 flex items-center justify-between text-xs text-slate-600 mt-2">
              <div class="flex items-center space-x-3">
                <a href="${{mapUrl}}" target="_blank" class="flex items-center space-x-1 text-slate-600 hover:text-blue-600 hover:underline">
                  <span>📍</span>
                  <span>導航</span>
                </a>
                <a href="${{calUrl}}" target="_blank" class="flex items-center space-x-1 text-slate-600 hover:text-emerald-600 hover:underline">
                  <span>📆</span>
                  <span>加日曆</span>
                </a>
                <button onclick="copySingleEventText(${{item.id}})" class="flex items-center space-x-1 text-slate-600 hover:text-slate-900">
                  <span>📋</span>
                  <span>複製</span>
                </button>
              </div>

              ${{item.link ? `<a href="${{item.link}}" target="_blank" class="inline-flex items-center px-2.5 py-1 rounded-lg bg-rose-600 text-white font-medium text-xs hover:bg-rose-700 shadow-xs transition-all">前往情報 ↗</a>` : `<span class="text-slate-400 text-[11px]">現場活動</span>`}}
            </div>

          </div>
        `;
      }});

      container.innerHTML = html;
    }}

    // 渲染表格視圖
    function renderTableView(events) {{
      const tbody = document.getElementById('eventsTableBody');
      const todayStr = getActualTodayStr();
      let html = '';

      events.forEach(item => {{
        const isFav = state.favorites.includes(item.id);
        const expired = isItemExpired(item, todayStr);
        const mapUrl = `https://www.google.com/maps/search/?api=1&query=${{encodeURIComponent(item.city + ' ' + item.title)}}`;

        html += `
          <tr class="${{expired ? 'bg-slate-100/80 text-slate-500 hover:bg-slate-200/60' : 'hover:bg-slate-50/80'}} transition-colors">
            <td class="px-4 py-3 text-center">
              <button onclick="toggleFavorite(${{item.id}})" class="hover:scale-110 transition-transform">${{isFav ? '❤️' : '🤍'}}</button>
            </td>
            <td class="px-4 py-3 whitespace-nowrap">
              <span class="px-2 py-0.5 rounded-full text-xs font-bold bg-slate-800 text-white">${{item.city}}</span>
            </td>
            <td class="px-4 py-3 font-semibold text-slate-900">
              ${{item.link ? `<a href="${{item.link}}" target="_blank" class="text-rose-600 hover:underline">${{escapeHtml(item.title)}} 🔗</a>` : escapeHtml(item.title)}}
            </td>
            <td class="px-4 py-3 text-xs text-rose-600 font-bold whitespace-nowrap">
              ${{escapeHtml(item.period)}}
            </td>
            <td class="px-4 py-3 text-xs text-slate-600 max-w-xs">
              ${{escapeHtml(item.content)}}
            </td>
            <td class="px-4 py-3 text-xs text-amber-700">
              ${{escapeHtml(item.note)}}
            </td>
            <td class="px-4 py-3 text-center whitespace-nowrap">
              <div class="flex items-center justify-center space-x-2 text-xs">
                <a href="${{mapUrl}}" target="_blank" class="text-blue-600 hover:underline">📍地圖</a>
                <button onclick="copySingleEventText(${{item.id}})" class="text-slate-600 hover:text-slate-900">📋複製</button>
              </div>
            </td>
          </tr>
        `;
      }});

      tbody.innerHTML = html;
    }}

    function setViewMode(mode) {{
      state.viewMode = mode;
      const btnGrid = document.getElementById('btnViewGrid');
      const btnTable = document.getElementById('btnViewTable');

      if (mode === 'grid') {{
        btnGrid.className = 'px-3 py-1.5 rounded-lg text-xs sm:text-sm font-semibold transition-all bg-white text-rose-600 shadow-xs';
        btnTable.className = 'px-3 py-1.5 rounded-lg text-xs sm:text-sm font-medium transition-all text-slate-600 hover:text-slate-900';
      }} else {{
        btnTable.className = 'px-3 py-1.5 rounded-lg text-xs sm:text-sm font-semibold transition-all bg-white text-rose-600 shadow-xs';
        btnGrid.className = 'px-3 py-1.5 rounded-lg text-xs sm:text-sm font-medium transition-all text-slate-600 hover:text-slate-900';
      }}

      applyFilters();
    }}

    function toggleFavorite(id) {{
      const idx = state.favorites.indexOf(id);
      if (idx > -1) {{
        state.favorites.splice(idx, 1);
      }} else {{
        state.favorites.push(id);
      }}
      localStorage.setItem('weekend_events_favs', JSON.stringify(state.favorites));
      updateFavoriteBadge();
      applyFilters();
    }}

    function updateFavoriteBadge() {{
      const badge = document.getElementById('favCountBadge');
      badge.textContent = state.favorites.length;
    }}

    function copySingleEventText(id) {{
      const item = state.events.find(e => e.id === id);
      if (!item) return;
      const text = `【${{item.city}}】${{item.title}}\\n📅 期間：${{item.period}}\\n✨ 內容：${{item.content}}\\n${{item.note ? '💡 備註：' + item.note + '\\n' : ''}}${{item.link ? '🔗 網址：' + item.link : ''}}`;
      navigator.clipboard.writeText(text).then(() => {{
        showToast('已複製活動資訊至剪貼簿！');
      }});
    }}

    function copySelectedPlanText() {{
      if (state.favorites.length === 0) {{
        alert('您目前尚未收藏任何活動！請先點擊活動卡片右上角的愛心 ❤️ 收藏想去的活動。');
        return;
      }}

      const favEvents = state.events.filter(e => state.favorites.includes(e.id));
      let text = `🧭 2026 週末出遊行程願望清單 (共 ${{favEvents.length}} 項)：\\n-----------------------------\\n`;
      favEvents.forEach((item, index) => {{
        text += `${{index + 1}}. [${{item.city}}] ${{item.title}}\\n   📅 期間：${{item.period}}\\n   ✨ 內容：${{item.content}}\\n   ${{item.note ? '💡 備註：' + item.note + '\\n' : ''}}${{item.link ? '🔗 網址：' + item.link + '\\n' : ''}}\\n`;
      }});
      text += `-----------------------------\\n資料來源：17+PJ 週末活動特搜 (全台 106 檔活動地圖)`;

      navigator.clipboard.writeText(text).then(() => {{
        alert(`已成功複製 ${{favEvents.length}} 筆收藏行程！您可以直接貼到 LINE 群組與親友討論出遊囉！`);
      }});
    }}

    function openLuckyModal() {{
      drawLuckyEvent();
      document.getElementById('luckyModal').classList.remove('hidden');
    }}

    function closeLuckyModal() {{
      document.getElementById('luckyModal').classList.add('hidden');
    }}

    function drawLuckyEvent() {{
      const list = state.filteredEvents.length > 0 ? state.filteredEvents : state.events;
      const randomItem = list[Math.floor(Math.random() * list.length)];
      
      const content = document.getElementById('luckyContent');
      content.innerHTML = `
        <div class="flex items-center space-x-2">
          <span class="px-2 py-0.5 rounded-full text-xs font-bold bg-slate-900 text-white">${{randomItem.city}}</span>
          <span class="text-xs text-rose-600 font-bold">${{randomItem.period}}</span>
        </div>
        <h4 class="text-lg font-black text-slate-900 mt-1">${{escapeHtml(randomItem.title)}}</h4>
        <p class="text-xs text-slate-700 leading-relaxed">${{escapeHtml(randomItem.content)}}</p>
        ${{randomItem.note ? `<div class="text-[11px] text-amber-800 bg-amber-100/70 p-1.5 rounded">💡 ${{escapeHtml(randomItem.note)}}</div>` : ''}}
        <div class="pt-2 flex items-center justify-between text-xs">
          <a href="https://www.google.com/maps/search/?api=1&query=${{encodeURIComponent(randomItem.city + ' ' + randomItem.title)}}" target="_blank" class="text-blue-600 font-semibold hover:underline">📍 立即導航</a>
          ${{randomItem.link ? `<a href="${{randomItem.link}}" target="_blank" class="text-rose-600 font-semibold hover:underline">前往官方情報 ↗</a>` : ''}}
        </div>
      `;
    }}

    function toggleLockModal() {{
      document.getElementById('passcodeInput').value = '';
      document.getElementById('passcodeError').classList.add('hidden');
      document.getElementById('lockModal').classList.remove('hidden');
    }}

    function closeLockModal() {{
      document.getElementById('lockModal').classList.add('hidden');
    }}

    async function sha256(str) {{
      const buffer = new TextEncoder().encode(str);
      const hashBuffer = await crypto.subtle.digest('SHA-256', buffer);
      const hashArray = Array.from(new Uint8Array(hashBuffer));
      return hashArray.map(b => b.toString(16).padStart(2, '0')).join('');
    }}

    async function verifyPasscode() {{
      const input = document.getElementById('passcodeInput').value.trim();
      const hash = await sha256(input);
      if (hash === TARGET_HASH) {{
        document.getElementById('lockIcon').textContent = '🔒';
        closeLockModal();
        showToast('研習專屬門禁通行驗證成功！');
      }} else {{
        document.getElementById('passcodeError').classList.remove('hidden');
      }}
    }}

    function showToast(msg) {{
      const toast = document.createElement('div');
      toast.className = 'fixed bottom-6 right-6 z-50 bg-slate-900 text-white text-xs font-semibold px-4 py-2.5 rounded-xl shadow-lg border border-slate-700 flex items-center space-x-2 animate-bounce';
      toast.innerHTML = `<span>✅</span><span>${{msg}}</span>`;
      document.body.appendChild(toast);
      setTimeout(() => {{
        toast.remove();
      }}, 2500);
    }}

    function escapeHtml(str) {{
      if (!str) return '';
      return String(str)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#039;');
    }}
  </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print('Generated index.html successfully! File size:', len(html_content))
