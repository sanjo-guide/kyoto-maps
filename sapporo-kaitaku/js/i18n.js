/* Page texts in Japanese and English.
   Toshi 個人のマップ。札幌 北海道開拓の村と北海道博物館（起点は札幌駅〜大通〜すすきののホテル、9:15に出る）。コースは1つ（data/routes/sapporo-kaitaku.json）。
   紹介ページの写真は [スポットの id, 写真の番号]。写真は Wikimedia Commons と、2026-12-05 からオーナーの写真（<id>-<番号>.jpg。並びは scripts/build_sapporo_data.py の OWN）。行った・食べたと書かない。
   時刻・料金は2026年11月29日に確認（出典は data/routes/sapporo-kaitaku*.json の sources）。
   このファイルは直接直してよい。直したら scripts/sync_sapporo_kaitaku.py の bump を上げてから sync を実行する */
window.SAPPORO_KAITAKU_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "札幌 北海道開拓の村と北海道博物館 Historical Village of Hokkaido MAP",
    "titleMain": "開拓の村と北海道博物館",
    "titleSub": "Historical Village & Hokkaido Museum",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。最初は、時間割どおりに回れる場所が選ばれています。点線は順番を示す線で、実際の道ではありません。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。出発の駅と、晩ごはんのすすきのは、どの組み合わせでも入ります。",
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
    "intro": {
      "favLabel": "いちばんの見どころ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "入場料・乗り物",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、各施設の公式サイト、札幌市交通局のページ、乗換案内（12月3日・5日のダイヤ）で確認しました。食事代は別です。",
      "howHead": "このマップの使い方",
      "cta": "地図を見る",
      "footer1": "Toshiが作った、オリジナルマップです（公式サイトなどの情報と、Toshi と Wikimedia Commons の写真で紹介しています）。",
      "how": [
        {
          "title": "行き先を選ぶ",
          "text": "最初は、開拓の村と北海道博物館の2か所が選んであります。どちらかを外すと、そのときの回り方がひとことで出ます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの日・冬の歩道・ICカードなど、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "月曜に気をつける",
          "text": "冬（10月〜4月）は2か所とも月曜休み、12月29日〜1月3日も休みです。夏（5月〜9月）の開拓の村は無休です。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。札幌のほかの1日は、マップ一覧の北海道の段にあります。"
        }
      ],
      "kicker": "札幌の東の森へ1日（9:15にホテルを出る）",
      "h1": "雪に埋もれた明治の村を歩いて、北海道がどうできたかを知る。",
      "lead": "野幌（のっぽろ）の森の中に、北海道各地から移した明治・大正の建物52棟が並ぶ「北海道開拓の村」。雪かきされた道を歩いて、駅や新聞社、商家、民家の中に入ると、開拓の時代の暮らしが見えてきます。お昼は村の食堂で、にしんそばやいももち。午後は同じバスで北海道博物館へ移って、ナウマンゾウからアイヌの人びとの暮らし、開拓の時代までをたどります。札幌駅・大通・すすきののホテルを9:15に出て、地下鉄とバスで1時間ほど。夕方には街へ戻って、晩ごはんはすすきので。",
      "favName": "雪の中の開拓の村",
      "favText": "54.2haの村に52棟。冬は通りも屋根も雪の中。入口の建物は旧札幌停車場です。夏は馬車鉄道、冬は馬そりが走ります（冬の運行日は要確認）。",
      "favPhoto": [
        "kaitaku",
        1
      ],
      "who": [
        "冬（10月〜4月）は、開拓の村も北海道博物館も月曜休み（祝日のときは翌日・直後の平日）。12月29日〜1月3日も休み",
        "開拓の村は冬は9:00〜16:30（入場16:00まで）、一般1,000円。北海道博物館は冬は9:30〜16:30（入館16:00まで）、一般800円",
        "2か所なら共通入場券（一般1,400円）。中学生以下と65歳以上は、どちらも無料",
        "新札幌バスターミナル10番のりばからJR北海道バス［新22］で約20分（240円）。30分おきに出ています",
        "村の食堂は冬は平日11:00〜15:00、土日祝10:00〜15:00（食事）。食堂と入場券はキャッシュレス可、売店はクレジットカード不可",
        "建物の中も寒いので上着は着たまま。村の中は雪の上を歩くので、溝のある冬靴を",
        "英語のガイドは1週間前までに申し込みが必要。ふつうはスマートフォンのアプリ「ポケット学芸員」を使います",
        "入口の旧札幌停車場に無料のコインロッカーがあります"
      ],
      "dayHead": "1日の流れ（平日・土日祝とも。12月の時刻）",
      "day": [
        {
          "time": "9:15",
          "area": "大通",
          "title": "地下鉄東西線で終点の新さっぽろへ",
          "text": "大通9:31発→9:53着。バスターミナル10番から10:00の［新22］。",
          "photo": [
            "eki",
            0
          ]
        },
        {
          "time": "10:25",
          "area": "北海道開拓の村",
          "title": "明治の駅舎から、雪の通りへ",
          "text": "入口は旧札幌停車場。52棟の建物の中に入って見られます。",
          "photo": [
            "kaitaku",
            0
          ]
        },
        {
          "time": "12:00",
          "area": "開拓の村食堂",
          "title": "にしんそばと、いももち",
          "text": "入口近くの約200席の食堂。冬の食事は15:00まで。",
          "photo": [
            "kaitaku",
            5
          ]
        },
        {
          "time": "13:35",
          "area": "北海道博物館",
          "title": "ナウマンゾウから、アイヌの暮らし、開拓の時代まで",
          "text": "村から［新22］で2分。15:32のバスで新さっぽろへ。",
          "photo": [
            "hm",
            0
          ]
        },
        {
          "time": "17:00",
          "area": "すすきの",
          "title": "街へ戻って晩ごはん",
          "text": "大通に16:40ごろ。12月25日までは大通公園のイルミネーションを歩いてから。",
          "photo": [
            "susukino",
            0
          ]
        }
      ],
      "dealsLead": "地下鉄とバスはICカードで乗れます。入場料は大人1人の金額です。",
      "deals": [
        {
          "name": "北海道開拓の村",
          "price": "1,000円",
          "text": "冬は9:00〜16:30（入場16:00まで）、月曜休み。中学生以下・65歳以上は無料。",
          "url": "https://www.kaitaku.or.jp/userguide/"
        },
        {
          "name": "北海道博物館（総合展示）",
          "price": "800円",
          "text": "冬は9:30〜16:30（入館16:00まで）、月曜休館。大学生・高校生300円、中学生以下・65歳以上は無料。",
          "url": "https://www.hm.pref.hokkaido.lg.jp/guide"
        },
        {
          "name": "共通入場券（開拓の村＋北海道博物館）",
          "price": "1,400円",
          "text": "大学生・高校生1,000円。別々に買うより400円安くなります。",
          "url": "https://www.hm.pref.hokkaido.lg.jp/guide"
        },
        {
          "name": "大通→開拓の村（地下鉄＋バス）",
          "price": "570円",
          "text": "地下鉄東西線で新さっぽろ、JR北海道バス［新22］で開拓の村。バスだけなら240円。",
          "url": "https://www.hm.pref.hokkaido.lg.jp/guide/access/"
        }
      ]
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Sapporo: the Historical Village of Hokkaido and the Hokkaido Museum",
    "titleMain": "Historical Village & Hokkaido Museum",
    "titleSub": "開拓の村と北海道博物館",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "The numbers are the order you go round them. To start with, the places that fit the timetable are already chosen. The dotted line shows the order, not the actual streets.",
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
    "credit": "Text: Toshi<br>Photos: Toshi and Wikimedia Commons (for Commons photos the photographer and licence are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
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
    "pickNote": "To start with, the places that fit the timetable are already chosen, and the suggested times are for that combination. The station you start from and dinner in Susukino are always included.",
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
    "intro": {
      "favLabel": "Best moment",
      "whoHead": "Good to know",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "Admission and transport",
      "dealsMore": "See the official site or route planner",
      "dealsNote": "Prices are for one adult. Checked on 29 November 2026 against each place’s official website, the Sapporo transport bureau’s pages and a route planner (the 3 and 5 December timetable). Meals are extra.",
      "howHead": "How to use this map",
      "cta": "Open the map",
      "footer1": "An original map by Toshi, put together from official websites and other sources, with photos by Toshi and from Wikimedia Commons.",
      "how": [
        {
          "title": "Choose your stops",
          "text": "Both the Historical Village and the Hokkaido Museum are chosen at first. Take one out and a line tells you how the day then works."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that trip people up at the door come first: closing days, icy pavements, IC cards. Times and prices are below them."
        },
        {
          "title": "Watch out for Mondays",
          "text": "In winter (October to April) both close on Mondays, and both close 29 December – 3 January. In summer (May to September) the village is open every day."
        },
        {
          "title": "Search the route in Google Maps",
          "text": "“Open in Google Maps” on each spot takes you straight to directions. Sapporo’s other days are in the Hokkaido section of the map list."
        }
      ],
      "kicker": "A day in the forest east of Sapporo (leave your hotel at 9:15)",
      "h1": "Walk a Meiji village buried in snow, and find out how Hokkaido came to be.",
      "lead": "In the Nopporo forest, fifty-two Meiji and Taisho buildings brought from all over Hokkaido make up the Historical Village of Hokkaido. Walk the cleared paths and step into the station, the newspaper office, merchants’ houses and homes, and the settlers’ way of life comes into view. Lunch is herring soba or potato cakes at the village restaurant. In the afternoon the same bus takes you to the Hokkaido Museum, from Naumann elephants through Ainu life to the settlement era. Leave your hotel by the station, Odori or Susukino at 9:15; it is about an hour by subway and bus. Back in town by evening for dinner in Susukino.",
      "favName": "The Historical Village in the snow",
      "favText": "Fifty-two buildings over 54.2 hectares; in winter the streets and roofs are under snow. The entrance building is the old Sapporo Station. A horse tram runs in summer and a horse sleigh in winter (check the winter days).",
      "favPhoto": [
        "kaitaku",
        1
      ],
      "who": [
        "In winter (October to April) both the village and the museum close on Mondays (the next day or weekday if Monday is a holiday), and both close 29 December – 3 January",
        "The village is open 9:00–16:30 in winter (last entry 16:00), ¥1,000; the museum 9:30–16:30 in winter (last entry 16:00), ¥800",
        "For both, the joint ticket is ¥1,400. Under-16s and over-65s get into both free",
        "JR Hokkaido Bus Shin 22 from stand 10 at the Shin-Sapporo bus terminal takes about 20 minutes (¥240) and runs every 30 minutes",
        "The village restaurant serves meals 11:00–15:00 on weekdays and 10:00–15:00 at weekends in winter. Tickets and the restaurant take cashless payment; the shop takes no credit cards",
        "It is cold inside the buildings too, so keep your coat on, and wear boots with a good tread for the snowy paths",
        "An English guide must be booked a week ahead; most visitors use the smartphone app “Pocket Curator” instead",
        "There are free lockers in the entrance building"
      ],
      "dayHead": "The day, hour by hour (the same every day of the week; December times)",
      "day": [
        {
          "time": "9:15",
          "area": "Odori",
          "title": "The Tozai line to Shin-Sapporo",
          "text": "Odori 9:31 → 9:53, then the 10:00 Shin 22 bus from stand 10.",
          "photo": [
            "eki",
            0
          ]
        },
        {
          "time": "10:25",
          "area": "Historical Village of Hokkaido",
          "title": "From a Meiji station into the snowy streets",
          "text": "The entrance is the old Sapporo Station; you can go inside the fifty-two buildings.",
          "photo": [
            "kaitaku",
            0
          ]
        },
        {
          "time": "12:00",
          "area": "Village restaurant",
          "title": "Herring soba and potato cakes",
          "text": "A 200-seat restaurant near the entrance; winter meals until 15:00.",
          "photo": [
            "kaitaku",
            5
          ]
        },
        {
          "time": "13:35",
          "area": "Hokkaido Museum",
          "title": "From Naumann elephants to Ainu life and the settlement era",
          "text": "Two minutes on the Shin 22 bus; the 15:32 bus back to Shin-Sapporo.",
          "photo": [
            "hm",
            0
          ]
        },
        {
          "time": "17:00",
          "area": "Susukino",
          "title": "Back to town for dinner",
          "text": "At Odori around 16:40; until 25 December walk through the illumination first.",
          "photo": [
            "susukino",
            0
          ]
        }
      ],
      "dealsLead": "The subway and buses take IC cards. Admission prices are for one adult.",
      "deals": [
        {
          "name": "Historical Village of Hokkaido",
          "price": "¥1,000",
          "text": "Winter 9:00–16:30 (last entry 16:00), closed Mondays. Free for under-16s and over-65s.",
          "url": "https://www.kaitaku.or.jp/userguide/"
        },
        {
          "name": "Hokkaido Museum (main exhibition)",
          "price": "¥800",
          "text": "Winter 9:30–16:30 (last entry 16:00), closed Mondays. Students ¥300; under-16s and over-65s free.",
          "url": "https://www.hm.pref.hokkaido.lg.jp/guide"
        },
        {
          "name": "Joint ticket (village + museum)",
          "price": "¥1,400",
          "text": "Students ¥1,000. ¥400 less than buying both separately.",
          "url": "https://www.hm.pref.hokkaido.lg.jp/guide"
        },
        {
          "name": "Odori → the village (subway + bus)",
          "price": "¥570",
          "text": "Tozai line to Shin-Sapporo, then JR Hokkaido Bus Shin 22. The bus alone is ¥240.",
          "url": "https://www.hm.pref.hokkaido.lg.jp/guide/access/"
        }
      ]
    }
  }
};
