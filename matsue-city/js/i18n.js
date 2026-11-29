/* Page texts in Japanese and English.
   Toshi 個人のマップ。松江の城下町と宍道湖の夕日（松江駅のまわりのホテルから1日）。写真はオーナーの写真（2024年9月）と Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：winter＝10〜2月（data/routes/matsue-city.json）、summer＝3〜9月（matsue-city-summer.json）。日の入りの時刻で時間割が変わる。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/matsue-city.json の sources）。直すときはこのファイルを直接直してよい */
window.MATSUE_CITY_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "松江 城下町と宍道湖の夕日 Matsue MAP",
    "titleMain": "松江 城下町と宍道湖の夕日",
    "titleSub": "Matsue: castle town & Lake Shinji sunset",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。季節（日の入りの時刻）で、時間割と順番が変わります。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（一部の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "pay": "支払い",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや松江市交通局、国立天文台の暦で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
    "unchecked": "{d}の時点で、公式サイトでは確認できなかった情報です（要確認）。行く前に最新の情報を確かめてください。",
    "checkedDate": "2026年11月30日",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。JR松江駅は、どの組み合わせでも入ります。",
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
    "swCourse": "季節（日の入り）",
    "courseAria": "季節（日の入り）",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "バス・船・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、各施設の公式サイトと松江市交通局のサイトで確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "季節を選ぶ",
          "text": "一覧の上のボタンで「10〜2月」と「3〜9月」を選べます。日の入りの時刻に合わせて、時間割と回る順番が変わります。最初は今日の日付の季節で開きます。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。喫茶きはるは「行きたい」を押すと足せます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、最終の受付や休みの曜日など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "宍道湖の夕日",
      "favText": "嫁ヶ島（よめがしま）の向こうに日が沈みます（写真：MaedaAkihiko / CC BY-SA 4.0）。",
      "favPhoto": [
        "shinjiko",
        0
      ],
      "dealsLead": "レイクラインは1回250円（1日乗車券700円）、松江城の天守は1,200円、堀川めぐりは一日乗船券2,000円。天守・武家屋敷・小泉八雲記念館の3館共通Webチケットは1,760円です。",
      "deals": [
        {
          "name": "松江城 天守",
          "price": "1,200円",
          "text": "小中学生は無料。4〜9月は18:00、10〜3月は17:00まで。",
          "url": "https://www.matsue-castle.jp/userguide/index"
        },
        {
          "name": "堀川めぐり 一日乗船券",
          "price": "2,000円",
          "text": "1周約50分。その日は何度でも乗り降りできます。",
          "url": "https://www.matsue-horikawameguri.jp/price/"
        },
        {
          "name": "レイクライン 1日乗車券",
          "price": "700円",
          "text": "1回なら250円。1日乗車券は車内では売っていません。",
          "url": "https://matsue-bus.jp/lakeline"
        },
        {
          "name": "3館共通Webチケット",
          "price": "1,760円",
          "text": "天守・武家屋敷・小泉八雲記念館。10日間有効。",
          "url": "https://www.matsue-castle.jp/userguide/index"
        },
        {
          "name": "明々庵",
          "price": "600円",
          "text": "お抹茶は干菓子つきで別に600円。",
          "url": "https://www.meimeian.jp/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（堀川めぐりの船・小泉八雲旧居・明々庵・喫茶きはる・宍道湖の夕日の一部は、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "winter": {
        "kicker": "松江駅から1日（10〜2月・日の入り17時ごろ）",
        "h1": "黒い天守から湖を見下ろし、こたつ船でお堀へ。最後は宍道湖に沈む夕日。",
        "lead": "国宝の天守に上って松江の町と宍道湖を見渡し、こたつを入れた小さな船でお堀を一周。黒い板塀の塩見縄手で出雲そばを食べて、小泉八雲が暮らした家へ。かやぶきの茶室でお抹茶をいただき、京店の古い町並みを抜けて、宍道湖の岸で嫁ヶ島の向こうに沈む夕日を待ちます。冬の日の入りは17時ごろなので、松江駅のホテルを9時に出ます。夕日のあとは駅のまわりで晩ごはん。",
        "who": [
          "堀川めぐりは10〜2月は16:00まで。明々庵のお茶も16:00まで",
          "天守と小泉八雲記念館の受付は16:30まで。天守では靴をぬぎます",
          "レイクラインの1日乗車券は車内で売っていません（駅の売店で）",
          "夕日は、日の入りの30〜40分前に岸へ。12月は16:55ごろに沈みます",
          "県立美術館は火曜休み。湖岸の芝生にはいつでも出られます",
          "レイクラインと市内のバスは交通系ICカードで乗れます"
        ],
        "day": [
          {
            "time": "9:00",
            "area": "JR松江駅",
            "title": "レイクラインでお城へ",
            "text": "1日乗車券は駅の売店で先に。",
            "photo": [
              "eki",
              0
            ],
            "note": "大手前 9:10"
          },
          {
            "time": "9:10",
            "area": "松江城",
            "title": "国宝の天守に上る",
            "text": "いちばん上から町と宍道湖。天守では靴をぬぎます。",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "11:00",
            "area": "お堀",
            "title": "こたつ船で堀川めぐり",
            "text": "低い橋では屋根が下がります（写真：Spiegel / CC BY 4.0）。",
            "photo": [
              "horikawa",
              0
            ]
          },
          {
            "time": "12:00",
            "area": "塩見縄手",
            "title": "出雲そばと武家屋敷、小泉八雲の家",
            "text": "黒い板塀と松の通り。",
            "photo": [
              "shiomi",
              0
            ]
          },
          {
            "time": "14:00",
            "area": "明々庵",
            "title": "かやぶきの茶室でお抹茶",
            "text": "お茶は16:00まで（写真：663highland / CC BY 2.5）。",
            "photo": [
              "meimeian",
              0
            ]
          },
          {
            "time": "15:00",
            "area": "京店",
            "title": "古い町並みと大橋川",
            "text": "松江大橋を渡って湖へ。",
            "photo": [
              "kyomise",
              0
            ]
          },
          {
            "time": "16:15",
            "area": "宍道湖",
            "title": "嫁ヶ島の向こうに沈む夕日",
            "text": "沈んだあとの赤い空まで（写真：MaedaAkihiko / CC BY-SA 4.0）。",
            "photo": [
              "shinjiko",
              0
            ],
            "note": "日の入り 16:55（12月）"
          }
        ]
      },
      "summer": {
        "kicker": "松江駅から1日（3〜9月・日の入り18〜19時台）",
        "h1": "黒い天守と茶室のお抹茶、午後はお堀の船。夜は宍道湖に沈む夕日。",
        "lead": "国宝の天守に上って松江の町と宍道湖を見渡し、黒い板塀の塩見縄手で出雲そばと小泉八雲の家。かやぶきの茶室でお抹茶をいただいて、午後は小さな船でお堀を一周。夏の日の入りは19時すぎ（6〜7月）なので、京店を歩いたら一度ホテルで休んで、夕方にもう一度湖へ出かけます。夕日のあとは駅のまわりで晩ごはん。",
        "who": [
          "堀川めぐりは3〜9月は17:00まで",
          "天守は4〜9月は18:00まで（3月は17:00まで）。天守では靴をぬぎます",
          "県立美術館は3〜9月、日の入りの30分後まで開いています（火曜休み）",
          "レイクラインの1日乗車券は車内で売っていません（駅の売店で）",
          "夕日のバスは、5〜8月なら松江駅17:30・18:00・18:40発",
          "レイクラインと市内のバスは交通系ICカードで乗れます"
        ],
        "day": [
          {
            "time": "9:30",
            "area": "JR松江駅",
            "title": "レイクラインでお城へ",
            "text": "朝はゆっくりで大丈夫。",
            "photo": [
              "eki",
              0
            ],
            "note": "大手前 9:40"
          },
          {
            "time": "9:40",
            "area": "松江城",
            "title": "国宝の天守に上る",
            "text": "いちばん上から町と宍道湖。",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "11:30",
            "area": "塩見縄手",
            "title": "出雲そばと武家屋敷、小泉八雲の家",
            "text": "お昼は混む前に。",
            "photo": [
              "shiomi",
              0
            ]
          },
          {
            "time": "13:40",
            "area": "明々庵",
            "title": "かやぶきの茶室でお抹茶",
            "text": "干菓子つき（写真：663highland / CC BY 2.5）。",
            "photo": [
              "meimeian",
              0
            ]
          },
          {
            "time": "15:00",
            "area": "お堀",
            "title": "午後の堀川めぐり",
            "text": "3〜9月は17:00まで（写真：Spiegel / CC BY 4.0）。",
            "photo": [
              "horikawa",
              0
            ]
          },
          {
            "time": "16:10",
            "area": "京店",
            "title": "古い町並みを歩いて、ひと休み",
            "text": "駅のほうへ戻って、ホテルで少し休憩。",
            "photo": [
              "kyomise",
              0
            ]
          },
          {
            "time": "18:40",
            "area": "宍道湖",
            "title": "嫁ヶ島の向こうに沈む夕日",
            "text": "夕日のあとは駅のまわりで晩ごはん（写真：MaedaAkihiko / CC BY-SA 4.0）。",
            "photo": [
              "shinjiko",
              0
            ],
            "note": "日の入り 19:20ごろ（6〜7月）"
          }
        ]
      }
    },
    "courseWinter": "10〜2月\n日の入り17時ごろ",
    "courseSummer": "3〜9月\n日の入り18〜19時台"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Matsue MAP: castle town & Lake Shinji sunset",
    "titleMain": "Matsue: castle town & Lake Shinji sunset",
    "titleSub": "松江 城下町と宍道湖の夕日",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. The timetable and order change with the season (the sunset time). The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (some photos are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "pay": "Payment",
    "cash": "Bring cash",
    "checked": "Checked on official websites, Matsue City Transportation and the National Astronomical Observatory’s calendar on {d}. Details can change, so please check before you go.",
    "unchecked": "Could not be confirmed on an official website as of {d}. Please check the latest information before you go.",
    "checkedDate": "Nov 30, 2026",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. JR Matsue Station is always included.",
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
    "swCourse": "Season (sunset)",
    "courseAria": "Season (sunset)",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Bus, boat and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 30, 2026 with the official websites and Matsue City Transportation.",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose the season",
          "text": "Use the buttons above the list: October–February or March–September. The timetable and order follow the sunset time. The map opens on today’s season."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. Tap “Want to go” to add the Kiharu tea room."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (last entry, closing days) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Sunset over Lake Shinji",
      "favText": "The sun goes down beyond little Yomegashima island (photo: MaedaAkihiko / CC BY-SA 4.0).",
      "favPhoto": [
        "shinjiko",
        0
      ],
      "dealsLead": "The Lake Line bus is ¥250 a ride (¥700 for a day ticket), the castle keep ¥1,200 and the moat boat ¥2,000 for a one-day ticket. A web ticket for the keep, the Samurai Residence and the Hearn museum is ¥1,760.",
      "deals": [
        {
          "name": "Matsue Castle keep",
          "price": "¥1,200",
          "text": "Free for elementary and junior-high pupils. Until 18:00 Apr–Sep, 17:00 Oct–Mar.",
          "url": "https://www.matsue-castle.jp/userguide/index"
        },
        {
          "name": "Horikawa boat, one-day ticket",
          "price": "¥2,000",
          "text": "About 50 minutes a loop; get on and off all day.",
          "url": "https://www.matsue-horikawameguri.jp/price/"
        },
        {
          "name": "Lake Line one-day ticket",
          "price": "¥700",
          "text": "¥250 a ride. The day ticket is not sold on the bus.",
          "url": "https://matsue-bus.jp/lakeline"
        },
        {
          "name": "Three-site web ticket",
          "price": "¥1,760",
          "text": "Keep, Samurai Residence and Hearn museum. Valid 10 days.",
          "url": "https://www.matsue-castle.jp/userguide/index"
        },
        {
          "name": "Meimei-an",
          "price": "¥600",
          "text": "Matcha with dry sweets is another ¥600.",
          "url": "https://www.meimeian.jp/"
        }
      ],
      "footer1": "An original map by Toshi (the moat boats, Hearn’s Former Residence, Meimei-an, Kiharu and some sunset photos are introduced with official information and photos from Wikimedia Commons)."
    },
    "introFor": {
      "winter": {
        "kicker": "A day from Matsue Station (Oct–Feb, sunset about 17:00)",
        "h1": "From the black keep to a kotatsu boat on the moat, then sunset over Lake Shinji.",
        "lead": "Climb the National Treasure keep for the view over Matsue and Lake Shinji, then go round the moat in a small boat with a heated kotatsu table. Have Izumo soba on Shiomi Nawate, a street of black board fences, and visit the house where Lafcadio Hearn lived. Take matcha in a thatched tea house, walk the old Kyomise streets, and wait on the shore of Lake Shinji for the sun to go down beyond Yomegashima. In winter the sun sets around 17:00, so leave your hotel by Matsue Station at 9:00. Dinner near the station afterwards.",
        "who": [
          "The moat boats run until 16:00 from October to February; tea at Meimei-an is also until 16:00",
          "Last entry to the keep and the Hearn museum is 16:30. Shoes off inside the keep",
          "The Lake Line day ticket is not sold on the bus (buy it at the station shop)",
          "Be on the shore 30–40 minutes before sunset; in December the sun sets about 16:55",
          "The art museum is closed on Tuesdays, but the lakeside lawn is always open",
          "IC cards work on the Lake Line and city buses"
        ],
        "day": [
          {
            "time": "9:00",
            "area": "JR Matsue Station",
            "title": "Lake Line bus to the castle",
            "text": "Buy the day ticket at the station shop first.",
            "photo": [
              "eki",
              0
            ],
            "note": "Otemae 9:10"
          },
          {
            "time": "9:10",
            "area": "Matsue Castle",
            "title": "Up the National Treasure keep",
            "text": "The town and Lake Shinji from the top. Shoes off inside.",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "11:00",
            "area": "Castle moat",
            "title": "Round the moat in a kotatsu boat",
            "text": "The roof comes down under low bridges (photo: Spiegel / CC BY 4.0).",
            "photo": [
              "horikawa",
              0
            ]
          },
          {
            "time": "12:00",
            "area": "Shiomi Nawate",
            "title": "Izumo soba, a samurai house and Hearn’s home",
            "text": "Black board fences and pines.",
            "photo": [
              "shiomi",
              0
            ]
          },
          {
            "time": "14:00",
            "area": "Meimei-an",
            "title": "Matcha in a thatched tea house",
            "text": "Tea until 16:00 (photo: 663highland / CC BY 2.5).",
            "photo": [
              "meimeian",
              0
            ]
          },
          {
            "time": "15:00",
            "area": "Kyomise",
            "title": "Old streets and the Ohashi River",
            "text": "Cross Matsue Ohashi Bridge to the lake.",
            "photo": [
              "kyomise",
              0
            ]
          },
          {
            "time": "16:15",
            "area": "Lake Shinji",
            "title": "Sunset beyond Yomegashima",
            "text": "Stay for the red sky afterwards (photo: MaedaAkihiko / CC BY-SA 4.0).",
            "photo": [
              "shinjiko",
              0
            ],
            "note": "Sunset 16:55 (Dec)"
          }
        ]
      },
      "summer": {
        "kicker": "A day from Matsue Station (Mar–Sep, sunset 18:00–19:30)",
        "h1": "The black keep, matcha in a tea house, the moat by boat, then sunset over Lake Shinji.",
        "lead": "Climb the National Treasure keep for the view over Matsue and Lake Shinji, then Izumo soba and Lafcadio Hearn’s house on Shiomi Nawate, a street of black board fences. Take matcha in a thatched tea house and go round the moat by boat in the afternoon. In June and July the sun sets after 19:00, so after walking Kyomise, rest at your hotel and head out to the lake again in the evening. Dinner near the station afterwards.",
        "who": [
          "The moat boats run until 17:00 from March to September",
          "The keep is open until 18:00 from April to September (17:00 in March). Shoes off inside",
          "From March to September the art museum stays open until 30 minutes after sunset (closed Tuesdays)",
          "The Lake Line day ticket is not sold on the bus (buy it at the station shop)",
          "Sunset buses leave Matsue Station at 17:30, 18:00 and 18:40 from May to August",
          "IC cards work on the Lake Line and city buses"
        ],
        "day": [
          {
            "time": "9:30",
            "area": "JR Matsue Station",
            "title": "Lake Line bus to the castle",
            "text": "No need to rush in the morning.",
            "photo": [
              "eki",
              0
            ],
            "note": "Otemae 9:40"
          },
          {
            "time": "9:40",
            "area": "Matsue Castle",
            "title": "Up the National Treasure keep",
            "text": "The town and Lake Shinji from the top.",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "11:30",
            "area": "Shiomi Nawate",
            "title": "Izumo soba, a samurai house and Hearn’s home",
            "text": "Lunch before the rush.",
            "photo": [
              "shiomi",
              0
            ]
          },
          {
            "time": "13:40",
            "area": "Meimei-an",
            "title": "Matcha in a thatched tea house",
            "text": "With dry sweets (photo: 663highland / CC BY 2.5).",
            "photo": [
              "meimeian",
              0
            ]
          },
          {
            "time": "15:00",
            "area": "Castle moat",
            "title": "An afternoon moat boat",
            "text": "Until 17:00 from March to September (photo: Spiegel / CC BY 4.0).",
            "photo": [
              "horikawa",
              0
            ]
          },
          {
            "time": "16:10",
            "area": "Kyomise",
            "title": "Old streets, then a rest",
            "text": "Head back towards the station and rest at your hotel.",
            "photo": [
              "kyomise",
              0
            ]
          },
          {
            "time": "18:40",
            "area": "Lake Shinji",
            "title": "Sunset beyond Yomegashima",
            "text": "Dinner near the station afterwards (photo: MaedaAkihiko / CC BY-SA 4.0).",
            "photo": [
              "shinjiko",
              0
            ],
            "note": "Sunset about 19:20 (Jun–Jul)"
          }
        ]
      }
    },
    "courseWinter": "Oct–Feb\nsunset about 17:00",
    "courseSummer": "Mar–Sep\nsunset 18:00–19:30"
  }
};
