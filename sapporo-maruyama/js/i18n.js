/* Page texts in Japanese and English.
   Toshi 個人のマップ。札幌 円山・大倉山と藻岩山の夜景（起点は札幌駅〜大通〜すすきののホテル、9:15に出る）。コースは1つ（data/routes/sapporo-maruyama.json）。
   紹介ページの写真は [スポットの id, 写真の番号]。写真は Wikimedia Commons と、2026-12-05 からオーナーの写真（<id>-<番号>.jpg。並びは scripts/build_sapporo_data.py の OWN）。行った・食べたと書かない。
   時刻・料金は2026年11月29日に確認（出典は data/routes/sapporo-maruyama*.json の sources）。
   このファイルは直接直してよい。直したら scripts/sync_sapporo_maruyama.py の bump を上げてから sync を実行する */
window.SAPPORO_MARUYAMA_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "札幌 円山・大倉山と藻岩山の夜景 Sapporo Maruyama MAP",
    "titleMain": "円山・大倉山と藻岩山",
    "titleSub": "Maruyama, Okurayama & Mt. Moiwa",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。最初は、時間割どおりに回れる場所が選ばれています。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "文章：Toshi<br>写真：Toshi、Wikimedia Commons（Commons の写真は撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "walk": "歩く",
    "pay": "支払い",
    "reserve": "予約",
    "tattoo": "タトゥー",
    "season": "季節",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。出発の駅と、晩ごはんのすすきのは、どの組み合わせでも入ります。",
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
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんの見どころ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "入場料・乗り物",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、各施設の公式サイト、札幌市交通局のページ、乗換案内（12月3日・5日のダイヤ）で確認しました。食事代は別です。",
      "howHead": "このマップの使い方",
      "cta": "地図を見る",
      "footer1": "Toshiが作った、オリジナルマップです（公式サイトなどの情報と、Toshi と Wikimedia Commons の写真で紹介しています）。",
      "how": [
        {
          "title": "行き先を選ぶ",
          "text": "最初は、時間割どおりに回れる4か所（北海道神宮・円山動物園・大倉山・藻岩山）が選んであります。白い恋人パークは大倉山の代わりに選ぶ場所で、選ぶとそのときの回り方がひとことで出ます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの日・冬の歩道・ICカードなど、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "バスの時刻を先に見る",
          "text": "大倉山行きの「くらまる号」は1時間に1本、藻岩山行きの［循環円11］は1時間に1〜2本です。時刻は各スポットの下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。ラーメン横丁は最後の番号（すすきの）の中にあります。"
        }
      ],
      "kicker": "札幌の西と南の山へ1日（9:15にホテルを出る）",
      "h1": "雪の森の神宮、オリンピックのジャンプ台の上、そして日の入りの藻岩山。",
      "lead": "円山のふもとの森の中に北海道神宮。となりの円山動物園では、雪の中でホッキョクグマやユキヒョウが動き回ります。午後はバスで大倉山へ。1972年のオリンピックのジャンプ台の横をリフトで上がると、急な斜面の先に札幌の街が広がります。日の入りに合わせて藻岩山に上がり、空の色が消えていくのと入れ替わりに街の光が石狩湾まで広がるのを見たら、夜は市電ですすきのへ。札幌駅・大通・すすきののホテルを9:15に出て、地下鉄とバスでつなぐ1日です。",
      "favName": "藻岩山の夜景",
      "favText": "標高531mの展望台から、碁盤の目の光が石狩湾まで広がります。12月の日の入りは16時ごろ。このマップでは16:26に山麓駅に着いて、夕空から夜景に変わるところを見ます。",
      "favPhoto": [
        "moiwa",
        0
      ],
      "who": [
        "北海道神宮は11月〜2月は7:00〜16:00に開門・閉門（無料）。1月1日〜3日の初詣はとても混みます",
        "円山動物園は冬は9:30〜16:00（800円）。毎月第2・第4水曜日（2026年12月は9日・23日）と12月29日〜31日は休園",
        "大倉山のリフトは冬は9:00〜17:00（往復1,000円）。ジャンプの大会と公式練習の日は乗れないので、行く日の朝に公式サイトの運行状況を",
        "藻岩山は冬（12月〜3月）は11:00〜22:00、上り最終21:30。12月31日・1月1日休業、2027年3月29日〜4月28日は全館休業",
        "藻岩山と大倉山のリフト、オリンピックミュージアムは「さっぽろセレクト」Aコース（3,000円）で770円安くなります",
        "バスに3回、市電に1回乗ります。地下鉄の1日乗車券はバスと市電に使えないので、ICカードが便利です",
        "12月から3月は歩道が凍ります。動物園は坂、リフトと山頂は風が冷たいので、溝のある冬靴・手袋・帽子を",
        "日の入りは12月が16時ごろ、1月11日で16:20、2月11日で17:00。1月・2月は藻岩山行きのバスを16:55か17:10に"
      ],
      "dayHead": "1日の流れ（平日・土日祝とも。12月の時刻）",
      "day": [
        {
          "time": "9:15",
          "area": "大通",
          "title": "地下鉄東西線で円山公園へ",
          "text": "大通9:26・9:32発など、5分・210円。",
          "photo": [
            "eki",
            0
          ]
        },
        {
          "time": "9:50",
          "area": "北海道神宮",
          "title": "雪をかぶった森の参道",
          "text": "円山公園駅から公園の木立を抜けて15分。境内は無料。",
          "photo": [
            "jingu",
            0
          ]
        },
        {
          "time": "10:45",
          "area": "円山動物園",
          "title": "雪の日のホッキョクグマとユキヒョウ",
          "text": "園内でお昼。13:20のバスに乗るので、13:10に正門へ。",
          "photo": [
            "zoo",
            0
          ]
        },
        {
          "time": "13:35",
          "area": "大倉山",
          "title": "ジャンプ台の上から、街を見下ろす",
          "text": "くらまる号で13分。リフトとオリンピックミュージアム。",
          "photo": [
            "okurayama",
            0
          ]
        },
        {
          "time": "16:26",
          "area": "藻岩山",
          "title": "日の入りから夜景へ",
          "text": "円山公園駅前16:10の［循環円11］で16分。ロープウェイとミニケーブルカーで山頂へ。",
          "photo": [
            "moiwa",
            1
          ]
        },
        {
          "time": "18:40",
          "area": "すすきの",
          "title": "味噌ラーメンか、ジンギスカン",
          "text": "市電で30分あまり。ラーメン横丁には17軒ほど。",
          "photo": [
            "susukino",
            0
          ]
        }
      ],
      "dealsLead": "バスと市電はICカードで乗れます。入場料は大人1人の金額です。",
      "deals": [
        {
          "name": "北海道神宮",
          "price": "無料",
          "text": "11月〜2月は7:00〜16:00、3月は7:00〜17:00、4月〜10月は6:00〜17:00に開門・閉門。",
          "url": "http://www.hokkaidojingu.or.jp/access.html"
        },
        {
          "name": "札幌市円山動物園",
          "price": "800円",
          "text": "冬は9:30〜16:00（最終入園15:30）。高校生400円、中学生以下無料。第2・第4水曜休園。",
          "url": "https://www.city.sapporo.jp/zoo/s077/76124.html"
        },
        {
          "name": "大倉山（リフト往復＋オリンピックミュージアム）",
          "price": "1,370円",
          "text": "高校生以上のセット券。リフトだけなら往復1,000円、ミュージアムだけなら670円。",
          "url": "https://okurayama-jump.jp/guide/fee/"
        },
        {
          "name": "藻岩山（ロープウェイ＋ミニケーブルカー）",
          "price": "往復2,100円",
          "text": "冬は11:00〜22:00、上り最終21:30。小人1,050円。ロープウェイだけの往復は1,400円。",
          "url": "https://mt-moiwa.jp/guide/"
        },
        {
          "name": "さっぽろセレクト Aコース",
          "price": "3,000円",
          "text": "藻岩山＋ほか2か所（大倉山のリフト、オリンピックミュージアムなど）。別々に買うより安くなります。条件は要確認。",
          "url": "http://www.sapporoselect.jp/courseA.php"
        },
        {
          "name": "白い恋人パーク（有料エリア）",
          "price": "1,200円",
          "text": "大倉山の代わりに選んだ日。イルミネーションと中庭は無料（2026年12月1日〜2027年3月31日は16:00〜19:00点灯）。",
          "url": "https://www.shiroikoibitopark.jp/illumination/"
        }
      ]
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Sapporo: Maruyama, Okurayama and the night view from Mt. Moiwa",
    "titleMain": "Maruyama, Okurayama & Mt. Moiwa",
    "titleSub": "円山・大倉山と藻岩山",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "The numbers are the order you go round them. To start with, the places that fit the timetable are already chosen. The dotted line shows the order, not the actual streets.",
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
    "credit": "Text: Toshi<br>Photos: Toshi and Wikimedia Commons (for Commons photos the photographer and licence are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "walk": "On foot",
    "pay": "Paying",
    "reserve": "Booking",
    "tattoo": "Tattoos",
    "season": "Season",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "To start with, the places that fit the timetable are already chosen, and the suggested times are for that combination. The station you start from and dinner in Susukino are always included.",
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
    "swMode": "How to go",
    "intro": {
      "favLabel": "Best moment",
      "whoHead": "Good to know",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "Admission and transport",
      "dealsMore": "See the official site or route planner",
      "dealsNote": "Prices are for one adult. Checked on 29 November 2026 against each place’s official website, the Sapporo transport bureau’s pages and a route planner (the 3 and 5 December timetable). Meals are extra.",
      "howHead": "How to use this map",
      "cta": "Open the map",
      "footer1": "An original map by Toshi, put together from official websites and other sources, with photos by Toshi and from Wikimedia Commons.",
      "how": [
        {
          "title": "Choose your stops",
          "text": "The four places that fit the timetable — Hokkaido Jingu, Maruyama Zoo, Okurayama and Mt. Moiwa — are chosen at first. Shiroi Koibito Park is the alternative to Okurayama; choose it and a line tells you how the day then works."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that trip people up at the door come first: closing days, icy pavements, IC cards. Times and prices are below them."
        },
        {
          "title": "Check the bus times first",
          "text": "The Kuramaru bus to Okurayama runs once an hour and the Junkan En 11 bus to Mt. Moiwa once or twice an hour. The times are under each spot."
        },
        {
          "title": "Search the route in Google Maps",
          "text": "“Open in Google Maps” on each spot takes you straight to directions. The ramen alley is inside the last stop, Susukino."
        }
      ],
      "kicker": "A day in Sapporo’s western and southern hills (leave your hotel at 9:15)",
      "h1": "A shrine in snowy woods, the top of an Olympic ski jump, and Mt. Moiwa at sunset.",
      "lead": "Hokkaido Jingu stands in the woods at the foot of Mt. Maruyama, and next door at Maruyama Zoo the polar bears and snow leopards are at their liveliest in the snow. In the afternoon a bus takes you to Okurayama: ride the chairlift up beside the 1972 Olympic ski jump and the city opens out below the steep landing slope. Then up Mt. Moiwa in time for sunset, to watch the sky fade as the city’s lights spread out to Ishikari Bay, and a tram back to Susukino for dinner. Leave your hotel by the station, Odori or Susukino at 9:15; the subway and three buses link it all.",
      "favName": "The night view from Mt. Moiwa",
      "favText": "From the 531 m observatory the grid of lights spreads all the way to Ishikari Bay. In December the sun sets around 16:00; on this map you reach the base station at 16:26 and watch the evening sky turn into the night view.",
      "favPhoto": [
        "moiwa",
        0
      ],
      "who": [
        "Hokkaido Jingu’s gates are open 7:00–16:00 from November to February (free). New Year visits on 1–3 January are extremely crowded",
        "Maruyama Zoo is open 9:30–16:00 in winter (¥800); closed on the 2nd and 4th Wednesday (9 and 23 December in 2026) and 29–31 December",
        "The Okurayama lift runs 9:00–17:00 in winter (¥1,000 return). It does not run on competition or official practice days, so check the operating status on the official site that morning",
        "Mt. Moiwa runs 11:00–22:00 in winter (December to March), last ride up 21:30; closed 31 December and 1 January, and entirely from 29 March to 28 April 2027",
        "The Sapporo Select “Course A” ticket (¥3,000) covers Mt. Moiwa, the Okurayama lift and the Olympic Museum for ¥770 less",
        "You ride a bus three times and a tram once. The subway day pass is not valid on buses or trams, so an IC card is the easy choice",
        "From December to March the pavements turn to ice; the zoo is hilly and the lift and summit are windy, so bring winter boots with a deep tread, gloves and a hat",
        "Sunset is around 16:00 in December, 16:20 on 11 January and 17:00 on 11 February; in January and February take the 16:55 or 17:10 bus to Mt. Moiwa"
      ],
      "dayHead": "The day, hour by hour (the same every day of the week; December times)",
      "day": [
        {
          "time": "9:15",
          "area": "Odori",
          "title": "The Tozai line to Maruyama-koen",
          "text": "From Odori at 9:26, 9:32 and so on; 5 minutes, ¥210.",
          "photo": [
            "eki",
            0
          ]
        },
        {
          "time": "9:50",
          "area": "Hokkaido Jingu",
          "title": "A forest approach under snow",
          "text": "Fifteen minutes from Maruyama-koen Station through the park; free to enter.",
          "photo": [
            "jingu",
            0
          ]
        },
        {
          "time": "10:45",
          "area": "Maruyama Zoo",
          "title": "Polar bears and snow leopards in the snow",
          "text": "Lunch inside; be back at the main gate by 13:10 for the 13:20 bus.",
          "photo": [
            "zoo",
            0
          ]
        },
        {
          "time": "13:35",
          "area": "Okurayama",
          "title": "Look down on the city from the top of the jump",
          "text": "Thirteen minutes on the Kuramaru bus; the lift and the Olympic Museum.",
          "photo": [
            "okurayama",
            0
          ]
        },
        {
          "time": "16:26",
          "area": "Mt. Moiwa",
          "title": "From sunset into the night view",
          "text": "The 16:10 Junkan En 11 from Maruyama-koen-ekimae, 16 minutes; then the ropeway and cable car to the top.",
          "photo": [
            "moiwa",
            1
          ]
        },
        {
          "time": "18:40",
          "area": "Susukino",
          "title": "Miso ramen or grilled lamb",
          "text": "Just over 30 minutes by tram; about seventeen shops in the ramen alley.",
          "photo": [
            "susukino",
            0
          ]
        }
      ],
      "dealsLead": "Buses and trams take IC cards. Admission prices are for one adult.",
      "deals": [
        {
          "name": "Hokkaido Jingu",
          "price": "Free",
          "text": "Gates open 7:00–16:00 from November to February, 7:00–17:00 in March, 6:00–17:00 from April to October.",
          "url": "http://www.hokkaidojingu.or.jp/access.html"
        },
        {
          "name": "Sapporo Maruyama Zoo",
          "price": "¥800",
          "text": "Winter 9:30–16:00 (last entry 15:30). High school students ¥400, younger free. Closed on the 2nd and 4th Wednesday.",
          "url": "https://www.city.sapporo.jp/zoo/s077/76124.html"
        },
        {
          "name": "Okurayama (lift return + Olympic Museum)",
          "price": "¥1,370",
          "text": "Combined ticket for ages 16 and up. The lift alone is ¥1,000 return, the museum alone ¥670.",
          "url": "https://okurayama-jump.jp/guide/fee/"
        },
        {
          "name": "Mt. Moiwa (ropeway + cable car)",
          "price": "¥2,100 return",
          "text": "Winter 11:00–22:00, last ride up 21:30. Children ¥1,050. Ropeway only, return: ¥1,400.",
          "url": "https://mt-moiwa.jp/guide/"
        },
        {
          "name": "Sapporo Select, Course A",
          "price": "¥3,000",
          "text": "Mt. Moiwa plus two more places (such as the Okurayama lift and the Olympic Museum), for less than buying them separately. Check the conditions when you buy.",
          "url": "http://www.sapporoselect.jp/courseA.php"
        },
        {
          "name": "Shiroi Koibito Park (paid area)",
          "price": "¥1,200",
          "text": "If you choose it instead of Okurayama. The illumination and courtyard are free (lit 16:00–19:00 from 1 Dec 2026 to 31 Mar 2027).",
          "url": "https://www.shiroikoibitopark.jp/illumination/"
        }
      ]
    }
  }
};
