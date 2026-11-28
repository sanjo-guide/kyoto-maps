/* Page texts in Japanese and English.
   Toshi 個人のマップ。糸島の1日（博多駅〜天神のホテルから、車なし）。写真は筑前前原駅・博多駅がオーナー、ほかは Wikimedia Commons（オーナーは糸島の名所に行っていないので文章は中立）。
   コースは2つ（一覧の上のボタン）：late＝芥屋の大門と二見ヶ浦（data/routes/itoshima.json）、early＝白糸の滝と二見ヶ浦（itoshima-shiraito.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/itoshima.json の sources）。直すときはこのファイルを直接直してよい */
window.ITOSHIMA_I18N = {
  ja: {
    htmlLang: "ja",
    docTitle: "糸島 福岡から車なしで1日 Itoshima MAP",
    titleMain: "糸島",
    titleSub: "Itoshima, a car-free day from Fukuoka",
    howto: "使い方",
    allMaps: "← マップ一覧",
    home: "マップ一覧",
    tabMap: "地図",
    menu: "メニュー",
    list: "一覧",
    listHead: "スポット一覧",
    listNote: "番号は回る順番です。バスの時刻は、平日と土日祝で違うところは両方書いています。点線は順番を示す線で、実際の道ではありません。",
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
    credit: "写真・文章：Toshi（筑前前原駅と博多駅のほかは Wikimedia Commons の写真です。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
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
    pickNote: "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。博多駅・筑前前原駅・二見ヶ浦は、どの組み合わせでも入ります。",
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
    courseLate: "海の1日\n芥屋の大門と二見ヶ浦",
    courseEarly: "山と海の1日\n白糸の滝と二見ヶ浦",
    swMode: "回り方",
    intro: {
      "favLabel": "いちばんの見どころ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "電車・バス・料金",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、昭和バスの公式時刻表・各施設の公式サイト・乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "コースを選ぶ",
          "text": "一覧の上のボタンで「海の1日（芥屋の大門）」と「山と海の1日（白糸の滝）」を選べます。どちらも夕方は二見ヶ浦です。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所だけが選んであります。「行きたい」「行く」を押すと入れ替えられます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、バスの本数・季節の運休・休みの日など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "footer1": "Toshiが作った、オリジナルマップです（公式サイトなどの情報と Wikimedia Commons の写真で紹介しています。筑前前原駅と博多駅の写真はToshi）。"
    },
    introFor: {
      "late": {
        "kicker": "博多・天神から1日（車なし・一年中）",
        "h1": "海の洞窟、森の神社、白い鳥居の浜に沈む夕日。糸島の海を、電車と路線バスで。",
        "lead": "糸島（いとしま）は福岡の西隣、玄界灘に突き出た半島。玄武岩の柱が並ぶ岬の下には海の洞窟が口を開け、北の浜では白い鳥居の沖に、しめ縄で結ばれた夫婦岩が並びます。車がなくても、地下鉄からそのまま乗り入れる電車と、1時間に1本ほどの路線バスをつなげば回れます。バスの時刻、冬の牡蠣小屋、夕日のあとの帰りのバスも先に書いてあります。",
        "favName": "二見ヶ浦の白い鳥居と夫婦岩",
        "favText": "日が沈むころが、いちばんきれいな浜です。（写真：o331128 / CC BY-SA 2.0）",
        "favPhoto": [
          "futami",
          0
        ],
        "who": [
          "糸島の路線バスは1時間に1本ほど。乗る便を先に決めておきます",
          "帰りの直行バス（ウエストコーストライナー）は、平日17:31、土日祝17:36・18:36が遅い便",
          "3月中旬〜9月の平日は、日の入りより前に最終バス。夕日は冬か土日祝に",
          "芥屋の大門の遊覧船は例年3月中旬〜11月。冬は遊歩道と浜を歩きます",
          "10月〜4月は、途中の岐志（きし）漁港の牡蠣小屋でお昼もできます",
          "昭和バスの公式サイトで案内しているICカードは nimoca。小銭も用意しておくと安心"
        ],
        "dayHead": "1日の流れ",
        "day": [
          {
            "time": "8:47",
            "area": "博多",
            "title": "地下鉄からそのまま筑前前原へ",
            "text": "乗り換えなしで約40分（土曜は8:44発）。北口から9:40の芥屋線で半島の先へ。",
            "photo": [
              "maebaru",
              0
            ],
            "note": "筑前前原9:30"
          },
          {
            "time": "10:10",
            "area": "芥屋",
            "title": "芥屋の大門と遊覧船",
            "text": "玄武岩の柱と海の洞窟。遊覧船は3月中旬〜11月。（写真：水だらけのプール / CC BY-SA 4.0）",
            "photo": [
              "keya",
              0
            ]
          },
          {
            "time": "11:40",
            "area": "芥屋",
            "title": "浜を見てからお昼",
            "text": "大門公園のそばの店で海鮮のお昼（水曜休み）。（写真：STA3816 / CC BY-SA 4.0）",
            "photo": [
              "keya",
              2
            ],
            "note": "12:31のバス"
          },
          {
            "time": "12:57",
            "area": "桜井",
            "title": "櫻井神社",
            "text": "森の中の楼門と拝殿。（写真：Naokijp / CC BY-SA 4.0）",
            "photo": [
              "sakurai",
              0
            ]
          },
          {
            "time": "14:21",
            "area": "二見ヶ浦",
            "title": "白い鳥居と夫婦岩",
            "text": "浜を歩いて、カフェで休憩。（写真：STA3816 / CC BY-SA 3.0）",
            "photo": [
              "futami",
              1
            ]
          },
          {
            "time": "17:10",
            "area": "二見ヶ浦",
            "title": "夫婦岩の向こうに夕日",
            "text": "12月の日の入り。（写真：yk / CC BY-SA 3.0）",
            "photo": [
              "futami",
              4
            ],
            "note": "夏は19時台"
          },
          {
            "time": "17:31",
            "area": "帰り",
            "title": "直行バスで天神・博多へ",
            "text": "天神四丁目18:24、博多バスターミナル18:35着。土日祝は17:36・18:36発。",
            "photo": [
              "hakata",
              1
            ],
            "note": "夜は福岡で"
          }
        ],
        "dealsLead": "博多から電車とバスで合わせて3,050円（遊覧船は別）。バスに何度も乗るので、アプリ「my route」のフリーパスで安くなることがあります。",
        "deals": [
          {
            "name": "地下鉄・JR 博多→筑前前原",
            "price": "640円",
            "text": "乗り換えなし、約40分。交通系ICカード可。",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "芥屋線 前原駅北口→芥屋",
            "price": "200円",
            "text": "全区間200円。平日・土日祝とも9:40発。",
            "url": "https://www.showa-bus.jp/bus_timetable/"
          },
          {
            "name": "昭和バス 芥屋→大口・櫻井神社西口",
            "price": "570円",
            "text": "12:31の快速。大口→二見ヶ浦は240円。",
            "url": "https://www.showa-bus.jp/bus_timetable/"
          },
          {
            "name": "芥屋の大門遊覧船",
            "price": "1,000円",
            "text": "例年3月中旬〜11月、約30分。",
            "url": "https://www.crossroadfukuoka.jp/experience/12362"
          },
          {
            "name": "ウエストコーストライナー 二見ヶ浦→天神・博多",
            "price": "1,400円",
            "text": "乗り換えなしで約1時間。",
            "url": "https://www.showa-bus.jp/bus_timetable/"
          },
          {
            "name": "糸島半島 まるっと1dayフリーパス",
            "price": "2,000円",
            "text": "ウエストコーストライナーの往復つき（高速バスなしは1,000円）。my route アプリでだけ販売。乗れる路線はアプリで確認。",
            "url": "https://www.crossroadfukuoka.jp/event/16787"
          }
        ]
      },
      "early": {
        "kicker": "博多・天神から1日（車なし・山と海）",
        "h1": "山の滝でヤマメのお昼、夕方は白い鳥居の浜で夕日。",
        "lead": "糸島（いとしま）の山の中腹に落ちる白糸の滝と、北の浜の夫婦岩。午前は川沿いの遊歩道を歩いて滝へ上り、ヤマメの塩焼きでお昼。午後は森の中の櫻井神社に寄って、二見ヶ浦で日の入りを待ちます。電車と路線バスだけで回れる時間割で、冬の水曜の休み、帰りのバスも先に書いてあります。",
        "favName": "白糸の滝",
        "favText": "落差24m。川沿いの遊歩道を30分歩いて上ります。（写真：sk01 / CC BY-SA 3.0）",
        "favPhoto": [
          "shiraito",
          0
        ],
        "who": [
          "白糸の滝はバス停から歩いて上り30分。歩きやすい靴で",
          "12〜3月の水曜は、滝のそばの施設（食事処）が休み",
          "白糸行きのバスは筑前前原駅の南口から、平日10:30、土日祝9:55",
          "3月中旬〜9月の平日は、日の入りより前に最終バス。夕日は冬か土日祝に",
          "糸島の路線バスは1時間に1本ほど。乗る便を先に決めておきます",
          "昭和バスの公式サイトで案内しているICカードは nimoca。小銭も用意しておくと安心"
        ],
        "dayHead": "1日の流れ",
        "day": [
          {
            "time": "9:41",
            "area": "博多",
            "title": "地下鉄からそのまま筑前前原へ",
            "text": "乗り換えなしで約40分（土曜は9:07発）。南口から10:30（土日祝9:55）の白糸線で山へ。",
            "photo": [
              "maebaru",
              0
            ],
            "note": "筑前前原10:23"
          },
          {
            "time": "11:30",
            "area": "白糸",
            "title": "遊歩道を上って白糸の滝へ",
            "text": "落差24m。（写真：STA3816 / CC BY-SA 3.0）",
            "photo": [
              "shiraito",
              1
            ]
          },
          {
            "time": "12:15",
            "area": "白糸",
            "title": "ヤマメの塩焼きでお昼",
            "text": "滝のそばの四季の茶屋で。冬は山の上から町と海まで見えます。（写真：STA3816 / CC BY-SA 3.0）",
            "photo": [
              "shiraito",
              2
            ],
            "note": "13:57のバス"
          },
          {
            "time": "15:10",
            "area": "桜井",
            "title": "櫻井神社",
            "text": "森の中の楼門と拝殿。（写真：Naokijp / CC BY-SA 4.0）",
            "photo": [
              "sakurai",
              0
            ]
          },
          {
            "time": "16:21",
            "area": "二見ヶ浦",
            "title": "白い鳥居と夫婦岩",
            "text": "浜で日の入りを待ちます。（写真：STA3816 / CC BY-SA 3.0）",
            "photo": [
              "futami",
              1
            ]
          },
          {
            "time": "17:10",
            "area": "二見ヶ浦",
            "title": "夫婦岩の向こうに夕日",
            "text": "12月の日の入り。（写真：yk / CC BY-SA 3.0）",
            "photo": [
              "futami",
              4
            ],
            "note": "夏は19時台"
          },
          {
            "time": "17:31",
            "area": "帰り",
            "title": "直行バスで天神・博多へ",
            "text": "天神四丁目18:24、博多バスターミナル18:35着。土日祝は17:36・18:36発。",
            "photo": [
              "hakata",
              1
            ],
            "note": "夜は福岡で"
          }
        ],
        "dealsLead": "博多から電車とバスで合わせて2,880円（お昼は別）。バスに何度も乗るので、アプリ「my route」のフリーパスで安くなることがあります。",
        "deals": [
          {
            "name": "地下鉄・JR 博多→筑前前原",
            "price": "640円",
            "text": "乗り換えなし、約40分。交通系ICカード可。",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "白糸線 前原駅南口⇔白糸",
            "price": "各200円",
            "text": "全区間200円。往復で400円。",
            "url": "https://www.showa-bus.jp/bus_timetable/"
          },
          {
            "name": "野北・二見ヶ浦線 前原駅北口→大口・櫻井神社西口",
            "price": "200円",
            "text": "14:35発。大口→二見ヶ浦は240円。",
            "url": "https://www.showa-bus.jp/bus_timetable/"
          },
          {
            "name": "四季の茶屋 ヤマメの定食（梅）",
            "price": "2,400円",
            "text": "塩焼きと唐揚げ。ざるそばセット1,800円〜、丸天うどん600円も。",
            "url": "https://shiraitonotaki.jp/menu/"
          },
          {
            "name": "ウエストコーストライナー 二見ヶ浦→天神・博多",
            "price": "1,400円",
            "text": "乗り換えなしで約1時間。",
            "url": "https://www.showa-bus.jp/bus_timetable/"
          },
          {
            "name": "糸島半島 まるっと1dayフリーパス",
            "price": "2,000円",
            "text": "ウエストコーストライナーの往復つき（高速バスなしは1,000円）。my route アプリでだけ販売。乗れる路線はアプリで確認。",
            "url": "https://www.crossroadfukuoka.jp/event/16787"
          }
        ]
      }
    }
  },
  en: {
    htmlLang: "en",
    docTitle: "Itoshima MAP: a car-free day from Fukuoka",
    titleMain: "Itoshima",
    titleSub: "糸島 福岡から車なしで1日",
    howto: "How to use",
    allMaps: "← All maps",
    home: "All maps",
    tabMap: "Map",
    menu: "Menu",
    list: "Spots",
    listHead: "All spots",
    listNote: "Numbers show the order. Where bus times differ between weekdays and weekends/holidays, both are given. The dotted line shows the order, not the actual path.",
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
    credit: "Photos &amp; text: Toshi (apart from Chikuzen-Maebaru and Hakata stations, photos are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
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
    pickNote: "The places that fit the timetable are selected to start with, and suggested times assume that set. Hakata Station, Chikuzen-Maebaru Station and Futamigaura are always included.",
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
    courseLate: "The coast\nKeya no Oto and Futamigaura",
    courseEarly: "Hills and sea\nShiraito Falls and Futamigaura",
    swMode: "How to go",
    intro: {
      "favLabel": "Highlight",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "Trains, buses and fares",
      "dealsMore": "See the official site / route planner",
      "dealsNote": "Prices are for one adult, checked on 29 November 2026 on Showa Bus’s timetables, each official site and a route planner (timetables for 3 and 5 December).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a course",
          "text": "Use the buttons above the list: the coast (Keya no Oto) or hills and sea (Shiraito Falls). Both end at Futamigaura in the evening. The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "Only the places that fit the timetable are selected to start with. Tap “Want to go” or “Going” to change them."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you (how often buses run, seasonal closures, closing days) come first, with times and fares below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "footer1": "An original map by Toshi, put together from official websites and other sources, with photos from Wikimedia Commons (the photos of Chikuzen-Maebaru and Hakata stations are Toshi’s)."
    },
    introFor: {
      "late": {
        "kicker": "A day from Hakata or Tenjin (no car needed, all year)",
        "h1": "A sea cave, a shrine in the woods, and the sun going down behind a white torii. Itoshima’s coast by train and local bus.",
        "lead": "Itoshima is the peninsula just west of Fukuoka, pushing out into the Genkai Sea. A sea cave opens beneath a cape of basalt columns, and off a beach on the north shore, two rocks joined by a sacred rope stand beyond a white torii. You don’t need a car: the subway runs straight onto the train line, and local buses, about once an hour, link the rest. Bus times, the winter oyster huts and the buses back after sunset are covered up front.",
        "favName": "Futamigaura’s white torii and Meoto-iwa rocks",
        "favText": "The beach is at its best around sunset. (Photo: o331128 / CC BY-SA 2.0)",
        "favPhoto": [
          "futami",
          0
        ],
        "who": [
          "Itoshima’s buses run about once an hour. Decide which buses you will take in advance",
          "The last direct buses back (West Coast Liner) leave at 17:31 on weekdays, 17:36 and 18:36 on weekends and holidays",
          "From mid-March to September, the last weekday bus leaves before sunset. See the sunset in winter or on a weekend",
          "The Keya no Oto boat usually runs mid-March to November. In winter, walk the trail and the beach",
          "From October to April, you can have lunch at the oyster huts of Kishi port on the way",
          "Showa Bus’s website mentions nimoca as its IC card; carry some coins too"
        ],
        "dayHead": "Your day",
        "day": [
          {
            "time": "8:47",
            "area": "Hakata",
            "title": "Subway straight through to Chikuzen-Maebaru",
            "text": "No change, about 40 minutes (Saturdays 8:44). Then the 9:40 Keya line bus from the north exit.",
            "photo": [
              "maebaru",
              0
            ],
            "note": "Maebaru 9:30"
          },
          {
            "time": "10:10",
            "area": "Keya",
            "title": "Keya no Oto and the boat",
            "text": "Basalt columns and a sea cave. Boat mid-March to November. (Photo: 水だらけのプール / CC BY-SA 4.0)",
            "photo": [
              "keya",
              0
            ]
          },
          {
            "time": "11:40",
            "area": "Keya",
            "title": "The beach, then lunch",
            "text": "Seafood by the park (closed Wednesdays). (Photo: STA3816 / CC BY-SA 4.0)",
            "photo": [
              "keya",
              2
            ],
            "note": "12:31 bus"
          },
          {
            "time": "12:57",
            "area": "Sakurai",
            "title": "Sakurai Shrine",
            "text": "A gate and hall in the woods. (Photo: Naokijp / CC BY-SA 4.0)",
            "photo": [
              "sakurai",
              0
            ]
          },
          {
            "time": "14:21",
            "area": "Futamigaura",
            "title": "The white torii and the rocks",
            "text": "Walk the beach, rest in a cafe. (Photo: STA3816 / CC BY-SA 3.0)",
            "photo": [
              "futami",
              1
            ]
          },
          {
            "time": "17:10",
            "area": "Futamigaura",
            "title": "Sunset beyond the rocks",
            "text": "December sunset. (Photo: yk / CC BY-SA 3.0)",
            "photo": [
              "futami",
              4
            ],
            "note": "after 19:00 in summer"
          },
          {
            "time": "17:31",
            "area": "Back",
            "title": "Direct bus to Tenjin and Hakata",
            "text": "Tenjin 4-chome 18:24, Hakata Bus Terminal 18:35. Weekends 17:36 and 18:36.",
            "photo": [
              "hakata",
              1
            ],
            "note": "evening in the city"
          }
        ],
        "dealsLead": "Trains and buses from Hakata add up to ¥3,050 (boat extra). With this many bus rides, the free pass in the “my route” app may save money.",
        "deals": [
          {
            "name": "Subway/JR, Hakata → Chikuzen-Maebaru",
            "price": "¥640",
            "text": "No change, about 40 minutes. IC cards work.",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "Keya line, Maebaru north exit → Keya",
            "price": "¥200",
            "text": "Flat fare. 9:40 every day.",
            "url": "https://www.showa-bus.jp/bus_timetable/"
          },
          {
            "name": "Showa Bus, Keya → Oguchi/Sakurai-jinja-nishiguchi",
            "price": "¥570",
            "text": "The 12:31 rapid. Oguchi → Futamigaura ¥240.",
            "url": "https://www.showa-bus.jp/bus_timetable/"
          },
          {
            "name": "Keya no Oto boat",
            "price": "¥1,000",
            "text": "Usually mid-March to November, about 30 minutes.",
            "url": "https://www.crossroadfukuoka.jp/en/experience/12362"
          },
          {
            "name": "West Coast Liner, Futamigaura → Tenjin/Hakata",
            "price": "¥1,400",
            "text": "Direct, about an hour.",
            "url": "https://www.showa-bus.jp/bus_timetable/"
          },
          {
            "name": "Itoshima 1-day Free Pass",
            "price": "¥2,000",
            "text": "Includes a West Coast Liner round trip (¥1,000 without it). Sold only in the my route app; check there which lines it covers.",
            "url": "https://www.crossroadfukuoka.jp/event/16787"
          }
        ]
      },
      "early": {
        "kicker": "A day from Hakata or Tenjin (no car needed, hills and sea)",
        "h1": "Trout for lunch at a mountain waterfall, then sunset at a white torii by the sea.",
        "lead": "Shiraito Falls tumbles down Itoshima’s mountainside, and on the north shore stand the Meoto-iwa rocks. In the morning, walk up the stream-side trail to the falls and have grilled yamame trout for lunch. In the afternoon, stop at Sakurai Shrine in the woods and wait for sunset at Futamigaura. The timetable works with trains and local buses only, and winter Wednesday closures and the buses back are covered up front.",
        "favName": "Shiraito Falls",
        "favText": "A 24-metre drop, 30 minutes’ walk up a stream-side trail. (Photo: sk01 / CC BY-SA 3.0)",
        "favPhoto": [
          "shiraito",
          0
        ],
        "who": [
          "Shiraito Falls is a 30-minute uphill walk from the bus stop. Wear good shoes",
          "On Wednesdays from December to March, the visitor area and restaurant by the falls are closed",
          "Buses to Shiraito leave Chikuzen-Maebaru’s south exit at 10:30 on weekdays and 9:55 on weekends and holidays",
          "From mid-March to September, the last weekday bus leaves before sunset. See the sunset in winter or on a weekend",
          "Itoshima’s buses run about once an hour. Decide which buses you will take in advance",
          "Showa Bus’s website mentions nimoca as its IC card; carry some coins too"
        ],
        "dayHead": "Your day",
        "day": [
          {
            "time": "9:41",
            "area": "Hakata",
            "title": "Subway straight through to Chikuzen-Maebaru",
            "text": "No change, about 40 minutes (Saturdays 9:07). Then the 10:30 Shiraito line bus from the south exit (weekends 9:55).",
            "photo": [
              "maebaru",
              0
            ],
            "note": "Maebaru 10:23"
          },
          {
            "time": "11:30",
            "area": "Shiraito",
            "title": "Up the trail to Shiraito Falls",
            "text": "A 24-metre drop. (Photo: STA3816 / CC BY-SA 3.0)",
            "photo": [
              "shiraito",
              1
            ]
          },
          {
            "time": "12:15",
            "area": "Shiraito",
            "title": "Grilled trout for lunch",
            "text": "At Shiki no Chaya by the falls. In winter you can see down to the town and the sea. (Photo: STA3816 / CC BY-SA 3.0)",
            "photo": [
              "shiraito",
              2
            ],
            "note": "13:57 bus"
          },
          {
            "time": "15:10",
            "area": "Sakurai",
            "title": "Sakurai Shrine",
            "text": "A gate and hall in the woods. (Photo: Naokijp / CC BY-SA 4.0)",
            "photo": [
              "sakurai",
              0
            ]
          },
          {
            "time": "16:21",
            "area": "Futamigaura",
            "title": "The white torii and the rocks",
            "text": "Wait on the beach for sunset. (Photo: STA3816 / CC BY-SA 3.0)",
            "photo": [
              "futami",
              1
            ]
          },
          {
            "time": "17:10",
            "area": "Futamigaura",
            "title": "Sunset beyond the rocks",
            "text": "December sunset. (Photo: yk / CC BY-SA 3.0)",
            "photo": [
              "futami",
              4
            ],
            "note": "after 19:00 in summer"
          },
          {
            "time": "17:31",
            "area": "Back",
            "title": "Direct bus to Tenjin and Hakata",
            "text": "Tenjin 4-chome 18:24, Hakata Bus Terminal 18:35. Weekends 17:36 and 18:36.",
            "photo": [
              "hakata",
              1
            ],
            "note": "evening in the city"
          }
        ],
        "dealsLead": "Trains and buses from Hakata add up to ¥2,880 (lunch extra). With this many bus rides, the free pass in the “my route” app may save money.",
        "deals": [
          {
            "name": "Subway/JR, Hakata → Chikuzen-Maebaru",
            "price": "¥640",
            "text": "No change, about 40 minutes. IC cards work.",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "Shiraito line, Maebaru south exit ⇔ Shiraito",
            "price": "¥200 each way",
            "text": "Flat fare; ¥400 there and back.",
            "url": "https://www.showa-bus.jp/bus_timetable/"
          },
          {
            "name": "Nogita–Futamigaura line, Maebaru north exit → Oguchi/Sakurai-jinja-nishiguchi",
            "price": "¥200",
            "text": "The 14:35. Oguchi → Futamigaura ¥240.",
            "url": "https://www.showa-bus.jp/bus_timetable/"
          },
          {
            "name": "Shiki no Chaya trout set (Ume)",
            "price": "¥2,400",
            "text": "Grilled and fried yamame. Soba sets from ¥1,800, maruten udon ¥600.",
            "url": "https://shiraitonotaki.jp/menu/"
          },
          {
            "name": "West Coast Liner, Futamigaura → Tenjin/Hakata",
            "price": "¥1,400",
            "text": "Direct, about an hour.",
            "url": "https://www.showa-bus.jp/bus_timetable/"
          },
          {
            "name": "Itoshima 1-day Free Pass",
            "price": "¥2,000",
            "text": "Includes a West Coast Liner round trip (¥1,000 without it). Sold only in the my route app; check there which lines it covers.",
            "url": "https://www.crossroadfukuoka.jp/event/16787"
          }
        ]
      }
    }
  }
};
