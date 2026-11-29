/* Page texts in Japanese and English.
   Toshi 個人のマップ。四万十川と宇和島（松山⇔高知を予土線で移る日）。写真はオーナーの写真（2026年9月の宇和島・予土線・窪川・松山駅、2025年9月の高知駅・久礼）と、
   宇和島城・天赦園・かどやの鯛めし・岩本寺・土佐昭和の三つの橋は Wikimedia Commons。
   コースは3つ（一覧の上のボタン）：late＝松山→高知・9時ごろ（data/routes/shimanto.json）、early＝松山→高知・朝6:49（shimanto-early.json）、
   west＝高知→松山・9時半ごろ（shimanto-west.json）。intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。
   写真は [スポットの id, 写真の番号]。時刻・料金は2026年11月29日に確認（出典は data/routes/shimanto.json の sources）。直すときはこのファイルを直接直してよい */
window.SHIMANTO_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "四万十川と宇和島 松山⇔高知を予土線で Shimanto MAP",
    "titleMain": "四万十川と宇和島",
    "titleSub": "Shimanto & Uwajima, a travel day between Matsuyama and Kochi",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。これは松山と高知のあいだを移る日のマップで、出発と到着の町が違います。予土線は窪川まで行く列車が1日4本だけなので、時刻はその列車に合わせてあります。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（宇和島城・天赦園・かどやの鯛めし・岩本寺・土佐昭和の三つの橋の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}にJR四国・宇和島市・お店などの公式サイトと乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。駅と列車のスポットは、どの組み合わせでも入ります。",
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
    "swCourse": "向きと出発時間",
    "courseAria": "向きと出発時間",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、JR四国・宇和島市などの公式サイトと乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "向きと出発時間を選ぶ",
          "text": "一覧の上のボタンで、松山→高知（9時ごろ出発・朝6:49発）と、高知→松山を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。天赦園・岩本寺・魚浩鮮魚店（お刺身）、朝のコースの宇和島城は「行きたい」を押すと足せます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、列車の本数、トイレのない車両、休みの曜日など、困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "予土線の窓から見る四万十川",
      "favText": "江川崎から土佐大正まで、川が右に左に入れかわります。写真は2026年9月、しまんトロッコ2号から。",
      "favPhoto": [
        "river",
        0
      ],
      "dealsLead": "乗車券は「松山→高知（予土線経由）」の1枚で5,380円（途中下車ができて、3日間有効）。特急は1本ごとに自由席1,200円。しまんトロッコに乗るなら座席指定券530円。宇和島城の天守は200円。",
      "deals": [
        {
          "name": "乗車券 松山→高知（予土線経由）",
          "price": "5,380円",
          "text": "宇和島・窪川などで途中下車できる。3日間有効。逆向きも同じ。",
          "url": "https://www.jr-shikoku.co.jp/02_information/kippu_info/jyosyaken.shtm"
        },
        {
          "name": "特急券（宇和海・あしずり、自由席）",
          "price": "1,200円",
          "text": "特急1本ごとに。このマップでは2本乗ります。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "しまんトロッコ 座席指定券",
          "price": "530円",
          "text": "春〜秋の運転日だけ。乗る日の1か月前の10時から。",
          "url": "https://www.jr-shikoku.co.jp/yodo_line/shimantorokko.html"
        },
        {
          "name": "宇和島城 天守",
          "price": "200円",
          "text": "65歳以上160円、高校生以下無料。",
          "url": "https://www.city.uwajima.ehime.jp/site/uwajima-jo/ujouannnai3.html"
        },
        {
          "name": "天赦園",
          "price": "500円",
          "text": "高校生・65歳以上300円。天守・伊達博物館との3館共通券700円。",
          "url": "https://www.uwajima.org/spot/index2.html"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（宇和島城・天赦園・かどやの鯛めし・岩本寺は、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "松山から高知へ移る日（9時ごろに出発）",
        "h1": "森の山の上に白い天守。お昼は鯛のお刺身の鯛めし、午後は予土線の窓に四万十川。",
        "lead": "宇和島（うわじま）の町の真ん中、森の山の上に江戸時代の天守が残っています。お昼は、鯛のお刺身を卵のたれにからめてごはんにのせる宇和島鯛めし。午後は予土線で山に入り、江川崎から先は四万十川（しまんとがわ）を右に左に見ながら、欄干のない沈下橋のそばを走ります。松山を9:07の特急で出て、高知に17:04着。宇和島と窪川で途中下車できる1枚の乗車券で回ります。",
        "who": [
          "日帰りではなく、松山と高知のあいだを移る日のマップです（夜は高知に泊まる）",
          "宇和島から窪川まで行く予土線は1日4本。このコースは13:27発",
          "乗車券は「松山→高知（予土線経由）」の1枚（5,380円）で、途中下車できます",
          "交通系ICカードは使えません。切符は駅の窓口か券売機で",
          "予土線のホビートレインとトロッコの車両にはトイレがありません。乗る前に駅で",
          "宇和島駅にはコインロッカーがあります。窪川駅にはありません"
        ],
        "day": [
          {
            "time": "9:07",
            "area": "松山",
            "title": "特急宇和海で宇和島へ",
            "text": "大街道からは8:32の路面電車で。",
            "photo": [
              "matsuyama",
              0
            ],
            "note": "宇和島10:30"
          },
          {
            "time": "10:40",
            "area": "宇和島",
            "title": "山の上の天守へ",
            "text": "駅から35分ほど、石段が続きます。（写真：Suicasmo / CC BY-SA 4.0）",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "12:05",
            "area": "宇和島",
            "title": "かどや 本店で宇和島鯛めし",
            "text": "駅から歩いて3分。木曜のお昼は弁天町店へ。（写真：Snap55 / CC BY 3.0）",
            "photo": [
              "kadoya",
              0
            ]
          },
          {
            "time": "13:27",
            "area": "宇和島",
            "title": "予土線で山の中へ",
            "text": "江川崎までは広見川に沿って走ります。",
            "photo": [
              "yodo",
              2
            ]
          },
          {
            "time": "14:35",
            "area": "江川崎〜土佐大正",
            "title": "四万十川と沈下橋",
            "text": "川が右に左に入れかわります。",
            "photo": [
              "river",
              0
            ]
          },
          {
            "time": "15:56",
            "area": "窪川",
            "title": "特急あしずりで高知へ",
            "text": "窪川15:34着、22分で乗りかえ。",
            "photo": [
              "kubokawa",
              0
            ],
            "note": "高知17:04"
          },
          {
            "time": "17:30",
            "area": "高知",
            "title": "夜はひろめ市場で鰹",
            "text": "このサイトの「高知の1日」のマップも。",
            "photo": [
              "kochi",
              0
            ]
          }
        ]
      },
      "early": {
        "kicker": "松山から高知へ移る日（朝6:49に出発）",
        "h1": "朝の宇和島から、しまんトロッコの列車で四万十川へ。お昼は鰹の港町・久礼の市場で。",
        "lead": "宇和島9:34発の予土線は、春〜秋の土日祝にトロッコの車両がつく列車（しまんトロッコ2号）。半家（はげ）から土佐大正までは、窓のない車両で四万十川の風を受けて走ります。宇和島の魚屋さんでお刺身、向かいのスーパーで白ごはんを買っておけば、川を見ながら列車の中で食べられます。窪川で乗りかえて、鰹の一本釣りの港町・久礼（くれ）の市場で鰹のたたきのお昼。高知に15:05に着くので、夕方は高知城やひろめ市場へ。松山を6:49の特急で出ます。トロッコのない冬も、同じ時刻の列車から川が見られます。",
        "who": [
          "日帰りではなく、松山と高知のあいだを移る日のマップです（夜は高知に泊まる）",
          "松山6:49発の特急に乗ります。大街道からは6:27の路面電車で、乗りかえは9分",
          "しまんトロッコは春〜秋の運転日だけ（2026年は11月29日まで、次は2027年3月20日から）。トロッコには座席指定券530円",
          "宇和島9:34の列車を逃すと、次の窪川行きは13:27",
          "列車の中で食べ物が買えるのはトロッコの日だけ。お刺身と白ごはんを宇和島で買っておく",
          "久礼大正町市場は水曜休みの店が多く、15時ごろ閉まる店が多い"
        ],
        "day": [
          {
            "time": "6:49",
            "area": "松山",
            "title": "朝の特急宇和海で宇和島へ",
            "text": "大街道からは6:27の路面電車で。",
            "photo": [
              "matsuyama",
              0
            ],
            "note": "宇和島8:14"
          },
          {
            "time": "8:14",
            "area": "宇和島",
            "title": "ヤシの並ぶ駅前を歩く",
            "text": "9時までは、駅前の通りと商店街を歩いて。",
            "photo": [
              "uwajima",
              0
            ]
          },
          {
            "time": "9:00",
            "area": "宇和島",
            "title": "魚屋でお刺身、スーパーで白ごはん",
            "text": "魚浩鮮魚店と、向かいのフジ宇和島店で。列車の中のお昼に。",
            "photo": [
              "uoko",
              0
            ]
          },
          {
            "time": "9:34",
            "area": "宇和島",
            "title": "しまんトロッコの列車で出発",
            "text": "トロッコの日は2号。江川崎で少し止まります。",
            "photo": [
              "yodo",
              0
            ]
          },
          {
            "time": "10:54",
            "area": "半家〜土佐大正",
            "title": "四万十川の上をトロッコで",
            "text": "トロッコの日は、この区間だけトロッコ車両に。",
            "photo": [
              "river",
              2
            ]
          },
          {
            "time": "12:33",
            "area": "窪川",
            "title": "普通列車で土佐久礼へ",
            "text": "窪川12:11着、22分で乗りかえ。",
            "photo": [
              "kubokawa",
              1
            ],
            "note": "土佐久礼13:01"
          },
          {
            "time": "13:10",
            "area": "久礼",
            "title": "市場で鰹のたたき",
            "text": "鰹のたたきとお刺身の定食（2025年9月）。",
            "photo": [
              "kure",
              4
            ]
          },
          {
            "time": "14:12",
            "area": "土佐久礼",
            "title": "特急で高知へ",
            "text": "高知城は最終入館16:30。",
            "photo": [
              "kochi",
              1
            ],
            "note": "高知15:05"
          }
        ]
      },
      "west": {
        "kicker": "高知から松山へ移る日（9時半ごろに出発）",
        "h1": "鰹の港町で早めのお昼。午後は予土線で四万十川に沿って、夜は宇和島鯛めし。",
        "lead": "高知から特急で、鰹の一本釣りの港町・久礼（くれ）へ。市場で鰹のたたきのお昼を食べたら、窪川13:15発の予土線へ。春〜秋の土日祝はトロッコの車両がつく列車（しまんトロッコ1号）で、四万十川を右に左に見ながら江川崎、宇和島（うわじま）へ。夕方は山の上の天守を見上げて、晩ごはんは宇和島鯛めし。特急宇和海で松山に20:18着。宇和島に泊まって、次の朝に天守と庭を見る手もあります。",
        "who": [
          "日帰りではなく、高知と松山のあいだを移る日のマップです（夜は松山か宇和島に泊まる）",
          "乗車券は「高知→松山（予土線経由）」の1枚（5,380円）で、途中下車できます",
          "窪川13:15の列車を逃すと、次の宇和島行きは17:41",
          "宇和島に着くのは16:08。11〜2月は天守が16:00、城山の門が17:00に閉まります",
          "予土線のホビートレインとトロッコの車両にはトイレがありません。窪川駅で",
          "宇和島から松山への最終の特急は21:25発"
        ],
        "day": [
          {
            "time": "9:51",
            "area": "高知",
            "title": "特急で土佐久礼へ",
            "text": "切符は予土線経由で松山まで。",
            "photo": [
              "kochi",
              1
            ],
            "note": "土佐久礼10:39"
          },
          {
            "time": "10:45",
            "area": "久礼",
            "title": "市場で鰹のたたきのお昼",
            "text": "混む前の11時ごろに（写真は2025年9月）。",
            "photo": [
              "kure",
              4
            ]
          },
          {
            "time": "12:41",
            "area": "土佐久礼",
            "title": "窪川で予土線に乗りかえ",
            "text": "窪川12:57着、13:15発。",
            "photo": [
              "yodo",
              1
            ]
          },
          {
            "time": "13:15",
            "area": "窪川〜江川崎",
            "title": "四万十川と沈下橋",
            "text": "トロッコの日は1号。土佐昭和〜半家でトロッコに。",
            "photo": [
              "river",
              1
            ]
          },
          {
            "time": "15:00",
            "area": "江川崎",
            "title": "山の中を宇和島へ",
            "text": "江川崎では15:00の発車まで止まります。",
            "photo": [
              "yodo",
              4
            ],
            "note": "宇和島16:08"
          },
          {
            "time": "16:15",
            "area": "宇和島",
            "title": "夕方の城山",
            "text": "日が暮れると天守がライトアップ。（写真：Saigen Jiro / CC0）",
            "photo": [
              "castle",
              1
            ]
          },
          {
            "time": "17:15",
            "area": "宇和島",
            "title": "宇和島鯛めしの晩ごはん",
            "text": "かどや 本店、夜は17:00から。（写真：Snap55 / CC BY 3.0）",
            "photo": [
              "kadoya",
              0
            ]
          },
          {
            "time": "18:46",
            "area": "宇和島",
            "title": "特急宇和海で松山へ",
            "text": "最終は21:25発。",
            "photo": [
              "matsuyama",
              0
            ],
            "note": "松山20:18"
          }
        ]
      }
    },
    "courseLate": "松山→高知\n9時ごろ出発",
    "courseEarly": "松山→高知\n朝6:49発",
    "courseWest": "高知→松山\n9時半ごろ出発"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Shimanto & Uwajima MAP: Matsuyama ⇔ Kochi on the Yodo Line",
    "titleMain": "Shimanto & Uwajima",
    "titleSub": "四万十川と宇和島 松山⇔高知 予土線の1日",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. This map is for a travel day between Matsuyama and Kochi, so you start and finish in different towns. Only four Yodo Line trains a day run through to Kubokawa, so the times are built around them. The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of Uwajima Castle, Tenshaen, Kadoya’s tai-meshi, Iwamoto-ji and the three bridges at Tosa-Showa are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites (JR Shikoku, Uwajima City, the restaurants) and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. The station and train stops are on every route.",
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
    "swCourse": "Direction and start",
    "courseAria": "Direction and start",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 29, 2026 with official sites (JR Shikoku, Uwajima City and others) and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose direction and start",
          "text": "Use the buttons above the list: Matsuyama → Kochi (leave around 9:00, or at 6:49), or Kochi → Matsuyama. The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. Tap “Want to go” to add Tenshaen, Iwamoto-ji, the Uokou fish shop (sashimi) or, on the early course, Uwajima Castle."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could trip you up (how few trains there are, cars without toilets, closing days) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "The Shimanto from the Yodo Line",
      "favText": "From Ekawasaki to Tosa-Taisho the river swaps from one side to the other. Photo from the Torocco No. 2, September 2026.",
      "favPhoto": [
        "river",
        0
      ],
      "dealsLead": "One ticket, “Matsuyama → Kochi via the Yodo Line”, costs ¥5,380 and lets you stop over on the way (valid 3 days). Each limited express adds ¥1,200 (non-reserved). The Torocco trolley car needs a ¥530 seat ticket. Uwajima Castle keep is ¥200.",
      "deals": [
        {
          "name": "Ticket Matsuyama → Kochi (via the Yodo Line)",
          "price": "¥5,380",
          "text": "Stopovers allowed at Uwajima, Kubokawa and elsewhere. Valid 3 days. Same in reverse.",
          "url": "https://www.jr-shikoku.co.jp/global/en/kippu_info/jyosyaken.html"
        },
        {
          "name": "Limited express (Uwakai, Ashizuri), non-reserved",
          "price": "¥1,200",
          "text": "Per train. This map uses two.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Shimanto Torocco seat ticket",
          "price": "¥530",
          "text": "Running days only, spring to autumn. On sale from 10:00 one month ahead.",
          "url": "https://www.jr-shikoku.co.jp/yodo_line/shimantorokko.html"
        },
        {
          "name": "Uwajima Castle keep",
          "price": "¥200",
          "text": "65+ ¥160; free for high-school age and under.",
          "url": "https://www.city.uwajima.ehime.jp/site/uwajima-jo/ujouannnai3.html"
        },
        {
          "name": "Tenshaen Garden",
          "price": "¥500",
          "text": "High school and 65+ ¥300. Combined ticket with the keep and the Date Museum ¥700.",
          "url": "https://www.uwajima.org/spot/index2.html"
        }
      ],
      "footer1": "An original map made by Toshi (Uwajima Castle, Tenshaen, Kadoya’s tai-meshi and Iwamoto-ji are introduced with official information and photos from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "Moving from Matsuyama to Kochi (leave around 9:00)",
        "h1": "A white keep on a wooded hill, sea bream on rice for lunch, and the Shimanto outside the train window all afternoon.",
        "lead": "In the middle of Uwajima, an Edo-period castle keep still stands on a wooded hill. Lunch is Uwajima tai-meshi: raw sea bream in an egg sauce over rice. In the afternoon the Yodo Line climbs into the hills, and from Ekawasaki it follows the Shimanto River, crossing from side to side past low bridges with no parapets. Leave Matsuyama on the 9:07 express and reach Kochi at 17:04, on one ticket that lets you stop off in Uwajima and Kubokawa.",
        "who": [
          "This is not a day trip: it is the day you move from Matsuyama to Kochi (stay in Kochi tonight)",
          "Only four Yodo Line trains a day go from Uwajima to Kubokawa; this course uses the 13:27",
          "One ticket “Matsuyama → Kochi via the Yodo Line” (¥5,380) allows stopovers",
          "IC cards don’t work. Buy tickets at the ticket office or a machine",
          "The Hobby Trains and the Torocco car have no toilet: go at the station first",
          "Uwajima Station has coin lockers; Kubokawa does not"
        ],
        "day": [
          {
            "time": "9:07",
            "area": "Matsuyama",
            "title": "The Uwakai express to Uwajima",
            "text": "From Okaido, the 8:32 streetcar.",
            "photo": [
              "matsuyama",
              0
            ],
            "note": "Uwajima 10:30"
          },
          {
            "time": "10:40",
            "area": "Uwajima",
            "title": "Up to the hilltop keep",
            "text": "About 35 minutes from the station, mostly stone steps. (Photo: Suicasmo / CC BY-SA 4.0)",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "12:05",
            "area": "Uwajima",
            "title": "Uwajima tai-meshi at Kadoya",
            "text": "Three minutes from the station. On Thursdays use the Bentencho branch. (Photo: Snap55 / CC BY 3.0)",
            "photo": [
              "kadoya",
              0
            ]
          },
          {
            "time": "13:27",
            "area": "Uwajima",
            "title": "The Yodo Line into the hills",
            "text": "Along the Hiromi River as far as Ekawasaki.",
            "photo": [
              "yodo",
              2
            ]
          },
          {
            "time": "14:35",
            "area": "Ekawasaki–Tosa-Taisho",
            "title": "The Shimanto and its low bridges",
            "text": "The river keeps switching sides.",
            "photo": [
              "river",
              0
            ]
          },
          {
            "time": "15:56",
            "area": "Kubokawa",
            "title": "The Ashizuri express to Kochi",
            "text": "Arrive Kubokawa 15:34; 22 minutes to change.",
            "photo": [
              "kubokawa",
              0
            ],
            "note": "Kochi 17:04"
          },
          {
            "time": "17:30",
            "area": "Kochi",
            "title": "Bonito at Hirome Market",
            "text": "See also the “A day in Kochi” map.",
            "photo": [
              "kochi",
              0
            ]
          }
        ]
      },
      "early": {
        "kicker": "Moving from Matsuyama to Kochi (leave at 6:49)",
        "h1": "From morning Uwajima on the Torocco train along the Shimanto, with lunch at the market in the bonito port of Kure.",
        "lead": "The 9:34 Yodo Line train from Uwajima carries an open trolley car on spring-to-autumn weekends and holidays (Shimanto Torocco No. 2). From Hage to Tosa-Taisho you ride in the open air above the Shimanto. Pick up sashimi at a fishmonger in Uwajima and white rice at the supermarket opposite, and eat on the train with the river outside. Change at Kubokawa for the pole-and-line bonito port of Kure and a seared-bonito lunch in its market. You reach Kochi at 15:05, in time for Kochi Castle or Hirome Market. Leave Matsuyama on the 6:49 express. In winter, without the trolley, the same train still gives you the river.",
        "who": [
          "This is not a day trip: it is the day you move from Matsuyama to Kochi (stay in Kochi tonight)",
          "Take the 6:49 express. From Okaido, the 6:27 streetcar leaves you 9 minutes",
          "The Torocco runs only on set days, spring to autumn (2026 ended on 29 Nov; next from 20 Mar 2027). Seat ticket ¥530",
          "Miss the 9:34 from Uwajima and the next train to Kubokawa is 13:27",
          "Food is sold on board only on Torocco days: buy sashimi and rice in Uwajima",
          "At Kure market many shops close on Wednesdays and around 15:00"
        ],
        "day": [
          {
            "time": "6:49",
            "area": "Matsuyama",
            "title": "An early Uwakai express",
            "text": "From Okaido, the 6:27 streetcar.",
            "photo": [
              "matsuyama",
              0
            ],
            "note": "Uwajima 8:14"
          },
          {
            "time": "8:14",
            "area": "Uwajima",
            "title": "Palm trees outside the station",
            "text": "Until 9:00, walk the station street and the arcade.",
            "photo": [
              "uwajima",
              0
            ]
          },
          {
            "time": "9:00",
            "area": "Uwajima",
            "title": "Sashimi from a fishmonger, rice from a supermarket",
            "text": "At Uokou fish shop and Fuji Uwajima opposite: lunch for the train.",
            "photo": [
              "uoko",
              0
            ]
          },
          {
            "time": "9:34",
            "area": "Uwajima",
            "title": "Off on the Torocco train",
            "text": "No. 2 on Torocco days. A short stop at Ekawasaki.",
            "photo": [
              "yodo",
              0
            ]
          },
          {
            "time": "10:54",
            "area": "Hage–Tosa-Taisho",
            "title": "Over the Shimanto by trolley",
            "text": "On Torocco days you ride the trolley car on this stretch only.",
            "photo": [
              "river",
              2
            ]
          },
          {
            "time": "12:33",
            "area": "Kubokawa",
            "title": "A local train to Tosa-Kure",
            "text": "Arrive Kubokawa 12:11; 22 minutes to change.",
            "photo": [
              "kubokawa",
              1
            ],
            "note": "Tosa-Kure 13:01"
          },
          {
            "time": "13:10",
            "area": "Kure",
            "title": "Seared bonito at the market",
            "text": "A seared bonito and sashimi set (September 2025).",
            "photo": [
              "kure",
              4
            ]
          },
          {
            "time": "14:12",
            "area": "Tosa-Kure",
            "title": "The express to Kochi",
            "text": "Kochi Castle’s last entry is 16:30.",
            "photo": [
              "kochi",
              1
            ],
            "note": "Kochi 15:05"
          }
        ]
      },
      "west": {
        "kicker": "Moving from Kochi to Matsuyama (leave around 9:30)",
        "h1": "An early lunch in a bonito port, the Shimanto on the Yodo Line, and sea bream rice for dinner in Uwajima.",
        "lead": "Take the express from Kochi to Kure, a pole-and-line bonito port, and have seared bonito for lunch in its market. Then catch the 13:15 Yodo Line train from Kubokawa, with an open trolley car on spring-to-autumn weekends and holidays (Shimanto Torocco No. 1), and follow the Shimanto past Ekawasaki to Uwajima. Look up at the castle keep at dusk, eat Uwajima tai-meshi, and ride the Uwakai express to Matsuyama by 20:18. Or stay the night in Uwajima and see the keep and garden in the morning.",
        "who": [
          "This is not a day trip: it is the day you move from Kochi to Matsuyama (stay in Matsuyama or Uwajima tonight)",
          "One ticket “Kochi → Matsuyama via the Yodo Line” (¥5,380) allows stopovers",
          "Miss the 13:15 from Kubokawa and the next train to Uwajima is 17:41",
          "You reach Uwajima at 16:08. Nov–Feb the keep closes at 16:00 and the hill gates at 17:00",
          "The Hobby Trains and the Torocco car have no toilet: go at Kubokawa Station",
          "The last express from Uwajima to Matsuyama leaves at 21:25"
        ],
        "day": [
          {
            "time": "9:51",
            "area": "Kochi",
            "title": "The express to Tosa-Kure",
            "text": "Ticket: via the Yodo Line to Matsuyama.",
            "photo": [
              "kochi",
              1
            ],
            "note": "Tosa-Kure 10:39"
          },
          {
            "time": "10:45",
            "area": "Kure",
            "title": "Seared bonito for lunch",
            "text": "Around 11:00, before the rush (photo September 2025).",
            "photo": [
              "kure",
              4
            ]
          },
          {
            "time": "12:41",
            "area": "Tosa-Kure",
            "title": "Change to the Yodo Line at Kubokawa",
            "text": "Arrive 12:57, leave 13:15.",
            "photo": [
              "yodo",
              1
            ]
          },
          {
            "time": "13:15",
            "area": "Kubokawa–Ekawasaki",
            "title": "The Shimanto and its low bridges",
            "text": "Torocco No. 1 on running days: trolley car from Tosa-Showa to Hage.",
            "photo": [
              "river",
              1
            ]
          },
          {
            "time": "15:00",
            "area": "Ekawasaki",
            "title": "Through the hills to Uwajima",
            "text": "The train waits at Ekawasaki until 15:00.",
            "photo": [
              "yodo",
              4
            ],
            "note": "Uwajima 16:08"
          },
          {
            "time": "16:15",
            "area": "Uwajima",
            "title": "The castle hill at dusk",
            "text": "After dark the keep is lit. (Photo: Saigen Jiro / CC0)",
            "photo": [
              "castle",
              1
            ]
          },
          {
            "time": "17:15",
            "area": "Uwajima",
            "title": "Uwajima tai-meshi for dinner",
            "text": "Kadoya main shop, dinner from 17:00. (Photo: Snap55 / CC BY 3.0)",
            "photo": [
              "kadoya",
              0
            ]
          },
          {
            "time": "18:46",
            "area": "Uwajima",
            "title": "The Uwakai express to Matsuyama",
            "text": "Last train 21:25.",
            "photo": [
              "matsuyama",
              0
            ],
            "note": "Matsuyama 20:18"
          }
        ]
      }
    },
    "courseLate": "Matsuyama→Kochi\nleave ~9:00",
    "courseEarly": "Matsuyama→Kochi\nleave 6:49",
    "courseWest": "Kochi→Matsuyama\nleave ~9:30"
  }
};
