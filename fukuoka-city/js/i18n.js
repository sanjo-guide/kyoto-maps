/* Page texts in Japanese and English.
   Toshi 個人のマップ。福岡市内の1日（博多駅〜天神のホテルから）。オーナーの写真（fukuoka/img/ と同じ）と Wikimedia Commons の写真。
   コースは2つ（一覧の上のボタン）：late＝街なかの1日（data/routes/fukuoka-city.json）、early＝能古島へ渡る日（fukuoka-city-noko.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/fukuoka-city.json の sources）。直すときはこのファイルを直接直してよい */
window.FUKUOKA_CITY_I18N = {
  ja: {
    htmlLang: "ja",
    docTitle: "福岡 博多・天神から1日 Fukuoka MAP",
    titleMain: "福岡",
    titleSub: "Fukuoka, a day from Hakata and Tenjin",
    howto: "使い方",
    allMaps: "← マップ一覧",
    home: "マップ一覧",
    tabMap: "地図",
    menu: "メニュー",
    list: "一覧",
    listHead: "スポット一覧",
    listNote: "番号は回る順番です。バスの時刻は平日と土曜で少し違うので、両方書いています。点線は順番を示す線で、実際の道ではありません。",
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
    checkedDate: "2026年11月29日",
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
    pickNote: "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。博多駅と中洲の屋台（能古島のコースでは渡船場と島も）は、どの組み合わせでも入ります。",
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
    courseLate: "街なかの1日\n博多・天神・大濠・ももち",
    courseEarly: "能古島へ渡る\n島の花畑と夕日",
    swMode: "回り方",
    intro: {
      "favLabel": "いちばんの見どころ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "地下鉄・バス・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、各施設の公式サイトと乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "コースを選ぶ",
          "text": "一覧の上のボタンで「街なかの1日」と「能古島へ渡る」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所だけが選んであります。「行きたい」「行く」を押すと入れ替えられます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの日・予約・工事・屋台の決まりなど、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "footer1": "Toshiの写真と、公式サイトで確かめた情報で作ったオリジナルマップです（写真のない場所は Wikimedia Commons の写真で紹介しています）。"
    },
    introFor: {
      "late": {
        "kicker": "博多・天神から1日（一年中）",
        "h1": "寺町を歩いて、天ぷらでお昼。夕日は海辺のタワーから、夜は川沿いの屋台。",
        "lead": "朝の静かな寺町の石畳、揚げたての天ぷら、城の石垣と大きな池、海辺のタワーから見る博多湾の夕日、そして川沿いの屋台。博多駅から歩きはじめて、地下鉄とバスで街を西の海まで横切り、夜は中洲に戻ってくる1日です。月曜の休み、屋台の決まりごと、帰りのバスの時刻も先に書いてあります。",
        "favName": "中洲の屋台",
        "favText": "夕方、那珂川沿いに屋台が並びはじめます。川面には中洲のネオン。",
        "favPhoto": [
          "yatai",
          0
        ],
        "who": [
          "月曜は大濠公園日本庭園・潮見櫓・福岡市博物館が休み（祝日なら翌日）",
          "福岡城の天守台は発掘調査で2026年12月末（予定）まで入れません",
          "博物館の国宝の金印は、2026年11月21日から当面レプリカの展示",
          "天ぷらの「ひらお」は予約できません。昼どきは行列も",
          "屋台は18時ごろから。雨の日や定休日は休む店も。座る前に料金と注文のしかたを確認",
          "地下鉄と西鉄バスは交通系ICカード（Suica・SUGOCA・nimoca など）で乗れます"
        ],
        "dayHead": "1日の流れ",
        "day": [
          {
            "time": "9:30",
            "area": "博多旧市街",
            "title": "博多千年門と東長寺",
            "text": "木造の福岡大仏と朱色の五重塔。（写真：Gage Skidmore / CC BY-SA 4.0）",
            "photo": [
              "tochoji",
              0
            ]
          },
          {
            "time": "10:45",
            "area": "上川端町",
            "title": "櫛田神社と飾り山笠",
            "text": "祭りの飾り山笠が、6月をのぞいて一年中境内に。",
            "photo": [
              "kushida",
              0
            ]
          },
          {
            "time": "11:45",
            "area": "天神",
            "title": "揚げたての天ぷらでお昼",
            "text": "1品ずつ出てくる天ぷら定食。食後はステップガーデンへ。",
            "photo": [
              "hirao",
              0
            ]
          },
          {
            "time": "13:05",
            "area": "城内・大濠",
            "title": "福岡城跡と大濠公園",
            "text": "石垣と櫓、池の上の浮見堂と日本庭園。（写真：そらみみ / CC BY-SA 4.0）",
            "photo": [
              "ohori",
              0
            ]
          },
          {
            "time": "15:35",
            "area": "ももち",
            "title": "福岡市博物館",
            "text": "福岡・博多の歴史の常設展示。（写真：Nkmr844 / CC BY-SA 4.0）",
            "photo": [
              "museum",
              0
            ]
          },
          {
            "time": "16:40",
            "area": "ももち",
            "title": "福岡タワーから夕日",
            "text": "日の入りは12月なら17:10ごろ。（写真：Hirho / CC BY-SA 4.0）",
            "photo": [
              "tower",
              1
            ],
            "note": "夏は19時台"
          },
          {
            "time": "18:25",
            "area": "中洲",
            "title": "キャナルシティの噴水ショー",
            "text": "11〜2月は19:00にアクアパノラマ。",
            "photo": [
              "canal",
              0
            ]
          },
          {
            "time": "19:15",
            "area": "中洲",
            "title": "川沿いの屋台",
            "text": "ラーメン、おでん、焼き鳥を少しずつ。（写真：Yoshikazu TAKADA / CC BY 2.0）",
            "photo": [
              "yatai",
              1
            ],
            "note": "地下鉄の最終0:40"
          }
        ],
        "dealsLead": "移動は地下鉄と西鉄バス。この時間割で地下鉄に乗るのは3回（天神→大濠公園、大濠公園→西新、中洲川端→ホテル）で630円。入場料のかかる場所は日本庭園・博物館・福岡タワーの3つだけです。",
        "deals": [
          {
            "name": "地下鉄 1日乗車券",
            "price": "640円",
            "text": "地下鉄全線が1日乗り放題。天神のホテルから祇園駅まで乗る日や、寄り道で4回以上乗る日はこちらが安くなります。",
            "url": "https://subway.city.fukuoka.lg.jp/fare/card/"
          },
          {
            "name": "地下鉄 1回（博多〜天神・大濠公園・西新など）",
            "price": "210円",
            "text": "交通系ICカードでも乗れます。",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "西鉄バス 福岡タワー南口→祇園町",
            "price": "260円",
            "text": "306・312番の博多駅行き。キャナルシティへは祇園町で降ります。",
            "url": "https://www.fukuokatower.co.jp/access/"
          },
          {
            "name": "大濠公園日本庭園",
            "price": "250円",
            "text": "月曜休み。10〜4月は入園16:45まで。",
            "url": "https://www.ohoriteien.jp/"
          },
          {
            "name": "福岡市博物館（常設展示）",
            "price": "200円",
            "text": "月曜休館。カード・電子マネー・QR決済可。",
            "url": "https://museum.city.fukuoka.jp/about/information.html"
          },
          {
            "name": "福岡タワー",
            "price": "1,000円",
            "text": "9:30〜22:00（最終入館21:30）。カード・QR決済可。",
            "url": "https://www.fukuokatower.co.jp/charge/"
          }
        ]
      },
      "early": {
        "kicker": "博多・天神から1日（能古島へ渡る）",
        "h1": "フェリーで10分の島の花畑から、海辺のタワーの夕日、川沿いの屋台まで。",
        "lead": "博多湾に浮かぶ能古島（のこのしま）。丘の上の花畑の向こうに、海と志賀島が広がります。地下鉄とバスで姪浜へ出て、10:15のフェリーで島へ。お昼は島で食べて、午後はももちの博物館と福岡タワーで夕日、夜はキャナルシティの噴水と中洲の屋台。フェリーと島のバスの時刻、冬の花の少なさ、休みの日も先に書いてあります。",
        "favName": "島の丘の花畑",
        "favText": "春の菜の花の向こうに志賀島。（写真：そらみみ / CC BY-SA 4.0）",
        "favPhoto": [
          "noko",
          0
        ],
        "who": [
          "フェリーは姪浜発が毎時15分、島からは毎時0分。片道230円",
          "天気の悪い日は、出る前にフェリーの運航状況を確認",
          "アイランドパークの入園料は1,500円。冬（12〜2月ごろ）は花が少なめ",
          "島のバスはフェリーに合わせて1時間に1本ほど",
          "月曜は福岡市博物館が休み（祝日なら翌平日）",
          "屋台は18時ごろから。雨の日や定休日は休む店も"
        ],
        "dayHead": "1日の流れ",
        "day": [
          {
            "time": "9:25",
            "area": "博多",
            "title": "地下鉄とバスで姪浜の渡船場へ",
            "text": "土曜は9:17の地下鉄。（写真：320nepi / CC BY-SA 4.0）",
            "photo": [
              "meino",
              1
            ]
          },
          {
            "time": "10:15",
            "area": "姪浜",
            "title": "フェリーで能古島へ",
            "text": "島まで10分、230円。（写真：そらみみ / CC BY-SA 4.0）",
            "photo": [
              "meino",
              0
            ]
          },
          {
            "time": "10:50",
            "area": "能古島",
            "title": "丘の上の花畑",
            "text": "島のバスで13分。（写真：_steffen / CC BY-SA 2.0）",
            "photo": [
              "noko",
              1
            ]
          },
          {
            "time": "11:30",
            "area": "能古島",
            "title": "海を見ながらお昼",
            "text": "丘の上のレストランで。14:14のバスで港へ。（写真：そらみみ / CC BY-SA 4.0）",
            "photo": [
              "noko",
              4
            ],
            "note": "15:00のフェリー"
          },
          {
            "time": "15:35",
            "area": "ももち",
            "title": "福岡市博物館",
            "text": "福岡・博多の歴史の常設展示。（写真：Hirho / CC BY-SA 4.0）",
            "photo": [
              "museum",
              1
            ]
          },
          {
            "time": "16:40",
            "area": "ももち",
            "title": "福岡タワーから夕日",
            "text": "日の入りは12月なら17:10ごろ。（写真：Hirho / CC BY-SA 4.0）",
            "photo": [
              "tower",
              1
            ],
            "note": "夏は19時台"
          },
          {
            "time": "18:25",
            "area": "中洲",
            "title": "キャナルシティの噴水ショー",
            "text": "11〜2月は19:00にアクアパノラマ。",
            "photo": [
              "canal",
              1
            ]
          },
          {
            "time": "19:15",
            "area": "中洲",
            "title": "川沿いの屋台",
            "text": "那珂川に映る中洲のネオン。",
            "photo": [
              "yatai",
              0
            ],
            "note": "地下鉄の最終0:40"
          }
        ],
        "dealsLead": "島へは地下鉄・バス・フェリー・島のバスを乗り継ぎます。行きの合計は博多から1,000円ほど（博多→姪浜300円、バス210円、フェリー230円、島のバス260円）。",
        "deals": [
          {
            "name": "地下鉄 博多→姪浜",
            "price": "300円",
            "text": "約20分。交通系ICカードでも乗れます。",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "西鉄バス 姪浜駅北口→能古渡船場",
            "price": "210円",
            "text": "98番、約15分。",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "市営渡船 姪浜〜能古",
            "price": "230円",
            "text": "片道。券売機は現金とキャッシュレス。",
            "url": "https://www.city.fukuoka.lg.jp/kowan/kyakusen/hakata-port/hyo.html"
          },
          {
            "name": "島のバス 渡船場前→アイランドパーク",
            "price": "260円",
            "text": "13分。フェリーに合わせて出ます。",
            "url": "https://nokonoshima.com/access"
          },
          {
            "name": "のこのしまアイランドパーク",
            "price": "1,500円",
            "text": "9:00〜17:30。年中無休。",
            "url": "https://nokonoshima.com/info"
          },
          {
            "name": "福岡タワー",
            "price": "1,000円",
            "text": "博物館（200円）とあわせて、帰りのバスは260円。",
            "url": "https://www.fukuokatower.co.jp/charge/"
          }
        ]
      }
    }
  },
  en: {
    htmlLang: "en",
    docTitle: "Fukuoka MAP: a day from Hakata and Tenjin",
    titleMain: "Fukuoka",
    titleSub: "福岡 博多・天神から1日",
    howto: "How to use",
    allMaps: "← All maps",
    home: "All maps",
    tabMap: "Map",
    menu: "Menu",
    list: "Spots",
    listHead: "All spots",
    listNote: "Numbers show the order. Bus times differ a little between weekdays and Saturdays, so both are given. The dotted line shows the order, not the actual path.",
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
    checkedDate: "Nov 29, 2026",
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
    pickNote: "The places that fit the timetable are selected to start with, and suggested times assume that set. Hakata Station and the Nakasu yatai (and, on the island course, the ferry terminal and the island) are always included.",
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
    courseLate: "A day in the city\nHakata · Tenjin · Ohori · Momochi",
    courseEarly: "Over to Nokonoshima\nisland flowers and sunset",
    swMode: "How to go",
    intro: {
      "favLabel": "Highlight",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "Subway, buses and tickets",
      "dealsMore": "See the official site / route planner",
      "dealsNote": "Prices are for one adult, checked on 29 November 2026 on each official site and a route planner (timetables for 3 and 5 December).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a course",
          "text": "Use the buttons above the list: a day in the city, or over to Nokonoshima Island. The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "Only the places that fit the timetable are selected to start with. Tap “Want to go” or “Going” to change them."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (closing days, bookings, works, yatai etiquette) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "footer1": "An original map made from Toshi’s photos, with facts checked on official sites (places without his photos are shown with photos from Wikimedia Commons)."
    },
    introFor: {
      "late": {
        "kicker": "A day from Hakata or Tenjin (all year)",
        "h1": "Walk the temple quarter, have tempura for lunch, watch the sunset from a seaside tower, end at a riverside food stall.",
        "lead": "Quiet stone-paved temple lanes in the morning, tempura straight from the fryer, castle walls and a big pond, the sun going down over Hakata Bay from a seaside tower, and food stalls by the river. You start on foot from Hakata Station, cross the city by subway and bus to the sea in the west, and come back to Nakasu for the night. Monday closures, yatai etiquette and the buses back are all covered up front.",
        "favName": "The Nakasu yatai",
        "favText": "In the evening, food stalls set up along the Naka River, with Nakasu’s neon on the water.",
        "favPhoto": [
          "yatai",
          0
        ],
        "who": [
          "On Mondays the Ohori Japanese garden, the Shiomi Turret and the City Museum are closed (or the next day after a holiday)",
          "The castle’s keep platform is closed for excavation until the end of December 2026 (planned)",
          "The museum’s national-treasure Gold Seal is shown as a replica from 21 November 2026, for the time being",
          "Hirao, the tempura shop, takes no reservations; expect a queue at lunchtime",
          "Yatai open from about 18:00. Some close in rain or on their day off. Check prices and how to order before you sit down",
          "The subway and Nishitetsu buses take IC cards such as Suica, SUGOCA and nimoca"
        ],
        "dayHead": "Your day",
        "day": [
          {
            "time": "9:30",
            "area": "Old Hakata",
            "title": "Sennen-mon gate and Tochoji",
            "text": "The wooden Fukuoka Daibutsu and a vermilion pagoda. (Photo: Gage Skidmore / CC BY-SA 4.0)",
            "photo": [
              "tochoji",
              0
            ]
          },
          {
            "time": "10:45",
            "area": "Kamikawabata",
            "title": "Kushida Shrine and its festival float",
            "text": "A decorated float stands in the grounds all year except June.",
            "photo": [
              "kushida",
              0
            ]
          },
          {
            "time": "11:45",
            "area": "Tenjin",
            "title": "Tempura for lunch",
            "text": "A set meal served piece by piece from the fryer, then the Step Garden.",
            "photo": [
              "hirao",
              0
            ]
          },
          {
            "time": "13:05",
            "area": "Castle and Ohori",
            "title": "Castle ruins and Ohori Park",
            "text": "Stone walls and turrets, a pavilion on the pond and a Japanese garden. (Photo: そらみみ / CC BY-SA 4.0)",
            "photo": [
              "ohori",
              0
            ]
          },
          {
            "time": "15:35",
            "area": "Momochi",
            "title": "Fukuoka City Museum",
            "text": "A permanent exhibition on the city’s history. (Photo: Nkmr844 / CC BY-SA 4.0)",
            "photo": [
              "museum",
              0
            ]
          },
          {
            "time": "16:40",
            "area": "Momochi",
            "title": "Sunset from Fukuoka Tower",
            "text": "Sunset around 17:10 in December. (Photo: Hirho / CC BY-SA 4.0)",
            "photo": [
              "tower",
              1
            ],
            "note": "after 19:00 in summer"
          },
          {
            "time": "18:25",
            "area": "Nakasu",
            "title": "Canal City fountain show",
            "text": "Aqua Panorama at 19:00 from November to February.",
            "photo": [
              "canal",
              0
            ]
          },
          {
            "time": "19:15",
            "area": "Nakasu",
            "title": "Riverside yatai",
            "text": "A little ramen, oden and yakitori at each. (Photo: Yoshikazu TAKADA / CC BY 2.0)",
            "photo": [
              "yatai",
              1
            ],
            "note": "last subway 0:40"
          }
        ],
        "dealsLead": "You get around by subway and Nishitetsu bus. This plan uses the subway three times (Tenjin → Ohori-koen, Ohori-koen → Nishijin, Nakasu-Kawabata → your hotel): ¥630. Only three places charge admission: the Japanese garden, the museum and Fukuoka Tower.",
        "deals": [
          {
            "name": "Subway one-day pass",
            "price": "¥640",
            "text": "Unlimited rides on all subway lines for the day. Cheaper if you also ride from a Tenjin hotel to Gion, or take four or more rides.",
            "url": "https://subway.city.fukuoka.lg.jp/fare/card/"
          },
          {
            "name": "Subway single ride (Hakata–Tenjin, Ohori-koen, Nishijin…)",
            "price": "¥210",
            "text": "IC cards work too.",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "Nishitetsu bus, Fukuoka Tower Minamiguchi → Gionmachi",
            "price": "¥260",
            "text": "Routes 306 and 312 for Hakata Station. Get off at Gionmachi for Canal City.",
            "url": "https://www.fukuokatower.co.jp/access/"
          },
          {
            "name": "Ohori Park Japanese Garden",
            "price": "¥250",
            "text": "Closed Mondays. Last entry 16:45 from October to April.",
            "url": "https://www.ohoriteien.jp/en/"
          },
          {
            "name": "Fukuoka City Museum (permanent exhibition)",
            "price": "¥200",
            "text": "Closed Mondays. Cards, e-money and QR payment accepted.",
            "url": "https://museum.city.fukuoka.jp/about/information.html"
          },
          {
            "name": "Fukuoka Tower",
            "price": "¥1,000",
            "text": "9:30–22:00 (last entry 21:30). Cards and QR payment accepted.",
            "url": "https://www.fukuokatower.co.jp/charge/"
          }
        ]
      },
      "early": {
        "kicker": "A day from Hakata or Tenjin (over to Nokonoshima)",
        "h1": "Flower fields on an island ten minutes by ferry, sunset from a seaside tower, then the riverside yatai.",
        "lead": "Nokonoshima sits in Hakata Bay. From the flower fields on its hill, the sea and Shikanoshima Island spread out beyond. Ride the subway and a bus to Meinohama and take the 10:15 ferry over. Have lunch on the island; in the afternoon, the museum at Momochi and sunset from Fukuoka Tower; at night, the Canal City fountains and the Nakasu yatai. Ferry and island bus times, the quieter winter flowers and closing days are covered up front.",
        "favName": "Flower fields on the hill",
        "favText": "Spring rapeseed, with Shikanoshima beyond. (Photo: そらみみ / CC BY-SA 4.0)",
        "favPhoto": [
          "noko",
          0
        ],
        "who": [
          "Ferries leave Meinohama at quarter past each hour and the island on the hour. ¥230 one way",
          "In bad weather, check the ferry is running before you set off",
          "Island Park admission is ¥1,500. In winter (roughly December–February) there are fewer flowers",
          "The island bus runs about once an hour, timed to the ferries",
          "The City Museum closes on Mondays (or the next weekday after a holiday)",
          "Yatai open from about 18:00. Some close in rain or on their day off"
        ],
        "dayHead": "Your day",
        "day": [
          {
            "time": "9:25",
            "area": "Hakata",
            "title": "Subway and bus to Meinohama port",
            "text": "On Saturdays, the 9:17 subway. (Photo: 320nepi / CC BY-SA 4.0)",
            "photo": [
              "meino",
              1
            ]
          },
          {
            "time": "10:15",
            "area": "Meinohama",
            "title": "Ferry to Nokonoshima",
            "text": "Ten minutes, ¥230. (Photo: そらみみ / CC BY-SA 4.0)",
            "photo": [
              "meino",
              0
            ]
          },
          {
            "time": "10:50",
            "area": "Nokonoshima",
            "title": "Flower fields on the hill",
            "text": "13 minutes on the island bus. (Photo: _steffen / CC BY-SA 2.0)",
            "photo": [
              "noko",
              1
            ]
          },
          {
            "time": "11:30",
            "area": "Nokonoshima",
            "title": "Lunch with a sea view",
            "text": "At the restaurant on the hill. The 14:14 bus back to the port. (Photo: そらみみ / CC BY-SA 4.0)",
            "photo": [
              "noko",
              4
            ],
            "note": "15:00 ferry"
          },
          {
            "time": "15:35",
            "area": "Momochi",
            "title": "Fukuoka City Museum",
            "text": "A permanent exhibition on the city’s history. (Photo: Hirho / CC BY-SA 4.0)",
            "photo": [
              "museum",
              1
            ]
          },
          {
            "time": "16:40",
            "area": "Momochi",
            "title": "Sunset from Fukuoka Tower",
            "text": "Sunset around 17:10 in December. (Photo: Hirho / CC BY-SA 4.0)",
            "photo": [
              "tower",
              1
            ],
            "note": "after 19:00 in summer"
          },
          {
            "time": "18:25",
            "area": "Nakasu",
            "title": "Canal City fountain show",
            "text": "Aqua Panorama at 19:00 from November to February.",
            "photo": [
              "canal",
              1
            ]
          },
          {
            "time": "19:15",
            "area": "Nakasu",
            "title": "Riverside yatai",
            "text": "Nakasu’s neon on the Naka River.",
            "photo": [
              "yatai",
              0
            ],
            "note": "last subway 0:40"
          }
        ],
        "dealsLead": "Getting to the island takes a subway, a bus, the ferry and the island bus: about ¥1,000 from Hakata (subway ¥300, bus ¥210, ferry ¥230, island bus ¥260).",
        "deals": [
          {
            "name": "Subway, Hakata → Meinohama",
            "price": "¥300",
            "text": "About 20 minutes. IC cards work.",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "Nishitetsu bus, Meinohama Station north exit → Noko Tosenba",
            "price": "¥210",
            "text": "Route 98, about 15 minutes.",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "City ferry, Meinohama–Noko",
            "price": "¥230",
            "text": "One way. Ticket machines take cash and cashless payment.",
            "url": "https://www.city.fukuoka.lg.jp/kowan/kyakusen/hakata-port/hyo.html"
          },
          {
            "name": "Island bus, port → Island Park",
            "price": "¥260",
            "text": "13 minutes, timed to the ferries.",
            "url": "https://nokonoshima.com/en"
          },
          {
            "name": "Nokonoshima Island Park",
            "price": "¥1,500",
            "text": "9:00–17:30, open every day.",
            "url": "https://nokonoshima.com/en"
          },
          {
            "name": "Fukuoka Tower",
            "price": "¥1,000",
            "text": "Plus the museum (¥200) and ¥260 for the bus back.",
            "url": "https://www.fukuokatower.co.jp/charge/"
          }
        ]
      }
    }
  }
};
