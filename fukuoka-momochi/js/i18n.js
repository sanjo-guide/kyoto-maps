/* Page texts in Japanese and English.
   Toshi 個人のマップ。福岡 ももちと西新の1日（博多駅〜天神のホテルから地下鉄で西新へ）。オーナーの写真（西新の商店街・福岡タワーまわり）と Wikimedia Commons の写真。
   コースは1つ（data/routes/fukuoka-momochi.json）。intro の写真は [スポットの id, 写真の番号]（Wikimedia Commons の写真は撮影者とライセンスを文に書いている）。
   時刻・料金は2026年11月30日に確認（出典は data/routes/fukuoka-momochi.json の sources）。直すときはこのファイルを直接直してよい */
window.FUKUOKA_MOMOCHI_I18N = {
  ja: {
    htmlLang: "ja",
    docTitle: "福岡 ももちと西新 Fukuoka Momochi MAP",
    titleMain: "福岡 ももちと西新",
    titleSub: "Fukuoka: Momochi & Nishijin",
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
    pickNote: "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。西新と福岡タワーは、どの組み合わせでも入ります。",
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
      "dealsHead": "地下鉄・バス・入場料",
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
      "kicker": "天神・博多から地下鉄で1日（一年中）",
      "h1": "八幡宮と元寇の防塁、金印の博物館。ドームの前でお昼、砂浜を歩いて、タワーから博多湾の夕日。",
      "lead": "天神から地下鉄で8分の西新から、1482年からの紅葉八幡宮、モンゴル軍に備えた石の防塁、金印の福岡市博物館へ。お昼はドームの前の BOSS E・ZO のフードホール。午後は王貞治ベースボールミュージアムや屋上の遊び、ももち浜を歩いて、最後は福岡タワーから博多湾に沈む夕日。月曜の休み、ドームのイベントの日、帰りのバスの時刻も先に書いてあります。",
      "favName": "ももち浜の夕暮れ",
      "favText": "砂浜の向こうに福岡タワー。博多湾に日が沈みます。（写真：Hirho / CC BY-SA 4.0）",
      "favPhoto": [
        "beach",
        4
      ],
      "who": [
        "月曜は福岡市博物館が休み。博物館の中のレストランは営業していません",
        "BOSS E・ZO の営業時間は日によって違います（公式サイトの営業時間のページで）",
        "ドームで試合やコンサートがある日は、まわりの道とバスが混みます",
        "金印は2026年11月21日から当面レプリカの展示",
        "屋上の遊び（絶景3兄弟）は天気で止まることがあります"
      ],
      "day": [
        {
          "time": "9:48",
          "area": "西新",
          "title": "西新の商店街",
          "text": "地下鉄で8分。昔からの商店街を歩く。",
          "photo": [
            "nishijin",
            0
          ]
        },
        {
          "time": "10:35",
          "area": "高取",
          "title": "紅葉八幡宮",
          "text": "門の中で振り返ると、正面に福岡タワー。（写真：Hirho / CC BY-SA 4.0）",
          "photo": [
            "momiji",
            0
          ]
        },
        {
          "time": "11:15",
          "area": "西新",
          "title": "元寇防塁",
          "text": "13世紀、モンゴル軍に備えた石の防塁。（写真：Hirho / CC BY-SA 4.0）",
          "photo": [
            "genko",
            0
          ]
        },
        {
          "time": "11:40",
          "area": "ももち",
          "title": "福岡市博物館",
          "text": "福岡・博多の歴史と国宝の金印。（写真：Nkmr844 / CC BY-SA 4.0）",
          "photo": [
            "museum",
            0
          ]
        },
        {
          "time": "13:20",
          "area": "地行浜",
          "title": "BOSS E・ZO でお昼",
          "text": "フードホールと、野球の博物館やチームラボ。（写真：Peachkk / CC BY-SA 4.0）",
          "photo": [
            "ezo",
            0
          ]
        },
        {
          "time": "16:00",
          "area": "ももち浜",
          "title": "タワーの前の砂浜",
          "text": "海の上に建つマリゾンの桟橋。（写真：新幹線 / CC BY-SA 4.0）",
          "photo": [
            "beach",
            0
          ]
        },
        {
          "time": "16:40",
          "area": "ももち",
          "title": "福岡タワーから夕日",
          "text": "夕日の30分前に上がるのがおすすめ。（写真：Hirho / CC BY-SA 4.0）",
          "photo": [
            "tower",
            1
          ],
          "note": "12月の日の入りは17:10ごろ"
        }
      ],
      "dealsLead": "地下鉄は天神→西新の1回、帰りは福岡タワーからバス。博物館と福岡タワーのほか、BOSS E・ZO は遊ぶものごとに料金がかかります。",
      "deals": [
        {
          "name": "地下鉄 天神・博多→西新",
          "price": "260円",
          "text": "交通系ICカードでも乗れます。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "福岡市博物館（常設展示）",
          "price": "200円",
          "text": "月曜休み。カード・電子マネー・QR決済可。",
          "url": "https://museum.city.fukuoka.jp/about/information.html"
        },
        {
          "name": "王貞治ベースボールミュージアム",
          "price": "1,800円",
          "text": "16歳以上。時間は日によって違います。",
          "url": "https://e-zofukuoka.com/ticket/price/"
        },
        {
          "name": "チームラボフォレスト福岡",
          "price": "2,400円",
          "text": "16歳以上。年末などのピークの日は2,700円。",
          "url": "https://e-zofukuoka.com/ticket/price/"
        },
        {
          "name": "福岡タワー",
          "price": "1,000円",
          "text": "9:30〜22:00（最終入館21:30）。カード・QR決済可。",
          "url": "https://www.fukuokatower.co.jp/charge/"
        },
        {
          "name": "西鉄バス 福岡タワー南口→天神",
          "price": "260円",
          "text": "302番。屋台へ行くならこのバスで。",
          "url": "https://www.fukuokatower.co.jp/access/"
        }
      ]
    }
  },
  en: {
    htmlLang: "en",
    docTitle: "Fukuoka MAP: Momochi & Nishijin",
    titleMain: "Fukuoka: Momochi",
    titleSub: "福岡 ももちと西新",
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
    pickNote: "The places that fit the timetable are selected to start with, and suggested times assume that set. Nishijin and Fukuoka Tower are always included.",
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
      "dealsHead": "Subway, buses and tickets",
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
      "kicker": "By subway from Tenjin or Hakata (all year)",
      "h1": "A Hachiman shrine, the Mongol-invasion wall and the Gold Seal museum; lunch by the dome, a walk on the beach and sunset from the tower.",
      "lead": "From Nishijin, eight minutes from Tenjin by subway, to Momiji Hachimangu (founded 1482), a stone wall built against the Mongols and the Fukuoka City Museum with its Gold Seal. Lunch in the food hall of BOSS E・ZO by the dome; in the afternoon, the Sadaharu Oh Baseball Museum or the rooftop rides, a walk along Momochi beach and, to finish, sunset over Hakata Bay from Fukuoka Tower. Monday closures, dome event days and the buses back are given up front.",
      "favName": "Dusk on Momochi beach",
      "favText": "Fukuoka Tower beyond the sand as the sun sets over Hakata Bay. (Photo: Hirho / CC BY-SA 4.0)",
      "favPhoto": [
        "beach",
        4
      ],
      "who": [
        "The museum closes on Mondays, and its restaurant is not operating",
        "BOSS E・ZO’s hours change by day (see its schedule page)",
        "On game and concert days around the dome, streets and buses get crowded",
        "The Gold Seal is shown as a replica from 21 November 2026 for now",
        "The rooftop rides stop in bad weather"
      ],
      "day": [
        {
          "time": "9:48",
          "area": "Nishijin",
          "title": "Nishijin shopping streets",
          "text": "Eight minutes by subway; old shopping streets.",
          "photo": [
            "nishijin",
            0
          ]
        },
        {
          "time": "10:35",
          "area": "Takatori",
          "title": "Momiji Hachimangu",
          "text": "Look back from the gate: Fukuoka Tower straight ahead. (Photo: Hirho / CC BY-SA 4.0)",
          "photo": [
            "momiji",
            0
          ]
        },
        {
          "time": "11:15",
          "area": "Nishijin",
          "title": "Genko Borui",
          "text": "A 13th-century wall against the Mongols. (Photo: Hirho / CC BY-SA 4.0)",
          "photo": [
            "genko",
            0
          ]
        },
        {
          "time": "11:40",
          "area": "Momochi",
          "title": "Fukuoka City Museum",
          "text": "Fukuoka’s history and the Gold Seal. (Photo: Nkmr844 / CC BY-SA 4.0)",
          "photo": [
            "museum",
            0
          ]
        },
        {
          "time": "13:20",
          "area": "Jigyohama",
          "title": "Lunch at BOSS E・ZO",
          "text": "The food hall, the baseball museum or teamLab. (Photo: Peachkk / CC BY-SA 4.0)",
          "photo": [
            "ezo",
            0
          ]
        },
        {
          "time": "16:00",
          "area": "Momochi beach",
          "title": "The beach below the tower",
          "text": "Marizon’s pier stands out over the sea. (Photo: 新幹線 / CC BY-SA 4.0)",
          "photo": [
            "beach",
            0
          ]
        },
        {
          "time": "16:40",
          "area": "Momochi",
          "title": "Sunset from Fukuoka Tower",
          "text": "Go up about 30 minutes before sunset. (Photo: Hirho / CC BY-SA 4.0)",
          "photo": [
            "tower",
            1
          ],
          "note": "December sunset around 17:10"
        }
      ],
      "dealsLead": "One subway ride out (Tenjin → Nishijin) and a bus back from Fukuoka Tower. Besides the museum and the tower, BOSS E・ZO charges for each attraction.",
      "deals": [
        {
          "name": "Subway: Tenjin or Hakata → Nishijin",
          "price": "¥260",
          "text": "IC cards work.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Fukuoka City Museum (permanent)",
          "price": "¥200",
          "text": "Closed Mondays. Cards, e-money, QR.",
          "url": "https://museum.city.fukuoka.jp/about/information.html"
        },
        {
          "name": "Sadaharu Oh Baseball Museum",
          "price": "¥1,800",
          "text": "Ages 16+. Hours vary by day.",
          "url": "https://e-zofukuoka.com/ticket/price/"
        },
        {
          "name": "teamLab Forest Fukuoka",
          "price": "¥2,400",
          "text": "Ages 16+. ¥2,700 on peak days such as year-end.",
          "url": "https://e-zofukuoka.com/ticket/price/"
        },
        {
          "name": "Fukuoka Tower",
          "price": "¥1,000",
          "text": "9:30–22:00 (last entry 21:30). Cards and QR.",
          "url": "https://www.fukuokatower.co.jp/charge/"
        },
        {
          "name": "Bus: Tower Minamiguchi → Tenjin",
          "price": "¥260",
          "text": "Route 302; take it for the yatai.",
          "url": "https://www.fukuokatower.co.jp/access/"
        }
      ]
    }
  }
};
