/* Page texts in Japanese and English.
   Toshi 個人のマップ。福岡 能古島の1日（博多駅〜天神のホテルから）。写真はすべて Wikimedia Commons（オーナーの写真はまだない）。
   コースは1つ（data/routes/nokonoshima.json）。intro の写真は [スポットの id, 写真の番号]（Wikimedia Commons の写真は撮影者とライセンスを文に書いている）。
   時刻・料金は2026年11月30日に確認（出典は data/routes/nokonoshima.json の sources）。直すときはこのファイルを直接直してよい */
window.NOKONOSHIMA_I18N = {
  ja: {
    htmlLang: "ja",
    docTitle: "福岡 能古島 Nokonoshima MAP",
    titleMain: "福岡 能古島",
    titleSub: "Nokonoshima, Fukuoka",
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
    credit: "文章：Toshi／写真：Wikimedia Commons（撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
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
    pickNote: "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。愛宕神社と渡船場と島の花畑は、どの組み合わせでも入ります。",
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
      "dealsHead": "地下鉄・バス・フェリー・入園料",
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
      "footer1": "公式サイトで確かめた情報で作ったオリジナルマップです。写真は Wikimedia Commons から借りています（撮影者とライセンスは各写真に）。",
      "kicker": "天神・博多から1日（一年中。花は春と秋）",
      "h1": "丘の上から島を見下ろして、フェリーで10分。島の花畑で海を見ながらお昼、帰りは夕方の船。",
      "lead": "博多湾に浮かぶ能古島（のこのしま）。朝は愛宕神社の丘から街と島を見下ろし、小戸公園の浜から島を眺めて、姪浜のフェリーで10分。島の港を歩いてから、丘の上ののこのしまアイランドパークへ。花畑の向こうに海と志賀島。帰りは17時の船で、冬は船の上で日が沈みます。フェリーと島のバスの時刻、冬の花の少なさも先に書いてあります。",
      "favName": "島の丘の花畑",
      "favText": "春の菜の花の向こうに志賀島。（写真：そらみみ / CC BY-SA 4.0）",
      "favPhoto": [
        "noko",
        0
      ],
      "who": [
        "愛宕神社への道は急な坂と石段。歩きやすい靴で",
        "フェリーは姪浜発が毎時15分、島からは毎時0分。片道230円",
        "天気の悪い日は、出る前にフェリーの運航状況を確認",
        "アイランドパークの入園料は1,500円。冬（12〜2月ごろ）は花が少なめ",
        "島のバスはフェリーに合わせて1時間に1本ほど",
        "能古博物館は金・土・日と祝日だけ（2月下旬〜12月中旬）"
      ],
      "day": [
        {
          "time": "10:05",
          "area": "室見",
          "title": "愛宕神社",
          "text": "街と博多湾、これから渡る島を見下ろす。（写真：Hirho / CC BY-SA 4.0）",
          "photo": [
            "atago",
            0
          ]
        },
        {
          "time": "11:25",
          "area": "小戸",
          "title": "小戸公園",
          "text": "海辺から、正面の能古島を眺める。（写真：STA3816 / CC BY-SA 4.0）",
          "photo": [
            "odo",
            0
          ]
        },
        {
          "time": "12:15",
          "area": "姪浜",
          "title": "フェリーで能古島へ",
          "text": "島まで10分、230円。（写真：そらみみ / CC BY-SA 4.0）",
          "photo": [
            "meino",
            0
          ]
        },
        {
          "time": "12:25",
          "area": "能古島",
          "title": "島の港",
          "text": "バスを待つあいだに港を歩く。（写真：そらみみ / CC BY-SA 3.0）",
          "photo": [
            "nokoport",
            0
          ]
        },
        {
          "time": "13:15",
          "area": "能古島",
          "title": "丘の上の花畑でお昼",
          "text": "島のバスで13分。海を見ながら。（写真：_steffen / CC BY-SA 2.0）",
          "photo": [
            "noko",
            1
          ]
        },
        {
          "time": "17:00",
          "area": "能古島",
          "title": "夕方の船で姪浜へ",
          "text": "冬は船の上で日が沈みます。（写真：そらみみ / CC BY-SA 4.0）",
          "photo": [
            "nokoport",
            4
          ],
          "note": "12月の日の入りは17:10ごろ"
        }
      ],
      "dealsLead": "地下鉄・バス・フェリー・島のバスを乗り継ぎます。どれも交通系ICカードか現金で（フェリーの券売機はキャッシュレスも可）。",
      "deals": [
        {
          "name": "地下鉄 天神→室見",
          "price": "260円",
          "text": "11分。博多からは300円。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "西鉄バス 愛宕下→能古渡船場",
          "price": "210円",
          "text": "9番、13分ほど。",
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
          "name": "帰り 能古渡船場→天神",
          "price": "430円",
          "text": "直通バス（平日17:16→17:56）。姪浜駅から地下鉄なら合わせて510円。",
          "url": "https://transit.yahoo.co.jp/"
        }
      ]
    }
  },
  en: {
    htmlLang: "en",
    docTitle: "Nokonoshima MAP: a day from Fukuoka",
    titleMain: "Nokonoshima",
    titleSub: "福岡 能古島",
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
    credit: "Text: Toshi / Photos: Wikimedia Commons (the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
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
    pickNote: "The places that fit the timetable are selected to start with, and suggested times assume that set. Atago Shrine, the ferry terminal and the island park are always included.",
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
      "dealsHead": "Subway, bus, ferry and admission",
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
      "footer1": "An original map with facts checked on official sites. The photos are from Wikimedia Commons (author and license on each photo).",
      "kicker": "A day from Tenjin or Hakata (all year; flowers in spring and autumn)",
      "h1": "Look down on the island from a hilltop, then ten minutes by ferry: lunch among sea-view flower fields, and back on the evening boat.",
      "lead": "Nokonoshima floats in Hakata Bay. In the morning, look down on the city and the island from Atago Shrine, see the island again from the beach at Odo Park, then take the 10-minute ferry from Meinohama. Walk around the island port and go up to Nokonoshima Island Park, where the sea and Shikanoshima lie beyond the flowers. Back on the 17:00 boat; in winter the sun sets as you cross. Ferry and island-bus times, and winter’s fewer flowers, are given up front.",
      "favName": "Flower fields on the island’s hill",
      "favText": "Shikanoshima beyond the spring rapeseed. (Photo: そらみみ / CC BY-SA 4.0)",
      "favPhoto": [
        "noko",
        0
      ],
      "who": [
        "The path to Atago Shrine is steep, with steps; wear good shoes",
        "Ferries leave Meinohama at :15 past each hour and the island on the hour; ¥230 one way",
        "On a stormy day, check the ferry before you go",
        "Island Park admission is ¥1,500; fewer flowers in winter (about Dec–Feb)",
        "The island bus runs about once an hour, timed to the ferries",
        "The Noko Museum opens Fridays, weekends and holidays only (late Feb–mid Dec)"
      ],
      "day": [
        {
          "time": "10:05",
          "area": "Muromi",
          "title": "Atago Shrine",
          "text": "The city, the bay and the island you’re about to visit. (Photo: Hirho / CC BY-SA 4.0)",
          "photo": [
            "atago",
            0
          ]
        },
        {
          "time": "11:25",
          "area": "Odo",
          "title": "Odo Park",
          "text": "The island straight ahead, from the beach. (Photo: STA3816 / CC BY-SA 4.0)",
          "photo": [
            "odo",
            0
          ]
        },
        {
          "time": "12:15",
          "area": "Meinohama",
          "title": "Ferry to Nokonoshima",
          "text": "Ten minutes, ¥230. (Photo: そらみみ / CC BY-SA 4.0)",
          "photo": [
            "meino",
            0
          ]
        },
        {
          "time": "12:25",
          "area": "Nokonoshima",
          "title": "The island port",
          "text": "A stroll while you wait for the bus. (Photo: そらみみ / CC BY-SA 3.0)",
          "photo": [
            "nokoport",
            0
          ]
        },
        {
          "time": "13:15",
          "area": "Nokonoshima",
          "title": "Lunch among the flowers",
          "text": "Thirteen minutes by island bus; sea views. (Photo: _steffen / CC BY-SA 2.0)",
          "photo": [
            "noko",
            1
          ]
        },
        {
          "time": "17:00",
          "area": "Nokonoshima",
          "title": "Evening boat to Meinohama",
          "text": "In winter the sun sets as you cross. (Photo: そらみみ / CC BY-SA 4.0)",
          "photo": [
            "nokoport",
            4
          ],
          "note": "December sunset around 17:10"
        }
      ],
      "dealsLead": "Subway, bus, ferry and island bus. All take IC cards or cash (the ferry ticket machines also take cashless payment).",
      "deals": [
        {
          "name": "Subway: Tenjin → Muromi",
          "price": "¥260",
          "text": "11 minutes; ¥300 from Hakata.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Bus: Atago-shita → Noko Tosenba",
          "price": "¥210",
          "text": "Route 9, about 13 minutes.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "City ferry Meinohama–Noko",
          "price": "¥230",
          "text": "One way. Cash or cashless at the machines.",
          "url": "https://www.city.fukuoka.lg.jp/kowan/kyakusen/hakata-port/hyo.html"
        },
        {
          "name": "Island bus: port → Island Park",
          "price": "¥260",
          "text": "13 minutes, timed to the ferries.",
          "url": "https://nokonoshima.com/access"
        },
        {
          "name": "Nokonoshima Island Park",
          "price": "¥1,500",
          "text": "9:00–17:30, open every day.",
          "url": "https://nokonoshima.com/info"
        },
        {
          "name": "Back: Noko Tosenba → Tenjin",
          "price": "¥430",
          "text": "Direct bus (weekdays 17:16 → 17:56); ¥510 via Meinohama Station and the subway.",
          "url": "https://transit.yahoo.co.jp/"
        }
      ]
    }
  }
};
