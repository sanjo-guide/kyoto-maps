/* Page texts in Japanese and English.
   Toshi 個人のマップ。白浜の1日（白浜温泉のホテルに泊まって回る）。写真はオーナーの写真（2024年9月）と、京都大学白浜水族館・南方熊楠記念館・アドベンチャーワールド・崎の湯の1枚目は Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：late＝海と温泉をめぐる（data/routes/shirahama.json）、early＝アドベンチャーワールドの日（shirahama-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/shirahama.json の sources）。直すときはこのファイルを直接直してよい */
window.SHIRAHAMA_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "白浜の1日 白浜温泉に泊まって Shirahama MAP",
    "titleMain": "白浜の1日",
    "titleSub": "A day in Shirahama Onsen",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。明光バスの時刻は平日も土日も同じですが、一部のバスはアドベンチャーワールドの休園日に走りません。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（京都大学白浜水族館・南方熊楠記念館・アドベンチャーワールドの写真と崎の湯の1枚目は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや南紀白浜観光協会、明光バスの時刻表、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。白良浜（出発）は、どの組み合わせでも入ります。",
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
    "courseLate": "海と温泉をめぐる",
    "courseEarly": "アドベンチャー\nワールドの日",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "バス・入場料・お風呂",
      "dealsMore": "公式サイト・時刻表で見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、各施設の公式サイト・南紀白浜観光協会・明光バスの時刻表と運賃表で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "コースを選ぶ",
          "text": "一覧の上のボタンで「海と温泉をめぐる」と「アドベンチャーワールドの日」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。「行く」を押すと外せます。外したときの回り方は、スポットの中の「あなたのルートでは」に出ます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの曜日・最終入場・現金のみ・タトゥーなど、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "円月島の夕日",
      "favText": "真ん中に丸い穴のあいた島のシルエット。12月は16時50分ごろ日が沈みます（写真は2024年9月）。",
      "favPhoto": [
        "engetsu",
        0
      ],
      "dealsLead": "白浜のまちなかは明光バスで回ります（後払い、現金かICカード）。白良浜→三段壁は240円、1日乗り放題は1,100円。三段壁洞窟は1,500円、崎の湯は500円です。",
      "deals": [
        {
          "name": "明光バス 白良浜→三段壁",
          "price": "240円",
          "text": "約7分。交通系ICカード可。白浜駅→白良浜は340円。",
          "url": "https://meikobus.jp/scheduled/shirahama/"
        },
        {
          "name": "明光バス とくとくフリー乗車券",
          "price": "1,100円",
          "text": "1日乗り放題。2日券1,600円。三段壁洞窟100円引き。",
          "url": "https://meikobus.jp/scheduled/shirahama/free/"
        },
        {
          "name": "三段壁洞窟",
          "price": "1,500円",
          "text": "小学生750円。8:00〜17:00（最終入場16:50）。",
          "url": "https://sandanbeki.com/cave/"
        },
        {
          "name": "崎の湯",
          "price": "500円",
          "text": "3歳以上。タオル200円。石けん・シャンプーは使えません。",
          "url": "https://www.town.shirahama.wakayama.jp/kanko/onsen/1454046714439.html"
        },
        {
          "name": "京都大学白浜水族館",
          "price": "600円",
          "text": "現金のみ。小・中学生200円。",
          "url": "https://www.seto.kyoto-u.ac.jp/shirahama_aqua/"
        },
        {
          "name": "南方熊楠記念館",
          "price": "700円",
          "text": "小・中学生300円。木曜休み。",
          "url": "https://www.minakatakumagusu-kinenkan.jp/how_to_use/open"
        },
        {
          "name": "長生の湯",
          "price": "900円",
          "text": "10:00〜22:00、水曜休み。入口の足湯は無料。",
          "url": "https://choseinoyu.info/"
        },
        {
          "name": "アドベンチャーワールド 1日入園券",
          "price": "5,300円",
          "text": "18歳以上。65歳以上4,800円、12〜17歳4,300円、4〜11歳3,300円。",
          "url": "https://www.aws-s.com/guide/charge/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（京都大学白浜水族館・南方熊楠記念館・アドベンチャーワールドは、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "白浜温泉に泊まって（海と温泉をめぐる）",
        "h1": "海から切り立つ崖の下の洞窟、岩場の露天風呂、円月島の夕日。",
        "lead": "朝は真っ白な白良浜を歩き、バスで三段壁へ。エレベーターで崖の下の洞窟に下りると、すぐ目の前で波が砕けます。海沿いを歩いて千畳敷の岩畳へ、お昼は漁師の店で。午後は、湯船の先がすぐ太平洋という崎の湯に入り、京都大学の水族館と南方熊楠記念館へ。夕方は円月島に日が沈むのを見て、夜は木造の日帰り温泉と和歌山ラーメン。白浜温泉のホテルを9時半ごろに出て、明光バスで回ります。",
        "who": [
          "三段壁洞窟は8:00〜17:00。2026年12月8〜11日は点検で休館",
          "海鮮家千畳は月曜、南方熊楠記念館は木曜、長生の湯とめん吉は水曜が休み",
          "崎の湯は石けん・シャンプー不可。体を洗うのは夜の温泉で",
          "タトゥー：崎の湯はJNTOの記事でタトゥー可の温泉として紹介。町の案内と長生の湯・白良湯には記載なし（要確認）。足湯はだれでも",
          "水族館の入館料は現金のみ。バスは現金か交通系ICカード",
          "一部のバス（101・102系統）はアドベンチャーワールドの休園日は走りません"
        ],
        "day": [
          {
            "time": "9:30",
            "area": "白良浜",
            "title": "朝の白良浜を歩く",
            "text": "10:11のバスで三段壁へ（240円）。",
            "photo": [
              "shirarahama",
              1
            ]
          },
          {
            "time": "10:20",
            "area": "三段壁",
            "title": "崖の下の洞窟へ",
            "text": "エレベーターで地下36m。洞窟は1,500円。",
            "photo": [
              "sandanbeki",
              0
            ]
          },
          {
            "time": "11:30",
            "area": "千畳敷",
            "title": "岩畳を歩いて、お昼",
            "text": "海鮮家千畳は月曜休み。",
            "photo": [
              "senjojiki",
              0
            ]
          },
          {
            "time": "13:15",
            "area": "湯崎",
            "title": "崎の湯で海を見ながら",
            "text": "500円。石けんは使えません。（写真：ロリ / CC BY-SA 3.0）",
            "photo": [
              "sakinoyu",
              0
            ]
          },
          {
            "time": "14:45",
            "area": "臨海",
            "title": "水族館と南方熊楠記念館",
            "text": "記念館は木曜休み、入館16:30まで。（写真：pelican from Tokyo / CC BY-SA 2.0）",
            "photo": [
              "aquarium",
              1
            ]
          },
          {
            "time": "16:30",
            "area": "円月島",
            "title": "円月島の夕日",
            "text": "12月は16時50分ごろ日の入り。海沿いを歩いてバスセンターへ。",
            "photo": [
              "engetsu",
              0
            ]
          },
          {
            "time": "17:30",
            "area": "古賀浦",
            "title": "長生の湯とめん吉",
            "text": "お風呂のあと和歌山ラーメン。水曜休み。",
            "photo": [
              "chosei",
              1
            ],
            "note": "最終バス21:21"
          }
        ]
      },
      "early": {
        "kicker": "白浜温泉に泊まって（アドベンチャーワールドの日）",
        "h1": "イルカとペンギンの1日。夕方は円月島に沈む夕日を。",
        "lead": "白良浜からバスで20分、開園の10時からアドベンチャーワールドへ。イルカとクジラのライブ、サファリを走る「ケニア号」、10種のペンギン。帰りは園内のバス乗り場から、三段壁と白良浜を通るバスで円月島の前へ。日が沈むのを見て、海沿いの足湯で温まり、夜は木造の日帰り温泉と和歌山ラーメン。",
        "who": [
          "休園日は月によって違います。2026年12月は1・2・8・9・16日",
          "白良浜9:39のバス（101系統）は休園日は走りません",
          "入園は閉園の1時間前まで。当日なら再入園できます",
          "ジャイアントパンダは2025年に中国へ返還され、いまはいません",
          "長生の湯とめん吉は水曜休み",
          "長生の湯のタトゥーの決まりは公式に記載なし（要確認）。入口の足湯はだれでも"
        ],
        "day": [
          {
            "time": "9:39",
            "area": "白良浜",
            "title": "バスでアドベンチャーワールドへ",
            "text": "約20分、480円。",
            "photo": [
              "shirarahama",
              0
            ]
          },
          {
            "time": "10:00",
            "area": "アドベンチャーワールド",
            "title": "開園から",
            "text": "マリンライブの時間を先に確かめて。（写真：pelican from Tokyo / CC BY-SA 2.0）",
            "photo": [
              "aw",
              0
            ]
          },
          {
            "time": "16:10",
            "area": "アドベンチャーワールド",
            "title": "102系統のバスで円月島へ",
            "text": "臨海（円月島）16:36着。（写真：VIA MEDIA / CC BY-SA 3.0）",
            "photo": [
              "aw",
              1
            ]
          },
          {
            "time": "16:40",
            "area": "円月島",
            "title": "円月島の夕日",
            "text": "12月は16時50分ごろ日の入り。海沿いを歩いてバスセンターへ。",
            "photo": [
              "engetsu",
              0
            ]
          },
          {
            "time": "17:30",
            "area": "古賀浦",
            "title": "長生の湯とめん吉",
            "text": "お風呂のあと和歌山ラーメン。水曜休み。",
            "photo": [
              "chosei",
              1
            ],
            "note": "最終バス21:21"
          }
        ]
      }
    },
    "tattoo": "タトゥー",
    "pay": "支払い",
    "food": "食事"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "A day in Shirahama MAP: staying at Shirahama Onsen",
    "titleMain": "A day in Shirahama",
    "titleSub": "白浜の1日 白浜温泉に泊まって",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Meiko bus times are the same every day, but some buses do not run on Adventure World’s closing days. The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of the Kyoto University aquarium, the Minakata Kumagusu Museum and Adventure World, and the first photo of Saki-no-yu, are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Shirahama Tourism Association, Meiko Bus timetables and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Shirarahama (the start) is always included.",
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
    "courseLate": "Sea and hot springs",
    "courseEarly": "Adventure\nWorld day",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Buses, admission and baths",
      "dealsMore": "See official sites and timetables",
      "dealsNote": "Per adult. Checked on Nov 30, 2026 with the official sites, the Shirahama Tourism Association and Meiko Bus timetables and fare tables.",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a course",
          "text": "Use the buttons above the list: “Sea and hot springs” or “Adventure World day”. The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. Tap “Going” to drop one; how to adjust appears under “On your route” in each spot."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (closing days, last entry, cash only, tattoos) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Sunset at Engetsu Island",
      "favText": "The island with a round hole through it, in silhouette. In December the sun sets around 16:50 (photo: September 2024).",
      "favPhoto": [
        "engetsu",
        0
      ],
      "dealsLead": "Get around Shirahama on Meiko buses (pay when you get off, cash or IC card). Shirarahama → Sandanbeki is ¥240; a 1-day pass is ¥1,100. Sandanbeki Cave is ¥1,500 and Saki-no-yu ¥500.",
      "deals": [
        {
          "name": "Meiko Bus Shirarahama → Sandanbeki",
          "price": "¥240",
          "text": "About 7 minutes. IC cards OK. Shirahama Station → Shirarahama is ¥340.",
          "url": "https://meikobus.jp/scheduled/shirahama/"
        },
        {
          "name": "Meiko Bus 1-day pass",
          "price": "¥1,100",
          "text": "Unlimited rides for a day; 2-day pass ¥1,600. ¥100 off Sandanbeki Cave.",
          "url": "https://meikobus.jp/scheduled/shirahama/free/"
        },
        {
          "name": "Sandanbeki Cave",
          "price": "¥1,500",
          "text": "Primary-school children ¥750. 8:00–17:00 (last entry 16:50).",
          "url": "https://sandanbeki.com/cave/"
        },
        {
          "name": "Saki-no-yu bath",
          "price": "¥500",
          "text": "Age 3 and up. Towel ¥200. No soap or shampoo.",
          "url": "https://www.town.shirahama.wakayama.jp/kanko/onsen/1454046714439.html"
        },
        {
          "name": "Kyoto University Shirahama Aquarium",
          "price": "¥600",
          "text": "Cash only. Primary and junior high ¥200.",
          "url": "https://www.seto.kyoto-u.ac.jp/shirahama_aqua/english/hours-tickets/"
        },
        {
          "name": "Minakata Kumagusu Museum",
          "price": "¥700",
          "text": "Primary and junior high ¥300. Closed Thursdays.",
          "url": "https://www.minakatakumagusu-kinenkan.jp/how_to_use/open"
        },
        {
          "name": "Chosei-no-yu hot spring",
          "price": "¥900",
          "text": "10:00–22:00, closed Wednesdays. The footbath at the entrance is free.",
          "url": "https://choseinoyu.info/"
        },
        {
          "name": "Adventure World 1-day ticket",
          "price": "¥5,300",
          "text": "18 and over. ¥4,800 for 65+, ¥4,300 for 12–17, ¥3,300 for 4–11.",
          "url": "https://www.aws-s.com/guide/charge/"
        }
      ],
      "footer1": "An original map by Toshi (the Kyoto University aquarium, the Minakata Kumagusu Museum and Adventure World are covered from official websites and other sources, with photos from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "Staying at Shirahama Onsen (sea and hot springs)",
        "h1": "A sea cave below sheer cliffs, a bath on the rocks, and sunset behind Engetsu Island.",
        "lead": "Start with a walk on the white sand of Shirarahama, then take the bus to Sandanbeki, where a lift drops you into a cave with waves breaking right in front of you. Walk along the coast to the rock terraces of Senjojiki and have lunch at a fisherman’s restaurant. In the afternoon, soak in Saki-no-yu, where the Pacific starts at the edge of the bath, then visit the Kyoto University aquarium and the Minakata Kumagusu Museum. Watch the sun go down behind Engetsu Island and finish with a wooden hot-spring bathhouse and Wakayama ramen. Leave your Shirahama Onsen hotel around 9:30 and get around by Meiko bus.",
        "who": [
          "Sandanbeki Cave: 8:00–17:00; closed for inspection 8–11 December 2026",
          "Closed: Kaisenya Senjo on Mondays, the Minakata museum on Thursdays, Chosei-no-yu and Menkichi on Wednesdays",
          "No soap or shampoo at Saki-no-yu: wash at the evening bath",
          "Tattoos: JNTO lists Saki-no-yu as tattoo-friendly. The town, Chosei-no-yu and Shiraraya say nothing (please check). Footbaths are open to everyone",
          "The aquarium is cash only. Buses take cash or IC cards",
          "Some buses (routes 101 and 102) do not run on Adventure World’s closing days"
        ],
        "day": [
          {
            "time": "9:30",
            "area": "Shirarahama",
            "title": "Morning on the beach",
            "text": "The 10:11 bus to Sandanbeki (¥240).",
            "photo": [
              "shirarahama",
              1
            ]
          },
          {
            "time": "10:20",
            "area": "Sandanbeki",
            "title": "Down into the sea cave",
            "text": "A lift drops 36 m. Cave ¥1,500.",
            "photo": [
              "sandanbeki",
              0
            ]
          },
          {
            "time": "11:30",
            "area": "Senjojiki",
            "title": "Rock terraces, then lunch",
            "text": "Kaisenya Senjo is closed on Mondays.",
            "photo": [
              "senjojiki",
              0
            ]
          },
          {
            "time": "13:15",
            "area": "Yuzaki",
            "title": "Saki-no-yu by the sea",
            "text": "¥500. No soap. (Photo: ロリ / CC BY-SA 3.0)",
            "photo": [
              "sakinoyu",
              0
            ]
          },
          {
            "time": "14:45",
            "area": "Rinkai",
            "title": "Aquarium and the Minakata museum",
            "text": "Museum closed Thursdays; last entry 16:30. (Photo: pelican from Tokyo / CC BY-SA 2.0)",
            "photo": [
              "aquarium",
              1
            ]
          },
          {
            "time": "16:30",
            "area": "Engetsu Island",
            "title": "Sunset at Engetsu Island",
            "text": "Around 16:50 in December; then walk along the shore to the bus center.",
            "photo": [
              "engetsu",
              0
            ]
          },
          {
            "time": "17:30",
            "area": "Kogaura",
            "title": "Chosei-no-yu and Menkichi",
            "text": "A bath, then Wakayama ramen. Closed Wednesdays.",
            "photo": [
              "chosei",
              1
            ],
            "note": "Last bus 21:21"
          }
        ]
      },
      "early": {
        "kicker": "Staying at Shirahama Onsen (Adventure World day)",
        "h1": "A day of dolphins and penguins, then the sun setting behind Engetsu Island.",
        "lead": "Twenty minutes by bus from Shirarahama, Adventure World opens at 10:00: dolphin and whale shows, the Kenya-go tram through the safari, ten kinds of penguins. Leave on the bus from the park’s own stop, which runs past Sandanbeki and Shirarahama to Engetsu Island. Watch the sunset, warm your feet at a seaside footbath, and finish with a wooden hot-spring bathhouse and Wakayama ramen.",
        "who": [
          "Closing days change by month; in December 2026 the park is closed on the 1st, 2nd, 8th, 9th and 16th",
          "The 9:39 bus from Shirarahama (route 101) does not run on closing days",
          "Last entry 1 hour before closing; same-day re-entry allowed",
          "The giant pandas went back to China in 2025; there are none now",
          "Chosei-no-yu and Menkichi are closed on Wednesdays",
          "Chosei-no-yu says nothing about tattoos (please check). The footbath at its entrance is open to everyone"
        ],
        "day": [
          {
            "time": "9:39",
            "area": "Shirarahama",
            "title": "Bus to Adventure World",
            "text": "About 20 minutes, ¥480.",
            "photo": [
              "shirarahama",
              0
            ]
          },
          {
            "time": "10:00",
            "area": "Adventure World",
            "title": "In at opening time",
            "text": "Check the Marine Live times first. (Photo: pelican from Tokyo / CC BY-SA 2.0)",
            "photo": [
              "aw",
              0
            ]
          },
          {
            "time": "16:10",
            "area": "Adventure World",
            "title": "Route 102 to Engetsu Island",
            "text": "Rinkai (Engetsu Island) 16:36. (Photo: VIA MEDIA / CC BY-SA 3.0)",
            "photo": [
              "aw",
              1
            ]
          },
          {
            "time": "16:40",
            "area": "Engetsu Island",
            "title": "Sunset at Engetsu Island",
            "text": "Around 16:50 in December; then walk along the shore to the bus center.",
            "photo": [
              "engetsu",
              0
            ]
          },
          {
            "time": "17:30",
            "area": "Kogaura",
            "title": "Chosei-no-yu and Menkichi",
            "text": "A bath, then Wakayama ramen. Closed Wednesdays.",
            "photo": [
              "chosei",
              1
            ],
            "note": "Last bus 21:21"
          }
        ]
      }
    },
    "tattoo": "Tattoos",
    "pay": "Payment",
    "food": "Food"
  }
};
