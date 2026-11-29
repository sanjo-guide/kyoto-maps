/* Page texts in Japanese and English.
   Toshi 個人のマップ。広島 平和記念公園と原爆ドーム（広島駅〜八丁堀のホテルから）。写真はオーナーの写真（2023-08・2026-02。広島のページの写真と写真アプリ）と、
   おりづるタワーの展望台・袋町の被爆建物は Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：late＝9時ごろに出発・資料館は夕方（data/routes/hiroshima-peace.json）、early＝朝7:30の資料館から（hiroshima-peace-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/hiroshima-peace.json の sources）。直すときはこのファイルを直接直してよい */
window.HIROSHIMA_PEACE_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "広島 平和記念公園と原爆ドーム Hiroshima Peace Park MAP",
    "titleMain": "広島 平和記念公園と原爆ドーム",
    "titleSub": "Hiroshima: the Peace Park and the Atomic Bomb Dome",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。路面電車は数分おきに走っています。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（おりづるタワーの展望台と袋町の被爆建物の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "pay": "支払い",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや広島市、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。広島駅の電停は、どの組み合わせでも入ります。",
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
    "courseLate": "9時ごろに出発\n資料館は夕方に",
    "courseEarly": "朝7:30の\n資料館から",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "路面電車・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、各施設の公式サイトと乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "出発の時間を選ぶ",
          "text": "一覧の上のボタンで「9時ごろに出発（資料館は夕方に）」と「朝7:30の資料館から」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。晩ごはんは広島駅の「ひこ」が入っていて、街なかで食べるなら「がんすけ」を選べます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、予約が必要な時間・休みの日など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "慰霊碑のアーチと原爆ドーム",
      "favText": "資料館の側から見ると、アーチの中に平和の灯と原爆ドームが一直線に並びます。",
      "favPhoto": [
        "park",
        0
      ],
      "dealsLead": "路面電車はどこまで乗っても240円（交通系ICカード可）。資料館は大人200円、おりづるタワーの屋上は2,200円。原爆ドーム・公園・追悼平和祈念館・袋町の被爆建物は無料です。",
      "deals": [
        {
          "name": "路面電車（広島電鉄）",
          "price": "240円",
          "text": "どこまで乗っても同じ。ICカードは乗るとき・降りるときにタッチ。",
          "url": "https://www.hiroden.co.jp/topics/2026/pdf/0604-mobirydays/20260701-use.pdf"
        },
        {
          "name": "広島平和記念資料館",
          "price": "200円",
          "text": "高校生100円、中学生以下無料。朝と夕方の予約制の時間はWEBチケットで。",
          "url": "https://hpmmuseum.jp/modules/info/index.php?action=PageView&page_id=475"
        },
        {
          "name": "資料館の音声ガイド",
          "price": "500円",
          "text": "15言語、約70分。東館1階で借りる。",
          "url": "https://hpmmuseum.jp/modules/info/index.php?action=PageView&page_id=6"
        },
        {
          "name": "おりづるタワー 屋上展望台",
          "price": "2,200円",
          "text": "中高生1,400円、小学生900円。入場は17:30まで。",
          "url": "https://www.orizurutower.jp/user-guide/ticket/"
        },
        {
          "name": "ひろしま世界遺産航路（宮島へ）",
          "price": "2,400円",
          "text": "元安橋から宮島まで高速船で45分。宮島訪問税100円が別に。",
          "url": "https://www.aqua-net-h.co.jp/heritage/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（おりづるタワーの展望台と袋町の被爆建物は、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "広島駅から（9時ごろに出発）",
        "h1": "原爆ドームの前に立ち、公園を歩き、夕方の静かな資料館へ。",
        "lead": "1945年8月6日の朝、この街の上で原子爆弾が爆発しました。骨組みだけが残った原爆ドーム、折り鶴に囲まれた原爆の子の像、焼けた壁に伝言が残る小学校。お昼は鉄板の前でお好み焼き、午後はおりづるタワーの屋上から公園を見下ろします。平和記念資料館は、昼の混雑を避けて夕方の予約制の時間に。広島駅から路面電車で15分です。",
        "who": [
          "資料館は日中たいへん混む。夕方の予約制の時間（12〜2月16:30、3〜11月17:30）はWEBチケットだけ。90日前から予約できる",
          "資料館には大きな荷物を持ち込めない。東館1階のコインロッカーへ",
          "路面電車は240円。ICカードは乗るとき・降りるときにタッチ。ジャパンレールパスは使えない",
          "次郎吉とがんすけは公式の案内がなく、時間は要確認（次郎吉はRettyで月曜休み）",
          "旧日本銀行広島支店は10:00から。年末年始は休みの施設が多い",
          "資料館にはつらい展示もある"
        ],
        "day": [
          {
            "time": "9:00",
            "area": "広島駅",
            "title": "路面電車で原爆ドーム前へ",
            "text": "2号線か6号線、15分、240円。",
            "photo": [
              "start",
              0
            ],
            "note": "原爆ドーム前 9:17"
          },
          {
            "time": "9:20",
            "area": "平和記念公園",
            "title": "原爆ドーム",
            "text": "柵の外から、ぐるりと一周。",
            "photo": [
              "dome",
              1
            ]
          },
          {
            "time": "9:50",
            "area": "平和記念公園",
            "title": "原爆の子の像と慰霊碑",
            "text": "アーチの中に平和の灯と原爆ドーム。",
            "photo": [
              "park",
              0
            ]
          },
          {
            "time": "11:05",
            "area": "袋町",
            "title": "被爆した銀行と小学校",
            "text": "どちらも無料。（写真：そらみみ / CC BY-SA 4.0）",
            "photo": [
              "fukuro",
              0
            ]
          },
          {
            "time": "11:50",
            "area": "中町",
            "title": "お好み焼きのお昼",
            "text": "店名の「次郎吉」を。",
            "photo": [
              "jirokichi",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "紙屋町",
            "title": "おりづるタワーの屋上",
            "text": "公園と原爆ドームを上から。（写真：Geertchaos / CC BY-SA 4.0）",
            "photo": [
              "orizuru",
              0
            ]
          },
          {
            "time": "16:30",
            "area": "平和記念公園",
            "title": "夕方の平和記念資料館",
            "text": "予約制の時間に。3〜11月は17:30から。",
            "photo": [
              "museum",
              0
            ]
          },
          {
            "time": "18:30",
            "area": "広島駅",
            "title": "駅前ひろばでお好み焼き",
            "text": "23時まで。3〜11月は19:30ごろに。",
            "photo": [
              "hiko",
              0
            ]
          }
        ]
      },
      "early": {
        "kicker": "広島駅から（朝7時ごろに出発）",
        "h1": "開館の7:30、まだ静かな資料館から。そのあと公園と原爆ドームへ。",
        "lead": "朝いちばんの平和記念資料館で、遺品と写真にゆっくり向き合う。外に出たら、慰霊碑のアーチの向こうに平和の灯と原爆ドーム。おりづるタワーの屋上から公園を見下ろし、お昼はお好み焼き、焼けた壁に伝言が残る袋町の小学校へ。午後は自由に。",
        "who": [
          "7:30〜8:30の入館はWEBチケットだけ（当日券なし）。90日前から予約",
          "平日は広島駅7:08発、土日祝は7:05発の路面電車で原爆ドーム前へ",
          "朝ごはんは宿か駅で軽く",
          "大きな荷物は東館1階のコインロッカーへ",
          "次郎吉は公式の案内がなく、時間は要確認（Rettyで月曜休み）",
          "午後は広島城と縮景園のマップか、元安橋から高速船で宮島へ"
        ],
        "day": [
          {
            "time": "7:08",
            "area": "広島駅",
            "title": "朝の路面電車",
            "text": "土日祝は7:05発。",
            "photo": [
              "start",
              0
            ],
            "note": "原爆ドーム前 7:23"
          },
          {
            "time": "7:30",
            "area": "平和記念公園",
            "title": "開館すぐの資料館",
            "text": "予約制の時間（WEBチケット）。",
            "photo": [
              "museum",
              0
            ]
          },
          {
            "time": "9:35",
            "area": "平和記念公園",
            "title": "慰霊碑と原爆の子の像",
            "text": "アーチの中に平和の灯と原爆ドーム。",
            "photo": [
              "park",
              0
            ]
          },
          {
            "time": "10:20",
            "area": "平和記念公園",
            "title": "原爆ドーム",
            "text": "相生橋を渡って。",
            "photo": [
              "dome",
              0
            ]
          },
          {
            "time": "10:45",
            "area": "紙屋町",
            "title": "おりづるタワーの屋上",
            "text": "10:00から。（写真：Geertchaos / CC BY-SA 4.0）",
            "photo": [
              "orizuru",
              0
            ]
          },
          {
            "time": "12:00",
            "area": "中町",
            "title": "お好み焼きのお昼",
            "text": "店名の「次郎吉」を。",
            "photo": [
              "jirokichi",
              0
            ]
          },
          {
            "time": "13:05",
            "area": "袋町",
            "title": "被爆した銀行と小学校",
            "text": "どちらも無料。（写真：そらみみ / CC BY-SA 4.0）",
            "photo": [
              "fukuro",
              0
            ]
          },
          {
            "time": "13:45",
            "area": "本通",
            "title": "本通、午後は自由に",
            "text": "宮島へ行くなら、元安橋から15:05の高速船。",
            "photo": [
              "hondori",
              0
            ]
          }
        ]
      }
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Hiroshima Peace Park MAP: the Peace Park and the Atomic Bomb Dome",
    "titleMain": "Hiroshima: Peace Park &amp; the Dome",
    "titleSub": "広島 平和記念公園と原爆ドーム",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Streetcars run every few minutes. The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of the Orizuru Tower deck and the A-bombed buildings in Fukuromachi are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "pay": "Payment",
    "cash": "Bring cash",
    "checked": "Checked on official websites, Hiroshima City and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. The Hiroshima Station streetcar stop is always included.",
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
    "courseLate": "Leave around 9\nmuseum in the evening",
    "courseEarly": "Museum at\n7:30 opening",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Streetcar and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 30, 2026 with the official sites and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a start time",
          "text": "Use the buttons above the list: leave around 9 and see the museum in the evening, or start with the museum at its 7:30 opening. The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. Dinner is at Hiko by the station; choose Gansuke to eat in town instead."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (booked times, closing days) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "The Cenotaph’s arch and the Dome",
      "favText": "From the museum side, the Flame of Peace and the Atomic Bomb Dome line up inside the arch.",
      "favPhoto": [
        "park",
        0
      ],
      "dealsLead": "Streetcars cost ¥240 for any distance (IC cards OK). The museum is ¥200 and the Orizuru Tower roof ¥2,200. The Dome, the park, the Memorial Hall and the Fukuromachi buildings are free.",
      "deals": [
        {
          "name": "Streetcar (Hiroden)",
          "price": "¥240",
          "text": "Same fare for any distance. Tap your IC card when you get on and off.",
          "url": "https://www.hiroden.co.jp/topics/2026/pdf/0604-mobirydays/20260701-use.pdf"
        },
        {
          "name": "Peace Memorial Museum",
          "price": "¥200",
          "text": "High school ¥100, junior high and under free. Booked morning and evening slots by web ticket.",
          "url": "https://hpmmuseum.jp/?lang=eng"
        },
        {
          "name": "Museum audio guide",
          "price": "¥500",
          "text": "15 languages, about 70 minutes; East Building 1F.",
          "url": "https://hpmmuseum.jp/?lang=eng"
        },
        {
          "name": "Orizuru Tower roof deck",
          "price": "¥2,200",
          "text": "Secondary ¥1,400, elementary ¥900. Entry until 17:30.",
          "url": "https://www.orizurutower.jp/user-guide/ticket/"
        },
        {
          "name": "World Heritage Sea Route (to Miyajima)",
          "price": "¥2,400",
          "text": "Fast boat from Motoyasu Bridge, 45 minutes. Plus the ¥100 Miyajima visitor tax.",
          "url": "https://www.aqua-net-h.co.jp/heritage/"
        }
      ],
      "footer1": "An original map by Toshi (the Orizuru Tower deck and the Fukuromachi buildings are described from official information, with photos from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "From Hiroshima Station (leave around 9)",
        "h1": "Stand before the Dome, walk the park, and see the museum in the quiet of the evening.",
        "lead": "On the morning of 6 August 1945 an atomic bomb exploded above this city. The Dome with only its frame left, the Children’s Peace Monument surrounded by paper cranes, a school whose burnt walls still carry messages. Okonomiyaki off the griddle for lunch, then the park from the roof of the Orizuru Tower. The Peace Memorial Museum is very busy in the daytime, so you see it in its booked evening slot. Fifteen minutes from Hiroshima Station by streetcar.",
        "who": [
          "The museum is very crowded in the daytime. The booked evening slot (16:30 Dec–Feb, 17:30 Mar–Nov) is web tickets only, bookable 90 days ahead",
          "No large bags in the museum; use the coin lockers on East Building 1F",
          "Streetcars ¥240; tap your IC card on and off. The Japan Rail Pass is not valid",
          "Jirokichi and Gansuke have no official hours (please check; Retty lists Jirokichi as closed Mondays)",
          "The old Bank of Japan opens at 10:00. Many places close over New Year",
          "Some museum exhibits are hard to see"
        ],
        "day": [
          {
            "time": "9:00",
            "area": "Hiroshima Station",
            "title": "Streetcar to the Dome",
            "text": "Line 2 or 6, 15 minutes, ¥240.",
            "photo": [
              "start",
              0
            ],
            "note": "Dome 9:17"
          },
          {
            "time": "9:20",
            "area": "Peace Park",
            "title": "The Atomic Bomb Dome",
            "text": "Walk all the way round the fence.",
            "photo": [
              "dome",
              1
            ]
          },
          {
            "time": "9:50",
            "area": "Peace Park",
            "title": "Children’s Monument and the Cenotaph",
            "text": "The Flame of Peace and the Dome inside the arch.",
            "photo": [
              "park",
              0
            ]
          },
          {
            "time": "11:05",
            "area": "Fukuromachi",
            "title": "An A-bombed bank and school",
            "text": "Both free. (Photo: そらみみ / CC BY-SA 4.0)",
            "photo": [
              "fukuro",
              0
            ]
          },
          {
            "time": "11:50",
            "area": "Nakamachi",
            "title": "Okonomiyaki for lunch",
            "text": "Try the house “Jirokichi”.",
            "photo": [
              "jirokichi",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "Kamiyacho",
            "title": "Orizuru Tower roof",
            "text": "The park and the Dome from above. (Photo: Geertchaos / CC BY-SA 4.0)",
            "photo": [
              "orizuru",
              0
            ]
          },
          {
            "time": "16:30",
            "area": "Peace Park",
            "title": "The museum in the evening",
            "text": "Booked slot; from 17:30 in March–November.",
            "photo": [
              "museum",
              0
            ]
          },
          {
            "time": "18:30",
            "area": "Hiroshima Station",
            "title": "Okonomiyaki at Ekimae Hiroba",
            "text": "Open until 23:00; around 19:30 in March–November.",
            "photo": [
              "hiko",
              0
            ]
          }
        ]
      },
      "early": {
        "kicker": "From Hiroshima Station (leave around 7)",
        "h1": "Start at 7:30 in the still-quiet museum, then the park and the Dome.",
        "lead": "Take your time with the belongings and photographs in the Peace Memorial Museum first thing in the morning. Outside, the Flame of Peace and the Dome line up through the Cenotaph’s arch. Look down on the park from the Orizuru Tower roof, eat okonomiyaki, and visit the Fukuromachi school with messages on its burnt walls. The afternoon is yours.",
        "who": [
          "Entry 7:30–8:30 is by web ticket only (none on the day), bookable 90 days ahead",
          "Streetcar from Hiroshima Station at 7:08 on weekdays, 7:05 at weekends",
          "Have a light breakfast at your hotel or the station",
          "Large bags go in the coin lockers on East Building 1F",
          "Jirokichi has no official hours (please check; Retty lists Mondays closed)",
          "In the afternoon, try the Hiroshima Castle map or the fast boat to Miyajima"
        ],
        "day": [
          {
            "time": "7:08",
            "area": "Hiroshima Station",
            "title": "Morning streetcar",
            "text": "7:05 at weekends.",
            "photo": [
              "start",
              0
            ],
            "note": "Dome 7:23"
          },
          {
            "time": "7:30",
            "area": "Peace Park",
            "title": "The museum at opening",
            "text": "Booked slot (web ticket).",
            "photo": [
              "museum",
              0
            ]
          },
          {
            "time": "9:35",
            "area": "Peace Park",
            "title": "Cenotaph and Children’s Monument",
            "text": "The Flame of Peace and the Dome in the arch.",
            "photo": [
              "park",
              0
            ]
          },
          {
            "time": "10:20",
            "area": "Peace Park",
            "title": "The Atomic Bomb Dome",
            "text": "Across Aioi Bridge.",
            "photo": [
              "dome",
              0
            ]
          },
          {
            "time": "10:45",
            "area": "Kamiyacho",
            "title": "Orizuru Tower roof",
            "text": "Open from 10:00. (Photo: Geertchaos / CC BY-SA 4.0)",
            "photo": [
              "orizuru",
              0
            ]
          },
          {
            "time": "12:00",
            "area": "Nakamachi",
            "title": "Okonomiyaki for lunch",
            "text": "Try the house “Jirokichi”.",
            "photo": [
              "jirokichi",
              0
            ]
          },
          {
            "time": "13:05",
            "area": "Fukuromachi",
            "title": "An A-bombed bank and school",
            "text": "Both free. (Photo: そらみみ / CC BY-SA 4.0)",
            "photo": [
              "fukuro",
              0
            ]
          },
          {
            "time": "13:45",
            "area": "Hondori",
            "title": "Hondori, then a free afternoon",
            "text": "For Miyajima, the 15:05 fast boat from Motoyasu Bridge.",
            "photo": [
              "hondori",
              0
            ]
          }
        ]
      }
    }
  }
};
