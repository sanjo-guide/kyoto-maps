/* Page texts in Japanese and English.
   Toshi 個人のマップ。豊岡と出石の1日（豊岡に泊まって、全但バスで回る）。写真は豊岡駅・ふれあい公設市場・Hostel Act・竹野浜・城崎温泉がオーナーの写真、
   玄武洞・コウノトリの郷・出石・永楽館・カバンストリートは Wikimedia Commons。コースは1つ（data/routes/toyooka.json）。intro の写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/toyooka.json の sources）。直すときはこのファイルを直接直してよい */
window.TOYOOKA_I18N = {
  ja: {
    htmlLang: "ja",
    docTitle: "豊岡と出石 Toyooka & Izushi MAP",
    titleMain: "豊岡と出石",
    titleSub: "Toyooka & Izushi",
    howto: "使い方",
    allMaps: "← マップ一覧",
    home: "マップ一覧",
    tabMap: "地図",
    menu: "メニュー",
    list: "一覧",
    listHead: "スポット一覧",
    listNote: "番号は回る順番です。全但バスの時刻は平日と土日祝で違うので、両方書いています。点線は順番を示す線で、実際の道ではありません。",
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
    credit: "写真・文章：Toshi（玄武洞・コウノトリの郷・出石・永楽館・カバンストリートの写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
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
    pickNote: "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。豊岡駅は、どの組み合わせでも入ります。コウノトリの郷・夜の城崎温泉・夏の竹野浜は、選んだときだけ入ります。",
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
      "dealsHead": "バス・入園・お昼",
      "dealsMore": "公式サイトで見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、全但バスの時刻表と運賃表、各施設と出石観光協会の公式サイトで確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "行きたい場所を選ぶ",
          "text": "最初は、時間割どおりに回れる場所が選んであります。「行きたい」「行く」を押すと入れ替えられます。組み合わせによって行き方が変わるところは、その場所の一言（あなたのルートでは）に書いてあります。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの曜日・支払い・最終の電車など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "時刻はめやす",
          "text": "おすすめの時間は、平日と土日祝の時刻表で組んだめやすです。全但バスは本数が少ないので、乗る前に時刻表のリンクで確かめてください。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "footer1": "Toshiが作った、オリジナルマップです（玄武洞・コウノトリの郷・出石・永楽館・カバンストリートは、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。",
      "kicker": "豊岡に泊まって、バスで1日（一年中）",
      "h1": "六角形の岩の柱が並ぶ洞、時計台の城下町で皿そば。夕方はかばんの通り、夜はのれんの市場へ。",
      "lead": "城崎温泉のひとつ手前、コウノトリとかばんの町・豊岡（とよおか）。朝は全但バスで、溶岩が六角形の柱に割れた玄武洞（げんぶどう）へ。直通のバスで「但馬の小京都」出石（いずし）に出て、小皿に盛った出石皿そばのお昼、時計台の辰鼓楼、赤い鳥居の続く城跡、明治の芝居小屋・永楽館。夕方に豊岡へ戻って、かばんの店が並ぶカバンストリート。夜は、のれんと提灯の木造アーケード・ふれあい公設市場で。泊まるなら、市場の中のゲストハウス Hostel Act がおすすめです。バスは現金だけ、休みの曜日も先に書いてあります。",
      "favName": "玄武洞",
      "favText": "約160万年前の溶岩が、冷えるときに六角形の柱に割れた崖。（写真：Hashi photo / CC BY-SA 3.0）",
      "favPhoto": [
        "genbudo",
        0
      ],
      "who": [
        "全但バスは現金だけ（ICカード不可）。小銭と千円札を",
        "バスは平日と土日祝で時刻が違います。お盆・年末年始は土日祝の時刻",
        "水曜：カバンストリートの店（Artisan Avenue）と出石家老屋敷が休み",
        "木曜：出石永楽館が休み",
        "玄武洞公園は冬に休む日があります（12/31・1/1、1月の水曜3日と2/3）",
        "夜に城崎温泉へ行くなら、豊岡へ戻る最終は城崎21:33発"
      ],
      "day": [
        {
          "time": "9:49",
          "area": "豊岡駅",
          "title": "全但バスで玄武洞へ",
          "text": "15分、370円。土日祝は10:12発。（写真：豊岡駅）",
          "photo": [
            "station",
            0
          ],
          "note": "土日祝 10:12"
        },
        {
          "time": "10:04",
          "area": "玄武洞公園",
          "title": "六角形の岩の柱",
          "text": "洞をひととおり、1時間ほど。（写真：inunami / CC BY-SA 2.0）",
          "photo": [
            "genbudo",
            1
          ]
        },
        {
          "time": "12:05",
          "area": "出石",
          "title": "皿そばのお昼",
          "text": "直通のバスで出石へ。3軒で食べくらべも。（写真：663highland / CC BY 2.5）",
          "photo": [
            "soba",
            0
          ],
          "note": "土日祝 12:30"
        },
        {
          "time": "13:00",
          "area": "出石",
          "title": "辰鼓楼と城下町",
          "text": "町のまん中の時計台。（写真：663highland / CC BY 2.5）",
          "photo": [
            "izushi",
            0
          ]
        },
        {
          "time": "13:45",
          "area": "出石",
          "title": "出石城跡と赤い鳥居",
          "text": "石段の上から町の瓦屋根。（写真：Reggaeman / CC BY-SA 3.0）",
          "photo": [
            "castle",
            1
          ]
        },
        {
          "time": "14:30",
          "area": "出石",
          "title": "永楽館",
          "text": "明治の芝居小屋の中へ。木曜休み。（写真：663highland / CC BY-SA 4.0）",
          "photo": [
            "eirakukan",
            1
          ]
        },
        {
          "time": "16:20",
          "area": "豊岡",
          "title": "カバンストリート",
          "text": "15:33のバスで豊岡へ戻って、かばんの店へ。（写真：Asturio Cantabrio / CC BY-SA 4.0）",
          "photo": [
            "caban",
            0
          ]
        },
        {
          "time": "17:30",
          "area": "豊岡",
          "title": "夜のふれあい公設市場",
          "text": "のれんの通りを歩いて、晩ごはんへ。（写真：ふれあい公設市場）",
          "photo": [
            "market",
            1
          ]
        }
      ],
      "dealsLead": "豊岡駅から出石までは全但バス（現金のみ）。玄武洞から出石へは、城崎と出石を結ぶ直通のバスが便利です。",
      "deals": [
        {
          "name": "全但バス 豊岡駅→玄武洞公園",
          "price": "370円",
          "text": "平日9:49、土日祝10:12発。",
          "url": "https://www.zentanbus.co.jp/local_bus/"
        },
        {
          "name": "全但バス 玄武洞公園→出石（直通便）",
          "price": "740円",
          "text": "平日11:08、土日祝11:40発。",
          "url": "https://www.zentanbus.co.jp/local_bus/"
        },
        {
          "name": "全但バス 出石→豊岡駅",
          "price": "630円",
          "text": "15:33・16:05・17:30発など（毎日）。",
          "url": "https://www.zentanbus.co.jp/local_bus/"
        },
        {
          "name": "玄武洞公園",
          "price": "500円",
          "text": "9:00〜17:00（16:30まで入園）。カード・電子マネー可。",
          "url": "https://genbudo-park.jp/"
        },
        {
          "name": "出石皿そば巡り 巾着セット",
          "price": "2,000円（税別）",
          "text": "3軒で1人前（3皿）ずつ。いずし観光センターで。",
          "url": "https://www.izushi.co.jp/sobameguri/"
        },
        {
          "name": "出石家老屋敷",
          "price": "200円",
          "text": "9:30〜17:00、水曜休み。",
          "url": "https://www.izushi.co.jp/karouyasiki/"
        }
      ]
    }
  },
  en: {
    htmlLang: "en",
    docTitle: "Toyooka & Izushi MAP: a day from Toyooka",
    titleMain: "Toyooka & Izushi",
    titleSub: "豊岡と出石",
    howto: "How to use",
    allMaps: "← All maps",
    home: "All maps",
    tabMap: "Map",
    menu: "Menu",
    list: "Spots",
    listHead: "All spots",
    listNote: "Numbers show the order. Zentan bus times differ between weekdays and weekends/holidays, so both are given. The dotted line shows the order, not the actual path.",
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
    credit: "Photos &amp; text: Toshi (photos of Genbudo, the stork park, Izushi, Eirakukan and Caban Street are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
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
    pickNote: "The places that fit the timetable are selected to start with, and suggested times assume that set. Toyooka Station is always included. The stork park, evening Kinosaki and Takeno beach are added only if you choose them.",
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
      "dealsHead": "Buses, admission and lunch",
      "dealsMore": "See the official site",
      "dealsNote": "Prices are for one adult, checked on 30 November 2026 against Zentan Bus’s timetables and fare tables and the official sites of each place and the Izushi tourist association.",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose your stops",
          "text": "The places that fit the timetable are selected to start with. Tap “Want to go” or “Going” to change them. Where a choice changes how you get around, the note “On your route” says so."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (closing days, payment, the last train) come first, with times and fees below."
        },
        {
          "title": "Times are a guide",
          "text": "Suggested times are built from weekday and weekend timetables. Zentan buses are infrequent, so check the timetable links before you ride."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "footer1": "An original map by Toshi (Genbudo, the stork park, Izushi, Eirakukan and Caban Street are covered from official websites and other sources, with photos from Wikimedia Commons).",
      "kicker": "A day by bus from Toyooka (all year)",
      "h1": "Caves of hexagonal rock columns and sara-soba in a clock-tower castle town; bag shops at dusk and a lantern-lit market at night.",
      "lead": "Toyooka, one stop before Kinosaki Onsen, is a town of storks and bags. In the morning a Zentan bus takes you to Genbudo, where lava cracked into hexagonal columns. A direct bus carries you on to Izushi, the “little Kyoto of Tajima”, for sara-soba on small plates, the Shinkoro clock tower, castle ruins under a tunnel of red torii and the Meiji-era Eirakukan playhouse. Back in Toyooka by late afternoon for the bag shops of Caban Street, then the Fureai market, a wooden arcade of shop curtains and lanterns. To stay the night, Hostel Act, a guesthouse inside the market, is the one to choose. Buses are cash only; closing days are listed up front.",
      "favName": "Genbudo",
      "favText": "Cliffs of lava that cracked into hexagonal columns as it cooled, about 1.6 million years ago. (Photo: Hashi photo / CC BY-SA 3.0)",
      "favPhoto": [
        "genbudo",
        0
      ],
      "who": [
        "Zentan buses are cash only (no IC cards). Carry coins and ¥1,000 notes",
        "Bus times differ on weekdays and weekends/holidays; Obon and New Year follow the weekend timetable",
        "Wednesdays: Caban Street’s Artisan Avenue and Izushi Karo Yashiki are closed",
        "Thursdays: Izushi Eirakukan is closed",
        "Genbudo Park closes on some winter days (31 Dec, 1 Jan, three Wednesdays in January and 3 Feb)",
        "If you go to Kinosaki in the evening, the last train back to Toyooka leaves at 21:33"
      ],
      "day": [
        {
          "time": "9:49",
          "area": "Toyooka Sta.",
          "title": "Bus to Genbudo",
          "text": "15 min, ¥370. 10:12 on weekends. (Photo: Toyooka Station)",
          "photo": [
            "station",
            0
          ],
          "note": "Weekends 10:12"
        },
        {
          "time": "10:04",
          "area": "Genbudo",
          "title": "Hexagonal rock columns",
          "text": "About an hour round the caves. (Photo: inunami / CC BY-SA 2.0)",
          "photo": [
            "genbudo",
            1
          ]
        },
        {
          "time": "12:05",
          "area": "Izushi",
          "title": "Sara-soba lunch",
          "text": "Direct bus to Izushi; try three shops if you like. (Photo: 663highland / CC BY 2.5)",
          "photo": [
            "soba",
            0
          ],
          "note": "Weekends 12:30"
        },
        {
          "time": "13:00",
          "area": "Izushi",
          "title": "Shinkoro and the old town",
          "text": "The clock tower in the centre of town. (Photo: 663highland / CC BY 2.5)",
          "photo": [
            "izushi",
            0
          ]
        },
        {
          "time": "13:45",
          "area": "Izushi",
          "title": "Castle ruins and red torii",
          "text": "Tiled roofs from the top of the steps. (Photo: Reggaeman / CC BY-SA 3.0)",
          "photo": [
            "castle",
            1
          ]
        },
        {
          "time": "14:30",
          "area": "Izushi",
          "title": "Eirakukan",
          "text": "Inside a Meiji-era playhouse. Closed Thursdays. (Photo: 663highland / CC BY-SA 4.0)",
          "photo": [
            "eirakukan",
            1
          ]
        },
        {
          "time": "16:20",
          "area": "Toyooka",
          "title": "Caban Street",
          "text": "The 15:33 bus back to Toyooka, then the bag shops. (Photo: Asturio Cantabrio / CC BY-SA 4.0)",
          "photo": [
            "caban",
            0
          ]
        },
        {
          "time": "17:30",
          "area": "Toyooka",
          "title": "The Fureai market at night",
          "text": "Walk the lantern-lit lane, then dinner. (Photo: the Fureai market)",
          "photo": [
            "market",
            1
          ]
        }
      ],
      "dealsLead": "Zentan buses (cash only) link Toyooka Station and Izushi. From Genbudo to Izushi, the direct bus between Kinosaki and Izushi is the easy way.",
      "deals": [
        {
          "name": "Zentan Bus: Toyooka Sta. → Genbudo-koen",
          "price": "¥370",
          "text": "9:49 weekdays, 10:12 weekends.",
          "url": "https://www.zentanbus.co.jp/local_bus/"
        },
        {
          "name": "Zentan Bus: Genbudo-koen → Izushi (direct)",
          "price": "¥740",
          "text": "11:08 weekdays, 11:40 weekends.",
          "url": "https://www.zentanbus.co.jp/local_bus/"
        },
        {
          "name": "Zentan Bus: Izushi → Toyooka Sta.",
          "price": "¥630",
          "text": "15:33, 16:05, 17:30 and others (daily).",
          "url": "https://www.zentanbus.co.jp/local_bus/"
        },
        {
          "name": "Genbudo Park",
          "price": "¥500",
          "text": "9:00–17:00 (enter by 16:30). Cards and e-money OK.",
          "url": "https://genbudo-park.jp/"
        },
        {
          "name": "Izushi sara-soba meguri set",
          "price": "¥2,000 + tax",
          "text": "One serving (3 plates) at each of 3 shops. Sold at the Izushi Tourist Center.",
          "url": "https://www.izushi.co.jp/sobameguri/"
        },
        {
          "name": "Izushi Karo Yashiki",
          "price": "¥200",
          "text": "9:30–17:00, closed Wednesdays.",
          "url": "https://www.izushi.co.jp/karouyasiki/"
        }
      ]
    }
  }
};
