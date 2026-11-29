/* Page texts in Japanese and English.
   Toshi 個人のマップ。尾道の1日（広島から・京都や大阪から広島への途中に）。写真はオーナーの写真（2022-10・2024-11・2026-02。広島のページの写真と写真アプリ）と、
   浄土寺・西國寺は Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：late＝広島から日帰り（data/routes/onomichi.json）、stop＝移動の途中に立ち寄る（onomichi-stop.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/onomichi.json の sources）。直すときはこのファイルを直接直してよい */
window.ONOMICHI_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "尾道の1日 広島から・途中下車 Onomichi MAP",
    "titleMain": "尾道の1日",
    "titleSub": "A day in Onomichi",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。点線は順番を示す線で、実際の道ではありません。坂と石段が多い町なので、歩きやすい靴で。",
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
    "credit": "写真・文章：Toshi（浄土寺と西國寺の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "pay": "支払い",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。1番（尾道駅）と10番（帰り）は、どの組み合わせでも入ります。",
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
    "swCourse": "旅の形",
    "courseAria": "旅の形",
    "courseLate": "広島から日帰り",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・ロープウェイ・拝観料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、各施設の公式サイトと乗換案内（12月3日・5日のダイヤ）で確認しました。ロッカーの料金は2026年2月の尾道駅の案内表示です。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "旅の形を選ぶ",
          "text": "一覧の上のボタンで「広島から日帰り」と「京都・大阪から広島への途中に」を選べます。時間割と、きっぷ・荷物の案内が変わります。"
        },
        {
          "title": "行きたい場所を選ぶ",
          "text": "最初は、時間割どおりに回れる場所が選んであります。浄土寺や西國寺、晩ごはんは「行きたい」で足したり外したりできます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、ロープウェイの運休・最終の時間・荷物の預け方など、困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "千光寺公園の頂上から見る夕暮れ",
      "favText": "島の向こうに日が沈んで、町に明かりがつきはじめるまで。",
      "favPhoto": [
        "peak",
        3
      ],
      "dealsLead": "広島→尾道は在来線で1,520円（三原まで新幹線なら2,510円）。千光寺山ロープウェイは片道500円、浄土寺は300円。千光寺と山頂の展望台は無料です。",
      "deals": [
        {
          "name": "JR 広島→尾道",
          "price": "1,520円",
          "text": "在来線で約1時間25分。三原まで新幹線を使うと2,510円・約1時間。交通系ICカード可。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "千光寺山ロープウェイ",
          "price": "500円",
          "text": "片道。往復700円。2026年12月7日〜25日は運休。",
          "url": "https://mt-senkoji-rw.jp/fare/"
        },
        {
          "name": "浄土寺",
          "price": "300円",
          "text": "中学生以下150円。2027年1月1日から500円。",
          "url": "https://jyodoji-onomichi.jp/"
        },
        {
          "name": "西國寺 持佛堂",
          "price": "500円",
          "text": "持佛堂の中の拝観。境内の参拝は8:00〜17:00。",
          "url": "https://www.saikokuji.jp/haikan/"
        },
        {
          "name": "尾道駅のロッカー",
          "price": "300円〜",
          "text": "2時間ごとに小300円・中400円・大600円。最初の1時間無料。ICカード・クレジットカード。",
          "url": "https://dive-hiroshima.com/information/post-77631/"
        },
        {
          "name": "京都→尾道（途中下車）",
          "price": "5,170円＋3,400円",
          "text": "乗車券＋特急券（のぞみ自由席、福山で乗り換え）。新大阪からは4,510円＋3,400円。",
          "url": "https://transit.yahoo.co.jp/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（浄土寺と西國寺は、公式サイトの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "広島から日帰り（9時前に出発）",
        "h1": "坂の上のお寺から、海と島々。石段と路地を上って、山の上で夕暮れを。",
        "lead": "駅を出ると、目の前が海。海沿いを歩いて国宝の浄土寺、大わらじの西國寺へ。本通り商店街を歩いて尾道ラーメンのお昼。午後は天寧寺の三重塔と猫の細道の路地を上って、岩の上の千光寺へ。山頂の展望台で島の向こうに沈む夕日を見て、晩ごはんはお好み焼き。広島駅を9時前の電車で出て、20時ごろ広島に戻ります。",
        "who": [
          "坂と石段の町。歩きやすい靴で",
          "千光寺山ロープウェイは9:00〜17:15。2026年12月7日〜25日は点検で運休（歩いて片道約30分）",
          "浄土寺の拝観は16:00まで（受付15:45）、千光寺は17:00まで",
          "ラーメンとお好み焼きの店の時間は公式の案内がなく要確認。Googleマップで",
          "千光寺の境内にトイレはない。山頂か駐車場で",
          "路地は人が住んでいる場所。静かに歩く"
        ],
        "day": [
          {
            "time": "8:49",
            "area": "広島",
            "title": "電車で尾道へ",
            "text": "土日祝は8:48発。糸崎で乗り換え。",
            "photo": [
              "start",
              0
            ],
            "note": "尾道10:15"
          },
          {
            "time": "10:45",
            "area": "尾道の東",
            "title": "浄土寺",
            "text": "国宝の本堂と多宝塔。300円。（写真：Reggaeman / CC BY-SA 3.0）",
            "photo": [
              "jodoji",
              0
            ]
          },
          {
            "time": "11:45",
            "area": "尾道の東",
            "title": "西國寺",
            "text": "仁王門の大わらじと三重塔。（写真：Kirin7739 / CC0）",
            "photo": [
              "saikokuji",
              0
            ]
          },
          {
            "time": "13:05",
            "area": "本通り",
            "title": "尾道ラーメンのお昼",
            "text": "店の時間は要確認。",
            "photo": [
              "ramen",
              0
            ]
          },
          {
            "time": "14:05",
            "area": "千光寺山",
            "title": "天寧寺と坂の路地",
            "text": "三重塔の屋根ごしに、町と海。",
            "photo": [
              "saka",
              0
            ]
          },
          {
            "time": "15:05",
            "area": "千光寺山",
            "title": "千光寺",
            "text": "岩の上の朱色の本堂。",
            "photo": [
              "senkoji",
              0
            ]
          },
          {
            "time": "16:00",
            "area": "千光寺山",
            "title": "山頂の展望台で夕暮れ",
            "text": "12月は17:00ごろ日の入り。",
            "photo": [
              "peak",
              3
            ]
          },
          {
            "time": "17:30",
            "area": "海沿い",
            "title": "お好み焼きの晩ごはん",
            "text": "ぽっぽ家（時間は要確認）。",
            "photo": [
              "poppoya",
              0
            ]
          },
          {
            "time": "19:02",
            "area": "尾道",
            "title": "電車で広島へ",
            "text": "三原から新幹線こだま。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "広島20:07"
          }
        ]
      },
      "stop": {
        "kicker": "京都・大阪から広島へ移る途中に（途中下車）",
        "h1": "広島へ行く途中に、坂の町で1日。荷物は駅に置いて、夕暮れまで。",
        "lead": "京都・新大阪からのぞみで福山へ、普通に乗りかえて尾道10:36着。駅のロッカーに荷物を入れて、海沿いの浄土寺と西國寺、本通り商店街と尾道ラーメン、坂の路地と千光寺、山頂の夕暮れまで。18:09の電車で、広島に19:07着。逆向き（広島から京都・大阪へ）の時刻も1番に書いてあります。",
        "who": [
          "乗車券は京都（新大阪）→広島の1枚で、尾道で途中下車できる。特急券は分けて買う",
          "スマートEXは途中下車できない。区間ごとに予約",
          "荷物は尾道駅のロッカーへ（最初の1時間無料、ICカード・クレジットカード）",
          "千光寺山ロープウェイは2026年12月7日〜25日運休（歩いて片道約30分）",
          "浄土寺の拝観は16:00まで、千光寺は17:00まで",
          "のぞみは12月25日〜1月5日などに全席指定"
        ],
        "day": [
          {
            "time": "8:47",
            "area": "京都",
            "title": "のぞみで福山へ",
            "text": "新大阪9:02発。福山で普通に乗りかえ。",
            "photo": [
              "start",
              0
            ],
            "note": "尾道10:36"
          },
          {
            "time": "11:10",
            "area": "尾道の東",
            "title": "浄土寺",
            "text": "荷物を預けて、海沿いを歩いて。（写真：Reggaeman / CC BY-SA 3.0）",
            "photo": [
              "jodoji",
              0
            ]
          },
          {
            "time": "12:10",
            "area": "尾道の東",
            "title": "西國寺",
            "text": "仁王門の大わらじ。（写真：Kirin7739 / CC0）",
            "photo": [
              "saikokuji",
              0
            ]
          },
          {
            "time": "13:20",
            "area": "本通り",
            "title": "尾道ラーメンのお昼",
            "text": "店の時間は要確認。",
            "photo": [
              "ramen",
              1
            ]
          },
          {
            "time": "14:20",
            "area": "千光寺山",
            "title": "坂の路地と千光寺",
            "text": "石垣のあいだの坂を上って。",
            "photo": [
              "saka",
              1
            ]
          },
          {
            "time": "16:00",
            "area": "千光寺山",
            "title": "山頂の展望台で夕暮れ",
            "text": "17:15ごろのロープウェイで下りる。",
            "photo": [
              "peak",
              4
            ]
          },
          {
            "time": "18:09",
            "area": "尾道",
            "title": "荷物を出して広島へ",
            "text": "三原から新幹線こだま。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "広島19:07"
          }
        ]
      }
    },
    "courseStop": "京都・大阪から\n広島への途中に"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Onomichi MAP: a day from Hiroshima, or a stopover",
    "titleMain": "A day in Onomichi",
    "titleSub": "尾道の1日",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. The dotted line shows the order, not the actual path. The town is all slopes and steps, so wear comfortable shoes.",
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
    "credit": "Photos &amp; text: Toshi (photos of Jodo-ji and Saikoku-ji are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "pay": "Payment",
    "cash": "Bring cash",
    "checked": "Checked on official websites and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Stop 1 (Onomichi Station) and stop 10 (the way back) are always included.",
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
    "swCourse": "Type of trip",
    "courseAria": "Type of trip",
    "courseLate": "Day trip from Hiroshima",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, ropeway and admission",
      "dealsMore": "See official sites and a route planner",
      "dealsNote": "Per adult. Checked on Nov 30, 2026 with the official sites and a route planner (3 and 5 December timetables). Locker prices from the sign at Onomichi Station, February 2026.",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose the type of trip",
          "text": "Use the buttons above the list: a day trip from Hiroshima, or a stopover between Kyoto/Osaka and Hiroshima. The timetable and the ticket and luggage notes change."
        },
        {
          "title": "Choose your stops",
          "text": "The places that fit the timetable are selected to start with. Tap “Want to go” to add or drop Jodo-ji, Saikoku-ji or dinner."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you (the ropeway closure, last departures, where to leave bags) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Dusk from the top of Senkoji Park",
      "favText": "Stay from the moment the sun drops behind the islands until the town lights come on.",
      "favPhoto": [
        "peak",
        3
      ],
      "dealsLead": "Hiroshima to Onomichi is ¥1,520 by local train (¥2,510 with the Shinkansen to Mihara). The ropeway is ¥500 one way and Jodo-ji ¥300. Senko-ji and the summit deck are free.",
      "deals": [
        {
          "name": "JR Hiroshima → Onomichi",
          "price": "¥1,520",
          "text": "About 1 h 25 min by local train; ¥2,510 and about an hour with the Shinkansen to Mihara. IC cards OK.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Mt. Senkoji Ropeway",
          "price": "¥500",
          "text": "One way; ¥700 return. Closed 7–25 December 2026.",
          "url": "https://mt-senkoji-rw.jp/en/en-fare/"
        },
        {
          "name": "Jodo-ji",
          "price": "¥300",
          "text": "¥150 junior high and under. ¥500 from 1 January 2027.",
          "url": "https://jyodoji-onomichi.jp/"
        },
        {
          "name": "Saikoku-ji Jibutsu-do",
          "price": "¥500",
          "text": "Inside the Jibutsu-do hall. The grounds are open 8:00–17:00.",
          "url": "https://www.saikokuji.jp/haikan/"
        },
        {
          "name": "Lockers at Onomichi Station",
          "price": "from ¥300",
          "text": "¥300 / ¥400 / ¥600 per 2 hours (S/M/L); first hour free. IC or credit card.",
          "url": "https://dive-hiroshima.com/information/post-77631/"
        },
        {
          "name": "Kyoto → Onomichi (stopover)",
          "price": "¥5,170 + ¥3,400",
          "text": "Fare + express ticket (Nozomi unreserved, change at Fukuyama). From Shin-Osaka ¥4,510 + ¥3,400.",
          "url": "https://transit.yahoo.co.jp/"
        }
      ],
      "footer1": "An original map by Toshi (Jodo-ji and Saikoku-ji are described from official information, with photos from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "A day trip from Hiroshima (leave before 9)",
        "h1": "Temples on the slopes above the sea and islands. Climb the steps and lanes, and watch the sun go down from the hilltop.",
        "lead": "Step out of the station and the sea is right in front of you. Walk along the water to Jodo-ji with its National Treasure hall, then up to Saikoku-ji and its giant straw sandals. Stroll the Hondori arcade to a bowl of Onomichi ramen. In the afternoon climb past Tennei-ji’s pagoda and the lanes of Cat Alley to Senko-ji on its rocks, watch the sun set behind the islands from the summit deck, and finish with okonomiyaki. Leave Hiroshima before 9 and be back around 20:00.",
        "who": [
          "A town of slopes and steps: wear comfortable shoes",
          "Mt. Senkoji Ropeway runs 9:00–17:15; closed for inspection 7–25 December 2026 (about 30 minutes on foot each way)",
          "Jodo-ji is open until 16:00 (last entry 15:45), Senko-ji until 17:00",
          "No official hours for the ramen and okonomiyaki shops; check Google Maps",
          "No toilets at Senko-ji: use those at the summit or the car park",
          "People live in the lanes. Keep your voice down"
        ],
        "day": [
          {
            "time": "8:49",
            "area": "Hiroshima",
            "title": "Train to Onomichi",
            "text": "8:48 at weekends. Change at Itozaki.",
            "photo": [
              "start",
              0
            ],
            "note": "Onomichi 10:15"
          },
          {
            "time": "10:45",
            "area": "East Onomichi",
            "title": "Jodo-ji",
            "text": "National Treasure hall and pagoda. ¥300. (Photo: Reggaeman / CC BY-SA 3.0)",
            "photo": [
              "jodoji",
              0
            ]
          },
          {
            "time": "11:45",
            "area": "East Onomichi",
            "title": "Saikoku-ji",
            "text": "Giant sandals on the gate, and a pagoda. (Photo: Kirin7739 / CC0)",
            "photo": [
              "saikokuji",
              0
            ]
          },
          {
            "time": "13:05",
            "area": "Hondori",
            "title": "Onomichi ramen for lunch",
            "text": "Shop hours not confirmed.",
            "photo": [
              "ramen",
              0
            ]
          },
          {
            "time": "14:05",
            "area": "Mt. Senkoji",
            "title": "Tennei-ji and the hill lanes",
            "text": "The town and sea over the pagoda roof.",
            "photo": [
              "saka",
              0
            ]
          },
          {
            "time": "15:05",
            "area": "Mt. Senkoji",
            "title": "Senko-ji",
            "text": "A vermilion hall on the rocks.",
            "photo": [
              "senkoji",
              0
            ]
          },
          {
            "time": "16:00",
            "area": "Mt. Senkoji",
            "title": "Dusk from the summit deck",
            "text": "Sunset around 17:00 in December.",
            "photo": [
              "peak",
              3
            ]
          },
          {
            "time": "17:30",
            "area": "Waterfront",
            "title": "Okonomiyaki for dinner",
            "text": "Poppoya (hours not confirmed).",
            "photo": [
              "poppoya",
              0
            ]
          },
          {
            "time": "19:02",
            "area": "Onomichi",
            "title": "Train back to Hiroshima",
            "text": "Kodama Shinkansen from Mihara.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Hiroshima 20:07"
          }
        ]
      },
      "stop": {
        "kicker": "On the way from Kyoto or Osaka to Hiroshima (stopover)",
        "h1": "A day in the hillside town on your way to Hiroshima. Leave your bags at the station and stay for the sunset.",
        "lead": "Take the Nozomi from Kyoto or Shin-Osaka to Fukuyama and a local train on to Onomichi, arriving 10:36. With your bags in a station locker, walk to Jodo-ji and Saikoku-ji above the water, the Hondori arcade and Onomichi ramen, the hill lanes and Senko-ji, and the summit at dusk. The 18:09 train gets you to Hiroshima at 19:07. Times for the other direction (Hiroshima to Kyoto or Osaka) are in stop 1.",
        "who": [
          "One fare ticket from Kyoto (or Shin-Osaka) to Hiroshima allows a stopover at Onomichi; buy express tickets separately",
          "smartEX allows no stopovers: book each section",
          "Leave bags in the lockers at Onomichi Station (first hour free; IC or credit card)",
          "Mt. Senkoji Ropeway closed 7–25 December 2026 (about 30 minutes on foot each way)",
          "Jodo-ji is open until 16:00, Senko-ji until 17:00",
          "All Nozomi seats are reserved on 25 December–5 January and some other days"
        ],
        "day": [
          {
            "time": "8:47",
            "area": "Kyoto",
            "title": "Nozomi to Fukuyama",
            "text": "9:02 from Shin-Osaka. Change to a local at Fukuyama.",
            "photo": [
              "start",
              0
            ],
            "note": "Onomichi 10:36"
          },
          {
            "time": "11:10",
            "area": "East Onomichi",
            "title": "Jodo-ji",
            "text": "Drop your bags and walk along the water. (Photo: Reggaeman / CC BY-SA 3.0)",
            "photo": [
              "jodoji",
              0
            ]
          },
          {
            "time": "12:10",
            "area": "East Onomichi",
            "title": "Saikoku-ji",
            "text": "Giant sandals on the gate. (Photo: Kirin7739 / CC0)",
            "photo": [
              "saikokuji",
              0
            ]
          },
          {
            "time": "13:20",
            "area": "Hondori",
            "title": "Onomichi ramen for lunch",
            "text": "Shop hours not confirmed.",
            "photo": [
              "ramen",
              1
            ]
          },
          {
            "time": "14:20",
            "area": "Mt. Senkoji",
            "title": "Hill lanes and Senko-ji",
            "text": "Up the slopes between stone walls.",
            "photo": [
              "saka",
              1
            ]
          },
          {
            "time": "16:00",
            "area": "Mt. Senkoji",
            "title": "Dusk from the summit deck",
            "text": "Ride down on the ropeway around 17:15.",
            "photo": [
              "peak",
              4
            ]
          },
          {
            "time": "18:09",
            "area": "Onomichi",
            "title": "Collect your bags, on to Hiroshima",
            "text": "Kodama Shinkansen from Mihara.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Hiroshima 19:07"
          }
        ]
      }
    },
    "courseStop": "Stopover between\nKyoto/Osaka and Hiroshima"
  }
};
