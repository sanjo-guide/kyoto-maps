/* Page texts in Japanese and English.
   Toshi 個人のマップ。高知市の1日（高知のホテルから）。写真はオーナーの写真（2025年9月）と、高知城・はりまや橋の橋・桂浜・五台山は Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：city＝高知市内で1日（data/routes/kochi.json）、kure＝久礼の市場でお昼（kochi-kure.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/kochi.json の sources）。直すときはこのファイルを直接直してよい */
window.KOCHI_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "高知で1日 高知城・ひろめ市場・桂浜 Kochi MAP",
    "titleMain": "高知で1日",
    "titleSub": "A day in Kochi",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。平日と土日祝で便が違う電車・バスは、両方書いてあります。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（高知城・はりまや橋の橋・桂浜・五台山の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや高知市観光協会、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。出発の場所（久礼のコースは帰りの駅も）は、どの組み合わせでも入ります。",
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
    "swCourse": "コース",
    "courseAria": "コース",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・バス・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、各施設の公式サイト・こうち旅ネット・とさでん交通と乗換案内（12月3日・5日・6日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "コースを選ぶ",
          "text": "一覧の上のボタンで「高知市内で1日」と「久礼の市場でお昼」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。「行きたい」を押すと、外したり足したりできます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの曜日・最終入館・現金のことなど、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "藁焼きの鰹のたたき",
      "favText": "明神丸 本店。塩で食べるたたきもおすすめです（2025年9月）。",
      "favPhoto": [
        "myojin",
        0
      ],
      "dealsLead": "路面電車は1回230円。桂浜へはMY遊バスの桂浜券1,500円で、その日の路面電車（市内均一の区間）にも乗れます。高知城は500円です。",
      "deals": [
        {
          "name": "路面電車（市内均一の区間）",
          "price": "230円",
          "text": "降りるときに現金で。一日乗車券は500円。",
          "url": "https://www.tosaden.co.jp/train/oneday.php"
        },
        {
          "name": "MY遊バス 桂浜券",
          "price": "1,500円",
          "text": "MY遊バスと、その日の路面電車（市内均一）に乗り放題。前もって買う。",
          "url": "https://www.attaka.or.jp/kanko/kotsu_mybus.php"
        },
        {
          "name": "高知城 天守・懐徳館",
          "price": "500円",
          "text": "18歳未満は無料。最終入館16:30。",
          "url": "https://kochipark.jp/kochijyo/"
        },
        {
          "name": "坂本龍馬記念館",
          "price": "500円",
          "text": "企画展のときは900円。高校生以下は無料。",
          "url": "https://ryoma-kinenkan.jp/visit/"
        },
        {
          "name": "桂浜水族館",
          "price": "1,200円",
          "text": "最終入館16:30。",
          "url": "https://katurahama-aq.jp/price.html"
        },
        {
          "name": "JR特急 高知→土佐久礼",
          "price": "2,440円",
          "text": "自由席。久礼のコースで。",
          "url": "https://transit.yahoo.co.jp/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（高知城・はりまや橋の橋・桂浜・五台山は、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "city": {
        "kicker": "高知に泊まって1日（9時すぎに出発）",
        "h1": "目の前で藁の炎があがる鰹のたたき。江戸の天守と、太平洋の浜。",
        "lead": "ひろめ市場では、藁がごうっと燃え上がり、鰹の表面だけを一気に焼きます。朝は路面電車で、天守と本丸御殿が江戸時代のまま残る高知城へ（日曜は城の前に日曜市が並びます）。午後はMY遊バスで、坂本龍馬の像が太平洋を見つめる桂浜と、夕方の町を見下ろす五台山へ。夜は明神丸の本店で、座ってゆっくり藁焼きのたたきを。高知駅〜はりまや橋のホテルを9時すぎに出て、22時ごろまで。",
        "who": [
          "交通系ICカード（Suica・ICOCAなど）は、高知のJRでは使えません。路面電車も公式の案内にあるのは現金と高知のカード「ですか」だけ。現金を用意",
          "桂浜へはMY遊バスの桂浜券（1,500円）。その日の路面電車（市内均一の区間）にも乗れます",
          "高知城は最終入館16:30。12月26日〜1月1日は休み",
          "日曜日は高知城の前の追手筋に日曜市（6:00ごろ〜14:00ごろ）",
          "明神丸 本店は17:00から。月曜は休み（2026年12月の公式のお知らせ）",
          "桂浜からの最後のMY遊バスは、平日17:00、土日祝17:45"
        ],
        "day": [
          {
            "time": "9:13",
            "area": "高知駅前",
            "title": "路面電車で高知城へ",
            "text": "はりまや橋で乗り換え、15分ほど。",
            "photo": [
              "start",
              0
            ],
            "note": "高知城前9:27"
          },
          {
            "time": "9:35",
            "area": "高知城",
            "title": "天守から町を見渡す",
            "text": "日曜は城の前に日曜市。（写真：Suicasmo / CC BY-SA 4.0）",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "11:10",
            "area": "ひろめ市場",
            "title": "お昼は藁焼きの鰹",
            "text": "空いたテーブルに座って、好きな店で。",
            "photo": [
              "hirome",
              0
            ]
          },
          {
            "time": "12:43",
            "area": "はりまや橋",
            "title": "MY遊バスで桂浜へ",
            "text": "デンテツターミナルビル前から。毎日同じ時刻。",
            "photo": [
              "harimaya",
              1
            ]
          },
          {
            "time": "13:27",
            "area": "桂浜",
            "title": "龍馬像と太平洋の浜",
            "text": "龍王岬の小さなお社まで歩いて。（写真：ノボホショコロトソ / CC BY 4.0）",
            "photo": [
              "katsura",
              1
            ]
          },
          {
            "time": "16:26",
            "area": "五台山",
            "title": "夕方の町を見下ろす",
            "text": "冬はバスを待つあいだに日が沈みます。（写真：663highland / CC BY-SA 4.0）",
            "photo": [
              "godai",
              0
            ]
          },
          {
            "time": "18:00",
            "area": "明神丸 本店",
            "title": "座って食べる藁焼きのたたき",
            "text": "月曜はひろめ市場の中の店へ。",
            "photo": [
              "myojin",
              0
            ],
            "note": "夜はひろめ市場や帯屋町で"
          }
        ]
      },
      "kure": {
        "kicker": "高知に泊まって1日（9:30ごろに出発）",
        "h1": "鰹の一本釣りの港町で、とれたての鰹のお昼。夕方は高知城、夜は藁焼き。",
        "lead": "特急で50分、鰹の一本釣りで知られる港町・久礼（くれ）へ。屋根のついた細い通りに魚屋さんが並ぶ大正町市場で、鰹のたたきとお刺身のお昼。14時すぎの特急で高知に戻り、閉まる前の高知城、夕方のひろめ市場、夜は明神丸の藁焼き。水曜は市場の店の多くが休みなので、ほかの日に。",
        "favName": "久礼の鰹のたたき",
        "favText": "久礼大正町市場の中で食べた、たたきとお刺身の定食（2025年9月）。",
        "favPhoto": [
          "kure",
          4
        ],
        "who": [
          "高知駅9:51発の特急あしずり1号（自由席）で土佐久礼10:39着。帰りは14:12発",
          "JRでは交通系ICカードが使えないので、駅で切符を買う（特急の自由席で片道2,440円）",
          "市場は水曜休みの店が多く、10時〜15時ごろの店が多い",
          "1月1〜3日と、海が荒れて漁に出られない日は市場が休み",
          "高知城の最終入館は16:30。高知駅前15:13発の路面電車で間に合います",
          "明神丸 本店は17:00から。月曜は休み（2026年12月の公式のお知らせ）"
        ],
        "day": [
          {
            "time": "9:51",
            "area": "高知駅",
            "title": "特急で久礼へ",
            "text": "自由席で50分ほど。",
            "photo": [
              "start",
              0
            ],
            "note": "土佐久礼10:39"
          },
          {
            "time": "10:45",
            "area": "久礼",
            "title": "大正町市場を歩く",
            "text": "とれたての鰹が並ぶ細い通り。",
            "photo": [
              "kure",
              0
            ]
          },
          {
            "time": "11:00",
            "area": "久礼",
            "title": "鰹のたたきとお刺身のお昼",
            "text": "食堂は予約なし。混む前に。",
            "photo": [
              "kure",
              3
            ]
          },
          {
            "time": "14:12",
            "area": "土佐久礼",
            "title": "町を歩いて駅へ、特急で高知へ",
            "text": "高知15:05着。",
            "photo": [
              "kurest",
              0
            ]
          },
          {
            "time": "15:40",
            "area": "高知城",
            "title": "閉まる前の天守へ",
            "text": "最終入館16:30。（写真：Saigen Jiro / CC0）",
            "photo": [
              "castle",
              1
            ]
          },
          {
            "time": "17:00",
            "area": "ひろめ市場",
            "title": "夕方のひろめ市場で一杯",
            "text": "藁焼きの店のまわりがにぎやかになる時間。",
            "photo": [
              "hirome",
              1
            ]
          },
          {
            "time": "18:00",
            "area": "明神丸 本店",
            "title": "座って食べる藁焼きのたたき",
            "text": "月曜はひろめ市場の中の店へ。",
            "photo": [
              "myojin",
              0
            ],
            "note": "夜は帯屋町やひろめ市場で"
          }
        ]
      }
    },
    "courseCity": "高知市内で1日\n高知城・桂浜",
    "courseKure": "久礼の市場で\nお昼"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "A day in Kochi MAP: castle, Hirome Market, Katsurahama",
    "titleMain": "A day in Kochi",
    "titleSub": "高知で1日",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Where trains or buses differ on weekdays and at weekends, both are given. The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of Kochi Castle, the Harimaya bridge, Katsurahama and Mt Godai are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Kochi city tourism association and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. The starting point (and, on the Kure course, the station home) is always included.",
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
    "swCourse": "Course",
    "courseAria": "Course",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, buses and entry",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Adult prices. Checked on 29 Nov 2026 on each official site, the Kochi tourism site, Tosaden and a route planner (timetables for 3, 5 and 6 Dec).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Pick a course",
          "text": "Use the buttons above the list to switch between “A day in town” and “Lunch at Kure market”. The timetable and numbering change."
        },
        {
          "title": "Swap places in and out",
          "text": "The places that fit the timetable are selected to start with. Tap “Want to go” to add or drop one."
        },
        {
          "title": "Read the note at the top",
          "text": "Tap a number and the things that stop you at the door come first: closing days, last entry, cash. Times and prices follow."
        },
        {
          "title": "Get directions in Google Maps",
          "text": "Each spot has an “Open in Google Maps” button for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Straw-seared bonito",
      "favText": "At Myojinmaru’s main shop. Try it with salt too (September 2025).",
      "favPhoto": [
        "myojin",
        0
      ],
      "dealsLead": "Streetcars are ¥230 a ride. For Katsurahama, the MY-YU Bus Katsurahama ticket (¥1,500) also covers the city-zone streetcars that day. Kochi Castle is ¥500.",
      "deals": [
        {
          "name": "Streetcar (city flat-fare zone)",
          "price": "¥230",
          "text": "Pay cash as you get off. Day pass ¥500.",
          "url": "https://www.tosaden.co.jp/train/oneday.php"
        },
        {
          "name": "MY-YU Bus Katsurahama ticket",
          "price": "¥1,500",
          "text": "Unlimited MY-YU Bus and city-zone streetcars that day. Buy before boarding.",
          "url": "https://www.attaka.or.jp/kanko/kotsu_mybus.php"
        },
        {
          "name": "Kochi Castle keep and palace",
          "price": "¥500",
          "text": "Free under 18. Last entry 16:30.",
          "url": "https://kochipark.jp/kochijyo/"
        },
        {
          "name": "Sakamoto Ryoma Memorial Museum",
          "price": "¥500",
          "text": "¥900 during special exhibitions; free for high-school age and under.",
          "url": "https://ryoma-kinenkan.jp/visit/"
        },
        {
          "name": "Katsurahama Aquarium",
          "price": "¥1,200",
          "text": "Last entry 16:30.",
          "url": "https://katurahama-aq.jp/price.html"
        },
        {
          "name": "JR limited express Kochi → Tosa-Kure",
          "price": "¥2,440",
          "text": "Non-reserved. For the Kure course.",
          "url": "https://transit.yahoo.co.jp/"
        }
      ],
      "footer1": "An original map made by Toshi (Kochi Castle, the Harimaya bridge, Katsurahama and Mt Godai are introduced with official information and photos from Wikimedia Commons)."
    },
    "introFor": {
      "city": {
        "kicker": "A day from a Kochi hotel (leave a little after 9)",
        "h1": "Bonito seared in a roar of burning straw, an Edo-period keep, and a Pacific beach.",
        "lead": "At Hirome Market the straw flares up with a roar and sears just the outside of the bonito. In the morning, take the streetcar to Kochi Castle, whose keep and palace survive from the Edo period (on Sundays the Sunday market lines the avenue below it). In the afternoon, the MY-YU Bus takes you to Katsurahama, where Sakamoto Ryoma’s statue gazes out over the Pacific, and to Mt Godai to look down on the town as evening comes. Dinner is straw-seared tataki at Myojinmaru’s main shop, sitting down and taking your time. Leave a hotel between Kochi Station and Harimaya-bashi a little after 9 and carry on until about 22:00.",
        "who": [
          "IC cards such as Suica and ICOCA don’t work on JR in Kochi, and the streetcar’s official guide lists only cash and Kochi’s own “Desuca” card. Carry cash",
          "For Katsurahama, buy the MY-YU Bus Katsurahama ticket (¥1,500). It also covers the city-zone streetcars that day",
          "Kochi Castle: last entry 16:30; closed 26 Dec–1 Jan",
          "On Sundays the Sunday market runs along Otesuji below the castle (about 6:00–14:00)",
          "Myojinmaru’s main shop opens at 17:00 and is closed on Mondays (official notice, Dec 2026)",
          "Last MY-YU Bus from Katsurahama: 17:00 on weekdays, 17:45 at weekends"
        ],
        "day": [
          {
            "time": "9:13",
            "area": "Kochi-eki-mae",
            "title": "Streetcar to the castle",
            "text": "Change at Harimaya-bashi; about 15 minutes.",
            "photo": [
              "start",
              0
            ],
            "note": "Kochijo-mae 9:27"
          },
          {
            "time": "9:35",
            "area": "Kochi Castle",
            "title": "The town from the keep",
            "text": "On Sundays the market is just below. (Photo: Suicasmo / CC BY-SA 4.0)",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "11:10",
            "area": "Hirome Market",
            "title": "Straw-seared bonito for lunch",
            "text": "Sit wherever there’s room; buy from any stall.",
            "photo": [
              "hirome",
              0
            ]
          },
          {
            "time": "12:43",
            "area": "Harimaya-bashi",
            "title": "MY-YU Bus to Katsurahama",
            "text": "From the Dentetsu Terminal Building. Same time every day.",
            "photo": [
              "harimaya",
              1
            ]
          },
          {
            "time": "13:27",
            "area": "Katsurahama",
            "title": "Ryoma’s statue and the Pacific",
            "text": "Walk out to the little shrine on Ryuo Point. (Photo: ノボホショコロトソ / CC BY 4.0)",
            "photo": [
              "katsura",
              1
            ]
          },
          {
            "time": "16:26",
            "area": "Mt Godai",
            "title": "The town at dusk",
            "text": "In winter the sun sets while you wait for the bus. (Photo: 663highland / CC BY-SA 4.0)",
            "photo": [
              "godai",
              0
            ]
          },
          {
            "time": "18:00",
            "area": "Myojinmaru",
            "title": "Straw-seared tataki, sitting down",
            "text": "On Mondays, go to its stall in Hirome Market.",
            "photo": [
              "myojin",
              0
            ],
            "note": "Then Hirome Market or Obiyamachi"
          }
        ]
      },
      "kure": {
        "kicker": "A day from a Kochi hotel (leave about 9:30)",
        "h1": "Lunch of fresh bonito in a pole-and-line fishing port, the castle late in the day, straw-seared bonito at night.",
        "lead": "Fifty minutes by limited express takes you to Kure, a port known for catching bonito one by one on poles and lines. In the Taisho-machi Market, fish shops line a narrow covered street; have seared bonito and sashimi for lunch. A limited express just after 14:00 brings you back to Kochi for the castle before it closes, Hirome Market in the early evening and straw-seared bonito at Myojinmaru. Many market shops close on Wednesdays, so pick another day.",
        "favName": "Seared bonito in Kure",
        "favText": "A seared bonito and sashimi set inside the Kure Taisho-machi Market (September 2025).",
        "favPhoto": [
          "kure",
          4
        ],
        "who": [
          "Take the 9:51 Ashizuri 1 limited express (non-reserved) from Kochi to Tosa-Kure (10:39). Back at 14:12",
          "IC cards don’t work on JR here: buy tickets at the station (¥2,440 one way with the non-reserved express supplement)",
          "Many market shops close on Wednesdays; most open about 10:00–15:00",
          "The market is closed 1–3 January and on days when rough seas keep the boats in",
          "Kochi Castle’s last entry is 16:30; the 15:13 streetcar from Kochi-eki-mae gets you there in time",
          "Myojinmaru’s main shop opens at 17:00 and is closed on Mondays (official notice, Dec 2026)"
        ],
        "day": [
          {
            "time": "9:51",
            "area": "Kochi Station",
            "title": "Limited express to Kure",
            "text": "About 50 minutes, non-reserved.",
            "photo": [
              "start",
              0
            ],
            "note": "Tosa-Kure 10:39"
          },
          {
            "time": "10:45",
            "area": "Kure",
            "title": "Walk the Taisho-machi Market",
            "text": "A narrow street of fresh bonito.",
            "photo": [
              "kure",
              0
            ]
          },
          {
            "time": "11:00",
            "area": "Kure",
            "title": "Seared bonito and sashimi for lunch",
            "text": "No bookings; go before the rush.",
            "photo": [
              "kure",
              3
            ]
          },
          {
            "time": "14:12",
            "area": "Tosa-Kure",
            "title": "Through town to the station, back to Kochi",
            "text": "Kochi 15:05.",
            "photo": [
              "kurest",
              0
            ]
          },
          {
            "time": "15:40",
            "area": "Kochi Castle",
            "title": "The keep before closing",
            "text": "Last entry 16:30. (Photo: Saigen Jiro / CC0)",
            "photo": [
              "castle",
              1
            ]
          },
          {
            "time": "17:00",
            "area": "Hirome Market",
            "title": "An early-evening drink at Hirome",
            "text": "When the straw-fire stalls get lively.",
            "photo": [
              "hirome",
              1
            ]
          },
          {
            "time": "18:00",
            "area": "Myojinmaru",
            "title": "Straw-seared tataki, sitting down",
            "text": "On Mondays, go to its stall in Hirome Market.",
            "photo": [
              "myojin",
              0
            ],
            "note": "Then Obiyamachi or Hirome Market"
          }
        ]
      }
    },
    "courseCity": "A day in town\ncastle & Katsurahama",
    "courseKure": "Lunch at\nKure market"
  }
};
