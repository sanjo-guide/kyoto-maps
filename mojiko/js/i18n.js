/* Page texts in Japanese and English.
   Toshi 個人のマップ。門司港と下関（福岡から日帰り）。写真はオーナーの写真（2024年12月）と、赤間神宮・門司港レトロの建物の一部・九州鉄道記念館・焼きカレーは Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：late＝金・土・日・祝（data/routes/mojiko.json）、early＝月〜木（mojiko-weekday.json）。最初のコースは曜日で決まる（scripts/sync_mojiko.py）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/mojiko.json の sources）。直すときはこのファイルを直接直してよい */
window.MOJIKO_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "門司港と下関 福岡から日帰り Mojiko MAP",
    "titleMain": "門司港と下関",
    "titleSub": "Mojiko & Shimonoseki, a day trip from Fukuoka",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。電車の時刻は平日も土日も同じです。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（赤間神宮、門司港レトロの建物の一部、九州鉄道記念館、焼きカレーの写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや門司港レトロガイドマップ、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。門司港駅、関門連絡船、帰りの電車は、どの組み合わせでも入ります。",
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
    "swCourse": "行く日",
    "courseAria": "行く日",
    "courseLate": "金・土・日・祝\n市場の寿司と潮風号",
    "courseEarly": "月〜木\n海の下を歩いて九州へ",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・船・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、各公式サイト・門司港レトロガイドマップ（2026年6月現在）と乗換案内（12月3日・5日・6日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "行く日を選ぶ",
          "text": "一覧の上のボタンで「金・土・日・祝」と「月〜木」を選べます。最初は今日の曜日に合う方で開きます（祝日はボタンで選んでください）。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。「行きたい」「行く」を押すと入れ替えられます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、運行する曜日・休場日・最終入館など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "和布刈神社の鳥居と関門橋",
      "favText": "12月ごろの夕方は、鳥居と関門橋のあいだに夕日が沈みます（写真は2024年12月22日）。",
      "favPhoto": [
        "mekari",
        0
      ],
      "dealsLead": "電車は新幹線経由で片道2,430円（在来線だけなら1,730円）、船は400円。旧門司税関と関門トンネル人道（歩く人）は無料です。",
      "deals": [
        {
          "name": "新幹線経由 博多→門司港",
          "price": "2,430円",
          "text": "乗車券1,440円＋小倉までの自由席特急券990円。40分ほど。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "在来線だけ 博多→門司港",
          "price": "1,730円",
          "text": "乗り換えなしで1時間半〜2時間。交通系ICカード可。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "関門連絡船 門司港⇔唐戸",
          "price": "400円",
          "text": "5分。乗る前に券売機で乗船券を。",
          "url": "https://www.kanmon-kisen.co.jp/route/kanmon.html"
        },
        {
          "name": "トロッコ列車 潮風号",
          "price": "500円",
          "text": "片道。土・日・祝だけ。",
          "url": "https://www.retro-line.net/goriyou/"
        },
        {
          "name": "九州鉄道記念館",
          "price": "500円",
          "text": "小中学生250円。最終入館16:30。",
          "url": "https://www.mojiko.info/images/spot/guidemap.pdf"
        },
        {
          "name": "門司港レトロ展望室",
          "price": "600円",
          "text": "小中学生300円。22:00まで。",
          "url": "https://www.mojiko.info/images/spot/guidemap.pdf"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（赤間神宮・九州鉄道記念館などは、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "福岡から日帰り（金・土・日・祝）",
        "h1": "船で海峡を渡って市場の寿司。夕方は関門橋の下の神社で。",
        "lead": "門司港から5分の船で、本州の下関・唐戸へ。市場の寿司の屋台で朝昼ごはん、竜宮城のような赤間神宮。九州に戻って大正の駅舎と赤レンガの門司港レトロ、本物の車両が並ぶ九州鉄道記念館。トロッコ列車で関門橋のふもとへ行き、和布刈神社で夕方の海峡を眺めます。晩ごはんは焼きカレー、31階から夜の海峡を見て、19:48の電車で博多20:30着。出発は博多9:15の新幹線です。",
        "who": [
          "唐戸市場の寿司の屋台（馬関街）は金・土・日・祝だけ。なくなり次第終わり",
          "潮風号は土・日・祝だけ（1月1〜3日は運休）。金曜は歩いて30分かバスで和布刈へ",
          "関門連絡船は5分・400円。乗る前に券売機で乗船券を",
          "新幹線は小倉までの自由席特急券が要ります（在来線だけなら1,730円・2時間ほど）",
          "九州鉄道記念館は最終入館16:30、展望室は22:00まで",
          "電車は交通系ICカード可（SUGOCAのエリアは門司港まで）"
        ],
        "day": [
          {
            "time": "9:15",
            "area": "博多",
            "title": "新幹線で小倉へ、乗り換えて門司港",
            "text": "大正の木造駅舎に着きます。",
            "photo": [
              "eki",
              0
            ],
            "note": "門司港9:59"
          },
          {
            "time": "10:10",
            "area": "門司港",
            "title": "船で本州の唐戸へ",
            "text": "5分、400円。",
            "photo": [
              "ferry",
              0
            ]
          },
          {
            "time": "10:20",
            "area": "唐戸",
            "title": "市場の寿司の屋台",
            "text": "金・土・日・祝の「馬関街」。",
            "photo": [
              "karato",
              0
            ]
          },
          {
            "time": "11:40",
            "area": "唐戸",
            "title": "赤間神宮",
            "text": "竜宮城のような水天門。（写真：Suicasmo / CC BY-SA 4.0）",
            "photo": [
              "akama",
              0
            ]
          },
          {
            "time": "12:50",
            "area": "門司港",
            "title": "門司港レトロの町並み",
            "text": "はね橋は13:00と14:00に上がります。（写真：Suicasmo / CC BY-SA 4.0）",
            "photo": [
              "retro",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "門司港",
            "title": "九州鉄道記念館",
            "text": "（写真：Rsa / CC BY-SA 3.0）",
            "photo": [
              "kyutetsu",
              0
            ]
          },
          {
            "time": "16:00",
            "area": "門司港",
            "title": "トロッコ列車「潮風号」",
            "text": "関門橋のふもとまで10分。",
            "photo": [
              "shiokaze",
              0
            ]
          },
          {
            "time": "16:15",
            "area": "和布刈",
            "title": "和布刈神社で夕方の海峡",
            "text": "12月の日の入りは17時10分ごろ。",
            "photo": [
              "mekari",
              1
            ]
          },
          {
            "time": "17:30",
            "area": "門司港",
            "title": "焼きカレーの晩ごはん",
            "text": "（写真：Nissy-KITAQ / CC BY-SA 3.0）",
            "photo": [
              "curry",
              0
            ]
          },
          {
            "time": "18:40",
            "area": "門司港",
            "title": "31階から夜の海峡",
            "text": "展望室は22:00まで。",
            "photo": [
              "tenbo",
              0
            ]
          },
          {
            "time": "19:48",
            "area": "門司港",
            "title": "電車で博多へ",
            "text": "小倉で新幹線に乗り換え。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "博多20:30"
          }
        ]
      },
      "early": {
        "kicker": "福岡から日帰り（月〜木）",
        "h1": "門司港レトロと焼きカレー、船で下関へ。帰りは海の下を歩いて九州へ。",
        "lead": "大正の駅舎と赤レンガの町を朝のうちに歩き、お昼は門司港名物の焼きカレー。5分の船で本州の下関へ渡って唐戸市場と赤間神宮、壇ノ浦から関門トンネル人道で海の下を歩いて九州へ戻ります。関門橋の真下の和布刈神社から、31階の展望室で夕暮れの海峡を見て晩ごはん。19:48の電車で博多20:30着。出発は博多9:15の新幹線です。",
        "who": [
          "月〜木は唐戸市場の寿司の屋台（馬関街）と潮風号がありません。金〜日・祝日は「金・土・日・祝」のコースへ",
          "唐戸市場は水曜に休場日があります（2026年12月は2・9・16・23日）",
          "関門トンネル人道は6:00〜22:00、歩く人は無料。歩いて15分ほど",
          "九州鉄道記念館は不定休（年10回ほど）。最終入館16:30",
          "新幹線は小倉までの自由席特急券が要ります（在来線だけなら1,730円・2時間ほど）",
          "電車は交通系ICカード可（SUGOCAのエリアは門司港まで）"
        ],
        "day": [
          {
            "time": "9:15",
            "area": "博多",
            "title": "新幹線で小倉へ、乗り換えて門司港",
            "text": "大正の木造駅舎に着きます。",
            "photo": [
              "eki",
              0
            ],
            "note": "門司港9:59"
          },
          {
            "time": "10:05",
            "area": "門司港",
            "title": "九州鉄道記念館",
            "text": "（写真：Rsa / CC BY-SA 3.0）",
            "photo": [
              "kyutetsu",
              0
            ]
          },
          {
            "time": "10:55",
            "area": "門司港",
            "title": "門司港レトロの町並み",
            "text": "はね橋は11:00に上がります。（写真：Suicasmo / CC BY-SA 4.0）",
            "photo": [
              "retro",
              0
            ]
          },
          {
            "time": "11:50",
            "area": "門司港",
            "title": "焼きカレーのお昼",
            "text": "（写真：Nissy-KITAQ / CC BY-SA 3.0）",
            "photo": [
              "curry",
              0
            ]
          },
          {
            "time": "12:50",
            "area": "門司港",
            "title": "船で本州の唐戸へ",
            "text": "5分、400円。",
            "photo": [
              "ferry",
              0
            ]
          },
          {
            "time": "13:00",
            "area": "唐戸",
            "title": "唐戸市場",
            "text": "平日は魚屋さんを見て回る時間。",
            "photo": [
              "karato",
              1
            ]
          },
          {
            "time": "13:45",
            "area": "唐戸",
            "title": "赤間神宮",
            "text": "（写真：Suicasmo / CC BY-SA 4.0）",
            "photo": [
              "akama",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "壇ノ浦",
            "title": "海の下を歩いて九州へ",
            "text": "約780m、15分ほど。",
            "photo": [
              "jindo",
              0
            ]
          },
          {
            "time": "15:05",
            "area": "和布刈",
            "title": "関門橋の真下の和布刈神社",
            "text": "目の前を大きな船が通ります。",
            "photo": [
              "mekari",
              1
            ]
          },
          {
            "time": "16:20",
            "area": "門司港",
            "title": "31階から夕暮れの海峡",
            "text": "12月の日の入りは17時10分ごろ。",
            "photo": [
              "tenbo",
              0
            ]
          },
          {
            "time": "19:48",
            "area": "門司港",
            "title": "晩ごはんのあと、電車で博多へ",
            "text": "小倉で新幹線に乗り換え。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "博多20:30"
          }
        ]
      }
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Mojiko & Shimonoseki MAP: a day trip from Fukuoka",
    "titleMain": "Mojiko & Shimonoseki",
    "titleSub": "門司港と下関 福岡から日帰り",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Train times are the same on weekdays and at weekends. The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of Akama Shrine, some Mojiko Retro buildings, the railway museum and the yaki-curry are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Mojiko Retro guide map and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Mojiko Station, the ferry and the train home are always included.",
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
    "swCourse": "Day of the week",
    "courseAria": "Day of the week",
    "courseLate": "Fri–Sun & holidays\nmarket sushi, trolley",
    "courseEarly": "Mon–Thu\nwalk under the sea",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trains, ferry and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 29, 2026 with the official sites, the Mojiko Retro guide map (June 2026) and a route planner (3, 5 and 6 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose the day",
          "text": "Use the buttons above the list: Friday to Sunday and holidays, or Monday to Thursday. The map opens on the one that fits today (pick holidays yourself). The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. Tap “Want to go” or “Going” to change them."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (operating days, market closing days, last entry) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Mekari Shrine’s torii and Kanmon Bridge",
      "favText": "Around December, the sun sets between the torii and the bridge (photo: 22 December 2024).",
      "favPhoto": [
        "mekari",
        0
      ],
      "dealsLead": "The train is ¥2,430 one way via the shinkansen (¥1,730 on local trains only) and the ferry ¥400. The old customs house and the undersea footpath are free.",
      "deals": [
        {
          "name": "Hakata → Mojiko via shinkansen",
          "price": "¥2,430",
          "text": "¥1,440 fare plus a ¥990 unreserved express ticket to Kokura. About 40 minutes.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Hakata → Mojiko, local trains",
          "price": "¥1,730",
          "text": "No change, 1.5–2 hours. IC cards OK.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Kanmon ferry Mojiko ⇔ Karato",
          "price": "¥400",
          "text": "5 minutes. Buy a ticket from the machine first.",
          "url": "https://www.kanmon-kisen.co.jp/route/kanmon.html"
        },
        {
          "name": "Shiokaze trolley",
          "price": "¥500",
          "text": "One way. Weekends and holidays only.",
          "url": "https://www.retro-line.net/goriyou/"
        },
        {
          "name": "Kyushu Railway History Museum",
          "price": "¥500",
          "text": "Children ¥250. Last entry 16:30.",
          "url": "https://www.mojiko.info/images/spot/guidemap.pdf"
        },
        {
          "name": "Mojiko Retro Observation Room",
          "price": "¥600",
          "text": "Children ¥300. Open until 22:00.",
          "url": "https://www.mojiko.info/images/spot/guidemap.pdf"
        }
      ],
      "footer1": "An original map by Toshi (Akama Shrine, the railway museum and some other places are covered from official websites and other sources, with photos from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "A day trip from Fukuoka (Fridays to Sundays, holidays)",
        "h1": "Cross the strait by boat for market sushi. Spend dusk at the shrine under Kanmon Bridge.",
        "lead": "A five-minute boat from Mojiko takes you to Karato in Shimonoseki, on Honshu, for brunch at the market’s sushi stalls and Akama Shrine with its Dragon Palace gate. Back in Kyushu: the Taisho-era station, the red-brick streets of Mojiko Retro and real trains at the railway museum. The trolley train takes you to the foot of Kanmon Bridge, where Mekari Shrine looks over the strait as the day ends. Yaki-curry for dinner, the night view from the 31st floor, and the 19:48 back (Hakata 20:30). Start with the 9:15 shinkansen from Hakata.",
        "who": [
          "The market’s sushi stalls (Bakangai) run only Friday to Sunday and on holidays, until sold out",
          "The Shiokaze trolley runs only at weekends and on holidays (not 1–3 Jan). On Fridays walk 30 minutes or take the bus to Mekari",
          "The Kanmon ferry takes 5 minutes and costs ¥400; buy a ticket from the machine first",
          "The shinkansen needs an unreserved express ticket to Kokura (local trains only: ¥1,730, about 2 hours)",
          "Railway museum: last entry 16:30. Observation room: until 22:00",
          "IC cards work on the trains (the SUGOCA area runs to Mojiko)"
        ],
        "day": [
          {
            "time": "9:15",
            "area": "Hakata",
            "title": "Shinkansen to Kokura, change for Mojiko",
            "text": "Arrive at a Taisho-era wooden station.",
            "photo": [
              "eki",
              0
            ],
            "note": "Mojiko 9:59"
          },
          {
            "time": "10:10",
            "area": "Mojiko",
            "title": "Ferry to Karato on Honshu",
            "text": "5 minutes, ¥400.",
            "photo": [
              "ferry",
              0
            ]
          },
          {
            "time": "10:20",
            "area": "Karato",
            "title": "Sushi stalls at the market",
            "text": "Bakangai, Fridays to Sundays and holidays.",
            "photo": [
              "karato",
              0
            ]
          },
          {
            "time": "11:40",
            "area": "Karato",
            "title": "Akama Shrine",
            "text": "A gate like the Dragon Palace. (Photo: Suicasmo / CC BY-SA 4.0)",
            "photo": [
              "akama",
              0
            ]
          },
          {
            "time": "12:50",
            "area": "Mojiko",
            "title": "Mojiko Retro streets",
            "text": "The drawbridge rises at 13:00 and 14:00. (Photo: Suicasmo / CC BY-SA 4.0)",
            "photo": [
              "retro",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "Mojiko",
            "title": "Kyushu Railway History Museum",
            "text": "(Photo: Rsa / CC BY-SA 3.0)",
            "photo": [
              "kyutetsu",
              0
            ]
          },
          {
            "time": "16:00",
            "area": "Mojiko",
            "title": "The Shiokaze trolley",
            "text": "Ten minutes to the foot of Kanmon Bridge.",
            "photo": [
              "shiokaze",
              0
            ]
          },
          {
            "time": "16:15",
            "area": "Mekari",
            "title": "The strait at dusk from Mekari Shrine",
            "text": "Sunset around 17:10 in December.",
            "photo": [
              "mekari",
              1
            ]
          },
          {
            "time": "17:30",
            "area": "Mojiko",
            "title": "Yaki-curry for dinner",
            "text": "(Photo: Nissy-KITAQ / CC BY-SA 3.0)",
            "photo": [
              "curry",
              0
            ]
          },
          {
            "time": "18:40",
            "area": "Mojiko",
            "title": "The strait at night from the 31st floor",
            "text": "Open until 22:00.",
            "photo": [
              "tenbo",
              0
            ]
          },
          {
            "time": "19:48",
            "area": "Mojiko",
            "title": "Train to Hakata",
            "text": "Change to the shinkansen at Kokura.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Hakata 20:30"
          }
        ]
      },
      "early": {
        "kicker": "A day trip from Fukuoka (Mondays to Thursdays)",
        "h1": "Mojiko Retro and yaki-curry, a boat to Shimonoseki, and back to Kyushu on foot under the sea.",
        "lead": "Walk the Taisho-era station and red-brick streets in the morning and have Mojiko’s baked yaki-curry for lunch. A five-minute boat takes you to Shimonoseki on Honshu for Karato Market and Akama Shrine, then from Dan-no-ura you walk back to Kyushu through the tunnel under the sea. From Mekari Shrine, right below Kanmon Bridge, go up to the 31st floor for the strait at dusk, then dinner and the 19:48 back (Hakata 20:30). Start with the 9:15 shinkansen from Hakata.",
        "who": [
          "Monday to Thursday there are no market sushi stalls (Bakangai) and no Shiokaze trolley. From Friday to Sunday and on holidays, use the other course",
          "Karato Market closes on some Wednesdays (2, 9, 16, 23 Dec 2026)",
          "The Kanmon Tunnel footpath is open 6:00–22:00 and free on foot; the walk takes about 15 minutes",
          "The railway museum closes on irregular days (about 10 a year); last entry 16:30",
          "The shinkansen needs an unreserved express ticket to Kokura (local trains only: ¥1,730, about 2 hours)",
          "IC cards work on the trains (the SUGOCA area runs to Mojiko)"
        ],
        "day": [
          {
            "time": "9:15",
            "area": "Hakata",
            "title": "Shinkansen to Kokura, change for Mojiko",
            "text": "Arrive at a Taisho-era wooden station.",
            "photo": [
              "eki",
              0
            ],
            "note": "Mojiko 9:59"
          },
          {
            "time": "10:05",
            "area": "Mojiko",
            "title": "Kyushu Railway History Museum",
            "text": "(Photo: Rsa / CC BY-SA 3.0)",
            "photo": [
              "kyutetsu",
              0
            ]
          },
          {
            "time": "10:55",
            "area": "Mojiko",
            "title": "Mojiko Retro streets",
            "text": "The drawbridge rises at 11:00. (Photo: Suicasmo / CC BY-SA 4.0)",
            "photo": [
              "retro",
              0
            ]
          },
          {
            "time": "11:50",
            "area": "Mojiko",
            "title": "Yaki-curry for lunch",
            "text": "(Photo: Nissy-KITAQ / CC BY-SA 3.0)",
            "photo": [
              "curry",
              0
            ]
          },
          {
            "time": "12:50",
            "area": "Mojiko",
            "title": "Ferry to Karato on Honshu",
            "text": "5 minutes, ¥400.",
            "photo": [
              "ferry",
              0
            ]
          },
          {
            "time": "13:00",
            "area": "Karato",
            "title": "Karato Market",
            "text": "On weekdays, a look round the fishmongers.",
            "photo": [
              "karato",
              1
            ]
          },
          {
            "time": "13:45",
            "area": "Karato",
            "title": "Akama Shrine",
            "text": "(Photo: Suicasmo / CC BY-SA 4.0)",
            "photo": [
              "akama",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "Dan-no-ura",
            "title": "Walk under the sea to Kyushu",
            "text": "About 780 m, 15 minutes.",
            "photo": [
              "jindo",
              0
            ]
          },
          {
            "time": "15:05",
            "area": "Mekari",
            "title": "Mekari Shrine under Kanmon Bridge",
            "text": "Big ships pass right in front.",
            "photo": [
              "mekari",
              1
            ]
          },
          {
            "time": "16:20",
            "area": "Mojiko",
            "title": "Dusk from the 31st floor",
            "text": "Sunset around 17:10 in December.",
            "photo": [
              "tenbo",
              0
            ]
          },
          {
            "time": "19:48",
            "area": "Mojiko",
            "title": "Dinner, then the train to Hakata",
            "text": "Change to the shinkansen at Kokura.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Hakata 20:30"
          }
        ]
      }
    }
  }
};
