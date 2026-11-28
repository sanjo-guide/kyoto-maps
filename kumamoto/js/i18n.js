/* Page texts in Japanese and English.
   Toshi 個人のマップ。熊本（福岡から日帰り。起点は博多駅〜天神のホテル。コースは1つ）：
   博多9:06→1 博多駅・2 熊本駅と市電・3 熊本城・4 城彩苑（お昼）・5 水前寺成趣園・6 上通・下通と市役所14階・7 熊本ラーメン・8 熊本駅→博多。
   写真はオーナーの写真（2025年3月）と、上通・下通と城彩苑の1枚が Wikimedia Commons。写真は [スポットの番号, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/kumamoto.json の sources。データは scripts/build_kumamoto_data.py）。
   このファイルは直接直してよい。直したら scripts/sync_kumamoto.py の EXTRA の js/i18n.js を上げてから sync を実行する */
window.KUMAMOTO_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "熊本 福岡から日帰り Kumamoto MAP",
    "titleMain": "熊本",
    "titleSub": "Kumamoto, a day trip from Fukuoka",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。新幹線と市電の時刻は平日も土曜もほぼ同じです。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "文章：Toshi<br>写真：Toshi（2025年3月）。上通・下通と城彩苑の一部は Wikimedia Commons（撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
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
    "pickNote": "行かない場所は「行く」を押して外せます。博多駅・熊本駅・帰りの新幹線はいつも入ります。時間は全部回る場合の目安です。",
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
    "intro": {
      "kicker": "福岡から日帰り（9〜10時に出る）",
      "h1": "黒い天守と反りの石垣、湧き水の庭。夕暮れの城を見下ろしてから、熊本ラーメン。",
      "lead": "熊本城は、加藤清正が築いた黒い板壁の城。地震からの復旧の途中を、見学通路から見られます。博多9:06の新幹線で熊本へ行き、市電で城へ。城下の城彩苑でお昼を食べたら、市電で水前寺成趣園の庭へ。上通・下通の商店街を歩いて、日の入りのころに市役所14階から城を見下ろし、熊本ラーメンを食べて、20時ごろの新幹線で博多へ戻ります。",
      "favLabel": "いちばんの見どころ",
      "favName": "熊本城の天守閣",
      "favText": "黒い板壁の大天守と小天守。中は博物館で、最上階から街が見渡せます（写真は2025年3月）。",
      "favPhoto": [
        3,
        0
      ],
      "whoHead": "先に知っておくこと",
      "who": [
        "博多〜熊本の新幹線は交通系ICカードでは乗れません。きっぷを買います（自由席5,310円）。JR九州レールパス（北部九州）は使えます",
        "市電は1回200円。ICカード・クレジットカードのタッチ決済も使えます。この日は4回乗るので、1日乗車券（モバイル500円）が得",
        "熊本城は平日は南口からしか出入りできません。最終入園16:00",
        "熊本城の有料区域にはロッカーがなく、天守閣にキャスター付きの荷物は持ち込めません",
        "わくわく座は2026年12月1日に再開。12月19・20日は熊本城が無料",
        "桂花の本店は日曜・祝日は16:30まで（その日は熊本駅の店へ）"
      ],
      "dayHead": "1日の流れ（平日・土曜の目安）",
      "from": "",
      "day": [
        {
          "time": "9:06",
          "area": "博多→熊本",
          "title": "新幹線で38分",
          "text": "さくら741号で熊本9:44着。",
          "photo": [
            1,
            1
          ],
          "note": "熊本9:44"
        },
        {
          "time": "9:59",
          "area": "熊本駅前",
          "title": "市電で熊本城へ",
          "text": "熊本城・市役所前まで17分、200円。",
          "photo": [
            2,
            1
          ]
        },
        {
          "time": "10:30",
          "area": "熊本城",
          "title": "天守閣へ上がる",
          "text": "平日は南口から。最上階から熊本の街。",
          "photo": [
            3,
            0
          ]
        },
        {
          "time": "12:20",
          "area": "城彩苑",
          "title": "城下でお昼",
          "text": "食事処は11:00〜18:00。12月からはわくわく座も。（写真：Jdjuice / CC BY-SA 4.0）",
          "photo": [
            4,
            1
          ]
        },
        {
          "time": "14:10",
          "area": "水前寺",
          "title": "水前寺成趣園",
          "text": "富士山の形の築山と、湧き水の池。",
          "photo": [
            5,
            0
          ]
        },
        {
          "time": "16:00",
          "area": "通町筋",
          "title": "上通・下通、夕方は市役所14階へ",
          "text": "日の入りのころに、城を上から。（写真：Asturio Cantabrio / CC BY-SA 4.0）",
          "photo": [
            6,
            0
          ]
        },
        {
          "time": "17:45",
          "area": "下通",
          "title": "熊本ラーメン",
          "text": "桂花の本店で。",
          "photo": [
            7,
            1
          ]
        },
        {
          "time": "19:56",
          "area": "熊本",
          "title": "新幹線で博多へ",
          "text": "ゆっくりなら20:35のみずほ（博多21:07）。",
          "photo": [
            8,
            0
          ],
          "note": "博多20:44"
        }
      ],
      "timeSuffix": "",
      "dealsHead": "交通費と入場料のめやす",
      "dealsLead": "新幹線は片道5,310円（自由席）。市電は1日乗車券500円、熊本城800円、水前寺成趣園500円です。",
      "deals": [
        {
          "name": "新幹線 博多→熊本（自由席）",
          "price": "5,310円",
          "text": "片道。交通系ICカードでは乗れません。JR九州レールパス（北部九州）で乗れます。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "熊本市電 1日乗車券（モバイル）",
          "price": "500円",
          "text": "ブラウザで買えます（アプリ不要）。紙の券は700円。1回乗るだけなら200円。",
          "url": "https://www.kotsu-kumamoto.jp/kihon/pub/detail.aspx?c_id=66&id=1433&pg=1"
        },
        {
          "name": "熊本城",
          "price": "800円",
          "text": "わくわく座との2館共通券は850円（12月1日から）。",
          "url": "https://castle.kumamoto-guide.jp/info/"
        },
        {
          "name": "水前寺成趣園",
          "price": "500円",
          "text": "8:30〜17:00、年中無休。",
          "url": "https://www.suizenji.or.jp/guide/"
        },
        {
          "name": "熊本市役所14階 展望ロビー",
          "price": "無料",
          "text": "平日8:00〜22:00、土日祝9:00〜22:00。",
          "url": "https://castle.kumamoto-guide.jp/info/"
        }
      ],
      "dealsNote": "大人の運賃・料金です。2026年11月29日に、各施設の公式サイト、熊本市交通局、乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "dealsMore": "公式サイトで見る",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "番号の順に",
          "text": "1から8の順に回ると、午前は熊本城、午後は水前寺成趣園、夕方は街なか。「おすすめの時間」は、博多を9:06に出た日の目安です。"
        },
        {
          "title": "行かない場所を外す",
          "text": "「行く」を押すと外せます。外したときの行き方は、ひとことで出ます。"
        },
        {
          "title": "番号をタップ",
          "text": "写真・説明・時刻・料金が見られます。入口や休み、荷物など、入口で困ることはいちばん上に出ます。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップ」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "footer1": "Toshiが作った、オリジナルマップです（写真は Toshi が2025年3月に撮ったものと、一部 Wikimedia Commons）。"
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Kumamoto MAP: a day trip from Fukuoka",
    "titleMain": "Kumamoto",
    "titleSub": "熊本 福岡から日帰り",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "The numbers are the order to go in. Shinkansen and tram times are almost the same on weekdays and Saturdays. The dotted line only shows the order; it is not the actual path.",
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
    "credit": "Text: Toshi<br>Photos: Toshi (March 2025); the arcades and one Johsaien photo from Wikimedia Commons (the photographer and licence are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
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
    "pickNote": "Tap “Going” to drop a place. Hakata Station, Kumamoto Station and the Shinkansen back are always on your route. Times are for the full route.",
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
    "intro": {
      "kicker": "A day trip from Fukuoka (leave 9–10 am)",
      "h1": "A black keep on curving stone walls, a spring-fed garden, the castle from above at dusk, then Kumamoto ramen.",
      "lead": "Kumamoto Castle is Kato Kiyomasa’s fortress of black walls, and visitor walkways let you see its earthquake repairs in progress. Take the 9:06 Shinkansen from Hakata and the tram up to the castle. Have lunch at Johsaien below it, then ride the tram to Suizenji Garden. Wander the Kamitori and Shimotori arcades, look down on the castle from the 14th floor of City Hall around sunset, eat Kumamoto ramen, and catch a Shinkansen back to Hakata around 20:00.",
      "favLabel": "Best moment",
      "favName": "The keep of Kumamoto Castle",
      "favText": "The large and small keeps with their black walls. Inside is a museum, and the top floor looks out over the city (photo: March 2025).",
      "favPhoto": [
        3,
        0
      ],
      "whoHead": "Good to know",
      "who": [
        "You can’t ride the Shinkansen between Hakata and Kumamoto on an IC card; buy a ticket (¥5,310 unreserved). The JR Kyushu Rail Pass (Northern Kyushu) covers it",
        "Trams are ¥200 a ride and take IC cards and contactless credit cards. You ride four times today, so the ¥500 mobile day pass pays off",
        "On weekdays the castle can only be entered and left by the South Gate. Last entry 16:00",
        "There are no lockers inside the castle’s paid area, and wheeled luggage isn’t allowed in the keep",
        "Wakuwakuza reopens on 1 December 2026, and the castle is free on 19–20 December",
        "Keika’s main shop closes at 16:30 on Sundays and holidays (use the station shop then)"
      ],
      "dayHead": "The day at a glance (weekdays and Saturdays)",
      "from": "",
      "day": [
        {
          "time": "9:06",
          "area": "Hakata → Kumamoto",
          "title": "38 minutes by Shinkansen",
          "text": "Sakura 741, arriving 9:44.",
          "photo": [
            1,
            1
          ],
          "note": "Kumamoto 9:44"
        },
        {
          "time": "9:59",
          "area": "Kumamoto-ekimae",
          "title": "Tram to the castle",
          "text": "17 minutes to Kumamotojo/Shiyakusho-mae, ¥200.",
          "photo": [
            2,
            1
          ]
        },
        {
          "time": "10:30",
          "area": "Kumamoto Castle",
          "title": "Up the keep",
          "text": "South Gate on weekdays. The city from the top floor.",
          "photo": [
            3,
            0
          ]
        },
        {
          "time": "12:20",
          "area": "Johsaien",
          "title": "Lunch below the castle",
          "text": "Restaurants 11:00–18:00; Wakuwakuza from December. (Photo: Jdjuice / CC BY-SA 4.0)",
          "photo": [
            4,
            1
          ]
        },
        {
          "time": "14:10",
          "area": "Suizenji",
          "title": "Suizenji Jojuen Garden",
          "text": "A little Mt. Fuji and a spring-fed pond.",
          "photo": [
            5,
            0
          ]
        },
        {
          "time": "16:00",
          "area": "Torichosuji",
          "title": "The arcades, then City Hall’s 14th floor",
          "text": "The castle from above around sunset. (Photo: Asturio Cantabrio / CC BY-SA 4.0)",
          "photo": [
            6,
            0
          ]
        },
        {
          "time": "17:45",
          "area": "Shimotori",
          "title": "Kumamoto ramen",
          "text": "At Keika’s main shop.",
          "photo": [
            7,
            1
          ]
        },
        {
          "time": "19:56",
          "area": "Kumamoto",
          "title": "Shinkansen to Hakata",
          "text": "For a slower evening, the 20:35 Mizuho (Hakata 21:07).",
          "photo": [
            8,
            0
          ],
          "note": "Hakata 20:44"
        }
      ],
      "timeSuffix": "",
      "dealsHead": "Fares and admission",
      "dealsLead": "The Shinkansen is ¥5,310 each way (unreserved). The tram day pass is ¥500, the castle ¥800 and Suizenji Garden ¥500.",
      "deals": [
        {
          "name": "Shinkansen Hakata → Kumamoto (unreserved)",
          "price": "¥5,310",
          "text": "One way. IC cards don’t work; the JR Kyushu Rail Pass (Northern Kyushu) does.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Kumamoto tram day pass (mobile)",
          "price": "¥500",
          "text": "Bought in your browser, no app. Paper pass ¥700; a single ride is ¥200.",
          "url": "https://www.kotsu-kumamoto.jp/kihon/pub/detail.aspx?c_id=66&id=1433&pg=1"
        },
        {
          "name": "Kumamoto Castle",
          "price": "¥800",
          "text": "¥850 with Wakuwakuza (from 1 December).",
          "url": "https://castle.kumamoto-guide.jp/info/"
        },
        {
          "name": "Suizenji Jojuen Garden",
          "price": "¥500",
          "text": "8:30–17:00, open every day.",
          "url": "https://www.suizenji.or.jp/guide/"
        },
        {
          "name": "City Hall 14th-floor lobby",
          "price": "Free",
          "text": "Weekdays 8:00–22:00, weekends and holidays 9:00–22:00.",
          "url": "https://castle.kumamoto-guide.jp/info/"
        }
      ],
      "dealsNote": "Adult fares and prices, checked on 29 November 2026 on each official website, the Kumamoto City Transportation Bureau and a route planner (timetables for 3 and 5 December).",
      "dealsMore": "See official site",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "In number order",
          "text": "Follow 1 to 8: the castle in the morning, Suizenji Garden in the afternoon, downtown towards evening. Suggested times assume the 9:06 from Hakata."
        },
        {
          "title": "Drop what you don’t need",
          "text": "Tap “Going” to drop a place. A short note tells you how the route changes."
        },
        {
          "title": "Tap a number",
          "text": "See photos, tips, times and fees. Things that can stop you at the door — gates, closing days, luggage — are shown at the top."
        },
        {
          "title": "Get directions",
          "text": "Use the Google Maps buttons at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "footer1": "An original map by Toshi, with his own photos from March 2025 and a few from Wikimedia Commons."
    }
  }
};
