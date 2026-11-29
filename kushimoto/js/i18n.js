/* Page texts in Japanese and English.
   Toshi 個人のマップ。串本・潮岬の1日（白浜か紀伊勝浦に泊まって、電車とバスで）。写真はオーナーの写真（潮岬・串本駅 2023年1月、紀伊勝浦駅 2024〜2025年、白浜駅 2024年9月）と、橋杭岩・紀伊大島・潮岬の昼の写真は Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：late＝白浜から（data/routes/kushimoto.json）、early＝紀伊勝浦から（kushimoto-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/kushimoto.json の sources）。直すときはこのファイルを直接直してよい */
window.KUSHIMOTO_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "串本・潮岬の1日 白浜か紀伊勝浦から Kushimoto MAP",
    "titleMain": "串本・潮岬の1日",
    "titleSub": "A day in Kushimoto, from Shirahama or Kii-Katsuura",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。JRと町のバスの時刻は、平日と土日で同じです（2026年12月のダイヤ）。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（橋杭岩・紀伊大島と潮岬の昼の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや南紀串本観光協会、串本町のバスの時刻表、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。出発の駅、串本駅、帰りの電車は、どの組み合わせでも入ります。",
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
    "courseLate": "白浜から",
    "courseEarly": "紀伊勝浦から",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・バス・食事",
      "dealsMore": "公式サイト・時刻表で見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、乗換案内（12月3日・5日のダイヤ）・串本町の公式の時刻表・各施設の公式サイトと南紀串本観光協会の案内で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "出発する町を選ぶ",
          "text": "一覧の上のボタンで「白浜から」と「紀伊勝浦から」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。「白浜から」で紀伊大島に行くなら「行きたい」を押して、橋杭岩を外してください。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの曜日・最終のバス・料金が分からないものなど、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "潮岬の夕日と朝日",
      "favText": "本州のいちばん南の岬。冬は16時50分ごろ、海に日が沈みます（写真は1月1日の朝日）。",
      "favPhoto": [
        "misaki",
        2
      ],
      "dealsLead": "町のバスはどこまで乗っても1回200円。潮岬・紀伊大島へは1〜2時間に1本なので、帰りのバスの時刻を先に決めて回ります。お昼は名物のかつお茶漬けを。",
      "deals": [
        {
          "name": "JR 白浜→串本（特急くろしお）",
          "price": "2,520円",
          "text": "運賃990円＋特急料金（乗換案内、平日。土曜は2,720円）。普通なら990円。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "JR 紀伊勝浦→串本（特急くろしお）",
          "price": "1,600円",
          "text": "運賃510円＋特急料金（乗換案内、平日。土曜は1,800円）。普通なら510円。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "串本町コミュニティバス",
          "price": "200円",
          "text": "1回の運賃。潮岬・紀伊大島・橋杭岩へ。毎日同じ時刻。",
          "url": "https://www.town.kushimoto.wakayama.jp/kurashi/community-bus/index.html"
        },
        {
          "name": "レンタサイクル（串本駅）",
          "price": "1,500円",
          "text": "3時間まで。1日2,000円。潮岬観光タワーで返せる。",
          "url": "https://kankou-kushimoto.jp/access/cycle/"
        },
        {
          "name": "潮岬観光タワーのレストラン",
          "price": "1,900円",
          "text": "近大マグロ丼。しらす丼1,300円。11:00〜15:30、年中無休。",
          "url": "https://kumanokanko.nankai-nanki.jp/shionomisaki/"
        },
        {
          "name": "トルコ記念館",
          "price": "500円",
          "text": "大人。9:00〜17:00。休館日は要確認。",
          "url": "https://www.pref.wakayama.lg.jp/prefg/000200/nagomi/w58/23_t/index.html"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（橋杭岩と紀伊大島は、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "白浜から（白浜温泉に泊まって）",
        "h1": "海に一列に並ぶ岩の前でお昼、本州最南端の岬で夕日を。",
        "lead": "串本は本州のいちばん南の町。海に向かって大きな岩の柱が並ぶ橋杭岩の前で、名物のかつお茶漬けを食べ、午後は潮岬へ。白い灯台に登り、海を見下ろす広い芝生を歩いて、太平洋に沈む夕日を見ます。晩ごはんは駅前でもう一度かつおを。白浜を10時すぎの特急で出て、19時半ごろ白浜に戻ります。",
        "who": [
          "白浜10:12の特急くろしお1号で串本11:06着。帰りは18:38の特急で白浜19:30着",
          "町のバスは1回200円、1〜2時間に1本。小銭を用意",
          "水曜は萬口・空海・橋杭観光センターが休み。お昼は潮岬観光タワーのレストランで",
          "潮岬灯台の参観は16:00まで（5〜9月は16:30）。灯台とタワーの料金は要確認",
          "白浜駅から白浜温泉への最後のバスは21:13",
          "紀伊大島に行くなら、橋杭岩のかわりに（11:26のバス）"
        ],
        "day": [
          {
            "time": "10:12",
            "area": "白浜",
            "title": "特急くろしおで串本へ",
            "text": "進行方向の右側が海。",
            "photo": [
              "shirahama",
              0
            ],
            "note": "串本11:06"
          },
          {
            "time": "11:35",
            "area": "串本",
            "title": "橋杭岩の前でお昼",
            "text": "駅から歩いて25分。（写真：663highland / CC BY-SA 4.0）",
            "photo": [
              "hashikui",
              2
            ]
          },
          {
            "time": "14:41",
            "area": "潮岬",
            "title": "灯台と望楼の芝",
            "text": "串本駅14:26のバスで。（写真：BUNBUN / CC BY-SA 2.1 JP）",
            "photo": [
              "misaki",
              5
            ]
          },
          {
            "time": "16:30",
            "area": "潮岬",
            "title": "本州最南端の碑で日の入りを待つ",
            "text": "12月の日の入りは16時50分ごろ。17:28のバスで駅へ。",
            "photo": [
              "misaki",
              0
            ]
          },
          {
            "time": "17:50",
            "area": "串本",
            "title": "萬口でかつお茶漬け",
            "text": "駅のすぐ前。水曜休み。",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "18:38",
            "area": "串本",
            "title": "特急で白浜へ",
            "text": "白浜駅19:35のバスで温泉街へ。",
            "photo": [
              "shirahama",
              3
            ],
            "note": "白浜19:30"
          }
        ]
      },
      "early": {
        "kicker": "紀伊勝浦から（勝浦に泊まって）",
        "h1": "朝の光の中の岩の列、本州最南端の岬、トルコと串本をつなぐ島。",
        "lead": "朝の特急で串本へ。海に一列に並ぶ橋杭岩を朝の光の中で見てから、バスで潮岬へ。白い灯台と、海を見下ろす広い芝生。お昼は駅前で名物のかつお茶漬け。午後は橋を渡って紀伊大島へ。1890年にトルコの軍艦が沈み、島の人たちが乗組員を助けた岬に、トルコ記念館と白い石造りの灯台があります。夕方の電車で勝浦へ戻ります。",
        "who": [
          "紀伊勝浦8:49の特急くろしお16号で串本9:22着。帰りは18:17の普通で勝浦18:57着",
          "町のバスは1回200円、1〜2時間に1本。小銭を用意",
          "水曜は萬口が休み。お昼は潮岬観光タワーのレストランで（11:00から）",
          "大島から戻る最後のバスは16:56（その次は19:04）",
          "潮岬灯台の参観は16:00まで（5〜9月は16:30）。灯台とタワーの料金は要確認",
          "トルコ記念館の休館日は資料で違うので要確認"
        ],
        "day": [
          {
            "time": "8:49",
            "area": "紀伊勝浦",
            "title": "朝の特急で串本へ",
            "text": "進行方向の左側が海。",
            "photo": [
              "katsuura",
              0
            ],
            "note": "串本9:22"
          },
          {
            "time": "9:50",
            "area": "串本",
            "title": "朝の橋杭岩",
            "text": "駅から歩いて25分。（写真：photonakazy / CC BY 4.0）",
            "photo": [
              "hashikui",
              0
            ]
          },
          {
            "time": "11:10",
            "area": "潮岬",
            "title": "本州最南端の岬",
            "text": "串本駅10:51のバスで。",
            "photo": [
              "misaki",
              0
            ]
          },
          {
            "time": "12:40",
            "area": "串本",
            "title": "萬口でかつお茶漬け",
            "text": "駅のすぐ前。水曜休み。",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "14:28",
            "area": "紀伊大島",
            "title": "トルコ記念館と樫野埼灯台",
            "text": "13:44のバスで。帰りは16:56。（写真：ほっきー / CC BY-SA 4.0）",
            "photo": [
              "oshima",
              0
            ]
          },
          {
            "time": "18:17",
            "area": "串本",
            "title": "普通列車で勝浦へ",
            "text": "晩ごはんは勝浦の港町で。",
            "photo": [
              "katsuura",
              2
            ],
            "note": "勝浦18:57"
          }
        ]
      }
    },
    "tattoo": "タトゥー",
    "pay": "支払い",
    "food": "食事"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "A day in Kushimoto MAP: from Shirahama or Kii-Katsuura",
    "titleMain": "A day in Kushimoto",
    "titleSub": "串本・潮岬の1日 白浜か紀伊勝浦から",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. JR and town-bus times are the same on weekdays and at weekends (December 2026 timetables). The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of Hashikui-iwa, Kii-Oshima and Shionomisaki by day are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Nanki-Kushimoto Tourism Association, Kushimoto town bus timetables and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Your starting station, Kushimoto Station and the train back are always included.",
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
    "courseLate": "From Shirahama",
    "courseEarly": "From Kii-Katsuura",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, buses and food",
      "dealsMore": "See official sites and timetables",
      "dealsNote": "Per adult. Checked on Nov 30, 2026 with a route planner (3 and 5 December timetables), Kushimoto town’s official bus timetables, the official sites and the Nanki-Kushimoto Tourism Association.",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose where you start",
          "text": "Use the buttons above the list: “From Shirahama” or “From Kii-Katsuura”. The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. To visit Kii-Oshima from Shirahama, tap “Want to go” and drop Hashikui-iwa."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you (closing days, last buses, fees we couldn’t confirm) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Sunset and sunrise at Shionomisaki",
      "favText": "The southern tip of Honshu. In winter the sun sets into the sea around 16:50 (photo: sunrise on 1 January).",
      "favPhoto": [
        "misaki",
        2
      ],
      "dealsLead": "The town buses cost ¥200 a ride, however far you go. Buses to Shionomisaki and Kii-Oshima run every 1–2 hours, so plan around the bus back. For lunch, try the local katsuo-chazuke.",
      "deals": [
        {
          "name": "JR Shirahama → Kushimoto (Kuroshio express)",
          "price": "¥2,520",
          "text": "¥990 fare plus express charge (route planner, weekdays; ¥2,720 on Saturdays). Local trains ¥990.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "JR Kii-Katsuura → Kushimoto (Kuroshio express)",
          "price": "¥1,600",
          "text": "¥510 fare plus express charge (route planner, weekdays; ¥1,800 on Saturdays). Local trains ¥510.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Kushimoto community bus",
          "price": "¥200",
          "text": "Per ride. To Shionomisaki, Kii-Oshima and Hashikui-iwa. Same times every day.",
          "url": "https://www.town.kushimoto.wakayama.jp/kurashi/community-bus/index.html"
        },
        {
          "name": "Bike hire (Kushimoto Station)",
          "price": "¥1,500",
          "text": "Up to 3 hours; ¥2,000 for the day. Can be returned at the Shionomisaki tower.",
          "url": "https://kankou-kushimoto.jp/access/cycle/"
        },
        {
          "name": "Shionomisaki Tower restaurant",
          "price": "¥1,900",
          "text": "Kindai tuna bowl; whitebait bowl ¥1,300. 11:00–15:30, open every day.",
          "url": "https://kumanokanko.nankai-nanki.jp/shionomisaki/"
        },
        {
          "name": "Turkish Memorial and Museum",
          "price": "¥500",
          "text": "Adult. 9:00–17:00. Closing days: please check.",
          "url": "https://www.pref.wakayama.lg.jp/prefg/000200/nagomi/w58/23_t/index.html"
        }
      ],
      "footer1": "An original map by Toshi (Hashikui-iwa and Kii-Oshima are covered from official websites and other sources, with photos from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "From Shirahama (staying at Shirahama Onsen)",
        "h1": "Lunch facing a line of rocks in the sea, then sunset at the southern tip of Honshu.",
        "lead": "Kushimoto is the southernmost town on Honshu. Eat the local katsuo-chazuke in front of Hashikui-iwa, a line of rock pillars marching out to sea, then head to Shionomisaki in the afternoon: climb the white lighthouse, walk the wide lawn above the sea and watch the sun go down into the Pacific. Have bonito once more by the station for dinner. Leave Shirahama on the express just after 10:00 and be back around 19:30.",
        "who": [
          "The 10:12 Kuroshio 1 from Shirahama reaches Kushimoto at 11:06; the 18:38 express gets you back at 19:30",
          "Town buses are ¥200 a ride and run every 1–2 hours. Carry coins",
          "On Wednesdays Manko, Kukai and the Hashikui-iwa visitor centre are closed; eat at the Shionomisaki tower restaurant",
          "Lighthouse visits until 16:00 (16:30 May–Sep). Lighthouse and tower fees: please check",
          "The last bus from Shirahama Station to the onsen town leaves at 21:13",
          "To visit Kii-Oshima, drop Hashikui-iwa (11:26 bus)"
        ],
        "day": [
          {
            "time": "10:12",
            "area": "Shirahama",
            "title": "The Kuroshio express to Kushimoto",
            "text": "Sea on the right.",
            "photo": [
              "shirahama",
              0
            ],
            "note": "Kushimoto 11:06"
          },
          {
            "time": "11:35",
            "area": "Kushimoto",
            "title": "Lunch facing Hashikui-iwa",
            "text": "25 minutes’ walk from the station. (Photo: 663highland / CC BY-SA 4.0)",
            "photo": [
              "hashikui",
              2
            ]
          },
          {
            "time": "14:41",
            "area": "Shionomisaki",
            "title": "The lighthouse and the lawn",
            "text": "The 14:26 bus from the station. (Photo: BUNBUN / CC BY-SA 2.1 JP)",
            "photo": [
              "misaki",
              5
            ]
          },
          {
            "time": "16:30",
            "area": "Shionomisaki",
            "title": "Waiting for sunset at the southern-tip monument",
            "text": "Sunset around 16:50 in December. Back on the 17:28 bus.",
            "photo": [
              "misaki",
              0
            ]
          },
          {
            "time": "17:50",
            "area": "Kushimoto",
            "title": "Katsuo-chazuke at Manko",
            "text": "Right by the station. Closed Wednesdays.",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "18:38",
            "area": "Kushimoto",
            "title": "Express back to Shirahama",
            "text": "The 19:35 bus from the station to the onsen town.",
            "photo": [
              "shirahama",
              3
            ],
            "note": "Shirahama 19:30"
          }
        ]
      },
      "early": {
        "kicker": "From Kii-Katsuura (staying in Katsuura)",
        "h1": "Rocks in the morning light, Honshu’s southern tip, and an island that links Kushimoto with Turkey.",
        "lead": "Take a morning express to Kushimoto. See the line of Hashikui-iwa rocks in the morning light, then ride the bus to Shionomisaki: a white lighthouse and a wide lawn above the sea. Lunch by the station on the local katsuo-chazuke. In the afternoon, cross the bridge to Kii-Oshima, where an Ottoman frigate sank in 1890 and the islanders rescued its crew; a Turkish memorial museum and a white stone lighthouse stand on the cape. An evening train takes you back to Katsuura.",
        "who": [
          "The 8:49 Kuroshio 16 from Kii-Katsuura reaches Kushimoto at 9:22; the 18:17 local gets you back at 18:57",
          "Town buses are ¥200 a ride and run every 1–2 hours. Carry coins",
          "Manko is closed on Wednesdays; eat at the Shionomisaki tower restaurant instead (from 11:00)",
          "The last useful bus back from the island is 16:56 (the next is 19:04)",
          "Lighthouse visits until 16:00 (16:30 May–Sep). Lighthouse and tower fees: please check",
          "Sources disagree on the Turkish Memorial’s closing days: please check"
        ],
        "day": [
          {
            "time": "8:49",
            "area": "Kii-Katsuura",
            "title": "A morning express to Kushimoto",
            "text": "Sea on the left.",
            "photo": [
              "katsuura",
              0
            ],
            "note": "Kushimoto 9:22"
          },
          {
            "time": "9:50",
            "area": "Kushimoto",
            "title": "Hashikui-iwa in the morning",
            "text": "25 minutes’ walk from the station. (Photo: photonakazy / CC BY 4.0)",
            "photo": [
              "hashikui",
              0
            ]
          },
          {
            "time": "11:10",
            "area": "Shionomisaki",
            "title": "The southern tip of Honshu",
            "text": "The 10:51 bus from the station.",
            "photo": [
              "misaki",
              0
            ]
          },
          {
            "time": "12:40",
            "area": "Kushimoto",
            "title": "Katsuo-chazuke at Manko",
            "text": "Right by the station. Closed Wednesdays.",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "14:28",
            "area": "Kii-Oshima",
            "title": "Turkish Memorial and Kashinozaki lighthouse",
            "text": "The 13:44 bus; back on the 16:56. (Photo: ほっきー / CC BY-SA 4.0)",
            "photo": [
              "oshima",
              0
            ]
          },
          {
            "time": "18:17",
            "area": "Kushimoto",
            "title": "Local train back to Katsuura",
            "text": "Dinner in the port town.",
            "photo": [
              "katsuura",
              2
            ],
            "note": "Katsuura 18:57"
          }
        ]
      }
    },
    "tattoo": "Tattoos",
    "pay": "Payment",
    "food": "Food"
  }
};
