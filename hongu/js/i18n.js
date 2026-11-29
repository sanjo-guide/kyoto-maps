/* Page texts in Japanese and English.
   Toshi 個人のマップ。熊野本宮と湯の峰温泉（紀伊勝浦に泊まって1日）。写真はオーナーの写真（湯の峰 2024年9月、紀伊勝浦駅、新宮駅）と、
   熊野速玉大社・本宮大社・大斎原・大日越・川湯・神倉神社は Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：late＝9時半に出発（data/routes/hongu.json）、early＝早めに出発・熊野古道を歩く（hongu-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/hongu.json の sources）。直すときはこのファイルを直接直してよい */
window.HONGU_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "熊野本宮と湯の峰温泉 紀伊勝浦に泊まって1日 Hongu MAP",
    "titleMain": "熊野本宮と湯の峰温泉",
    "titleSub": "Kumano Hongu & Yunomine Onsen, from a hotel in Kii-Katsuura",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。バスは1日に数本なので、時刻を書いてあります（平日と土日祝で違う便は両方）。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（熊野速玉大社・熊野本宮大社・大斎原・大日越・川湯温泉・神倉神社の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや熊野本宮観光協会、バス会社と田辺市熊野ツーリズムビューローの時刻表、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。紀伊勝浦駅と帰りの新宮駅は、どの組み合わせでも入ります。",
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
    "courseLate": "9時半に出発",
    "courseEarly": "早めに出発\n熊野古道を歩く",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "バス・温泉",
      "dealsMore": "公式サイト・時刻表で見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、バス会社の時刻表・運賃表、田辺市熊野ツーリズムビューローの時刻表、熊野本宮観光協会の案内で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "出発の時間を選ぶ",
          "text": "一覧の上のボタンで「9時半に出発」と「早めに出発（熊野古道を歩く）」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。大日越・川湯の仙人風呂（冬）・神倉神社は「行きたい」を押すと足せて、乗るバスの案内も変わります。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、30分交代・支払い方法・季節だけのもの・暗くなる時間など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "湯の峰温泉のつぼ湯",
      "favText": "川のほとりの小屋の中の、岩の湯船。30分ずつ、貸し切りで入ります（2024年9月）。",
      "favPhoto": [
        "yunomine",
        1
      ],
      "dealsLead": "勝浦から新宮まではJR240円かバス630円、新宮から本宮まではバスで1,560円。つぼ湯は800円（公衆浴場にも1回入れます）、冬の仙人風呂は無料です。",
      "deals": [
        {
          "name": "バス 新宮駅→本宮大社前",
          "price": "1,560円",
          "text": "1時間ほど。熊野御坊南海バスか奈良交通。1日に数本。",
          "url": "https://kumanogobobus.nankai-nanki.jp/cms/wp-kumanogobobus/wp-content/uploads/%E2%80%BB2026R8.4.1-%E5%B7%9D%E4%B8%88%E7%B7%9A%EF%BC%88%E6%97%A5%E6%9C%AC%E8%AA%9E%EF%BC%89.pdf"
        },
        {
          "name": "バス 紀伊勝浦駅→新宮駅",
          "price": "630円",
          "text": "30分ごと。JRなら240円・20分ほど。",
          "url": "https://www2.tb-kumano.jp/en/transport/pdf/Katsuura-Nachi-Shingu-bus.pdf"
        },
        {
          "name": "悠遊フリー乗車券（1日）",
          "price": "3,600円",
          "text": "熊野御坊南海バスだけ乗り降り自由。奈良交通・龍神バスは不可。",
          "url": "https://kumanogobobus.nankai-nanki.jp/tickets/free-pass-ticket/"
        },
        {
          "name": "湯の峰温泉 つぼ湯",
          "price": "800円",
          "text": "30分交代。公衆浴場（一般湯かくすり湯）にも1回入れる。",
          "url": "https://www.hongu.jp/onsen/yunomine/tuboyu/"
        },
        {
          "name": "川湯温泉 仙人風呂",
          "price": "無料",
          "text": "12月〜2月末だけ。水着で。",
          "url": "https://www.hongu.jp/onsen/kawayu/senninburo/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（熊野速玉大社・熊野本宮大社・大斎原・大日越・川湯温泉・神倉神社は、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "紀伊勝浦に泊まって（9時半に出発）",
        "h1": "のぼりの並ぶ158段を上って、熊野本宮大社へ。山あいの湯の峰で、岩の湯船のつぼ湯に。",
        "lead": "朱塗りの熊野速玉大社にお参りしてから、熊野川に沿ってバスで1時間、熊野古道の目的地・熊野本宮大社へ。田んぼの中に立つ高さ34mの大鳥居（大斎原）を見て、山を越える古道「大日越」を歩くか、バスで湯の峰温泉へ。川のほとりの小屋で、世界遺産の温泉「つぼ湯」に30分。冬は川湯の大きな川の露天風呂「仙人風呂」にも寄れます。勝浦から新宮まではJRかバスで、本宮へは新宮からバスです。",
        "who": [
          "バスは1日に数本。乗る便を先に決めて（このマップに時刻があります）",
          "熊野御坊南海バスは現金かクレジットカードのタッチ決済。交通系ICカードは使えません",
          "本宮大社のまわりの食堂は14〜16時に閉まる店が多い。お昼は着いてすぐに",
          "つぼ湯は30分交代で、混むと待ちます。タトゥーの決まりは公式に記載なし（要確認）",
          "仙人風呂は12月〜2月末だけ。水着で入ります",
          "那智山と勝浦の夜は、別のマップ「那智山と勝浦」へ"
        ],
        "day": [
          {
            "time": "9:30",
            "area": "紀伊勝浦",
            "title": "バスで新宮へ",
            "text": "熊野速玉大社前まで33分、580円。",
            "photo": [
              "eki",
              1
            ],
            "note": "速玉大社前10:03"
          },
          {
            "time": "10:05",
            "area": "新宮",
            "title": "熊野速玉大社",
            "text": "白い砂利の境内に朱塗りの社殿。（写真：Nekosuki / CC BY-SA 4.0）",
            "photo": [
              "hayatama",
              0
            ]
          },
          {
            "time": "10:54",
            "area": "新宮 → 本宮",
            "title": "熊野川に沿ってバスで1時間",
            "text": "速玉大社前から本宮大社前まで1,450円。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "本宮11:49"
          },
          {
            "time": "11:50",
            "area": "本宮",
            "title": "お昼と熊野本宮大社",
            "text": "のぼりの並ぶ158段の石段。（写真：Zairon / CC BY 4.0）",
            "photo": [
              "hongu",
              1
            ]
          },
          {
            "time": "13:30",
            "area": "本宮",
            "title": "大斎原の大鳥居",
            "text": "高さ約34m。（写真：Douglas Perkins / CC BY 4.0）",
            "photo": [
              "oyunohara",
              0
            ]
          },
          {
            "time": "14:35",
            "area": "湯の峰",
            "title": "つぼ湯に30分",
            "text": "大日越を歩いた日は15:45ごろ着。",
            "photo": [
              "yunomine",
              1
            ]
          },
          {
            "time": "17:01",
            "area": "湯の峰 → 新宮",
            "title": "バスで新宮へ",
            "text": "本宮で乗り換えて新宮駅18:34着。",
            "photo": [
              "yunomine",
              6
            ],
            "note": "新宮18:34"
          },
          {
            "time": "19:03",
            "area": "新宮 → 勝浦",
            "title": "JRで勝浦へ、夜は駅のまわりで",
            "text": "紀伊勝浦19:28着。",
            "photo": [
              "kaeri",
              1
            ]
          }
        ]
      },
      "early": {
        "kicker": "紀伊勝浦に泊まって（7時台に出発・熊野古道を歩く）",
        "h1": "朝の熊野本宮大社から、熊野古道を歩いて山を越え、湯の峰温泉のつぼ湯へ。",
        "lead": "朝の電車とバスで、9時半すぎに熊野本宮大社へ。人の少ない石段を上ってお参りし、大斎原の大鳥居へ。そこから熊野古道「大日越」で山をひとつ越えて、湯けむりの上がる湯の峰温泉へ下ります。お昼のあと、世界遺産の温泉「つぼ湯」に30分。帰りに新宮で熊野速玉大社にお参りして、熊野三山のふたつ目。夕方には勝浦に戻ります。",
        "who": [
          "JR紀伊勝浦7:40発→新宮駅8:40発のバス。乗り遅れると次は10:50発",
          "大日越は1〜2時間の山道。歩きやすい靴と飲み物を",
          "熊野御坊南海バスは現金かクレジットカードのタッチ決済。交通系ICカードは使えません",
          "湯の峰の食堂は月曜休み。つぼ湯は30分交代で、混むと待ちます",
          "つぼ湯のタトゥーの決まりは公式に記載なし（要確認）",
          "神倉神社の538段は、昼の長い季節だけ"
        ],
        "day": [
          {
            "time": "7:40",
            "area": "紀伊勝浦",
            "title": "JRで新宮へ、バスで本宮へ",
            "text": "新宮駅8:40発のバスで、本宮まで1時間。",
            "photo": [
              "eki",
              0
            ],
            "note": "本宮9:39"
          },
          {
            "time": "9:40",
            "area": "本宮",
            "title": "朝の熊野本宮大社",
            "text": "団体のバスが来る前の、静かな石段。（写真：Zairon / CC BY 4.0）",
            "photo": [
              "hongu",
              0
            ]
          },
          {
            "time": "10:25",
            "area": "本宮",
            "title": "大斎原の大鳥居",
            "text": "田んぼの中の道の先に。（写真：Nekosuki / CC BY-SA 4.0）",
            "photo": [
              "oyunohara",
              1
            ]
          },
          {
            "time": "10:55",
            "area": "熊野古道",
            "title": "大日越で山を越える",
            "text": "杉林の石段を1〜2時間。（写真：Nekosuki / CC BY-SA 4.0）",
            "photo": [
              "dainichi",
              0
            ]
          },
          {
            "time": "12:40",
            "area": "湯の峰",
            "title": "お昼と、つぼ湯",
            "text": "湯筒で卵をゆでるのも。",
            "photo": [
              "yunomine",
              0
            ]
          },
          {
            "time": "14:34",
            "area": "湯の峰 → 新宮",
            "title": "バスで新宮へ",
            "text": "速玉大社前15:40着、1,570円。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "新宮15:40"
          },
          {
            "time": "15:45",
            "area": "新宮",
            "title": "熊野速玉大社",
            "text": "門は17:00まで。（写真：Tetsuhiro Terada / CC BY 2.0）",
            "photo": [
              "hayatama",
              1
            ]
          },
          {
            "time": "17:34",
            "area": "新宮 → 勝浦",
            "title": "バスで勝浦へ",
            "text": "紀伊勝浦駅18:09着。",
            "photo": [
              "eki",
              1
            ],
            "note": "勝浦18:09"
          }
        ]
      }
    },
    "pay": "支払い"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Kumano Hongu & Yunomine Onsen MAP: a day from Kii-Katsuura",
    "titleMain": "Kumano Hongu & Yunomine Onsen",
    "titleSub": "熊野本宮と湯の峰温泉 紀伊勝浦に泊まって1日",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Buses are few, so times are given (both weekday and weekend times where they differ). The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of Kumano Hayatama Taisha, Kumano Hongu Taisha, Oyunohara, Dainichi-goe, Kawayu Onsen and Kamikura Shrine are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Kumano Hongu Tourist Association, the bus company’s and the Tanabe City Kumano Tourism Bureau’s timetables and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Kii-Katsuura Station and Shingu Station on the way back are always included.",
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
    "courseLate": "Leave at 9:30",
    "courseEarly": "Leave early\nand walk the Kumano Kodo",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Buses and baths",
      "dealsMore": "See official site or timetable",
      "dealsNote": "Per adult. Checked on Nov 30, 2026 with the bus company’s timetables and fare tables, the Tanabe City Kumano Tourism Bureau’s timetables and the Kumano Hongu Tourist Association.",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a start time",
          "text": "Use the buttons above the list: leave at 9:30, or leave early and walk a stretch of the Kumano Kodo. The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. Tap “Want to go” to add the Dainichi-goe trail, the Sennin-buro river bath (winter) or Kamikura Shrine; the bus notes change to match."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (30-minute turns, how to pay, seasonal openings, when it gets dark) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Tsuboyu at Yunomine Onsen",
      "favText": "A rock-hewn bath in a hut by the stream, used privately 30 minutes at a time (September 2024).",
      "favPhoto": [
        "yunomine",
        1
      ],
      "dealsLead": "Katsuura to Shingu is ¥240 by JR or ¥630 by bus; Shingu to Hongu is ¥1,560 by bus. Tsuboyu is ¥800 (with a public bath included); the winter Sennin-buro is free.",
      "deals": [
        {
          "name": "Bus Shingu Station → Hongu Taisha-mae",
          "price": "¥1,560",
          "text": "About an hour, Kumano Gobo Nankai or Nara Kotsu. Only a few a day.",
          "url": "https://www2.tb-kumano.jp/en/transport/pdf/Shingu-to-Hongu-Totsukawa-Gojo-bus.pdf"
        },
        {
          "name": "Bus Kii-Katsuura Station → Shingu Station",
          "price": "¥630",
          "text": "Every 30 minutes. JR: ¥240, about 20 minutes.",
          "url": "https://www2.tb-kumano.jp/en/transport/pdf/Katsuura-Nachi-Shingu-bus.pdf"
        },
        {
          "name": "Yuyu Free Pass (1 day)",
          "price": "¥3,600",
          "text": "Unlimited rides on Kumano Gobo Nankai buses only (not Nara Kotsu or Ryujin).",
          "url": "https://kumanogobobus.nankai-nanki.jp/tickets/free-pass-ticket/"
        },
        {
          "name": "Tsuboyu, Yunomine Onsen",
          "price": "¥800",
          "text": "30-minute turns. Includes one public bath.",
          "url": "https://www.hongu.jp/onsen/yunomine/tuboyu/"
        },
        {
          "name": "Sennin-buro, Kawayu Onsen",
          "price": "Free",
          "text": "December to end of February only. Swimsuits on.",
          "url": "https://www.hongu.jp/onsen/kawayu/senninburo/"
        }
      ],
      "footer1": "An original map by Toshi (Kumano Hayatama Taisha, Kumano Hongu Taisha, Oyunohara, Dainichi-goe, Kawayu Onsen and Kamikura Shrine are covered from official websites and other sources, with photos from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "From a hotel in Kii-Katsuura (leave at 9:30)",
        "h1": "Up 158 banner-lined steps to Kumano Hongu Taisha, then a rock-hewn bath at Yunomine in the hills.",
        "lead": "Visit the vermilion Kumano Hayatama Taisha in Shingu, then ride an hour up the Kumano River to Kumano Hongu Taisha, the goal of the Kumano Kodo pilgrimage. See the 34-metre torii standing among the rice fields at Oyunohara, then walk over the hill on the old Dainichi-goe trail or take the bus to Yunomine Onsen, where you bathe for 30 minutes in Tsuboyu, a World Heritage hot spring in a hut by the stream. In winter you can stop at Sennin-buro, a huge open-air bath in the river at Kawayu. Katsuura to Shingu is by JR or bus; Shingu to Hongu by bus.",
        "who": [
          "Buses are few: decide which ones you’ll take (times are on this map)",
          "Kumano Gobo Nankai buses take cash or contactless credit cards. IC cards don’t work",
          "Most lunch places near Hongu Taisha close at 14:00–16:00: eat as soon as you arrive",
          "Tsuboyu is used in 30-minute turns and you may wait. Tattoo rules are not stated officially (please check)",
          "Sennin-buro is open only from December to the end of February. Swimsuits on",
          "For Mt. Nachi and evenings in Katsuura, see the separate map “Mt. Nachi & Katsuura”"
        ],
        "day": [
          {
            "time": "9:30",
            "area": "Kii-Katsuura",
            "title": "Bus to Shingu",
            "text": "33 min to Hayatama Taisha-mae, ¥580.",
            "photo": [
              "eki",
              1
            ],
            "note": "Shingu 10:03"
          },
          {
            "time": "10:05",
            "area": "Shingu",
            "title": "Kumano Hayatama Taisha",
            "text": "Vermilion halls on white gravel. (Photo: Nekosuki / CC BY-SA 4.0)",
            "photo": [
              "hayatama",
              0
            ]
          },
          {
            "time": "10:54",
            "area": "Shingu → Hongu",
            "title": "An hour up the Kumano River",
            "text": "Hayatama Taisha-mae to Hongu Taisha-mae, ¥1,450.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Hongu 11:49"
          },
          {
            "time": "11:50",
            "area": "Hongu",
            "title": "Lunch and Kumano Hongu Taisha",
            "text": "158 steps lined with banners. (Photo: Zairon / CC BY 4.0)",
            "photo": [
              "hongu",
              1
            ]
          },
          {
            "time": "13:30",
            "area": "Hongu",
            "title": "The great torii at Oyunohara",
            "text": "About 34 m tall. (Photo: Douglas Perkins / CC BY 4.0)",
            "photo": [
              "oyunohara",
              0
            ]
          },
          {
            "time": "14:35",
            "area": "Yunomine",
            "title": "30 minutes in Tsuboyu",
            "text": "If you walked Dainichi-goe, you arrive around 15:45.",
            "photo": [
              "yunomine",
              1
            ]
          },
          {
            "time": "17:01",
            "area": "Yunomine → Shingu",
            "title": "Bus back to Shingu",
            "text": "Change at Hongu; Shingu Station 18:34.",
            "photo": [
              "yunomine",
              6
            ],
            "note": "Shingu 18:34"
          },
          {
            "time": "19:03",
            "area": "Shingu → Katsuura",
            "title": "JR to Katsuura, dinner near the station",
            "text": "Kii-Katsuura 19:28.",
            "photo": [
              "kaeri",
              1
            ]
          }
        ]
      },
      "early": {
        "kicker": "From a hotel in Kii-Katsuura (leave after 7, walk the Kumano Kodo)",
        "h1": "Morning at Kumano Hongu Taisha, then over the hill on the Kumano Kodo to the Tsuboyu bath at Yunomine.",
        "lead": "An early train and bus bring you to Kumano Hongu Taisha just after 9:30. Climb the steps while they are quiet, then walk to the great torii at Oyunohara. From there the Dainichi-goe trail of the Kumano Kodo takes you over one hill and down to steaming Yunomine Onsen. After lunch, 30 minutes in Tsuboyu, the World Heritage hot spring. On the way back, visit Kumano Hayatama Taisha in Shingu, your second of the three grand shrines, and be back in Katsuura by early evening.",
        "who": [
          "JR from Kii-Katsuura at 7:40, then the 8:40 bus from Shingu Station. The next bus is 10:50",
          "Dainichi-goe is a 1–2 hour mountain path: wear good shoes and carry water",
          "Kumano Gobo Nankai buses take cash or contactless credit cards. IC cards don’t work",
          "Yunomine’s canteen closes on Mondays. Tsuboyu is used in 30-minute turns and you may wait",
          "Tsuboyu’s tattoo rules are not stated officially (please check)",
          "Kamikura Shrine’s 538 steps only in the long days of the year"
        ],
        "day": [
          {
            "time": "7:40",
            "area": "Kii-Katsuura",
            "title": "JR to Shingu, bus to Hongu",
            "text": "The 8:40 bus from Shingu Station, about an hour.",
            "photo": [
              "eki",
              0
            ],
            "note": "Hongu 9:39"
          },
          {
            "time": "9:40",
            "area": "Hongu",
            "title": "Kumano Hongu Taisha in the morning",
            "text": "Quiet steps before the tour buses. (Photo: Zairon / CC BY 4.0)",
            "photo": [
              "hongu",
              0
            ]
          },
          {
            "time": "10:25",
            "area": "Hongu",
            "title": "The great torii at Oyunohara",
            "text": "At the end of a path through the fields. (Photo: Nekosuki / CC BY-SA 4.0)",
            "photo": [
              "oyunohara",
              1
            ]
          },
          {
            "time": "10:55",
            "area": "Kumano Kodo",
            "title": "Over the hill on Dainichi-goe",
            "text": "1–2 hours of steps through the cedars. (Photo: Nekosuki / CC BY-SA 4.0)",
            "photo": [
              "dainichi",
              0
            ]
          },
          {
            "time": "12:40",
            "area": "Yunomine",
            "title": "Lunch and Tsuboyu",
            "text": "Boil an egg in the hot spring, too.",
            "photo": [
              "yunomine",
              0
            ]
          },
          {
            "time": "14:34",
            "area": "Yunomine → Shingu",
            "title": "Bus to Shingu",
            "text": "Hayatama Taisha-mae 15:40, ¥1,570.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Shingu 15:40"
          },
          {
            "time": "15:45",
            "area": "Shingu",
            "title": "Kumano Hayatama Taisha",
            "text": "Gates close at 17:00. (Photo: Tetsuhiro Terada / CC BY 2.0)",
            "photo": [
              "hayatama",
              1
            ]
          },
          {
            "time": "17:34",
            "area": "Shingu → Katsuura",
            "title": "Bus to Katsuura",
            "text": "Kii-Katsuura Station 18:09.",
            "photo": [
              "eki",
              1
            ],
            "note": "Katsuura 18:09"
          }
        ]
      }
    },
    "pay": "Payment"
  }
};
