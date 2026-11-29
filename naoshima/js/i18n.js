/* Page texts in Japanese and English.
   Toshi 個人のマップ。直島の1日（高松駅のまわりのホテルから船で）。写真は高松港の1枚目（オーナーの写真、2023-08-06）以外は Wikimedia Commons。
   作品が主役の写真は使っていない（ベネッセアートサイト直島の撮影の決まりが「非営利かつ私的利用」のため。赤かぼちゃの写真はオーナーの確認待ち）。
   コースは2つ（一覧の上のボタン）：late＝9:20の高速船で・夜は銭湯（data/routes/naoshima.json）、early＝8:12のフェリーで・地中美術館から（naoshima-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/naoshima.json の sources）。直すときはこのファイルを直接直してよい */
window.NAOSHIMA_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "直島の1日 高松から船で Naoshima MAP",
    "titleMain": "直島の1日",
    "titleSub": "A day on Naoshima, by boat from Takamatsu",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。船とバスの時刻は毎日同じです（土日祝も）。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（高松港の1枚目以外の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に、ベネッセアートサイト直島・四国汽船・直島町観光協会などの公式サイトで確認しました。変わることがあるので、行く前に開館カレンダーと運航状況も見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。高松港・宮浦港・帰りの船は、どの組み合わせでも入ります。",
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
    "swCourse": "行きの船",
    "courseAria": "行きの船",
    "courseLate": "9:20の高速船で\n夜は銭湯",
    "courseEarly": "8:12のフェリーで\n地中美術館から",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "船・バス・入館料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。美術館はオンラインで買ったときの料金（窓口は200〜300円高い）。2026年11月29日に各公式サイトで確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "行きの船を選ぶ",
          "text": "一覧の上のボタンで「9:20の高速船で」（本村から、夜は銭湯）と「8:12のフェリーで」（地中美術館の10:00の回から）を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は時間割どおりの場所が選んであります。地中美術館が休館の時期などは「選んで回る」で外すと、その日の回り方が出ます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、予約・休館日・最終入館など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "地中美術館",
      "favText": "地下の白い部屋で、天井からの光だけでモネの「睡蓮」を見ます。日時指定の予約制。（写真：663highland / CC BY 2.5）",
      "favPhoto": [
        "chichu",
        0
      ],
      "dealsLead": "船は片道でフェリー680円、高速船1,590円（高速船は現金のみ）。島の町営バスは1回100円、美術館エリアのシャトルバスは無料。地中美術館は平日2,500円（土日祝2,700円）で、ほかの美術館は600〜1,500円です。",
      "deals": [
        {
          "name": "フェリー 高松⇔宮浦",
          "price": "680円",
          "text": "約50〜60分。片道。",
          "url": "https://shikokukisen.com/takamatsu-miyanoura/"
        },
        {
          "name": "高速旅客船 高松⇔宮浦",
          "price": "1,590円",
          "text": "約30分。現金のみ。",
          "url": "https://shikokukisen.com/takamatsu-miyanoura/"
        },
        {
          "name": "直島町営バス",
          "price": "100円",
          "text": "1回。両替機なし。",
          "url": "https://naoshima.net/ja/access/access_from/"
        },
        {
          "name": "地中美術館",
          "price": "2,500円",
          "text": "平日・オンライン。土日祝2,700円。日時指定。",
          "url": "https://benesse-artsite.jp/art/chichu.html"
        },
        {
          "name": "ベネッセハウス ミュージアム",
          "price": "1,300円",
          "text": "ヴァレーギャラリーも。",
          "url": "https://benesse-artsite.jp/art/benessehouse-museum.html"
        },
        {
          "name": "家プロジェクト 共通チケット",
          "price": "1,200円",
          "text": "5軒（南寺・きんざは別）。",
          "url": "https://benesse-artsite.jp/art/arthouse.html"
        },
        {
          "name": "直島新美術館",
          "price": "1,500円",
          "text": "2025年開館。",
          "url": "https://benesse-artsite.jp/art/nnmoa.html"
        },
        {
          "name": "直島銭湯「I♥湯」",
          "price": "660円",
          "text": "13:00〜21:00。月曜休み。",
          "url": "https://benesse-artsite.jp/art/naoshimasento.html"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（直島は、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています。作品の撮影は個人の利用に限られているので、美術作品が主役の写真は載せていません）。"
    },
    "introFor": {
      "late": {
        "kicker": "高松から船で（9:20の高速船）",
        "h1": "古い家並みの中の作品、地下の部屋のモネ、海辺の美術館。帰りは港の銭湯で温まって、夜の船で。",
        "lead": "高松港から高速船で30分。直島の本村では、古い家の中に作品があり、地図を手に路地を歩きます。高台の新しい美術館のカフェでお昼を食べて、午後は地中美術館へ。地下の白い部屋で、天井からの光だけでモネの「睡蓮」を見ます。夕方は海を見下ろすベネッセハウス ミュージアム。宮浦港に戻ったら、大竹伸朗が手がけた銭湯で温まって、19:45の高速船で高松へ。",
        "who": [
          "地中美術館は日時指定のオンライン予約制。売り切れると当日券もありません",
          "月曜（祝日なら翌日）はほとんどの施設が休み",
          "高速船は現金のみ（1,590円）。船は予約できず先着順",
          "町営バスは100円、両替機なし。100円玉を用意",
          "2027年1月12日〜3月19日は地中美術館が休館（1月12〜18日はほぼ全館休館）",
          "直島銭湯のタトゥーの決まりは、公式に記載がありません（要確認）"
        ],
        "day": [
          {
            "time": "9:20",
            "area": "高松港",
            "title": "高速船で直島へ",
            "text": "切符は8:50から、現金のみ。（写真は29階から見た高松港）",
            "photo": [
              "takamatsuko",
              0
            ],
            "note": "宮浦9:50"
          },
          {
            "time": "10:06",
            "area": "本村",
            "title": "家プロジェクトの路地を歩く",
            "text": "お昼に閉まる家があるので午前のうちに。（写真：Fotointheworld / CC BY 4.0）",
            "photo": [
              "honmura",
              0
            ]
          },
          {
            "time": "12:40",
            "area": "本村",
            "title": "新しい美術館のカフェでお昼",
            "text": "2025年に開いた直島新美術館。（写真：Fotointheworld / CC BY 4.0）",
            "photo": [
              "newmuseum",
              0
            ]
          },
          {
            "time": "15:00",
            "area": "美術館エリア",
            "title": "地中美術館",
            "text": "予約した15:00の回で。（写真：663highland / CC BY 2.5）",
            "photo": [
              "chichu",
              0
            ]
          },
          {
            "time": "16:05",
            "area": "美術館エリア",
            "title": "海辺のベネッセハウス ミュージアム",
            "text": "21:00まで開いています。（写真：Renate Hano / CC BY-SA 4.0）",
            "photo": [
              "bhm",
              0
            ]
          },
          {
            "time": "18:10",
            "area": "宮浦港",
            "title": "港のそばの銭湯へ",
            "text": "直島銭湯「I♥湯」は21:00まで。（写真：Fotointheworld / CC BY 3.0）",
            "photo": [
              "miyanoura",
              0
            ]
          },
          {
            "time": "19:45",
            "area": "宮浦港",
            "title": "夜の高速船で高松へ",
            "text": "現金のみ。晩ごはんは高松で。（写真：663highland / CC BY 2.5）",
            "photo": [
              "kaeri",
              0
            ],
            "note": "高松20:15"
          }
        ]
      },
      "early": {
        "kicker": "高松から船で（8:12のフェリー）",
        "h1": "地中美術館の10:00の回で、自然の光だけのモネ。海辺の美術館でお昼、午後は本村の路地へ。",
        "lead": "8:12のフェリーで瀬戸内海を渡り、バスを乗り継いで地中美術館の10:00の回へ。地下に埋められた建物の中で、天井からの光だけでモネやタレルの作品を見ます。坂を下りて李禹煥美術館、海辺のベネッセハウス ミュージアムのカフェでお昼。午後は本村の古い家並みを歩いて、17:00のフェリーで高松へ。行きも帰りもフェリーで、片道680円です。",
        "who": [
          "地中美術館は10:00の回を予約（オンラインのみ。売り切れると当日券なし）",
          "月曜（祝日なら翌日）はほとんどの施設が休み、シャトルバスも運休",
          "2027年1月12日〜3月19日は地中美術館が休館。この時期は「9:20の高速船で」へ",
          "町営バスは100円、両替機なし",
          "土日祝の午後のバスは満員になりやすい。帰りは1本早いバスで",
          "船は予約できず先着順。フェリーの切符は出航40分前から"
        ],
        "day": [
          {
            "time": "8:12",
            "area": "高松港",
            "title": "フェリーで瀬戸内海を渡る",
            "text": "切符売り場は7:32から。（写真：Spaceaero2 / CC BY-SA 4.0）",
            "photo": [
              "takamatsuko",
              1
            ],
            "note": "宮浦9:02"
          },
          {
            "time": "9:06",
            "area": "宮浦港",
            "title": "町営バスとシャトルバスを乗り継ぐ",
            "text": "つつじ荘で乗り換えて、地中美術館9:32着。（写真：Fotointheworld / CC BY 3.0）",
            "photo": [
              "miyanoura",
              0
            ]
          },
          {
            "time": "10:00",
            "area": "美術館エリア",
            "title": "地中美術館",
            "text": "モネの庭をもとにした「地中の庭」も。（写真：Nissy-KITAQ / CC BY-SA 3.0）",
            "photo": [
              "chichu",
              1
            ]
          },
          {
            "time": "11:40",
            "area": "美術館エリア",
            "title": "李禹煥美術館と、海辺のミュージアムでお昼",
            "text": "ミュージアム2階のカフェで。（写真：Fotointheworld / CC BY 4.0）",
            "photo": [
              "bhm",
              1
            ]
          },
          {
            "time": "15:11",
            "area": "本村",
            "title": "家プロジェクトの路地",
            "text": "16:19のバスで港へ。（写真：Artandgeograph / CC BY-SA 4.0）",
            "photo": [
              "honmura",
              1
            ]
          },
          {
            "time": "17:00",
            "area": "宮浦港",
            "title": "フェリーで高松へ",
            "text": "赤かぼちゃを見てから。（写真：663highland / CC BY 2.5）",
            "photo": [
              "kaeri",
              0
            ],
            "note": "高松18:00"
          }
        ]
      }
    },
    "boat": "船",
    "pay": "支払い"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "A day on Naoshima MAP: by boat from Takamatsu",
    "titleMain": "A day on Naoshima",
    "titleSub": "直島の1日 高松から船で",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Boat and bus times are the same every day, weekends included. The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (all photos except the first of Takamatsu Port are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on {d} on the official websites of Benesse Art Site Naoshima, Shikoku Kisen, the Naoshima Tourism Association and others. Details change, so check the opening calendar and boat status before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Takamatsu Port, Miyanoura Port and the boat home are always included.",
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
    "swCourse": "Boat out",
    "courseAria": "Boat out",
    "courseLate": "9:20 fast boat\nbath in the evening",
    "courseEarly": "8:12 ferry\nChichu first",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Boats, buses and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Museum prices are online prices (¥200–300 more at the counter). Checked on Nov 29, 2026 on the official sites.",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose your boat",
          "text": "Use the buttons above the list: the 9:20 fast boat (Honmura first, bathhouse in the evening) or the 8:12 ferry (Chichu at 10:00 first). The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. When Chichu is closed, untick it in “Choose stops” and the map shows how to do the day without it."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (bookings, closing days, last entry) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Chichu Art Museum",
      "favText": "Monet’s Water Lilies in a white underground room lit only from above. Timed booking only. (Photo: 663highland / CC BY 2.5)",
      "favPhoto": [
        "chichu",
        0
      ],
      "dealsLead": "Boats one way: ferry ¥680, fast boat ¥1,590 (cash only). The island’s town bus is ¥100 a ride and the museum-area shuttle is free. Chichu is ¥2,500 on weekdays (¥2,700 at weekends); the other museums are ¥600–1,500.",
      "deals": [
        {
          "name": "Ferry Takamatsu ⇔ Miyanoura",
          "price": "¥680",
          "text": "About 50–60 min, one way.",
          "url": "https://shikokukisen.com/en/takamatsu-miyanoura/"
        },
        {
          "name": "Fast boat Takamatsu ⇔ Miyanoura",
          "price": "¥1,590",
          "text": "About 30 min. Cash only.",
          "url": "https://shikokukisen.com/en/takamatsu-miyanoura/"
        },
        {
          "name": "Naoshima town bus",
          "price": "¥100",
          "text": "Per ride. No change machine.",
          "url": "https://naoshima.net/en/access/access_from/"
        },
        {
          "name": "Chichu Art Museum",
          "price": "¥2,500",
          "text": "Weekdays, online. ¥2,700 at weekends. Timed booking.",
          "url": "https://benesse-artsite.jp/en/art/chichu.html"
        },
        {
          "name": "Benesse House Museum",
          "price": "¥1,300",
          "text": "Includes Valley Gallery.",
          "url": "https://benesse-artsite.jp/en/art/benessehouse-museum.html"
        },
        {
          "name": "Art House Project combined ticket",
          "price": "¥1,200",
          "text": "Five houses (Minamidera and Kinza separate).",
          "url": "https://benesse-artsite.jp/en/art/arthouse.html"
        },
        {
          "name": "Naoshima New Museum of Art",
          "price": "¥1,500",
          "text": "Opened 2025.",
          "url": "https://benesse-artsite.jp/en/art/nnmoa.html"
        },
        {
          "name": "Naoshima Bath I♥湯",
          "price": "¥660",
          "text": "13:00–21:00, closed Mondays.",
          "url": "https://benesse-artsite.jp/en/art/naoshimasento.html"
        }
      ],
      "footer1": "An original map by Toshi (Naoshima is covered from official websites and other sources, with photos from Wikimedia Commons. Photography of the artworks is limited to private use, so there are no photos of the artworks themselves)."
    },
    "introFor": {
      "late": {
        "kicker": "By boat from Takamatsu (9:20 fast boat)",
        "h1": "Art in an old village, Monet in an underground room, a museum above the sea, and a soak at the port before the night boat.",
        "lead": "Thirty minutes by fast boat from Takamatsu. In Honmura on Naoshima, the art is inside old houses, and you walk the lanes with a map. Have lunch at the café of the new museum on the hill, then go to Chichu Art Museum in the afternoon to see Monet’s Water Lilies in a white underground room lit only from above. Late afternoon, Benesse House Museum on the hill above the sea. Back at Miyanoura, warm up in the bathhouse created by Shinro Ohtake and take the 19:45 fast boat to Takamatsu.",
        "who": [
          "Chichu takes timed online bookings only; when they sell out there are no tickets at the door",
          "Almost everything closes on Mondays (the next day after a holiday)",
          "The fast boat is cash only (¥1,590); no boat reservations, first come first served",
          "The town bus is ¥100 with no change machine: carry ¥100 coins",
          "Chichu is closed 12 Jan–19 Mar 2027 (almost everything 12–18 Jan)",
          "The bathhouse’s rules say nothing about tattoos (please check)"
        ],
        "day": [
          {
            "time": "9:20",
            "area": "Takamatsu Port",
            "title": "Fast boat to Naoshima",
            "text": "Tickets from 8:50, cash only. (Photo: the port from the 29th floor.)",
            "photo": [
              "takamatsuko",
              0
            ],
            "note": "Miyanoura 9:50"
          },
          {
            "time": "10:06",
            "area": "Honmura",
            "title": "The lanes of the Art House Project",
            "text": "Some houses close at lunchtime, so go in the morning. (Photo: Fotointheworld / CC BY 4.0)",
            "photo": [
              "honmura",
              0
            ]
          },
          {
            "time": "12:40",
            "area": "Honmura",
            "title": "Lunch at the new museum’s café",
            "text": "The Naoshima New Museum of Art opened in 2025. (Photo: Fotointheworld / CC BY 4.0)",
            "photo": [
              "newmuseum",
              0
            ]
          },
          {
            "time": "15:00",
            "area": "Museum area",
            "title": "Chichu Art Museum",
            "text": "Your booked 15:00 slot. (Photo: 663highland / CC BY 2.5)",
            "photo": [
              "chichu",
              0
            ]
          },
          {
            "time": "16:05",
            "area": "Museum area",
            "title": "Benesse House Museum above the sea",
            "text": "Open until 21:00. (Photo: Renate Hano / CC BY-SA 4.0)",
            "photo": [
              "bhm",
              0
            ]
          },
          {
            "time": "18:10",
            "area": "Miyanoura",
            "title": "The bathhouse by the port",
            "text": "Naoshima Bath I♥湯 is open until 21:00. (Photo: Fotointheworld / CC BY 3.0)",
            "photo": [
              "miyanoura",
              0
            ]
          },
          {
            "time": "19:45",
            "area": "Miyanoura",
            "title": "Night fast boat to Takamatsu",
            "text": "Cash only. Dinner in Takamatsu. (Photo: 663highland / CC BY 2.5)",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Takamatsu 20:15"
          }
        ]
      },
      "early": {
        "kicker": "By boat from Takamatsu (8:12 ferry)",
        "h1": "Monet by daylight at Chichu’s 10:00 slot, lunch at the seaside museum, the old village in the afternoon.",
        "lead": "Cross the Inland Sea on the 8:12 ferry and change buses to reach Chichu Art Museum for the 10:00 slot. Inside the buried building, works by Monet and Turrell are lit only by daylight from above. Walk down to the Lee Ufan Museum and have lunch at the café of Benesse House Museum by the sea. In the afternoon, wander the old houses of Honmura and take the 17:00 ferry back to Takamatsu. Ferry both ways: ¥680 each way.",
        "who": [
          "Book Chichu’s 10:00 slot online; when it sells out there are no tickets at the door",
          "Almost everything, and the shuttle bus, stops on Mondays (the next day after a holiday)",
          "Chichu is closed 12 Jan–19 Mar 2027; use the 9:20 fast-boat course then",
          "The town bus is ¥100 with no change machine",
          "Weekend afternoon buses fill up: take the bus before the one you need",
          "No boat reservations; ferry tickets go on sale 40 minutes before departure"
        ],
        "day": [
          {
            "time": "8:12",
            "area": "Takamatsu Port",
            "title": "Across the Inland Sea by ferry",
            "text": "Ticket office opens at 7:32. (Photo: Spaceaero2 / CC BY-SA 4.0)",
            "photo": [
              "takamatsuko",
              1
            ],
            "note": "Miyanoura 9:02"
          },
          {
            "time": "9:06",
            "area": "Miyanoura",
            "title": "Town bus, then the shuttle",
            "text": "Change at Tsutsujiso; Chichu at 9:32. (Photo: Fotointheworld / CC BY 3.0)",
            "photo": [
              "miyanoura",
              0
            ]
          },
          {
            "time": "10:00",
            "area": "Museum area",
            "title": "Chichu Art Museum",
            "text": "And the Chichu Garden, modelled on Monet’s. (Photo: Nissy-KITAQ / CC BY-SA 3.0)",
            "photo": [
              "chichu",
              1
            ]
          },
          {
            "time": "11:40",
            "area": "Museum area",
            "title": "Lee Ufan Museum, then lunch by the sea",
            "text": "At the museum café on the 2nd floor. (Photo: Fotointheworld / CC BY 4.0)",
            "photo": [
              "bhm",
              1
            ]
          },
          {
            "time": "15:11",
            "area": "Honmura",
            "title": "The lanes of the Art House Project",
            "text": "Bus to the port at 16:19. (Photo: Artandgeograph / CC BY-SA 4.0)",
            "photo": [
              "honmura",
              1
            ]
          },
          {
            "time": "17:00",
            "area": "Miyanoura",
            "title": "Ferry back to Takamatsu",
            "text": "See the Red Pumpkin first. (Photo: 663highland / CC BY 2.5)",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Takamatsu 18:00"
          }
        ]
      }
    },
    "boat": "Boat",
    "pay": "Payment"
  }
};
