/* Page texts in Japanese and English.
   Toshi 個人のマップ。岩国・錦帯橋の1日（広島から。起点は広島駅〜八丁堀のホテル。コースは1つ、最初から「選んで回る」）：
   1 広島→岩国・2 錦帯橋（河原から）・3 たもとでお昼（岩国寿司）・4 吉香公園と吉川史料館・5 ロープウエーと岩国城・6 シロヘビの館・
   7 たもとの温泉と夜の錦帯橋・8 帰りに宮島の夕暮れ（7か8のどちらか）・9 岩国→広島。
   写真は岩国が Wikimedia Commons、宮島の夕暮れだけオーナーの写真。写真は [スポットの番号, 写真の番号]。
   時刻・料金は2026年11月30日に確認（出典は data/routes/iwakuni.json の sources。データは scripts/build_iwakuni_data.py）。
   このファイルは直接直してよい。直したら scripts/sync_iwakuni.py の EXTRA の js/i18n.js を上げてから sync を実行する */
window.IWAKUNI_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "岩国・錦帯橋 広島から Iwakuni MAP",
    "titleMain": "岩国・錦帯橋",
    "titleSub": "Iwakuni and Kintaikyo, a day from Hiroshima",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。電車の時刻は平日と土日祝で少し違います（両方書いてあります）。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "文章：Toshi<br>写真：岩国は Wikimedia Commons（撮影者とライセンスを各写真に表示しています）、宮島の夕暮れは Toshi（2023年8月・2024年12月）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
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
    "pickNote": "行かない場所は「行く」を押して外せます。広島→岩国と帰りはいつも入ります。夕方は7（夜の錦帯橋）か8（宮島の夕暮れ）のどちらかを選んでください。時間は最初の組み合わせの目安です。",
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
    "intro": {
      "kicker": "広島から日帰り（9時ごろに出る）",
      "h1": "川をまたぐ5つの木のアーチ。河原から見上げ、城山から見下ろし、明かりが入るまで。",
      "lead": "錦帯橋（きんたいきょう）は、錦川（にしきがわ）にかかる長さ約193mの木の橋。河原へ下りると、アーチの裏の木組みが真上に見えます。たもとで岩国寿司のお昼を食べたら、橋を渡って吉香公園と吉川史料館へ。ロープウエーで上がった岩国城の天守からは、川をまたぐ橋と城下町。午後は橋を戻ってたもとの温泉で温まり、日が沈んで明かりの入る橋を見てから広島へ戻ります。帰りに宮島口で降りて、夕暮れの大鳥居に寄る日にもできます。広島を9時ごろに出て、20時半ごろに戻ります。",
      "favLabel": "いちばんの見どころ",
      "favName": "河原から見上げる錦帯橋",
      "favText": "渡る前に、町側の河原へ。石の橋脚の上に、木を組んだアーチが続きます。（写真：Suicasmo / CC BY-SA 4.0）",
      "favPhoto": [
        2,
        0
      ],
      "whoHead": "先に知っておくこと",
      "who": [
        "錦帯橋の入橋料は往復だけ（大人500円）。ロープウエーと岩国城にも行くなら、セット券（大人1,550円）を料金所で",
        "橋の上では食べたり飲んだりできません",
        "ロープウエーと岩国城は、2027年1月12日〜2月19日は終日休み。12月23日・31日は14:00から休み",
        "お昼の錦帯橋ダイニング桜と吉川史料館は水曜休み",
        "たもとの日帰り温泉は、金・土・祝日・祝前日は17:00まで（受付16:00）。タトゥーの決まりは公式サイトに書かれていません（要確認）",
        "いわくにバスで交通系ICカードが使えるかは要確認。小銭を用意しておくと安心です"
      ],
      "dayHead": "1日の流れ（12月の平日の目安）",
      "from": "",
      "day": [
        {
          "time": "9:08",
          "area": "広島→岩国",
          "title": "JR山陽本線で50分",
          "text": "土日祝は9:00発。岩国駅西口からバスで15分。（写真：Tokyo-Good / CC BY-SA 4.0）",
          "photo": [
            1,
            0
          ],
          "note": "錦帯橋 10:15ごろ"
        },
        {
          "time": "10:20",
          "area": "錦帯橋",
          "title": "河原から見上げる",
          "text": "渡るのはお昼のあと。（写真：Urashimataro / パブリックドメイン）",
          "photo": [
            2,
            1
          ]
        },
        {
          "time": "11:00",
          "area": "町側のたもと",
          "title": "岩国寿司でお昼",
          "text": "開店すぐの11時に。水曜休み。（写真：そらみみ / CC BY-SA 4.0）",
          "photo": [
            3,
            0
          ]
        },
        {
          "time": "12:00",
          "area": "吉香公園",
          "title": "橋を渡って、お堀と史料館",
          "text": "錦雲閣と吉川史料館。（写真：Yu-ki-na / CC BY-SA 3.0）",
          "photo": [
            4,
            0
          ]
        },
        {
          "time": "13:00",
          "area": "岩国城",
          "title": "ロープウエーで天守へ",
          "text": "上から錦帯橋を見下ろす。（写真：Hideto KOBAYASHI / CC BY 2.0）",
          "photo": [
            5,
            0
          ]
        },
        {
          "time": "14:15",
          "area": "山麓駅前",
          "title": "シロヘビの館",
          "text": "真っ白なヘビを見る。（写真：そらみみ / CC BY-SA 4.0）",
          "photo": [
            6,
            1
          ]
        },
        {
          "time": "15:00",
          "area": "町側のたもと",
          "title": "温泉と、夕暮れの橋",
          "text": "12月は17:00ごろ日が沈み、明かりが入る。（写真：Urashimataro / パブリックドメイン）",
          "photo": [
            7,
            0
          ]
        },
        {
          "time": "19:11",
          "area": "錦帯橋→広島",
          "title": "バスとJRで広島へ",
          "text": "岩国19:46発。最終は岩国23:05発。（写真：ノボホショコロトソ / CC BY 4.0）",
          "photo": [
            9,
            0
          ],
          "note": "広島 20:37"
        }
      ],
      "timeSuffix": "",
      "dealsHead": "交通費と入場料のめやす",
      "dealsLead": "広島から岩国はJRで片道770円、岩国駅から錦帯橋はバスで300円。橋・ロープウエー・岩国城は、別々に払うより1,550円のセット券が得です。",
      "deals": [
        {
          "name": "JR 広島→岩国",
          "price": "770円",
          "text": "片道、ICカード。約50分。",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "いわくにバス 岩国駅→錦帯橋",
          "price": "300円",
          "text": "片道、約15分。ICカードが使えるかは要確認。",
          "url": "https://www.iwakuni-bus.com/"
        },
        {
          "name": "錦帯橋 入橋料（往復）",
          "price": "500円",
          "text": "往復だけ。料金所に人がいない時間は夜間料金箱へ。",
          "url": "https://kintaikyo.iwakuni-city.net/summary.html"
        },
        {
          "name": "セット券（橋・ロープウエー往復・岩国城）",
          "price": "1,550円",
          "text": "別々だと1,750円。錦帯橋の料金所で。",
          "url": "https://kintaikyo.iwakuni-city.net/summary.html"
        },
        {
          "name": "吉川史料館",
          "price": "700円",
          "text": "9:00〜17:00、水曜休み。",
          "url": "https://www.kikkawa7.or.jp/usage/"
        },
        {
          "name": "岩国シロヘビの館",
          "price": "200円",
          "text": "9:00〜17:00、年中無休。",
          "url": "https://www.shirohebi.com/location.html"
        },
        {
          "name": "錦帯橋温泉 日帰り入浴",
          "price": "1,700円",
          "text": "ホテルのレストランで2,000円以上食べると900円。入湯税150円が別。",
          "url": "https://www.iwakunikankohotel.co.jp/onsen/"
        }
      ],
      "dealsNote": "大人の運賃・料金です。2026年11月30日に、岩国市・各施設の公式サイト、いわくにバスの公式の時刻データ、乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "dealsMore": "公式サイトで見る",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "番号の順に",
          "text": "1から9の順に回ると、午前は橋の町側、昼すぎは山側の公園とお城、夕方は温泉と夜の橋。「おすすめの時間」は、広島を9時ごろに出た日の目安です。"
        },
        {
          "title": "夕方を選ぶ",
          "text": "7（温泉と夜の錦帯橋）と8（帰りに宮島の夕暮れ）は、どちらか一方を選びます。「行く」を押すと外せます。外したときの帰り方は、ひとことで出ます。"
        },
        {
          "title": "番号をタップ",
          "text": "写真・説明・時刻・料金が見られます。入口や休み、荷物など、入口で困ることはいちばん上に出ます。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップ」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "footer1": "Toshiが作った、オリジナルマップです（岩国の写真は Wikimedia Commons、宮島の夕暮れは Toshi の写真）。"
    },
    "ferry": "フェリー",
    "ropeway": "ロープウエー",
    "light": "ライトアップ"
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Iwakuni and Kintaikyo MAP: a day from Hiroshima",
    "titleMain": "Iwakuni and Kintaikyo",
    "titleSub": "岩国・錦帯橋 a day from Hiroshima",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "The numbers are the order to go in. Train times differ a little between weekdays and weekends/holidays (both are given). The dotted line only shows the order; it is not the actual path.",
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
    "credit": "Text: Toshi<br>Photos: Iwakuni from Wikimedia Commons (the photographer and licence are shown on each photo); Miyajima at dusk by Toshi (August 2023, December 2024)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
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
    "pickNote": "Tap “Going” to drop a place. Hiroshima → Iwakuni and the way back are always on your route. For the evening, choose either 7 (the bridge at night) or 8 (Miyajima at dusk). Times are for the starting selection.",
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
    "intro": {
      "kicker": "A day trip from Hiroshima (leave around 9)",
      "h1": "Five wooden arches over the river: from below, from the castle above, and lit up after dark.",
      "lead": "Kintaikyo is a 193-metre wooden bridge over the Nishiki River. Walk down to the riverbed and the timberwork of its arches is right above you. After a lunch of Iwakuni-zushi by the bridge, cross to Kikko Park and the Kikkawa Museum, then ride the ropeway up to Iwakuni Castle and look down on the bridge and the old town. In the afternoon, cross back, warm up in the day spa by the bridge, and stay until the sun goes down and the lights come on. Or get off at Miyajimaguchi on the way back for the great torii at dusk. Leave Hiroshima around 9 and be back around 20:30.",
      "favLabel": "Best moment",
      "favName": "Kintaikyo from the riverbed",
      "favText": "Before you cross, go down to the riverbed on the town side: wooden arches stand one after another on stone piers. (Photo: Suicasmo / CC BY-SA 4.0)",
      "favPhoto": [
        2,
        0
      ],
      "whoHead": "Good to know",
      "who": [
        "Bridge tickets are return only (¥500). If you will also ride the ropeway and visit the castle, buy the ¥1,550 set ticket at the booth",
        "No eating or drinking on the bridge",
        "The ropeway and castle are closed all day from 12 January to 19 February 2027, and from 14:00 on 23 and 31 December",
        "Kintaikyo Dining Sakura (lunch) and the Kikkawa Museum are closed on Wednesdays",
        "The day spa by the bridge closes at 17:00 on Fridays, Saturdays, holidays and holiday eves (last entry 16:00). Its website says nothing about tattoos (please check)",
        "We could not confirm whether Iwakuni Bus takes IC cards; have coins ready"
      ],
      "dayHead": "The day (a weekday in December)",
      "from": "",
      "day": [
        {
          "time": "9:08",
          "area": "Hiroshima → Iwakuni",
          "title": "50 minutes on the JR Sanyo Line",
          "text": "9:00 on weekends. Then 15 minutes by bus from the west exit. (Photo: Tokyo-Good / CC BY-SA 4.0)",
          "photo": [
            1,
            0
          ],
          "note": "Kintaikyo about 10:15"
        },
        {
          "time": "10:20",
          "area": "Kintaikyo",
          "title": "Look up from the riverbed",
          "text": "You cross after lunch. (Photo: Urashimataro / public domain)",
          "photo": [
            2,
            1
          ]
        },
        {
          "time": "11:00",
          "area": "Town end of the bridge",
          "title": "Iwakuni-zushi for lunch",
          "text": "Go at 11 when it opens. Closed Wednesdays. (Photo: そらみみ / CC BY-SA 4.0)",
          "photo": [
            3,
            0
          ]
        },
        {
          "time": "12:00",
          "area": "Kikko Park",
          "title": "Across the bridge: the moat and the museum",
          "text": "Kin’unkaku and the Kikkawa Museum. (Photo: Yu-ki-na / CC BY-SA 3.0)",
          "photo": [
            4,
            0
          ]
        },
        {
          "time": "13:00",
          "area": "Iwakuni Castle",
          "title": "Ropeway up to the keep",
          "text": "Look down on the bridge. (Photo: Hideto KOBAYASHI / CC BY 2.0)",
          "photo": [
            5,
            0
          ]
        },
        {
          "time": "14:15",
          "area": "Ropeway station",
          "title": "White Snake Museum",
          "text": "Pure-white snakes. (Photo: そらみみ / CC BY-SA 4.0)",
          "photo": [
            6,
            1
          ]
        },
        {
          "time": "15:00",
          "area": "Town end of the bridge",
          "title": "A hot bath, then the bridge at dusk",
          "text": "In December the sun sets around 17:00 and the lights come on. (Photo: Urashimataro / public domain)",
          "photo": [
            7,
            0
          ]
        },
        {
          "time": "19:11",
          "area": "Kintaikyo → Hiroshima",
          "title": "Bus and JR back",
          "text": "The 19:46 from Iwakuni. Last train 23:05. (Photo: ノボホショコロトソ / CC BY 4.0)",
          "photo": [
            9,
            0
          ],
          "note": "Hiroshima 20:37"
        }
      ],
      "timeSuffix": "",
      "dealsHead": "Fares and admission",
      "dealsLead": "JR from Hiroshima to Iwakuni is ¥770 each way and the bus to the bridge ¥300. For the bridge, ropeway and castle, the ¥1,550 set ticket is cheaper than paying separately.",
      "deals": [
        {
          "name": "JR Hiroshima → Iwakuni",
          "price": "¥770",
          "text": "One way, IC card. About 50 minutes.",
          "url": "https://transit.yahoo.co.jp/"
        },
        {
          "name": "Iwakuni Bus, station → Kintaikyo",
          "price": "¥300",
          "text": "One way, about 15 minutes. IC cards: please check.",
          "url": "https://www.iwakuni-bus.com/"
        },
        {
          "name": "Kintaikyo Bridge (return)",
          "price": "¥500",
          "text": "Return only. Night box when the booth is unstaffed.",
          "url": "https://kintaikyo.iwakuni-city.net/en/"
        },
        {
          "name": "Set ticket (bridge, ropeway return, castle)",
          "price": "¥1,550",
          "text": "¥1,750 separately. Sold at the bridge booth.",
          "url": "https://kintaikyo.iwakuni-city.net/summary.html"
        },
        {
          "name": "Kikkawa Historical Museum",
          "price": "¥700",
          "text": "9:00–17:00, closed Wednesdays.",
          "url": "https://www.kikkawa7.or.jp/usage/"
        },
        {
          "name": "Iwakuni White Snake Museum",
          "price": "¥200",
          "text": "9:00–17:00, open daily.",
          "url": "https://www.shirohebi.com/location.html"
        },
        {
          "name": "Kintaikyo Onsen day bathing",
          "price": "¥1,700",
          "text": "¥900 if you spend ¥2,000 at the hotel restaurants. Bathing tax ¥150 extra.",
          "url": "https://www.iwakunikankohotel.co.jp/onsen/"
        }
      ],
      "dealsNote": "Adult fares and prices. Checked on 30 November 2026 on Iwakuni City’s and each place’s official websites, Iwakuni Bus’s official timetable data and a route planner (3 and 5 December timetables).",
      "dealsMore": "See official site",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Follow the numbers",
          "text": "Going 1 to 9 gives you the town side of the bridge in the morning, the park and castle on the hill side after lunch, and the spa and the bridge at night in the evening. “Recommended” times assume you leave Hiroshima around 9."
        },
        {
          "title": "Choose your evening",
          "text": "Pick either 7 (spa and the bridge at night) or 8 (Miyajima at dusk on the way back). Tap “Going” to drop a place; a short note tells you how to get back instead."
        },
        {
          "title": "Tap a number",
          "text": "See photos, tips, times and fees. Things that can stop you at the door — gates, closing days, luggage — are shown at the top."
        },
        {
          "title": "Get directions",
          "text": "Use the Google Maps buttons at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "footer1": "An original map made by Toshi (Iwakuni photos from Wikimedia Commons; Miyajima at dusk by Toshi)."
    },
    "ferry": "Ferry",
    "ropeway": "Ropeway",
    "light": "Light-up"
  }
};
