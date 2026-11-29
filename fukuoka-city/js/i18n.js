/* Page texts in Japanese and English.
   Toshi 個人のマップ。福岡 博多の1日（博多駅〜天神のホテルから）。オーナーの写真（fukuoka/img/ と同じ）と Wikimedia Commons の写真。
   コースは1つ（data/routes/fukuoka-city.json）。intro の写真は [スポットの id, 写真の番号]（Wikimedia Commons の写真は撮影者とライセンスを文に書いている）。
   時刻・料金は2026年11月30日に確認（出典は data/routes/fukuoka-city.json の sources）。直すときはこのファイルを直接直してよい */
window.FUKUOKA_CITY_I18N = {
  ja: {
    htmlLang: "ja",
    docTitle: "福岡 博多 歩いて1日 Fukuoka Hakata MAP",
    titleMain: "福岡 博多",
    titleSub: "Fukuoka: Hakata on foot",
    howto: "使い方",
    allMaps: "← マップ一覧",
    home: "マップ一覧",
    tabMap: "地図",
    menu: "メニュー",
    list: "一覧",
    listHead: "スポット一覧",
    listNote: "番号は回る順番です。電車・バス・船の時刻は平日と土曜で違うことがあるので、両方書いています。点線は順番を示す線で、実際の道ではありません。",
    back: "一覧",
    close: "閉じる",
    showAll: "全体を表示",
    seeDetails: "詳しく見る",
    prevPhoto: "前の写真",
    nextPhoto: "次の写真",
    suggested: "おすすめの時間：",
    suggestedLabel: "めやすの時間",
    gmapsOne: "Googleマップで開く",
    gmapsMany: "Googleマップ：",
    copy: "このスポットのリンクをコピー",
    copied: "コピーしました",
    spot1Howto: "このマップの使い方を見る",
    credit: "写真・文章：Toshi（一部の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    photoBy: "写真：",
    loadError: "地図データを読み込めませんでした。再読み込みしてください。",
    hours: "時間",
    fee: "料金",
    train: "電車",
    bus: "バス",
    ferry: "フェリー",
    closed: "休み",
    cash: "現金を用意してください",
    checked: "{d}に公式サイトや乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
    unchecked: "{d}の時点で、公式サイトでは確認できなかった情報です（要確認）。行く前に最新の情報を確かめてください。",
    checkedDate: "2026年11月30日",
    noticeHead: "お知らせ",
    more: "詳しく",
    linkKinds: {"official": "公式サイト", "timetable": "時刻表", "info": "案内"},
    nextRoute: "次のスポットへの行き方",
    locate: "現在地",
    locating: "現在地を探しています…",
    locateErr: "現在地を取得できませんでした。端末の位置情報の設定を確認してください。",
    visitOff: "行ったら印を付ける",
    visitOn: "行った！",
    progress: "{n} / {t} か所 行った",
    reset: "リセット",
    resetAsk: "もう一度押すと、行った印をすべて消します",
    modeAria: "回り方",
    modeAll: "全部回る",
    modePick: "選んで回る",
    pickNote: "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。博多駅と中洲の屋台は、どの組み合わせでも入ります。",
    pickCount: "選んだ場所 {n}か所 ・ ルート全体 {t}か所（全員共通の場所を含む）",
    pickEmpty: "まだ選んでいません。下の一覧から、行きたい場所を選んでください。",
    pickAll: "すべて選ぶ",
    pickNone: "すべて外す",
    pickOff: "行きたい",
    pickOn: "行く",
    autoTag: "全員共通",
    autoOff: "今回は通りません",
    seasonHead: "季節営業の可能性",
    hintHead: "あなたのルートでは",
    swCourse: "コース",
    courseAria: "コース",
    swMode: "回り方",
    intro: {
      "favLabel": "いちばんの見どころ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "地下鉄・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、各施設の公式サイトと乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "行きたい場所を選ぶ",
          "text": "最初は、時間割どおりに回れる場所が選んであります。「行きたい」「行く」を押すと入れ替えられます。休みの日に合わせて外すときは、その場所の一言（あなたのルートでは）も見てください。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの日・予約・支払い・決まりごとなど、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "時刻はめやす",
          "text": "おすすめの時間は、平日と土曜の時刻表で組んだめやすです。電車・バス・船は日によって違うので、乗る前に時刻表のリンクで確かめてください。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "footer1": "Toshiの写真と、公式サイトで確かめた情報で作ったオリジナルマップです（写真のない場所は Wikimedia Commons の写真で紹介しています）。",
      "kicker": "博多駅から歩いて1日（一年中）",
      "h1": "朝の神社と庭、泡立つ豚骨ラーメン、寺の並ぶ旧市街。夕暮れの川から、夜は屋台へ。",
      "lead": "朱塗りの住吉神社と、ビルの谷間の静かな日本庭園。櫛田神社の13mの飾り山笠、日本最初の禅寺、木造の福岡大仏。古いアーケードを抜けてアジアの美術館へ。夕方は那珂川に中洲のネオンが映りはじめるのを見て、夜は噴水のショーと屋台。博多駅から歩いて回る1日です。休みの日、屋台の決まり、最終の地下鉄も先に書いてあります。",
      "favName": "中洲の屋台",
      "favText": "夕方、那珂川沿いに屋台が並びはじめます。川面には中洲のネオン。",
      "favPhoto": [
        "yatai",
        0
      ],
      "who": [
        "火曜は楽水園、水曜は福岡アジア美術館が休み",
        "楽水園の茶室の一服は開催日だけ（公式サイトのカレンダーで）",
        "博多一双はスープが売り切れると閉店。昼どきは並ぶことも",
        "屋台は18時ごろから。雨の日や定休日は休む店も。座る前に料金と注文のしかたを確認",
        "地下鉄と西鉄バスは交通系ICカード（Suica・SUGOCA・nimoca など）で乗れます"
      ],
      "day": [
        {
          "time": "9:45",
          "area": "住吉",
          "title": "住吉神社",
          "text": "最も古い形のひとつ、住吉造の本殿。（写真：Saigen Jiro / CC0）",
          "photo": [
            "sumiyoshi",
            0
          ]
        },
        {
          "time": "10:15",
          "area": "住吉",
          "title": "楽水園",
          "text": "ビルの谷間の池の庭。開催日は茶室で抹茶。（写真：Hirho / CC BY-SA 4.0）",
          "photo": [
            "rakusuien",
            2
          ]
        },
        {
          "time": "11:15",
          "area": "上川端町",
          "title": "櫛田神社",
          "text": "祭りの飾り山笠が、6月をのぞいて一年中。（写真：そらみみ / CC BY-SA 4.0）",
          "photo": [
            "kushida",
            1
          ]
        },
        {
          "time": "12:05",
          "area": "祇園",
          "title": "博多一双でお昼",
          "text": "泡立つ豚骨スープ。替え玉も。",
          "photo": [
            "issou",
            0
          ]
        },
        {
          "time": "12:55",
          "area": "博多旧市街",
          "title": "承天寺・東長寺・聖福寺",
          "text": "寺の並ぶ旧市街。木造の福岡大仏も。（写真：Hirho / CC BY-SA 4.0）",
          "photo": [
            "shofukuji",
            1
          ]
        },
        {
          "time": "14:45",
          "area": "川端",
          "title": "川端通商店街とアジア美術館",
          "text": "古いアーケードを抜けて美術館へ。",
          "photo": [
            "ajibi",
            0
          ]
        },
        {
          "time": "17:00",
          "area": "中洲",
          "title": "川沿いの夕暮れとキャナルシティ",
          "text": "中洲のネオンが灯ったら、噴水のショーへ。",
          "photo": [
            "canal",
            1
          ],
          "note": "12月の日の入りは17:10ごろ"
        },
        {
          "time": "19:15",
          "area": "中洲",
          "title": "川沿いの屋台",
          "text": "ラーメン、おでん、焼き鳥を少しずつ。（写真：Yoshikazu TAKADA from Tokyo, Japan / CC BY 2.0）",
          "photo": [
            "yatai",
            1
          ],
          "note": "地下鉄の最終0:40"
        }
      ],
      "dealsLead": "この日はほとんど歩きです。お金のかかる場所は楽水園・博多町家ふるさと館・アジア美術館だけ。神社とお寺の境内、キャナルシティのショーは無料です。",
      "deals": [
        {
          "name": "地下鉄 天神〜博多・中洲川端・祇園",
          "price": "210円",
          "text": "交通系ICカードでも乗れます。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "楽水園",
          "price": "100円",
          "text": "火曜休み。9:00〜17:00。",
          "url": "https://fukuoka-teien.com/rakusuien/information/"
        },
        {
          "name": "楽水園 茶室の一服",
          "price": "1,100円",
          "text": "開催日だけ。入園料は別、干菓子付き。",
          "url": "https://fukuoka-teien.com/rakusuien/service/"
        },
        {
          "name": "博多町家ふるさと館",
          "price": "200円",
          "text": "10:00〜18:00。第4月曜休み。",
          "url": "https://hakatamachiya.com/access/"
        },
        {
          "name": "福岡アジア美術館",
          "price": "1,000円",
          "text": "2027年1月11日までの展覧会。2月4日からは200円。水曜休み。",
          "url": "https://faam.city.fukuoka.lg.jp/visit/"
        }
      ]
    }
  },
  en: {
    htmlLang: "en",
    docTitle: "Fukuoka MAP: Hakata on foot",
    titleMain: "Fukuoka: Hakata",
    titleSub: "福岡 博多 歩いて1日",
    howto: "How to use",
    allMaps: "← All maps",
    home: "All maps",
    tabMap: "Map",
    menu: "Menu",
    list: "Spots",
    listHead: "All spots",
    listNote: "Numbers show the order. Train, bus and boat times can differ between weekdays and Saturdays, so both are given. The dotted line shows the order, not the actual path.",
    back: "List",
    close: "Close",
    showAll: "Show all",
    seeDetails: "See details",
    prevPhoto: "Previous photo",
    nextPhoto: "Next photo",
    suggested: "Suggested time: ",
    suggestedLabel: "Rough time",
    gmapsOne: "Open in Google Maps",
    gmapsMany: "Google Maps: ",
    copy: "Copy link to this spot",
    copied: "Link copied",
    spot1Howto: "How to use this map",
    credit: "Photos &amp; text: Toshi (some photos are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    photoBy: "Photo: ",
    loadError: "Could not load the map data. Please reload.",
    hours: "Hours",
    fee: "Fee",
    train: "Train",
    bus: "Bus",
    ferry: "Ferry",
    closed: "Closed",
    cash: "Bring cash",
    checked: "Checked on official websites and a route planner on {d}. Details can change, so please check before you go.",
    unchecked: "Could not be confirmed on an official website as of {d}. Please check the latest information before you go.",
    checkedDate: "Nov 30, 2026",
    noticeHead: "Note",
    more: "Details",
    linkKinds: {"official": "Official site", "timetable": "Timetable", "info": "Info"},
    nextRoute: "Directions to the next stop",
    locate: "My location",
    locating: "Finding your location…",
    locateErr: "Could not get your location. Please check your location settings.",
    visitOff: "Mark as visited",
    visitOn: "Visited!",
    progress: "{n} of {t} visited",
    reset: "Reset",
    resetAsk: "Tap again to clear all visited marks",
    modeAria: "How to go",
    modeAll: "Full route",
    modePick: "Choose stops",
    pickNote: "The places that fit the timetable are selected to start with, and suggested times assume that set. Hakata Station and the Nakasu yatai are always included.",
    pickCount: "{n} places chosen · {t} stops in your route (incl. the shared ones)",
    pickEmpty: "Nothing chosen yet. Pick the places you want from the list below.",
    pickAll: "Choose all",
    pickNone: "Clear all",
    pickOff: "Want to go",
    pickOn: "Going",
    autoTag: "Everyone",
    autoOff: "Not on your route",
    seasonHead: "Possibly seasonal",
    hintHead: "On your route",
    swCourse: "Course",
    courseAria: "Course",
    swMode: "How to go",
    intro: {
      "favLabel": "Highlight",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "The day",
      "dealsHead": "Subway and tickets",
      "dealsMore": "See the official site / route planner",
      "dealsNote": "Prices are for one adult, checked on 30 November 2026 on each official site and a route planner (timetables for 3 and 5 December).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose your stops",
          "text": "The places that fit the timetable are selected to start with. Tap “Want to go” or “Going” to change them. If you drop a place because it is closed that day, read the note “On your route”."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (closing days, bookings, payment, house rules) come first, with times and fees below."
        },
        {
          "title": "Times are a guide",
          "text": "Suggested times are built from weekday and Saturday timetables. Trains, buses and boats vary by day, so check the timetable links before you ride."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "footer1": "An original map made from Toshi’s photos, with facts checked on official sites (places without his photos are shown with photos from Wikimedia Commons).",
      "kicker": "On foot from Hakata Station (all year)",
      "h1": "A morning shrine and garden, frothy tonkotsu ramen, the old temple quarter. Dusk on the river, then the yatai.",
      "lead": "The vermilion Sumiyoshi Shrine and a quiet garden hidden between office blocks. Kushida Shrine’s 13-metre festival float, Japan’s first Zen temple and a giant wooden Buddha. An old covered arcade leading to a museum of Asian art. At dusk, Nakasu’s neon starts to shine on the Naka River; at night, fountains and yatai. A day on foot from Hakata Station, with closing days, yatai etiquette and the last train given up front.",
      "favName": "The Nakasu yatai",
      "favText": "In the evening, stalls set up along the Naka River, with Nakasu’s neon on the water.",
      "favPhoto": [
        "yatai",
        0
      ],
      "who": [
        "Rakusuien closes on Tuesdays, the Asian Art Museum on Wednesdays",
        "Matcha in Rakusuien’s tea room runs on some days only (see its calendar)",
        "Hakata Issou closes when the soup runs out; there can be a queue at lunchtime",
        "Yatai open around 18:00; some close in rain or on their day off. Check prices and ordering before you sit",
        "The subway and Nishitetsu buses take IC cards (Suica, SUGOCA, nimoca and others)"
      ],
      "day": [
        {
          "time": "9:45",
          "area": "Sumiyoshi",
          "title": "Sumiyoshi Shrine",
          "text": "A main hall in one of the oldest shrine styles. (Photo: Saigen Jiro / CC0)",
          "photo": [
            "sumiyoshi",
            0
          ]
        },
        {
          "time": "10:15",
          "area": "Sumiyoshi",
          "title": "Rakusuien",
          "text": "A pond garden between office blocks; matcha on tea-room days. (Photo: Hirho / CC BY-SA 4.0)",
          "photo": [
            "rakusuien",
            2
          ]
        },
        {
          "time": "11:15",
          "area": "Kami-Kawabata",
          "title": "Kushida Shrine",
          "text": "The festival float stands here all year except June. (Photo: そらみみ / CC BY-SA 4.0)",
          "photo": [
            "kushida",
            1
          ]
        },
        {
          "time": "12:05",
          "area": "Gion",
          "title": "Lunch at Hakata Issou",
          "text": "Frothy tonkotsu broth; order a kaedama refill.",
          "photo": [
            "issou",
            0
          ]
        },
        {
          "time": "12:55",
          "area": "Old Hakata",
          "title": "Jotenji, Tochoji, Shofukuji",
          "text": "The temple quarter, with a giant wooden Buddha. (Photo: Hirho / CC BY-SA 4.0)",
          "photo": [
            "shofukuji",
            1
          ]
        },
        {
          "time": "14:45",
          "area": "Kawabata",
          "title": "Kawabata arcade and the Asian Art Museum",
          "text": "Through the old arcade to the museum.",
          "photo": [
            "ajibi",
            0
          ]
        },
        {
          "time": "17:00",
          "area": "Nakasu",
          "title": "Dusk on the river, then Canal City",
          "text": "When the neon comes on, head to the fountain show.",
          "photo": [
            "canal",
            1
          ],
          "note": "December sunset around 17:10"
        },
        {
          "time": "19:15",
          "area": "Nakasu",
          "title": "Riverside yatai",
          "text": "A little ramen, oden and yakitori. (Photo: Yoshikazu TAKADA from Tokyo, Japan / CC BY 2.0)",
          "photo": [
            "yatai",
            1
          ],
          "note": "Last subway 0:40"
        }
      ],
      "dealsLead": "Today is almost all on foot. Only Rakusuien, the folk museum and the Asian Art Museum charge admission; the shrine and temple grounds and the Canal City shows are free.",
      "deals": [
        {
          "name": "Subway: Tenjin to Hakata, Nakasu-Kawabata or Gion",
          "price": "¥210",
          "text": "IC cards work too.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Rakusuien",
          "price": "¥100",
          "text": "Closed Tuesdays. 9:00–17:00.",
          "url": "https://fukuoka-teien.com/rakusuien/information/"
        },
        {
          "name": "Rakusuien tea room",
          "price": "¥1,100",
          "text": "On some days only; plus admission, with dry sweets.",
          "url": "https://fukuoka-teien.com/rakusuien/service/"
        },
        {
          "name": "Hakata Machiya Folk Museum",
          "price": "¥200",
          "text": "10:00–18:00. Closed fourth Monday.",
          "url": "https://hakatamachiya.com/access/"
        },
        {
          "name": "Fukuoka Asian Art Museum",
          "price": "¥1,000",
          "text": "Exhibition until 11 Jan 2027; ¥200 from 4 Feb. Closed Wednesdays.",
          "url": "https://faam.city.fukuoka.lg.jp/visit/"
        }
      ]
    }
  }
};
