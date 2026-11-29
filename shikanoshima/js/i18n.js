/* Page texts in Japanese and English.
   Toshi 個人のマップ。福岡 志賀島の1日（博多駅〜天神のホテルから博多ふ頭へ）。写真はすべて Wikimedia Commons（オーナーの写真はまだない）。
   コースは1つ（data/routes/shikanoshima.json）。intro の写真は [スポットの id, 写真の番号]（Wikimedia Commons の写真は撮影者とライセンスを文に書いている）。
   時刻・料金は2026年11月30日に確認（出典は data/routes/shikanoshima.json の sources）。直すときはこのファイルを直接直してよい */
window.SHIKANOSHIMA_I18N = {
  ja: {
    htmlLang: "ja",
    docTitle: "福岡 志賀島 Shikanoshima MAP",
    titleMain: "福岡 志賀島",
    titleSub: "Shikanoshima, Fukuoka",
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
    pickNote: "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。博多ふ頭と金印公園（帰りの船）は、どの組み合わせでも入ります。",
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
      "dealsHead": "バス・船・入浴",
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
      "kicker": "博多ふ頭から船で1日（一年中）",
      "h1": "船で30分、海の神の島へ。山の上の展望台から歩いて下り、海辺でお昼と温泉。帰りは夕方の船。",
      "lead": "博多ふ頭から市営渡船で30分。金印が見つかった島・志賀島（しかのしま）は、細い砂の道で九州とつながった島です。海神の総本社・志賀海神社から山道を歩いて、島でいちばん高い潮見公園の展望台へ。北の端の休暇村でサザエ丼と温泉、目の前は勝馬の海。帰りに金印が見つかった浜を歩いて、夕方の船で博多へ。船とバスの本数、温泉のタトゥーの決まりも先に書いてあります。",
      "favName": "潮見公園の展望台",
      "favText": "島でいちばん高い場所から、博多湾と海の中道を見渡す。（写真：STA3816 / CC BY-SA 3.0）",
      "favPhoto": [
        "shiomi",
        1
      ],
      "who": [
        "行きは9:40の船に。そのあとの船は昼前まで少なめです",
        "風の強い日は船が止まることがあります。運航状況は電話かInstagramで",
        "山道を歩きます。歩きやすい靴と飲み物を（島内にコンビニはありません）",
        "休暇村の温泉は第3火曜休み。タトゥーは見えないように隠せる場合だけ",
        "休暇村のレストランは電子マネー・QR決済が使えません（カードは可）",
        "平日は勝馬発のバスが12:54のあと15:20までありません"
      ],
      "day": [
        {
          "time": "9:40",
          "area": "博多ふ頭",
          "title": "市営渡船で志賀島へ",
          "text": "博多湾を30分。（写真：Nesnad / CC BY 4.0）",
          "photo": [
            "bayside",
            0
          ]
        },
        {
          "time": "10:20",
          "area": "志賀島",
          "title": "志賀海神社",
          "text": "海神の総本社。御潮井で清めてから。（写真：Saigen Jiro / CC0）",
          "photo": [
            "shikaumi",
            0
          ]
        },
        {
          "time": "11:25",
          "area": "志賀島",
          "title": "潮見公園の展望台",
          "text": "標高170m、360度の眺め。（写真：STA3816 / CC BY-SA 3.0）",
          "photo": [
            "shiomi",
            0
          ]
        },
        {
          "time": "12:40",
          "area": "勝馬",
          "title": "休暇村志賀島でお昼と温泉",
          "text": "サザエ丼と、海の見える温泉。（写真：そらみみ (Soramimi) / CC BY-SA 4.0）",
          "photo": [
            "kyuka",
            4
          ]
        },
        {
          "time": "14:20",
          "area": "勝馬",
          "title": "勝馬の海",
          "text": "潮が引くと沖の小島まで道が出ます。（写真：そらみみ (Soramimi) / CC BY-SA 4.0）",
          "photo": [
            "kyuka",
            0
          ]
        },
        {
          "time": "15:32",
          "area": "志賀島",
          "title": "金印公園",
          "text": "金印が見つかったと伝わる浜。（写真：Nesnad / CC BY 4.0）",
          "photo": [
            "kinin",
            0
          ]
        },
        {
          "time": "17:00",
          "area": "志賀島",
          "title": "夕方の船で博多へ",
          "text": "冬は船の上で日が沈みます。（写真：そらみみ / CC BY-SA 4.0）",
          "photo": [
            "bayside",
            1
          ],
          "note": "日祝は16:50の船"
        }
      ],
      "dealsLead": "博多ふ頭まではバス、島へは市営渡船。島の中は歩きと路線バスです（自転車を借りて回ることもできます）。",
      "deals": [
        {
          "name": "西鉄バス 天神→博多ふ頭",
          "price": "210円",
          "text": "90番。博多駅からは99番で260円。",
          "url": "https://www.city.fukuoka.lg.jp/kowan/kyakusen/hakata-port/qa_1.html"
        },
        {
          "name": "市営渡船 博多〜志賀島",
          "price": "680円",
          "text": "片道。自転車は430円。",
          "url": "https://www.city.fukuoka.lg.jp/kowan/kyakusen/hakata-port/hyo.html"
        },
        {
          "name": "休暇村志賀島 日帰り入浴",
          "price": "750円",
          "text": "11:00〜15:00（最終受付14:00）。第3火曜休み。",
          "url": "https://www.qkamura.or.jp/shikano/hotspring/"
        },
        {
          "name": "休暇村志賀島 サザエ丼セット",
          "price": "1,800円",
          "text": "ランチのラストオーダーは13:00（日祝13:30）。",
          "url": "https://www.qkamura.or.jp/shikano/facilities/"
        },
        {
          "name": "シカシマサイクル（自転車で回るなら）",
          "price": "3,000円",
          "text": "クロスバイク3時間。電動アシストは4,500円。",
          "url": "https://shikashima-cycle.fun/rent/"
        }
      ]
    }
  },
  en: {
    htmlLang: "en",
    docTitle: "Shikanoshima MAP: a day from Fukuoka",
    titleMain: "Shikanoshima",
    titleSub: "福岡 志賀島",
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
    pickNote: "The places that fit the timetable are selected to start with, and suggested times assume that set. Hakata Port and Kinin Park (the boat back) are always included.",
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
      "dealsHead": "Bus, boat and bath",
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
      "kicker": "A day by boat from Hakata Port (all year)",
      "h1": "Thirty minutes by boat to the island of the sea gods; down from a hilltop lookout to lunch and a hot spring by the sea, and back on the evening boat.",
      "lead": "Thirty minutes by city ferry from Hakata Port. Shikanoshima, where the Gold Seal was found, is joined to Kyushu by a narrow sand spit. From Shikaumi Shrine, head shrine of the sea gods, walk a hill path up to the Shiomi Park lookout, the island’s highest point. Lunch on turban shells and a hot-spring bath at Kyukamura on the northern tip, with Katsuma beach in front. On the way back, the shore where the Gold Seal was found, then the evening boat to Hakata. Boat and bus frequencies and the bath’s tattoo rule are given up front.",
      "favName": "Shiomi Park lookout",
      "favText": "From the island’s highest point, Hakata Bay and the sand spit. (Photo: STA3816 / CC BY-SA 3.0)",
      "favPhoto": [
        "shiomi",
        1
      ],
      "who": [
        "Catch the 9:40 boat; there are few more until midday",
        "Boats can stop in strong wind; check by phone or Instagram",
        "You walk hill paths: good shoes and drinks (there is no convenience store on the island)",
        "Kyukamura’s bath closes on the third Tuesday; tattoos only if fully covered",
        "Kyukamura’s restaurant takes cards but not e-money or QR",
        "On weekdays no bus leaves Katsuma between 12:54 and 15:20"
      ],
      "day": [
        {
          "time": "9:40",
          "area": "Hakata Port",
          "title": "City ferry to Shikanoshima",
          "text": "Thirty minutes across Hakata Bay. (Photo: Nesnad / CC BY 4.0)",
          "photo": [
            "bayside",
            0
          ]
        },
        {
          "time": "10:20",
          "area": "Shikanoshima",
          "title": "Shikaumi Shrine",
          "text": "Head shrine of the sea gods; purify with sand first. (Photo: Saigen Jiro / CC0)",
          "photo": [
            "shikaumi",
            0
          ]
        },
        {
          "time": "11:25",
          "area": "Shikanoshima",
          "title": "Shiomi Park lookout",
          "text": "170 m up, a 360-degree view. (Photo: STA3816 / CC BY-SA 3.0)",
          "photo": [
            "shiomi",
            0
          ]
        },
        {
          "time": "12:40",
          "area": "Katsuma",
          "title": "Lunch and a bath at Kyukamura",
          "text": "Turban-shell rice and a sea-view hot spring. (Photo: そらみみ (Soramimi) / CC BY-SA 4.0)",
          "photo": [
            "kyuka",
            4
          ]
        },
        {
          "time": "14:20",
          "area": "Katsuma",
          "title": "Katsuma beach",
          "text": "At low tide a path leads to the islet. (Photo: そらみみ (Soramimi) / CC BY-SA 4.0)",
          "photo": [
            "kyuka",
            0
          ]
        },
        {
          "time": "15:32",
          "area": "Shikanoshima",
          "title": "Kinin Park",
          "text": "Where the Gold Seal is said to have been found. (Photo: Nesnad / CC BY 4.0)",
          "photo": [
            "kinin",
            0
          ]
        },
        {
          "time": "17:00",
          "area": "Shikanoshima",
          "title": "Evening boat to Hakata",
          "text": "In winter the sun sets as you cross. (Photo: そらみみ / CC BY-SA 4.0)",
          "photo": [
            "bayside",
            1
          ],
          "note": "16:50 on Sundays and holidays"
        }
      ],
      "dealsLead": "A bus to Hakata Port, then the city ferry. On the island you walk and use the local bus (or rent a bike).",
      "deals": [
        {
          "name": "Bus: Tenjin → Hakata Port",
          "price": "¥210",
          "text": "Route 90; route 99 from Hakata Station, ¥260.",
          "url": "https://www.city.fukuoka.lg.jp/kowan/kyakusen/hakata-port/qa_1.html"
        },
        {
          "name": "City ferry Hakata–Shikanoshima",
          "price": "¥680",
          "text": "One way; bicycles ¥430.",
          "url": "https://www.city.fukuoka.lg.jp/kowan/kyakusen/hakata-port/hyo.html"
        },
        {
          "name": "Kyukamura day bath",
          "price": "¥750",
          "text": "11:00–15:00 (last entry 14:00). Closed third Tuesday.",
          "url": "https://www.qkamura.or.jp/shikano/hotspring/"
        },
        {
          "name": "Kyukamura sazae-don set",
          "price": "¥1,800",
          "text": "Lunch last order 13:00 (13:30 Sun/holidays).",
          "url": "https://www.qkamura.or.jp/shikano/facilities/"
        },
        {
          "name": "Shikashima Cycle (to ride instead)",
          "price": "¥3,000",
          "text": "Cross bike, 3 hours; e-bike ¥4,500.",
          "url": "https://shikashima-cycle.fun/rent/"
        }
      ]
    }
  }
};
