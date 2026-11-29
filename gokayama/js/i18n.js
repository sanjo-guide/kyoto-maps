/* Page texts in Japanese and English.
   Toshi 個人のマップ。五箇山（相倉・菅沼）と白川郷（金沢から日帰り）。写真はすべてオーナーの写真（2024〜2026年）。
   コースは3つ（一覧の上のボタン）：late＝9時ごろ・予約なし（data/routes/gokayama.json）、early＝8:10の予約バスで朝の白川郷から（gokayama-early.json）、
   nousaku＝能作と相倉・白川郷なし（gokayama-nousaku.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/gokayama.json の sources）。直すときはこのファイルを直接直してよい */
window.GOKAYAMA_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "五箇山と白川郷 金沢から日帰り Gokayama MAP",
    "titleMain": "五箇山と白川郷",
    "titleSub": "Gokayama & Shirakawa-go, a day trip from Kanazawa",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。バスの時刻は毎日同じです（年末年始などは公式サイトで）。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや五箇山総合案内所、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。博多・天神、唐津駅とバス乗り場、帰りの電車は、どの組み合わせでも入ります。",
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
    "courseLate": "9時ごろ\n予約なし",
    "courseEarly": "8:10の\n予約バス",
    "swMode": "回り方",
    "courseNousaku": "能作と相倉\n白川郷なし",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・バス・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、加越能バス・北陸鉄道・各施設の公式サイトと乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "コースを選ぶ",
          "text": "一覧の上のボタンで「9時ごろ・予約なし」「8:10の予約バスで朝の白川郷から」「能作と相倉（白川郷なし）」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "バスの時刻を先に見る",
          "text": "五箇山と白川郷の間は世界遺産バスだけが頼りです。2番目のスポット（新高岡駅と世界遺産バス）に、行きと帰りの時刻、運賃、フリーきっぷをまとめています。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、最終バス・予約・支払い方法など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "相倉の撮影スポットからの眺め",
      "favText": "段々畑の上から見下ろす相倉の集落（2026年11月）。バス停から歩いて10分ほどです。",
      "favPhoto": [
        "ainokura",
        0
      ],
      "dealsLead": "金沢→新高岡は新幹線で1,560円。世界遺産バスは新高岡から白川郷まで2,000円で、3つの集落を回るなら2日間乗り放題のフリーきっぷ（4,000円）のほうが安くなります。集落は無料で歩けます。",
      "deals": [
        {
          "name": "北陸新幹線 金沢→新高岡",
          "price": "1,560円",
          "text": "自由席。13〜14分。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "世界遺産バス 五箇山・白川郷フリーきっぷ",
          "price": "4,000円",
          "text": "高岡駅前・新高岡〜白川郷が2日間乗り放題。新高岡駅観光交流センターやコンビニで。",
          "url": "https://www.kaetsunou.co.jp/regular/sekaiisan"
        },
        {
          "name": "世界遺産バス 新高岡→白川郷",
          "price": "2,000円",
          "text": "相倉口まで1,100円、菅沼まで1,300円。現金かタッチ決済。",
          "url": "https://www.kaetsunou.co.jp/regular/sekaiisan"
        },
        {
          "name": "高速バス 金沢駅西口→白川郷",
          "price": "2,800円",
          "text": "予約制。8:10発で9:25着。",
          "url": "https://www.hokutetsu.co.jp/highway-bus/takayama/"
        },
        {
          "name": "菅沼 塩硝の館・五箇山民俗館",
          "price": "400円",
          "text": "2館共通券。小中学生200円。",
          "url": "https://suganuma.info/spot/see"
        },
        {
          "name": "能作 鋳物製作体験",
          "price": "1,100円〜",
          "text": "30分コースの箸置1個。90分コースのぐい呑は4,950円。工場見学は無料。",
          "url": "https://www.nousaku.co.jp/factory/imono/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです。写真はすべて、実際に行ったときに撮ったものです。"
    },
    "introFor": {
      "late": {
        "kicker": "金沢から日帰り（9時ごろに出発・予約なし）",
        "h1": "雪の白川郷も、秋の相倉も。合掌造りの集落を3つ、1日で回る。",
        "lead": "展望台から見下ろす白川郷の家並み、川の曲がり角にある小さな菅沼、山に囲まれた段々畑の相倉。白川郷は有名なぶん人も多いので、昼に白川郷、人が減る午後に五箇山の2つへ。金沢から新幹線で13分の新高岡で、予約のいらない世界遺産バスに乗ります。最終バスで18時台に金沢へ戻り、夜は金沢駅で海鮮を。",
        "who": [
          "世界遺産バスは予約なしで乗れます。支払いは現金かクレジットカードのタッチ決済",
          "3つの集落を回るなら、2日間乗り放題のフリーきっぷ（4,000円）のほうが安い",
          "最終バスは菅沼16:31、相倉口16:45。乗り遅れると帰る手段がありません",
          "白川郷の展望台へのシャトルバスは12時台に運休。歩いて上ると15〜20分",
          "冬（12〜3月）は雪道。滑りにくい靴で。日の入りは16時半ごろ",
          "集落は人が暮らす場所。田畑・軒下に入らない、日没後に歩き回らない"
        ],
        "day": [
          {
            "time": "9:17",
            "area": "金沢",
            "title": "新幹線で新高岡へ",
            "text": "13分。新高岡駅9:50発の世界遺産バス（4番のりば）へ。",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "新高岡9:30"
          },
          {
            "time": "9:50",
            "area": "新高岡",
            "title": "世界遺産バスで山の中へ",
            "text": "相倉・菅沼を通り過ぎて、先に白川郷へ。",
            "photo": [
              "shintakaoka",
              0
            ],
            "note": "白川郷11:45"
          },
          {
            "time": "12:00",
            "area": "白川郷",
            "title": "展望台から見下ろす",
            "text": "昼どきは歩いて上ります（15〜20分）。",
            "photo": [
              "tenbodai",
              0
            ]
          },
          {
            "time": "12:40",
            "area": "白川郷",
            "title": "お昼と集落歩き",
            "text": "13:50のバスで五箇山へ。",
            "photo": [
              "shirakawa",
              1
            ]
          },
          {
            "time": "14:21",
            "area": "五箇山",
            "title": "小さな菅沼",
            "text": "塩硝の館と民俗館。15:16のバスで相倉へ。",
            "photo": [
              "suganuma",
              0
            ]
          },
          {
            "time": "15:30",
            "area": "五箇山",
            "title": "相倉の全景",
            "text": "撮影スポットへ上って、夕方の集落を。",
            "photo": [
              "ainokura",
              0
            ]
          },
          {
            "time": "16:45",
            "area": "相倉口",
            "title": "最終バスで金沢へ",
            "text": "新高岡17:55、新幹線で金沢18:20。夜は駅で海鮮。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "金沢18:20"
          }
        ]
      },
      "early": {
        "kicker": "金沢から日帰り（8:10の予約バスで出発）",
        "h1": "人が増える前の白川郷を見下ろして、お昼は静かな菅沼で。",
        "lead": "金沢駅西口8:10の高速バスで、白川郷に9:25着。展望台も集落も、ツアーの人が増える前に歩けます。そこから予約のいらない世界遺産バスで、川沿いの小さな菅沼へ下りてお昼、午後は段々畑の相倉。どの集落でも時間に追われず歩ける日です。最終バスで18時台に金沢へ戻ります。",
        "who": [
          "金沢→白川郷の高速バスは予約制（1か月前から、ネットか電話）。2,800円",
          "白川郷からの世界遺産バスは予約なしで乗れます。支払いは現金かタッチ決済",
          "お昼は菅沼で。与八は9:00〜17:00、吾郎平は10:00〜17:00（どちらも不定休）",
          "最終バスは相倉口16:45。乗り遅れると帰る手段がありません",
          "冬（12〜3月）は雪道。滑りにくい靴で。日の入りは16時半ごろ",
          "集落は人が暮らす場所。田畑・軒下に入らない、日没後に歩き回らない"
        ],
        "day": [
          {
            "time": "8:10",
            "area": "金沢",
            "title": "予約したバスで白川郷へ",
            "text": "金沢駅西口4番のりば。1時間15分。",
            "photo": [
              "nishiguchi",
              0
            ],
            "note": "白川郷9:25"
          },
          {
            "time": "9:40",
            "area": "白川郷",
            "title": "朝の展望台",
            "text": "シャトルバスは9:00から。歩けば15〜20分。",
            "photo": [
              "tenbodai",
              0
            ]
          },
          {
            "time": "10:20",
            "area": "白川郷",
            "title": "集落をゆっくり",
            "text": "和田家、であい橋、田んぼの間の道。",
            "photo": [
              "shirakawa",
              0
            ]
          },
          {
            "time": "12:16",
            "area": "五箇山",
            "title": "菅沼でお昼",
            "text": "天ぷらか、いろりで焼く岩魚。",
            "photo": [
              "suganuma",
              0
            ]
          },
          {
            "time": "14:35",
            "area": "五箇山",
            "title": "相倉の撮影スポットへ",
            "text": "まつやでぜんざいを（ラストオーダー15:30）。",
            "photo": [
              "ainokura",
              0
            ]
          },
          {
            "time": "16:45",
            "area": "相倉口",
            "title": "最終バスで金沢へ",
            "text": "新高岡17:55、新幹線で金沢18:20。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "金沢18:20"
          }
        ]
      },
      "nousaku": {
        "kicker": "金沢から日帰り（白川郷に行かない、ゆっくりの日）",
        "h1": "鋳物の工場で自分の器を作って、午後は相倉の静かな集落へ。",
        "lead": "高岡は鋳物の町。能作の工場で、砂の型に溶けた錫を流してぐい呑みや箸置きを作り、職人の仕事も間近で見られます。お昼は工場のカフェで。午後は世界遺産バスで山の中の相倉へ。段々畑の上の撮影スポット、茶店のぜんざい。白川郷の人混みはなしで、合掌造りの集落を味わう日です。",
        "who": [
          "能作の鋳物製作体験と工場見学は予約制（空きがあれば当日も可）",
          "工場見学は日曜・祝日休み、土曜は休みの日あり。体験は毎日（年末年始を除く）",
          "世界遺産バスは予約なしで乗れます。支払いは現金かタッチ決済",
          "最終バスは相倉口16:45。乗り遅れると帰る手段がありません",
          "冬（12〜3月）は雪道。滑りにくい靴で。日の入りは16時半ごろ"
        ],
        "day": [
          {
            "time": "9:17",
            "area": "金沢",
            "title": "新幹線で新高岡へ",
            "text": "9:50の世界遺産バスで13分。",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "能作前10:03"
          },
          {
            "time": "10:30",
            "area": "高岡",
            "title": "鋳物を作る",
            "text": "90分の体験。作ったものはその日に持ち帰り。",
            "photo": [
              "nousaku",
              7
            ]
          },
          {
            "time": "12:15",
            "area": "高岡",
            "title": "お昼と売店",
            "text": "工場のカフェで、錫の器で出てくるランチ。",
            "photo": [
              "nousaku",
              4
            ]
          },
          {
            "time": "13:48",
            "area": "能作前",
            "title": "バスで五箇山へ",
            "text": "相倉口14:38着。",
            "photo": [
              "shintakaoka",
              0
            ]
          },
          {
            "time": "14:38",
            "area": "五箇山",
            "title": "相倉の全景と茶店",
            "text": "撮影スポットから見下ろして、まつやでひと休み。",
            "photo": [
              "ainokura",
              0
            ]
          },
          {
            "time": "16:45",
            "area": "相倉口",
            "title": "最終バスで金沢へ",
            "text": "新高岡17:55、新幹線で金沢18:20。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "金沢18:20"
          }
        ]
      }
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Gokayama & Shirakawa-go MAP: a day trip from Kanazawa",
    "titleMain": "Gokayama & Shirakawa-go",
    "titleSub": "五箇山と白川郷 金沢から日帰り",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Bus times are the same every day (check the website around New Year). The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Gokayama tourist information site and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Hakata/Tenjin, Karatsu Station and the bus stop, and the train home are always included.",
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
    "courseLate": "Around 9\nno booking",
    "courseEarly": "8:10\nbooked bus",
    "swMode": "How to go",
    "courseNousaku": "Nousaku +\nAinokura",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, buses and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 29, 2026 with Kaetsuno Bus, Hokuriku Railroad, each place’s website and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a course",
          "text": "Use the buttons above the list: around 9 with no booking, the 8:10 booked bus to Shirakawa-go, or Nousaku and Ainokura without Shirakawa-go. The timetable and numbers change."
        },
        {
          "title": "Check the bus times first",
          "text": "Between Gokayama and Shirakawa-go you depend on the World Heritage Bus. Spot 2 (Shin-Takaoka and the bus) has the times both ways, fares and the free pass."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you (last bus, bookings, how to pay) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Ainokura from the lookout",
      "favText": "The village seen from above the terraced fields (November 2026), about 10 minutes’ walk from the bus stop.",
      "favPhoto": [
        "ainokura",
        0
      ],
      "dealsLead": "Kanazawa → Shin-Takaoka is ¥1,560 by Shinkansen. The World Heritage Bus to Shirakawa-go is ¥2,000; for all three villages the two-day free pass (¥4,000) is cheaper. The villages are free to walk around.",
      "deals": [
        {
          "name": "Shinkansen Kanazawa → Shin-Takaoka",
          "price": "¥1,560",
          "text": "Non-reserved. 13–14 minutes.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Gokayama & Shirakawa-go Free Pass",
          "price": "¥4,000",
          "text": "Unlimited rides Takaoka/Shin-Takaoka–Shirakawa-go for 2 days. Sold at Shin-Takaoka’s tourist centre and convenience stores.",
          "url": "https://www.kaetsunou.co.jp/regular/sekaiisan"
        },
        {
          "name": "World Heritage Bus Shin-Takaoka → Shirakawa-go",
          "price": "¥2,000",
          "text": "Ainokura-guchi ¥1,100, Suganuma ¥1,300. Cash or contactless card.",
          "url": "https://www.kaetsunou.co.jp/regular/sekaiisan"
        },
        {
          "name": "Highway bus Kanazawa → Shirakawa-go",
          "price": "¥2,800",
          "text": "Booking required. 8:10, arriving 9:25.",
          "url": "https://www.hokutetsu.co.jp/highway-bus/takayama/"
        },
        {
          "name": "Suganuma museums",
          "price": "¥400",
          "text": "Joint ticket for both. Children ¥200.",
          "url": "https://suganuma.info/spot/see"
        },
        {
          "name": "Nousaku casting workshop",
          "price": "from ¥1,100",
          "text": "A chopstick rest in the 30-minute course; a sake cup in the 90-minute course is ¥4,950. The factory tour is free.",
          "url": "https://www.nousaku.co.jp/factory/imono/"
        }
      ],
      "footer1": "An original map by Toshi. All photos were taken on my own visits."
    },
    "introFor": {
      "late": {
        "kicker": "Day trip from Kanazawa (leave around 9, no booking)",
        "h1": "Snowy Shirakawa-go, autumn Ainokura: three thatched villages in one day.",
        "lead": "Shirakawa-go’s rooftops seen from the viewpoint, little Suganuma in a bend of the river, Ainokura among terraced fields and mountains. Shirakawa-go is famous and busy, so you go there at midday and spend the quieter afternoon in Gokayama’s two villages. From Kanazawa it’s 13 minutes by Shinkansen to Shin-Takaoka, where the World Heritage Bus needs no booking. The last bus gets you back to Kanazawa after 18:00, in time for seafood at the station.",
        "who": [
          "The World Heritage Bus needs no booking. Pay in cash or by contactless credit card",
          "For all three villages, the two-day free pass (¥4,000) is cheaper",
          "Last buses: Suganuma 16:31, Ainokura-guchi 16:45. Miss them and there’s no way back",
          "No shuttle to the Shirakawa-go viewpoint in the 12:00 hour; walking up takes 15–20 min",
          "Winter (Dec–Mar) means snowy paths: wear shoes with grip. Sunset is around 16:30",
          "People live in these villages: keep out of fields and eaves, and don’t wander after dark"
        ],
        "day": [
          {
            "time": "9:17",
            "area": "Kanazawa",
            "title": "Shinkansen to Shin-Takaoka",
            "text": "13 minutes, then the 9:50 World Heritage Bus from stop 4.",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "Shin-Takaoka 9:30"
          },
          {
            "time": "9:50",
            "area": "Shin-Takaoka",
            "title": "Into the mountains by bus",
            "text": "Ride past Ainokura and Suganuma to Shirakawa-go first.",
            "photo": [
              "shintakaoka",
              0
            ],
            "note": "Shirakawa-go 11:45"
          },
          {
            "time": "12:00",
            "area": "Shirakawa-go",
            "title": "The view from above",
            "text": "Walk up at lunchtime (15–20 min).",
            "photo": [
              "tenbodai",
              0
            ]
          },
          {
            "time": "12:40",
            "area": "Shirakawa-go",
            "title": "Lunch and the village",
            "text": "Catch the 13:50 bus to Gokayama.",
            "photo": [
              "shirakawa",
              1
            ]
          },
          {
            "time": "14:21",
            "area": "Gokayama",
            "title": "Little Suganuma",
            "text": "Two small museums, then the 15:16 bus to Ainokura.",
            "photo": [
              "suganuma",
              0
            ]
          },
          {
            "time": "15:30",
            "area": "Gokayama",
            "title": "Ainokura from above",
            "text": "Climb to the lookout for the late-afternoon view.",
            "photo": [
              "ainokura",
              0
            ]
          },
          {
            "time": "16:45",
            "area": "Ainokura-guchi",
            "title": "Last bus back",
            "text": "Shin-Takaoka 17:55, Kanazawa 18:20. Seafood at the station.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Kanazawa 18:20"
          }
        ]
      },
      "early": {
        "kicker": "Day trip from Kanazawa (8:10 booked bus)",
        "h1": "Shirakawa-go before the crowds, then lunch in quiet Suganuma.",
        "lead": "The 8:10 highway bus from Kanazawa Station West Exit reaches Shirakawa-go at 9:25, so you get the viewpoint and the lanes before the tour groups arrive. Then the World Heritage Bus, no booking needed, takes you down the valley to little Suganuma for lunch and on to Ainokura and its terraced fields for the afternoon. A day with no rushing in any of the villages, back in Kanazawa after 18:00 on the last bus.",
        "who": [
          "The Kanazawa → Shirakawa-go bus must be booked (from one month ahead, online or by phone). ¥2,800",
          "The World Heritage Bus from Shirakawa-go needs no booking. Pay in cash or by contactless card",
          "Lunch in Suganuma: Yohachi 9:00–17:00, Gorobei 10:00–17:00 (both close on irregular days)",
          "Last bus from Ainokura-guchi 16:45. Miss it and there’s no way back",
          "Winter (Dec–Mar) means snowy paths: wear shoes with grip. Sunset is around 16:30",
          "People live in these villages: keep out of fields and eaves, and don’t wander after dark"
        ],
        "day": [
          {
            "time": "8:10",
            "area": "Kanazawa",
            "title": "Booked bus to Shirakawa-go",
            "text": "West Exit, stop 4. 1 hr 15 min.",
            "photo": [
              "nishiguchi",
              0
            ],
            "note": "Shirakawa-go 9:25"
          },
          {
            "time": "9:40",
            "area": "Shirakawa-go",
            "title": "The viewpoint in the morning",
            "text": "Shuttle from 9:00, or 15–20 min on foot.",
            "photo": [
              "tenbodai",
              0
            ]
          },
          {
            "time": "10:20",
            "area": "Shirakawa-go",
            "title": "The village at an easy pace",
            "text": "The Wada House, Deai-bashi, the lanes between the fields.",
            "photo": [
              "shirakawa",
              0
            ]
          },
          {
            "time": "12:16",
            "area": "Gokayama",
            "title": "Lunch in Suganuma",
            "text": "Tempura, or river fish grilled over the hearth.",
            "photo": [
              "suganuma",
              0
            ]
          },
          {
            "time": "14:35",
            "area": "Gokayama",
            "title": "Ainokura’s lookout",
            "text": "Sweet bean soup at Matsuya (last order 15:30).",
            "photo": [
              "ainokura",
              0
            ]
          },
          {
            "time": "16:45",
            "area": "Ainokura-guchi",
            "title": "Last bus back",
            "text": "Shin-Takaoka 17:55, Kanazawa 18:20.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Kanazawa 18:20"
          }
        ]
      },
      "nousaku": {
        "kicker": "Day trip from Kanazawa (a slower day, no Shirakawa-go)",
        "h1": "Cast your own cup at a foundry, then spend the afternoon in quiet Ainokura.",
        "lead": "Takaoka is a town of metal casting. At the Nousaku foundry you pour molten tin into a sand mould to make a sake cup or chopstick rest, and watch the craftspeople at work. Lunch is at the factory café. In the afternoon the World Heritage Bus takes you into the mountains to Ainokura: the lookout above the terraced fields and sweet bean soup at the tea house. Gassho villages without the Shirakawa-go crowds.",
        "who": [
          "Nousaku’s workshop and factory tour are booked in advance (same day if there’s space)",
          "No factory tours on Sundays, holidays and some Saturdays. The workshop runs daily (except New Year)",
          "The World Heritage Bus needs no booking. Pay in cash or by contactless card",
          "Last bus from Ainokura-guchi 16:45. Miss it and there’s no way back",
          "Winter (Dec–Mar) means snowy paths: wear shoes with grip. Sunset is around 16:30"
        ],
        "day": [
          {
            "time": "9:17",
            "area": "Kanazawa",
            "title": "Shinkansen to Shin-Takaoka",
            "text": "Then 13 minutes on the 9:50 World Heritage Bus.",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "Nousaku-mae 10:03"
          },
          {
            "time": "10:30",
            "area": "Takaoka",
            "title": "Cast something",
            "text": "A 90-minute workshop; take your piece home the same day.",
            "photo": [
              "nousaku",
              7
            ]
          },
          {
            "time": "12:15",
            "area": "Takaoka",
            "title": "Lunch and the shop",
            "text": "Lunch at the factory café, served on tin tableware.",
            "photo": [
              "nousaku",
              4
            ]
          },
          {
            "time": "13:48",
            "area": "Nousaku-mae",
            "title": "Bus to Gokayama",
            "text": "Ainokura-guchi at 14:38.",
            "photo": [
              "shintakaoka",
              0
            ]
          },
          {
            "time": "14:38",
            "area": "Gokayama",
            "title": "Ainokura and its tea house",
            "text": "The view from the lookout, then a break at Matsuya.",
            "photo": [
              "ainokura",
              0
            ]
          },
          {
            "time": "16:45",
            "area": "Ainokura-guchi",
            "title": "Last bus back",
            "text": "Shin-Takaoka 17:55, Kanazawa 18:20.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Kanazawa 18:20"
          }
        ]
      }
    }
  }
};
