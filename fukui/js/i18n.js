/* Page texts in Japanese and English.
   Toshi 個人のマップ。福井（金沢から日帰り）。写真はオーナーの写真（2024〜2026年）と、東尋坊・雄島・旧森田銀行・養浩館庭園の昼は Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：late＝東尋坊と三国・あわら温泉（data/routes/fukui.json）、early＝丸岡城と永平寺・福井（fukui-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/fukui.json の sources）。直すときはこのファイルを直接直してよい */
window.FUKUI_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "福井 金沢から日帰り Fukui MAP",
    "titleMain": "福井",
    "titleSub": "Fukui, a day trip from Kanazawa",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。バスの時刻は平日と土日祝で違うところがあるので、両方書いてあります。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（東尋坊・雄島・旧森田銀行と養浩館庭園の昼の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや京福バス、各市の観光サイト、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。駅とバスのりば、帰りの電車は、どの組み合わせでも入ります。",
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
    "courseLate": "東尋坊・三国\nあわら温泉",
    "courseEarly": "丸岡城・永平寺\n福井",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・バス・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、各施設の公式サイト・京福バス・各市の観光サイトと乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "コースを選ぶ",
          "text": "一覧の上のボタンで「東尋坊・三国・あわら温泉」（海）と「丸岡城・永平寺・福井」（お城とお寺）を選べます。海と山の方向に分かれているので、1日にどちらか一つです。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。行かない場所は「行く」を押して外せます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの曜日、工事、最終のバスなど、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "footer1": "Toshiが作った、オリジナルマップです（東尋坊・雄島・旧森田銀行などは、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "金沢から日帰り（海のコース）",
        "h1": "岩の柱が海へ落ちる東尋坊。朱色の橋の神の島、北前船の港町、夕方は温泉。",
        "lead": "柱のような岩がびっしり並ぶ断崖が、日本海へ落ちていく東尋坊。写真で見るより、ずっと大きく迫力があります。その前に、224mの朱色の橋を渡る雄島へ。午後は北前船で栄えた三国の町で大正の洋風の銀行を見て、えちぜん鉄道であわら温泉へ。無料の足湯と総湯で、歩いた足を温めます。金沢から新幹線で26分の芦原温泉駅から、バスと電車で回ります。",
        "who": [
          "東尋坊の遊覧船は水曜休み、12月29日〜1月31日は運休。冬は欠航が多い",
          "旧森田銀行は月曜、三国湊町家館は水曜、セントピアあわらは第3火曜が休み",
          "京福バスもえちぜん鉄道も、交通系ICカードで乗れます",
          "セントピアあわらのタトゥーの決まりは公式に書かれていません（要確認）。足湯の芦湯は誰でも無料",
          "あわら湯のまち駅から芦原温泉駅への最終バスは18:53",
          "崖の上は雨や雪で滑ります。冬は海風が強いので、手袋と帽子を"
        ],
        "favName": "東尋坊の断崖",
        "favText": "柱状節理の岩の上を、そのまま歩けます。（写真：雷太 / CC BY 2.0）",
        "favPhoto": [
          "tojinbo",
          0
        ],
        "dealsLead": "金沢→芦原温泉は新幹線の自由席で2,860円。バスは芦原温泉駅→雄島710円、東尋坊→三国駅280円など（東尋坊2日フリーきっぷは1,500円）。東尋坊は無料、遊覧船2,000円、総湯は600円です。",
        "deals": [
          {
            "name": "北陸新幹線 金沢→芦原温泉",
            "price": "2,860円",
            "text": "自由席。26分。",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "京福バス 東尋坊2日フリーきっぷ",
            "price": "1,500円",
            "text": "東尋坊線が2日間乗り放題。1回ずつなら芦原温泉駅→雄島710円。",
            "url": "https://bus.keifuku.co.jp/rosen-deals-ticket/1189/"
          },
          {
            "name": "東尋坊観光遊覧船",
            "price": "2,000円",
            "text": "30分。水曜休み。12月29日〜1月31日は運休。",
            "url": "http://www.toujinbou-yuransen.jp/"
          },
          {
            "name": "えちぜん鉄道 三国→あわら湯のまち",
            "price": "300円",
            "text": "8分。30分おき。",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "総湯セントピアあわら",
            "price": "600円",
            "text": "足湯の芦湯は無料。",
            "url": "https://awara.info/cat_contents/awara-onsen-day-trip-bathing"
          }
        ],
        "day": [
          {
            "time": "9:05",
            "area": "金沢",
            "title": "新幹線で芦原温泉へ",
            "text": "つるぎの自由席で26分。",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "芦原温泉9:31"
          },
          {
            "time": "9:40",
            "area": "芦原温泉",
            "title": "東尋坊線のバスで雄島へ",
            "text": "平日も土日も9:40発。",
            "photo": [
              "awarast",
              0
            ],
            "note": "雄島10:12"
          },
          {
            "time": "10:12",
            "area": "雄島",
            "title": "朱色の橋を渡って神の島へ",
            "text": "島をひと回り約1km。（写真：Zairon / CC BY-SA 4.0）",
            "photo": [
              "oshima",
              0
            ]
          },
          {
            "time": "11:17",
            "area": "東尋坊",
            "title": "断崖の上を歩いて、お昼",
            "text": "遊覧船は30分、2,000円。（写真：雷太 / CC BY 2.0）",
            "photo": [
              "tojinbo",
              0
            ]
          },
          {
            "time": "13:25",
            "area": "三国",
            "title": "北前船の港町と大正の銀行",
            "text": "旧森田銀行は無料。（写真：Asturio Cantabrio / CC BY-SA 4.0）",
            "photo": [
              "mikuni",
              0
            ]
          },
          {
            "time": "15:20",
            "area": "あわら温泉",
            "title": "足湯と総湯",
            "text": "芦湯は無料、セントピアは600円。",
            "photo": [
              "awara",
              0
            ]
          },
          {
            "time": "17:53",
            "area": "あわら温泉",
            "title": "バスで芦原温泉駅へ",
            "text": "在来線18:24か新幹線19:09で金沢へ。",
            "photo": [
              "akaeri",
              0
            ],
            "note": "金沢19:34"
          }
        ]
      },
      "early": {
        "kicker": "金沢から日帰り（お城とお寺のコース）",
        "h1": "杉の森の禅寺へ。長い回廊の階段を、修行の場の空気の中で。",
        "lead": "杉の森の斜面に建物が並び、長い回廊の階段でつながる永平寺。観光地というより本物の修行の場で、空気がぴんと張りつめています。その前に、江戸時代より前の天守が残る丸岡城へ（いまは修理の工事中）。帰りは福井駅に出て、福井藩主の別邸だった養浩館庭園の座敷から池の庭を眺め、晩ごはんは福井名物のソースカツ丼。金沢から新幹線で26分の芦原温泉駅から、バスで回ります。越前大仏と恐竜博物館（勝山市）は、別の日に。",
        "who": [
          "丸岡城の天守は保存修理の工事中。2026年12月1日〜11日、2027年1月18日〜2月5日は中に入れません（坂井市の予定）",
          "永平寺は16:00までに入ります。建物の中は階段が多い",
          "京福バスと永平寺ライナーは、交通系ICカードで乗れます",
          "ヨーロッパ軒 総本店は月・火曜休み。その日は駅前の店で",
          "養浩館庭園は11月6日〜2月末は17:00まで（入園16:30まで）",
          "越前大仏と恐竜博物館（勝山市）はこの日には入りません。恐竜博物館は日時指定の事前購入が原則"
        ],
        "favName": "永平寺の回廊",
        "favText": "斜面の建物どうしを、長い階段の回廊がつないでいます（2025年6月）。",
        "favPhoto": [
          "eiheiji",
          1
        ],
        "dealsLead": "金沢→芦原温泉は新幹線の自由席で2,860円。バスは芦原温泉駅→丸岡城570円、丸岡城→永平寺800円、永平寺ライナーで福井駅へ1,000円。丸岡城450円、永平寺700円、養浩館庭園220円。福井→金沢は自由席3,210円です。",
        "deals": [
          {
            "name": "北陸新幹線 金沢→芦原温泉",
            "price": "2,860円",
            "text": "自由席。26分。",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "京福バス 芦原温泉駅→丸岡城→永平寺",
            "price": "1,370円",
            "text": "570円＋800円。交通系ICカード可。",
            "url": "https://bus.keifuku.co.jp/rosen-list/rosen-time/87/"
          },
          {
            "name": "特急永平寺ライナー 永平寺→福井駅",
            "price": "1,000円",
            "text": "約29分。2026年10月からの運賃。",
            "url": "https://bus.keifuku.co.jp/rosen-season/eiheiji-liner/"
          },
          {
            "name": "丸岡城",
            "price": "450円",
            "text": "工事で天守に入れない日あり。",
            "url": "https://maruoka-castle.jp/information/"
          },
          {
            "name": "大本山永平寺",
            "price": "700円",
            "text": "小中学生300円。",
            "url": "https://daihonzan-eiheiji.com/sanpai.html"
          },
          {
            "name": "養浩館庭園",
            "price": "220円",
            "text": "12月28日〜1月4日休み。",
            "url": "https://www.city.fukui.lg.jp/kankou/bunka/sisetu/yokokangarden.html"
          }
        ],
        "day": [
          {
            "time": "9:05",
            "area": "金沢",
            "title": "新幹線で芦原温泉へ",
            "text": "つるぎの自由席で26分。",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "芦原温泉9:31"
          },
          {
            "time": "9:45",
            "area": "芦原温泉",
            "title": "永平寺行きのバスで丸岡城へ",
            "text": "毎日同じ時刻。570円。",
            "photo": [
              "awarast",
              0
            ],
            "note": "丸岡城10:03"
          },
          {
            "time": "10:03",
            "area": "丸岡",
            "title": "石垣の上の小さな天守",
            "text": "いまは修理の工事中（写真は工事前の2025年6月）。",
            "photo": [
              "maruoka",
              0
            ]
          },
          {
            "time": "11:24",
            "area": "永平寺",
            "title": "永平寺へ（お昼は門前で）",
            "text": "16:00までに入ります。700円。",
            "photo": [
              "eiheiji",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "永平寺",
            "title": "永平寺ライナーで福井駅へ",
            "text": "29分、1,000円。",
            "photo": [
              "eiheiji",
              2
            ],
            "note": "福井14:59"
          },
          {
            "time": "15:15",
            "area": "福井",
            "title": "大名の庭を座敷から",
            "text": "養浩館庭園、220円。（写真：Japanexperterna.se / CC BY-SA 3.0）",
            "photo": [
              "yokokan",
              0
            ]
          },
          {
            "time": "17:00",
            "area": "福井",
            "title": "ソースカツ丼と恐竜の広場",
            "text": "19:00のつるぎで金沢へ。",
            "photo": [
              "fukui",
              0
            ],
            "note": "金沢19:36"
          }
        ]
      }
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Fukui MAP: a day trip from Kanazawa",
    "titleMain": "Fukui",
    "titleSub": "福井 金沢から日帰り",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Bus times differ on some weekdays and weekends, so both are given. The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of Tojinbo, Oshima, the Morita Bank and Yokokan Garden by day are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites, Keifuku Bus, city tourism sites and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. The stations, bus stops and the train home are always included.",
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
    "courseLate": "Tojinbo, Mikuni\nAwara Onsen",
    "courseEarly": "Maruoka, Eiheiji\nFukui",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, buses and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 30, 2026 with official websites, Keifuku Bus, city tourism sites and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a course",
          "text": "Use the buttons above the list: Tojinbo, Mikuni and Awara Onsen (the coast) or Maruoka, Eiheiji and Fukui (castle and temple). They go in different directions, so pick one per day."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. Tap “Going” to drop any you’d rather skip."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you (closing days, repair works, last buses) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "footer1": "An original map by Toshi (Tojinbo, Oshima, the Morita Bank and some other places are covered from official websites and other sources, with photos from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "Day trip from Kanazawa (the coast)",
        "h1": "Columns of rock plunging into the sea, a red bridge to a sacred island, an old port, and hot springs at dusk.",
        "lead": "At Tojinbo, cliffs of tightly packed rock columns drop straight into the Sea of Japan, far bigger and more powerful than they look in photos. First, cross the 224 m vermilion bridge to Oshima island. In the afternoon, see a Taisho-era Western-style bank in the old Kitamaebune port of Mikuni, then take the Echizen Railway to Awara Onsen to warm tired feet in the free foot bath and the public bath. Buses and trains from Awara-Onsen Station, 26 minutes from Kanazawa by Shinkansen.",
        "who": [
          "Tojinbo boats close on Wednesdays and don’t run 29 December–31 January; winter sailings are often cancelled",
          "The Morita Bank closes on Mondays, the Machiya-kan on Wednesdays and Saint-Pia Awara on the 3rd Tuesday",
          "IC cards work on Keifuku buses and the Echizen Railway",
          "Saint-Pia Awara’s tattoo policy isn’t stated officially (please check). The Ashiyu foot bath is free for everyone",
          "The last bus from Awara-Yunomachi to Awara-Onsen Station is at 18:53",
          "The clifftops are slippery in rain and snow; winter sea winds are cold, so bring gloves and a hat"
        ],
        "favName": "The Tojinbo cliffs",
        "favText": "You can walk right on top of the basalt columns. (Photo: 雷太 / CC BY 2.0)",
        "favPhoto": [
          "tojinbo",
          0
        ],
        "dealsLead": "Kanazawa → Awara-Onsen is ¥2,860 by Shinkansen (non-reserved). Buses: Awara-Onsen → Oshima ¥710, Tojinbo → Mikuni ¥280 and so on (Tojinbo 2-Day Pass ¥1,500). Tojinbo is free, the boat ¥2,000 and the public bath ¥600.",
        "deals": [
          {
            "name": "Hokuriku Shinkansen Kanazawa → Awara-Onsen",
            "price": "¥2,860",
            "text": "Non-reserved, 26 min.",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "Keifuku Bus Tojinbo 2-Day Pass",
            "price": "¥1,500",
            "text": "Unlimited Tojinbo Line rides for 2 days. Single fare Awara-Onsen → Oshima ¥710.",
            "url": "https://bus.keifuku.co.jp/rosen-deals-ticket/1189/"
          },
          {
            "name": "Tojinbo sightseeing boat",
            "price": "¥2,000",
            "text": "30 min. Closed Wednesdays; none 29 Dec–31 Jan.",
            "url": "http://www.toujinbou-yuransen.jp/"
          },
          {
            "name": "Echizen Railway Mikuni → Awara-Yunomachi",
            "price": "¥300",
            "text": "8 min, every 30 min.",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "Saint-Pia Awara public bath",
            "price": "¥600",
            "text": "The Ashiyu foot bath is free.",
            "url": "https://awara.info/cat_contents/awara-onsen-day-trip-bathing"
          }
        ],
        "day": [
          {
            "time": "9:05",
            "area": "Kanazawa",
            "title": "Shinkansen to Awara-Onsen",
            "text": "26 minutes, non-reserved on the Tsurugi.",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "Awara-Onsen 9:31"
          },
          {
            "time": "9:40",
            "area": "Awara-Onsen",
            "title": "Tojinbo Line bus to Oshima",
            "text": "9:40 every day.",
            "photo": [
              "awarast",
              0
            ],
            "note": "Oshima 10:12"
          },
          {
            "time": "10:12",
            "area": "Oshima",
            "title": "Across the red bridge",
            "text": "A 1 km path loops the island. (Photo: Zairon / CC BY-SA 4.0)",
            "photo": [
              "oshima",
              0
            ]
          },
          {
            "time": "11:17",
            "area": "Tojinbo",
            "title": "The clifftops, then lunch",
            "text": "The boat: 30 min, ¥2,000. (Photo: 雷太 / CC BY 2.0)",
            "photo": [
              "tojinbo",
              0
            ]
          },
          {
            "time": "13:25",
            "area": "Mikuni",
            "title": "An old port and a Taisho bank",
            "text": "The Morita Bank is free. (Photo: Asturio Cantabrio / CC BY-SA 4.0)",
            "photo": [
              "mikuni",
              0
            ]
          },
          {
            "time": "15:20",
            "area": "Awara Onsen",
            "title": "Foot bath and public bath",
            "text": "Ashiyu is free; Saint-Pia ¥600.",
            "photo": [
              "awara",
              0
            ]
          },
          {
            "time": "17:53",
            "area": "Awara Onsen",
            "title": "Bus to Awara-Onsen Station",
            "text": "Then the 18:24 local or 19:09 Shinkansen.",
            "photo": [
              "akaeri",
              0
            ],
            "note": "Kanazawa 19:34"
          }
        ]
      },
      "early": {
        "kicker": "Day trip from Kanazawa (castle and temple)",
        "h1": "Into a Zen temple in the cedar forest, up long stepped corridors where monks still train.",
        "lead": "Eiheiji’s halls climb a slope in a cedar forest, joined by long stepped corridors. It’s less a sight than a working monastery, and the air feels taut and disciplined. On the way, Maruoka Castle, one of the few keeps that survive from before the Edo period (now under repair). Then out to Fukui Station: sit in the tatami rooms of Yokokan, the old villa of the Fukui lords, looking over its pond garden, and eat Fukui’s sauce katsu-don. Buses from Awara-Onsen Station, 26 minutes from Kanazawa by Shinkansen. Save Echizen Daibutsu and the Dinosaur Museum (Katsuyama) for another day.",
        "who": [
          "Maruoka’s keep is under repair; closed 1–11 December 2026 and 18 January–5 February 2027 (Sakai City schedule)",
          "Enter Eiheiji by 16:00. There are many stairs inside",
          "IC cards work on Keifuku buses and the Eiheiji Liner",
          "Europe-ken’s main shop closes Mondays and Tuesdays; eat by the station on those days",
          "Yokokan Garden closes at 17:00 from 6 November to February (last entry 16:30)",
          "Echizen Daibutsu and the Dinosaur Museum don’t fit this day; Dinosaur Museum tickets are bought in advance for a set time"
        ],
        "favName": "The corridors of Eiheiji",
        "favText": "Long stepped corridors join the halls up the slope (June 2025).",
        "favPhoto": [
          "eiheiji",
          1
        ],
        "dealsLead": "Kanazawa → Awara-Onsen is ¥2,860 by Shinkansen (non-reserved). Buses: Awara-Onsen → Maruoka ¥570, Maruoka → Eiheiji ¥800, the Eiheiji Liner to Fukui ¥1,000. Maruoka Castle ¥450, Eiheiji ¥700, Yokokan ¥220. Fukui → Kanazawa ¥3,210 non-reserved.",
        "deals": [
          {
            "name": "Hokuriku Shinkansen Kanazawa → Awara-Onsen",
            "price": "¥2,860",
            "text": "Non-reserved, 26 min.",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "Keifuku Bus Awara-Onsen → Maruoka → Eiheiji",
            "price": "¥1,370",
            "text": "¥570 + ¥800. IC cards OK.",
            "url": "https://bus.keifuku.co.jp/rosen-list/rosen-time/87/"
          },
          {
            "name": "Eiheiji Liner to Fukui Station",
            "price": "¥1,000",
            "text": "About 29 min. Fare from October 2026.",
            "url": "https://bus.keifuku.co.jp/rosen-season/eiheiji-liner/"
          },
          {
            "name": "Maruoka Castle",
            "price": "¥450",
            "text": "The keep is closed on some days during repairs.",
            "url": "https://maruoka-castle.jp/information/"
          },
          {
            "name": "Daihonzan Eiheiji",
            "price": "¥700",
            "text": "Children ¥300.",
            "url": "https://daihonzan-eiheiji.com/sanpai.html"
          },
          {
            "name": "Yokokan Garden",
            "price": "¥220",
            "text": "Closed 28 Dec–4 Jan.",
            "url": "https://www.city.fukui.lg.jp/kankou/bunka/sisetu/yokokangarden.html"
          }
        ],
        "day": [
          {
            "time": "9:05",
            "area": "Kanazawa",
            "title": "Shinkansen to Awara-Onsen",
            "text": "26 minutes, non-reserved on the Tsurugi.",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "Awara-Onsen 9:31"
          },
          {
            "time": "9:45",
            "area": "Awara-Onsen",
            "title": "Bus for Eiheiji to Maruoka",
            "text": "Same time every day. ¥570.",
            "photo": [
              "awarast",
              0
            ],
            "note": "Maruoka-jo 10:03"
          },
          {
            "time": "10:03",
            "area": "Maruoka",
            "title": "A small keep on stone walls",
            "text": "Now under repair (photo from June 2025, before the works).",
            "photo": [
              "maruoka",
              0
            ]
          },
          {
            "time": "11:24",
            "area": "Eiheiji",
            "title": "Eiheiji (lunch by the gate)",
            "text": "Enter by 16:00. ¥700.",
            "photo": [
              "eiheiji",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "Eiheiji",
            "title": "Eiheiji Liner to Fukui Station",
            "text": "29 min, ¥1,000.",
            "photo": [
              "eiheiji",
              2
            ],
            "note": "Fukui 14:59"
          },
          {
            "time": "15:15",
            "area": "Fukui",
            "title": "A lord’s garden from the tatami",
            "text": "Yokokan Garden, ¥220. (Photo: Japanexperterna.se / CC BY-SA 3.0)",
            "photo": [
              "yokokan",
              0
            ]
          },
          {
            "time": "17:00",
            "area": "Fukui",
            "title": "Sauce katsu-don and the dinosaurs",
            "text": "The 19:00 Tsurugi to Kanazawa.",
            "photo": [
              "fukui",
              0
            ],
            "note": "Kanazawa 19:36"
          }
        ]
      }
    }
  }
};
