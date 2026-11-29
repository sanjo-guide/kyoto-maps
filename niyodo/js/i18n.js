/* Page texts in Japanese and English.
   Toshi 個人のマップ。仁淀ブルーの1日（高知から車なし）。写真は、いの町と高知はオーナーの写真（2025年9月・2026年9月）、にこ淵・中津渓谷・くらうど・名越屋沈下橋・佐川は Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：nikobuchi＝にこ淵（data/routes/niyodo.json）、nakatsu＝中津渓谷（niyodo-nakatsu.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/niyodo.json の sources）。直すときはこのファイルを直接直してよい */
window.NIYODO_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "仁淀ブルーの1日 にこ淵・中津渓谷 Niyodo Blue MAP",
    "titleMain": "仁淀ブルーの1日",
    "titleSub": "Niyodo Blue without a car",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。バスは1日に数本だけなので、乗る便の時刻を書いてあります。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（にこ淵・中津渓谷・くらうど・名越屋沈下橋・佐川の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや仁淀ブルー観光協議会・いの町観光協会、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。出発の場所（中津渓谷のコースは佐川駅も）は、どの組み合わせでも入ります。",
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
    "swCourse": "行き先",
    "courseAria": "行き先",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "バス・電車・体験",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、乗換案内（12月3日・5日・6日のダイヤ）、いの町観光協会、仁淀ブルー観光協議会、黒岩観光の公式の時刻表で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "行き先を選ぶ",
          "text": "一覧の上のボタンで「にこ淵（毎日）」と「中津渓谷（月〜土）」を選べます。バスの本数が少なく、同じ日に両方は回れません。"
        },
        {
          "title": "寄る場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。「行きたい」で足したり外したりできます（にこ淵のコースでは、名越屋沈下橋か伊野の町のどちらかを選びます）。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、帰りのバスの時刻・休みの曜日・禁止されていることなど、困ることが先に出ます。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "にこ淵の青",
      "favText": "光が差すと、滝つぼが緑がかった青に光ります。（写真：かるちる / CC0）",
      "favPhoto": [
        "nikobuchi",
        0
      ],
      "dealsLead": "にこ淵へは高知駅から路線バスで片道1,830円、中津渓谷へはJRとバスで片道1,610円。3か所をまとめて回るなら、公式の観光タクシー（約8時間）もあります。",
      "deals": [
        {
          "name": "バス 高知駅→程野入口（にこ淵）",
          "price": "1,830円",
          "text": "8:52発の1本で。伊野駅からなら1,430円。",
          "url": "https://www.inofan.jp/information/news/n5068/"
        },
        {
          "name": "バス 程野入口→岩村（くらうど）",
          "price": "1,160円",
          "text": "岩村→高知駅バスターミナルは960円。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "紙すき（くらうど）",
          "price": "500円",
          "text": "はがき8枚か色紙2枚、約40分。草花入りは800円。",
          "url": "https://www.inofan.jp/spot/recommended/n346/"
        },
        {
          "name": "JR 高知→佐川＋バス 佐川→名野川",
          "price": "1,610円",
          "text": "JR 630円＋黒岩観光バス 980円。",
          "url": "http://kurokan.net/charge.html"
        },
        {
          "name": "ゆの森 日帰り入浴（中津渓谷）",
          "price": "850円",
          "text": "季節によって100円高い。火曜休み。",
          "url": "https://niyodoblue.jp/hotel/detail.php?id=26"
        },
        {
          "name": "観光タクシー（3か所・約8時間）",
          "price": "30,500円",
          "text": "2人で使うときの1人分。昼食つき。5日前までに予約。",
          "url": "https://niyodoblue.jp/taxi_new/detail.php?id=11"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（にこ淵・中津渓谷・くらうど・名越屋沈下橋・佐川は、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "nikobuchi": {
        "kicker": "高知から車なしで（8時半すぎに出発・毎日）",
        "h1": "光が差すと、滝つぼが青く光る。仁淀ブルーのにこ淵へ、路線バスと歩きで。",
        "lead": "仁淀川の支流の滝つぼ・にこ淵は、日が差すと緑がかった青に光ります。水の神様の大蛇がすむと伝えられ、今も水に入ることも、そばで食べることもできません。高知駅のバスターミナルから山あいへ1時間半、バス停から30分歩きます。帰りは仁淀川を見下ろす道の駅「くらうど」でお昼と土佐和紙の紙すき、伊野の町と川の土手を歩いて、夜は高知で藁焼きの鰹。にこ淵・中津渓谷・安居渓谷の3か所を1日で見たい人には、公式の観光タクシーがあります。",
        "who": [
          "バスは1日に数本。行きは高知駅バスターミナル8:52発、帰りは程野入口12:54発に乗る",
          "にこ淵は入水・飲食・喫煙が禁止。お昼は13時半すぎになるので、朝ごはんをしっかり",
          "交通系ICカードは使えないと考えて、現金を用意（JR四国のICOCAのエリアに高知県は入っていない）",
          "くらうどは水曜休み（繁忙期をのぞく）。ランチのラストオーダー14:00",
          "いの町紙の博物館は2027年3月31日まで改修で休館。紙すきはくらうどで",
          "晴れた日の昼ごろがいちばん青く見えやすい。大雨のあとはにごることがある"
        ],
        "day": [
          {
            "time": "8:52",
            "area": "高知駅",
            "title": "路線バスで山あいへ",
            "text": "1番のりば、程野入口行き。",
            "photo": [
              "start",
              0
            ],
            "note": "程野入口10:27"
          },
          {
            "time": "11:00",
            "area": "にこ淵",
            "title": "青い滝つぼを静かに眺める",
            "text": "バス停から歩いて30分。（写真：かるちる / CC0）",
            "photo": [
              "nikobuchi",
              0
            ]
          },
          {
            "time": "13:33",
            "area": "くらうど",
            "title": "お昼と紙すき",
            "text": "岩村で降りてすぐ。（写真：Puchi-masashi / CC BY-SA 4.0）",
            "photo": [
              "qraud",
              0
            ]
          },
          {
            "time": "15:49",
            "area": "伊野",
            "title": "和紙の町と仁淀川",
            "text": "鉄橋の向こうに山が重なる河原。",
            "photo": [
              "ino",
              0
            ]
          },
          {
            "time": "17:22",
            "area": "高知",
            "title": "藁焼きの鰹で晩ごはん",
            "text": "ひろめ市場か明神丸へ。",
            "photo": [
              "yoru",
              0
            ]
          }
        ]
      },
      "nakatsu": {
        "kicker": "高知から車なしで（9時すぎに出発・月〜土）",
        "h1": "大きな岩のあいだを青い水が流れ、奥には赤い岩を落ちる滝。中津渓谷へ。",
        "lead": "中津渓谷は、巨岩のあいだを仁淀ブルーの水が流れる渓谷です。岩をぬう遊歩道のいちばん奥に、赤みのある岩を落ちる雨竜の滝。JRで佐川へ行き、1日に数本の小さなバスで山あいへ。渓谷の入口の宿「ゆの森」でお昼を食べて、滝と竜宮淵まで歩き、14:50のバスで帰ります。日曜は帰りの便が夕方だけなので温泉に入って、祝日はバスが運休です。",
        "favName": "雨竜の滝",
        "favText": "赤みのある岩と青い水。遊歩道のいちばん奥です。（写真：Koda6029 / CC BY-SA 4.0）",
        "favPhoto": [
          "nakatsu",
          0
        ],
        "who": [
          "佐川駅10:55発の黒岩観光バス「川渡行き」に乗る（大崎止まりに乗らない）",
          "帰りは名野川14:50発（月〜土）。日曜は17:32発。祝日はバスが運休",
          "ゆの森は火曜休み、12〜2月は水・木も休む週がある。休みの日はお昼を持って",
          "遊歩道はぬれてすべりやすい。歩きやすい靴で",
          "交通系ICカードは使えないと考えて、現金を用意",
          "ゆの森の温泉のタトゥーの決まりは確かめられていない（要確認）"
        ],
        "day": [
          {
            "time": "9:34",
            "area": "高知駅",
            "title": "JRで佐川へ",
            "text": "普通で1時間。特急なら9:51発。",
            "photo": [
              "start",
              0
            ],
            "note": "佐川10:33"
          },
          {
            "time": "10:55",
            "area": "佐川",
            "title": "小さなバスで仁淀川の上流へ",
            "text": "名野川11:29着。（写真：kschmidt073 / CC BY-SA 4.0）",
            "photo": [
              "sakawa",
              0
            ]
          },
          {
            "time": "11:40",
            "area": "中津渓谷",
            "title": "ゆの森でお昼、渓谷を雨竜の滝へ",
            "text": "竜宮淵まで往復1時間半ほど。（写真：Koda6029 / CC BY-SA 4.0）",
            "photo": [
              "nakatsu",
              0
            ]
          },
          {
            "time": "14:50",
            "area": "名野川",
            "title": "バスとJRで高知へ",
            "text": "佐川15:37発、高知16:41着。（写真：Bakkai / CC BY 3.0）",
            "photo": [
              "sakawa",
              1
            ]
          },
          {
            "time": "17:30",
            "area": "高知",
            "title": "藁焼きの鰹で晩ごはん",
            "text": "ひろめ市場か明神丸へ。",
            "photo": [
              "yoru",
              0
            ]
          }
        ]
      }
    },
    "courseNikobuchi": "にこ淵\n毎日",
    "courseNakatsu": "中津渓谷\n月〜土"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Niyodo Blue MAP: Nikobuchi and Nakatsu Gorge without a car",
    "titleMain": "Niyodo Blue",
    "titleSub": "仁淀ブルーの1日",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Buses run only a few times a day, so the exact departures are given. The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of Nikobuchi, Nakatsu Gorge, Qraud, the Nagoya bridge and Sakawa are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Niyodo Blue and Ino tourism associations and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. The starting point (and Sakawa Station on the Nakatsu course) is always included.",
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
    "swCourse": "Destination",
    "courseAria": "Destination",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Buses, trains and extras",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Adult prices. Checked on 29 Nov 2026 with a route planner (timetables for 3, 5 and 6 Dec), the Ino and Niyodo Blue tourism associations and Kuroiwa Kanko’s official timetable.",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Pick a destination",
          "text": "Use the buttons above the list to choose “Nikobuchi (any day)” or “Nakatsu Gorge (Mon–Sat)”. With so few buses you can’t do both in one day."
        },
        {
          "title": "Swap stops in and out",
          "text": "The stops that fit the timetable are selected to start with. Use “Want to go” to add or drop one (on the Nikobuchi course, choose either the low-water bridge or Ino town)."
        },
        {
          "title": "Read the note at the top",
          "text": "Tap a number and the things that can trip you up come first: the bus back, closing days, what’s not allowed."
        },
        {
          "title": "Get directions in Google Maps",
          "text": "Each spot has an “Open in Google Maps” button for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "The blue of Nikobuchi",
      "favText": "When the light reaches it, the pool glows green-blue. (Photo: かるちる / CC0)",
      "favPhoto": [
        "nikobuchi",
        0
      ],
      "dealsLead": "Nikobuchi is ¥1,830 one way by local bus from Kochi Station; Nakatsu Gorge ¥1,610 by JR and bus. To see all three spots at once, there is an official sightseeing taxi (about 8 hours).",
      "deals": [
        {
          "name": "Bus Kochi Sta. → Hodono-iriguchi (Nikobuchi)",
          "price": "¥1,830",
          "text": "The 8:52 bus. ¥1,430 from Ino Station.",
          "url": "https://www.inofan.jp/information/news/n5068/"
        },
        {
          "name": "Bus Hodono-iriguchi → Iwamura (Qraud)",
          "price": "¥1,160",
          "text": "Iwamura → Kochi Sta. bus terminal ¥960.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Paper-making at Qraud",
          "price": "¥500",
          "text": "Eight postcards or two boards, about 40 min. ¥800 with flowers.",
          "url": "https://www.inofan.jp/spot/recommended/n346/"
        },
        {
          "name": "JR Kochi → Sakawa + bus Sakawa → Nanokawa",
          "price": "¥1,610",
          "text": "JR ¥630 + Kuroiwa Kanko bus ¥980.",
          "url": "http://kurokan.net/charge.html"
        },
        {
          "name": "Yunomori day bath (Nakatsu Gorge)",
          "price": "¥850",
          "text": "¥100 more in some seasons. Closed Tuesdays.",
          "url": "https://niyodoblue.jp/hotel/detail.php?id=26"
        },
        {
          "name": "Sightseeing taxi (3 spots, about 8 h)",
          "price": "¥30,500",
          "text": "Per person for two. Lunch included. Book 5 days ahead.",
          "url": "https://niyodoblue.jp/taxi_new/detail.php?id=11"
        }
      ],
      "footer1": "An original map made by Toshi (Nikobuchi, Nakatsu Gorge, Qraud, the Nagoya bridge and Sakawa are introduced with official information and photos from Wikimedia Commons)."
    },
    "introFor": {
      "nikobuchi": {
        "kicker": "From Kochi without a car (leave about 8:30, any day)",
        "h1": "A waterfall pool that turns blue in the light: Nikobuchi by local bus and on foot.",
        "lead": "Nikobuchi, a waterfall pool on a tributary of the Niyodo, glows green-blue when the sun reaches it. A great serpent, an incarnation of the water god, is said to live there, and you still may not enter the water or eat beside it. A bus from Kochi Station takes 90 minutes into the hills, then you walk 30 minutes. On the way back, stop at Qraud, a roadside station above the Niyodo, for lunch and Tosa washi paper-making, walk the riverbank in Ino, and end the day with straw-seared bonito in Kochi. To see Nikobuchi, Nakatsu Gorge and Yasui Gorge in one day, there is an official sightseeing taxi.",
        "who": [
          "Only a few buses a day: go on the 8:52 from Kochi Station Bus Terminal and come back on the 12:54 from Hodono-iriguchi",
          "No entering the water, eating or smoking at Nikobuchi. Lunch is after 13:30, so eat a good breakfast",
          "Assume IC cards won’t work and carry cash (Kochi isn’t in JR Shikoku’s ICOCA area)",
          "Qraud is closed on Wednesdays (except peak seasons). Lunch last order 14:00",
          "The Ino-cho Paper Museum is closed for works until 31 March 2027; make paper at Qraud",
          "The water looks bluest around midday on a sunny day; after heavy rain it can turn cloudy"
        ],
        "day": [
          {
            "time": "8:52",
            "area": "Kochi Station",
            "title": "Local bus into the hills",
            "text": "Stand 1, bound for Hodono-iriguchi.",
            "photo": [
              "start",
              0
            ],
            "note": "Hodono-iriguchi 10:27"
          },
          {
            "time": "11:00",
            "area": "Nikobuchi",
            "title": "Quiet time by the blue pool",
            "text": "30 minutes’ walk from the stop. (Photo: かるちる / CC0)",
            "photo": [
              "nikobuchi",
              0
            ]
          },
          {
            "time": "13:33",
            "area": "Qraud",
            "title": "Lunch and paper-making",
            "text": "Right by the Iwamura stop. (Photo: Puchi-masashi / CC BY-SA 4.0)",
            "photo": [
              "qraud",
              0
            ]
          },
          {
            "time": "15:49",
            "area": "Ino",
            "title": "Washi town and the Niyodo",
            "text": "A wide riverbed with hills beyond the iron bridge.",
            "photo": [
              "ino",
              0
            ]
          },
          {
            "time": "17:22",
            "area": "Kochi",
            "title": "Straw-seared bonito for dinner",
            "text": "Hirome Market or Myojinmaru.",
            "photo": [
              "yoru",
              0
            ]
          }
        ]
      },
      "nakatsu": {
        "kicker": "From Kochi without a car (leave a little after 9, Mon–Sat)",
        "h1": "Blue water between giant boulders, and a waterfall over red rock at the end: Nakatsu Gorge.",
        "lead": "In Nakatsu Gorge, Niyodo Blue water runs between huge boulders, and at the end of the path that threads through them, Uryu Falls drops over reddish rock. Take JR to Sakawa, then one of the few small buses a day into the hills. Have lunch at Yunomori, the inn at the gorge entrance, walk to the falls and Ryugu-buchi, and catch the 14:50 bus back. On Sundays the only afternoon bus back is in the evening, so have a bath first; on national holidays the buses don’t run.",
        "favName": "Uryu Falls",
        "favText": "Reddish rock and blue water at the far end of the path. (Photo: Koda6029 / CC BY-SA 4.0)",
        "favPhoto": [
          "nakatsu",
          0
        ],
        "who": [
          "Take the 10:55 Kuroiwa Kanko bus “for Kawado” from Sakawa Station (not one that ends at Osaki)",
          "Back from Nanokawa at 14:50 (Mon–Sat). Sundays: 17:32. No buses on national holidays",
          "Yunomori is closed on Tuesdays, and some weeks Wednesday–Thursday too in Dec–Feb. Bring lunch on those days",
          "The path is wet and slippery. Wear good shoes",
          "Assume IC cards won’t work and carry cash",
          "Tattoo rules at Yunomori’s bath not confirmed (please check)"
        ],
        "day": [
          {
            "time": "9:34",
            "area": "Kochi Station",
            "title": "JR to Sakawa",
            "text": "An hour by local train; 9:51 by limited express.",
            "photo": [
              "start",
              0
            ],
            "note": "Sakawa 10:33"
          },
          {
            "time": "10:55",
            "area": "Sakawa",
            "title": "Small bus up the Niyodo",
            "text": "Nanokawa 11:29. (Photo: kschmidt073 / CC BY-SA 4.0)",
            "photo": [
              "sakawa",
              0
            ]
          },
          {
            "time": "11:40",
            "area": "Nakatsu Gorge",
            "title": "Lunch at Yunomori, then the gorge to Uryu Falls",
            "text": "About 1½ hours return to Ryugu-buchi. (Photo: Koda6029 / CC BY-SA 4.0)",
            "photo": [
              "nakatsu",
              0
            ]
          },
          {
            "time": "14:50",
            "area": "Nanokawa",
            "title": "Bus and JR back to Kochi",
            "text": "Sakawa 15:37, Kochi 16:41. (Photo: Bakkai / CC BY 3.0)",
            "photo": [
              "sakawa",
              1
            ]
          },
          {
            "time": "17:30",
            "area": "Kochi",
            "title": "Straw-seared bonito for dinner",
            "text": "Hirome Market or Myojinmaru.",
            "photo": [
              "yoru",
              0
            ]
          }
        ]
      }
    },
    "courseNikobuchi": "Nikobuchi\nany day",
    "courseNakatsu": "Nakatsu Gorge\nMon–Sat"
  }
};
