/* Page texts in Japanese and English.
   Toshi 個人のマップ。加賀温泉郷の1日（金沢駅のまわりのホテルから日帰り）。写真はすべてオーナーの写真（写真アプリ、2023〜2026年）。
   コースは2つ（一覧の上のボタン）：yamanaka＝山中温泉と山代温泉（data/routes/kaga-onsen.json）、natadera＝那谷寺まで（kaga-onsen-natadera.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/kaga-onsen.json の sources）。
   紹介文の「金沢が雨の日や、歩き疲れて…」は金沢のページのオーナーの文。直すときはこのファイルを直接直してよい */
window.KAGA_ONSEN_I18N = {
  "ja": {
    "htmlLang": "ja",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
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
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。",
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
    "swMode": "回り方",
    "docTitle": "加賀温泉郷の1日 金沢から Kaga Onsen MAP",
    "titleMain": "加賀温泉郷の1日",
    "titleSub": "Kaga Onsen, a day trip from Kanazawa",
    "listNote": "番号は回る順番です。点線は順番を示す線で、実際の道ではありません。バスは本数が少ないので、乗る時刻を先に見ておきます。",
    "credit": "写真・文章：Toshi<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "checked": "{d}に公式サイトや観光協会、乗換案内とバスの時刻表で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
    "swCourse": "コース",
    "courseAria": "コース",
    "courseYamanaka": "9時半に出発\n山中温泉と山代温泉",
    "courseNatadera": "8時半に出発\n那谷寺まで",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・バス・お風呂",
      "dealsMore": "公式サイト・時刻表で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、各施設・観光協会の公式サイト、北鉄とキャン・バスの時刻表、乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "コースを選ぶ",
          "text": "一覧の上のボタンで「山中温泉と山代温泉」（9時半に出発）と「那谷寺まで」（8時半に出発）を選べます。時間割と番号が変わります。"
        },
        {
          "title": "バスの時刻を先に見る",
          "text": "温泉の間のバスは30〜60分に1本。各スポットの「おすすめの時間」は、乗るバスに合わせてあります。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの曜日・払い方・タトゥーのことなど、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "dealsLead": "金沢から加賀温泉までは在来線で880円。温泉の間は北鉄バス（330〜470円）とキャン・バス（500円）。総湯は500〜700円です。",
      "deals": [
        {
          "name": "IRいしかわ鉄道 金沢→加賀温泉",
          "price": "880円",
          "text": "46分。ICOCA・Suicaなどが使えます。新幹線なら自由席2,640円で18分。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "北鉄バス 加賀温泉駅→山中温泉",
          "price": "470円",
          "text": "山中温泉→山代温泉330円、山代温泉→駅290円。現金かタッチ決済（Suica不可）。",
          "url": "https://www.hokutetsu.co.jp/_wp/wp-content/uploads/2026/03/timetable_kaga_20260315.pdf"
        },
        {
          "name": "キャン・バス",
          "price": "500円",
          "text": "1回。1日デジタルチケット1,300円（車内では買えません）。",
          "url": "http://kaga-canbus.jp/"
        },
        {
          "name": "総湯 菊の湯（山中）",
          "price": "500円",
          "text": "7:00〜22:00。第2・第4火曜休み。",
          "url": "https://www.yamanaka-spa.or.jp/highlights/landmark/"
        },
        {
          "name": "古総湯・総湯（山代）",
          "price": "700円・500円",
          "text": "共通券1,000円。第4水曜の午前は休み。",
          "url": "https://yamashiro-spa.or.jp/spa/"
        },
        {
          "name": "那谷寺",
          "price": "1,000円",
          "text": "9:15〜16:00。",
          "url": "https://natadera.com/hiakan/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです。写真はすべて自分で撮ったものです。"
    },
    "introFor": {
      "yamanaka": {
        "kicker": "金沢から日帰り（9時半ごろに出発）",
        "h1": "渓谷の遊歩道を歩いて、明治の総湯で温まる。",
        "lead": "山中温泉では、ひのきのこおろぎ橋から、川のすぐそばの遊歩道を歩いて紫色のあやとりはしへ。温泉街のゆげ街道でコロッケをつまんで、男湯と女湯が別々の建物の総湯「菊の湯」へ。午後は山代温泉へ移って、明治の総湯を復元した古総湯で昔ながらの湯あみ。夕方、湯の曲輪のちょうちんに明かりが入るのを見てから金沢へ。金沢が雨の日や、歩き疲れて足がくたくたのときに、温泉でしっかりくつろげる1日です。",
        "favName": "鶴仙渓の遊歩道",
        "favText": "こおろぎ橋からあやとりはしまで。紅葉は2026年11月13日。",
        "favPhoto": [
          "kakusenkei",
          0
        ],
        "who": [
          "北鉄の路線バスではSuicaなどの交通系ICカードが使えません。現金かクレジットカードのタッチ決済で",
          "温泉の間のバスは30〜60分に1本。帰りは山代温泉17:25発（最終18:49）",
          "菊の湯は第2・第4火曜、山代の総湯・古総湯は第4水曜の午前が休み",
          "3つの総湯とも、タトゥーについて公式サイトに書かれていません（要確認）",
          "古総湯は体を洗う場所がありません。洗いたいときはとなりの総湯へ",
          "いろは草庵は水曜、九谷焼窯跡展示館は火曜が休み"
        ],
        "day": [
          {
            "time": "9:30",
            "area": "金沢",
            "title": "IRいしかわ鉄道で加賀温泉へ",
            "text": "46分、880円。",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "加賀温泉10:16"
          },
          {
            "time": "10:30",
            "area": "加賀温泉駅",
            "title": "北鉄バスで山中温泉へ",
            "text": "2番のりば。こおろぎ橋11:05着。",
            "photo": [
              "kagaeki",
              2
            ]
          },
          {
            "time": "11:05",
            "area": "山中温泉",
            "title": "鶴仙渓を歩く",
            "text": "こおろぎ橋からあやとりはし、黒谷橋へ。",
            "photo": [
              "kakusenkei",
              0
            ]
          },
          {
            "time": "12:15",
            "area": "山中温泉",
            "title": "ゆげ街道でお昼",
            "text": "いづみや精肉店のコロッケも。",
            "photo": [
              "yuge",
              1
            ]
          },
          {
            "time": "13:15",
            "area": "山中温泉",
            "title": "総湯 菊の湯",
            "text": "男湯と女湯が別の建物。",
            "photo": [
              "kikunoyu",
              0
            ]
          },
          {
            "time": "14:20",
            "area": "山代温泉",
            "title": "古総湯と湯の曲輪",
            "text": "明治の総湯で湯あみ。",
            "photo": [
              "yamashiro",
              0
            ]
          },
          {
            "time": "17:25",
            "area": "山代温泉",
            "title": "バスで駅へ、電車で金沢へ",
            "text": "晩ごはんは金沢駅の魚がし食堂で。",
            "photo": [
              "kaeri",
              1
            ],
            "note": "金沢18:40"
          }
        ]
      },
      "natadera": {
        "kicker": "金沢から日帰り（8時半ごろに出発）",
        "h1": "朝の渓谷、明治の総湯、白い岩山のお寺。",
        "lead": "少し早めに出て、人の少ない朝の鶴仙渓を歩きます。山中温泉でお昼を食べたら、バスで山代温泉へ。古総湯で温まってから、周遊バスのキャン・バスで那谷寺へ。白い岩山の奇岩遊仙境と、岩に寄りそうように建つ本殿。秋は境内がもみじで赤く染まります。夕方の電車で金沢に戻ります。",
        "favName": "那谷寺の奇岩遊仙境",
        "favText": "2026年11月13日の紅葉。",
        "favPhoto": [
          "natadera",
          0
        ],
        "who": [
          "那谷寺は16:00まで。キャン・バスは満員だと乗れないことがあります",
          "北鉄の路線バスではSuicaが使えません。キャン・バスは1回500円を現金で（1日乗り放題はデジタルチケット）",
          "山代の総湯・古総湯は第4水曜の午前が休み。タトゥーについては公式サイトに書かれていません（要確認）",
          "古総湯は体を洗う場所がありません",
          "雨や雪のあとの鶴仙渓は、道がすべりやすくなります"
        ],
        "day": [
          {
            "time": "8:36",
            "area": "金沢",
            "title": "IRいしかわ鉄道で加賀温泉へ",
            "text": "46分、880円。",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "加賀温泉9:22"
          },
          {
            "time": "9:50",
            "area": "加賀温泉駅",
            "title": "北鉄バスで山中温泉へ",
            "text": "10:23着、470円。",
            "photo": [
              "kagaeki",
              0
            ]
          },
          {
            "time": "10:40",
            "area": "山中温泉",
            "title": "朝の鶴仙渓",
            "text": "こおろぎ橋からあやとりはしへ。",
            "photo": [
              "kakusenkei",
              1
            ]
          },
          {
            "time": "11:45",
            "area": "山中温泉",
            "title": "ゆげ街道でお昼",
            "text": "12:43のバスで山代温泉へ。",
            "photo": [
              "yuge",
              0
            ]
          },
          {
            "time": "13:05",
            "area": "山代温泉",
            "title": "古総湯でひと風呂",
            "text": "14:11のキャン・バスへ。",
            "photo": [
              "yamashiro",
              0
            ]
          },
          {
            "time": "14:25",
            "area": "那谷寺",
            "title": "奇岩遊仙境と本殿",
            "text": "16:00まで。",
            "photo": [
              "natadera",
              0
            ]
          },
          {
            "time": "16:17",
            "area": "那谷寺",
            "title": "キャン・バスで駅へ",
            "text": "平日はIR17:07、土日祝は新幹線17:18で金沢へ。",
            "photo": [
              "natadera",
              9
            ],
            "note": "加賀温泉16:56"
          }
        ]
      }
    }
  },
  "en": {
    "htmlLang": "en",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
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
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set.",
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
    "swMode": "How to go",
    "docTitle": "Kaga Onsen MAP: a day trip from Kanazawa",
    "titleMain": "Kaga Onsen",
    "titleSub": "加賀温泉郷の1日 金沢から",
    "listNote": "Numbers show the order. The dotted line shows the order, not the actual path. Buses are infrequent, so check your departure times first.",
    "credit": "Photos &amp; text: Toshi<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "checked": "Checked on official websites, tourism associations, a route planner and the bus timetables on {d}. Details can change, so please check before you go.",
    "swCourse": "Course",
    "courseAria": "Course",
    "courseYamanaka": "Leave around 9:30\nYamanaka & Yamashiro",
    "courseNatadera": "Leave around 8:30\nOn to Natadera",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, buses and baths",
      "dealsMore": "See official site or timetable",
      "dealsNote": "Per adult. Checked on Nov 29, 2026 with the official sites, tourism associations, the Hokutetsu and CANBUS timetables and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a course",
          "text": "Use the buttons above the list: Yamanaka & Yamashiro (leave around 9:30) or On to Natadera (leave around 8:30). The timetable and numbers change."
        },
        {
          "title": "Check the buses first",
          "text": "Buses between the hot springs run every 30–60 minutes. The suggested times at each spot are set around the buses you’ll take."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (closing days, payment, tattoos) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "dealsLead": "Kanazawa to Kaga-Onsen is ¥880 by local train. Between the hot springs, Hokutetsu buses cost ¥330–470 and CANBUS ¥500. The public baths are ¥500–700.",
      "deals": [
        {
          "name": "IR Ishikawa Railway, Kanazawa → Kaga-Onsen",
          "price": "¥880",
          "text": "46 minutes; ICOCA, Suica etc. work. The Shinkansen takes 18 minutes, ¥2,640 non-reserved.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Hokutetsu bus, Kaga-Onsen → Yamanaka",
          "price": "¥470",
          "text": "Yamanaka → Yamashiro ¥330, Yamashiro → station ¥290. Cash or contactless card (no Suica).",
          "url": "https://www.hokutetsu.co.jp/_wp/wp-content/uploads/2026/03/timetable_kaga_20260315.pdf"
        },
        {
          "name": "CANBUS",
          "price": "¥500",
          "text": "Per ride. Digital day pass ¥1,300 (not sold on board).",
          "url": "http://kaga-canbus.jp/english.php"
        },
        {
          "name": "Kiku-no-yu (Yamanaka)",
          "price": "¥500",
          "text": "7:00–22:00. Closed 2nd and 4th Tuesdays.",
          "url": "https://www.yamanaka-spa.or.jp/highlights/landmark/"
        },
        {
          "name": "Ko-soyu / Soyu (Yamashiro)",
          "price": "¥700 / ¥500",
          "text": "Both for ¥1,000. Closed 4th Wednesday mornings.",
          "url": "https://yamashiro-spa.or.jp/spa/"
        },
        {
          "name": "Natadera",
          "price": "¥1,000",
          "text": "9:15–16:00.",
          "url": "https://natadera.com/hiakan/"
        }
      ],
      "footer1": "An original map made by Toshi, with his own photos."
    },
    "introFor": {
      "yamanaka": {
        "kicker": "Day trip from Kanazawa (leave around 9:30)",
        "h1": "Walk the gorge path, then soak in a Meiji-era bathhouse.",
        "lead": "In Yamanaka Onsen, walk from the cypress Korogi Bridge along a path right beside the river to the purple Ayatori Bridge. Snack on croquettes on Yuge Kaido, then bathe at Kiku-no-yu, where the men’s and women’s baths are separate buildings. In the afternoon move on to Yamashiro Onsen and soak the old way at Ko-soyu, a rebuilt Meiji bathhouse. Watch the lanterns of the Yunogawa square come on, then head back to Kanazawa. A good day for when it’s raining in Kanazawa, or your legs are tired from walking.",
        "favName": "The Kakusenkei gorge path",
        "favText": "From Korogi Bridge to Ayatori Bridge. Autumn colour on 13 November 2026.",
        "favPhoto": [
          "kakusenkei",
          0
        ],
        "who": [
          "Hokutetsu route buses don’t take Suica or other transport IC cards: pay cash or tap a contactless credit card",
          "Buses between the hot springs run every 30–60 minutes. Back from Yamashiro at 17:25 (last bus 18:49)",
          "Kiku-no-yu closes on the 2nd and 4th Tuesdays; Yamashiro’s Soyu and Ko-soyu on the 4th Wednesday morning",
          "None of the three public baths says anything about tattoos on its website (please check)",
          "Ko-soyu has no washing area; use the Soyu next door if you want to wash",
          "Iroha Soan closes on Wednesdays, the Kutani Kiln Museum on Tuesdays"
        ],
        "day": [
          {
            "time": "9:30",
            "area": "Kanazawa",
            "title": "IR Ishikawa Railway to Kaga-Onsen",
            "text": "46 minutes, ¥880.",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "Kaga-Onsen 10:16"
          },
          {
            "time": "10:30",
            "area": "Kaga-Onsen Sta.",
            "title": "Hokutetsu bus to Yamanaka",
            "text": "Stop 2. Korogi-bashi at 11:05.",
            "photo": [
              "kagaeki",
              2
            ]
          },
          {
            "time": "11:05",
            "area": "Yamanaka",
            "title": "Walk the Kakusenkei gorge",
            "text": "Korogi Bridge to Ayatori and Kurotani bridges.",
            "photo": [
              "kakusenkei",
              0
            ]
          },
          {
            "time": "12:15",
            "area": "Yamanaka",
            "title": "Lunch on Yuge Kaido",
            "text": "And Izumiya’s croquettes.",
            "photo": [
              "yuge",
              1
            ]
          },
          {
            "time": "13:15",
            "area": "Yamanaka",
            "title": "Kiku-no-yu public bath",
            "text": "Separate buildings for men and women.",
            "photo": [
              "kikunoyu",
              0
            ]
          },
          {
            "time": "14:20",
            "area": "Yamashiro",
            "title": "Ko-soyu and the Yunogawa square",
            "text": "Soak the old way in a Meiji bathhouse.",
            "photo": [
              "yamashiro",
              0
            ]
          },
          {
            "time": "17:25",
            "area": "Yamashiro",
            "title": "Bus to the station, train to Kanazawa",
            "text": "Dinner at Uogashi Shokudo in Kanazawa Station.",
            "photo": [
              "kaeri",
              1
            ],
            "note": "Kanazawa 18:40"
          }
        ]
      },
      "natadera": {
        "kicker": "Day trip from Kanazawa (leave around 8:30)",
        "h1": "A gorge in the morning, a Meiji bathhouse, a temple among pale crags.",
        "lead": "Leave a little earlier and walk the Kakusenkei gorge while it’s quiet. After lunch in Yamanaka, take the bus to Yamashiro, warm up at Ko-soyu, then ride the CANBUS loop bus to Natadera: pale crags rising over a garden and a hall built against the rock, red with maples in autumn. Back to Kanazawa on an early-evening train.",
        "favName": "Natadera’s crags",
        "favText": "Autumn colour on 13 November 2026.",
        "favPhoto": [
          "natadera",
          0
        ],
        "who": [
          "Natadera closes at 16:00. CANBUS can be too full to board",
          "Hokutetsu route buses don’t take Suica. CANBUS is ¥500 cash per ride (the day pass is a digital ticket)",
          "Yamashiro’s Soyu and Ko-soyu close on the 4th Wednesday morning. Nothing about tattoos on their website (please check)",
          "Ko-soyu has no washing area",
          "After rain or snow the gorge path is slippery"
        ],
        "day": [
          {
            "time": "8:36",
            "area": "Kanazawa",
            "title": "IR Ishikawa Railway to Kaga-Onsen",
            "text": "46 minutes, ¥880.",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "Kaga-Onsen 9:22"
          },
          {
            "time": "9:50",
            "area": "Kaga-Onsen Sta.",
            "title": "Hokutetsu bus to Yamanaka",
            "text": "Arrives 10:23, ¥470.",
            "photo": [
              "kagaeki",
              0
            ]
          },
          {
            "time": "10:40",
            "area": "Yamanaka",
            "title": "The gorge in the morning",
            "text": "Korogi Bridge to Ayatori Bridge.",
            "photo": [
              "kakusenkei",
              1
            ]
          },
          {
            "time": "11:45",
            "area": "Yamanaka",
            "title": "Lunch on Yuge Kaido",
            "text": "Then the 12:43 bus to Yamashiro.",
            "photo": [
              "yuge",
              0
            ]
          },
          {
            "time": "13:05",
            "area": "Yamashiro",
            "title": "A soak at Ko-soyu",
            "text": "For the 14:11 CANBUS.",
            "photo": [
              "yamashiro",
              0
            ]
          },
          {
            "time": "14:25",
            "area": "Natadera",
            "title": "The crags and the main hall",
            "text": "Open until 16:00.",
            "photo": [
              "natadera",
              0
            ]
          },
          {
            "time": "16:17",
            "area": "Natadera",
            "title": "CANBUS to the station",
            "text": "Then the 17:07 IR train (weekdays) or 17:18 Shinkansen (weekends).",
            "photo": [
              "natadera",
              9
            ],
            "note": "Kaga-Onsen 16:56"
          }
        ]
      }
    }
  }
};
