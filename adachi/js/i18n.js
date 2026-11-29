/* Page texts in Japanese and English.
   Toshi 個人のマップ。足立美術館（松江駅のまわりのホテルから1日）。写真はオーナーの写真（足立美術館・安来・さぎの湯荘 2025年1月、松江 2024年9月）と Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：late＝9時台に出て安来でゆっくり（data/routes/adachi.json）、early＝朝に美術館・午後は松江（adachi-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/adachi.json の sources）。直すときはこのファイルを直接直してよい */
window.ADACHI_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "足立美術館 松江から1日 Adachi Museum MAP",
    "titleMain": "足立美術館",
    "titleSub": "Adachi Museum of Art, a day from Matsue",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。コースで時間割と順番が変わります。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（安来節演芸館・堀川めぐりの船・宍道湖の夕日の一部の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "pay": "支払い",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや安来市観光協会、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。安来駅（松江からの電車とシャトルバス）は、どの組み合わせでも入ります。",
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
    "swCourse": "1日の過ごし方",
    "courseAria": "1日の過ごし方",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・バス・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、各施設の公式サイトと乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "1日の過ごし方を選ぶ",
          "text": "一覧の上のボタンで「安来でゆっくり（温泉か安来節）」と「朝に美術館・午後は松江」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。安来節演芸館は公演が土日祝だけなので、その日に「行きたい」を押して足します。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、受付の時刻や休みの曜日など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "足立美術館の庭",
      "favText": "白い砂と松の向こうに、本物の山が重なります（2025年1月）。",
      "favPhoto": [
        "adachi",
        0
      ],
      "dealsLead": "JR松江→安来は普通電車で420円、安来駅からのシャトルバスは無料。足立美術館は大人2,500円です。",
      "deals": [
        {
          "name": "JR 松江→安来（普通）",
          "price": "420円",
          "text": "25〜27分。特急なら15分ほど（特急料金が別）。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "足立美術館 無料シャトルバス",
          "price": "無料",
          "text": "安来駅から約20分、1日17往復。定員25人。",
          "url": "https://www.adachi-museum.or.jp/shuttle-bus/"
        },
        {
          "name": "足立美術館",
          "price": "2,500円",
          "text": "大学生2,000円、高校生1,000円、小中学生500円。",
          "url": "https://www.adachi-museum.or.jp/hours-admission"
        },
        {
          "name": "さぎの湯荘 日帰り入浴",
          "price": "1,000円",
          "text": "受付は14:00まで（夜は19:30まで）。",
          "url": "https://www.saginoyusou.com/onsen/index.html"
        },
        {
          "name": "安来節演芸館",
          "price": "1,000円",
          "text": "公演は土日祝の11:20・13:20。",
          "url": "https://www.engei-ap.net/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（安来節演芸館は、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "松江から1日（9時台に出発・安来でゆっくり）",
        "h1": "窓の額縁ごしに日本一の庭。向かいの温泉で温まって、夕方は宍道湖へ。",
        "lead": "白い砂と松の向こうに、本物の山が庭の一部のように重なる足立美術館。窓の枠が額縁になり、壁の穴が掛け軸になります。お昼は池の庭に囲まれた館内の喫茶室で。そのあと美術館の向かいのさぎの湯温泉でひと風呂、土日祝なら安来節とどじょうすくい踊りの公演も。松江駅から普通電車で25分、安来駅からは無料のシャトルバス。夕方は松江に戻って、宍道湖に沈む夕日を見ます。",
        "who": [
          "シャトルバスは定員25人・予約なし。帰りは美術館の入口で整理券を",
          "美術館は一度出ると再入館できません。お昼は館内の喫茶室で",
          "庭は撮影できますが、美術品は撮影禁止。三脚は使えません",
          "さぎの湯荘の日帰り入浴は受付14:00まで。タトゥーの決まりは公式に書かれていません（要確認）",
          "安来節の公演は土日祝だけ（11:20・13:20）。火曜休み",
          "大きなスーツケースはシャトルに乗せられないことも。安来駅のコインロッカーへ"
        ],
        "day": [
          {
            "time": "9:37",
            "area": "JR松江駅",
            "title": "普通電車で安来へ",
            "text": "安来10:04着、10:15の無料シャトルバス。",
            "photo": [
              "yasugi",
              0
            ],
            "note": "美術館 10:35"
          },
          {
            "time": "10:35",
            "area": "足立美術館",
            "title": "窓の額縁ごしに見る庭",
            "text": "ゆっくり見るなら2時間以上。",
            "photo": [
              "adachi",
              0
            ]
          },
          {
            "time": "12:00",
            "area": "足立美術館",
            "title": "池の庭を見ながらお昼",
            "text": "喫茶室「大観」。お食事のラストオーダーは15:00。",
            "photo": [
              "adachi",
              3
            ]
          },
          {
            "time": "13:05",
            "area": "さぎの湯温泉",
            "title": "美術館の前の温泉でひと風呂",
            "text": "受付14:00まで。土日祝は安来節の公演も。",
            "photo": [
              "sagino",
              1
            ]
          },
          {
            "time": "14:30",
            "area": "足立美術館",
            "title": "シャトルバスで安来駅へ",
            "text": "15:05の特急か15:45の普通で松江へ。",
            "photo": [
              "yasugi",
              1
            ]
          },
          {
            "time": "16:25",
            "area": "宍道湖",
            "title": "嫁ヶ島の向こうに沈む夕日",
            "text": "12月の日の入りは16:55ごろ（写真：MaedaAkihiko / CC BY-SA 4.0）。",
            "photo": [
              "shinjiko",
              0
            ],
            "note": "日の入り 16:55（12月）"
          }
        ]
      },
      "early": {
        "kicker": "松江から1日（8時半に出発・午後は松江）",
        "h1": "朝の光の中で日本一の庭。午後は松江城とお堀の船、最後は宍道湖の夕日。",
        "lead": "8:34の電車で安来へ出て、朝のうちに足立美術館へ。白い砂と松の向こうに本物の山が重なる庭を、窓の額縁ごしに眺めます。お昼は館内の喫茶室で早めに。12:00のシャトルバスで戻って、午後は松江。国宝の天守に上り、小さな船でお堀を一周、黒い板塀の塩見縄手を歩いて、宍道湖に沈む夕日まで。松江に1日しかない人にも。",
        "who": [
          "JR松江8:34発の普通電車。安来9:20のシャトルバスで美術館9:40着",
          "帰りは12:00のシャトルバスと12:27の普通電車。美術館の入口で整理券を",
          "美術館は一度出ると再入館できません。お昼は11:00から館内の喫茶室で",
          "松江城の天守の受付は16:30まで（10〜3月）。天守では靴をぬぎます",
          "堀川めぐりは10〜2月は16:00まで",
          "レイクラインと市内のバスは交通系ICカードで乗れます"
        ],
        "day": [
          {
            "time": "8:34",
            "area": "JR松江駅",
            "title": "普通電車で安来へ",
            "text": "安来9:20の無料シャトルバス。",
            "photo": [
              "yasugi",
              0
            ],
            "note": "美術館 9:40"
          },
          {
            "time": "9:40",
            "area": "足立美術館",
            "title": "朝のうちに日本一の庭",
            "text": "窓の枠が額縁、壁の穴が掛け軸に。",
            "photo": [
              "adachi",
              0
            ]
          },
          {
            "time": "12:00",
            "area": "安来 → 松江",
            "title": "シャトルバスと電車で松江へ",
            "text": "12:27の普通で松江12:58着、13:10のバスでお城へ。",
            "photo": [
              "yasugi",
              1
            ]
          },
          {
            "time": "13:20",
            "area": "松江城",
            "title": "国宝の天守に上る",
            "text": "いちばん上から町と宍道湖。天守では靴をぬぎます。",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "14:40",
            "area": "お堀",
            "title": "こたつ船で堀川めぐり",
            "text": "（写真：Spiegel / CC BY 4.0）",
            "photo": [
              "horikawa",
              0
            ]
          },
          {
            "time": "16:35",
            "area": "宍道湖",
            "title": "嫁ヶ島の向こうに沈む夕日",
            "text": "（写真：MaedaAkihiko / CC BY-SA 4.0）",
            "photo": [
              "shinjiko",
              0
            ],
            "note": "日の入り 16:55（12月）"
          }
        ]
      }
    },
    "courseLate": "安来でゆっくり\n温泉か安来節",
    "courseEarly": "朝に美術館\n午後は松江"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Adachi Museum of Art MAP: a day from Matsue",
    "titleMain": "Adachi Museum of Art",
    "titleSub": "足立美術館 松江から1日",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. The timetable and order change with the course. The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of the Yasugi-bushi theatre, the moat boats and some sunsets are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "pay": "Payment",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Yasugi Tourism Association and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Yasugi Station (the train from Matsue and the shuttle bus) is always included.",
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
    "swCourse": "Your day",
    "courseAria": "Your day",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, buses and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 30, 2026 with the official websites and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose your day",
          "text": "Use the buttons above the list: a slow day in Yasugi (a soak or a folk show), or the museum in the morning and Matsue in the afternoon. The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. The Yasugi-bushi theatre has shows only at weekends and on holidays, so add it with “Want to go” on those days."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (entry times, closing days) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "The Adachi Museum garden",
      "favText": "Real mountains rise beyond the white sand and pines (January 2025).",
      "favPhoto": [
        "adachi",
        0
      ],
      "dealsLead": "JR Matsue → Yasugi is ¥420 by local train and the shuttle bus from Yasugi Station is free. The museum is ¥2,500 for adults.",
      "deals": [
        {
          "name": "JR Matsue → Yasugi (local)",
          "price": "¥420",
          "text": "25–27 minutes; about 15 by limited express (extra fee).",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Adachi Museum free shuttle",
          "price": "Free",
          "text": "About 20 minutes from Yasugi Station, 17 a day each way. 25 seats.",
          "url": "https://www.adachi-museum.or.jp/shuttle-bus/"
        },
        {
          "name": "Adachi Museum of Art",
          "price": "¥2,500",
          "text": "University ¥2,000, high school ¥1,000, elementary/junior high ¥500.",
          "url": "https://www.adachi-museum.or.jp/en/hours-admission"
        },
        {
          "name": "Saginoyu-so day bath",
          "price": "¥1,000",
          "text": "Entry until 14:00 (evening until 19:30).",
          "url": "https://www.saginoyusou.com/onsen/index.html"
        },
        {
          "name": "Yasugi-bushi theatre",
          "price": "¥1,000",
          "text": "Shows at 11:20 and 13:20 at weekends and on holidays.",
          "url": "https://www.engei-ap.net/"
        }
      ],
      "footer1": "An original map by Toshi (the Yasugi-bushi theatre is introduced with official information and a photo from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "A day from Matsue (leave after 9, a slow day in Yasugi)",
        "h1": "Japan’s top garden framed by windows, a soak across the road, then sunset over Lake Shinji.",
        "lead": "At the Adachi Museum of Art, real mountains rise beyond the white sand and pines as if part of the garden. Window frames become picture frames and a hole in a wall becomes a hanging scroll. Lunch in the museum café surrounded by the pond garden, then soak in Saginoyu Onsen across the road, or at weekends watch the Yasugi-bushi folk song and loach-scooping dance. It’s 25 minutes from Matsue by local train, then a free shuttle bus from Yasugi Station. In the evening, return to Matsue for the sunset over Lake Shinji.",
        "who": [
          "The shuttle has 25 seats and takes no bookings. For the return, collect a numbered ticket at the museum entrance",
          "No re-entry to the museum, so have lunch in the café inside",
          "You may photograph the garden but not the artworks. No tripods",
          "Day bathing at Saginoyu-so: entry until 14:00. The tattoo policy isn’t given on the official site (please check)",
          "Yasugi-bushi shows only at weekends and on holidays (11:20, 13:20); closed Tuesdays",
          "Large suitcases may not fit on the shuttle; use the coin lockers at Yasugi Station"
        ],
        "day": [
          {
            "time": "9:37",
            "area": "JR Matsue Station",
            "title": "Local train to Yasugi",
            "text": "Yasugi 10:04, then the 10:15 free shuttle.",
            "photo": [
              "yasugi",
              0
            ],
            "note": "Museum 10:35"
          },
          {
            "time": "10:35",
            "area": "Adachi Museum",
            "title": "The garden framed by the windows",
            "text": "Allow at least two hours.",
            "photo": [
              "adachi",
              0
            ]
          },
          {
            "time": "12:00",
            "area": "Adachi Museum",
            "title": "Lunch by the pond garden",
            "text": "The Taikan café; last food order 15:00.",
            "photo": [
              "adachi",
              3
            ]
          },
          {
            "time": "13:05",
            "area": "Saginoyu Onsen",
            "title": "A soak across the road",
            "text": "Entry until 14:00. At weekends, the Yasugi-bushi show is an option.",
            "photo": [
              "sagino",
              1
            ]
          },
          {
            "time": "14:30",
            "area": "Adachi Museum",
            "title": "Shuttle back to Yasugi",
            "text": "The 15:05 limited express or the 15:45 local to Matsue.",
            "photo": [
              "yasugi",
              1
            ]
          },
          {
            "time": "16:25",
            "area": "Lake Shinji",
            "title": "Sunset beyond Yomegashima",
            "text": "In December the sun sets about 16:55 (photo: MaedaAkihiko / CC BY-SA 4.0).",
            "photo": [
              "shinjiko",
              0
            ],
            "note": "Sunset 16:55 (Dec)"
          }
        ]
      },
      "early": {
        "kicker": "A day from Matsue (leave at 8:30, Matsue in the afternoon)",
        "h1": "Japan’s top garden in the morning, Matsue Castle and the moat after lunch, then the sunset.",
        "lead": "Take the 8:34 train to Yasugi and reach the Adachi Museum in the morning, when you can take in the garden of white sand, pines and real mountains through the window frames. Have an early lunch in the museum café, catch the 12:00 shuttle back, and spend the afternoon in Matsue: climb the National Treasure keep, go round the moat by small boat, walk the black board fences of Shiomi Nawate and finish with the sunset over Lake Shinji. Good if you have only one day around Matsue.",
        "who": [
          "The 8:34 local train from JR Matsue, then the 9:20 shuttle from Yasugi, reaching the museum at 9:40",
          "Back on the 12:00 shuttle and the 12:27 local train; collect a numbered ticket at the museum entrance",
          "No re-entry to the museum; the café inside serves food from 11:00",
          "Last entry to Matsue Castle’s keep is 16:30 (October–March). Shoes off inside",
          "The moat boats run until 16:00 from October to February",
          "IC cards work on the Lake Line and city buses"
        ],
        "day": [
          {
            "time": "8:34",
            "area": "JR Matsue Station",
            "title": "Local train to Yasugi",
            "text": "The 9:20 free shuttle from Yasugi.",
            "photo": [
              "yasugi",
              0
            ],
            "note": "Museum 9:40"
          },
          {
            "time": "9:40",
            "area": "Adachi Museum",
            "title": "Japan’s top garden in the morning",
            "text": "Windows as picture frames, a wall as a hanging scroll.",
            "photo": [
              "adachi",
              0
            ]
          },
          {
            "time": "12:00",
            "area": "Yasugi → Matsue",
            "title": "Shuttle and train back to Matsue",
            "text": "The 12:27 local reaches Matsue at 12:58; the 13:10 bus to the castle.",
            "photo": [
              "yasugi",
              1
            ]
          },
          {
            "time": "13:20",
            "area": "Matsue Castle",
            "title": "Up the National Treasure keep",
            "text": "The town and Lake Shinji from the top. Shoes off inside.",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "14:40",
            "area": "Castle moat",
            "title": "Round the moat in a kotatsu boat",
            "text": "(photo: Spiegel / CC BY 4.0)",
            "photo": [
              "horikawa",
              0
            ]
          },
          {
            "time": "16:35",
            "area": "Lake Shinji",
            "title": "Sunset beyond Yomegashima",
            "text": "(photo: MaedaAkihiko / CC BY-SA 4.0)",
            "photo": [
              "shinjiko",
              0
            ],
            "note": "Sunset 16:55 (Dec)"
          }
        ]
      }
    },
    "courseLate": "Slow day in Yasugi\nonsen or folk show",
    "courseEarly": "Museum in the morning\nMatsue after lunch"
  }
};
