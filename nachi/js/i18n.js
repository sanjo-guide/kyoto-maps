/* Page texts in Japanese and English.
   Toshi 個人のマップ。那智山と勝浦（紀伊勝浦に泊まって1日）。写真はオーナーの写真（2024年9月・2025年7月）と、ホテル浦島の忘帰洞は Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：late＝9時ごろに出発（data/routes/nachi.json）、early＝早めに出発・朝の大門坂（nachi-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/nachi.json の sources）。直すときはこのファイルを直接直してよい */
window.NACHI_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "那智山と勝浦 紀伊勝浦に泊まって1日 Nachi MAP",
    "titleMain": "那智山と勝浦",
    "titleSub": "Mt. Nachi & Katsuura, from a hotel in Kii-Katsuura",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。那智山行きのバスは毎日同じ時刻です。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（ホテル浦島の忘帰洞の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや那智勝浦観光機構、バス会社の時刻表で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は全部選んであります。おすすめの時間は、その組み合わせのときの目安です。紀伊勝浦駅は、どの組み合わせでも入ります。",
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
    "swCourse": "出発の時間",
    "courseAria": "出発の時間",
    "courseLate": "9時ごろに出発",
    "courseEarly": "早めに出発\n朝の大門坂",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "バス・拝観料・温泉",
      "dealsMore": "公式サイトで見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、バス会社の時刻表・運賃表、各施設の公式サイトと那智勝浦観光機構の案内で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "出発の時間を選ぶ",
          "text": "一覧の上のボタンで「9時ごろに出発」と「早めに出発（朝の大門坂）」を選べます。時間割が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は全部選んであります。大門坂を歩かない日や、忘帰洞に入らない日は「行く」を押して外すと、代わりの案内が出ます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの曜日・清掃の時間・支払い方法など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "三重塔と那智の滝",
      "favText": "青岸渡寺の先から。塔の上の階からも滝が見えます（2025年7月）。",
      "favPhoto": [
        "seigantoji",
        0
      ],
      "dealsLead": "バスは紀伊勝浦駅から大門坂まで480円、帰りの那智の滝前から630円（現金かクレジットカードのタッチ決済）。三重塔と滝の前の舞台が500円ずつ、忘帰洞の日帰り入浴は2,500円です。",
      "deals": [
        {
          "name": "熊野御坊南海バス 勝浦駅→大門坂",
          "price": "480円",
          "text": "18分。帰りの那智の滝前→勝浦駅は630円。交通系ICカードは使えません。",
          "url": "https://kumanogobobus.nankai-nanki.jp/cms/wp-kumanogobobus/wp-content/uploads/%E2%98%852026R8.4.1-%E9%82%A3%E6%99%BA%E5%B1%B1%E6%99%82%E5%88%BB%E8%A1%A8.pdf"
        },
        {
          "name": "那智エリア世界遺産フリー乗車券",
          "price": "1,260円",
          "text": "その日だけ。那智駅〜那智山は乗り降り自由。",
          "url": "https://kumanogobobus.nankai-nanki.jp/tickets/%E9%82%A3%E6%99%BA%E3%82%A8%E3%83%AA%E3%82%A2%E4%B8%96%E7%95%8C%E9%81%BA%E7%94%A3%E3%83%95%E3%83%AA%E3%83%BC%E4%B9%97%E8%BB%8A%E5%88%B8-2/"
        },
        {
          "name": "青岸渡寺 三重塔",
          "price": "500円",
          "text": "9:00〜15:40。境内は無料。",
          "url": "https://seigantoji.or.jp/services/"
        },
        {
          "name": "飛瀧神社 御瀧拝所舞台",
          "price": "500円",
          "text": "8:00〜16:00。滝のすぐ近くまで。",
          "url": "https://kumanonachitaisha.or.jp/pavilion/waterfall/"
        },
        {
          "name": "ホテル浦島 日帰り入浴",
          "price": "2,500円",
          "text": "タオル付き。忘帰洞は10:00〜13:00が清掃。",
          "url": "https://urashimaresortsandspa.jp/wakayama-hotelurashima/spa/day/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（ホテル浦島の忘帰洞は、公式サイトの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "紀伊勝浦に泊まって（9時ごろに出発）",
        "h1": "苔むした石段を上って、朱色の三重塔と那智の滝へ。午後は、まぐろの港と海の洞窟風呂。",
        "lead": "杉並木の大門坂を上って、熊野那智大社と青岸渡寺へ。三重塔の奥に落ちる那智の滝を見て、滝の下の飛瀧神社まで下ります。昼すぎに勝浦の港へ戻って、市場でまぐろの丼。午後はホテル浦島の船で、太平洋に口を開けた洞窟の温泉「忘帰洞」へ。夜は駅のまわりで、まぐろの晩ごはん。紀伊勝浦駅から那智山まではバスで20分ほどです。",
        "who": [
          "バスは現金かクレジットカードのタッチ決済。Suica・ICOCA は使えません",
          "大門坂は40分ほど上りの石段。すべりにくい靴で",
          "三重塔は9:00〜15:40。宝物殿は水曜休み",
          "にぎわい市場は火曜休み（駅の近くの店へ）",
          "忘帰洞は10:00〜13:00が清掃。タトゥーの決まりは公式に記載なし（要確認）",
          "熊野本宮と湯の峰温泉のつぼ湯は、別のマップ「熊野本宮と湯の峰温泉」へ"
        ],
        "day": [
          {
            "time": "9:05",
            "area": "紀伊勝浦",
            "title": "駅前からバスで大門坂へ",
            "text": "18分、480円。",
            "photo": [
              "eki",
              1
            ],
            "note": "大門坂9:23"
          },
          {
            "time": "9:25",
            "area": "那智山",
            "title": "杉並木の大門坂",
            "text": "夫婦杉の間から、苔むした石段を40分ほど。",
            "photo": [
              "daimonzaka",
              0
            ]
          },
          {
            "time": "10:15",
            "area": "那智山",
            "title": "熊野那智大社",
            "text": "朱色の社殿と、那智の山々の眺め。",
            "photo": [
              "taisha",
              0
            ]
          },
          {
            "time": "10:50",
            "area": "那智山",
            "title": "三重塔と那智の滝",
            "text": "南紀でいちばん有名な眺め。",
            "photo": [
              "seigantoji",
              0
            ]
          },
          {
            "time": "11:45",
            "area": "那智山",
            "title": "滝の下の飛瀧神社",
            "text": "落差133m。舞台まで行くと、しぶきが届きます。",
            "photo": [
              "taki",
              0
            ],
            "note": "12:34のバス"
          },
          {
            "time": "13:05",
            "area": "勝浦",
            "title": "市場でまぐろの丼",
            "text": "冷凍していない生まぐろ。食堂は15:30まで。",
            "photo": [
              "ichiba",
              2
            ]
          },
          {
            "time": "14:40",
            "area": "勝浦",
            "title": "ホテル浦島の忘帰洞",
            "text": "太平洋に口を開けた洞窟の温泉。（写真：663highland / CC BY 2.5）",
            "photo": [
              "urashima",
              1
            ]
          },
          {
            "time": "18:00",
            "area": "勝浦",
            "title": "駅のまわりで晩ごはん",
            "text": "まぐろの店、窯焼きピザ、共同浴場と足湯。",
            "photo": [
              "yoru",
              0
            ]
          }
        ]
      },
      "early": {
        "kicker": "紀伊勝浦に泊まって（7時半に出発）",
        "h1": "人の少ない朝の大門坂へ。滝を見たら、港に戻ってまぐろのブランチ。",
        "lead": "7:35のバスで大門坂へ。朝の大門坂は静かで、石段に木もれ日が落ちます。大社とお寺にお参りして、9:00に開く三重塔に上り、滝の下の飛瀧神社へ。11時前には勝浦に戻って、市場でまぐろのブランチ。午後はホテル浦島の洞窟風呂「忘帰洞」。夕方は宿でひと休みして、夜は駅のまわりで晩ごはん。",
        "who": [
          "7:35のバスに乗るので、朝ごはんは戻ってから（市場は8:00から）",
          "バスは現金かクレジットカードのタッチ決済。Suica・ICOCA は使えません",
          "三重塔は9:00から。宝物殿は8:30から、水曜休み",
          "にぎわい市場は火曜休み",
          "忘帰洞は13:00まで清掃。桟橋13:10の送迎バスで",
          "タトゥーの決まりは、忘帰洞も公衆浴場も公式に記載なし（要確認）"
        ],
        "day": [
          {
            "time": "7:35",
            "area": "紀伊勝浦",
            "title": "朝のバスで大門坂へ",
            "text": "駅前の足湯は6:00から。",
            "photo": [
              "eki",
              0
            ],
            "note": "大門坂7:53"
          },
          {
            "time": "7:55",
            "area": "那智山",
            "title": "静かな朝の大門坂",
            "text": "杉並木の石段に、朝の光。",
            "photo": [
              "daimonzaka",
              2
            ]
          },
          {
            "time": "8:45",
            "area": "那智山",
            "title": "熊野那智大社",
            "text": "社務所は8:00ごろから。",
            "photo": [
              "taisha",
              0
            ]
          },
          {
            "time": "9:15",
            "area": "那智山",
            "title": "9:00に開く三重塔",
            "text": "団体のバスが着く前に。",
            "photo": [
              "seigantoji",
              0
            ]
          },
          {
            "time": "10:10",
            "area": "那智山",
            "title": "那智の滝",
            "text": "10:34のバスで勝浦へ。",
            "photo": [
              "taki",
              1
            ],
            "note": "勝浦10:58"
          },
          {
            "time": "11:05",
            "area": "勝浦",
            "title": "市場でまぐろのブランチ",
            "text": "食堂は8:00〜16:00。",
            "photo": [
              "ichiba",
              3
            ]
          },
          {
            "time": "13:10",
            "area": "勝浦",
            "title": "洞窟の温泉「忘帰洞」",
            "text": "清掃が終わった13:00すぎに。（写真：663highland / CC BY 2.5）",
            "photo": [
              "urashima",
              1
            ]
          },
          {
            "time": "17:30",
            "area": "勝浦",
            "title": "駅のまわりで晩ごはん",
            "text": "まぐろの店、窯焼きピザ、共同浴場と足湯。",
            "photo": [
              "yoru",
              3
            ]
          }
        ]
      }
    },
    "pay": "支払い"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Mt. Nachi & Katsuura MAP: a day from Kii-Katsuura",
    "titleMain": "Mt. Nachi & Katsuura",
    "titleSub": "那智山と勝浦 紀伊勝浦に泊まって1日",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. The Mt. Nachi buses run at the same times every day. The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of the Bokido cave bath at Hotel Urashima are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Nachikatsuura Tourism Organization and the bus company’s timetable on {d}. Details can change, so please check before you go.",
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
    "pickNote": "Everything is selected to start with, and suggested times assume that set. Kii-Katsuura Station is always included.",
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
    "swCourse": "Start time",
    "courseAria": "Start time",
    "courseLate": "Leave around 9",
    "courseEarly": "Leave early\nfor a quiet Daimonzaka",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Buses, admission and baths",
      "dealsMore": "See official site",
      "dealsNote": "Per adult. Checked on Nov 30, 2026 with the bus company’s timetable and fare table, each place’s website and the Nachikatsuura Tourism Organization.",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a start time",
          "text": "Use the buttons above the list: leave around 9, or leave early for a quiet Daimonzaka. The timetable changes."
        },
        {
          "title": "Swap places",
          "text": "Everything is selected to start with. Tap “Going” to drop Daimonzaka or the Bokido bath, and the map shows what to do instead."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (closing days, cleaning hours, how to pay) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "The pagoda and Nachi Falls",
      "favText": "Seen from just past Seiganto-ji. From the pagoda’s upper floor you can see the falls too (July 2025).",
      "favPhoto": [
        "seigantoji",
        0
      ],
      "dealsLead": "The bus is ¥480 from Kii-Katsuura Station to Daimonzaka and ¥630 back from the falls (cash or contactless credit card). The pagoda and the viewing stage at the falls are ¥500 each; a day visit to the Bokido cave bath is ¥2,500.",
      "deals": [
        {
          "name": "Kumano Gobo Nankai Bus, Katsuura-eki → Daimonzaka",
          "price": "¥480",
          "text": "18 min. Back from Nachi-no-Taki-mae ¥630. No IC cards.",
          "url": "https://www2.tb-kumano.jp/en/transport/pdf/Nachi-Kii-Katsuura-bus.pdf"
        },
        {
          "name": "Nachi Area World Heritage day pass",
          "price": "¥1,260",
          "text": "One day; hop on and off between Nachi Station and Nachisan.",
          "url": "https://kumanogobobus.nankai-nanki.jp/tickets/%E9%82%A3%E6%99%BA%E3%82%A8%E3%83%AA%E3%82%A2%E4%B8%96%E7%95%8C%E9%81%BA%E7%94%A3%E3%83%95%E3%83%AA%E3%83%BC%E4%B9%97%E8%BB%8A%E5%88%B8-2/"
        },
        {
          "name": "Seiganto-ji pagoda",
          "price": "¥500",
          "text": "9:00–15:40. Temple grounds free.",
          "url": "https://seigantoji.or.jp/services/"
        },
        {
          "name": "Hiro Shrine viewing stage",
          "price": "¥500",
          "text": "8:00–16:00. Right up close to the falls.",
          "url": "https://kumanonachitaisha.or.jp/pavilion/waterfall/"
        },
        {
          "name": "Hotel Urashima day bathing",
          "price": "¥2,500",
          "text": "Towels included. Bokido is cleaned 10:00–13:00.",
          "url": "https://urashimaresortsandspa.jp/wakayama-hotelurashima/spa/day/"
        }
      ],
      "footer1": "An original map by Toshi (the Bokido cave bath is covered from the hotel’s website, with photos from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "From a hotel in Kii-Katsuura (leave around 9)",
        "h1": "Up mossy stone steps to a vermilion pagoda and Nachi Falls. In the afternoon, a tuna port and a sea-cave bath.",
        "lead": "Climb the cedar-lined Daimonzaka to Kumano Nachi Taisha and Seiganto-ji, see Nachi Falls drop behind the three-storey pagoda, and walk down to Hiro Shrine at its foot. Early in the afternoon you are back at Katsuura harbour for a bowl of fresh tuna at the market. Then Hotel Urashima’s boat takes you to Bokido, a hot spring inside a cave that opens onto the Pacific. Dinner is tuna again, near the station. Mt. Nachi is about 20 minutes by bus from Kii-Katsuura Station.",
        "who": [
          "The bus takes cash or contactless credit cards. Suica and ICOCA don’t work",
          "Daimonzaka is about 40 minutes of uphill stone steps: wear shoes with grip",
          "The pagoda is open 9:00–15:40; the shrine’s treasure hall closes on Wednesdays",
          "Nigiwai Market closes on Tuesdays (eat near the station instead)",
          "Bokido is cleaned 10:00–13:00. Tattoo rules are not stated officially (please check)",
          "For Kumano Hongu and the Tsuboyu bath, see the separate map “Kumano Hongu and Yunomine Onsen”"
        ],
        "day": [
          {
            "time": "9:05",
            "area": "Kii-Katsuura",
            "title": "Bus to Daimonzaka",
            "text": "18 min, ¥480.",
            "photo": [
              "eki",
              1
            ],
            "note": "Daimonzaka 9:23"
          },
          {
            "time": "9:25",
            "area": "Mt. Nachi",
            "title": "Daimonzaka’s cedars",
            "text": "Mossy steps between the twin cedars, about 40 minutes.",
            "photo": [
              "daimonzaka",
              0
            ]
          },
          {
            "time": "10:15",
            "area": "Mt. Nachi",
            "title": "Kumano Nachi Taisha",
            "text": "Vermilion halls and a view over the Nachi mountains.",
            "photo": [
              "taisha",
              0
            ]
          },
          {
            "time": "10:50",
            "area": "Mt. Nachi",
            "title": "The pagoda and the falls",
            "text": "The most famous view in Nanki.",
            "photo": [
              "seigantoji",
              0
            ]
          },
          {
            "time": "11:45",
            "area": "Mt. Nachi",
            "title": "Hiro Shrine below the falls",
            "text": "A 133 m drop; from the stage you feel the spray.",
            "photo": [
              "taki",
              0
            ],
            "note": "12:34 bus"
          },
          {
            "time": "13:05",
            "area": "Katsuura",
            "title": "Tuna bowl at the market",
            "text": "Fresh, never-frozen tuna. Canteen until 15:30.",
            "photo": [
              "ichiba",
              2
            ]
          },
          {
            "time": "14:40",
            "area": "Katsuura",
            "title": "Bokido at Hotel Urashima",
            "text": "A hot spring in a sea cave. (Photo: 663highland / CC BY 2.5)",
            "photo": [
              "urashima",
              1
            ]
          },
          {
            "time": "18:00",
            "area": "Katsuura",
            "title": "Dinner near the station",
            "text": "Tuna, oven-baked pizza, a local bath and footbaths.",
            "photo": [
              "yoru",
              0
            ]
          }
        ]
      },
      "early": {
        "kicker": "From a hotel in Kii-Katsuura (leave at 7:30)",
        "h1": "Daimonzaka in the quiet of the morning, then back to the harbour for a tuna brunch.",
        "lead": "Take the 7:35 bus to Daimonzaka. In the morning the steps are quiet and the light falls through the cedars. Visit the shrine and the temple, go up the pagoda when it opens at 9:00, then walk down to Hiro Shrine below the falls. You are back in Katsuura before 11 for a tuna brunch at the market. In the afternoon, Hotel Urashima’s Bokido cave bath; rest at your hotel, then dinner near the station.",
        "who": [
          "You take the 7:35 bus, so have breakfast when you get back (the market opens at 8:00)",
          "The bus takes cash or contactless credit cards. Suica and ICOCA don’t work",
          "The pagoda opens at 9:00; the treasure hall at 8:30 (closed Wednesdays)",
          "Nigiwai Market closes on Tuesdays",
          "Bokido is cleaned until 13:00: take the 13:10 shuttle bus from the pier",
          "Tattoo rules are not stated officially at Bokido or the public bath (please check)"
        ],
        "day": [
          {
            "time": "7:35",
            "area": "Kii-Katsuura",
            "title": "Morning bus to Daimonzaka",
            "text": "The station footbath opens at 6:00.",
            "photo": [
              "eki",
              0
            ],
            "note": "Daimonzaka 7:53"
          },
          {
            "time": "7:55",
            "area": "Mt. Nachi",
            "title": "Daimonzaka in the morning",
            "text": "Morning light on the cedar-lined steps.",
            "photo": [
              "daimonzaka",
              2
            ]
          },
          {
            "time": "8:45",
            "area": "Mt. Nachi",
            "title": "Kumano Nachi Taisha",
            "text": "The shrine office opens around 8:00.",
            "photo": [
              "taisha",
              0
            ]
          },
          {
            "time": "9:15",
            "area": "Mt. Nachi",
            "title": "The pagoda opens at 9:00",
            "text": "Before the tour buses arrive.",
            "photo": [
              "seigantoji",
              0
            ]
          },
          {
            "time": "10:10",
            "area": "Mt. Nachi",
            "title": "Nachi Falls",
            "text": "Then the 10:34 bus back to Katsuura.",
            "photo": [
              "taki",
              1
            ],
            "note": "Katsuura 10:58"
          },
          {
            "time": "11:05",
            "area": "Katsuura",
            "title": "Tuna brunch at the market",
            "text": "Canteen open 8:00–16:00.",
            "photo": [
              "ichiba",
              3
            ]
          },
          {
            "time": "13:10",
            "area": "Katsuura",
            "title": "The Bokido cave bath",
            "text": "Just after cleaning ends at 13:00. (Photo: 663highland / CC BY 2.5)",
            "photo": [
              "urashima",
              1
            ]
          },
          {
            "time": "17:30",
            "area": "Katsuura",
            "title": "Dinner near the station",
            "text": "Tuna, oven-baked pizza, a local bath and footbaths.",
            "photo": [
              "yoru",
              3
            ]
          }
        ]
      }
    },
    "pay": "Payment"
  }
};
