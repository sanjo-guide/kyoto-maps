/* Page texts in Japanese and English.
   Toshi 個人のマップ。大歩危・小歩危と祖谷（高知・高松から日帰り）。写真は Wikimedia Commons（出発の高知駅・高松駅だけオーナーの写真）。
   コースは2つ（一覧の上のボタン）：late＝高知から（data/routes/oboke.json）、early＝高松から（oboke-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/oboke.json の sources）。直すときはこのファイルを直接直してよい */
window.OBOKE_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "大歩危・小歩危と祖谷 高知・高松から日帰り Oboke MAP",
    "titleMain": "大歩危・小歩危と祖谷",
    "titleSub": "Oboke & the Iya Valley, a day trip from Kochi or Takamatsu",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。祖谷の中はバスが1日8本（ひの字渓谷・祖谷温泉へは3本）なので、時刻はバスに合わせてあります。電車もバスも、平日と土日祝で同じ時刻です。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "文章：Toshi／写真：高知駅・高松駅は Toshi、ほかは Wikimedia Commons（撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "pay": "支払い",
    "cash": "現金を用意してください",
    "checked": "{d}に四国交通・三好市観光協会・各施設の公式サイトと乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。出発の駅、大歩危駅とバス、帰りの列車（高松からのコースは小歩危の車窓も）は、どの組み合わせでも入ります。",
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
    "swCourse": "出発する町",
    "courseAria": "出発する町",
    "courseLate": "高知から\n9:13発",
    "courseEarly": "高松から\n8:25発",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・バス・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、四国交通・三好市観光協会・各施設の公式サイトと乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "出発する町を選ぶ",
          "text": "一覧の上のボタンで「高知から」と「高松から」を選べます。祖谷の中の時間割は同じで、行きと帰りの列車が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。平家屋敷と道の駅の代わりに、ホテル祖谷温泉のケーブルカーと小便小僧も選べます（高知からのコースは、帰りにバスで小歩危を通る案も）。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、バスの本数、休みの曜日、かずら橋の架け替えなど、困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "祖谷のかずら橋",
      "favText": "シラクチカズラのつるで編んだ長さ45mの吊り橋。3年ごとに架け替えます。（写真：Kzaral / CC BY 2.0）",
      "favPhoto": [
        "kazura",
        0
      ],
      "dealsLead": "特急は高知→大歩危が片道2,630円、高松→大歩危が3,210円（自由席）。祖谷のバスは乗るたびに現金で払います。かずら橋550円、遊覧船1,800円。",
      "deals": [
        {
          "name": "JR 高知→大歩危（特急南風）",
          "price": "2,630円",
          "text": "50分。自由席。高松からは3,210円（しまんと）。2027年春から南風は全席指定の予定。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "四国交通バス 大歩危駅前→かずら橋夢舞台",
          "price": "670円",
          "text": "21分、1日8本。降りるときに現金で。",
          "url": "https://yonkoh.co.jp/wp/wp-content/uploads/2026/09/20260921184153246.pdf"
        },
        {
          "name": "祖谷のかずら橋",
          "price": "550円",
          "text": "小学生350円。キャッシュレス可。",
          "url": "https://miyoshi-tourism.jp/spot/iyanokazurabashi/"
        },
        {
          "name": "大歩危峡観光遊覧船",
          "price": "1,800円",
          "text": "約30分。小人900円（2026年9月から）。",
          "url": "https://mannaka.co.jp/sightseeingboat/"
        },
        {
          "name": "平家屋敷民俗資料館",
          "price": "500円",
          "text": "小学生300円。",
          "url": "https://miyoshi-tourism.jp/spot/heikeyashikimuseum/"
        },
        {
          "name": "妖怪屋敷と石の博物館",
          "price": "800円",
          "text": "小中学生350円。12〜2月は火曜休み。",
          "url": "https://yamashiro-info.jp/?page_id=71"
        },
        {
          "name": "ホテル祖谷温泉 日帰り入浴",
          "price": "2,000円",
          "text": "ケーブルカー・露天風呂・展望風呂込み。水曜休み。",
          "url": "https://www.iyaonsen.co.jp/onsen/roten/"
        },
        {
          "name": "定期観光バス 大歩危祖谷コース",
          "price": "13,000円",
          "text": "入場料・遊覧船・昼食込み。12〜2月は土日祝だけ（専用サイトの予約で8,000円）。",
          "url": "https://yonkoh.co.jp/teikan_oboke_iya"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（公式サイトなどの情報と、Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "高知から日帰り（9時すぎに出発）",
        "h1": "エメラルド色の川と、白い岩の谷。つるで編んだ吊り橋を、足もとの川を見ながら渡る。",
        "lead": "大歩危（おおぼけ）は、吉野川が1億〜2億年前に海の底でできた岩を削った深い峡谷。遊覧船に乗ると、エメラルド色の水面から白い岩の壁を見上げます。山をひとつ越えた祖谷（いや）には、シラクチカズラのつるで編んだ長さ45mのかずら橋、川が「ひ」の字に曲がる祖谷渓、平家の落人の伝説が残る屋敷。車がなくても、高知から特急南風で50分、大歩危駅から1日8本のバスで回れます。時刻はバスに合わせて組んであるので、その通りに乗れば迷いません。17:41に高知に戻り、夜はひろめ市場へ。",
        "who": [
          "祖谷へのバスは1日8本、ひの字渓谷・祖谷温泉へのバスは3本だけ。乗り遅れると次は1〜3時間後",
          "バスは現金で（交通系ICカードが使えるかは公式に書かれていません）",
          "高知県のJRでは交通系ICカードは使えません。大歩危駅には切符売り場がないので、帰りの切符も高知駅で",
          "2027年1月12日〜2月末ごろは、かずら橋が架け替えで渡れません",
          "道の駅大歩危は12〜2月の火曜、ホテル祖谷温泉は毎週水曜が休み",
          "ホテル祖谷温泉のタトゥーの決まりは公式に書かれていません（要確認）",
          "1月1日は祖谷のバスが全部運休"
        ],
        "day": [
          {
            "time": "9:13",
            "area": "高知",
            "title": "特急南風で大歩危へ",
            "text": "乗り換えなし、2,630円（自由席）。",
            "photo": [
              "kochi",
              1
            ],
            "note": "大歩危10:02"
          },
          {
            "time": "10:08",
            "area": "大歩危",
            "title": "バスで祖谷へ",
            "text": "かずら橋夢舞台まで21分、670円。（写真：Kzaral / CC BY 2.0）",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "10:44",
            "area": "祖谷渓",
            "title": "ひの字渓谷",
            "text": "バスを降りて13分、谷をのぞき込む。（写真：Shizuha / CC BY-SA 4.0）",
            "photo": [
              "hinoji",
              0
            ]
          },
          {
            "time": "11:10",
            "area": "祖谷",
            "title": "かずら橋と琵琶の滝",
            "text": "足もとのすき間から14m下の川。お昼はバスで2分の祖谷美人で祖谷そば。（写真：Hiroaki Kaneko / CC BY-SA 3.0）",
            "photo": [
              "kazura",
              1
            ]
          },
          {
            "time": "13:26",
            "area": "祖谷",
            "title": "平家屋敷",
            "text": "江戸時代の屋敷に、鎧や古文書。（写真：663highland / CC BY-SA 4.0）",
            "photo": [
              "heike",
              1
            ]
          },
          {
            "time": "14:45",
            "area": "大歩危",
            "title": "遊覧船で谷底から",
            "text": "30分、1,800円。（写真：Dokudami / CC BY-SA 4.0）",
            "photo": [
              "boat",
              0
            ]
          },
          {
            "time": "15:25",
            "area": "大歩危",
            "title": "妖怪屋敷と石の博物館",
            "text": "道の駅大歩危。12〜2月は火曜休み。（写真：先従隗始 / CC0）",
            "photo": [
              "michinoeki",
              0
            ]
          },
          {
            "time": "16:42",
            "area": "大歩危",
            "title": "南風で高知へ、夜はひろめ市場",
            "text": "最終は21:58発。（写真：MaedaAkihiko / CC0）",
            "photo": [
              "kaeri",
              0
            ],
            "note": "高知17:41"
          }
        ]
      },
      "early": {
        "kicker": "高松から日帰り（8:25に出発）",
        "h1": "エメラルド色の川と、白い岩の谷。つるで編んだ吊り橋を、足もとの川を見ながら渡る。",
        "lead": "大歩危（おおぼけ）は、吉野川が1億〜2億年前に海の底でできた岩を削った深い峡谷。遊覧船に乗ると、エメラルド色の水面から白い岩の壁を見上げます。山をひとつ越えた祖谷（いや）には、シラクチカズラのつるで編んだ長さ45mのかずら橋、川が「ひ」の字に曲がる祖谷渓、平家の落人の伝説が残る屋敷。車がなくても、高松から特急しまんとで乗り換えなし1時間17分。阿波池田を過ぎると小歩危の谷を通って大歩危へ。そこから1日8本のバスで回ります。時刻はバスに合わせて組んであるので、その通りに乗れば迷いません。高松着は18:37です。",
        "who": [
          "祖谷へのバスは1日8本、ひの字渓谷・祖谷温泉へのバスは3本だけ。乗り遅れると次は1〜3時間後",
          "バスは現金で（交通系ICカードが使えるかは公式に書かれていません）",
          "ICOCAは大歩危までは使えません。大歩危駅には切符売り場がないので、帰りの切符も高松駅で",
          "2027年1月12日〜2月末ごろは、かずら橋が架け替えで渡れません",
          "道の駅大歩危は12〜2月の火曜、ホテル祖谷温泉は毎週水曜が休み",
          "ホテル祖谷温泉のタトゥーの決まりは公式に書かれていません（要確認）",
          "1月1日は祖谷のバスが全部運休"
        ],
        "day": [
          {
            "time": "8:25",
            "area": "高松",
            "title": "特急しまんとで大歩危へ",
            "text": "乗り換えなし、3,210円（自由席）。",
            "photo": [
              "takamatsu",
              0
            ],
            "note": "大歩危9:42"
          },
          {
            "time": "9:30",
            "area": "小歩危",
            "title": "列車の窓から小歩危",
            "text": "阿波池田を出ると、吉野川の谷に入ります。（写真：Naokijp / CC BY-SA 4.0）",
            "photo": [
              "koboke",
              0
            ]
          },
          {
            "time": "10:08",
            "area": "大歩危",
            "title": "バスで祖谷へ",
            "text": "かずら橋夢舞台まで21分、670円。（写真：Kzaral / CC BY 2.0）",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "10:44",
            "area": "祖谷渓",
            "title": "ひの字渓谷",
            "text": "バスを降りて13分、谷をのぞき込む。（写真：Shizuha / CC BY-SA 4.0）",
            "photo": [
              "hinoji",
              0
            ]
          },
          {
            "time": "11:10",
            "area": "祖谷",
            "title": "かずら橋と琵琶の滝",
            "text": "足もとのすき間から14m下の川。お昼はバスで2分の祖谷美人で祖谷そば。（写真：Hiroaki Kaneko / CC BY-SA 3.0）",
            "photo": [
              "kazura",
              1
            ]
          },
          {
            "time": "13:26",
            "area": "祖谷",
            "title": "平家屋敷",
            "text": "江戸時代の屋敷に、鎧や古文書。（写真：663highland / CC BY-SA 4.0）",
            "photo": [
              "heike",
              1
            ]
          },
          {
            "time": "14:45",
            "area": "大歩危",
            "title": "遊覧船で谷底から",
            "text": "30分、1,800円。（写真：Dokudami / CC BY-SA 4.0）",
            "photo": [
              "boat",
              0
            ]
          },
          {
            "time": "15:25",
            "area": "大歩危",
            "title": "妖怪屋敷と石の博物館",
            "text": "道の駅大歩危。12〜2月は火曜休み。（写真：先従隗始 / CC0）",
            "photo": [
              "michinoeki",
              0
            ]
          },
          {
            "time": "17:02",
            "area": "大歩危",
            "title": "南風と快速で高松へ",
            "text": "宇多津で乗り換え。最終は21:28発。（写真：MaedaAkihiko / CC0）",
            "photo": [
              "kaeri",
              0
            ],
            "note": "高松18:37"
          }
        ]
      }
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Oboke & Iya MAP: a day trip from Kochi or Takamatsu",
    "titleMain": "Oboke & the Iya Valley",
    "titleSub": "大歩危・小歩危と祖谷 高知・高松から日帰り",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Inside the Iya Valley there are only eight buses a day (three to Hinoji Gorge and Iya Onsen), so the times follow the buses. Trains and buses run the same times every day. The dotted line shows the order, not the actual path.",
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
    "credit": "Text: Toshi / Photos: Kochi and Takamatsu stations by Toshi, all others from Wikimedia Commons (the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "pay": "Payment",
    "cash": "Bring cash",
    "checked": "Checked on Shikoku Kotsu’s, the Miyoshi tourism association’s and each place’s official website and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. The start station, Oboke Station and the bus, and the train home (plus Koboke from the train, from Takamatsu) are always included.",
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
    "swCourse": "Starting from",
    "courseAria": "Starting from",
    "courseLate": "From Kochi\n9:13",
    "courseEarly": "From Takamatsu\n8:25",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, buses and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 30, 2026 with Shikoku Kotsu, the Miyoshi tourism association, each place’s website and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose where you start",
          "text": "Use the buttons above the list: from Kochi or from Takamatsu. The plan inside the valley is the same; only the trains there and back change."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. Instead of the Heike house and the roadside station you can choose the Iya Onsen cable car and the Peeing Boy (from Kochi, also a bus ride home past Koboke)."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could trip you up (bus frequency, closing days, the bridge rebuilding) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Iya Kazurabashi vine bridge",
      "favText": "A 45-metre suspension bridge woven from silver-vine, rebuilt every three years. (Photo: Kzaral / CC BY 2.0)",
      "favPhoto": [
        "kazura",
        0
      ],
      "dealsLead": "The express costs ¥2,630 each way from Kochi to Oboke, ¥3,210 from Takamatsu (unreserved). Iya buses are paid in cash on each ride. The vine bridge is ¥550 and the boat ¥1,800.",
      "deals": [
        {
          "name": "JR Kochi → Oboke (Nanpu express)",
          "price": "¥2,630",
          "text": "50 min, unreserved. From Takamatsu ¥3,210 (Shimanto). The Nanpu is due to become all-reserved in spring 2027.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Shikoku Kotsu bus Oboke Station → Kazurabashi Yumebutai",
          "price": "¥670",
          "text": "21 min, 8 a day. Pay in cash when you get off.",
          "url": "https://yonkoh.co.jp/wp/wp-content/uploads/2026/09/20260921184153246.pdf"
        },
        {
          "name": "Iya Kazurabashi vine bridge",
          "price": "¥550",
          "text": "Elementary pupils ¥350. Cards and e-money OK.",
          "url": "https://miyoshi-tourism.jp/spot/iyanokazurabashi/"
        },
        {
          "name": "Oboke Gorge boat",
          "price": "¥1,800",
          "text": "About 30 min. Children ¥900 (from Sept 2026).",
          "url": "https://mannaka.co.jp/sightseeingboat/"
        },
        {
          "name": "Heike Yashiki folk museum",
          "price": "¥500",
          "text": "Elementary pupils ¥300.",
          "url": "https://miyoshi-tourism.jp/spot/heikeyashikimuseum/"
        },
        {
          "name": "Yokai house & stone museum",
          "price": "¥800",
          "text": "School pupils ¥350. Closed Tuesdays Dec–Feb.",
          "url": "https://yamashiro-info.jp/?page_id=71"
        },
        {
          "name": "Hotel Iya Onsen day bathing",
          "price": "¥2,000",
          "text": "Includes the cable car, riverside and view baths. Closed Wednesdays.",
          "url": "https://www.iyaonsen.co.jp/onsen/roten/"
        },
        {
          "name": "Oboke–Iya sightseeing bus",
          "price": "¥13,000",
          "text": "Entries, boat and lunch included. Dec–Feb weekends and holidays only (¥8,000 via the campaign site).",
          "url": "https://yonkoh.co.jp/teikan_oboke_iya"
        }
      ],
      "footer1": "An original map by Toshi, put together from official websites and other sources, with photos from Wikimedia Commons."
    },
    "introFor": {
      "late": {
        "kicker": "A day trip from Kochi (leave just after 9)",
        "h1": "Emerald water between pale rock walls, and a vine bridge with the river showing through your feet.",
        "lead": "Oboke is a deep gorge the Yoshino River has cut through rock formed on the seabed 100–200 million years ago. From a river boat you look up at pale rock walls over emerald water. Over the next ridge lies the Iya Valley: a 45-metre bridge woven from vines, a gorge where the river bends into the shape of the hiragana “ひ” (hi), and a house tied to the legend of the fleeing Heike clan. No car needed: it’s 50 minutes from Kochi on the Nanpu express, then the eight-a-day bus from Oboke Station. The plan is built around the bus times, so just follow it. Back in Kochi at 17:41 for an evening at Hirome Market.",
        "who": [
          "Only eight buses a day go into Iya, and only three to Hinoji Gorge and Iya Onsen. Miss one and the next is 1–3 hours later",
          "Pay the bus in cash (the company doesn’t say whether IC cards work)",
          "IC cards don’t work on JR in Kochi, and Oboke has no ticket office: buy your return at Kochi Station",
          "From 12 January to about the end of February 2027 the vine bridge is closed for rebuilding",
          "The roadside station closes on Tuesdays Dec–Feb; Hotel Iya Onsen closes every Wednesday",
          "Hotel Iya Onsen doesn’t publish a tattoo policy (please check)",
          "No Iya buses on 1 January"
        ],
        "day": [
          {
            "time": "9:13",
            "area": "Kochi",
            "title": "Nanpu express to Oboke",
            "text": "Direct, ¥2,630 (unreserved).",
            "photo": [
              "kochi",
              1
            ],
            "note": "Oboke 10:02"
          },
          {
            "time": "10:08",
            "area": "Oboke",
            "title": "Bus into Iya",
            "text": "21 min to Kazurabashi Yumebutai, ¥670. (Photo: Kzaral / CC BY 2.0)",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "10:44",
            "area": "Iya Gorge",
            "title": "Hinoji Gorge",
            "text": "Thirteen minutes off the bus, looking down into the gorge. (Photo: Shizuha / CC BY-SA 4.0)",
            "photo": [
              "hinoji",
              0
            ]
          },
          {
            "time": "11:10",
            "area": "Iya",
            "title": "The vine bridge and Biwa Falls",
            "text": "The river 14 m below, through the gaps. Lunch: Iya soba at Iya Bijin, two minutes by bus. (Photo: Hiroaki Kaneko / CC BY-SA 3.0)",
            "photo": [
              "kazura",
              1
            ]
          },
          {
            "time": "13:26",
            "area": "Iya",
            "title": "The Heike house",
            "text": "Armour and old documents in an Edo-period home. (Photo: 663highland / CC BY-SA 4.0)",
            "photo": [
              "heike",
              1
            ]
          },
          {
            "time": "14:45",
            "area": "Oboke",
            "title": "The gorge by boat",
            "text": "30 min, ¥1,800. (Photo: Dokudami / CC BY-SA 4.0)",
            "photo": [
              "boat",
              0
            ]
          },
          {
            "time": "15:25",
            "area": "Oboke",
            "title": "Yokai house and stone museum",
            "text": "At the roadside station. Closed Tuesdays Dec–Feb. (Photo: 先従隗始 / CC0)",
            "photo": [
              "michinoeki",
              0
            ]
          },
          {
            "time": "16:42",
            "area": "Oboke",
            "title": "Nanpu to Kochi, then Hirome Market",
            "text": "Last train 21:58. (Photo: MaedaAkihiko / CC0)",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Kochi 17:41"
          }
        ]
      },
      "early": {
        "kicker": "A day trip from Takamatsu (leave at 8:25)",
        "h1": "Emerald water between pale rock walls, and a vine bridge with the river showing through your feet.",
        "lead": "Oboke is a deep gorge the Yoshino River has cut through rock formed on the seabed 100–200 million years ago. From a river boat you look up at pale rock walls over emerald water. Over the next ridge lies the Iya Valley: a 45-metre bridge woven from vines, a gorge where the river bends into the shape of the hiragana “ひ” (hi), and a house tied to the legend of the fleeing Heike clan. No car needed: the Shimanto express runs direct from Takamatsu in 1 hr 17 min, passing through the Koboke gorge after Awa-Ikeda, and the eight-a-day bus takes you on from Oboke. The plan is built around the bus times, so just follow it. Back in Takamatsu at 18:37.",
        "who": [
          "Only eight buses a day go into Iya, and only three to Hinoji Gorge and Iya Onsen. Miss one and the next is 1–3 hours later",
          "Pay the bus in cash (the company doesn’t say whether IC cards work)",
          "ICOCA doesn’t reach Oboke, and Oboke has no ticket office: buy your return at Takamatsu",
          "From 12 January to about the end of February 2027 the vine bridge is closed for rebuilding",
          "The roadside station closes on Tuesdays Dec–Feb; Hotel Iya Onsen closes every Wednesday",
          "Hotel Iya Onsen doesn’t publish a tattoo policy (please check)",
          "No Iya buses on 1 January"
        ],
        "day": [
          {
            "time": "8:25",
            "area": "Takamatsu",
            "title": "Shimanto express to Oboke",
            "text": "Direct, ¥3,210 (unreserved).",
            "photo": [
              "takamatsu",
              0
            ],
            "note": "Oboke 9:42"
          },
          {
            "time": "9:30",
            "area": "Koboke",
            "title": "Koboke from the train",
            "text": "After Awa-Ikeda the line drops into the gorge. (Photo: Naokijp / CC BY-SA 4.0)",
            "photo": [
              "koboke",
              0
            ]
          },
          {
            "time": "10:08",
            "area": "Oboke",
            "title": "Bus into Iya",
            "text": "21 min to Kazurabashi Yumebutai, ¥670. (Photo: Kzaral / CC BY 2.0)",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "10:44",
            "area": "Iya Gorge",
            "title": "Hinoji Gorge",
            "text": "Thirteen minutes off the bus, looking down into the gorge. (Photo: Shizuha / CC BY-SA 4.0)",
            "photo": [
              "hinoji",
              0
            ]
          },
          {
            "time": "11:10",
            "area": "Iya",
            "title": "The vine bridge and Biwa Falls",
            "text": "The river 14 m below, through the gaps. Lunch: Iya soba at Iya Bijin, two minutes by bus. (Photo: Hiroaki Kaneko / CC BY-SA 3.0)",
            "photo": [
              "kazura",
              1
            ]
          },
          {
            "time": "13:26",
            "area": "Iya",
            "title": "The Heike house",
            "text": "Armour and old documents in an Edo-period home. (Photo: 663highland / CC BY-SA 4.0)",
            "photo": [
              "heike",
              1
            ]
          },
          {
            "time": "14:45",
            "area": "Oboke",
            "title": "The gorge by boat",
            "text": "30 min, ¥1,800. (Photo: Dokudami / CC BY-SA 4.0)",
            "photo": [
              "boat",
              0
            ]
          },
          {
            "time": "15:25",
            "area": "Oboke",
            "title": "Yokai house and stone museum",
            "text": "At the roadside station. Closed Tuesdays Dec–Feb. (Photo: 先従隗始 / CC0)",
            "photo": [
              "michinoeki",
              0
            ]
          },
          {
            "time": "17:02",
            "area": "Oboke",
            "title": "Nanpu and a rapid to Takamatsu",
            "text": "Change at Utazu. Last train 21:28. (Photo: MaedaAkihiko / CC0)",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Takamatsu 18:37"
          }
        ]
      }
    }
  }
};
