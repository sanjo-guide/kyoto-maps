/* Page texts in Japanese and English.
   Toshi 個人のマップ。宮島の1日（広島から）。写真はオーナーの写真（2023-08・2024-12・2026-02。広島のページの写真と写真アプリ）と、
   五重塔と千畳閣・お昼・紅葉谷・弥山・大聖院・町家通り・あなごめしは Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：late＝9時ごろに出発（data/routes/miyajima.json）、early＝開門に合わせる（miyajima-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/miyajima.json の sources）。直すときはこのファイルを直接直してよい */
window.MIYAJIMA_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "宮島の1日 広島から Miyajima MAP",
    "titleMain": "宮島の1日",
    "titleSub": "A day on Miyajima, from Hiroshima",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。電車の時刻は平日と土日祝で少し違うので、両方書いてあります。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（五重塔と千畳閣・お昼・紅葉谷・弥山・大聖院・町家通り・あなごめしの写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "pay": "支払い",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや宮島観光協会、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。宮島口とフェリー、帰りのフェリーは、どの組み合わせでも入ります。",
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
    "courseEarly": "開門に合わせる\n6時台に出発",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・フェリー・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月30日に、各施設の公式サイトと乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "出発の時間を選ぶ",
          "text": "一覧の上のボタンで「9時ごろに出発」と「開門に合わせる（6時台に出発）」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "潮の時間を見て、入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。弥山やお昼、夕暮れの大鳥居は「行きたい」で足したり外したりできます。干潮が午後なら、弥山を先に。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの曜日・ロープウエーの運休・最終の時間など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "潮が引いた大鳥居",
      "favText": "干潮の日は、砂の上を歩いて鳥居の足もとまで行けます。",
      "favPhoto": [
        "torii",
        0
      ],
      "dealsLead": "広島→宮島口のJRは片道420円、フェリーは200円に宮島訪問税100円（JRのフェリーは交通系ICカード・ジャパンレールパス可）。厳島神社は300円、ロープウエーは往復2,000円です。",
      "deals": [
        {
          "name": "JR 広島→宮島口",
          "price": "420円",
          "text": "26〜28分、昼間は15分おき。交通系ICカード可。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "JR西日本宮島フェリー",
          "price": "200円",
          "text": "約10分。宮島訪問税100円が別にかかる。ジャパンレールパス可。",
          "url": "https://jr-miyajimaferry.co.jp/fare"
        },
        {
          "name": "厳島神社 昇殿",
          "price": "300円",
          "text": "高校生200円、小中学生100円。宝物館とのセットは500円。",
          "url": "https://www.itsukushimajinja.jp/jp/admission.html"
        },
        {
          "name": "千畳閣",
          "price": "100円",
          "text": "8:30〜16:30。小中学生50円。",
          "url": "https://www.itsukushimajinja.jp/jp/admission.html"
        },
        {
          "name": "宮島ロープウエー",
          "price": "2,000円",
          "text": "往復。片道1,100円。2027年1月18日〜3月1日は運休。",
          "url": "https://miyajima-ropeway.info/fare"
        },
        {
          "name": "ひろしま世界遺産航路",
          "price": "2,400円",
          "text": "平和記念公園から宮島まで高速船で45分（片道）。",
          "url": "https://www.aqua-net-h.co.jp/heritage/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（五重塔と千畳閣・紅葉谷・弥山・大聖院・町家通りなどは、公式サイトの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "広島から日帰り（9時ごろに出発）",
        "h1": "海に立つ朱色の鳥居。潮が引けば、その足もとまで。山の上からは瀬戸内の島々。",
        "lead": "フェリーの上から、だんだん近づいてくる大鳥居。海の上の回廊を歩く厳島神社、千畳閣の板の間、焼き牡蠣のお昼。午後はロープウエーで弥山に上り、瀬戸内海の島々を見下ろします。夕方は町家通りを歩いて、明かりの入った大鳥居へ。広島駅から9時ごろの電車で出て、19時ごろ広島に戻ります。",
        "who": [
          "鳥居まで歩けるのは潮位100cm以下、社殿が浮かぶのは250cm以上。前の日に宮島観光協会の潮見表を",
          "ロープウエーは上り16:00・下り16:30まで。2027年1月18日〜3月1日は運休",
          "厳島神社の閉門は季節で変わる（12月は17:00）",
          "焼がきのはやしは水曜休み",
          "島の中と山頂ではお弁当を売っていない。水を持って",
          "鹿にえさはあげない。紙やビニールも食べてしまう"
        ],
        "day": [
          {
            "time": "9:08",
            "area": "広島",
            "title": "JRとフェリーで宮島へ",
            "text": "土日祝は9:15発。9:55のフェリーは大鳥居の近くを通る便。",
            "photo": [
              "guchi",
              0
            ],
            "note": "宮島10:05"
          },
          {
            "time": "10:30",
            "area": "宮島",
            "title": "厳島神社の回廊",
            "text": "昇殿300円。回廊は一方通行。",
            "photo": [
              "shrine",
              0
            ]
          },
          {
            "time": "11:15",
            "area": "宮島",
            "title": "大鳥居",
            "text": "潮位100cm以下なら足もとまで。",
            "photo": [
              "torii",
              0
            ]
          },
          {
            "time": "12:15",
            "area": "宮島",
            "title": "焼き牡蠣のお昼",
            "text": "焼がきのはやし（水曜休み）。（写真：Daderot / Public domain）",
            "photo": [
              "lunch",
              0
            ]
          },
          {
            "time": "13:30",
            "area": "弥山",
            "title": "ロープウエーで山の上へ",
            "text": "往復2,000円。山頂まで歩いて30分。（写真：HKT3012 / CC BY-SA 4.0）",
            "photo": [
              "misen",
              0
            ]
          },
          {
            "time": "16:00",
            "area": "宮島",
            "title": "大聖院",
            "text": "石段の経文の輪を回しながら。（写真：Sailko / CC BY 3.0）",
            "photo": [
              "daishoin",
              0
            ]
          },
          {
            "time": "17:05",
            "area": "宮島",
            "title": "夕暮れとライトアップの大鳥居",
            "text": "12月は17:30ごろから明かりが入る。",
            "photo": [
              "yuugure",
              0
            ]
          },
          {
            "time": "18:10",
            "area": "宮島口",
            "title": "フェリーで戻って、あなごめし",
            "text": "うえのは19:00まで（水曜18:00）。（写真：ノボホショコロトソ / CC BY 4.0）",
            "photo": [
              "kaeri",
              1
            ],
            "note": "広島19:01"
          }
        ]
      },
      "early": {
        "kicker": "広島から日帰り（開門に合わせて6時台に出発）",
        "h1": "人の少ない朝の回廊を歩いて、朝のロープウエーで山の上へ。",
        "lead": "6:25の電車とフェリーで、7時半の厳島神社へ。団体の人たちが来る前の回廊、朝の光の大鳥居、開いたばかりの千畳閣。大聖院から朝のロープウエーで弥山に上り、昼は焼き牡蠣。14時すぎのフェリーで戻れば、午後は広島の街で過ごせます。",
        "who": [
          "広島6:25発（毎日同じ）→宮島口6:51→フェリー7:05→宮島7:15",
          "朝ごはんは広島駅で買って電車の中で。島の店は9時ごろから",
          "厳島神社は6:30開門。千畳閣は8:30、大聖院は8:00から",
          "ロープウエーは9:00から。2027年1月18日〜3月1日は運休",
          "潮位100cm以下なら鳥居まで歩ける。前の日に潮見表を",
          "焼がきのはやしは水曜休み"
        ],
        "day": [
          {
            "time": "6:25",
            "area": "広島",
            "title": "朝の電車とフェリー",
            "text": "宮島口6:51、7:05のフェリーで島へ。",
            "photo": [
              "guchi",
              1
            ],
            "note": "宮島7:15"
          },
          {
            "time": "7:30",
            "area": "宮島",
            "title": "朝の厳島神社",
            "text": "6:30開門。回廊がいちばん静かな時間。",
            "photo": [
              "shrine",
              1
            ]
          },
          {
            "time": "8:10",
            "area": "宮島",
            "title": "大鳥居",
            "text": "潮が引いていれば、足もとまで。",
            "photo": [
              "torii",
              2
            ]
          },
          {
            "time": "8:30",
            "area": "宮島",
            "title": "千畳閣と五重塔",
            "text": "100円。開いたばかりの板の間。（写真：そらみみ / CC BY-SA 4.0）",
            "photo": [
              "senjo",
              0
            ]
          },
          {
            "time": "9:05",
            "area": "宮島",
            "title": "大聖院",
            "text": "8:00から開いている。（写真：Sailko / CC BY 3.0）",
            "photo": [
              "daishoin",
              1
            ]
          },
          {
            "time": "10:05",
            "area": "弥山",
            "title": "朝のロープウエーで弥山へ",
            "text": "山頂まで歩いて30分。（写真：HKT3012 / CC BY-SA 4.0）",
            "photo": [
              "misen",
              0
            ]
          },
          {
            "time": "12:35",
            "area": "宮島",
            "title": "焼き牡蠣のお昼",
            "text": "水曜は表参道で食べ歩き。（写真：Daderot / Public domain）",
            "photo": [
              "lunch",
              0
            ]
          },
          {
            "time": "14:10",
            "area": "宮島口",
            "title": "フェリーで戻って、午後は広島へ",
            "text": "宮島口のうえので、あなごめし弁当を。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "広島15:01"
          }
        ]
      }
    },
    "ferry": "フェリー"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Miyajima MAP: a day from Hiroshima",
    "titleMain": "A day on Miyajima",
    "titleSub": "宮島の1日 広島から",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Train times differ a little on weekdays and at weekends, so both are given. The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of the pagoda and Senjokaku, lunch, Momijidani, Mt. Misen, Daisho-in, Machiya-dori and anago-meshi are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "pay": "Payment",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Miyajima Tourist Association and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Miyajimaguchi and the ferry, and the ferry back, are always included.",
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
    "courseEarly": "For the opening\nleave at 6-something",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, ferry and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 30, 2026 with the official sites and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a start time",
          "text": "Use the buttons above the list: leave around 9, or leave in the 6 o’clock hour for the shrine’s opening. The timetable and numbers change."
        },
        {
          "title": "Check the tide and swap",
          "text": "The places that fit the timetable are selected to start with. Tap “Want to go” to add or drop Mt. Misen, lunch or the torii at dusk. If low tide is in the afternoon, do Mt. Misen first."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (closing days, the ropeway closure, last departures) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "The great torii at low tide",
      "favText": "On a low-tide day you can walk across the sand right to its feet.",
      "favPhoto": [
        "torii",
        0
      ],
      "dealsLead": "JR from Hiroshima to Miyajimaguchi is ¥420 one way; the ferry is ¥200 plus the ¥100 Miyajima visitor tax (the JR ferry takes IC cards and the Japan Rail Pass). The shrine is ¥300 and the ropeway ¥2,000 return.",
      "deals": [
        {
          "name": "JR Hiroshima → Miyajimaguchi",
          "price": "¥420",
          "text": "26–28 minutes, about every 15 minutes in the daytime. IC cards OK.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "JR Miyajima Ferry",
          "price": "¥200",
          "text": "About 10 minutes, plus the ¥100 visitor tax. Japan Rail Pass OK.",
          "url": "https://jr-miyajimaferry.co.jp/fare"
        },
        {
          "name": "Itsukushima Shrine",
          "price": "¥300",
          "text": "High school ¥200, elementary/junior high ¥100; ¥500 with the Treasure Hall.",
          "url": "https://www.itsukushimajinja.jp/en-sp/admission.html"
        },
        {
          "name": "Senjokaku",
          "price": "¥100",
          "text": "8:30–16:30. Children ¥50.",
          "url": "https://www.itsukushimajinja.jp/en-sp/admission.html"
        },
        {
          "name": "Miyajima Ropeway",
          "price": "¥2,000",
          "text": "Return; ¥1,100 one way. Closed 18 Jan – 1 Mar 2027.",
          "url": "https://miyajima-ropeway.info/fare"
        },
        {
          "name": "World Heritage Sea Route",
          "price": "¥2,400",
          "text": "Fast boat from the Peace Park to Miyajima, 45 minutes (one way).",
          "url": "https://www.aqua-net-h.co.jp/heritage/"
        }
      ],
      "footer1": "An original map by Toshi (the pagoda and Senjokaku, Momijidani, Mt. Misen, Daisho-in, Machiya-dori and others are described from official information, with photos from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "A day trip from Hiroshima (leave around 9)",
        "h1": "A vermilion torii standing in the sea, and when the tide goes out you can walk to its feet. From the mountain, the islands of the Inland Sea.",
        "lead": "Watch the great torii come closer from the ferry. Walk the shrine’s corridors over the sea, sit on Senjokaku’s great wooden floor and have grilled oysters for lunch. In the afternoon ride the ropeway up Mt. Misen and look out over the islands of the Seto Inland Sea. In the evening stroll Machiya-dori to the torii as its lights come on. Leave Hiroshima Station around 9 and be back around 19:00.",
        "who": [
          "You can walk to the torii when the tide is below 100 cm; the shrine floats above 250 cm. Check the tide table the day before",
          "Ropeway: last up 16:00, last down 16:30. Closed 18 Jan – 1 Mar 2027",
          "The shrine’s closing time changes with the season (17:00 in December)",
          "Yakigaki no Hayashi is closed on Wednesdays",
          "No lunch boxes are sold on the trails or at the top. Bring water",
          "Don’t feed the deer; they eat paper and plastic too"
        ],
        "day": [
          {
            "time": "9:08",
            "area": "Hiroshima",
            "title": "JR and the ferry to Miyajima",
            "text": "9:15 at weekends. The 9:55 ferry passes close to the torii.",
            "photo": [
              "guchi",
              0
            ],
            "note": "Miyajima 10:05"
          },
          {
            "time": "10:30",
            "area": "Miyajima",
            "title": "The shrine’s corridors",
            "text": "¥300. The corridors are one way.",
            "photo": [
              "shrine",
              0
            ]
          },
          {
            "time": "11:15",
            "area": "Miyajima",
            "title": "The Great Torii",
            "text": "Below 100 cm you can walk to its feet.",
            "photo": [
              "torii",
              0
            ]
          },
          {
            "time": "12:15",
            "area": "Miyajima",
            "title": "Grilled oysters for lunch",
            "text": "Yakigaki no Hayashi (closed Wednesdays). (Photo: Daderot / Public domain)",
            "photo": [
              "lunch",
              0
            ]
          },
          {
            "time": "13:30",
            "area": "Mt. Misen",
            "title": "Up the mountain by ropeway",
            "text": "¥2,000 return; 30 minutes’ walk to the top. (Photo: HKT3012 / CC BY-SA 4.0)",
            "photo": [
              "misen",
              0
            ]
          },
          {
            "time": "16:00",
            "area": "Miyajima",
            "title": "Daisho-in",
            "text": "Spin the sutra wheels as you climb the steps. (Photo: Sailko / CC BY 3.0)",
            "photo": [
              "daishoin",
              0
            ]
          },
          {
            "time": "17:05",
            "area": "Miyajima",
            "title": "The torii at dusk, lit up",
            "text": "In December the lights come on around 17:30.",
            "photo": [
              "yuugure",
              0
            ]
          },
          {
            "time": "18:10",
            "area": "Miyajimaguchi",
            "title": "Ferry back, then anago-meshi",
            "text": "Ueno is open until 19:00 (18:00 on Wednesdays). (Photo: ノボホショコロトソ / CC BY 4.0)",
            "photo": [
              "kaeri",
              1
            ],
            "note": "Hiroshima 19:01"
          }
        ]
      },
      "early": {
        "kicker": "A day trip from Hiroshima (leave in the 6 o’clock hour for the opening)",
        "h1": "Walk the corridors in the quiet of the morning, then take the morning ropeway up the mountain.",
        "lead": "The 6:25 train and the ferry get you to Itsukushima Shrine by 7:30, before the tour groups. The torii in morning light, Senjokaku just opened, then the morning ropeway from near Daisho-in up Mt. Misen, and grilled oysters for lunch. Take a ferry back after 14:00 and spend the afternoon in Hiroshima.",
        "who": [
          "Hiroshima 6:25 (every day) → Miyajimaguchi 6:51 → ferry 7:05 → Miyajima 7:15",
          "Buy breakfast at Hiroshima Station and eat on the train. Island shops open around 9",
          "The shrine opens at 6:30, Senjokaku at 8:30, Daisho-in at 8:00",
          "The ropeway runs from 9:00. Closed 18 Jan – 1 Mar 2027",
          "Below 100 cm you can walk to the torii. Check the tide table the day before",
          "Yakigaki no Hayashi is closed on Wednesdays"
        ],
        "day": [
          {
            "time": "6:25",
            "area": "Hiroshima",
            "title": "Morning train and ferry",
            "text": "Miyajimaguchi 6:51, then the 7:05 ferry.",
            "photo": [
              "guchi",
              1
            ],
            "note": "Miyajima 7:15"
          },
          {
            "time": "7:30",
            "area": "Miyajima",
            "title": "The shrine in the morning",
            "text": "Open from 6:30; the corridors are at their quietest.",
            "photo": [
              "shrine",
              1
            ]
          },
          {
            "time": "8:10",
            "area": "Miyajima",
            "title": "The Great Torii",
            "text": "If the tide is out, walk to its feet.",
            "photo": [
              "torii",
              2
            ]
          },
          {
            "time": "8:30",
            "area": "Miyajima",
            "title": "Senjokaku and the pagoda",
            "text": "¥100; the great floor just opened. (Photo: そらみみ / CC BY-SA 4.0)",
            "photo": [
              "senjo",
              0
            ]
          },
          {
            "time": "9:05",
            "area": "Miyajima",
            "title": "Daisho-in",
            "text": "Open from 8:00. (Photo: Sailko / CC BY 3.0)",
            "photo": [
              "daishoin",
              1
            ]
          },
          {
            "time": "10:05",
            "area": "Mt. Misen",
            "title": "Morning ropeway up Mt. Misen",
            "text": "30 minutes’ walk to the top. (Photo: HKT3012 / CC BY-SA 4.0)",
            "photo": [
              "misen",
              0
            ]
          },
          {
            "time": "12:35",
            "area": "Miyajima",
            "title": "Grilled oysters for lunch",
            "text": "On Wednesdays, graze along Omotesando. (Photo: Daderot / Public domain)",
            "photo": [
              "lunch",
              0
            ]
          },
          {
            "time": "14:10",
            "area": "Miyajimaguchi",
            "title": "Ferry back; the afternoon in Hiroshima",
            "text": "Pick up an anago-meshi box at Ueno.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Hiroshima 15:01"
          }
        ]
      }
    },
    "ferry": "Ferry"
  }
};
