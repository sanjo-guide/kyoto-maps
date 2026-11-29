/* Page texts in Japanese and English.
   Toshi 個人のマップ。出雲大社と稲佐の浜（松江駅のまわりのホテルから一畑電車で1日）。写真はほとんど Wikimedia Commons（松江しんじ湖温泉駅と宍道湖の一部はオーナーの写真）。
   コースは2つ（一覧の上のボタン）：winter＝10〜2月（data/routes/izumo.json。稲佐の浜の夕日で終わる）、summer＝3〜9月（izumo-summer.json。松江に戻って宍道湖の夕日）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/izumo.json の sources）。直すときはこのファイルを直接直してよい */
window.IZUMO_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "出雲大社と稲佐の浜 松江から1日 Izumo MAP",
    "titleMain": "出雲大社と稲佐の浜",
    "titleSub": "Izumo Taisha & Inasa Beach, a day from Matsue",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。電車の時刻は平日と土日祝で違うので、両方書いてあります。季節（日の入りの時刻）で時間割が変わります。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（出雲の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "pay": "支払い",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや出雲観光協会、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
    "unchecked": "{d}の時点で、公式サイトでは確認できなかった情報です（要確認）。行く前に最新の情報を確かめてください。",
    "checkedDate": "2026年11月30日",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。行きの一畑電車と帰りの駅は、どの組み合わせでも入ります。",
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
    "swCourse": "季節（日の入り）",
    "courseAria": "季節（日の入り）",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・バス・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、一畑電車・各施設の公式サイト、出雲観光協会と乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "季節を選ぶ",
          "text": "一覧の上のボタンで「10〜2月」と「3〜9月」を選べます。冬は稲佐の浜の夕日で終わり、夏は松江に戻って宍道湖の夕日を見ます。最初は今日の日付の季節で開きます。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。旧大社駅などは「行きたい」で足したり外したりできます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、閉まる時刻や休みの曜日など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "神楽殿の大しめ縄",
      "favText": "長さ約13m、重さ5.2トン。拝殿ではなく神楽殿にあります（写真：Kanesue / CC BY 4.0）。",
      "favPhoto": [
        "taisha",
        1
      ],
      "dealsLead": "一畑電車は松江しんじ湖温泉→出雲大社前が片道900円、1日フリー乗車券は1,800円。古代出雲歴史博物館の常設展とのセット券なら1,900円です。出雲大社の参拝は無料。",
      "deals": [
        {
          "name": "一畑電車 松江しんじ湖温泉→出雲大社前",
          "price": "900円",
          "text": "朝の急行は乗り換えなし。ほかは川跡で乗り換え。",
          "url": "https://railway.ichibata.co.jp/operate/timetable/list/"
        },
        {
          "name": "一畑電車 1日フリー乗車券",
          "price": "1,800円",
          "text": "その日だけ全線乗り降り自由。",
          "url": "https://railway.ichibata.co.jp/tichet/free/"
        },
        {
          "name": "博物館入場券＆フリーチケット",
          "price": "1,900円",
          "text": "1日フリー乗車券と古代出雲歴史博物館の常設展。大人だけ。",
          "url": "https://railway.ichibata.co.jp/tichet/izm/"
        },
        {
          "name": "松江駅→松江しんじ湖温泉駅（バス）",
          "price": "250円",
          "text": "15〜20分。交通系ICカード可。",
          "url": "https://matsue-bus.jp/"
        },
        {
          "name": "旧大社駅",
          "price": "300円",
          "text": "9:00〜16:30、水曜休み。",
          "url": "https://www.city.izumo.shimane.jp/www/contents/1774490872516/files/shiryo3.pdf"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（出雲の場所は、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "winter": {
        "kicker": "松江から一畑電車で1日（10〜2月・稲佐の浜の夕日）",
        "h1": "湖の岸を電車で走って、大しめ縄の出雲大社へ。最後は神話の浜の夕日。",
        "lead": "朝の急行で宍道湖の北の岸を走り、ステンドグラスの駅舎の出雲大社前へ。松の参道を下って拝殿と国宝の御本殿、長さ13mの大しめ縄の神楽殿。お昼は大鳥居の前で割子そばとぜんざい。古代出雲歴史博物館で巨大な柱を見て、修理を終えた旧大社駅へ。冬は日の入りが17時ごろなので、稲佐の浜で弁天島の向こうに沈む夕日を見てから、18時台の電車で松江に戻ります。",
        "who": [
          "朝の急行は平日9:26、土日祝9:02（松江しんじ湖温泉駅）。松江駅前から8:30ごろのバスで",
          "一畑電車で交通系ICカードが使えるかは公式に書かれていません。駅できっぷを",
          "御本殿の裏（素鵞社など）は16:30に閉まります",
          "古代出雲歴史博物館は第1・第3火曜、旧大社駅は水曜が休み",
          "ご縁横丁は12〜2月は17:00まで",
          "帰りの最終は平日21:41、土日祝20:49（出雲大社前）"
        ],
        "day": [
          {
            "time": "9:26",
            "area": "松江しんじ湖温泉",
            "title": "急行「出雲大社号」で出雲へ",
            "text": "土日祝は9:02発。湖の北の岸を走ります（写真：Cassiopeia sweet / パブリックドメイン）。",
            "photo": [
              "ichibata",
              0
            ],
            "note": "出雲大社前 10:11"
          },
          {
            "time": "10:25",
            "area": "出雲大社",
            "title": "大しめ縄と御本殿、素鵞社",
            "text": "御本殿の裏は16:30まで（写真：Kanesue / CC BY 4.0）。",
            "photo": [
              "taisha",
              1
            ]
          },
          {
            "time": "12:00",
            "area": "大鳥居の前",
            "title": "割子そばとぜんざい",
            "text": "（写真：J.Yoshiiiiiiii / CC BY-SA 4.0）",
            "photo": [
              "goen",
              0
            ]
          },
          {
            "time": "13:00",
            "area": "古代出雲歴史博物館",
            "title": "境内から出た巨大な柱、宇豆柱",
            "text": "第1・第3火曜は休み（写真：micra / CC BY-SA 3.0）。",
            "photo": [
              "museum",
              0
            ]
          },
          {
            "time": "14:40",
            "area": "旧大社駅",
            "title": "修理を終えた昔の駅",
            "text": "水曜は休み（写真：Vetalapancavimsatika / CC BY-SA 4.0）。",
            "photo": [
              "kyutaisha",
              0
            ]
          },
          {
            "time": "15:50",
            "area": "稲佐の浜",
            "title": "弁天島の向こうに沈む夕日",
            "text": "12月の日の入りは17時ごろ（写真：Raita Futo / CC BY 2.0）。",
            "photo": [
              "inasa",
              0
            ]
          },
          {
            "time": "18:07",
            "area": "出雲大社前",
            "title": "電車で松江へ、駅の足湯で温まる",
            "text": "土日祝は18:04発。",
            "photo": [
              "kaeri",
              2
            ],
            "note": "松江しんじ湖温泉 19:10"
          }
        ]
      },
      "summer": {
        "kicker": "松江から一畑電車で1日（3〜9月・宍道湖の夕日）",
        "h1": "湖の岸を電車で走って出雲大社へ。夕方は松江に戻って宍道湖の夕日。",
        "lead": "朝の急行で宍道湖の北の岸を走り、ステンドグラスの駅舎の出雲大社前へ。松の参道を下って拝殿と国宝の御本殿、長さ13mの大しめ縄の神楽殿。お昼は大鳥居の前で割子そばとぜんざい。古代出雲歴史博物館で巨大な柱を見て、昼の稲佐の浜へ。夏は日の入りが19時すぎ（6〜7月）なので、16:20の電車で松江に戻り、駅の足湯で休んでから、宍道湖に沈む夕日を見に行けます。",
        "who": [
          "朝の急行は平日9:26、土日祝9:02（松江しんじ湖温泉駅）。松江駅前から8:30ごろのバスで",
          "一畑電車で交通系ICカードが使えるかは公式に書かれていません。駅できっぷを",
          "御本殿の裏（素鵞社など）は16:30に閉まります",
          "古代出雲歴史博物館は第1・第3火曜、旧大社駅は水曜が休み",
          "稲佐の浜で夕日まで残るなら、帰りは平日20:16・土日祝20:49の電車",
          "県立美術館は3〜9月、日の入りの30分後まで（火曜休み）"
        ],
        "day": [
          {
            "time": "9:26",
            "area": "松江しんじ湖温泉",
            "title": "急行「出雲大社号」で出雲へ",
            "text": "土日祝は9:02発。湖の北の岸を走ります（写真：Cassiopeia sweet / パブリックドメイン）。",
            "photo": [
              "ichibata",
              0
            ],
            "note": "出雲大社前 10:11"
          },
          {
            "time": "10:25",
            "area": "出雲大社",
            "title": "大しめ縄と御本殿、素鵞社",
            "text": "御本殿の裏は16:30まで（写真：Kanesue / CC BY 4.0）。",
            "photo": [
              "taisha",
              1
            ]
          },
          {
            "time": "12:00",
            "area": "大鳥居の前",
            "title": "割子そばとぜんざい",
            "text": "（写真：J.Yoshiiiiiiii / CC BY-SA 4.0）",
            "photo": [
              "goen",
              0
            ]
          },
          {
            "time": "13:00",
            "area": "古代出雲歴史博物館",
            "title": "境内から出た巨大な柱、宇豆柱",
            "text": "第1・第3火曜は休み（写真：micra / CC BY-SA 3.0）。",
            "photo": [
              "museum",
              0
            ]
          },
          {
            "time": "14:40",
            "area": "稲佐の浜",
            "title": "神話の浜と弁天島",
            "text": "（写真：Raita Futo / CC BY 2.0）",
            "photo": [
              "inasa",
              0
            ]
          },
          {
            "time": "16:20",
            "area": "出雲大社前",
            "title": "電車で松江へ、駅の足湯でひと休み",
            "text": "平日は17:26、土日祝は17:24着。",
            "photo": [
              "kaeri",
              2
            ]
          },
          {
            "time": "18:40",
            "area": "宍道湖",
            "title": "宍道湖に沈む夕日",
            "text": "夕日のバスで湖岸へ（写真：MaedaAkihiko / CC BY-SA 4.0）。",
            "photo": [
              "shinjiko",
              0
            ],
            "note": "日の入り 19:20ごろ（6〜7月）"
          }
        ]
      }
    },
    "courseWinter": "10〜2月\n稲佐の浜で夕日",
    "courseSummer": "3〜9月\n宍道湖で夕日"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Izumo Taisha & Inasa Beach MAP: a day from Matsue",
    "titleMain": "Izumo Taisha & Inasa Beach",
    "titleSub": "出雲大社と稲佐の浜 松江から1日",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Train times differ on weekdays and at weekends, so both are given. The timetable changes with the season (the sunset time). The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (the Izumo photos are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "pay": "Payment",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Izumo Tourism Association and a route planner on {d}. Details can change, so please check before you go.",
    "unchecked": "Could not be confirmed on an official website as of {d}. Please check the latest information before you go.",
    "checkedDate": "Nov 30, 2026",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. The Ichibata train out and the station back are always included.",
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
    "swCourse": "Season (sunset)",
    "courseAria": "Season (sunset)",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, buses and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 30, 2026 with the Ichibata and other official websites, the Izumo Tourism Association and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose the season",
          "text": "Use the buttons above the list: October–February ends with sunset at Inasa Beach; March–September goes back to Matsue for sunset over Lake Shinji. The map opens on today’s season."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. Add or drop places such as the old Taisha Station with “Want to go”."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (closing times, closing days) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "The giant rope at the Kagura-den",
      "favText": "About 13 m long and 5.2 tonnes, at the Kagura-den rather than the worship hall (photo: Kanesue / CC BY 4.0).",
      "favPhoto": [
        "taisha",
        1
      ],
      "dealsLead": "The Ichibata train from Matsue Shinjiko Onsen to Izumo Taisha-mae is ¥900 one way; a one-day pass is ¥1,800, or ¥1,900 with entry to the Museum of Ancient Izumo. Visiting the shrine is free.",
      "deals": [
        {
          "name": "Ichibata: Matsue Shinjiko Onsen → Izumo Taisha-mae",
          "price": "¥900",
          "text": "The morning express is direct; other trains change at Kawato.",
          "url": "https://railway.ichibata.co.jp/operate/timetable/list/"
        },
        {
          "name": "Ichibata one-day pass",
          "price": "¥1,800",
          "text": "Unlimited rides on the day.",
          "url": "https://railway.ichibata.co.jp/tichet/free/"
        },
        {
          "name": "Museum + one-day pass set",
          "price": "¥1,900",
          "text": "One-day pass plus the Museum of Ancient Izumo. Adults only.",
          "url": "https://railway.ichibata.co.jp/tichet/izm/"
        },
        {
          "name": "Bus: Matsue Sta. → Matsue Shinjiko Onsen",
          "price": "¥250",
          "text": "15–20 minutes. IC cards OK.",
          "url": "https://matsue-bus.jp/"
        },
        {
          "name": "Old Taisha Station",
          "price": "¥300",
          "text": "9:00–16:30, closed Wednesdays.",
          "url": "https://www.city.izumo.shimane.jp/www/contents/1774490872516/files/shiryo3.pdf"
        }
      ],
      "footer1": "An original map by Toshi (the Izumo places are introduced with official information and photos from Wikimedia Commons)."
    },
    "introFor": {
      "winter": {
        "kicker": "A day from Matsue by the Ichibata train (Oct–Feb, sunset at Inasa Beach)",
        "h1": "By train along Lake Shinji to Izumo Taisha’s giant rope, then sunset on the beach of the myths.",
        "lead": "Take the morning express along the north shore of Lake Shinji to the stained-glass station at Izumo Taisha-mae. Walk the pine approach to the worship hall and the National Treasure main hall, and see the 13-metre straw rope at the Kagura-den. Lunch on warigo soba and zenzai by the big torii, see the giant pillar at the Museum of Ancient Izumo, and visit the restored old Taisha Station. In winter the sun sets around 17:00, so watch it go down beyond Bentenjima at Inasa Beach, then take an evening train back to Matsue.",
        "who": [
          "The morning express leaves Matsue Shinjiko Onsen at 9:26 on weekdays, 9:02 at weekends; take a bus around 8:30 from Matsue Station",
          "The Ichibata website doesn’t say whether IC cards work on the train; buy a ticket at the station",
          "The area behind the main hall (incl. Soga-no-yashiro) closes at 16:30",
          "The Museum of Ancient Izumo closes on the 1st and 3rd Tuesdays; the old Taisha Station on Wednesdays",
          "Goen Yokocho closes at 17:00 from December to February",
          "Last train back: 21:41 on weekdays, 20:49 at weekends (from Izumo Taisha-mae)"
        ],
        "day": [
          {
            "time": "9:26",
            "area": "Matsue Shinjiko Onsen",
            "title": "The express to Izumo",
            "text": "9:02 at weekends. The line runs along the north shore of the lake (photo: Cassiopeia sweet / public domain).",
            "photo": [
              "ichibata",
              0
            ],
            "note": "Izumo Taisha-mae 10:11"
          },
          {
            "time": "10:25",
            "area": "Izumo Taisha",
            "title": "The giant rope, the main hall and Soga-no-yashiro",
            "text": "The area behind the main hall closes at 16:30 (photo: Kanesue / CC BY 4.0).",
            "photo": [
              "taisha",
              1
            ]
          },
          {
            "time": "12:00",
            "area": "By the big torii",
            "title": "Warigo soba and zenzai",
            "text": "(photo: J.Yoshiiiiiiii / CC BY-SA 4.0)",
            "photo": [
              "goen",
              0
            ]
          },
          {
            "time": "13:00",
            "area": "Museum of Ancient Izumo",
            "title": "The giant Uzubashira pillar",
            "text": "Closed 1st and 3rd Tuesdays (photo: micra / CC BY-SA 3.0).",
            "photo": [
              "museum",
              0
            ]
          },
          {
            "time": "14:40",
            "area": "Old Taisha Station",
            "title": "The restored old station",
            "text": "Closed Wednesdays (photo: Vetalapancavimsatika / CC BY-SA 4.0).",
            "photo": [
              "kyutaisha",
              0
            ]
          },
          {
            "time": "15:50",
            "area": "Inasa Beach",
            "title": "Sunset beyond Bentenjima",
            "text": "In December the sun sets around 17:00 (photo: Raita Futo / CC BY 2.0).",
            "photo": [
              "inasa",
              0
            ]
          },
          {
            "time": "18:07",
            "area": "Izumo Taisha-mae",
            "title": "Train back to Matsue, then the station footbath",
            "text": "18:04 at weekends.",
            "photo": [
              "kaeri",
              2
            ],
            "note": "Matsue Shinjiko Onsen 19:10"
          }
        ]
      },
      "summer": {
        "kicker": "A day from Matsue by the Ichibata train (Mar–Sep, sunset at Lake Shinji)",
        "h1": "By train along Lake Shinji to Izumo Taisha, then back to Matsue for sunset over the lake.",
        "lead": "Take the morning express along the north shore of Lake Shinji to the stained-glass station at Izumo Taisha-mae. Walk the pine approach to the worship hall and the National Treasure main hall, and see the 13-metre straw rope at the Kagura-den. Lunch on warigo soba and zenzai by the big torii, see the giant pillar at the Museum of Ancient Izumo, and walk to Inasa Beach in the afternoon. In June and July the sun sets after 19:00, so take the 16:20 train back, rest in the station footbath, and go and watch the sun set over Lake Shinji.",
        "who": [
          "The morning express leaves Matsue Shinjiko Onsen at 9:26 on weekdays, 9:02 at weekends; take a bus around 8:30 from Matsue Station",
          "The Ichibata website doesn’t say whether IC cards work on the train; buy a ticket at the station",
          "The area behind the main hall (incl. Soga-no-yashiro) closes at 16:30",
          "The Museum of Ancient Izumo closes on the 1st and 3rd Tuesdays; the old Taisha Station on Wednesdays",
          "To stay at Inasa Beach for the sunset, take the 20:16 train back on weekdays or 20:49 at weekends",
          "The art museum by Lake Shinji stays open until 30 minutes after sunset from March to September (closed Tuesdays)"
        ],
        "day": [
          {
            "time": "9:26",
            "area": "Matsue Shinjiko Onsen",
            "title": "The express to Izumo",
            "text": "9:02 at weekends. The line runs along the north shore of the lake (photo: Cassiopeia sweet / public domain).",
            "photo": [
              "ichibata",
              0
            ],
            "note": "Izumo Taisha-mae 10:11"
          },
          {
            "time": "10:25",
            "area": "Izumo Taisha",
            "title": "The giant rope, the main hall and Soga-no-yashiro",
            "text": "The area behind the main hall closes at 16:30 (photo: Kanesue / CC BY 4.0).",
            "photo": [
              "taisha",
              1
            ]
          },
          {
            "time": "12:00",
            "area": "By the big torii",
            "title": "Warigo soba and zenzai",
            "text": "(photo: J.Yoshiiiiiiii / CC BY-SA 4.0)",
            "photo": [
              "goen",
              0
            ]
          },
          {
            "time": "13:00",
            "area": "Museum of Ancient Izumo",
            "title": "The giant Uzubashira pillar",
            "text": "Closed 1st and 3rd Tuesdays (photo: micra / CC BY-SA 3.0).",
            "photo": [
              "museum",
              0
            ]
          },
          {
            "time": "14:40",
            "area": "Inasa Beach",
            "title": "The beach of the myths",
            "text": "(photo: Raita Futo / CC BY 2.0)",
            "photo": [
              "inasa",
              0
            ]
          },
          {
            "time": "16:20",
            "area": "Izumo Taisha-mae",
            "title": "Train back to Matsue, rest in the station footbath",
            "text": "Arrives 17:26 on weekdays, 17:24 at weekends.",
            "photo": [
              "kaeri",
              2
            ]
          },
          {
            "time": "18:40",
            "area": "Lake Shinji",
            "title": "Sunset over Lake Shinji",
            "text": "Take the sunset bus to the shore (photo: MaedaAkihiko / CC BY-SA 4.0).",
            "photo": [
              "shinjiko",
              0
            ],
            "note": "Sunset about 19:20 (Jun–Jul)"
          }
        ]
      }
    },
    "courseWinter": "Oct–Feb\nsunset at Inasa Beach",
    "courseSummer": "Mar–Sep\nsunset at Lake Shinji"
  }
};
