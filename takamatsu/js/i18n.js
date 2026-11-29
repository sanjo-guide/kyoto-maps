/* Page texts in Japanese and English.
   Toshi 個人のマップ。高松の1日（高松駅のまわりのホテルから）。写真はオーナーの写真（栗林公園 2025-04・シンボルタワー 2023-08・うどんバカ一代 2025-04/2026-09・高松駅・瓦町のアーケード）と、
   玉藻公園・四国村・屋島・赤灯台は Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：late＝9時ごろに出発・どの曜日でも（data/routes/takamatsu.json）、early＝屋島で夕日と夜景・金・土・祝前日（takamatsu-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/takamatsu.json の sources）。直すときはこのファイルを直接直してよい */
window.TAKAMATSU_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "高松の1日 栗林公園・屋島・さぬきうどん Takamatsu MAP",
    "titleMain": "高松の1日",
    "titleSub": "A day in Takamatsu",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（玉藻公園・四国村・屋島・赤灯台の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや香川県観光協会、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりの場所が全部選ばれています。行かない場所は外してください。おすすめの時間は、全部回るときの目安です。高松駅は、どの組み合わせでも入ります。",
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
    "swCourse": "コース",
    "courseAria": "コース",
    "courseLate": "9時ごろに出発",
    "courseEarly": "屋島で夕日と夜景\n金・土・祝前日",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・バス・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、各施設の公式サイト・香川県観光協会と乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "コースを選ぶ",
          "text": "一覧の上のボタンで「9時ごろに出発」（どの曜日でも）と「屋島で夕日と夜景」（金・土・祝前日）を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行かない場所を外す",
          "text": "最初は全部選んであります。「選んで回る」で行かない場所を外すと、その組み合わせのときの乗り方が出ます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの曜日・最終のバスなど、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "うどんバカ一代の釜バターうどん",
      "favText": "ゆでたての麺にバターと生卵。朝6時から開いています（写真は2025年4月）。",
      "favPhoto": [
        "bakaichi",
        0
      ],
      "dealsLead": "移動はどれも短い区間で、ことでん250〜320円、JR280円、屋島山上へのバス200円（どれも交通系ICカード可）。栗林公園500円、玉藻公園300円、四国村2,200円。シンボルタワーの展望スペースと赤灯台は無料です。",
      "deals": [
        {
          "name": "ことでん 高松築港→花園",
          "price": "250円",
          "text": "8〜9分。うどんバカ一代へ。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "ことでん 花園→栗林公園",
          "price": "250円",
          "text": "瓦町で乗り換え。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "うどんバカ一代 釜バターうどん（小）",
          "price": "590円",
          "text": "6:00〜18:00、元日だけ休み。",
          "url": "http://www.udonbakaichidai.co.jp/company.html"
        },
        {
          "name": "JR 栗林公園北口→屋島",
          "price": "280円",
          "text": "10分。1時間に1〜2本。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "屋島山上シャトルバス",
          "price": "200円",
          "text": "JR屋島駅・琴電屋島・四國村から。高松駅からの直通（土日祝など）は600円。",
          "url": "https://www.kotoden.co.jp/publichtm/bus/new/2026/yashima_shuttle7.18/index.html"
        },
        {
          "name": "ことでん 琴電屋島→瓦町",
          "price": "320円",
          "text": "16分。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "栗林公園",
          "price": "500円",
          "text": "小中学生170円。12/3・1/1・3/16は無料。",
          "url": "https://www.my-kagawa.jp/ritsuringarden/feature/ritsuringarden/guide"
        },
        {
          "name": "掬月亭のお茶席",
          "price": "800円",
          "text": "抹茶とお菓子。9:00〜16:30。",
          "url": "https://www.my-kagawa.jp/ritsuringarden/feature/ritsuringarden/foods"
        },
        {
          "name": "玉藻公園",
          "price": "300円",
          "text": "鯛のエサやりは100円。",
          "url": "https://www.my-kagawa.jp/point/285"
        },
        {
          "name": "四国村ミウゼアム",
          "price": "2,200円",
          "text": "大学生1,000円、高校・中学生600円。火曜休み。",
          "url": "https://www.shikokumura.or.jp/information/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（玉藻公園・四国村・屋島・赤灯台は、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "高松駅のまわりから（9時ごろに出発）",
        "h1": "海の水のお堀に鯛が泳ぐ城跡、松の大名庭園、平らな山の上から見る瀬戸内海。",
        "lead": "高松駅のすぐ横の玉藻公園では、お堀に瀬戸内海の水が引かれ、鯛が泳いでいます。ことでんで2駅先のうどんバカ一代で、ゆでたての麺にバターをのせた釜バターうどん。栗林公園では池と松の間を歩いて、池に面した茶室で抹茶を。午後は屋島のふもとで、四国の古い民家が並ぶ四国村へ。バスで平らな山の上に上がれば、高松の街と島々が足もとに広がります。夜は瓦町で骨付鳥を食べて、29階の夜景と、赤く光るガラスの灯台へ。",
        "who": [
          "火曜は四国村・やしまーる・一鶴が休みになりやすい",
          "屋島山上から下りるバスは、平日16:54が最終",
          "電車（JR・ことでん）も屋島のバスも、交通系ICカードで乗れます",
          "栗林公園の和船は前日までに予約できます（当日券は8:30から）",
          "うどんバカ一代は6:00〜18:00、元日だけ休み（支払い方法は要確認）",
          "直島へ行く日は「直島の1日」のマップへ"
        ],
        "day": [
          {
            "time": "8:50",
            "area": "玉藻公園",
            "title": "海の水のお堀",
            "text": "鯛にエサをやって、披雲閣の庭へ。（写真：Reggaeman / CC BY-SA 3.0）",
            "photo": [
              "tamamo",
              1
            ]
          },
          {
            "time": "9:57",
            "area": "花園",
            "title": "うどんバカ一代で釜バターうどん",
            "text": "ことでん長尾線で花園駅へ。朝6時から開いています。",
            "photo": [
              "bakaichi",
              0
            ]
          },
          {
            "time": "11:00",
            "area": "栗林公園",
            "title": "偃月橋と掬月亭",
            "text": "瓦町で乗り換えて栗林公園駅へ。茶室で抹茶を。",
            "photo": [
              "ritsurin",
              0
            ]
          },
          {
            "time": "13:10",
            "area": "屋島のふもと",
            "title": "四国村の古い民家",
            "text": "四国の古い民家が林の中に並びます。（写真：Suikotei / CC BY-SA 4.0）",
            "photo": [
              "shikokumura",
              0
            ]
          },
          {
            "time": "15:23",
            "area": "屋島山上",
            "title": "平らな山の上から瀬戸内海",
            "text": "獅子の霊巌とやしまーる。最終バスは16:54。（写真：KimonBerlin / CC BY-SA 2.0）",
            "photo": [
              "yashima",
              1
            ]
          },
          {
            "time": "17:35",
            "area": "瓦町",
            "title": "骨付鳥と、夜のアーケード",
            "text": "ことでんで瓦町へ。一鶴は火曜が休みの週が多い。",
            "photo": [
              "machi",
              0
            ]
          },
          {
            "time": "19:30",
            "area": "高松駅",
            "title": "29階の夜景",
            "text": "展望スペースは20:00まで、無料。（写真は昼）",
            "photo": [
              "symboltower",
              0
            ]
          },
          {
            "time": "20:10",
            "area": "サンポート",
            "title": "赤く光る灯台",
            "text": "防波堤の先の、ガラスの灯台。（写真：Yoshio Kohara / CC BY 3.0）",
            "photo": [
              "setoshirube",
              0
            ],
            "note": "ホテルへ"
          }
        ]
      },
      "early": {
        "kicker": "金・土・祝前日（屋島で夕日と夜景）",
        "h1": "瀬戸内海に沈む夕日を、屋島の山の上から。暗くなったら、高松の街の明かり。",
        "lead": "朝は海の水のお堀と、29階から見る港と島々。ことでんでうどんバカ一代へ行って釜バターうどん、昼は栗林公園を歩きます。午後は屋島のふもとの四国村で古い民家をめぐり、夕方にバスで山の上へ。獅子の霊巌から、島々の向こうに日が沈むのを見て、暗くなったら街の明かり。金曜・土曜・祝日の前の日だけは、夜にバスで山を下りられます。下りたら、瓦町で骨付鳥。",
        "who": [
          "山上から夜に下りるバスは金・土・祝前日だけ（18:30・19:20・20:10・21:06）",
          "日の入りは12月16:50〜17:05ごろ、6月19:10〜19:20ごろ",
          "やしまーるはこの日は21:00まで開いています（火曜休み）",
          "一鶴は土日祝は予約できず、来た順",
          "冬の山の上は風が冷たいので、上着を1枚多めに",
          "電車も屋島のバスも、交通系ICカードで乗れます"
        ],
        "day": [
          {
            "time": "9:05",
            "area": "玉藻公園",
            "title": "海の水のお堀",
            "text": "お堀の横をことでんが走ります。（写真：先従隗始 / CC0）",
            "photo": [
              "tamamo",
              0
            ]
          },
          {
            "time": "10:00",
            "area": "高松駅",
            "title": "29階から港と島々",
            "text": "無料。10:00に開きます。",
            "photo": [
              "symboltower",
              0
            ]
          },
          {
            "time": "10:45",
            "area": "花園",
            "title": "うどんバカ一代で釜バターうどん",
            "text": "お昼の混む時間の前に。",
            "photo": [
              "bakaichi",
              0
            ]
          },
          {
            "time": "11:45",
            "area": "栗林公園",
            "title": "池と松の庭",
            "text": "ひと休みは吹上亭の焼きだんごで。",
            "photo": [
              "ritsurin",
              2
            ]
          },
          {
            "time": "14:10",
            "area": "屋島のふもと",
            "title": "四国村をゆっくり",
            "text": "茅葺きの家と、石段の道。（写真：663highland / CC BY 2.5）",
            "photo": [
              "shikokumura",
              1
            ]
          },
          {
            "time": "16:35",
            "area": "屋島山上",
            "title": "獅子の霊巌で夕日",
            "text": "暗くなったら高松の夜景。18:30のバスで下ります。（写真：KimonBerlin / CC BY-SA 2.0）",
            "photo": [
              "yashima",
              1
            ]
          },
          {
            "time": "19:10",
            "area": "瓦町",
            "title": "骨付鳥で晩ごはん",
            "text": "ことでんで瓦町へ。",
            "photo": [
              "machi",
              0
            ]
          },
          {
            "time": "21:00",
            "area": "サンポート",
            "title": "赤く光る灯台",
            "text": "まだ歩けるなら。（写真：Yoshio Kohara / CC BY 3.0）",
            "photo": [
              "setoshirube",
              0
            ],
            "note": "ホテルへ"
          }
        ]
      }
    },
    "boat": "船",
    "pay": "支払い"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "A day in Takamatsu MAP: Ritsurin Garden, Yashima and Sanuki udon",
    "titleMain": "A day in Takamatsu",
    "titleSub": "高松の1日",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of Tamamo Park, Shikoku-mura, Yashima and the red lighthouse are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Kagawa Tourism Association and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "Everything on the timetable is selected to start with; untick what you’ll skip. Suggested times assume the full route. Takamatsu Station is always included.",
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
    "swCourse": "Course",
    "courseAria": "Course",
    "courseLate": "Leave around 9",
    "courseEarly": "Sunset on Yashima\nFri, Sat, eve of holidays",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, buses and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 29, 2026 with the official sites, the Kagawa Tourism Association and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a course",
          "text": "Use the buttons above the list: “Leave around 9” (any day) or “Sunset on Yashima” (Fridays, Saturdays and the day before a holiday). The timetable and numbers change."
        },
        {
          "title": "Untick what you’ll skip",
          "text": "Everything is selected to start with. Untick places in “Choose stops” and the map tells you how to get around without them."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (closing days, the last bus) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Kama-butter udon at Udon Baka Ichidai",
      "favText": "Freshly boiled noodles with butter and a raw egg. Open from 6 am (photo from April 2025).",
      "favPhoto": [
        "bakaichi",
        0
      ],
      "dealsLead": "Every hop is short: Kotoden ¥250–320, JR ¥280, the Yashima bus ¥200 (IC cards work on all of them). Ritsurin Garden ¥500, Tamamo Park ¥300, Shikoku-mura ¥2,200. The Symbol Tower viewing floor and the lighthouse are free.",
      "deals": [
        {
          "name": "Kotoden Takamatsu-Chikko → Hanazono",
          "price": "¥250",
          "text": "8–9 min, for Udon Baka Ichidai.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Kotoden Hanazono → Ritsurin-koen",
          "price": "¥250",
          "text": "Change at Kawaramachi.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Kama-butter udon (small), Udon Baka Ichidai",
          "price": "¥590",
          "text": "6:00–18:00, closed only 1 Jan.",
          "url": "http://www.udonbakaichidai.co.jp/company.html"
        },
        {
          "name": "JR Ritsurin-koen Kitaguchi → Yashima",
          "price": "¥280",
          "text": "10 min, 1–2 trains an hour.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Yashima summit shuttle bus",
          "price": "¥200",
          "text": "From JR Yashima, Kotoden-Yashima or Shikoku-mura. Direct bus from Takamatsu Station (weekends etc.) ¥600.",
          "url": "https://www.kotoden.co.jp/publichtm/bus/new/2026/yashima_shuttle7.18/index.html"
        },
        {
          "name": "Kotoden Kotoden-Yashima → Kawaramachi",
          "price": "¥320",
          "text": "16 min.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Ritsurin Garden",
          "price": "¥500",
          "text": "Children ¥170. Free on 3 Dec, 1 Jan and 16 Mar.",
          "url": "https://www.my-kagawa.jp/en/ritsurin/"
        },
        {
          "name": "Tea at Kikugetsu-tei",
          "price": "¥800",
          "text": "Matcha and a sweet, 9:00–16:30.",
          "url": "https://www.my-kagawa.jp/ritsuringarden/feature/ritsuringarden/foods"
        },
        {
          "name": "Tamamo Park",
          "price": "¥300",
          "text": "Feeding the sea bream ¥100.",
          "url": "https://www.my-kagawa.jp/point/285"
        },
        {
          "name": "Shikoku-mura Museum",
          "price": "¥2,200",
          "text": "University students ¥1,000, high/junior high ¥600. Closed Tuesdays.",
          "url": "https://www.shikokumura.or.jp/information/"
        }
      ],
      "footer1": "An original map by Toshi (Tamamo Park, Shikoku-mura, Yashima and the red lighthouse are covered from official websites and other sources, with photos from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "From Takamatsu Station (leave around 9)",
        "h1": "Sea bream in a castle moat full of seawater, a lord’s garden of pines, and the Inland Sea from a flat-topped mountain.",
        "lead": "At Tamamo Park, right next to Takamatsu Station, the castle moats are filled from the Inland Sea and sea bream swim in them. Two stops by Kotoden, Udon Baka Ichidai serves kama-butter udon, freshly boiled noodles topped with butter. In Ritsurin Garden, wander between the ponds and pines and have matcha in the tea house over the water. In the afternoon, at the foot of Yashima, walk through Shikoku-mura’s old houses. A bus takes you up the flat mountain, with the city and the islands spread out below. In the evening: roast chicken in Kawaramachi, the night view from the 29th floor and a glass lighthouse glowing red.",
        "who": [
          "Shikoku-mura, Yashimaru and Ikkaku tend to close on Tuesdays",
          "The last bus down from Yashima is 16:54 on weekdays",
          "IC cards work on JR, Kotoden and the Yashima bus",
          "Ritsurin’s boat ride can be booked up to the day before (same-day tickets from 8:30)",
          "Udon Baka Ichidai: 6:00–18:00, closed only on 1 Jan (payment methods: please check)",
          "Going to Naoshima? Use the separate Naoshima map"
        ],
        "day": [
          {
            "time": "8:50",
            "area": "Tamamo Park",
            "title": "The seawater moats",
            "text": "Feed the sea bream, then the Hiunkaku garden. (Photo: Reggaeman / CC BY-SA 3.0)",
            "photo": [
              "tamamo",
              1
            ]
          },
          {
            "time": "9:57",
            "area": "Hanazono",
            "title": "Kama-butter udon at Udon Baka Ichidai",
            "text": "Kotoden Nagao Line to Hanazono. Open from 6 am.",
            "photo": [
              "bakaichi",
              0
            ]
          },
          {
            "time": "11:00",
            "area": "Ritsurin Garden",
            "title": "Engetsu Bridge and the tea house",
            "text": "Change at Kawaramachi for Ritsurin-koen. Matcha over the pond.",
            "photo": [
              "ritsurin",
              0
            ]
          },
          {
            "time": "13:10",
            "area": "Foot of Yashima",
            "title": "The old houses of Shikoku-mura",
            "text": "Old houses from all over Shikoku in the woods. (Photo: Suikotei / CC BY-SA 4.0)",
            "photo": [
              "shikokumura",
              0
            ]
          },
          {
            "time": "15:23",
            "area": "Yashima summit",
            "title": "The Inland Sea from a flat mountain",
            "text": "Shishi-no-Reigan and Yashimaru. Last bus 16:54. (Photo: KimonBerlin / CC BY-SA 2.0)",
            "photo": [
              "yashima",
              1
            ]
          },
          {
            "time": "17:35",
            "area": "Kawaramachi",
            "title": "Roast chicken and the arcades at night",
            "text": "Kotoden to Kawaramachi. Ikkaku is often closed on Tuesdays.",
            "photo": [
              "machi",
              0
            ]
          },
          {
            "time": "19:30",
            "area": "Takamatsu Stn",
            "title": "Night view from the 29th floor",
            "text": "Free, open until 20:00. (Daytime photo.)",
            "photo": [
              "symboltower",
              0
            ]
          },
          {
            "time": "20:10",
            "area": "Sunport",
            "title": "The glowing red lighthouse",
            "text": "A glass lighthouse at the end of the breakwater. (Photo: Yoshio Kohara / CC BY 3.0)",
            "photo": [
              "setoshirube",
              0
            ],
            "note": "To your hotel"
          }
        ]
      },
      "early": {
        "kicker": "Fridays, Saturdays and days before holidays (sunset on Yashima)",
        "h1": "Watch the sun go down over the Inland Sea from the top of Yashima, then the lights of the city.",
        "lead": "Morning: the seawater moats and the port and islands from the 29th floor, then Kotoden to Udon Baka Ichidai for kama-butter udon. At midday, walk Ritsurin Garden. In the afternoon, explore the old houses of Shikoku-mura at the foot of Yashima, then take the bus to the top. From Shishi-no-Reigan the sun sets behind the islands, and after dark the city lights come on. Only on Fridays, Saturdays and the day before a holiday can you ride a bus down at night. Back in town, roast chicken in Kawaramachi.",
        "who": [
          "Evening buses down run only Fri, Sat and before holidays (18:30, 19:20, 20:10, 21:06)",
          "Sunset is about 16:50–17:05 in December and 19:10–19:20 in June",
          "Yashimaru stays open until 21:00 on these days (closed Tuesdays)",
          "Ikkaku takes no bookings at weekends: first come, first served",
          "It’s cold and windy on top in winter: bring an extra layer",
          "IC cards work on the trains and the Yashima bus"
        ],
        "day": [
          {
            "time": "9:05",
            "area": "Tamamo Park",
            "title": "The seawater moats",
            "text": "Kotoden trains run along the moat. (Photo: 先従隗始 / CC0)",
            "photo": [
              "tamamo",
              0
            ]
          },
          {
            "time": "10:00",
            "area": "Takamatsu Stn",
            "title": "The port and islands from the 29th floor",
            "text": "Free; opens at 10:00.",
            "photo": [
              "symboltower",
              0
            ]
          },
          {
            "time": "10:45",
            "area": "Hanazono",
            "title": "Kama-butter udon at Udon Baka Ichidai",
            "text": "Ahead of the lunchtime rush.",
            "photo": [
              "bakaichi",
              0
            ]
          },
          {
            "time": "11:45",
            "area": "Ritsurin Garden",
            "title": "Ponds and pines",
            "text": "Rest with grilled dango at Fukiage-tei.",
            "photo": [
              "ritsurin",
              2
            ]
          },
          {
            "time": "14:10",
            "area": "Foot of Yashima",
            "title": "Shikoku-mura at an easy pace",
            "text": "Thatched houses and stone-step paths. (Photo: 663highland / CC BY 2.5)",
            "photo": [
              "shikokumura",
              1
            ]
          },
          {
            "time": "16:35",
            "area": "Yashima summit",
            "title": "Sunset from Shishi-no-Reigan",
            "text": "City lights after dark; bus down at 18:30. (Photo: KimonBerlin / CC BY-SA 2.0)",
            "photo": [
              "yashima",
              1
            ]
          },
          {
            "time": "19:10",
            "area": "Kawaramachi",
            "title": "Roast chicken for dinner",
            "text": "Kotoden to Kawaramachi.",
            "photo": [
              "machi",
              0
            ]
          },
          {
            "time": "21:00",
            "area": "Sunport",
            "title": "The glowing red lighthouse",
            "text": "If you still have energy. (Photo: Yoshio Kohara / CC BY 3.0)",
            "photo": [
              "setoshirube",
              0
            ],
            "note": "To your hotel"
          }
        ]
      }
    },
    "boat": "Boat",
    "pay": "Payment"
  }
};
