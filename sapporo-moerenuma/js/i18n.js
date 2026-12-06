/* Page texts in Japanese and English.
   Toshi 個人のマップ。札幌 モエレ沼公園とサッポロビール（起点は札幌駅〜大通〜すすきののホテル、9:15に出る）。コースは1つ（data/routes/sapporo-moerenuma.json）。
   紹介ページの写真は [スポットの id, 写真の番号]。写真は Wikimedia Commons と、2026-12-05 からオーナーの写真（<id>-<番号>.jpg。並びは scripts/build_sapporo_data.py の OWN）。行った・食べたと書かない。
   時刻・料金は2026年11月29日に確認（出典は data/routes/sapporo-moerenuma*.json の sources）。
   このファイルは直接直してよい。直したら scripts/sync_sapporo_moerenuma.py の bump を上げてから sync を実行する */
window.SAPPORO_MOERENUMA_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "札幌 モエレ沼公園とサッポロビール Sapporo Moerenuma MAP",
    "titleMain": "モエレ沼公園とサッポロビール",
    "titleSub": "Moerenuma Park & Sapporo Beer",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。出発の駅は、どの組み合わせでも入ります。",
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
          "text": "最初は、時間割どおりに回れる3か所（モエレ沼公園・サッポロファクトリー・ビール博物館とビール園）が選んであります。外すと、そのときの回り方がひとことで出ます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの日・冬の歩道・ICカードなど、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "帰りのバスを先に見る",
          "text": "モエレ沼公園のバスは1時間に1〜2本です。公式の時刻表（PDF）へのリンクを、1番と2番のスポットに置いてあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。札幌のほかの1日は、マップ一覧の北海道の段にあります。"
        }
      ],
      "kicker": "札幌の東へ1日（9:15にホテルを出る）",
      "h1": "雪原に置かれたガラスのピラミッド。夜は赤れんがのビール園でジンギスカン。",
      "lead": "彫刻家イサム・ノグチが「公園全体を一つの彫刻に」と設計したモエレ沼公園。冬は一面の雪原に、ガラスのピラミッドと山の形だけが浮かびます。街へ戻って、乗り換えの大通で味噌ラーメン発祥の店「味の三平」のお昼。サッポロファクトリーのガラス屋根のアトリウムでひと休み（11月〜12月25日は高さ15mのツリー）。午後は明治の赤れんがのサッポロビール博物館で、開拓使から始まったビールの歴史と試飲。晩ごはんは、となりのサッポロビール園で生ビールとジンギスカン。札幌駅・大通・すすきののホテルを9:15に出て、地下鉄とバスで回る1日です。",
      "favName": "雪原のガラスのピラミッド",
      "favText": "モエレ沼公園の「HIDAMARI」。中は暖かく、冬は外の雪原を見ながら休めます。9:00〜17:00、月曜休館、入館無料。",
      "favPhoto": [
        "moerenuma",
        0
      ],
      "who": [
        "モエレ沼公園行きのバス（中央バス［東79］［東69］）は1時間に1〜2本。この日は環状通東駅10:00発で行って、12:14発で戻ります",
        "ガラスのピラミッドは9:00〜17:00、月曜休館。冬は中のレストランが休みなので、お昼は大通の味の三平で（月曜と第2・第4火曜は休み。その日はサッポロファクトリーで）",
        "サッポロビール博物館は11:00〜18:00（最終入館17:30）、自由見学1,000円。英語などの音声ガイドあり。試飲付きガイドツアーは要予約・日本語のみ・月曜休止",
        "サッポロビール園は11:30〜21:00（L.O.20:40）、12月31日休み。夕方から混むので予約がおすすめ。ポプラ館は2027年1月中旬ごろまで休館",
        "サッポロファクトリーのジャンボクリスマスツリーは11月3日〜12月25日。赤れんがの「レンガ館」は休館中です",
        "地下鉄とバスはICカードで乗れます。バスに地下鉄の1日乗車券は使えません",
        "12月から3月は歩道が凍ります。モエレ沼公園はバス停からピラミッドまで雪の上を15分歩くので、溝のある冬靴で",
        "晩ごはんのあとは、ビール園の前からバスで札幌駅へ（19:09発など）。大通のイルミネーションは12月25日まで22:00まで"
      ],
      "dayHead": "1日の流れ（平日・土日祝とも。12月の時刻）",
      "day": [
        {
          "time": "9:15",
          "area": "大通",
          "title": "地下鉄東豊線で環状通東へ",
          "text": "大通9:32発→9:40着。駅のバスターミナルから10:00の［東79］。",
          "photo": [
            "eki",
            0
          ]
        },
        {
          "time": "10:30",
          "area": "モエレ沼公園",
          "title": "雪原のガラスのピラミッドとモエレ山",
          "text": "バス停から歩いて15分。12:14のバスで戻ります。",
          "photo": [
            "moerenuma",
            4
          ]
        },
        {
          "time": "12:55",
          "area": "大通・サッポロファクトリー",
          "title": "味噌ラーメン発祥の店でお昼、そしてアトリウムへ",
          "text": "大通の味の三平で味噌ラーメン。14時ごろからファクトリーのアトリウム、12月25日までは高さ15mのツリー。",
          "photo": [
            "factory",
            0
          ]
        },
        {
          "time": "15:00",
          "area": "サッポロビール博物館",
          "title": "明治の赤れんがで、ビールの歴史と試飲",
          "text": "自由見学は予約なし。最後に1階の Tasting Hall。",
          "photo": [
            "beer",
            0
          ]
        },
        {
          "time": "16:30",
          "area": "サッポロビール園",
          "title": "生ビールとジンギスカン",
          "text": "となりの赤れんがのビヤホール。予約がおすすめ。",
          "photo": [
            "beer",
            2
          ]
        }
      ],
      "dealsLead": "地下鉄とバスはICカードで乗れます。入場料は大人1人の金額です。",
      "deals": [
        {
          "name": "モエレ沼公園・ガラスのピラミッド",
          "price": "無料",
          "text": "公園 7:00〜22:00、ピラミッド 9:00〜17:00（月曜休館）。",
          "url": "https://moerenumapark.jp/"
        },
        {
          "name": "サッポロビール博物館（自由見学）",
          "price": "1,000円",
          "text": "11:00〜18:00（最終入館17:30）、予約不要。中学生〜20歳未満500円。音声ガイドは英語もあり。",
          "url": "https://www.sapporobeer.jp/brewery/s_museum/kengaku/"
        },
        {
          "name": "サッポロビール博物館（試飲付きガイドツアー）",
          "price": "2,000円",
          "text": "約55分、入館料と試飲2杯つき。要予約・日本語のみ・月曜休止。",
          "url": "https://www.sapporobeer.jp/brewery/s_museum/kengaku/"
        },
        {
          "name": "地下鉄 大通→環状通東",
          "price": "250円",
          "text": "東豊線で8分。バスの運賃は公式の時刻表には出ていないので、ICカードで乗るのが楽です。",
          "url": "https://www.city.sapporo.jp/st/josyaken/ryokin/ryoukin.html"
        }
      ]
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Sapporo: Moerenuma Park, the Sapporo Beer Museum and a grilled-lamb dinner",
    "titleMain": "Moerenuma Park & Sapporo Beer",
    "titleSub": "モエレ沼公園とサッポロビール",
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
    "pickNote": "To start with, the places that fit the timetable are already chosen, and the suggested times are for that combination. The station you start from is always included.",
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
          "text": "The three places that fit the timetable — Moerenuma Park, Sapporo Factory, and the Beer Museum with the Beer Garten — are chosen at first. Take one out and a line tells you how the day then works."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that trip people up at the door come first: closing days, icy pavements, IC cards. Times and prices are below them."
        },
        {
          "title": "Check the return bus first",
          "text": "Buses at Moerenuma Park run once or twice an hour. The official timetable (PDF) is linked from stops 1 and 2."
        },
        {
          "title": "Search the route in Google Maps",
          "text": "“Open in Google Maps” on each spot takes you straight to directions. Sapporo’s other days are in the Hokkaido section of the map list."
        }
      ],
      "kicker": "A day in east Sapporo (leave your hotel at 9:15)",
      "h1": "A glass pyramid on a field of snow, then grilled lamb in a red-brick beer hall.",
      "lead": "The sculptor Isamu Noguchi designed Moerenuma Park as a single sculpture; in winter only the glass pyramid and the shapes of the hills stand out of a white field. Back in town, lunch at Odori at Aji no Sanpei, where Sapporo miso ramen began, then a break under the glass roof of Sapporo Factory (with a 15 m Christmas tree until 25 December). In the afternoon, the Meiji red brick of the Sapporo Beer Museum for the story of the beer the Development Commission started, and a tasting. Dinner is draught beer and grilled lamb at the Sapporo Beer Garten next door. Leave your hotel by the station, Odori or Susukino at 9:15 and get round by subway and bus.",
      "favName": "The Glass Pyramid on the snowfield",
      "favText": "“Hidamari”, at the heart of Moerenuma Park. It is warm inside, a place to sit and look out over the snow. 9:00–17:00, closed Mondays, free.",
      "favPhoto": [
        "moerenuma",
        0
      ],
      "who": [
        "Buses to Moerenuma Park (Chuo Bus routes 79 and 69) run once or twice an hour. This day takes the 10:00 from Kanjo-dori-higashi and the 12:14 back",
        "The Glass Pyramid is open 9:00–17:00 and closed on Mondays. Its restaurant is closed in winter, so lunch is at Aji no Sanpei in Odori (closed Mondays and the 2nd and 4th Tuesdays; on those days eat at Sapporo Factory)",
        "The Sapporo Beer Museum is open 11:00–18:00 (last entry 17:30); the self-guided visit is ¥1,000 with an English audio guide. The tasting tour needs booking, is in Japanese only and does not run on Mondays",
        "The Sapporo Beer Garten is open 11:30–21:00 (last orders 20:40), closed 31 December; book, as it fills up in the evening. Its Poplar Hall is closed until about mid-January 2027",
        "Sapporo Factory’s giant Christmas tree is up from 3 November to 25 December. Its red-brick Renga-kan is closed",
        "The subway and buses take IC cards. The subway day pass is not valid on buses",
        "From December to March the pavements turn to ice; at Moerenuma it is fifteen minutes on snow from the bus stop to the Pyramid, so wear boots with a deep tread",
        "After dinner a bus from outside the Beer Garten goes to Sapporo Station (19:09 and others). The Odori illumination is lit until 22:00 up to 25 December"
      ],
      "dayHead": "The day, hour by hour (the same every day of the week; December times)",
      "day": [
        {
          "time": "9:15",
          "area": "Odori",
          "title": "The Toho line to Kanjo-dori-higashi",
          "text": "Odori 9:32 → 9:40, then the 10:00 route 79 bus from the station terminal.",
          "photo": [
            "eki",
            0
          ]
        },
        {
          "time": "10:30",
          "area": "Moerenuma Park",
          "title": "The Glass Pyramid and Moere-yama in the snow",
          "text": "Fifteen minutes on foot from the bus stop; back on the 12:14 bus.",
          "photo": [
            "moerenuma",
            4
          ]
        },
        {
          "time": "12:55",
          "area": "Odori & Sapporo Factory",
          "title": "Lunch where miso ramen began, then the atrium",
          "text": "Miso ramen at Aji no Sanpei in Odori, then from about 14:00 the Factory atrium, with a 15 m tree until 25 December.",
          "photo": [
            "factory",
            0
          ]
        },
        {
          "time": "15:00",
          "area": "Sapporo Beer Museum",
          "title": "Beer history and a tasting in Meiji red brick",
          "text": "No booking for the self-guided visit; the Tasting Hall is at the end.",
          "photo": [
            "beer",
            0
          ]
        },
        {
          "time": "16:30",
          "area": "Sapporo Beer Garten",
          "title": "Draught beer and grilled lamb",
          "text": "The red-brick beer hall next door; book ahead.",
          "photo": [
            "beer",
            2
          ]
        }
      ],
      "dealsLead": "The subway and buses take IC cards. Admission prices are for one adult.",
      "deals": [
        {
          "name": "Moerenuma Park & Glass Pyramid",
          "price": "Free",
          "text": "Park 7:00–22:00; Pyramid 9:00–17:00 (closed Mondays).",
          "url": "https://moerenumapark.jp/"
        },
        {
          "name": "Sapporo Beer Museum (self-guided)",
          "price": "¥1,000",
          "text": "11:00–18:00 (last entry 17:30), no booking. Ages 13–19 ¥500. Audio guide in English.",
          "url": "https://www.sapporobeer.jp/brewery/s_museum/kengaku/"
        },
        {
          "name": "Sapporo Beer Museum (tasting tour)",
          "price": "¥2,000",
          "text": "About 55 minutes, admission and two beers included. Booking required, Japanese only, not on Mondays.",
          "url": "https://www.sapporobeer.jp/brewery/s_museum/kengaku/"
        },
        {
          "name": "Subway, Odori → Kanjo-dori-higashi",
          "price": "¥250",
          "text": "8 minutes on the Toho line. The bus fare is not on the official timetable, so paying by IC card is easiest.",
          "url": "https://www.city.sapporo.jp/st/s107/77494.html"
        }
      ]
    }
  }
};
