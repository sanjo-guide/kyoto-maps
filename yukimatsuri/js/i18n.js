/* Page texts in Japanese and English.
   Toshi 個人のマップ。さっぽろ雪まつり（季節限定。起点は札幌駅〜大通〜すすきののホテル）。写真はすべて Wikimedia Commons（だれかが行った・食べたとは書かない）。
   コースは2つ（一覧の上のボタン）：day＝朝から（最初に開く。data/routes/yukimatsuri.json）、night＝夕方から（yukimatsuri-night.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる（scripts/sync_yukimatsuri.py）。
   紹介ページの写真は [スポットの id, 写真の番号]。
   会期は2027年2月4日〜11日。雪像・催し・時刻は2026年の例（出典は data/routes/yukimatsuri*.json の sources。2026年12月5日に確認）。
   次の年の会期が出たら、kicker・who・dayHead の日付も直す。このファイルは直接直してよい */
window.YUKIMATSURI_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "さっぽろ雪まつり 大通の雪像・すすきのの氷像・つどーむ Sapporo Snow Festival MAP",
    "titleMain": "さっぽろ雪まつり",
    "titleSub": "Sapporo Snow Festival",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。上のボタンでコースを選べます。最初は、時間割どおりに回る場所が全部選ばれています。雪像・催し・時刻は2026年の例です。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "文章：Toshi<br>写真：Toshi、Wikimedia Commons（Commons の写真は撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "walk": "歩く",
    "pay": "支払い",
    "reserve": "予約",
    "tattoo": "タトゥー",
    "season": "季節",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
    "unchecked": "{d}の時点で、公式サイトでは確認できなかった情報です（要確認）。行く前に最新の情報を確かめてください。",
    "checkedDate": "2026年12月5日",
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
    "pickNote": "最初は、時間割どおりに回る場所が全部選ばれています。行かない場所を外すと、そのときの回り方がひとことで出ます。おすすめの時間は、全部回るときの目安です。",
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
      "dealsHead": "入場料・乗り物",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年12月5日に、さっぽろ雪まつり・テレビ塔の公式サイト、札幌市交通局のページ、乗換案内（12月8日・12日のダイヤ）で確認しました。シャトルバスと荷物の預かりは2026年の金額です。食事代は別です。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "コースを選ぶ",
          "text": "一覧の上のボタンで「朝から」と「夕方から」を選べます。朝からは9時すぎにホテルを出て、昼の雪像、つどーむの雪の滑り台、日の入りのテレビ塔、夜のプロジェクションマッピング、すすきのの氷像まで。夕方からは、昼をほかの場所で過ごした日に16時から回る夜のコースです。"
        },
        {
          "title": "行かない場所を外す",
          "text": "最初は全部選んであります。「行く」を押して外すと、そのときの回り方がひとことで出ます（つどーむに行かない日の午後の過ごし方など）。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、会期・寒さと足もと・荷物・シャトルバスの現金など、入口で困ることが先に出ます。雪像と時刻は2026年の例で、2027年の内容は2026年12月中旬から公式サイトで発表されます。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。雪まつりのない時期の大通公園・テレビ塔・すすきのは、札幌市内のマップにあります。"
        }
      ],
      "cta": "地図を見る",
      "footer1": "Toshiが作った、オリジナルマップです（公式サイトなどの情報と、Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "day": {
        "kicker": "さっぽろ雪まつり 2027年2月4日〜11日（朝から）",
        "h1": "昼は雪の白さと彫りの細かさを、夜は光と映像を。同じ雪像を2回見る1日。",
        "lead": "大通公園の1丁目から11丁目まで、約1.1kmに雪像が並びます。昼のうちに大雪像と、世界のチームが競う国際雪像コンクールを見て、屋台でお昼。午後は地下鉄とシャトルバスでつどーむへ行き、チューブで雪の坂を滑ります。日の入りの少し前にテレビ塔へ上がって、会場に明かりがつくのを上から見たら、夜はプロジェクションマッピング。最後はすすきののネオンの下の氷像と晩ごはん。札幌駅・大通・すすきののホテルを9時すぎに出て、21時ごろ戻ります。",
        "favName": "テレビ塔から見る、明かりのつく会場",
        "favText": "2月の日の入りは16:50〜17:00。地上90mの展望台から、西へまっすぐ延びる会場を見下ろせます。",
        "favPhoto": [
          "tvtower",
          0
        ],
        "who": [
          "2027年は2月4日（木）〜11日（木・祝）。大通・すすきの・つどーむの3会場とも無料",
          "雪像・催し・上映の時刻は2026年の例です。2027年の内容は2026年12月中旬から公式サイトで",
          "2月の札幌の平均気温は-2.3℃。帽子・手袋・耳当てと、底に溝のある冬の靴で",
          "会場はとても滑ります。大通会場のオフィシャルショップで杖を無料で貸し出し、滑り止めも売っています",
          "大きな荷物は、会期中の大通駅・札幌駅の手荷物預かり（2026年は1個1,000円）へ。テレビ塔は預かりなし",
          "大通会場のライトアップは22時まで、すすきのの氷像は23時まで（最終日は22時まで）",
          "土日祝のつどーむのチューブスライダーは整理券制（2026年）。午後だとなくなっていることがあります"
        ],
        "dayHead": "1日の流れ（朝から。時刻は2026年の例と、2027年2月の日の入り）",
        "day": [
          {
            "time": "9:30",
            "area": "大通 1〜3丁目",
            "title": "テレビ塔の下から西へ",
            "text": "札幌駅からは地下のチ・カ・ホで10分ほど。2丁目は市民の手づくりの雪像。",
            "photo": [
              "odori1",
              0
            ]
          },
          {
            "time": "10:00",
            "area": "大通 4〜6丁目",
            "title": "見上げるほどの大雪像",
            "text": "陸上自衛隊と市民が約1か月かけて作ります。",
            "photo": [
              "odori4",
              0
            ]
          },
          {
            "time": "10:50",
            "area": "大通 7〜8丁目",
            "title": "大雪像と、屋台で早めのお昼",
            "text": "2026年は8丁目に屋台がいちばん多く集まっていました。",
            "photo": [
              "odori7",
              1
            ]
          },
          {
            "time": "11:50",
            "area": "大通 9〜11丁目",
            "title": "世界のチームの雪像",
            "text": "11丁目は国際雪像コンクールの会場。",
            "photo": [
              "odori9",
              0
            ]
          },
          {
            "time": "13:30",
            "area": "つどーむ",
            "title": "チューブで雪の坂を滑る",
            "text": "西11丁目12:51発の地下鉄→栄町13:15→シャトルバス（現金200円）。",
            "photo": [
              "tsudome",
              0
            ],
            "note": "栄町13:15"
          },
          {
            "time": "16:00",
            "area": "テレビ塔",
            "title": "日の入りを展望台から",
            "text": "栄町15:35発の地下鉄で大通15:48着。",
            "photo": [
              "tvtower",
              1
            ]
          },
          {
            "time": "17:00",
            "area": "大通 夜",
            "title": "プロジェクションマッピング",
            "text": "2026年は5丁目が17:30〜21:45、8丁目が17:30〜20:30。",
            "photo": [
              "odorinight",
              0
            ]
          },
          {
            "time": "18:45",
            "area": "すすきの",
            "title": "ネオンの下の氷像",
            "text": "魚を閉じこめた氷も。ライトアップは23時まで。",
            "photo": [
              "susukino",
              3
            ]
          },
          {
            "time": "19:30",
            "area": "すすきの",
            "title": "味噌ラーメンか、ジンギスカン",
            "text": "雪まつりの夜は混みやすいので、行きたい店は予約を。",
            "photo": [
              "yuhan",
              2
            ],
            "note": "21時ごろホテルへ"
          }
        ],
        "dealsLead": "会場はどこも無料です。地下鉄はICカードで乗れます。",
        "deals": [
          {
            "name": "さっぽろ雪まつり（3会場）",
            "price": "無料",
            "text": "大通会場はいつでも見られて、ライトアップは22時まで。つどーむは10:00〜16:00。",
            "url": "https://www.snowfes.com/"
          },
          {
            "name": "さっぽろテレビ塔 展望台",
            "price": "1,200円",
            "text": "9:00〜22:00。昼と夜に1回ずつ上がれる昼・夜チケットは1,700円（3日間有効）。",
            "url": "https://www.tv-tower.co.jp/pricetime.html"
          },
          {
            "name": "地下鉄",
            "price": "210〜290円",
            "text": "ICカード可。土日祝はドニチカキップ（1日乗り放題520円・現金のみ）。",
            "url": "https://www.city.sapporo.jp/st/s109/23591.html"
          },
          {
            "name": "つどーむのシャトルバス",
            "price": "片道200円",
            "text": "現金のみ・ICカード不可。小学生以下は無料（2026年）。",
            "url": "https://www.snowfes.com/news/842.html"
          },
          {
            "name": "手荷物の一時預かり",
            "price": "1個1,000円",
            "text": "大通駅の地下1階・札幌駅の観光案内所（2026年）。",
            "url": "https://www.sapporo.travel/?p=115168"
          }
        ]
      },
      "night": {
        "kicker": "さっぽろ雪まつり 2027年2月4日〜11日（夕方から）",
        "h1": "日が沈むと、雪像が光と映像のスクリーンになる。夜の雪まつりを4時間で。",
        "lead": "昼は小樽や温泉で過ごして、夕方に札幌へ戻る日のコースです。16時ごろテレビ塔に上がり、日の入りの少し前の会場を上から見ます。明かりがついたら下りて、照らされた雪像とプロジェクションマッピングを1丁目から11丁目まで。屋台で軽く食べて、すすきののネオンの下の氷像へ。晩ごはんはすすきので、22時ごろホテルに戻ります。",
        "favName": "大雪像のプロジェクションマッピング",
        "favText": "2026年は5丁目が17:30〜21:45、8丁目が17:30〜20:30。時刻と中身は毎年変わります。（写真は2016年）",
        "favPhoto": [
          "odori7",
          0
        ],
        "who": [
          "2027年は2月4日（木）〜11日（木・祝）。大通・すすきの・つどーむの3会場とも無料",
          "雪像・催し・上映の時刻は2026年の例です。2027年の内容は2026年12月中旬から公式サイトで",
          "2月の札幌の平均気温は-2.3℃。帽子・手袋・耳当てと、底に溝のある冬の靴で",
          "会場はとても滑ります。大通会場のオフィシャルショップで杖を無料で貸し出し、滑り止めも売っています",
          "大きな荷物は、会期中の大通駅・札幌駅の手荷物預かり（2026年は1個1,000円）へ。テレビ塔は預かりなし",
          "大通会場のライトアップは22時まで、すすきのの氷像は23時まで（最終日は22時まで）"
        ],
        "dayHead": "夕方からの流れ（時刻は2026年の例と、2027年2月の日の入り）",
        "day": [
          {
            "time": "16:00",
            "area": "テレビ塔",
            "title": "日の入りの前に会場を上から",
            "text": "2月の日の入りは16:50〜17:00。上がるのに待つことがあります。",
            "photo": [
              "tvtower",
              0
            ]
          },
          {
            "time": "16:50",
            "area": "大通 1〜3丁目",
            "title": "明かりのついた雪像",
            "text": "北側の通路を西へ（2026年は一方通行）。",
            "photo": [
              "odori1",
              0
            ]
          },
          {
            "time": "17:15",
            "area": "大通 4〜6丁目",
            "title": "5丁目のプロジェクションマッピング",
            "text": "2026年は17:30から。",
            "photo": [
              "odori4",
              0
            ]
          },
          {
            "time": "17:50",
            "area": "大通 7〜8丁目",
            "title": "屋台で軽く食べて、8丁目の映像も",
            "text": "2026年は8丁目が17:30〜20:30。",
            "photo": [
              "odori7",
              3
            ]
          },
          {
            "time": "18:40",
            "area": "大通 9〜11丁目",
            "title": "国際雪像コンクールと光のショー",
            "text": "見たら南側の通路で駅前通まで戻ります。",
            "photo": [
              "odori9",
              1
            ]
          },
          {
            "time": "19:30",
            "area": "すすきの",
            "title": "ネオンの下の氷像",
            "text": "駅前通を南へ10分。ライトアップは23時まで。",
            "photo": [
              "susukino",
              1
            ]
          },
          {
            "time": "20:15",
            "area": "すすきの",
            "title": "晩ごはん",
            "text": "ココノ ススキノの4階は24時まで。",
            "photo": [
              "yuhan",
              0
            ],
            "note": "22時ごろホテルへ"
          }
        ],
        "dealsLead": "会場はどこも無料です。このコースはほとんど歩きで回れます。",
        "deals": [
          {
            "name": "さっぽろ雪まつり（3会場）",
            "price": "無料",
            "text": "大通会場はいつでも見られて、ライトアップは22時まで。つどーむは10:00〜16:00。",
            "url": "https://www.snowfes.com/"
          },
          {
            "name": "さっぽろテレビ塔 展望台",
            "price": "1,200円",
            "text": "9:00〜22:00。昼と夜に1回ずつ上がれる昼・夜チケットは1,700円（3日間有効）。",
            "url": "https://www.tv-tower.co.jp/pricetime.html"
          },
          {
            "name": "地下鉄",
            "price": "210〜290円",
            "text": "ICカード可。土日祝はドニチカキップ（1日乗り放題520円・現金のみ）。",
            "url": "https://www.city.sapporo.jp/st/s109/23591.html"
          },
          {
            "name": "手荷物の一時預かり",
            "price": "1個1,000円",
            "text": "大通駅の地下1階・札幌駅の観光案内所（2026年）。",
            "url": "https://www.sapporo.travel/?p=115168"
          }
        ]
      }
    },
    "courseDay": "朝から\n雪像・つどーむ・夜",
    "courseNight": "夕方から\n夜のライトアップ"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Sapporo Snow Festival MAP: Odori, Susukino and Tsudome",
    "titleMain": "Sapporo Snow Festival",
    "titleSub": "さっぽろ雪まつり",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "The numbers are the order you go round. Pick a course with the buttons above. To start with, every stop on the timetable is chosen. Sculptures, events and times are from 2026. The dotted line shows the order, not the actual streets.",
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
    "credit": "Text: Toshi<br>Photos: Toshi and Wikimedia Commons (the author and licence are shown on each Commons photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "walk": "On foot",
    "pay": "Paying",
    "reserve": "Booking",
    "tattoo": "Tattoos",
    "season": "Season",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites and a route planner on {d}. Details can change, so please check before you go.",
    "unchecked": "Could not be confirmed on an official website as of {d}. Please check the latest information before you go.",
    "checkedDate": "5 December 2026",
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
    "pickNote": "To start with, every stop on the timetable is chosen. Drop a stop and a short note shows how the day changes. Suggested times assume you do the whole route.",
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
      "favLabel": "Best moment",
      "whoHead": "Good to know",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "Admission and transport",
      "dealsMore": "See the official site or route planner",
      "dealsNote": "Prices are for one adult. Checked on 5 December 2026 against the Snow Festival and TV Tower websites, the Sapporo transport bureau’s pages and a route planner (the 8 and 12 December timetable). The shuttle bus and bag drop prices are from 2026. Meals are extra.",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Pick a course",
          "text": "Use the buttons above the list to choose “All day” or “From late afternoon”. All day leaves your hotel a little after 9:00 for the sculptures by day, the snow slides at Tsudome, sunset from the TV Tower, projection mapping after dark and the Susukino ice. From late afternoon starts at 16:00, for a day spent somewhere else."
        },
        {
          "title": "Drop what you don’t want",
          "text": "Every stop is chosen to begin with. Tap “Going” to drop one and a short note tells you how the day changes (what to do instead of Tsudome, for example)."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that stop you at the door come first: dates, cold and ice, bags, the cash-only shuttle. Sculptures and times are from 2026; the 2027 programme appears on the official site from mid-December 2026."
        },
        {
          "title": "Get directions in Google Maps",
          "text": "Each stop has an “Open in Google Maps” button for directions. For Odori Park, the TV Tower and Susukino outside the festival, see the Central Sapporo map."
        }
      ],
      "cta": "Open the map",
      "footer1": "An original map by Toshi, put together from official websites and other sources, with photos from Wikimedia Commons."
    },
    "introFor": {
      "day": {
        "kicker": "Sapporo Snow Festival, 4–11 February 2027 (all day)",
        "h1": "By day, the white snow and the fine carving. After dark, light and moving pictures. The same sculptures, seen twice.",
        "lead": "Snow sculptures line Odori Park for about 1.1 km, from block 1 to block 11. See the giant sculptures and the international contest by daylight and have lunch at the stalls. In the afternoon, take the subway and a shuttle bus to Tsudome and ride an inner tube down a snow slope. Go up the TV Tower a little before sunset to watch the site light up below, then catch the projection mapping. Finish with the ice sculptures under the Susukino neon, and dinner. Leave your hotel near Sapporo Station, Odori or Susukino a little after 9:00; back around 21:00.",
        "favName": "The site lighting up, from the TV Tower",
        "favText": "February sunset is 16:50–17:00. From the deck 90 m up you look straight down the length of the site.",
        "favPhoto": [
          "tvtower",
          0
        ],
        "who": [
          "2027: Thursday 4 – Thursday 11 February (a holiday). All three sites, Odori, Susukino and Tsudome, are free",
          "Sculptures, events and show times are from 2026. The 2027 programme goes up on the official site from mid-December 2026",
          "February in Sapporo averages −2.3 °C. Wear a hat, gloves, ear muffs and winter boots with a deep tread",
          "The grounds are very slippery. Official shops at the Odori site lend walking poles for free and sell grips",
          "Leave big bags at the festival bag drops at Odori or Sapporo Station (¥1,000 a bag in 2026). The TV Tower keeps none",
          "The Odori site is lit until 22:00, the Susukino ice until 23:00 (22:00 on the last day)",
          "At weekends and on the holiday, Tsudome’s tube slider uses numbered tickets (2026); by the afternoon they may be gone"
        ],
        "dayHead": "The day (all day; times are 2026 examples and February 2027 sunsets)",
        "day": [
          {
            "time": "9:30",
            "area": "Odori 1–3",
            "title": "West from the foot of the TV Tower",
            "text": "About 10 minutes from Sapporo Station through the Chi-Ka-Ho walkway. Block 2 has sculptures made by local groups.",
            "photo": [
              "odori1",
              0
            ]
          },
          {
            "time": "10:00",
            "area": "Odori 4–6",
            "title": "The giant sculptures",
            "text": "Built over about a month by the Self-Defense Forces and volunteers.",
            "photo": [
              "odori4",
              0
            ]
          },
          {
            "time": "10:50",
            "area": "Odori 7–8",
            "title": "More giants, and an early lunch at the stalls",
            "text": "In 2026 block 8 had the most food stalls.",
            "photo": [
              "odori7",
              1
            ]
          },
          {
            "time": "11:50",
            "area": "Odori 9–11",
            "title": "Sculptures from around the world",
            "text": "Block 11 hosts the International Snow Sculpture Contest.",
            "photo": [
              "odori9",
              0
            ]
          },
          {
            "time": "13:30",
            "area": "Tsudome",
            "title": "Down a snow slope on an inner tube",
            "text": "12:51 subway from Nishi-11-chome → Sakaemachi 13:15 → shuttle bus (¥200 cash).",
            "photo": [
              "tsudome",
              0
            ],
            "note": "Sakaemachi 13:15"
          },
          {
            "time": "16:00",
            "area": "TV Tower",
            "title": "Sunset from the deck",
            "text": "The 15:35 subway from Sakaemachi reaches Odori at 15:48.",
            "photo": [
              "tvtower",
              1
            ]
          },
          {
            "time": "17:00",
            "area": "Odori by night",
            "title": "Projection mapping",
            "text": "In 2026: block 5 17:30–21:45, block 8 17:30–20:30.",
            "photo": [
              "odorinight",
              0
            ]
          },
          {
            "time": "18:45",
            "area": "Susukino",
            "title": "Ice under the neon",
            "text": "Including blocks with fish frozen inside. Lit until 23:00.",
            "photo": [
              "susukino",
              3
            ]
          },
          {
            "time": "19:30",
            "area": "Susukino",
            "title": "Miso ramen or grilled lamb",
            "text": "Festival nights get busy, so book the place you want.",
            "photo": [
              "yuhan",
              2
            ],
            "note": "Back around 21:00"
          }
        ],
        "dealsLead": "All three festival sites are free. The subway takes IC cards.",
        "deals": [
          {
            "name": "Sapporo Snow Festival (all three sites)",
            "price": "Free",
            "text": "The Odori site is open any time and lit until 22:00. Tsudome 10:00–16:00.",
            "url": "https://www.snowfes.com/en/"
          },
          {
            "name": "Sapporo TV Tower observation deck",
            "price": "¥1,200",
            "text": "9:00–22:00. The day-and-night ticket (one visit each) is ¥1,700, valid three days.",
            "url": "https://www.tv-tower.co.jp/pricetime.html"
          },
          {
            "name": "Subway",
            "price": "¥210–290",
            "text": "IC cards work. Weekends and holidays: Donichika day pass, ¥520, cash only.",
            "url": "https://www.city.sapporo.jp/st/s109/23591.html"
          },
          {
            "name": "Tsudome shuttle bus",
            "price": "¥200 one way",
            "text": "Cash only, no IC cards. Free for primary-school age and under (2026).",
            "url": "https://www.snowfes.com/news/842.html"
          },
          {
            "name": "Festival bag drop",
            "price": "¥1,000 a bag",
            "text": "Odori Station basement and the Sapporo Station tourist office (2026).",
            "url": "https://www.sapporo.travel/?p=115168"
          }
        ]
      },
      "night": {
        "kicker": "Sapporo Snow Festival, 4–11 February 2027 (from late afternoon)",
        "h1": "When the sun goes down, the sculptures turn into screens of light. The festival at night, in four hours.",
        "lead": "For a day spent in Otaru or at a hot spring, back in Sapporo by late afternoon. Go up the TV Tower around 16:00 and look down on the site just before sunset. Once the lights are on, walk the lit sculptures and projection mapping from block 1 to block 11, with a snack at the stalls, then the ice sculptures under the Susukino neon. Dinner in Susukino, and back at your hotel around 22:00.",
        "favName": "Projection mapping on the giant sculptures",
        "favText": "In 2026: block 5 17:30–21:45, block 8 17:30–20:30. Times and shows change every year. (Photo from 2016)",
        "favPhoto": [
          "odori7",
          0
        ],
        "who": [
          "2027: Thursday 4 – Thursday 11 February (a holiday). All three sites, Odori, Susukino and Tsudome, are free",
          "Sculptures, events and show times are from 2026. The 2027 programme goes up on the official site from mid-December 2026",
          "February in Sapporo averages −2.3 °C. Wear a hat, gloves, ear muffs and winter boots with a deep tread",
          "The grounds are very slippery. Official shops at the Odori site lend walking poles for free and sell grips",
          "Leave big bags at the festival bag drops at Odori or Sapporo Station (¥1,000 a bag in 2026). The TV Tower keeps none",
          "The Odori site is lit until 22:00, the Susukino ice until 23:00 (22:00 on the last day)"
        ],
        "dayHead": "The evening (times are 2026 examples and February 2027 sunsets)",
        "day": [
          {
            "time": "16:00",
            "area": "TV Tower",
            "title": "The site from above, before sunset",
            "text": "February sunset is 16:50–17:00. There can be a wait to go up.",
            "photo": [
              "tvtower",
              0
            ]
          },
          {
            "time": "16:50",
            "area": "Odori 1–3",
            "title": "The sculptures lit up",
            "text": "Walk west on the north path (one-way in 2026).",
            "photo": [
              "odori1",
              0
            ]
          },
          {
            "time": "17:15",
            "area": "Odori 4–6",
            "title": "Projection mapping in block 5",
            "text": "From 17:30 in 2026.",
            "photo": [
              "odori4",
              0
            ]
          },
          {
            "time": "17:50",
            "area": "Odori 7–8",
            "title": "A snack at the stalls, and block 8’s show",
            "text": "Block 8: 17:30–20:30 in 2026.",
            "photo": [
              "odori7",
              3
            ]
          },
          {
            "time": "18:40",
            "area": "Odori 9–11",
            "title": "The international contest and a light show",
            "text": "Then back along the south path to Ekimae-dori.",
            "photo": [
              "odori9",
              1
            ]
          },
          {
            "time": "19:30",
            "area": "Susukino",
            "title": "Ice under the neon",
            "text": "Ten minutes south along Ekimae-dori. Lit until 23:00.",
            "photo": [
              "susukino",
              1
            ]
          },
          {
            "time": "20:15",
            "area": "Susukino",
            "title": "Dinner",
            "text": "Cocono Susukino’s 4th floor is open until midnight.",
            "photo": [
              "yuhan",
              0
            ],
            "note": "Back around 22:00"
          }
        ],
        "dealsLead": "All three festival sites are free. This course is almost all on foot.",
        "deals": [
          {
            "name": "Sapporo Snow Festival (all three sites)",
            "price": "Free",
            "text": "The Odori site is open any time and lit until 22:00. Tsudome 10:00–16:00.",
            "url": "https://www.snowfes.com/en/"
          },
          {
            "name": "Sapporo TV Tower observation deck",
            "price": "¥1,200",
            "text": "9:00–22:00. The day-and-night ticket (one visit each) is ¥1,700, valid three days.",
            "url": "https://www.tv-tower.co.jp/pricetime.html"
          },
          {
            "name": "Subway",
            "price": "¥210–290",
            "text": "IC cards work. Weekends and holidays: Donichika day pass, ¥520, cash only.",
            "url": "https://www.city.sapporo.jp/st/s109/23591.html"
          },
          {
            "name": "Festival bag drop",
            "price": "¥1,000 a bag",
            "text": "Odori Station basement and the Sapporo Station tourist office (2026).",
            "url": "https://www.sapporo.travel/?p=115168"
          }
        ]
      }
    },
    "courseDay": "All day\nsculptures, Tsudome, night",
    "courseNight": "From late afternoon\nthe lights after dark"
  }
};
