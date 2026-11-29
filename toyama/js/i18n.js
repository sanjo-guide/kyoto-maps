/* Page texts in Japanese and English.
   Toshi 個人のマップ。富山（金沢から日帰り）。写真はオーナーの写真（2024〜2026年）。
   コースは2つ（一覧の上のボタン）：late＝路面電車で岩瀬へ・一年中（data/routes/toyama.json）、early＝運河の船で岩瀬へ・3月下旬〜11月（toyama-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/toyama.json の sources）。直すときはこのファイルを直接直してよい */
window.TOYAMA_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "富山 金沢から日帰り Toyama MAP",
    "titleMain": "富山",
    "titleSub": "Toyama, a day trip from Kanazawa",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。電車の時刻は平日と土日で同じです（違うところは書いてあります）。点線は順番を示す線で、実際の道ではありません。",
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
    "checked": "{d}に公式サイトや富山市観光協会、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。金沢駅・富山駅・帰りの電車は、どの組み合わせでも入ります。",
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
    "swCourse": "岩瀬への行き方",
    "courseAria": "岩瀬への行き方",
    "courseLate": "路面電車で岩瀬へ\n一年中",
    "courseEarly": "運河の船で岩瀬へ\n3月下旬〜11月",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・船・入館料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、各施設の公式サイト・富山市観光協会と乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "岩瀬への行き方を選ぶ",
          "text": "一覧の上のボタンで「路面電車で岩瀬へ（一年中）」と「運河の船で岩瀬へ（3月下旬〜11月）」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。行かない場所は「行く」を押して外せます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの曜日、最終入館、現金のみなど、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "ガラス美術館の木の吹き抜け",
      "favText": "2階から見渡すと、斜めに重なる木の板が上の階まで続きます（2025年3月）。",
      "favPhoto": [
        "glass",
        0
      ],
      "dealsLead": "金沢→富山は新幹線の自由席で2,860円（在来線なら1,290円）。富山の中は市内電車が1回240円、1日フリーきっぷは650円。ガラス美術館は200円、馬場家は100円です。",
      "deals": [
        {
          "name": "北陸新幹線 金沢→富山",
          "price": "2,860円",
          "text": "自由席。22分。在来線なら1時間・1,290円。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "市内電車1日フリーきっぷ",
          "price": "650円",
          "text": "1回は240円。車内でも買えます。",
          "url": "https://www.chitetsu.co.jp/?p=84777"
        },
        {
          "name": "富山市ガラス美術館（常設展）",
          "price": "200円",
          "text": "高校生以下無料。第1・第3水曜休み。",
          "url": "https://toyama-glass-art-museum.jp/visitor/"
        },
        {
          "name": "馬場家",
          "price": "100円",
          "text": "高校生以下無料。",
          "url": "https://www.toyamashi-kankoukyoukai.jp/spot/babake/"
        },
        {
          "name": "沙石（唎酒）",
          "price": "1,500円",
          "text": "15分。木枡250円＋1杯ずつでも。火曜休み。",
          "url": "https://www.toyamashi-kankoukyoukai.jp/gourmet/%e6%b2%99%e7%9f%b3/"
        },
        {
          "name": "富岩水上ライン 環水公園→岩瀬",
          "price": "2,500円",
          "text": "3月下旬〜11月。帰りの路面電車の片道券つき。現金のみ。",
          "url": "https://fugan-suijo-line.jp/?tid=100025"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです。"
    },
    "introFor": {
      "late": {
        "kicker": "金沢から日帰り（一年中）",
        "h1": "木の吹き抜けの美術館、北前船の港町のビールと日本酒、運河の夕暮れ。",
        "lead": "細い木の板が斜めに重なり合う、ガラス美術館の吹き抜け。路面電車で20分の岩瀬は、格子の町家が続く北前船の港町で、米蔵を改装したビールの店と、地元の酒蔵・満寿泉の唎酒の店があります。夕方は運河の環水公園へ、天門橋に明かりがつくころ。晩ごはんは駅のまわりで富山湾の寿司。金沢から新幹線で22分、9:17に出て19時すぎの新幹線で戻ります。",
        "who": [
          "ガラス美術館は第1・第3水曜、沙石は火曜が休み",
          "市内電車は1回240円。4回以上乗るなら1日フリーきっぷ（650円、車内でも買えます）",
          "新幹線はきっぷを買って乗ります。市内電車と在来線は交通系ICカードで乗れます",
          "富山港展望台は16:30まで、KOBO Brew Pubのフードは17:00まで",
          "北前船の家・森家は耐震工事で休館中。馬場家は開いています",
          "晴れた日は、天門橋や展望台から立山連峰が見えます"
        ],
        "day": [
          {
            "time": "9:17",
            "area": "金沢",
            "title": "新幹線で富山へ",
            "text": "はくたかの自由席で22分。",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "富山9:39"
          },
          {
            "time": "10:10",
            "area": "富山",
            "title": "ガラス美術館の吹き抜け",
            "text": "常設展は200円。吹き抜けは見るだけなら無料。",
            "photo": [
              "glass",
              1
            ]
          },
          {
            "time": "11:15",
            "area": "富山",
            "title": "お堀の富山城",
            "text": "国際会議場前11:37の電車で岩瀬へ。",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "12:35",
            "area": "岩瀬",
            "title": "米蔵のビールでお昼",
            "text": "KOBO Brew Pubと北前船主の馬場家。",
            "photo": [
              "baba",
              3
            ]
          },
          {
            "time": "14:00",
            "area": "岩瀬",
            "title": "満寿泉の唎酒",
            "text": "沙石で、約100種類から少しずつ。",
            "photo": [
              "saseki",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "岩瀬",
            "title": "港の展望台",
            "text": "港と屋根並み、晴れた日は立山。",
            "photo": [
              "iwase",
              1
            ]
          },
          {
            "time": "15:45",
            "area": "富山",
            "title": "環水公園の夕暮れ",
            "text": "日没から天門橋に明かり。",
            "photo": [
              "kansui",
              0
            ]
          },
          {
            "time": "17:20",
            "area": "富山",
            "title": "駅のまわりで寿司",
            "text": "冬は寒ぶりと紅ずわいがに。",
            "photo": [
              "sushi",
              0
            ]
          },
          {
            "time": "19:13",
            "area": "富山",
            "title": "新幹線で金沢へ",
            "text": "23:33まであります。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "金沢19:35"
          }
        ]
      },
      "early": {
        "kicker": "金沢から日帰り（3月下旬〜11月、運河の船で）",
        "h1": "運河の船で港町へ。水のエレベーターを通って、北前船の岩瀬まで1時間。",
        "lead": "運河の公園から小さな船に乗り、閘門（こうもん）で水位を上げ下げする「水のエレベーター」を通って、北前船の港町・岩瀬へ。米蔵を改装したビールの店でお昼、北前船主の馬場家、満寿泉の唎酒。帰りは路面電車で街なかへ戻り、木の板が重なり合うガラス美術館の吹き抜けと、夕方の富山城。晩ごはんは駅のまわりで寿司。船が動く季節（2026年は3月20日〜11月23日）だけのコースです。",
        "who": [
          "船の運航は2026年は3月20日〜11月23日。2027年の期間と時刻は公式サイトで",
          "船の券は当日、乗船場で。2026年10月から現金のみ（2,500円、帰りの路面電車の片道券つき）",
          "ガラス美術館は第1・第3水曜、沙石は火曜が休み",
          "KOBO Brew Pubは11:00から。船を降りたらすぐお昼にできます",
          "北前船の家・森家は耐震工事で休館中。馬場家は開いています"
        ],
        "day": [
          {
            "time": "9:17",
            "area": "金沢",
            "title": "新幹線で富山へ",
            "text": "北口から環水公園まで歩いて9分。",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "富山9:39"
          },
          {
            "time": "10:10",
            "area": "環水公園",
            "title": "運河の船で岩瀬へ",
            "text": "中島閘門の水のエレベーターを通って1時間。",
            "photo": [
              "kansui",
              5
            ],
            "note": "岩瀬11:10"
          },
          {
            "time": "11:10",
            "area": "岩瀬",
            "title": "港町を歩く",
            "text": "運河沿いから格子の町家の通りへ。",
            "photo": [
              "iwase",
              0
            ]
          },
          {
            "time": "11:55",
            "area": "岩瀬",
            "title": "米蔵のビールでお昼",
            "text": "KOBO Brew Pubと馬場家。",
            "photo": [
              "baba",
              3
            ]
          },
          {
            "time": "13:20",
            "area": "岩瀬",
            "title": "満寿泉の唎酒",
            "text": "火曜は休み。",
            "photo": [
              "saseki",
              0
            ]
          },
          {
            "time": "15:25",
            "area": "富山",
            "title": "ガラス美術館の吹き抜け",
            "text": "東岩瀬14:33の電車で西町へ。",
            "photo": [
              "glass",
              0
            ]
          },
          {
            "time": "16:35",
            "area": "富山",
            "title": "夕方の富山城",
            "text": "冬は日が沈むころ。",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "17:20",
            "area": "富山",
            "title": "駅のまわりで寿司",
            "text": "富山湾の魚を。",
            "photo": [
              "sushi",
              0
            ]
          },
          {
            "time": "19:13",
            "area": "富山",
            "title": "新幹線で金沢へ",
            "text": "23:33まであります。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "金沢19:35"
          }
        ]
      }
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Toyama MAP: a day trip from Kanazawa",
    "titleMain": "Toyama",
    "titleSub": "富山 金沢から日帰り",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Train times are the same on weekdays and weekends unless noted. The dotted line shows the order, not the actual path.",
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
    "checked": "Checked on official websites, the Toyama City Tourism Association and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Kanazawa Station, Toyama Station and the train home are always included.",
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
    "swCourse": "Getting to Iwase",
    "courseAria": "Getting to Iwase",
    "courseLate": "Tram to Iwase\nall year",
    "courseEarly": "Canal boat to Iwase\nlate Mar–Nov",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, boat and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 30, 2026 with official websites, the Toyama City Tourism Association and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose how to reach Iwase",
          "text": "Use the buttons above the list: by tram (all year) or by canal boat (late March to November). The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. Tap “Going” to drop any you’d rather skip."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (closing days, last entry, cash only) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "The timber atrium of the Glass Art Museum",
      "favText": "From the 2nd floor, slanting timber slats rise floor after floor (March 2025).",
      "favPhoto": [
        "glass",
        0
      ],
      "dealsLead": "Kanazawa → Toyama is ¥2,860 by Shinkansen in a non-reserved seat (¥1,290 on the local line). In Toyama, trams are ¥240 a ride or ¥650 for a one-day pass. The Glass Art Museum is ¥200 and the Baba house ¥100.",
      "deals": [
        {
          "name": "Hokuriku Shinkansen Kanazawa → Toyama",
          "price": "¥2,860",
          "text": "Non-reserved, 22 min. Local line: 1 hr, ¥1,290.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Tram One-Day Pass",
          "price": "¥650",
          "text": "A single ride is ¥240. Sold on board too.",
          "url": "https://www.chitetsu.co.jp/?p=84777"
        },
        {
          "name": "Toyama Glass Art Museum (collection)",
          "price": "¥200",
          "text": "Free under 19. Closed 1st and 3rd Wednesdays.",
          "url": "https://toyama-glass-art-museum.jp/visitor/"
        },
        {
          "name": "Baba house",
          "price": "¥100",
          "text": "Free under 19.",
          "url": "https://www.toyamashi-kankoukyoukai.jp/spot/babake/"
        },
        {
          "name": "Saseki sake tasting",
          "price": "¥1,500",
          "text": "15 minutes; or a ¥250 masu cup and pay per glass. Closed Tuesdays.",
          "url": "https://www.toyamashi-kankoukyoukai.jp/gourmet/%e6%b2%99%e7%9f%b3/"
        },
        {
          "name": "Fugan canal boat Kansui Park → Iwase",
          "price": "¥2,500",
          "text": "Late March to November. Includes a one-way tram ticket back. Cash only.",
          "url": "https://fugan-suijo-line.jp/?tid=100025"
        }
      ],
      "footer1": "An original map by Toshi."
    },
    "introFor": {
      "late": {
        "kicker": "Day trip from Kanazawa (all year)",
        "h1": "A museum atrium of timber slats, beer and sake in an old shipping port, dusk by the canal.",
        "lead": "The Glass Art Museum’s atrium is criss-crossed with slanting timber slats. Twenty minutes away by tram, Iwase is an old Kitamaebune trading port of latticed merchant houses, with a brewery pub in a rice storehouse and the tasting bar of the local Masuizumi brewery. At dusk, walk to the canal-side Kansui Park as Tenmon Bridge lights up, then eat Toyama Bay sushi by the station. Toyama is 22 minutes from Kanazawa by Shinkansen: leave at 9:17 and come back after 19:00.",
        "who": [
          "The Glass Art Museum closes on the 1st and 3rd Wednesdays, Saseki on Tuesdays",
          "Trams are ¥240 a ride. With four or more rides, get the ¥650 one-day pass (sold on board)",
          "Buy a ticket for the Shinkansen; IC cards work on the trams and the local line",
          "The port lookout closes at 16:30; KOBO Brew Pub serves food until 17:00",
          "The Mori merchant house is closed for earthquake-proofing; the Baba house is open",
          "On clear days you can see the Tateyama range from Tenmon Bridge and the lookout"
        ],
        "day": [
          {
            "time": "9:17",
            "area": "Kanazawa",
            "title": "Shinkansen to Toyama",
            "text": "22 minutes in a non-reserved seat on the Hakutaka.",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "Toyama 9:39"
          },
          {
            "time": "10:10",
            "area": "Toyama",
            "title": "The Glass Art Museum atrium",
            "text": "Collection ¥200; the atrium itself is free to look at.",
            "photo": [
              "glass",
              1
            ]
          },
          {
            "time": "11:15",
            "area": "Toyama",
            "title": "Toyama Castle by the moat",
            "text": "The 11:37 tram from Kokusai-Kaigijo-mae runs to Iwase.",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "12:35",
            "area": "Iwase",
            "title": "Lunch and beer in a rice storehouse",
            "text": "KOBO Brew Pub and the Baba house.",
            "photo": [
              "baba",
              3
            ]
          },
          {
            "time": "14:00",
            "area": "Iwase",
            "title": "Masuizumi sake tasting",
            "text": "Around 100 sakes at Saseki.",
            "photo": [
              "saseki",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "Iwase",
            "title": "The port lookout",
            "text": "Harbour, rooftops and, if clear, Tateyama.",
            "photo": [
              "iwase",
              1
            ]
          },
          {
            "time": "15:45",
            "area": "Toyama",
            "title": "Dusk at Kansui Park",
            "text": "Tenmon Bridge lights up at sunset.",
            "photo": [
              "kansui",
              0
            ]
          },
          {
            "time": "17:20",
            "area": "Toyama",
            "title": "Sushi by the station",
            "text": "Winter means yellowtail and red snow crab.",
            "photo": [
              "sushi",
              0
            ]
          },
          {
            "time": "19:13",
            "area": "Toyama",
            "title": "Shinkansen back to Kanazawa",
            "text": "Trains run until 23:33.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Kanazawa 19:35"
          }
        ]
      },
      "early": {
        "kicker": "Day trip from Kanazawa (late March to November, by canal boat)",
        "h1": "By canal boat to an old shipping port, through a lock that lifts the boat.",
        "lead": "Board a small boat in the canal-side park and ride through a lock that raises and lowers the water, an hour to the old Kitamaebune port of Iwase. Lunch at a brewery pub in a rice storehouse, the Baba ship owner’s house and Masuizumi sake tasting. Then take the tram back into town for the timber atrium of the Glass Art Museum and the castle at dusk, and finish with sushi by the station. Only while the boats run (20 March–23 November in 2026).",
        "who": [
          "In 2026 the boats ran 20 March–23 November; check the 2027 season and times on the official site",
          "Buy boat tickets on the day at the pier, cash only since October 2026 (¥2,500, with a one-way tram ticket back)",
          "The Glass Art Museum closes on the 1st and 3rd Wednesdays, Saseki on Tuesdays",
          "KOBO Brew Pub opens at 11:00, so you can eat as soon as you land",
          "The Mori merchant house is closed for earthquake-proofing; the Baba house is open"
        ],
        "day": [
          {
            "time": "9:17",
            "area": "Kanazawa",
            "title": "Shinkansen to Toyama",
            "text": "Kansui Park is 9 minutes from the north exit.",
            "photo": [
              "kanazawa",
              0
            ],
            "note": "Toyama 9:39"
          },
          {
            "time": "10:10",
            "area": "Kansui Park",
            "title": "Canal boat to Iwase",
            "text": "An hour, through the Nakajima Lock.",
            "photo": [
              "kansui",
              5
            ],
            "note": "Iwase 11:10"
          },
          {
            "time": "11:10",
            "area": "Iwase",
            "title": "Walk the old port",
            "text": "From the canal into the latticed streets.",
            "photo": [
              "iwase",
              0
            ]
          },
          {
            "time": "11:55",
            "area": "Iwase",
            "title": "Lunch and beer in a rice storehouse",
            "text": "KOBO Brew Pub and the Baba house.",
            "photo": [
              "baba",
              3
            ]
          },
          {
            "time": "13:20",
            "area": "Iwase",
            "title": "Masuizumi sake tasting",
            "text": "Closed Tuesdays.",
            "photo": [
              "saseki",
              0
            ]
          },
          {
            "time": "15:25",
            "area": "Toyama",
            "title": "The Glass Art Museum atrium",
            "text": "The 14:33 tram from Higashi-Iwase runs to Nishicho.",
            "photo": [
              "glass",
              0
            ]
          },
          {
            "time": "16:35",
            "area": "Toyama",
            "title": "Toyama Castle at dusk",
            "text": "In winter, around sunset.",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "17:20",
            "area": "Toyama",
            "title": "Sushi by the station",
            "text": "Fish from Toyama Bay.",
            "photo": [
              "sushi",
              0
            ]
          },
          {
            "time": "19:13",
            "area": "Toyama",
            "title": "Shinkansen back to Kanazawa",
            "text": "Trains run until 23:33.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Kanazawa 19:35"
          }
        ]
      }
    }
  }
};
