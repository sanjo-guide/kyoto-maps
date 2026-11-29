/* Page texts in Japanese and English.
   Toshi 個人のマップ。氷見（金沢から日帰り）。写真は Wikimedia Commons（金沢駅だけオーナーの写真）。
   コースは2つ（一覧の上のボタン）：late＝9時ごろに出発（data/routes/himi.json）、early＝6時台に出発・朝の雨晴（himi-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/himi.json の sources）。直すときはこのファイルを直接直してよい */
window.HIMI_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "氷見 金沢から日帰り Himi MAP",
    "titleMain": "氷見",
    "titleSub": "Himi, a day trip from Kanazawa",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。電車の時刻は平日と土日で同じです（違うところは書いてあります）。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真：Wikimedia Commons（撮影者とライセンスを各写真に表示しています。金沢駅の写真だけ Toshi）／文章：Toshi<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや氷見市観光協会、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "courseEarly": "6時台に出発\n朝の雨晴",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・バス・入浴料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、各施設の公式サイト・氷見市観光協会と乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "出発の時間を選ぶ",
          "text": "一覧の上のボタンで「9時ごろに出発」と「6時台に出発（朝の雨晴）」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "晴れの日を選ぶ",
          "text": "立山連峰は雲がかかると見えません。天気予報で晴れの日を選んで、見えやすい朝のうちに雨晴へ。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、最終の電車とバス、休みの日、タトゥーのことなど、入口で困ることが先に出ます。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "女岩と立山連峰（雨晴海岸）",
      "favText": "空気の澄んだ冬の晴れた朝が、いちばん見えやすいと言われています。（写真：くろふね / CC BY 4.0）",
      "favPhoto": [
        "amaharashi",
        0
      ],
      "dealsLead": "金沢→雨晴は電車で1,110円、氷見→金沢は1,200円（どちらもICカードで乗れます）。総湯は950円。氷見の町の中は、1回100円の周遊バスか歩きで。",
      "deals": [
        {
          "name": "電車 金沢→雨晴",
          "price": "1,110円",
          "text": "高岡で氷見線に乗り換え。ICカード可。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "電車 氷見→金沢",
          "price": "1,200円",
          "text": "高岡で乗り換え。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "氷見市街地周遊バス",
          "price": "100円",
          "text": "氷見駅・比美町・氷見漁港前・ひみ番屋街。1回ごとに。",
          "url": "https://www.kaetsunou.co.jp/regular/himi-banyagai"
        },
        {
          "name": "氷見温泉郷 総湯",
          "price": "950円",
          "text": "小学生以下500円。タオル200円。",
          "url": "https://himi-banya.jp/onsen/"
        },
        {
          "name": "氷見市潮風ギャラリー",
          "price": "200円",
          "text": "高校生以下無料。",
          "url": "https://www.kitokitohimi.com/site/tourism-guide/shiokaze.html"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（写真は Wikimedia Commons から。撮影者とライセンスを各写真に表示しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "金沢から日帰り（9時ごろに出発）",
        "h1": "海に浮かぶ岩の向こうに立山。お昼は漁港の食堂でブリ、帰りは温泉。",
        "lead": "氷見線の電車が海のすぐ横を走る雨晴海岸。女岩の向こう、富山湾の対岸に3,000m級の立山連峰が見える日があります。氷見の町に入ったら、漁港の魚市場食堂で海鮮のお昼、『忍者ハットリくん』のまんがロード、ひみ番屋街の展望台と足湯、最後は総湯で温まって。金沢を8:50に出て、18時台に戻ります。夜まで氷見にいて、番屋街で晩ごはんでも。",
        "who": [
          "電車は高岡で乗り換え。氷見線はだいたい1時間に1本なので、時刻は先に確かめて",
          "立山連峰は晴れた日だけ。冬の朝がいちばん見えやすいと言われています",
          "魚市場食堂は平日15:00、土日15:30まで。昼どきは並ぶことがあります",
          "総湯のタトゥーの決まりは公式サイトに書かれていません。受付で確かめて",
          "番屋街から駅へのバスの最終は16:50。そのあとは歩いて25分かタクシー",
          "電車は交通系ICカードで乗れます（氷見線も2026年3月から）"
        ],
        "day": [
          {
            "time": "8:50",
            "area": "金沢",
            "title": "在来線で高岡へ",
            "text": "9:43の氷見線に乗り換えて雨晴へ。",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "雨晴10:02"
          },
          {
            "time": "10:02",
            "area": "雨晴",
            "title": "女岩の向こうに立山",
            "text": "道の駅の2階のカフェからも。（写真：くろふね / CC BY 4.0）",
            "photo": [
              "amaharashi",
              0
            ]
          },
          {
            "time": "12:00",
            "area": "氷見",
            "title": "魚市場食堂でお昼",
            "text": "氷見はブリの町。（写真：くろふね / CC BY 4.0）",
            "photo": [
              "gyoko",
              0
            ]
          },
          {
            "time": "13:05",
            "area": "氷見",
            "title": "まんがロード",
            "text": "ハットリくんのカラクリ時計は毎正時。（写真：inunami / CC BY 2.0）",
            "photo": [
              "machi",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "氷見",
            "title": "ひみ番屋街",
            "text": "展望台、無料の足湯、おみやげ。（写真：くろふね / CC BY 4.0）",
            "photo": [
              "banya",
              0
            ]
          },
          {
            "time": "15:15",
            "area": "氷見",
            "title": "総湯で温まる",
            "text": "露天風呂とサウナ。950円。（写真：Yasu / CC BY-SA 3.0）",
            "photo": [
              "soyu",
              0
            ]
          },
          {
            "time": "17:12",
            "area": "氷見",
            "title": "電車で金沢へ",
            "text": "番屋街16:50のバスで駅へ。夜までいるなら19:35・20:17発。（写真：inunami / CC BY 2.0）",
            "photo": [
              "kaeri",
              0
            ],
            "note": "金沢18:42"
          }
        ]
      },
      "early": {
        "kicker": "金沢から日帰り（6時台に出発・朝の雨晴）",
        "h1": "朝の光の雨晴海岸で立山を見て、朝ごはんは漁港の魚市場食堂で。",
        "lead": "立山連峰がいちばん見えやすいと言われる朝のうちに、雨晴海岸へ。冬なら日の出のすぐあとです。氷見線で氷見に移ったら、6時半から開いている魚市場食堂で海鮮の朝ごはん。ひみ番屋街の展望台、総湯で温まって、まんがロードのカラクリ時計を見たら、昼すぎの電車で金沢へ。午後は金沢の街なかで過ごせます。",
        "who": [
          "金沢6:02発の普通で、雨晴7:08着（高岡で乗り換え）",
          "立山連峰は晴れた日だけ。雲がかかると見えません",
          "道の駅雨晴は9時から。展望デッキとトイレは24時間開いています",
          "総湯は平日10:00、土日祝7:00から。タトゥーの決まりは受付で確かめて",
          "冬の海風は冷たいので、手袋と帽子を"
        ],
        "day": [
          {
            "time": "6:02",
            "area": "金沢",
            "title": "朝いちばんの電車で",
            "text": "高岡6:48発の氷見線へ。",
            "photo": [
              "kanazawa",
              1
            ],
            "note": "雨晴7:08"
          },
          {
            "time": "7:08",
            "area": "雨晴",
            "title": "朝の女岩と立山",
            "text": "12月の日の出は6時44分〜7時03分。（写真：くろふね / CC BY 4.0）",
            "photo": [
              "amaharashi",
              3
            ]
          },
          {
            "time": "9:00",
            "area": "氷見",
            "title": "魚市場食堂で朝ごはん",
            "text": "並ばずに入れることが多い時間。（写真：くろふね / CC BY 4.0）",
            "photo": [
              "gyoko",
              0
            ]
          },
          {
            "time": "10:00",
            "area": "氷見",
            "title": "番屋街と総湯",
            "text": "展望台から朝の立山をもう一度、それから温泉。（写真：くろふね / CC BY 4.0）",
            "photo": [
              "banya",
              1
            ]
          },
          {
            "time": "11:55",
            "area": "氷見",
            "title": "正午のカラクリ時計",
            "text": "まんがロードを歩いて駅へ。（写真：inunami / CC BY 2.0）",
            "photo": [
              "machi",
              1
            ]
          },
          {
            "time": "12:46",
            "area": "氷見",
            "title": "昼すぎの電車で金沢へ",
            "text": "午後は金沢の街なかへ。（写真：inunami / CC BY 2.0）",
            "photo": [
              "kaeri",
              0
            ],
            "note": "金沢14:17"
          }
        ]
      }
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Himi MAP: a day trip from Kanazawa",
    "titleMain": "Himi",
    "titleSub": "氷見 金沢から日帰り",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Train times are the same on weekdays and weekends unless noted. The dotted line shows the order, not the actual path.",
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
    "credit": "Photos: Wikimedia Commons (the author and license are shown on each photo; Kanazawa Station photos by Toshi) / Text: Toshi<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Himi tourism association and a route planner on {d}. Details can change, so please check before you go.",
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
    "courseEarly": "Leave in the 6 o’clock hour\nmorning at Amaharashi",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, buses and the bath",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 29, 2026 with official websites, the Himi tourism association and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a start time",
          "text": "Use the buttons above the list: leave around 9, or in the 6 o’clock hour for the morning at Amaharashi. The timetable and numbers change."
        },
        {
          "title": "Pick a clear day",
          "text": "Clouds hide the Tateyama range. Choose a sunny day from the forecast and reach Amaharashi in the morning, when it’s most often visible."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you (last trains and buses, closing days, tattoos) come first."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Meiwa rock and the Tateyama range",
      "favText": "Clear winter mornings are said to give the best chance. (Photo: くろふね / CC BY 4.0)",
      "favPhoto": [
        "amaharashi",
        0
      ],
      "dealsLead": "Kanazawa → Amaharashi is ¥1,110 by train and Himi → Kanazawa ¥1,200 (IC cards work on both). The Soyu bath is ¥950. In Himi town, walk or take the ¥100 loop bus.",
      "deals": [
        {
          "name": "Train Kanazawa → Amaharashi",
          "price": "¥1,110",
          "text": "Change at Takaoka for the Himi Line. IC cards OK.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Train Himi → Kanazawa",
          "price": "¥1,200",
          "text": "Change at Takaoka.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Himi town loop bus",
          "price": "¥100",
          "text": "Himi Station, Himi-machi, the fish market, Banya-gai. Per ride.",
          "url": "https://www.kaetsunou.co.jp/regular/himi-banyagai"
        },
        {
          "name": "Himi Onsenkyo Soyu",
          "price": "¥950",
          "text": "Children ¥500. Towel ¥200.",
          "url": "https://himi-banya.jp/onsen/"
        },
        {
          "name": "Shiokaze Gallery",
          "price": "¥200",
          "text": "Free for high-school age and under.",
          "url": "https://www.kitokitohimi.com/site/tourism-guide/shiokaze.html"
        }
      ],
      "footer1": "An original map by Toshi (photos from Wikimedia Commons; the author and license are shown on each photo)."
    },
    "introFor": {
      "late": {
        "kicker": "Day trip from Kanazawa (leave around 9)",
        "h1": "Tateyama beyond a rock in the sea, yellowtail at the harbour, a hot bath to finish.",
        "lead": "At Amaharashi the Himi Line runs right along the shore, and on some days the 3,000-metre Tateyama range stands across the bay beyond the little rock island of Meiwa. In Himi town: a seafood lunch at the fish market cafeteria, Manga Road with Ninja Hattori-kun, the lookout and free foot bath at Banya-gai, and a warm soak at the Soyu bath. Leave Kanazawa at 8:50 and be back after 18:00, or stay for dinner at Banya-gai.",
        "who": [
          "Change trains at Takaoka. The Himi Line runs about once an hour, so check times first",
          "Tateyama is only visible on clear days; winter mornings are said to be best",
          "The market cafeteria closes at 15:00 on weekdays, 15:30 at weekends. There can be a queue at lunch",
          "The Soyu bath’s website says nothing about tattoos: ask at reception",
          "The last bus from Banya-gai to the station is at 16:50; after that, walk 25 min or take a taxi",
          "IC cards work on the trains (on the Himi Line since March 2026)"
        ],
        "day": [
          {
            "time": "8:50",
            "area": "Kanazawa",
            "title": "Local train to Takaoka",
            "text": "Change to the 9:43 Himi Line for Amaharashi.",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "Amaharashi 10:02"
          },
          {
            "time": "10:02",
            "area": "Amaharashi",
            "title": "Tateyama beyond Meiwa rock",
            "text": "Also from the café at the Michi-no-Eki. (Photo: くろふね / CC BY 4.0)",
            "photo": [
              "amaharashi",
              0
            ]
          },
          {
            "time": "12:00",
            "area": "Himi",
            "title": "Lunch at the fish market",
            "text": "Himi is yellowtail town. (Photo: くろふね / CC BY 4.0)",
            "photo": [
              "gyoko",
              0
            ]
          },
          {
            "time": "13:05",
            "area": "Himi",
            "title": "Manga Road",
            "text": "The Hattori-kun clock performs on the hour. (Photo: inunami / CC BY 2.0)",
            "photo": [
              "machi",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "Himi",
            "title": "Himi Banya-gai",
            "text": "Lookout, free foot bath, souvenirs. (Photo: くろふね / CC BY 4.0)",
            "photo": [
              "banya",
              0
            ]
          },
          {
            "time": "15:15",
            "area": "Himi",
            "title": "Warm up at the Soyu",
            "text": "Outdoor bath and sauna, ¥950. (Photo: Yasu / CC BY-SA 3.0)",
            "photo": [
              "soyu",
              0
            ]
          },
          {
            "time": "17:12",
            "area": "Himi",
            "title": "Train back to Kanazawa",
            "text": "Take the 16:50 bus to the station; staying later, the 19:35 or 20:17. (Photo: inunami / CC BY 2.0)",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Kanazawa 18:42"
          }
        ]
      },
      "early": {
        "kicker": "Day trip from Kanazawa (leave in the 6 o’clock hour)",
        "h1": "Tateyama in the morning light at Amaharashi, then breakfast at the fish market.",
        "lead": "Reach Amaharashi in the morning, when the Tateyama range is said to be clearest; in winter that’s just after sunrise. Then take the Himi Line into town for a seafood breakfast at the market cafeteria, open from 6:30. Banya-gai’s lookout, a soak at the Soyu bath and the Hattori-kun clock on Manga Road, then an early-afternoon train back, leaving the afternoon free in Kanazawa.",
        "who": [
          "The 6:02 local train from Kanazawa reaches Amaharashi at 7:08 (change at Takaoka)",
          "Tateyama is only visible on clear days; clouds hide it",
          "The Michi-no-Eki opens at 9:00, but its decks and toilets are open 24 hours",
          "The Soyu bath opens at 10:00 on weekdays, 7:00 at weekends. Ask about tattoos at reception",
          "The sea wind is cold in winter: bring gloves and a hat"
        ],
        "day": [
          {
            "time": "6:02",
            "area": "Kanazawa",
            "title": "The first trains",
            "text": "Change at Takaoka for the 6:48 Himi Line.",
            "photo": [
              "kanazawa",
              1
            ],
            "note": "Amaharashi 7:08"
          },
          {
            "time": "7:08",
            "area": "Amaharashi",
            "title": "Meiwa rock and Tateyama in the morning",
            "text": "December sunrise is 6:44–7:03. (Photo: くろふね / CC BY 4.0)",
            "photo": [
              "amaharashi",
              3
            ]
          },
          {
            "time": "9:00",
            "area": "Himi",
            "title": "Breakfast at the fish market",
            "text": "Usually no queue at this time. (Photo: くろふね / CC BY 4.0)",
            "photo": [
              "gyoko",
              0
            ]
          },
          {
            "time": "10:00",
            "area": "Himi",
            "title": "Banya-gai and the Soyu bath",
            "text": "One more look at Tateyama, then a hot bath. (Photo: くろふね / CC BY 4.0)",
            "photo": [
              "banya",
              1
            ]
          },
          {
            "time": "11:55",
            "area": "Himi",
            "title": "The noon clock show",
            "text": "Walk Manga Road to the station. (Photo: inunami / CC BY 2.0)",
            "photo": [
              "machi",
              1
            ]
          },
          {
            "time": "12:46",
            "area": "Himi",
            "title": "Train back to Kanazawa",
            "text": "The afternoon is yours in Kanazawa. (Photo: inunami / CC BY 2.0)",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Kanazawa 14:17"
          }
        ]
      }
    }
  }
};
