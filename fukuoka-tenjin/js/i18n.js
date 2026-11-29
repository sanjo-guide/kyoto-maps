/* Page texts in Japanese and English.
   Toshi 個人のマップ。福岡 天神と大濠公園の1日（博多駅〜天神のホテルから）。オーナーの写真（ひらお・赤のれん、fukuoka/img/ と同じ）と Wikimedia Commons の写真。
   コースは1つ（data/routes/fukuoka-tenjin.json）。intro の写真は [スポットの id, 写真の番号]（Wikimedia Commons の写真は撮影者とライセンスを文に書いている）。
   時刻・料金は2026年11月30日に確認（出典は data/routes/fukuoka-tenjin.json の sources）。直すときはこのファイルを直接直してよい */
window.FUKUOKA_TENJIN_I18N = {
  ja: {
    htmlLang: "ja",
    docTitle: "福岡 天神と大濠公園 Fukuoka Tenjin MAP",
    titleMain: "福岡 天神と大濠公園",
    titleSub: "Fukuoka: Tenjin & Ohori Park",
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
    pickNote: "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。警固神社と天神の屋台は、どの組み合わせでも入ります。",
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
      "kicker": "天神から1日（一年中）",
      "h1": "ビルの谷間の神社と明治の洋館、揚げたての天ぷら。城の石垣と大きな池、夕方は丘の上から博多湾。",
      "lead": "天神のビルの谷間に400年あまり続く神社、赤煉瓦と緑のドームの洋館、明治の迎賓館。緑の階段の屋上庭園を上ってから、揚げたての天ぷらを1品ずつ。午後は地下鉄で2駅、福岡城の高い石垣と大濠公園の大きな池、池のほとりの美術館。夕方は西公園の丘から博多湾を見て、夜は天神の屋台へ。月曜の休み、天ぷらの行列を避ける時間も先に書いてあります。",
      "favName": "大濠公園の浮見堂",
      "favText": "城の外濠だった池を、約2kmの道でぐるり。（写真：そらみみ (Soramimi) / CC BY-SA 4.0）",
      "favPhoto": [
        "ohori",
        0
      ],
      "who": [
        "月曜は貴賓館・潮見櫓・大濠公園日本庭園・福岡市美術館が休み",
        "福岡城の天守台は発掘調査で2026年12月末（予定）まで入れません",
        "ひらおは予約不可。12時前に入るのがおすすめ",
        "西公園は最後が上り坂。冬は17時を過ぎると暗くなります",
        "屋台は18時ごろから。座る前に料金と注文のしかたを確認"
      ],
      "day": [
        {
          "time": "9:30",
          "area": "天神",
          "title": "警固神社",
          "text": "ビルに囲まれた400年あまりの神社。（写真：そらみみ / CC BY-SA 4.0）",
          "photo": [
            "kego",
            1
          ]
        },
        {
          "time": "10:05",
          "area": "天神・中洲",
          "title": "赤煉瓦文化館と貴賓館",
          "text": "明治の洋館を2つ。（写真：そらみみ / CC BY-SA 4.0）",
          "photo": [
            "kihinkan",
            0
          ]
        },
        {
          "time": "11:05",
          "area": "天神",
          "title": "ステップガーデンとひらお",
          "text": "緑の階段を上って、揚げたての天ぷら。",
          "photo": [
            "hirao",
            0
          ]
        },
        {
          "time": "12:40",
          "area": "城内",
          "title": "福岡城跡",
          "text": "高い石垣と、中に入れる潮見櫓。（写真：Nick-D / CC BY-SA 4.0）",
          "photo": [
            "castle",
            0
          ]
        },
        {
          "time": "13:50",
          "area": "大濠",
          "title": "日本庭園と福岡市美術館",
          "text": "池の南の庭と、池のほとりの美術館。（写真：そらみみ / CC BY-SA 4.0）",
          "photo": [
            "artmus",
            0
          ]
        },
        {
          "time": "16:30",
          "area": "西公園",
          "title": "丘の上から博多湾",
          "text": "街と海と志賀島を見渡す。（写真：Hirho / CC BY-SA 4.0）",
          "photo": [
            "nishikoen",
            1
          ],
          "note": "12月の日の入りは17:10ごろ"
        },
        {
          "time": "18:00",
          "area": "天神",
          "title": "天神の屋台",
          "text": "屋台か、昭和21年創業のラーメン。（写真：Hirho / CC BY-SA 4.0）",
          "photo": [
            "yatai",
            0
          ],
          "note": "地下鉄の最終は0時半すぎ"
        }
      ],
      "dealsLead": "地下鉄に乗るのは、天神→大濠公園と大濠公園→天神の2回だけ（1回210円）。入場料がかかるのは貴賓館・日本庭園・美術館の3つです。",
      "deals": [
        {
          "name": "地下鉄 天神〜大濠公園",
          "price": "210円",
          "text": "2駅・4分。交通系ICカードでも乗れます。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "旧福岡県公会堂貴賓館",
          "price": "200円",
          "text": "9:00〜18:00。月曜休み。",
          "url": "https://www.fukuokaken-kihinkan.jp/index.html"
        },
        {
          "name": "アクロス福岡 ステップガーデン",
          "price": "無料",
          "text": "11〜2月は9:00〜17:00。雨の日は入れません。",
          "url": "https://www.acros.or.jp/r_facilities/stepgarden.html"
        },
        {
          "name": "福岡城跡・潮見櫓・三の丸スクエア",
          "price": "無料",
          "text": "潮見櫓は10:00〜16:00、月曜休み。",
          "url": "https://fukuokajyo.com/"
        },
        {
          "name": "大濠公園日本庭園",
          "price": "250円",
          "text": "月曜休み。10〜4月は入園16:45まで。",
          "url": "https://www.ohoriteien.jp/"
        },
        {
          "name": "福岡市美術館（コレクション展）",
          "price": "200円",
          "text": "月曜休み。カード・交通系IC・QR決済可。",
          "url": "https://www.fukuoka-art-museum.jp/guide/"
        }
      ]
    }
  },
  en: {
    htmlLang: "en",
    docTitle: "Fukuoka MAP: Tenjin & Ohori Park",
    titleMain: "Fukuoka: Tenjin & Ohori",
    titleSub: "福岡 天神と大濠公園",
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
    pickNote: "The places that fit the timetable are selected to start with, and suggested times assume that set. Kego Shrine and the Tenjin yatai are always included.",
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
      "kicker": "A day from Tenjin (all year)",
      "h1": "A shrine among towers, Meiji buildings and tempura from the fryer; castle walls and a great pond; Hakata Bay from a hill at dusk.",
      "lead": "A shrine of over 400 years tucked between Tenjin’s towers, a red-brick building with green domes and a Meiji guest house. Climb a terraced green roof, then eat tempura served piece by piece. In the afternoon, two subway stops to the high walls of Fukuoka Castle, the great pond of Ohori Park and the art museum on its shore. At dusk, Hakata Bay from the hill of Nishi Park; at night, the yatai of Tenjin. Monday closures and how to beat the tempura queue are given up front.",
      "favName": "Ukimido, Ohori Park",
      "favText": "Walk the 2 km path round a pond that was once the castle moat. (Photo: そらみみ (Soramimi) / CC BY-SA 4.0)",
      "favPhoto": [
        "ohori",
        0
      ],
      "who": [
        "On Mondays the Kihinkan, Shiomi Turret, Japanese garden and art museum are closed",
        "The castle keep platform is closed for excavation until end of December 2026 (planned)",
        "Hirao takes no bookings; go in before noon",
        "The last stretch to Nishi Park is uphill; in winter it is dark after 17:00",
        "Yatai open around 18:00; check prices and ordering before you sit"
      ],
      "day": [
        {
          "time": "9:30",
          "area": "Tenjin",
          "title": "Kego Shrine",
          "text": "A 400-year-old shrine among the towers. (Photo: そらみみ / CC BY-SA 4.0)",
          "photo": [
            "kego",
            1
          ]
        },
        {
          "time": "10:05",
          "area": "Tenjin / Nakasu",
          "title": "Akarenga and the Kihinkan",
          "text": "Two Meiji-era buildings. (Photo: そらみみ / CC BY-SA 4.0)",
          "photo": [
            "kihinkan",
            0
          ]
        },
        {
          "time": "11:05",
          "area": "Tenjin",
          "title": "Step Garden and Hirao",
          "text": "Up the green terraces, then tempura from the fryer.",
          "photo": [
            "hirao",
            0
          ]
        },
        {
          "time": "12:40",
          "area": "Jonai",
          "title": "Fukuoka Castle ruins",
          "text": "High walls and the Shiomi Turret you can enter. (Photo: Nick-D / CC BY-SA 4.0)",
          "photo": [
            "castle",
            0
          ]
        },
        {
          "time": "13:50",
          "area": "Ohori",
          "title": "Japanese garden and Art Museum",
          "text": "A garden at the south end and the museum on the shore. (Photo: そらみみ / CC BY-SA 4.0)",
          "photo": [
            "artmus",
            0
          ]
        },
        {
          "time": "16:30",
          "area": "Nishi Park",
          "title": "Hakata Bay from the hill",
          "text": "The city, the sea and Shikanoshima. (Photo: Hirho / CC BY-SA 4.0)",
          "photo": [
            "nishikoen",
            1
          ],
          "note": "December sunset around 17:10"
        },
        {
          "time": "18:00",
          "area": "Tenjin",
          "title": "Tenjin yatai",
          "text": "A stall, or ramen at a shop founded in 1946. (Photo: Hirho / CC BY-SA 4.0)",
          "photo": [
            "yatai",
            0
          ],
          "note": "Last subway just after 0:30"
        }
      ],
      "dealsLead": "You ride the subway only twice: Tenjin → Ohori-koen and back (¥210 each). Only the Kihinkan, the Japanese garden and the art museum charge admission.",
      "deals": [
        {
          "name": "Subway: Tenjin–Ohori-koen",
          "price": "¥210",
          "text": "Two stops, 4 minutes. IC cards work.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Kihinkan",
          "price": "¥200",
          "text": "9:00–18:00. Closed Mondays.",
          "url": "https://www.fukuokaken-kihinkan.jp/index.html"
        },
        {
          "name": "ACROS Step Garden",
          "price": "Free",
          "text": "9:00–17:00 Nov–Feb. Closed in rain.",
          "url": "https://www.acros.or.jp/r_facilities/stepgarden.html"
        },
        {
          "name": "Castle ruins, Shiomi Turret, Sannomaru Square",
          "price": "Free",
          "text": "Turret 10:00–16:00, closed Mondays.",
          "url": "https://fukuokajyo.com/"
        },
        {
          "name": "Ohori Park Japanese Garden",
          "price": "¥250",
          "text": "Closed Mondays. Last entry 16:45 Oct–Apr.",
          "url": "https://www.ohoriteien.jp/"
        },
        {
          "name": "Fukuoka Art Museum (collection)",
          "price": "¥200",
          "text": "Closed Mondays. Cards, IC and QR accepted.",
          "url": "https://www.fukuoka-art-museum.jp/guide/"
        }
      ]
    }
  }
};
