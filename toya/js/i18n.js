/* Page texts in Japanese and English.
   Toshi 個人のマップ。洞爺湖（札幌から日帰り／札幌〜函館の途中に寄る／洞爺湖温泉に1泊）。写真は札幌駅の1枚が Toshi、ほかは Wikimedia Commons（だれかが行った・食べたとは書かない）。
   コースは3つ（一覧の上のボタン）：day＝data/routes/toya.json、stop＝toya-stop.json、stay＝toya-stay.json。intro はどのコースにも共通の項目で、
   コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年12月6日に確認（出典は data/routes/toya.json の sources）。直すときはこのファイルを直接直してよい */
window.TOYA_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "洞爺湖 Lake Toya MAP",
    "titleMain": "洞爺湖",
    "titleSub": "Lake Toya",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。冬（12〜2月）の日の入りに合わせた時間割で、春〜秋に変わることはスポットの中にあります。電車とバスの時刻は平日も土曜も同じです。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "文章：Toshi／写真：Wikimedia Commons（撮影者とライセンスを各写真に表示しています）、札幌駅の夜の写真は Toshi<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。札幌駅・洞爺駅・帰りの駅は、どの組み合わせでも入ります。",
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
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんの見どころ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "電車・バス・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年12月6日に、各施設の公式サイトと乗換案内（12月8日・12日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "コースを選ぶ",
          "text": "一覧の上のボタンで「札幌から日帰り」「札幌〜函館の途中に寄る」「洞爺湖温泉に1泊」を選びます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所だけが選んであります。「行きたい」「行く」を押すと入れ替えられます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの日・現金のみ・タトゥー・冬の注意など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "footer1": "Toshiが作った、オリジナルマップです（公式サイトなどの情報と、Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "day": {
        "kicker": "札幌から日帰り",
        "h1": "ロープウェイで火山の上へ、船で湖の真ん中へ。夕方は足湯で日の入り。",
        "lead": "洞爺湖（とうやこ）は、噴火でできた丸い湖。南の岸には今も湯気の上がる有珠山（うすざん）と昭和新山（しょうわしんざん）があり、2000年の噴火の跡が温泉街のすぐ裏に残っています。札幌8:43の特急で洞爺へ、バスで昭和新山へ直行して、ロープウェイで山の上へ。午後は中島をめぐる船、火山科学館、湖ぞいの足湯で日の入り。ホテルのお風呂であたたまって、冬は光のトンネルを見て晩ごはん。19:47の特急で札幌21:41着です。",
        "favName": "冬の洞爺湖と中島",
        "favText": "湖の真ん中が中島、奥の白い山が羊蹄山。（写真：洞爺湖町 / CC BY 4.0）",
        "favPhoto": [
          "ashiyu",
          0
        ],
        "who": [
          "特急北斗は全車指定席。札幌→洞爺は片道6,690円。JR北海道レールパスで乗れます",
          "洞爺駅は交通系ICカードのエリアの外。道南バスもICカード不可（現金・カードのタッチ・QR）",
          "洞爺湖温泉からの最終バスは18:50。春〜秋の毎晩の花火（20:45〜）を見るなら1泊で",
          "有珠山ロープウェイは冬9:00〜16:00。1月に点検の運休あり（2026年は1月12日〜31日）",
          "遊覧船は11月〜4月下旬、中島に降りられません（約45分のひと回り）",
          "火山科学館は月曜休み。火山の散策路は11月〜4月中旬閉鎖",
          "日帰り入浴のタトゥー：万世閣・サンパレスは不可、ほかは公式に記載なし。足湯・手湯は受付なし",
          "高速バス（予約制、3,700円）なら札幌駅前7:40発→洞爺湖温泉10:20着"
        ],
        "dayHead": "1日の流れ",
        "day": [
          {
            "time": "8:43",
            "area": "札幌",
            "title": "特急北斗6号で洞爺へ",
            "text": "洞爺10:38着。11:00のバスで昭和新山へ。（写真：MaedaAkihiko / CC BY-SA 4.0）",
            "photo": [
              "sapporo",
              2
            ],
            "note": "洞爺10:38"
          },
          {
            "time": "11:45",
            "area": "有珠山",
            "title": "ロープウェイで山の上へ",
            "text": "洞爺湖と中島、反対側に火口原。（写真：663highland / CC BY 2.5）",
            "photo": [
              "ropeway",
              0
            ],
            "note": "往復2,000円"
          },
          {
            "time": "12:40",
            "area": "昭和新山",
            "title": "麓の火山村でお昼",
            "text": "麦畑から生まれた山を正面に。13:15のバスで湖へ。（写真：663highland / CC BY 2.5）",
            "photo": [
              "showa",
              0
            ],
            "note": "バス13:15"
          },
          {
            "time": "14:00",
            "area": "洞爺湖温泉",
            "title": "遊覧船で中島をひと回り",
            "text": "冬は毎正時に出て約45分。（写真：663highland / CC BY 2.5）",
            "photo": [
              "kisen",
              0
            ],
            "note": "1,800円"
          },
          {
            "time": "14:55",
            "area": "洞爺湖温泉",
            "title": "火山科学館",
            "text": "2000年の噴火の映像と、町の裏に残る火口。（写真：Raki_Man / CC BY 3.0）",
            "photo": [
              "vc",
              0
            ]
          },
          {
            "time": "15:40",
            "area": "湖ぞい",
            "title": "足湯で日の入り",
            "text": "12月の日の入りは16:05ごろ。（写真：洞爺湖町 / CC BY 4.0）",
            "photo": [
              "ashiyu",
              0
            ]
          },
          {
            "time": "16:15",
            "area": "洞爺湖温泉",
            "title": "ホテルの日帰り入浴",
            "text": "500円から。町には手湯も10か所。（写真：Soica2001 / パブリックドメイン）",
            "photo": [
              "yu",
              0
            ]
          },
          {
            "time": "17:25",
            "area": "洞爺湖温泉",
            "title": "光のトンネルと晩ごはん",
            "text": "冬は17:00から点灯。（写真：inunami / CC BY 2.0）",
            "photo": [
              "machi",
              0
            ]
          },
          {
            "time": "19:47",
            "area": "洞爺",
            "title": "特急北斗19号で札幌へ",
            "text": "洞爺湖温泉18:50の最終バスで駅へ。（写真：MaedaAkihiko / CC BY-SA 4.0）",
            "photo": [
              "kaeri",
              0
            ],
            "note": "札幌21:41"
          }
        ],
        "dealsLead": "特急は札幌→洞爺が片道6,690円（高速バスなら3,700円）。湖では、バスと、乗ったもの・入ったものの分だけです。",
        "deals": [
          {
            "name": "特急北斗 札幌→洞爺",
            "price": "片道6,690円",
            "text": "乗車券3,960円＋指定席2,730円。全車指定席。レールパスも使えます。",
            "url": "https://www.jrhokkaido.co.jp/global/english/ticket/railpass/index.html"
          },
          {
            "name": "高速バス 札幌駅前→洞爺湖温泉",
            "price": "3,700円",
            "text": "予約制（2時間前まで）。ICカード不可。",
            "url": "https://travel.willer.co.jp/brand/donanbus/"
          },
          {
            "name": "道南バス",
            "price": "400〜700円",
            "text": "洞爺駅〜洞爺湖温泉400円、洞爺湖温泉〜昭和新山400円、洞爺駅〜昭和新山700円。ICカード不可。",
            "url": "https://www.donanbus.co.jp/cms/wp-content/uploads/2026/09/7_R8.10.1_toya.pdf"
          },
          {
            "name": "有珠山ロープウェイ",
            "price": "往復2,000円",
            "text": "冬は9:00〜16:00、15分おき。",
            "url": "https://usuzan.hokkaido.jp/ja/"
          },
          {
            "name": "洞爺湖汽船（遊覧船）",
            "price": "1,800円",
            "text": "冬は毎正時、約45分。夏は中島に降りられます。",
            "url": "https://www.toyakokisen.com/price/"
          },
          {
            "name": "火山科学館",
            "price": "800円",
            "text": "月曜休み。冬は10:00〜16:00。",
            "url": "http://www.toyako-vc.jp/revise.php/"
          },
          {
            "name": "ホテルの日帰り入浴",
            "price": "500〜1,500円",
            "text": "北海ホテル500円、グランドトーヤ600円など。",
            "url": "https://www.laketoya.com/toyawp/wp-content/uploads/2026/04/2ad364799ce75c4b718ab0d1ed427786.pdf"
          }
        ]
      },
      "stop": {
        "kicker": "札幌〜函館の途中に寄る",
        "h1": "函館へ向かう日に、洞爺で降りて火山と湖をひと回り。",
        "lead": "札幌と函館を結ぶ特急北斗は、洞爺湖のそばの洞爺駅に止まります。札幌〜函館の乗車券は途中下車できるので、駅のロッカーに荷物を入れて、有珠山ロープウェイ、昭和新山、中島をめぐる船、湖ぞいの足湯まで回り、夜の特急で函館へ。札幌8:43の北斗6号で洞爺10:38着、18:48の北斗20号で函館20:39着です。函館から札幌へ移る日は、函館8:56の北斗5号で来て、19:47の北斗19号で札幌へ。",
        "favName": "冬の洞爺湖と中島",
        "favText": "湖の真ん中が中島、奥の白い山が羊蹄山。（写真：洞爺湖町 / CC BY 4.0）",
        "favPhoto": [
          "ashiyu",
          0
        ],
        "who": [
          "乗車券は札幌〜函館の1枚で、洞爺で途中下車できます（交通系ICカードではできません）。指定席は2本取ります",
          "洞爺駅のコインロッカー：中500円・大700円・大800円（3日以内）",
          "道南バスはICカード不可（現金・カードのタッチ・QR）",
          "有珠山ロープウェイは冬9:00〜16:00。2026年は1月12日〜31日が点検で運休",
          "遊覧船は11月〜4月下旬、中島に降りられません",
          "火山科学館は月曜休み",
          "日帰り入浴のタトゥー：万世閣・サンパレスは不可、ほかは要確認",
          "雪の日は特急が遅れることがあります。函館の宿には遅く着くことを伝えておくと安心"
        ],
        "dayHead": "1日の流れ",
        "day": [
          {
            "time": "10:38",
            "area": "洞爺駅",
            "title": "途中下車して、荷物をロッカーへ",
            "text": "札幌8:43の北斗6号で。11:00のバスで昭和新山へ。（写真：inunami / CC BY 2.0）",
            "photo": [
              "eki",
              0
            ],
            "note": "バス11:00"
          },
          {
            "time": "11:45",
            "area": "有珠山",
            "title": "ロープウェイで山の上へ",
            "text": "洞爺湖と中島、反対側に火口原。（写真：663highland / CC BY 2.5）",
            "photo": [
              "ropeway",
              0
            ],
            "note": "往復2,000円"
          },
          {
            "time": "12:40",
            "area": "昭和新山",
            "title": "麓の火山村でお昼",
            "text": "13:15のバスで湖へ。（写真：663highland / CC BY 2.5）",
            "photo": [
              "showa",
              0
            ],
            "note": "バス13:15"
          },
          {
            "time": "14:00",
            "area": "洞爺湖温泉",
            "title": "遊覧船で中島をひと回り",
            "text": "冬は毎正時に出て約45分。（写真：663highland / CC BY 2.5）",
            "photo": [
              "kisen",
              0
            ],
            "note": "1,800円"
          },
          {
            "time": "14:55",
            "area": "洞爺湖温泉",
            "title": "火山科学館",
            "text": "2000年の噴火の映像と、町の裏に残る火口。（写真：Raki_Man / CC BY 3.0）",
            "photo": [
              "vc",
              0
            ]
          },
          {
            "time": "15:40",
            "area": "湖ぞい",
            "title": "足湯で日の入り",
            "text": "12月の日の入りは16:05ごろ。（写真：洞爺湖町 / CC BY 4.0）",
            "photo": [
              "ashiyu",
              0
            ]
          },
          {
            "time": "16:15",
            "area": "洞爺湖温泉",
            "title": "ホテルの日帰り入浴",
            "text": "16:55には出ます。（写真：Soica2001 / パブリックドメイン）",
            "photo": [
              "yu",
              0
            ]
          },
          {
            "time": "17:00",
            "area": "洞爺湖温泉",
            "title": "光のトンネルと晩ごはん",
            "text": "18:05のバスで駅へ。（写真：inunami / CC BY 2.0）",
            "photo": [
              "machi",
              0
            ],
            "note": "バス18:05"
          },
          {
            "time": "18:48",
            "area": "洞爺",
            "title": "特急北斗20号で函館へ",
            "text": "ロッカーの荷物を出して乗ります。（写真：MaedaAkihiko / CC BY-SA 4.0）",
            "photo": [
              "kaeri",
              0
            ],
            "note": "函館20:39"
          }
        ],
        "dealsLead": "乗車券は札幌→函館の1枚（6,600円）で、洞爺で途中下車。特急の指定席は、洞爺の前と後で2,730円ずつです。",
        "deals": [
          {
            "name": "乗車券 札幌→函館",
            "price": "6,600円",
            "text": "100kmを超える乗車券なので、洞爺で途中下車できます。",
            "url": "https://www.jrhokkaido.co.jp/faq/qa0024.html"
          },
          {
            "name": "指定席 札幌→洞爺・洞爺→函館",
            "price": "各2,730円",
            "text": "全車指定席。レールパスなら追加料金なし。",
            "url": "https://www.jrhokkaido.co.jp/global/english/ticket/railpass/index.html"
          },
          {
            "name": "洞爺駅のコインロッカー",
            "price": "500〜800円",
            "text": "中5台・大16台。3日以内。",
            "url": "https://www.jrhokkaido.co.jp/network/locker/locker.pdf"
          },
          {
            "name": "道南バス",
            "price": "400〜700円",
            "text": "洞爺駅〜洞爺湖温泉400円、洞爺湖温泉〜昭和新山400円、洞爺駅〜昭和新山700円。ICカード不可。",
            "url": "https://www.donanbus.co.jp/cms/wp-content/uploads/2026/09/7_R8.10.1_toya.pdf"
          },
          {
            "name": "有珠山ロープウェイ",
            "price": "往復2,000円",
            "text": "冬は9:00〜16:00、15分おき。",
            "url": "https://usuzan.hokkaido.jp/ja/"
          },
          {
            "name": "洞爺湖汽船（遊覧船）",
            "price": "1,800円",
            "text": "冬は毎正時、約45分。夏は中島に降りられます。",
            "url": "https://www.toyakokisen.com/price/"
          },
          {
            "name": "火山科学館",
            "price": "800円",
            "text": "月曜休み。冬は10:00〜16:00。",
            "url": "http://www.toyako-vc.jp/revise.php/"
          },
          {
            "name": "ホテルの日帰り入浴",
            "price": "500〜1,500円",
            "text": "北海ホテル500円、グランドトーヤ600円など。",
            "url": "https://www.laketoya.com/toyawp/wp-content/uploads/2026/04/2ad364799ce75c4b718ab0d1ed427786.pdf"
          }
        ]
      },
      "stay": {
        "kicker": "洞爺湖温泉に1泊",
        "h1": "夜は湖に花火か、光のトンネル。朝の湖を見てから、火山の跡と船へ。",
        "lead": "1泊すると、洞爺湖の夜と朝が加わります。春〜秋は毎晩20:45から湖の上に花火、冬は温泉街に光のトンネル。1日目は札幌8:43の特急で洞爺へ。お昼のあと有珠山ロープウェイと昭和新山を回り、湖ぞいの足湯で日の入りを見て宿へ。2日目は火山科学館と遊覧船（春〜秋は朝に西山の火口の散策路も）、お昼を食べて15:30の特急で札幌17:30着。函館へ抜けることもできます。",
        "favName": "冬の洞爺湖と中島",
        "favText": "湖の真ん中が中島、奥の白い山が羊蹄山。（写真：洞爺湖町 / CC BY 4.0）",
        "favPhoto": [
          "ashiyu",
          0
        ],
        "who": [
          "特急北斗は全車指定席。札幌→洞爺は片道6,690円。JR北海道レールパスで乗れます",
          "湖側の部屋なら、春〜秋は部屋から花火（20:45〜）",
          "大浴場のタトゥー：万世閣・サンパレスは不可、ほかは要確認。部屋に温泉のお風呂がある部屋なら気にせず入れます",
          "宿泊料金とは別に、宿泊税と入湯税がかかります",
          "道南バスはICカード不可。昭和新山からのバスは13:15のあと15:05まで間があきます",
          "有珠山ロープウェイは冬9:00〜16:00。1月に点検の運休あり",
          "火山の散策路（金比羅・西山）は4月25日〜10月30日だけ"
        ],
        "dayHead": "2日間の流れ",
        "day": [
          {
            "time": "8:43",
            "area": "1日目 札幌",
            "title": "特急北斗6号で洞爺へ",
            "text": "洞爺10:38着、11:00のバスで洞爺湖温泉へ。（写真：Toshi）",
            "photo": [
              "sapporo",
              0
            ],
            "note": "洞爺10:38"
          },
          {
            "time": "11:30",
            "area": "1日目 洞爺湖温泉",
            "title": "宿に荷物を預けて、お昼",
            "text": "12:50のバスで昭和新山へ。（写真：Wakimasa / パブリックドメイン）",
            "photo": [
              "machi",
              2
            ],
            "note": "バス12:50"
          },
          {
            "time": "13:15",
            "area": "1日目 有珠山",
            "title": "ロープウェイで山の上へ",
            "text": "温泉街と湖を見下ろします。（写真：663highland / CC BY 2.5）",
            "photo": [
              "ropeway",
              1
            ],
            "note": "往復2,000円"
          },
          {
            "time": "14:15",
            "area": "1日目 昭和新山",
            "title": "昭和新山とカフェ",
            "text": "15:05のバスで温泉街へ。（写真：Raita Futo / CC BY 2.0）",
            "photo": [
              "showa",
              1
            ],
            "note": "バス15:05"
          },
          {
            "time": "15:25",
            "area": "1日目 湖ぞい",
            "title": "足湯で日の入り",
            "text": "12月の日の入りは16:05ごろ。（写真：洞爺湖町 / CC BY 4.0）",
            "photo": [
              "ashiyu",
              0
            ]
          },
          {
            "time": "16:15",
            "area": "1日目 宿",
            "title": "温泉と晩ごはん",
            "text": "湖側の部屋がおすすめです。（写真：tiseb / CC BY 2.0）",
            "photo": [
              "yado",
              0
            ]
          },
          {
            "time": "19:30",
            "area": "1日目 夜",
            "title": "光のトンネルか、花火",
            "text": "冬は光のトンネル、春〜秋は20:45から花火。（写真：hasano_jp / CC BY 3.0）",
            "photo": [
              "yoru",
              0
            ]
          },
          {
            "time": "10:00",
            "area": "2日目 洞爺湖温泉",
            "title": "火山科学館",
            "text": "春〜秋は朝に西山の火口の散策路も。（写真：Raki_Man / CC BY 3.0）",
            "photo": [
              "vc",
              0
            ]
          },
          {
            "time": "11:00",
            "area": "2日目 洞爺湖温泉",
            "title": "遊覧船で中島へ",
            "text": "冬はひと回り約45分。（写真：ブルーノ・プラス / CC BY-SA 4.0）",
            "photo": [
              "kisen",
              1
            ],
            "note": "1,800円"
          },
          {
            "time": "15:30",
            "area": "2日目 洞爺",
            "title": "特急北斗13号で札幌へ",
            "text": "お昼のあと、14:55のバスで駅へ。（写真：MaedaAkihiko / CC BY-SA 4.0）",
            "photo": [
              "kaeri",
              0
            ],
            "note": "札幌17:30"
          }
        ],
        "dealsLead": "特急は札幌→洞爺が片道6,690円。宿代のほかは、バスと、乗ったもの・入ったものの分だけです。",
        "deals": [
          {
            "name": "特急北斗 札幌→洞爺",
            "price": "片道6,690円",
            "text": "乗車券3,960円＋指定席2,730円。全車指定席。レールパスも使えます。",
            "url": "https://www.jrhokkaido.co.jp/global/english/ticket/railpass/index.html"
          },
          {
            "name": "道南バス",
            "price": "400〜700円",
            "text": "洞爺駅〜洞爺湖温泉400円、洞爺湖温泉〜昭和新山400円、洞爺駅〜昭和新山700円。ICカード不可。",
            "url": "https://www.donanbus.co.jp/cms/wp-content/uploads/2026/09/7_R8.10.1_toya.pdf"
          },
          {
            "name": "有珠山ロープウェイ",
            "price": "往復2,000円",
            "text": "冬は9:00〜16:00、15分おき。",
            "url": "https://usuzan.hokkaido.jp/ja/"
          },
          {
            "name": "洞爺湖汽船（遊覧船）",
            "price": "1,800円",
            "text": "冬は毎正時、約45分。夏は中島に降りられます。",
            "url": "https://www.toyakokisen.com/price/"
          },
          {
            "name": "火山科学館",
            "price": "800円",
            "text": "月曜休み。冬は10:00〜16:00。",
            "url": "http://www.toyako-vc.jp/revise.php/"
          }
        ]
      }
    },
    "courseDay": "札幌から\n日帰り",
    "courseStop": "札幌〜函館の\n途中に寄る",
    "courseStay": "洞爺湖温泉に\n1泊"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Lake Toya MAP",
    "titleMain": "Lake Toya",
    "titleSub": "洞爺湖",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. The timetable follows winter (December–February) sunsets; what changes from spring to autumn is inside each spot. Train and bus times are the same on weekdays and Saturdays. The dotted line shows the order, not the actual path.",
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
    "credit": "Text: Toshi / Photos: Wikimedia Commons (the author and license are shown on each photo); the night photo of Sapporo Station by Toshi<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Sapporo Station, Toya Station and the station home are always included.",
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
    "swMode": "How to go",
    "intro": {
      "favLabel": "Highlight",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "Trains, buses and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Dec 6, 2026 with the official sites and a route planner (8 and 12 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a course",
          "text": "Use the buttons above the list: a day trip from Sapporo, a stopover between Sapporo and Hakodate, or a night at Toyako Onsen. The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "Only the places that fit the timetable are selected to start with. Tap “Want to go” or “Going” to change them."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (closing days, cash only, tattoos, winter tips) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "footer1": "An original map by Toshi, put together from official websites and other sources, with photos from Wikimedia Commons."
    },
    "introFor": {
      "day": {
        "kicker": "A day trip from Sapporo",
        "h1": "Up a volcano by ropeway, out to the middle of the lake by boat, sunset from a foot bath.",
        "lead": "Lake Toya is a round lake made by eruptions. On its south shore stand Mt. Usu and Showa-shinzan, still steaming, and the craters of the 2000 eruption lie right behind the hot-spring town. Take the 8:43 express from Sapporo to Toya and a bus straight to Showa-shinzan, then ride the ropeway up Mt. Usu. In the afternoon, a cruise around Nakajima island, the volcano museum and sunset from the lakeside foot bath. Warm up in a hotel bath, see the winter light tunnel and have dinner, then take the 19:47 express back to Sapporo (21:41).",
        "favName": "Lake Toya and Nakajima in winter",
        "favText": "Nakajima in the middle of the lake, snowy Mt. Yotei behind. (Photo: Toyako Town / CC BY 4.0)",
        "favPhoto": [
          "ashiyu",
          0
        ],
        "who": [
          "Every seat on the Hokuto is reserved. Sapporo → Toya is ¥6,690 one way. JR Hokkaido Rail Pass accepted",
          "Toya Station is outside the IC-card area, and Donan buses take no IC cards (cash, contactless card or QR)",
          "The last bus from Toyako Onsen is 18:50. For the nightly fireworks (from 20:45, spring to autumn), stay the night",
          "The ropeway runs 9:00–16:00 in winter and closes for inspection in January (12–31 January in 2026)",
          "From November to late April the cruise does not land on Nakajima (a 45-minute loop)",
          "The volcano museum closes on Mondays. The volcano trails are closed from November to mid-April",
          "Day baths and tattoos: Manseikaku and Sun Palace say no; the others do not say. Foot and hand baths have no front desk",
          "By highway bus (booking required, ¥3,700): Sapporo-ekimae 7:40 → Toyako Onsen 10:20"
        ],
        "dayHead": "The day",
        "day": [
          {
            "time": "8:43",
            "area": "Sapporo",
            "title": "Hokuto 6 to Toya",
            "text": "Toya 10:38, then the 11:00 bus to Showa-shinzan. (Photo: MaedaAkihiko / CC BY-SA 4.0)",
            "photo": [
              "sapporo",
              2
            ],
            "note": "Toya 10:38"
          },
          {
            "time": "11:45",
            "area": "Mt. Usu",
            "title": "Up the ropeway",
            "text": "The lake and Nakajima on one side, the crater basin on the other. (Photo: 663highland / CC BY 2.5)",
            "photo": [
              "ropeway",
              0
            ],
            "note": "¥2,000 return"
          },
          {
            "time": "12:40",
            "area": "Showa-shinzan",
            "title": "Lunch at the foot",
            "text": "The mountain that rose from a wheat field. Bus to the lake at 13:15. (Photo: 663highland / CC BY 2.5)",
            "photo": [
              "showa",
              0
            ],
            "note": "Bus 13:15"
          },
          {
            "time": "14:00",
            "area": "Toyako Onsen",
            "title": "Cruise around Nakajima",
            "text": "Hourly in winter, about 45 minutes. (Photo: 663highland / CC BY 2.5)",
            "photo": [
              "kisen",
              0
            ],
            "note": "¥1,800"
          },
          {
            "time": "14:55",
            "area": "Toyako Onsen",
            "title": "Volcano Science Museum",
            "text": "Film of the 2000 eruption, and the craters behind the town. (Photo: Raki_Man / CC BY 3.0)",
            "photo": [
              "vc",
              0
            ]
          },
          {
            "time": "15:40",
            "area": "Lakeside",
            "title": "Sunset from the foot bath",
            "text": "Sunset is around 16:05 in December. (Photo: 洞爺湖町 / CC BY 4.0)",
            "photo": [
              "ashiyu",
              0
            ]
          },
          {
            "time": "16:15",
            "area": "Toyako Onsen",
            "title": "A hotel day bath",
            "text": "From ¥500. Ten hand baths around town too. (Photo: Soica2001 / public domain)",
            "photo": [
              "yu",
              0
            ]
          },
          {
            "time": "17:25",
            "area": "Toyako Onsen",
            "title": "Light tunnel and dinner",
            "text": "Lit from 17:00 in winter. (Photo: inunami / CC BY 2.0)",
            "photo": [
              "machi",
              0
            ]
          },
          {
            "time": "19:47",
            "area": "Toya",
            "title": "Hokuto 19 to Sapporo",
            "text": "The last bus leaves Toyako Onsen at 18:50. (Photo: MaedaAkihiko / CC BY-SA 4.0)",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Sapporo 21:41"
          }
        ],
        "dealsLead": "The express is ¥6,690 each way (the highway bus ¥3,700). At the lake you pay only for buses and what you ride or enter.",
        "deals": [
          {
            "name": "Hokuto, Sapporo → Toya",
            "price": "¥6,690 one way",
            "text": "Fare ¥3,960 + reserved seat ¥2,730. All seats reserved. Rail Pass accepted.",
            "url": "https://www.jrhokkaido.co.jp/global/english/ticket/railpass/index.html"
          },
          {
            "name": "Highway bus, Sapporo → Toyako Onsen",
            "price": "¥3,700",
            "text": "Booking required (up to 2 hours before). No IC cards.",
            "url": "https://travel.willer.co.jp/brand/donanbus/"
          },
          {
            "name": "Donan bus",
            "price": "¥400–700",
            "text": "Toya Station–Toyako Onsen ¥400, Toyako Onsen–Showa-shinzan ¥400, Toya Station–Showa-shinzan ¥700. No IC cards.",
            "url": "https://www.donanbus.co.jp/cms/wp-content/uploads/2026/09/7_R8.10.1_toya.pdf"
          },
          {
            "name": "Mt. Usu Ropeway",
            "price": "¥2,000 return",
            "text": "9:00–16:00 in winter, every 15 minutes.",
            "url": "https://usuzan.hokkaido.jp/en/"
          },
          {
            "name": "Lake Toya cruise",
            "price": "¥1,800",
            "text": "Hourly in winter, about 45 minutes. Landing on Nakajima in summer.",
            "url": "https://www.toyakokisen.com/price/"
          },
          {
            "name": "Volcano Science Museum",
            "price": "¥800",
            "text": "Closed Mondays. 10:00–16:00 in winter.",
            "url": "http://www.toyako-vc.jp/revise.php/"
          },
          {
            "name": "Hotel day baths",
            "price": "¥500–1,500",
            "text": "Hokkai Hotel ¥500, Grand Toya ¥600 and others.",
            "url": "https://www.laketoya.com/toyawp/wp-content/uploads/2026/04/2ad364799ce75c4b718ab0d1ed427786.pdf"
          }
        ]
      },
      "stop": {
        "kicker": "A stopover between Sapporo and Hakodate",
        "h1": "On your way to Hakodate, get off at Toya for the volcano and the lake.",
        "lead": "The Hokuto express between Sapporo and Hakodate stops at Toya, close to the lake. A Sapporo–Hakodate fare ticket lets you break the journey there, so put your bags in a station locker, ride the Mt. Usu Ropeway, see Showa-shinzan, cruise around Nakajima and watch the sunset from the lakeside foot bath before an evening express to Hakodate. The 8:43 Hokuto 6 from Sapporo reaches Toya at 10:38; the 18:48 Hokuto 20 gets to Hakodate at 20:39. Going the other way, come on the 8:56 Hokuto 5 from Hakodate and leave on the 19:47 Hokuto 19 to Sapporo.",
        "favName": "Lake Toya and Nakajima in winter",
        "favText": "Nakajima in the middle of the lake, snowy Mt. Yotei behind. (Photo: Toyako Town / CC BY 4.0)",
        "favPhoto": [
          "ashiyu",
          0
        ],
        "who": [
          "One Sapporo–Hakodate fare ticket allows a stopover at Toya (not with IC cards). Reserve seats on both trains",
          "Coin lockers at Toya Station: ¥500 medium, ¥700 and ¥800 large (up to 3 days)",
          "Donan buses take no IC cards (cash, contactless card or QR)",
          "The ropeway runs 9:00–16:00 in winter; it closed for inspection 12–31 January in 2026",
          "From November to late April the cruise does not land on Nakajima",
          "The volcano museum closes on Mondays",
          "Day baths and tattoos: Manseikaku and Sun Palace say no; ask at the others",
          "Snow can delay the express. Let your Hakodate hotel know you may arrive late"
        ],
        "dayHead": "The day",
        "day": [
          {
            "time": "10:38",
            "area": "Toya Station",
            "title": "Stop over, bags in a locker",
            "text": "On the 8:43 Hokuto 6 from Sapporo. The 11:00 bus to Showa-shinzan. (Photo: inunami / CC BY 2.0)",
            "photo": [
              "eki",
              0
            ],
            "note": "Bus 11:00"
          },
          {
            "time": "11:45",
            "area": "Mt. Usu",
            "title": "Up the ropeway",
            "text": "The lake and Nakajima on one side, the crater basin on the other. (Photo: 663highland / CC BY 2.5)",
            "photo": [
              "ropeway",
              0
            ],
            "note": "¥2,000 return"
          },
          {
            "time": "12:40",
            "area": "Showa-shinzan",
            "title": "Lunch at the foot",
            "text": "Bus to the lake at 13:15. (Photo: 663highland / CC BY 2.5)",
            "photo": [
              "showa",
              0
            ],
            "note": "Bus 13:15"
          },
          {
            "time": "14:00",
            "area": "Toyako Onsen",
            "title": "Cruise around Nakajima",
            "text": "Hourly in winter, about 45 minutes. (Photo: 663highland / CC BY 2.5)",
            "photo": [
              "kisen",
              0
            ],
            "note": "¥1,800"
          },
          {
            "time": "14:55",
            "area": "Toyako Onsen",
            "title": "Volcano Science Museum",
            "text": "Film of the 2000 eruption, and the craters behind the town. (Photo: Raki_Man / CC BY 3.0)",
            "photo": [
              "vc",
              0
            ]
          },
          {
            "time": "15:40",
            "area": "Lakeside",
            "title": "Sunset from the foot bath",
            "text": "Sunset is around 16:05 in December. (Photo: 洞爺湖町 / CC BY 4.0)",
            "photo": [
              "ashiyu",
              0
            ]
          },
          {
            "time": "16:15",
            "area": "Toyako Onsen",
            "title": "A hotel day bath",
            "text": "Out by 16:55. (Photo: Soica2001 / public domain)",
            "photo": [
              "yu",
              0
            ]
          },
          {
            "time": "17:00",
            "area": "Toyako Onsen",
            "title": "Light tunnel and dinner",
            "text": "The 18:05 bus to the station. (Photo: inunami / CC BY 2.0)",
            "photo": [
              "machi",
              0
            ],
            "note": "Bus 18:05"
          },
          {
            "time": "18:48",
            "area": "Toya",
            "title": "Hokuto 20 to Hakodate",
            "text": "Collect your bags from the locker first. (Photo: MaedaAkihiko / CC BY-SA 4.0)",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Hakodate 20:39"
          }
        ],
        "dealsLead": "One Sapporo → Hakodate fare ticket (¥6,600) with a stopover at Toya, plus a reserved seat of ¥2,730 for each of the two trains.",
        "deals": [
          {
            "name": "Fare ticket, Sapporo → Hakodate",
            "price": "¥6,600",
            "text": "Over 100 km, so you can break the journey at Toya.",
            "url": "https://www.jrhokkaido.co.jp/faq/qa0024.html"
          },
          {
            "name": "Reserved seats, Sapporo → Toya and Toya → Hakodate",
            "price": "¥2,730 each",
            "text": "All seats reserved. Nothing extra with a Rail Pass.",
            "url": "https://www.jrhokkaido.co.jp/global/english/ticket/railpass/index.html"
          },
          {
            "name": "Coin lockers, Toya Station",
            "price": "¥500–800",
            "text": "5 medium, 16 large. Up to 3 days.",
            "url": "https://www.jrhokkaido.co.jp/network/locker/locker.pdf"
          },
          {
            "name": "Donan bus",
            "price": "¥400–700",
            "text": "Toya Station–Toyako Onsen ¥400, Toyako Onsen–Showa-shinzan ¥400, Toya Station–Showa-shinzan ¥700. No IC cards.",
            "url": "https://www.donanbus.co.jp/cms/wp-content/uploads/2026/09/7_R8.10.1_toya.pdf"
          },
          {
            "name": "Mt. Usu Ropeway",
            "price": "¥2,000 return",
            "text": "9:00–16:00 in winter, every 15 minutes.",
            "url": "https://usuzan.hokkaido.jp/en/"
          },
          {
            "name": "Lake Toya cruise",
            "price": "¥1,800",
            "text": "Hourly in winter, about 45 minutes. Landing on Nakajima in summer.",
            "url": "https://www.toyakokisen.com/price/"
          },
          {
            "name": "Volcano Science Museum",
            "price": "¥800",
            "text": "Closed Mondays. 10:00–16:00 in winter.",
            "url": "http://www.toyako-vc.jp/revise.php/"
          },
          {
            "name": "Hotel day baths",
            "price": "¥500–1,500",
            "text": "Hokkai Hotel ¥500, Grand Toya ¥600 and others.",
            "url": "https://www.laketoya.com/toyawp/wp-content/uploads/2026/04/2ad364799ce75c4b718ab0d1ed427786.pdf"
          }
        ]
      },
      "stay": {
        "kicker": "A night at Toyako Onsen",
        "h1": "Fireworks or a tunnel of lights at night, the quiet lake in the morning, then the eruption sites and the boat.",
        "lead": "Stay a night and you add Lake Toya’s evening and morning: fireworks over the water every night from spring to autumn, a tunnel of lights in the town in winter. Day 1: the 8:43 express from Sapporo to Toya, lunch, then the Mt. Usu Ropeway and Showa-shinzan, sunset from the lakeside foot bath, and your hotel. Day 2: the volcano museum and the lake cruise (plus the Nishiyama crater trail in the morning from spring to autumn), lunch, and the 15:30 express to Sapporo (17:30). You can go on to Hakodate instead.",
        "favName": "Lake Toya and Nakajima in winter",
        "favText": "Nakajima in the middle of the lake, snowy Mt. Yotei behind. (Photo: Toyako Town / CC BY 4.0)",
        "favPhoto": [
          "ashiyu",
          0
        ],
        "who": [
          "Every seat on the Hokuto is reserved. Sapporo → Toya is ¥6,690 one way. JR Hokkaido Rail Pass accepted",
          "From a lake-view room you can watch the spring-to-autumn fireworks (from 20:45)",
          "Tattoos in the large baths: Manseikaku and Sun Palace say no; ask at the others. A room with its own hot-spring bath avoids the question",
          "Accommodation tax and bathing tax are added to the room rate",
          "Donan buses take no IC cards. From Showa-shinzan there is no bus between 13:15 and 15:05",
          "The ropeway runs 9:00–16:00 in winter and closes for inspection in January",
          "The volcano trails (Konpira, Nishiyama) open only from 25 April to 30 October"
        ],
        "dayHead": "The two days",
        "day": [
          {
            "time": "8:43",
            "area": "Day 1 · Sapporo",
            "title": "Hokuto 6 to Toya",
            "text": "Toya 10:38, then the 11:00 bus to Toyako Onsen. (Photo: Toshi)",
            "photo": [
              "sapporo",
              0
            ],
            "note": "Toya 10:38"
          },
          {
            "time": "11:30",
            "area": "Day 1 · Toyako Onsen",
            "title": "Bags to the hotel, lunch",
            "text": "The 12:50 bus to Showa-shinzan. (Photo: Wakimasa / public domain)",
            "photo": [
              "machi",
              2
            ],
            "note": "Bus 12:50"
          },
          {
            "time": "13:15",
            "area": "Day 1 · Mt. Usu",
            "title": "Up the ropeway",
            "text": "Look down on the town and the lake. (Photo: 663highland / CC BY 2.5)",
            "photo": [
              "ropeway",
              1
            ],
            "note": "¥2,000 return"
          },
          {
            "time": "14:15",
            "area": "Day 1 · Showa-shinzan",
            "title": "Showa-shinzan and a café",
            "text": "The 15:05 bus back to town. (Photo: Raita Futo / CC BY 2.0)",
            "photo": [
              "showa",
              1
            ],
            "note": "Bus 15:05"
          },
          {
            "time": "15:25",
            "area": "Day 1 · Lakeside",
            "title": "Sunset from the foot bath",
            "text": "Around 16:05 in December. (Photo: 洞爺湖町 / CC BY 4.0)",
            "photo": [
              "ashiyu",
              0
            ]
          },
          {
            "time": "16:15",
            "area": "Day 1 · Hotel",
            "title": "Hot spring and dinner",
            "text": "A lake-view room is worth it. (Photo: tiseb / CC BY 2.0)",
            "photo": [
              "yado",
              0
            ]
          },
          {
            "time": "19:30",
            "area": "Day 1 · Evening",
            "title": "Light tunnel or fireworks",
            "text": "Lights in winter; fireworks from 20:45 from spring to autumn. (Photo: hasano_jp / CC BY 3.0)",
            "photo": [
              "yoru",
              0
            ]
          },
          {
            "time": "10:00",
            "area": "Day 2 · Toyako Onsen",
            "title": "Volcano Science Museum",
            "text": "Spring to autumn, the Nishiyama crater trail first. (Photo: Raki_Man / CC BY 3.0)",
            "photo": [
              "vc",
              0
            ]
          },
          {
            "time": "11:00",
            "area": "Day 2 · Toyako Onsen",
            "title": "Cruise to Nakajima",
            "text": "A 45-minute loop in winter. (Photo: ブルーノ・プラス / CC BY-SA 4.0)",
            "photo": [
              "kisen",
              1
            ],
            "note": "¥1,800"
          },
          {
            "time": "15:30",
            "area": "Day 2 · Toya",
            "title": "Hokuto 13 to Sapporo",
            "text": "After lunch, the 14:55 bus to the station. (Photo: MaedaAkihiko / CC BY-SA 4.0)",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Sapporo 17:30"
          }
        ],
        "dealsLead": "The express is ¥6,690 each way. Beyond the hotel, you pay only for buses and what you ride or enter.",
        "deals": [
          {
            "name": "Hokuto, Sapporo → Toya",
            "price": "¥6,690 one way",
            "text": "Fare ¥3,960 + reserved seat ¥2,730. All seats reserved. Rail Pass accepted.",
            "url": "https://www.jrhokkaido.co.jp/global/english/ticket/railpass/index.html"
          },
          {
            "name": "Donan bus",
            "price": "¥400–700",
            "text": "Toya Station–Toyako Onsen ¥400, Toyako Onsen–Showa-shinzan ¥400, Toya Station–Showa-shinzan ¥700. No IC cards.",
            "url": "https://www.donanbus.co.jp/cms/wp-content/uploads/2026/09/7_R8.10.1_toya.pdf"
          },
          {
            "name": "Mt. Usu Ropeway",
            "price": "¥2,000 return",
            "text": "9:00–16:00 in winter, every 15 minutes.",
            "url": "https://usuzan.hokkaido.jp/en/"
          },
          {
            "name": "Lake Toya cruise",
            "price": "¥1,800",
            "text": "Hourly in winter, about 45 minutes. Landing on Nakajima in summer.",
            "url": "https://www.toyakokisen.com/price/"
          },
          {
            "name": "Volcano Science Museum",
            "price": "¥800",
            "text": "Closed Mondays. 10:00–16:00 in winter.",
            "url": "http://www.toyako-vc.jp/revise.php/"
          }
        ]
      }
    },
    "courseDay": "From Sapporo\nday trip",
    "courseStop": "Stopover\nSapporo–Hakodate",
    "courseStay": "A night at\nToyako Onsen"
  }
};
