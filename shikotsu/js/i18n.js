/* Page texts in Japanese and English.
   Toshi 個人のマップ。支笏湖と千歳（札幌から日帰り。起点は札幌駅〜大通〜すすきののホテル）。
   コースは3つ（一覧の上のボタン）：late＝札幌から日帰り（data/routes/shikotsu.json）、airport＝飛行機の日（shikotsu-airport.json）、
   hyoto＝氷濤まつりの日（shikotsu-hyoto.json）。どれで開くかは日付で決まる（scripts/sync_shikotsu.py の HYOTO_FROM / HYOTO_TO）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   写真：札幌駅・新千歳空港は Toshi の写真（2026-12-01）、ほかは Wikimedia Commons（行った・食べたとは書かない）。
   時刻・料金は2026年12月6日に確認（出典は data/routes/shikotsu.json の sources）。直すときはこのファイルを直接直してよい */
window.SHIKOTSU_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "支笏湖と千歳 札幌から日帰り Lake Shikotsu MAP",
    "titleMain": "支笏湖と千歳",
    "titleSub": "Lake Shikotsu & Chitose, a day out from Sapporo",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。支笏湖へのバスは1日4往復なので、バスの時刻に合わせて回ります。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "文章：Toshi／写真：Toshi（札幌駅・新千歳空港）、Wikimedia Commons（撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "cable": "ロープウェイ",
    "walk": "歩く",
    "pay": "支払い",
    "reserve": "予約",
    "tattoo": "タトゥー",
    "season": "季節",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
    "unchecked": "{d}の時点で、公式サイトでは確認できなかった情報です（要確認）。行く前に最新の情報を確かめてください。",
    "checkedDate": "2026年12月6日",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。札幌駅・千歳駅・新千歳空港は、どの組み合わせでも入ります。",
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
    "courseLate": "札幌から日帰り\n9時台に出る",
    "courseAirport": "飛行機の日\n空港に荷物を預けて",
    "courseHyoto": "氷濤まつりの日\n1/30〜2/23",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんの見どころ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "電車・バス・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年12月6日に、各施設の公式サイト、中央バスの冬ダイヤの時刻表、乗換案内（12月8日・12日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "コースを選ぶ",
          "text": "一覧の上のボタンで「札幌から日帰り」「飛行機の日」「氷濤まつりの日」を選べます。最初は、その日の日付に合う方で開きます（1月30日〜2月23日は氷濤まつり）。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所だけが選んであります。「行きたい」「行く」を押すと入れ替えられます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの日・バスの時刻・タトゥー・冬の注意など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "footer1": "Toshiが作った、オリジナルマップです（公式サイトなどの情報と、Toshiの写真・Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "札幌から日帰り（一年中）",
        "h1": "底まで透ける青い湖と、赤い鉄橋。湖畔の温泉で温まって帰る。",
        "lead": "支笏湖（しこつこ）は、深さ日本2位の、冬も凍らないカルデラ湖。午前は千歳（ちとせ）の水族館で、窓越しに千歳川の中をのぞきます。昼のバスで湖へ出て、ヒメマスの魚醤のラーメンでお昼、赤い山線鉄橋から「支笏湖ブルー」の水を見下ろし、湖畔の森の温泉へ。湖へのバスは1日4往復なので、時刻に合わせた時間割にしてあります。札幌を9:18に出て、17:08に戻ります。",
        "favName": "雪の山と、凍らない青い湖",
        "favText": "冬も湖は凍らず、晴れた日は水の青さが際立ちます。（写真：Inlet Masu / CC BY-SA 3.0）",
        "favPhoto": [
          "onsen",
          0
        ],
        "who": [
          "支笏湖へのバスは1日4往復（千歳駅前 8:38・11:48・14:43・16:45発、支笏湖 9:35・12:50・15:45・17:45発）",
          "バスは現金で（交通系ICカードが使えるかは要確認）。レールパスはバスには使えません",
          "休暇村の日帰り温泉は火曜・水曜休み、受付14:30まで。タトゥーの決まりは公式に書かれていません（要確認）",
          "12〜3月の火曜はビジターセンターも休み",
          "冬の湖畔は雪と氷。滑りにくい靴で。12月は16時ごろ日没",
          "千歳水族館は1月12日〜31日メンテナンス休館"
        ],
        "dayHead": "1日の流れ",
        "day": [
          {
            "time": "9:18",
            "area": "札幌",
            "title": "快速エアポートで千歳へ",
            "text": "千歳9:49着。",
            "photo": [
              "sapporo",
              0
            ],
            "note": "千歳9:49"
          },
          {
            "time": "10:05",
            "area": "千歳",
            "title": "水族館で川の中をのぞく",
            "text": "地下の窓から千歳川の中が見えます。（写真：Totti / CC BY-SA 4.0）",
            "photo": [
              "aquarium",
              1
            ]
          },
          {
            "time": "11:48",
            "area": "千歳駅前",
            "title": "支笏湖ゆきのバス",
            "text": "西口の4番のりばから。（写真：MaedaAkihiko / CC0）",
            "photo": [
              "chitose",
              0
            ],
            "note": "支笏湖12:32"
          },
          {
            "time": "12:35",
            "area": "支笏湖温泉",
            "title": "ヒメマス（チップ）の定食か、魚醤のラーメン",
            "text": "バス停のすぐ前の商店街で。（写真：MIKI Yoshihito / CC BY 2.0）",
            "photo": [
              "onsengai",
              0
            ]
          },
          {
            "time": "13:15",
            "area": "支笏湖温泉",
            "title": "ビジターセンターと山線鉄橋",
            "text": "橋の上から、底まで透ける湖の水。（写真：Takisaw / CC BY-SA 4.0）",
            "photo": [
              "tekkyo",
              0
            ]
          },
          {
            "time": "14:05",
            "area": "支笏湖温泉",
            "title": "湖畔の森の温泉",
            "text": "休暇村支笏湖の日帰り入浴、800円。（写真：Inlet Masu / CC BY-SA 3.0）",
            "photo": [
              "onsen",
              0
            ]
          },
          {
            "time": "15:45",
            "area": "支笏湖",
            "title": "バスで千歳へ、快速で札幌へ",
            "text": "ゆっくりするなら最終17:45のバスで。（写真：Ray Swi-hymn / CC BY-SA 2.0）",
            "photo": [
              "tekkyo",
              2
            ],
            "note": "札幌17:08"
          }
        ],
        "dealsLead": "札幌〜千歳は電車で片道1,040円、千歳〜支笏湖はバスで1,140円。水族館800円、温泉800円、ビジターセンターと山線鉄橋は無料です。",
        "deals": [
          {
            "name": "JR 札幌→千歳",
            "price": "1,040円",
            "text": "快速エアポートで30分ほど。交通系ICカード可、JR北海道レールパスで乗れます。",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "中央バス 千歳駅前→支笏湖",
            "price": "1,140円",
            "text": "約45分、1日4往復。運賃は降りるときに現金で（ICカードは要確認）。",
            "url": "https://www.chuo-bus.co.jp/city_route/timetable/index.20261211.php"
          },
          {
            "name": "サケのふるさと 千歳水族館",
            "price": "800円",
            "text": "冬は10:00〜16:00。100円が戻るロッカーあり。",
            "url": "https://chitose-aq.jp/info/ticket.html"
          },
          {
            "name": "休暇村支笏湖 日帰り入浴",
            "price": "800円",
            "text": "受付11:00〜14:30、火曜・水曜休み。タオルは持参。",
            "url": "https://www.qkamura.or.jp/shikotsu/oneday/"
          }
        ]
      },
      "airport": {
        "kicker": "飛行機の日に（新千歳空港から半日）",
        "h1": "スーツケースは空港に置いて、青い湖へ半日。帰りのバスはそのまま空港へ。",
        "lead": "新千歳空港から1時間で、底まで透ける支笏湖（しこつこ）へ。札幌のホテルを出たら空港に荷物を預け、11:35のバスで湖へ。お昼、赤い山線鉄橋、湖畔の温泉のあと、15:45のバスで空港に16:34着。夜の便なら17:45のバスで戻り、空港3階のラーメン道場で晩ごはんにできます。北海道に着いた日の午後にも使えます。",
        "favName": "雪の山と、凍らない青い湖",
        "favText": "冬も湖は凍らず、晴れた日は水の青さが際立ちます。（写真：Inlet Masu / CC BY-SA 3.0）",
        "favPhoto": [
          "onsen",
          0
        ],
        "who": [
          "荷物は国内線1階の手荷物一時預かり（7:00〜20:00、1日400〜1,000円）か、コインロッカー",
          "バスは国内線の28番のりば。空港発 8:25・11:35・14:30・16:30、支笏湖発15:45・17:45で空港16:34・18:34着",
          "バスは現金で（交通系ICカードが使えるかは要確認）",
          "休暇村の日帰り温泉は火曜・水曜休み。タトゥーの決まりは公式に書かれていません（要確認）",
          "雪の日はバスが遅れます。乗る便の時刻から逆算して、余裕のあるバスを"
        ],
        "dayHead": "1日の流れ",
        "day": [
          {
            "time": "9:49",
            "area": "札幌",
            "title": "快速エアポートで空港へ",
            "text": "空港の駅に10:27着。",
            "photo": [
              "sapporo",
              0
            ]
          },
          {
            "time": "10:35",
            "area": "新千歳空港",
            "title": "荷物を預けて28番のりばへ",
            "text": "国内線1階の手荷物一時預かりへ。",
            "photo": [
              "airport",
              3
            ],
            "note": "11:35発"
          },
          {
            "time": "12:35",
            "area": "支笏湖温泉",
            "title": "ヒメマス（チップ）の定食か、魚醤のラーメン",
            "text": "バス停のすぐ前の商店街で。（写真：MIKI Yoshihito / CC BY 2.0）",
            "photo": [
              "onsengai",
              0
            ]
          },
          {
            "time": "13:15",
            "area": "支笏湖温泉",
            "title": "ビジターセンターと山線鉄橋",
            "text": "橋の上から、底まで透ける湖の水。（写真：Takisaw / CC BY-SA 4.0）",
            "photo": [
              "tekkyo",
              0
            ]
          },
          {
            "time": "14:05",
            "area": "支笏湖温泉",
            "title": "湖畔の森の温泉",
            "text": "休暇村支笏湖の日帰り入浴、800円。（写真：Inlet Masu / CC BY-SA 3.0）",
            "photo": [
              "onsen",
              0
            ]
          },
          {
            "time": "15:45",
            "area": "支笏湖",
            "title": "バスで空港へ",
            "text": "夜の便なら17:45のバスで、3階のラーメン道場へ。",
            "photo": [
              "airport",
              2
            ],
            "note": "空港16:34"
          }
        ],
        "dealsLead": "札幌〜新千歳空港は電車で1,230円、空港〜支笏湖はバスで1,260円。荷物の預かりは1日400〜1,000円、温泉は800円です。",
        "deals": [
          {
            "name": "JR 札幌→新千歳空港",
            "price": "1,230円",
            "text": "快速エアポートで40分ほど。交通系ICカード可、レールパスで乗れます。",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "中央バス 新千歳空港→支笏湖",
            "price": "1,260円",
            "text": "約1時間、28番のりば。運賃は降りるときに現金で。",
            "url": "https://www.chuo-bus.co.jp/city_route/timetable/index.20261211.php"
          },
          {
            "name": "新千歳空港 手荷物一時預かり",
            "price": "1日400〜1,000円",
            "text": "国内線1階、7:00〜20:00。3辺の合計で大きさが決まります。",
            "url": "https://www.hokkaido-airports.com/ja/new-chitose/service/baggage/baggage-checkroom/"
          },
          {
            "name": "休暇村支笏湖 日帰り入浴",
            "price": "800円",
            "text": "受付11:00〜14:30、火曜・水曜休み。タオルは持参。",
            "url": "https://www.qkamura.or.jp/shikotsu/oneday/"
          }
        ]
      },
      "hyoto": {
        "kicker": "冬の季節限定（2027年1月30日〜2月23日）",
        "h1": "湖の水で作った氷の塔。昼は湖と同じ青、夕方からは光の色に。",
        "lead": "千歳・支笏湖氷濤（ひょうとう）まつりは、支笏湖の水を吹きつけて少しずつ凍らせた氷像のまつり。明るいうちは湖の水の色のままの青、16:30からはライトアップ。午前は千歳水族館、昼のバスで湖へ出てお昼と温泉、まつりは昼から点灯までいて、予約制のシャトルバスで札幌19:55に戻る1日です。",
        "favName": "夕方から光る氷の壁",
        "favText": "16:30から20:00までライトアップ。（写真：t-konno / CC BY-SA 3.0）",
        "favPhoto": [
          "hyoto",
          0
        ],
        "who": [
          "2027年は1月30日〜2月23日、10:00〜20:00（点灯16:30から）",
          "入場料（中学生以上）平日1,000円・土日祝3,000円。現金・カード・PayPay",
          "帰りのシャトルバス（氷濤BLUE LINER）は前日20:30までに予約、当日は不可。予約がない日は17:45の中央バスで",
          "千歳水族館は1月31日までメンテナンス休館",
          "休暇村の日帰り温泉は火曜・水曜休み",
          "足元は踏み固められた雪。手袋・帽子・カイロを"
        ],
        "dayHead": "1日の流れ",
        "day": [
          {
            "time": "9:18",
            "area": "札幌",
            "title": "快速エアポートで千歳へ",
            "text": "千歳9:49着。",
            "photo": [
              "sapporo",
              0
            ],
            "note": "千歳9:49"
          },
          {
            "time": "10:05",
            "area": "千歳",
            "title": "水族館で川の中をのぞく",
            "text": "2月は10:00〜16:00。（写真：Totti / CC BY-SA 4.0）",
            "photo": [
              "aquarium",
              1
            ]
          },
          {
            "time": "11:48",
            "area": "千歳駅前",
            "title": "支笏湖ゆきのバス",
            "text": "混むので早めにのりばへ。（写真：MaedaAkihiko / CC0）",
            "photo": [
              "chitose",
              0
            ],
            "note": "支笏湖12:32"
          },
          {
            "time": "12:35",
            "area": "支笏湖温泉",
            "title": "お昼と湖畔の温泉",
            "text": "温泉は受付14:30まで。（写真：MIKI Yoshihito / CC BY 2.0）",
            "photo": [
              "onsengai",
              0
            ]
          },
          {
            "time": "15:15",
            "area": "氷濤まつり",
            "title": "明るいうちに青い氷",
            "text": "湖の水の色が、そのまま氷に。（写真：t-konno / CC BY-SA 3.0）",
            "photo": [
              "hyoto",
              1
            ]
          },
          {
            "time": "16:30",
            "area": "氷濤まつり",
            "title": "点灯",
            "text": "日が沈むと光が映えます。（写真：t-konno / CC BY-SA 3.0）",
            "photo": [
              "hyoto",
              4
            ]
          },
          {
            "time": "18:30",
            "area": "支笏湖温泉",
            "title": "シャトルバスで千歳へ",
            "text": "千歳19:15着、19:25の快速で札幌へ。",
            "photo": [
              "hyoto",
              2
            ],
            "note": "札幌19:55"
          }
        ],
        "dealsLead": "札幌〜千歳は電車で1,040円、行きのバスは1,140円、帰りのシャトルバスは2,000円（予約制）。まつりの入場料は平日1,000円・土日祝3,000円です。",
        "deals": [
          {
            "name": "JR 札幌→千歳",
            "price": "1,040円",
            "text": "快速エアポートで30分ほど。交通系ICカード可、JR北海道レールパスで乗れます。",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "中央バス 千歳駅前→支笏湖",
            "price": "1,140円",
            "text": "約45分、1日4往復。運賃は降りるときに現金で（ICカードは要確認）。",
            "url": "https://www.chuo-bus.co.jp/city_route/timetable/index.20261211.php"
          },
          {
            "name": "千歳・支笏湖氷濤まつり",
            "price": "1,000円・3,000円",
            "text": "中学生以上、平日1,000円・土日祝3,000円。小学生以下無料。",
            "url": "https://hyoutou-special.asia/"
          },
          {
            "name": "氷濤BLUE LINER（帰り）",
            "price": "2,000円",
            "text": "支笏湖温泉→JR千歳駅45分。前日20:30までに予約。",
            "url": "https://www.sakkan.com/lp/hyoutou-bus/"
          },
          {
            "name": "サケのふるさと 千歳水族館",
            "price": "800円",
            "text": "2月は10:00〜16:00（1月31日まで休館）。",
            "url": "https://chitose-aq.jp/info/ticket.html"
          }
        ]
      }
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Lake Shikotsu & Chitose MAP: a day out from Sapporo",
    "titleMain": "Lake Shikotsu & Chitose",
    "titleSub": "支笏湖と千歳 札幌から日帰り",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Only four buses a day run to the lake, so the day is planned around them. The dotted line shows the order, not the actual path.",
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
    "credit": "Text: Toshi / Photos: Toshi (Sapporo Station, New Chitose Airport) and Wikimedia Commons (the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "cable": "Cable car",
    "walk": "On foot",
    "pay": "Paying",
    "reserve": "Booking",
    "tattoo": "Tattoos",
    "season": "Season",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites and a route planner on {d}. Details can change, so please check before you go.",
    "unchecked": "Could not be confirmed on an official website as of {d}. Please check the latest information before you go.",
    "checkedDate": "Dec 6, 2026",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Sapporo Station, Chitose Station and New Chitose Airport are always included.",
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
    "courseLate": "Day trip\nfrom Sapporo",
    "courseAirport": "Flight day\nbags at the airport",
    "courseHyoto": "Ice festival day\n30 Jan – 23 Feb",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Highlight",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "Trains, buses and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Dec 6, 2026 with the official sites, Chuo Bus’s winter timetable and a route planner (8 and 12 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a course",
          "text": "Use the buttons above the list: a day trip from Sapporo, a flight day with your bags at the airport, or the ice festival. The map opens on the one that fits today’s date (the festival from 30 January to 23 February). The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "Only the places that fit the timetable are selected to start with. Tap “Want to go” or “Going” to change them."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (closing days, bus times, tattoos, winter tips) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "footer1": "An original map by Toshi, put together from official websites and other sources, with photos by Toshi and from Wikimedia Commons."
    },
    "introFor": {
      "late": {
        "kicker": "A day out from Sapporo (all year)",
        "h1": "A lake so clear you see the bottom, a red iron bridge, and a hot spring by the shore.",
        "lead": "Lake Shikotsu is a caldera lake, Japan’s second deepest, and it does not freeze in winter. In the morning, look into the Chitose River through the aquarium’s windows. Take the midday bus to the lake for ramen made with kokanee fish sauce, look down into the clear “Shikotsu blue” water from the red Yamasen Bridge, and soak in a hot spring in the lakeside woods. Only four buses a day run to the lake, so the timetable is built around them: leave Sapporo at 9:18, back by 17:08.",
        "favName": "Snowy peaks and a lake that never freezes",
        "favText": "The lake stays open all winter, and on clear days the blue really stands out.(Photo: Inlet Masu / CC BY-SA 3.0)",
        "favPhoto": [
          "onsen",
          0
        ],
        "who": [
          "Only four buses a day each way (Chitose Station 8:38, 11:48, 14:43, 16:45; Shikotsuko 9:35, 12:50, 15:45, 17:45)",
          "Pay the bus in cash (IC cards unconfirmed); rail passes do not cover it",
          "The day-use bath closes Tuesdays and Wednesdays, last entry 14:30; no published tattoo policy (please check)",
          "The visitor centre closes on Tuesdays from December to March",
          "Winter paths are snow and ice: wear non-slip boots. Sunset around 16:00 in December",
          "Chitose Aquarium is closed for maintenance 12–31 January"
        ],
        "dayHead": "The day",
        "day": [
          {
            "time": "9:18",
            "area": "Sapporo",
            "title": "Rapid Airport to Chitose",
            "text": "Chitose at 9:49.",
            "photo": [
              "sapporo",
              0
            ],
            "note": "Chitose 9:49"
          },
          {
            "time": "10:05",
            "area": "Chitose",
            "title": "Look into the river at the aquarium",
            "text": "Windows below the bank look straight into the river.(Photo: Totti / CC BY-SA 4.0)",
            "photo": [
              "aquarium",
              1
            ]
          },
          {
            "time": "11:48",
            "area": "Chitose Station",
            "title": "Bus to the lake",
            "text": "From stop 4 at the west exit.(Photo: MaedaAkihiko / CC0)",
            "photo": [
              "chitose",
              0
            ],
            "note": "Lake 12:32"
          },
          {
            "time": "12:35",
            "area": "Shikotsuko",
            "title": "Kokanee set meal or kokanee-sauce ramen",
            "text": "In the row of shops by the bus stop.(Photo: MIKI Yoshihito / CC BY 2.0)",
            "photo": [
              "onsengai",
              0
            ]
          },
          {
            "time": "13:15",
            "area": "Shikotsuko",
            "title": "Visitor centre and the Yamasen Bridge",
            "text": "Clear water to the bottom, seen from the bridge.(Photo: Takisaw / CC BY-SA 4.0)",
            "photo": [
              "tekkyo",
              0
            ]
          },
          {
            "time": "14:05",
            "area": "Shikotsuko",
            "title": "A hot spring in the lakeside woods",
            "text": "Kyukamura Shikotsuko’s day-use bath, ¥800.(Photo: Inlet Masu / CC BY-SA 3.0)",
            "photo": [
              "onsen",
              0
            ]
          },
          {
            "time": "15:45",
            "area": "Shikotsuko",
            "title": "Bus to Chitose, train to Sapporo",
            "text": "For a slower day, take the last bus at 17:45.(Photo: Ray Swi-hymn / CC BY-SA 2.0)",
            "photo": [
              "tekkyo",
              2
            ],
            "note": "Sapporo 17:08"
          }
        ],
        "dealsLead": "Sapporo–Chitose is ¥1,040 by train and Chitose–lake ¥1,140 by bus. The aquarium and the hot spring are ¥800 each; the visitor centre and the bridge are free.",
        "deals": [
          {
            "name": "JR Sapporo → Chitose",
            "price": "¥1,040",
            "text": "About 30 minutes on the Rapid Airport. IC cards accepted; covered by the Hokkaido Rail Pass.",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "Chuo Bus Chitose Station → Shikotsuko",
            "price": "¥1,140",
            "text": "About 45 minutes, four round trips a day. Pay in cash when you get off (IC cards unconfirmed).",
            "url": "https://www.chuo-bus.co.jp/city_route/timetable/index.20261211.php"
          },
          {
            "name": "Chitose Salmon Aquarium",
            "price": "¥800",
            "text": "Winter 10:00–16:00. Coin-return lockers.",
            "url": "https://chitose-aq.jp/info/ticket.html"
          },
          {
            "name": "Kyukamura Shikotsuko day-use bath",
            "price": "¥800",
            "text": "Entry 11:00–14:30, closed Tue and Wed. Bring a towel.",
            "url": "https://www.qkamura.or.jp/shikotsu/oneday/"
          }
        ]
      },
      "airport": {
        "kicker": "On the day you fly (half a day from New Chitose Airport)",
        "h1": "Leave your suitcase at the airport, spend half a day at the blue lake, and ride the bus straight back.",
        "lead": "Lake Shikotsu, with water clear to the bottom, is an hour from New Chitose Airport. Check out in Sapporo, leave your bags at the airport and catch the 11:35 bus. Lunch, the red Yamasen Bridge and a lakeside hot spring, then the 15:45 bus back to the airport (16:34). For an evening flight, take the 17:45 and have ramen on the airport’s 3rd floor. It works on the day you arrive, too.",
        "favName": "Snowy peaks and a lake that never freezes",
        "favText": "The lake stays open all winter, and on clear days the blue really stands out.(Photo: Inlet Masu / CC BY-SA 3.0)",
        "favPhoto": [
          "onsen",
          0
        ],
        "who": [
          "Bags: the 1st-floor baggage counter in the domestic terminal (7:00–20:00, ¥400–1,000 a day) or coin lockers",
          "Buses from stop 28 at the domestic terminal: 8:25, 11:35, 14:30, 16:30. Back from the lake at 15:45 and 17:45 (airport 16:34 and 18:34)",
          "Pay the bus in cash (IC cards unconfirmed)",
          "The day-use bath closes Tuesdays and Wednesdays; no published tattoo policy (please check)",
          "Snow delays the bus; work back from your flight and leave a margin"
        ],
        "dayHead": "The day",
        "day": [
          {
            "time": "9:49",
            "area": "Sapporo",
            "title": "Rapid Airport to the airport",
            "text": "Airport station at 10:27.",
            "photo": [
              "sapporo",
              0
            ]
          },
          {
            "time": "10:35",
            "area": "New Chitose",
            "title": "Leave your bags, then stop 28",
            "text": "The baggage counter on the domestic 1st floor.",
            "photo": [
              "airport",
              3
            ],
            "note": "Bus 11:35"
          },
          {
            "time": "12:35",
            "area": "Shikotsuko",
            "title": "Kokanee set meal or kokanee-sauce ramen",
            "text": "In the row of shops by the bus stop.(Photo: MIKI Yoshihito / CC BY 2.0)",
            "photo": [
              "onsengai",
              0
            ]
          },
          {
            "time": "13:15",
            "area": "Shikotsuko",
            "title": "Visitor centre and the Yamasen Bridge",
            "text": "Clear water to the bottom, seen from the bridge.(Photo: Takisaw / CC BY-SA 4.0)",
            "photo": [
              "tekkyo",
              0
            ]
          },
          {
            "time": "14:05",
            "area": "Shikotsuko",
            "title": "A hot spring in the lakeside woods",
            "text": "Kyukamura Shikotsuko’s day-use bath, ¥800.(Photo: Inlet Masu / CC BY-SA 3.0)",
            "photo": [
              "onsen",
              0
            ]
          },
          {
            "time": "15:45",
            "area": "Shikotsuko",
            "title": "Bus back to the airport",
            "text": "For a later flight, the 17:45 bus and ramen on the 3rd floor.",
            "photo": [
              "airport",
              2
            ],
            "note": "Airport 16:34"
          }
        ],
        "dealsLead": "Sapporo–airport is ¥1,230 by train and airport–lake ¥1,260 by bus. Bag storage is ¥400–1,000 a day and the hot spring ¥800.",
        "deals": [
          {
            "name": "JR Sapporo → New Chitose Airport",
            "price": "¥1,230",
            "text": "About 40 minutes on the Rapid Airport. IC cards accepted; covered by the rail pass.",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "Chuo Bus airport → Shikotsuko",
            "price": "¥1,260",
            "text": "About an hour from stop 28. Pay in cash when you get off.",
            "url": "https://www.chuo-bus.co.jp/city_route/timetable/index.20261211.php"
          },
          {
            "name": "New Chitose Airport baggage counter",
            "price": "¥400–1,000 a day",
            "text": "Domestic 1st floor, 7:00–20:00. Size by the sum of the three sides.",
            "url": "https://www.hokkaido-airports.com/ja/new-chitose/service/baggage/baggage-checkroom/"
          },
          {
            "name": "Kyukamura Shikotsuko day-use bath",
            "price": "¥800",
            "text": "Entry 11:00–14:30, closed Tue and Wed. Bring a towel.",
            "url": "https://www.qkamura.or.jp/shikotsu/oneday/"
          }
        ]
      },
      "hyoto": {
        "kicker": "Winter only (30 January – 23 February 2027)",
        "h1": "Towers of ice made from the lake: lake-blue by day, glowing colours after dark.",
        "lead": "At the Chitose–Lake Shikotsu Ice Festival, lake water is sprayed and frozen layer by layer into towers and caves. By day the ice keeps the lake’s blue; from 16:30 it is lit in colour. The aquarium in the morning, the midday bus to the lake for lunch and a hot spring, the festival from daylight into the lights, and the booked shuttle back to Sapporo by 19:55.",
        "favName": "Ice walls lit after dark",
        "favText": "Lit from 16:30 to 20:00.(Photo: t-konno / CC BY-SA 3.0)",
        "favPhoto": [
          "hyoto",
          0
        ],
        "who": [
          "30 January – 23 February 2027, 10:00–20:00 (lights from 16:30)",
          "Entry (junior high and up) ¥1,000 weekdays, ¥3,000 weekends and holidays; cash, cards, PayPay",
          "Book the return shuttle (Hyoto Blue Liner) by 20:30 the day before; no same-day booking. Without one, take the 17:45 Chuo Bus",
          "Chitose Aquarium is closed for maintenance until 31 January",
          "The day-use bath closes Tuesdays and Wednesdays",
          "Packed snow underfoot; bring gloves, a hat and heat packs"
        ],
        "dayHead": "The day",
        "day": [
          {
            "time": "9:18",
            "area": "Sapporo",
            "title": "Rapid Airport to Chitose",
            "text": "Chitose at 9:49.",
            "photo": [
              "sapporo",
              0
            ],
            "note": "Chitose 9:49"
          },
          {
            "time": "10:05",
            "area": "Chitose",
            "title": "Look into the river at the aquarium",
            "text": "February 10:00–16:00.(Photo: Totti / CC BY-SA 4.0)",
            "photo": [
              "aquarium",
              1
            ]
          },
          {
            "time": "11:48",
            "area": "Chitose Station",
            "title": "Bus to the lake",
            "text": "It gets busy; be early.(Photo: MaedaAkihiko / CC0)",
            "photo": [
              "chitose",
              0
            ],
            "note": "Lake 12:32"
          },
          {
            "time": "12:35",
            "area": "Shikotsuko",
            "title": "Lunch and a lakeside bath",
            "text": "Bath entry until 14:30.(Photo: MIKI Yoshihito / CC BY 2.0)",
            "photo": [
              "onsengai",
              0
            ]
          },
          {
            "time": "15:15",
            "area": "Ice festival",
            "title": "Blue ice in daylight",
            "text": "The lake’s own blue, frozen.(Photo: t-konno / CC BY-SA 3.0)",
            "photo": [
              "hyoto",
              1
            ]
          },
          {
            "time": "16:30",
            "area": "Ice festival",
            "title": "Lights on",
            "text": "Colours get stronger as the sky darkens.(Photo: t-konno / CC BY-SA 3.0)",
            "photo": [
              "hyoto",
              4
            ]
          },
          {
            "time": "18:30",
            "area": "Shikotsuko",
            "title": "Shuttle to Chitose",
            "text": "Chitose 19:15, then the 19:25 rapid train.",
            "photo": [
              "hyoto",
              2
            ],
            "note": "Sapporo 19:55"
          }
        ],
        "dealsLead": "Sapporo–Chitose ¥1,040 by train, ¥1,140 for the bus out, ¥2,000 for the booked shuttle back. Festival entry ¥1,000 on weekdays, ¥3,000 on weekends and holidays.",
        "deals": [
          {
            "name": "JR Sapporo → Chitose",
            "price": "¥1,040",
            "text": "About 30 minutes on the Rapid Airport. IC cards accepted; covered by the Hokkaido Rail Pass.",
            "url": "https://transit.yahoo.co.jp/"
          },
          {
            "name": "Chuo Bus Chitose Station → Shikotsuko",
            "price": "¥1,140",
            "text": "About 45 minutes, four round trips a day. Pay in cash when you get off (IC cards unconfirmed).",
            "url": "https://www.chuo-bus.co.jp/city_route/timetable/index.20261211.php"
          },
          {
            "name": "Lake Shikotsu Ice Festival",
            "price": "¥1,000 / ¥3,000",
            "text": "Junior high and up: weekdays ¥1,000, weekends and holidays ¥3,000. Younger children free.",
            "url": "https://hyoutou-special.asia/"
          },
          {
            "name": "Hyoto Blue Liner (return)",
            "price": "¥2,000",
            "text": "Shikotsuko Onsen → JR Chitose in 45 minutes. Book by 20:30 the day before.",
            "url": "https://www.sakkan.com/lp/hyoutou-bus/"
          },
          {
            "name": "Chitose Salmon Aquarium",
            "price": "¥800",
            "text": "February 10:00–16:00 (closed until 31 January).",
            "url": "https://chitose-aq.jp/info/ticket.html"
          }
        ]
      }
    }
  }
};
