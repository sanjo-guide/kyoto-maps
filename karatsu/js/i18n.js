/* Page texts in Japanese and English.
   Toshi 個人のマップ。唐津と呼子（福岡から日帰り）。写真はオーナーの写真（2022〜2025年）と、呼子の朝市・七ツ釜・曳山展示場は Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：late＝9時ごろに出発（data/routes/karatsu.json）、early＝早めに出発・朝市から（karatsu-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/karatsu.json の sources）。直すときはこのファイルを直接直してよい */
window.KARATSU_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "唐津と呼子 福岡から日帰り Karatsu MAP",
    "titleMain": "唐津と呼子",
    "titleSub": "Karatsu & Yobuko, a day trip from Fukuoka",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。電車の時刻は平日と土日祝で違うので、両方書いてあります。点線は順番を示す線で、実際の道ではありません。",
    "back": "一覧",
    "close": "閉じる",
    "showAll": "全体を表示",
    "seeDetails": "詳しく見る",
    "prevPhoto": "前の写真",
    "nextPhoto": "次の写真",
    "suggested": "おすすめの時間：",
    "suggestedLabel": "めやすの時間",
    "gmapsOne": "Googleマップで開く",
    "gmapsMany": "Googleマップ：",
    "copy": "このスポットのリンクをコピー",
    "copied": "コピーしました",
    "spot1Howto": "このマップの使い方を見る",
    "credit": "写真・文章：Toshi（呼子の朝市・七ツ釜・曳山展示場の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "pay": "支払い",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや唐津観光協会、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
    "unchecked": "{d}の時点で、公式サイトでは確認できなかった情報です（要確認）。行く前に最新の情報を確かめてください。",
    "checkedDate": "2026年11月29日",
    "noticeHead": "お知らせ",
    "more": "詳しく",
    "linkKinds": {
      "official": "公式サイト",
      "timetable": "時刻表",
      "info": "案内"
    },
    "nextRoute": "次のスポットへの行き方",
    "locate": "現在地",
    "locating": "現在地を探しています…",
    "locateErr": "現在地を取得できませんでした。端末の位置情報の設定を確認してください。",
    "visitOff": "行ったら印を付ける",
    "visitOn": "行った！",
    "progress": "{n} / {t} か所 行った",
    "reset": "リセット",
    "resetAsk": "もう一度押すと、行った印をすべて消します",
    "modeAria": "回り方",
    "modeAll": "全部回る",
    "modePick": "選んで回る",
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。博多・天神、唐津駅とバス乗り場、帰りの電車は、どの組み合わせでも入ります。",
    "pickCount": "選んだ場所 {n}か所 ・ ルート全体 {t}か所（全員共通の場所を含む）",
    "pickEmpty": "まだ選んでいません。下の一覧から、行きたい場所を選んでください。",
    "pickAll": "すべて選ぶ",
    "pickNone": "すべて外す",
    "pickOff": "行きたい",
    "pickOn": "行く",
    "autoTag": "全員共通",
    "autoOff": "今回は通りません",
    "seasonHead": "季節営業の可能性",
    "hintHead": "あなたのルートでは",
    "swCourse": "出発の時間",
    "courseAria": "出発の時間",
    "courseLate": "9時ごろに出発",
    "courseEarly": "早めに出発\n朝市から",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・バス・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、各施設の公式サイト・唐津観光協会と乗換案内（12月3日・5日・6日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "出発の時間を選ぶ",
          "text": "一覧の上のボタンで「9時ごろに出発」と「早めに出発（朝市から）」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。遊覧船・風の見える丘・曳山展示場・虹の松原・KARAE TABLE は「行きたい」を押すと足せます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、現金のみ・休みの曜日・最終入店など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "呼子のいかの活き造り",
      "favText": "河太郎 呼子店。食べ終わったゲソは天ぷらにしてもらえます（2024年9月）。",
      "favPhoto": [
        "kawataro",
        0
      ],
      "dealsLead": "電車は博多→唐津が片道1,290円、呼子へのバスは片道850円（どちらも交通系ICカード可）。唐津城は500円、旧唐津銀行と唐津神社は無料です。",
      "deals": [
        {
          "name": "地下鉄・JR 博多→唐津",
          "price": "1,290円",
          "text": "乗り換えなし（筑前前原で乗り換える電車も）。天神からも同じ電車。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "昭和バス 唐津（大手口）→呼子",
          "price": "850円",
          "text": "30分。2026年10月1日からの運賃。降りるときに払います。",
          "url": "https://www.showa-bus.jp/wp-content/uploads/2026/09/yobuko20261001.pdf"
        },
        {
          "name": "唐津城 天守閣",
          "price": "500円",
          "text": "小中学生250円。坂の下のエレベーターは片道100円。",
          "url": "https://www.karatsu-kankou.jp/history_and_culture/detail/181/HistoryAndCulture"
        },
        {
          "name": "七ツ釜遊覧船 イカ丸",
          "price": "2,200円",
          "text": "40分。小学生1,100円。12〜3月は水曜休み。",
          "url": "https://www.marinepal-yobuko.co.jp/ikamaru.html"
        },
        {
          "name": "曳山展示場",
          "price": "310円",
          "text": "小中学生150円。最終入館16:40。",
          "url": "https://www.city.karatsu.lg.jp/page/1225.html"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（呼子の朝市・七ツ釜・曳山展示場は、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "福岡から日帰り（9時ごろに出発）",
        "h1": "透き通ったイカを港の店で。午後は海に突き出た山の上の唐津城へ。",
        "lead": "呼子（よぶこ）の港の店で、いかの活き造り。食べ終わったゲソは天ぷらに。唐津に戻って、赤レンガの旧唐津銀行、白い大鳥居の唐津神社、海に突き出た山の上の唐津城から虹の松原を見渡し、夕方は木造3階建ての竹屋でうな丼。博多・天神から地下鉄がそのまま筑肥線に入り、唐津まで乗り換えなし。呼子へはバスで30分です。18時ごろの電車で福岡に戻り、夜は中洲の屋台へ。",
        "who": [
          "河太郎は現金のみ・予約なし。平日は最終入店15:30、土日祝は17:30",
          "竹屋は水・木曜休み。17時からは予約のみ（電話、日本語）",
          "呼子の朝市は12:00まで。朝市をゆっくり歩きたい人は「早めに出発」へ",
          "唐津城は最終入館16:40。天守の中は階段だけ",
          "電車も呼子行きのバスも、交通系ICカードで乗れます",
          "天気が悪いと、イカが入らない日や遊覧船が出ない日があります"
        ],
        "day": [
          {
            "time": "8:47",
            "area": "博多・天神",
            "title": "地下鉄から筑肥線へ、乗り換えなし",
            "text": "筑前深江を過ぎると海の横を走ります。右側の席へ。土日祝は8:44発。",
            "photo": [
              "hakata",
              0
            ],
            "note": "唐津10:18"
          },
          {
            "time": "10:40",
            "area": "唐津",
            "title": "バスで呼子へ",
            "text": "大手口バスセンターから30分、850円。",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "11:10",
            "area": "呼子",
            "title": "朝市の通りから港へ",
            "text": "朝市は12:00まで。（写真：gtknj / CC BY 2.0）",
            "photo": [
              "asaichi",
              0
            ]
          },
          {
            "time": "11:55",
            "area": "呼子",
            "title": "いかの活き造り",
            "text": "窓の外は呼子の港と呼子大橋。",
            "photo": [
              "kawataro",
              0
            ]
          },
          {
            "time": "14:10",
            "area": "唐津",
            "title": "赤レンガの銀行と唐津神社",
            "text": "旧唐津銀行は無料。神社のまわりは古い町並み。",
            "photo": [
              "bank",
              0
            ]
          },
          {
            "time": "15:20",
            "area": "唐津",
            "title": "海に突き出た山の上の唐津城",
            "text": "天守から唐津湾と、東に長く続く虹の松原。",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "16:35",
            "area": "唐津",
            "title": "竹屋でうな丼",
            "text": "大正12年の木造3階建て。17時前に。",
            "photo": [
              "takeya",
              1
            ]
          },
          {
            "time": "17:57",
            "area": "唐津",
            "title": "電車で福岡へ、夜は屋台",
            "text": "土日祝は18:20発（博多19:44着）。",
            "photo": [
              "kaeri",
              1
            ],
            "note": "博多19:21"
          }
        ]
      },
      "early": {
        "kicker": "福岡から日帰り（7時ごろに出発）",
        "h1": "朝市を歩いて、イカの形の船で海の洞窟へ。いかの活き造りは開店に合わせて。",
        "lead": "呼子の朝市を歩き、イカの形の遊覧船で、玄武岩の柱が並ぶ七ツ釜の洞窟へ。開店に近い時間に河太郎でいかの活き造り。昼すぎに唐津へ戻って、赤レンガの旧唐津銀行、唐津神社、海に突き出た山の上の唐津城。夕方は竹屋でうな丼。平日は博多7:01、土日祝は6:52の電車で出て、18時ごろの電車で福岡に戻ります。",
        "who": [
          "平日は博多7:01発、土日祝は6:52発。どちらも乗り換えなしで唐津8:25着",
          "河太郎は平日11:00、土日祝10:00に開店。現金のみ・予約なし",
          "遊覧船は12〜3月の水曜が休み。海が荒れると欠航",
          "竹屋は水・木曜休み。17時からは予約のみ（電話、日本語）",
          "唐津城は最終入館16:40。天守の中は階段だけ",
          "電車も呼子行きのバスも、交通系ICカードで乗れます"
        ],
        "day": [
          {
            "time": "7:01",
            "area": "博多・天神",
            "title": "朝の筑肥線で唐津へ",
            "text": "土日祝は6:52発。どちらも唐津8:25着。",
            "photo": [
              "hakata",
              0
            ],
            "note": "唐津8:25"
          },
          {
            "time": "8:50",
            "area": "唐津",
            "title": "バスで呼子へ",
            "text": "大手口バスセンターから30分、850円。",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "9:20",
            "area": "呼子",
            "title": "朝市を歩く",
            "text": "干物、イカ、野菜の露店。（写真：gtknj / CC BY 2.0）",
            "photo": [
              "asaichi",
              0
            ]
          },
          {
            "time": "10:30",
            "area": "呼子",
            "title": "イカ丸で七ツ釜へ",
            "text": "40分、2,200円。（写真：Yukiko Yamamoto / CC BY 2.0）",
            "photo": [
              "ikamaru",
              0
            ]
          },
          {
            "time": "11:30",
            "area": "呼子",
            "title": "いかの活き造り",
            "text": "土日祝は先に河太郎（10:00開店）、船はそのあと。",
            "photo": [
              "kawataro",
              0
            ]
          },
          {
            "time": "14:10",
            "area": "唐津",
            "title": "旧唐津銀行と唐津神社",
            "text": "白い大鳥居の先に朱塗りの玉垣。",
            "photo": [
              "jinja",
              0
            ]
          },
          {
            "time": "15:20",
            "area": "唐津",
            "title": "唐津城から唐津湾を見下ろす",
            "text": "東には虹の松原の長い松林。",
            "photo": [
              "castle",
              2
            ]
          },
          {
            "time": "16:35",
            "area": "唐津",
            "title": "竹屋でうな丼",
            "text": "17時前に入ります。水・木曜は休み。",
            "photo": [
              "takeya",
              1
            ]
          },
          {
            "time": "17:57",
            "area": "唐津",
            "title": "電車で福岡へ",
            "text": "土日祝は18:20発（博多19:44着）。",
            "photo": [
              "kaeri",
              1
            ],
            "note": "博多19:21"
          }
        ]
      }
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Karatsu & Yobuko MAP: a day trip from Fukuoka",
    "titleMain": "Karatsu & Yobuko",
    "titleSub": "唐津と呼子 福岡から日帰り",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Train times differ on weekdays and at weekends, so both are given. The dotted line shows the order, not the actual path.",
    "back": "List",
    "close": "Close",
    "showAll": "Show all",
    "seeDetails": "See details",
    "prevPhoto": "Previous photo",
    "nextPhoto": "Next photo",
    "suggested": "Suggested time: ",
    "suggestedLabel": "Rough time",
    "gmapsOne": "Open in Google Maps",
    "gmapsMany": "Google Maps: ",
    "copy": "Copy link to this spot",
    "copied": "Link copied",
    "spot1Howto": "How to use this map",
    "credit": "Photos &amp; text: Toshi (photos of the Yobuko morning market, Nanatsugama and the float hall are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "pay": "Payment",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Karatsu Tourism Association and a route planner on {d}. Details can change, so please check before you go.",
    "unchecked": "Could not be confirmed on an official website as of {d}. Please check the latest information before you go.",
    "checkedDate": "Nov 29, 2026",
    "noticeHead": "Note",
    "more": "Details",
    "linkKinds": {
      "official": "Official site",
      "timetable": "Timetable",
      "info": "Info"
    },
    "nextRoute": "Directions to the next stop",
    "locate": "My location",
    "locating": "Finding your location…",
    "locateErr": "Could not get your location. Please check your location settings.",
    "visitOff": "Mark as visited",
    "visitOn": "Visited!",
    "progress": "{n} of {t} visited",
    "reset": "Reset",
    "resetAsk": "Tap again to clear all visited marks",
    "modeAria": "How to go",
    "modeAll": "Full route",
    "modePick": "Choose stops",
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Hakata/Tenjin, Karatsu Station and the bus stop, and the train home are always included.",
    "pickCount": "{n} places chosen · {t} stops in your route (incl. the shared ones)",
    "pickEmpty": "Nothing chosen yet. Pick the places you want from the list below.",
    "pickAll": "Choose all",
    "pickNone": "Clear all",
    "pickOff": "Want to go",
    "pickOn": "Going",
    "autoTag": "Everyone",
    "autoOff": "Not on your route",
    "seasonHead": "Possibly seasonal",
    "hintHead": "On your route",
    "swCourse": "Start time",
    "courseAria": "Start time",
    "courseLate": "Leave around 9",
    "courseEarly": "Leave early\nfor the market",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, buses and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 29, 2026 with the official sites, the Karatsu Tourism Association and a route planner (3, 5 and 6 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a start time",
          "text": "Use the buttons above the list: leave around 9, or leave early for the morning market. The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. Tap “Want to go” to add the boat, the hilltop park, the float hall, the pine grove or KARAE TABLE."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (cash only, closing days, last entry) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Live squid in Yobuko",
      "favText": "Kawataro, Yobuko. Afterwards the tentacles come back as tempura (September 2024).",
      "favPhoto": [
        "kawataro",
        0
      ],
      "dealsLead": "The train from Hakata to Karatsu is ¥1,290 one way and the bus to Yobuko ¥850 (IC cards work on both). The castle is ¥500; the old bank and the shrine are free.",
      "deals": [
        {
          "name": "Subway/JR Hakata → Karatsu",
          "price": "¥1,290",
          "text": "Usually no change (some trains change at Chikuzen-Maebaru). Same train from Tenjin.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Showa Bus Karatsu (Otemachi) → Yobuko",
          "price": "¥850",
          "text": "30 minutes. Fare from 1 October 2026; pay when you get off.",
          "url": "https://www.showa-bus.jp/wp-content/uploads/2026/09/yobuko20261001.pdf"
        },
        {
          "name": "Karatsu Castle keep",
          "price": "¥500",
          "text": "Children ¥250. The lift up the hill is ¥100 one way.",
          "url": "https://www.karatsu-kankou.jp/history_and_culture/detail/181/HistoryAndCulture"
        },
        {
          "name": "Ikamaru cruise to Nanatsugama",
          "price": "¥2,200",
          "text": "40 minutes. Primary-school children ¥1,100. Closed Wednesdays, Dec–Mar.",
          "url": "https://www.marinepal-yobuko.co.jp/ikamaru.html"
        },
        {
          "name": "Hikiyama float hall",
          "price": "¥310",
          "text": "Children ¥150. Last entry 16:40.",
          "url": "https://www.city.karatsu.lg.jp/page/1225.html"
        }
      ],
      "footer1": "An original map by Toshi (the Yobuko morning market, Nanatsugama and the float hall are covered from official websites and other sources, with photos from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "A day trip from Fukuoka (leave around 9)",
        "h1": "Crystal-clear squid at a harbour restaurant, then a castle on a hill above the sea.",
        "lead": "Live squid sashimi at a harbourside restaurant in Yobuko, with the tentacles coming back as tempura. Back in Karatsu, a red-brick Meiji bank, Karatsu Shrine with its white torii, and Karatsu Castle on a hill jutting into the sea, looking out over the Niji-no-Matsubara pines. Before heading home, unadon in a three-storey wooden eel house. Subway trains from Hakata and Tenjin run straight onto the Chikuhi Line to Karatsu, and Yobuko is 30 minutes by bus. Take a train around 18:00 back to Fukuoka for the yatai stalls of Nakasu.",
        "who": [
          "Kawataro is cash only and takes no bookings. Last entry 15:30 on weekdays, 17:30 at weekends",
          "Takeya closes Wednesdays and Thursdays; from 17:00 it is bookings only (by phone, in Japanese)",
          "The Yobuko morning market ends at 12:00. For more time there, use the early course",
          "Karatsu Castle: last entry 16:40; stairs only inside the keep",
          "IC cards work on the train and on the bus to Yobuko",
          "In bad weather there may be no squid, and the boat may not sail"
        ],
        "day": [
          {
            "time": "8:47",
            "area": "Hakata · Tenjin",
            "title": "Subway onto the Chikuhi Line, no change",
            "text": "After Chikuzen-Fukae the line runs beside the sea: sit on the right. 8:44 at weekends.",
            "photo": [
              "hakata",
              0
            ],
            "note": "Karatsu 10:18"
          },
          {
            "time": "10:40",
            "area": "Karatsu",
            "title": "Bus to Yobuko",
            "text": "30 minutes from Otemachi Bus Centre, ¥850.",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "11:10",
            "area": "Yobuko",
            "title": "Morning market street",
            "text": "The market runs until 12:00. (Photo: gtknj / CC BY 2.0)",
            "photo": [
              "asaichi",
              0
            ]
          },
          {
            "time": "11:55",
            "area": "Yobuko",
            "title": "Live squid",
            "text": "The window looks out on the harbour and Yobuko Bridge.",
            "photo": [
              "kawataro",
              0
            ]
          },
          {
            "time": "14:10",
            "area": "Karatsu",
            "title": "Red-brick bank and Karatsu Shrine",
            "text": "The old bank is free; old streets surround the shrine.",
            "photo": [
              "bank",
              0
            ]
          },
          {
            "time": "15:20",
            "area": "Karatsu",
            "title": "Karatsu Castle on its hill above the sea",
            "text": "From the keep: the bay, and the Niji-no-Matsubara pines stretching east.",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "16:35",
            "area": "Karatsu",
            "title": "Unadon at Takeya",
            "text": "A three-storey wooden house from 1923. Arrive before 17:00.",
            "photo": [
              "takeya",
              1
            ]
          },
          {
            "time": "17:57",
            "area": "Karatsu",
            "title": "Train to Fukuoka, then yatai",
            "text": "18:20 at weekends (Hakata 19:44).",
            "photo": [
              "kaeri",
              1
            ],
            "note": "Hakata 19:21"
          }
        ]
      },
      "early": {
        "kicker": "A day trip from Fukuoka (leave around 7)",
        "h1": "The morning market, a squid-shaped boat to the sea caves, and live squid at opening time.",
        "lead": "Walk Yobuko’s morning market, then ride a squid-shaped boat to Nanatsugama, sea caves cut into basalt columns. Eat live squid at Kawataro close to opening time. Back in Karatsu after lunch: a red-brick Meiji bank, Karatsu Shrine and Karatsu Castle on its hill above the sea, then unadon at Takeya. Leave Hakata at 7:01 on weekdays or 6:52 at weekends, and take a train around 18:00 back to Fukuoka.",
        "who": [
          "Weekdays: the 7:01 from Hakata; weekends: the 6:52. Both reach Karatsu at 8:25 without a change",
          "Kawataro opens 11:00 on weekdays, 10:00 at weekends. Cash only, no bookings",
          "The boat is closed on Wednesdays from December to March and doesn’t sail in rough seas",
          "Takeya closes Wednesdays and Thursdays; from 17:00 it is bookings only (by phone, in Japanese)",
          "Karatsu Castle: last entry 16:40; stairs only inside the keep",
          "IC cards work on the train and on the bus to Yobuko"
        ],
        "day": [
          {
            "time": "7:01",
            "area": "Hakata · Tenjin",
            "title": "Early Chikuhi Line to Karatsu",
            "text": "6:52 at weekends; both arrive 8:25.",
            "photo": [
              "hakata",
              0
            ],
            "note": "Karatsu 8:25"
          },
          {
            "time": "8:50",
            "area": "Karatsu",
            "title": "Bus to Yobuko",
            "text": "30 minutes from Otemachi Bus Centre, ¥850.",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "9:20",
            "area": "Yobuko",
            "title": "The morning market",
            "text": "Dried fish, squid and vegetables. (Photo: gtknj / CC BY 2.0)",
            "photo": [
              "asaichi",
              0
            ]
          },
          {
            "time": "10:30",
            "area": "Yobuko",
            "title": "Ikamaru to Nanatsugama",
            "text": "40 minutes, ¥2,200. (Photo: Yukiko Yamamoto / CC BY 2.0)",
            "photo": [
              "ikamaru",
              0
            ]
          },
          {
            "time": "11:30",
            "area": "Yobuko",
            "title": "Live squid",
            "text": "At weekends eat first (Kawataro opens 10:00), then take the boat.",
            "photo": [
              "kawataro",
              0
            ]
          },
          {
            "time": "14:10",
            "area": "Karatsu",
            "title": "Old bank and Karatsu Shrine",
            "text": "Red-lacquered fences beyond the white torii.",
            "photo": [
              "jinja",
              0
            ]
          },
          {
            "time": "15:20",
            "area": "Karatsu",
            "title": "Karatsu Castle above the bay",
            "text": "The long pine grove of Niji-no-Matsubara to the east.",
            "photo": [
              "castle",
              2
            ]
          },
          {
            "time": "16:35",
            "area": "Karatsu",
            "title": "Unadon at Takeya",
            "text": "Arrive before 17:00. Closed Wed and Thu.",
            "photo": [
              "takeya",
              1
            ]
          },
          {
            "time": "17:57",
            "area": "Karatsu",
            "title": "Train to Fukuoka",
            "text": "18:20 at weekends (Hakata 19:44).",
            "photo": [
              "kaeri",
              1
            ],
            "note": "Hakata 19:21"
          }
        ]
      }
    }
  }
};
