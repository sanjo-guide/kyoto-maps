/* Page texts in Japanese and English.
   Toshi 個人のマップ。金沢市内の1日（金沢駅のまわりのホテルから）。写真はすべてオーナーの写真（金沢のページの写真と写真アプリ、2024-09〜2026-06）。
   コースは3つ（一覧の上のボタン）：east＝ひがし茶屋街と兼六園（data/routes/kanazawa-city.json）、early＝早朝の兼六園から（kanazawa-city-early.json）、
   west＝長町と美術館（kanazawa-city-west.json）。intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。
   写真は [スポットの id, 写真の番号]。時刻・料金は2026年11月29日に確認（出典は data/routes/kanazawa-city.json の sources）。
   「使い方」の2つ目の文は金沢のページのオーナーの文（予定を詰め込みすぎないこと）。直すときはこのファイルを直接直してよい */
window.KANAZAWA_CITY_I18N = {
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
    "docTitle": "金沢市内の1日 Kanazawa City MAP",
    "titleMain": "金沢市内の1日",
    "titleSub": "A day in Kanazawa, from the station",
    "listNote": "番号は回る順番です。点線は順番を示す線で、実際の道ではありません。近いところは歩くのがいちばん楽しいです。",
    "credit": "写真・文章：Toshi<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "checked": "{d}に公式サイトやVISIT KANAZAWA、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
    "swCourse": "コース",
    "courseAria": "コース",
    "courseEast": "9時半に出発\nひがし茶屋街と兼六園",
    "courseEarly": "朝6時台に出発\n早朝の兼六園から",
    "courseWest": "9時半に出発\n長町と美術館",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "バス・入場料",
      "dealsMore": "公式サイトで見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、各施設の公式サイト・VISIT KANAZAWA・北陸鉄道の公式サイトで確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "コースを選ぶ",
          "text": "一覧の上のボタンで「ひがし茶屋街と兼六園」「早朝の兼六園から」「長町と美術館」を選べます。時間割と番号が変わります。2日あるなら、1日目と2日目にひとつずつがおすすめです。"
        },
        {
          "title": "詰め込みすぎない",
          "text": "疲れたら、どこかを飛ばしてかまいません。いちばん大事なのは、予定を詰め込みすぎないこと。本当に興味のある場所を、ゆっくり楽しんでください。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、予約・現金のみ・休みの曜日など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "dealsLead": "バスは中心部なら1回220円。兼六園は320円、金沢城公園・茶屋街・尾山神社は無料で歩けます。",
      "deals": [
        {
          "name": "城下まち金沢周遊バス",
          "price": "220円",
          "text": "1回。1日フリー乗車券は800円（車内では売っていません）。Suicaなどが使えるのはこのバスだけ。",
          "url": "https://www.hokutetsu.co.jp/tourism-bus/castle-town/"
        },
        {
          "name": "兼六園",
          "price": "320円",
          "text": "6〜17歳100円。早朝開園の時間は無料。",
          "url": "https://shiro-niwa.pref.ishikawa.lg.jp/kenrokuen-garden/info.html"
        },
        {
          "name": "志摩（ひがし茶屋街）",
          "price": "600円",
          "text": "茶室の抹茶は干菓子付き800円・生菓子付き1,000円（別料金）。",
          "url": "http://www.ochaya-shima.com/"
        },
        {
          "name": "金沢城 菱櫓・五十間長屋",
          "price": "320円",
          "text": "公園は無料。中は9:00〜16:30（入館16:00まで）。",
          "url": "https://visitkanazawa.jp/en/attractions/detail_10060.html"
        },
        {
          "name": "金沢21世紀美術館",
          "price": "1,200円",
          "text": "「今日から明日へ」（2027年4月18日まで）。無料の展示・無料のゾーンもあります。",
          "url": "https://www.kanazawa21.jp/data_list.php?g=7&d=1"
        },
        {
          "name": "鈴木大拙館",
          "price": "310円",
          "text": "高校生以下無料。月曜休み。",
          "url": "https://www.kanazawa-museum.jp/daisetz/access.html"
        },
        {
          "name": "妙立寺（忍者寺）",
          "price": "1,300円",
          "text": "2026年12月1日から。小学生1,000円。電話予約・現金のみ。",
          "url": "http://www.myouryuji.or.jp/67.html"
        },
        {
          "name": "武家屋敷跡 野村家",
          "price": "550円",
          "text": "2027年4月1日から750円。",
          "url": "https://www.nomurake.com/letter/2026/10/07/718/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです。写真はすべて自分で撮ったものです。"
    },
    "introFor": {
      "east": {
        "kicker": "金沢駅から（9時半ごろに出発）",
        "h1": "格子の茶屋街、雪吊りの松、夕暮れに明かりの入る神門。",
        "lead": "近江町市場で早めのお昼に海鮮丼。浅野川沿いの主計町を抜けて、ひがし茶屋街ではお茶屋「志摩」の茶室で抹茶を。午後は兼六園と金沢城を歩き、日が暮れるころ、尾山神社のステンドグラスの神門に明かりが入ります。晩ごはんは金沢駅の魚がし食堂で。2日あるなら、2日目は「長町と美術館」のコースへ。",
        "favName": "志摩の茶室で抹茶",
        "favText": "江戸時代のお茶屋の中で、庭を見ながら抹茶と和菓子。",
        "favPhoto": [
          "higashi",
          7
        ],
        "who": [
          "ふつうの路線バスではSuicaなどの交通系ICカードが使えません。使えるのは周遊バスだけ。路線バスは現金かクレジットカードのタッチ決済で",
          "志摩は手荷物をロッカーへ。裸足では入れないので靴下を",
          "兼六園・金沢城公園は、冬（10月16日〜2月末）は17:00まで。兼六園の入園は16:30まで",
          "魚がし食堂のRinto店は待つことが多い店。夜の営業は平日16:30から",
          "土曜の夜は金沢城公園が21:00まで開き、ライトアップバスも走ります（2027年1月は運休）"
        ],
        "day": [
          {
            "time": "9:30",
            "area": "金沢駅",
            "title": "鼓門からバスか歩きで",
            "text": "近江町市場まで歩いて15分、周遊バスなら5分。",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "9:40",
            "area": "近江町市場",
            "title": "市場を歩いて、早めのお昼",
            "text": "海鮮丼は昼の列ができる前に。",
            "photo": [
              "omicho",
              0
            ]
          },
          {
            "time": "11:00",
            "area": "主計町",
            "title": "浅野川沿いの茶屋街",
            "text": "細い路地は迷路のよう。",
            "photo": [
              "kazue",
              0
            ]
          },
          {
            "time": "11:25",
            "area": "ひがし茶屋街",
            "title": "裏の路地と志摩",
            "text": "茶室で抹茶と和菓子。",
            "photo": [
              "higashi",
              0
            ]
          },
          {
            "time": "13:45",
            "area": "兼六園",
            "title": "霞ヶ池と徽軫灯籠",
            "text": "冬は雪吊りの松。",
            "photo": [
              "kenrokuen",
              0
            ]
          },
          {
            "time": "15:20",
            "area": "金沢城公園",
            "title": "石川門から五十間長屋へ",
            "text": "公園は無料。",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "16:30",
            "area": "尾山神社",
            "title": "神門に明かりが入るころ",
            "text": "鼠多門を抜けてすぐ。",
            "photo": [
              "oyama",
              0
            ]
          },
          {
            "time": "17:20",
            "area": "金沢駅",
            "title": "魚がし食堂で晩ごはん",
            "text": "Rinto店は21:00まで。",
            "photo": [
              "uogashi",
              1
            ]
          }
        ]
      },
      "early": {
        "kicker": "金沢駅から（朝6時台のバスで）",
        "h1": "まだ人のいない兼六園で、池に朝の光が入るのを見る。",
        "lead": "兼六園は、有料の開園の前に無料で入れる時間があります。冬なら6時から7時45分まで。日の出のころの霞ヶ池と雪吊りの松を、ほとんど人のいない中で歩けます。そのまま金沢城公園を抜けて、近江町市場で朝ごはん。観光の人が増える前のひがし茶屋街を歩いたら、昼はホテルで休んで、午後は円形の閲覧室がある石川県立図書館でのんびり。夜は地元の人が集まる酒楽で魚を。",
        "favName": "夜明けの兼六園",
        "favText": "早朝開園は無料。冬は6:00〜7:45（入園7:30まで）。",
        "favPhoto": [
          "kenrokuen",
          1
        ],
        "who": [
          "兼六園の早朝開園は季節で変わります。11〜2月は6:00〜7:45、10月16〜31日は5:00〜7:45、3月と9月〜10月15日は5:00〜6:45、4〜8月は4:00〜6:45",
          "始発のバスは平日6:38・土日祝6:48（金沢駅東口6番）。路線バスなのでSuicaは使えません。現金かクレジットカードのタッチ決済で",
          "石川県立図書館は月曜休み。2026年12月21日〜2027年1月25日は休館",
          "酒楽は現金のみ・注文は紙に書く・基本は日本語だけ。営業時間は確かめられていません",
          "冬の朝は道が凍ることがあります。滑りにくい靴で"
        ],
        "day": [
          {
            "time": "6:38",
            "area": "金沢駅",
            "title": "始発のバスで兼六園へ",
            "text": "土日祝は6:48発。歩くなら30分。",
            "photo": [
              "eki",
              2
            ]
          },
          {
            "time": "6:50",
            "area": "兼六園",
            "title": "早朝開園（無料）",
            "text": "冬の日の出は6:45〜7:05ごろ。",
            "photo": [
              "kenrokuen",
              0
            ]
          },
          {
            "time": "7:45",
            "area": "金沢城公園",
            "title": "朝の三の丸広場",
            "text": "11〜2月は6:00から開いています。",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "8:40",
            "area": "近江町市場",
            "title": "市場で朝ごはん",
            "text": "7:00や8:00から開く店へ。",
            "photo": [
              "omicho",
              0
            ]
          },
          {
            "time": "9:55",
            "area": "主計町",
            "title": "朝の浅野川",
            "text": "ほとんど人がいない時間。",
            "photo": [
              "kazue",
              1
            ]
          },
          {
            "time": "10:15",
            "area": "ひがし茶屋街",
            "title": "静かなうちに",
            "text": "志摩は9:30から。",
            "photo": [
              "higashi",
              1
            ]
          },
          {
            "time": "14:30",
            "area": "石川県立図書館",
            "title": "ホテルで休んでから図書館へ",
            "text": "カフェ HUM&Go でコーヒーを。",
            "photo": [
              "library",
              0
            ]
          },
          {
            "time": "17:45",
            "area": "酒楽",
            "title": "地元の店で魚",
            "text": "現金のみ。",
            "photo": [
              "syuraku",
              2
            ]
          }
        ]
      },
      "west": {
        "kicker": "金沢駅から（9時半ごろに出発）",
        "h1": "土塀の路地、ガラスの美術館、水の上に浮かぶような白い館。",
        "lead": "長町の武家屋敷の路地を歩き、野村家の庭を縁側から。21世紀美術館では丸いガラスの建物をぐるりと歩き、緑の小径を抜けて鈴木大拙館で静かな水の庭を眺めます。犀川を渡ったら、仕掛けだらけの妙立寺（忍者寺）と、人の少ないにし茶屋街。夜は魚がし食堂の中央市場店へ。",
        "favName": "鈴木大拙館の水鏡の庭",
        "favText": "座って、ただ水を眺める場所。",
        "favPhoto": [
          "suzuki",
          0
        ],
        "who": [
          "妙立寺は電話予約（076-241-0888）。案内は日本語だけ・現金のみ・小学生未満は入れません",
          "21世紀美術館（展覧会）と鈴木大拙館は月曜休み。美術館のプールの地下は当日9:00から予約",
          "鈴木大拙館の展示室は撮影できません",
          "魚がし食堂の中央市場店は現金かPayPay。夜は17:00から",
          "ふつうの路線バスではSuicaが使えません（現金かクレジットカードのタッチ決済）"
        ],
        "day": [
          {
            "time": "9:30",
            "area": "金沢駅",
            "title": "バスで香林坊へ",
            "text": "10分ほど、220円。",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "9:50",
            "area": "長町",
            "title": "武家屋敷の路地と野村家",
            "text": "野村家は8:30から。",
            "photo": [
              "nagamachi",
              0
            ]
          },
          {
            "time": "11:15",
            "area": "21世紀美術館",
            "title": "丸いガラスの美術館",
            "text": "お昼は柿木畠の通りで。",
            "photo": [
              "museum21",
              0
            ]
          },
          {
            "time": "13:40",
            "area": "鈴木大拙館",
            "title": "水鏡の庭",
            "text": "緑の小径を抜けて。",
            "photo": [
              "suzuki",
              0
            ]
          },
          {
            "time": "15:00",
            "area": "妙立寺",
            "title": "仕掛けだらけのお寺",
            "text": "予約した回に。約40分。",
            "photo": [
              "myoryuji",
              0
            ]
          },
          {
            "time": "15:50",
            "area": "にし茶屋街",
            "title": "諸江屋でひと休み",
            "text": "犀川大橋から夕暮れの川。",
            "photo": [
              "nishi",
              0
            ]
          },
          {
            "time": "17:30",
            "area": "中央市場",
            "title": "魚がし食堂 中央市場店",
            "text": "待たずに入れることが多い店。",
            "photo": [
              "uogashi",
              3
            ]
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
    "docTitle": "Kanazawa City MAP: a day from the station",
    "titleMain": "A day in Kanazawa",
    "titleSub": "金沢市内の1日",
    "listNote": "Numbers show the order. The dotted line shows the order, not the actual path. Short hops are best on foot.",
    "credit": "Photos &amp; text: Toshi<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "checked": "Checked on official websites, VISIT KANAZAWA and a route planner on {d}. Details can change, so please check before you go.",
    "swCourse": "Course",
    "courseAria": "Course",
    "courseEast": "Leave around 9:30\nTeahouses & Kenrokuen",
    "courseEarly": "Leave before 7\nKenrokuen at dawn",
    "courseWest": "Leave around 9:30\nNagamachi & museums",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Buses and admission",
      "dealsMore": "See official site",
      "dealsNote": "Per adult. Checked on Nov 29, 2026 with the official sites, VISIT KANAZAWA and Hokutetsu.",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a course",
          "text": "Use the buttons above the list: Teahouses & Kenrokuen, Kenrokuen at dawn, or Nagamachi & museums. The timetable and numbers change. With two days, do one course each day."
        },
        {
          "title": "Don’t overpack the day",
          "text": "Skip a stop if you’re tired. The most important thing is not to overpack your schedule. Just take your time and enjoy the places that really interest you."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (bookings, cash only, closing days) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "dealsLead": "Buses in the centre are ¥220 a ride. Kenrokuen is ¥320; the castle park, the teahouse streets and Oyama Shrine are free.",
      "deals": [
        {
          "name": "Kanazawa Loop Bus",
          "price": "¥220",
          "text": "Per ride. One-day pass ¥800 (not sold on board). The only bus that takes Suica and similar cards.",
          "url": "https://www.hokutetsu.co.jp/tourism-bus/castle-town/"
        },
        {
          "name": "Kenrokuen Garden",
          "price": "¥320",
          "text": "Ages 6–17 ¥100. Free during the early-morning opening.",
          "url": "https://shiro-niwa.pref.ishikawa.lg.jp/kenrokuen-garden/info.html"
        },
        {
          "name": "Shima teahouse (Higashi Chaya)",
          "price": "¥600",
          "text": "Matcha in the tea room ¥800 or ¥1,000 extra.",
          "url": "http://www.ochaya-shima.com/english/index.html"
        },
        {
          "name": "Kanazawa Castle turret and storehouse",
          "price": "¥320",
          "text": "The park is free. Inside 9:00–16:30 (last entry 16:00).",
          "url": "https://visitkanazawa.jp/en/attractions/detail_10060.html"
        },
        {
          "name": "21st Century Museum",
          "price": "¥1,200",
          "text": "Current exhibition, until 18 April 2027. Some exhibitions and areas are free.",
          "url": "https://www.kanazawa21.jp/en/"
        },
        {
          "name": "D.T. Suzuki Museum",
          "price": "¥310",
          "text": "Free for high-school age and under. Closed Mondays.",
          "url": "https://www.kanazawa-museum.jp/daisetz/english/index.html"
        },
        {
          "name": "Myoryuji (Ninja Temple)",
          "price": "¥1,300",
          "text": "From 1 Dec 2026; children ¥1,000. Phone booking, cash only.",
          "url": "http://www.myouryuji.or.jp/en.html"
        },
        {
          "name": "Nomura samurai house",
          "price": "¥550",
          "text": "¥750 from 1 April 2027.",
          "url": "https://www.nomurake.com/"
        }
      ],
      "footer1": "An original map made by Toshi, with his own photos."
    },
    "introFor": {
      "east": {
        "kicker": "From Kanazawa Station (leave around 9:30)",
        "h1": "Latticed teahouses, pines roped against the snow, a shrine gate lit at dusk.",
        "lead": "An early seafood-bowl lunch at Omicho Market. Along the Asano River through Kazuemachi to Higashi Chaya, where you have matcha in the tea room of the old teahouse Shima. In the afternoon walk Kenrokuen and the castle park; as the sun sets, the stained-glass gate of Oyama Shrine lights up. Dinner at Uogashi Shokudo in the station. With a second day, do the Nagamachi & museums course.",
        "favName": "Matcha at Shima",
        "favText": "Matcha and a sweet, looking out on the garden of an Edo-period teahouse.",
        "favPhoto": [
          "higashi",
          7
        ],
        "who": [
          "Ordinary route buses don’t take Suica or other transport IC cards; only the Loop Bus does. Pay cash or tap a contactless credit card",
          "At Shima, bags go in lockers and bare feet aren’t allowed: wear socks",
          "In winter (16 Oct–end Feb) Kenrokuen and the castle park close at 17:00; last entry to Kenrokuen 16:30",
          "Uogashi Shokudo’s Rinto branch often has a wait. Dinner from 16:30 on weekdays",
          "On Saturday evenings the castle park stays open until 21:00 and the Light-up Bus runs (not in January 2027)"
        ],
        "day": [
          {
            "time": "9:30",
            "area": "Kanazawa Sta.",
            "title": "From the Tsuzumi-mon gate",
            "text": "15 minutes’ walk to Omicho, or 5 by Loop Bus.",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "9:40",
            "area": "Omicho",
            "title": "The market, then an early lunch",
            "text": "Seafood bowls before the noon queues.",
            "photo": [
              "omicho",
              0
            ]
          },
          {
            "time": "11:00",
            "area": "Kazuemachi",
            "title": "Teahouses by the Asano River",
            "text": "Lanes like a maze.",
            "photo": [
              "kazue",
              0
            ]
          },
          {
            "time": "11:25",
            "area": "Higashi Chaya",
            "title": "Backstreets and Shima",
            "text": "Matcha and a sweet in the tea room.",
            "photo": [
              "higashi",
              0
            ]
          },
          {
            "time": "13:45",
            "area": "Kenrokuen",
            "title": "Kasumigaike Pond and the Kotoji lantern",
            "text": "Yukizuri ropes in winter.",
            "photo": [
              "kenrokuen",
              0
            ]
          },
          {
            "time": "15:20",
            "area": "Castle park",
            "title": "Ishikawa-mon to Gojikken Nagaya",
            "text": "The park is free.",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "16:30",
            "area": "Oyama Shrine",
            "title": "As the gate lights come on",
            "text": "Just past the Nezumita-mon gate.",
            "photo": [
              "oyama",
              0
            ]
          },
          {
            "time": "17:20",
            "area": "Kanazawa Sta.",
            "title": "Dinner at Uogashi Shokudo",
            "text": "Rinto branch, open until 21:00.",
            "photo": [
              "uogashi",
              1
            ]
          }
        ]
      },
      "early": {
        "kicker": "From Kanazawa Station (first bus before 7)",
        "h1": "Watch the morning light reach the pond in an almost empty Kenrokuen.",
        "lead": "Before paid hours, Kenrokuen opens its gates for free — in winter from 6:00 to 7:45. Walk Kasumigaike Pond and the roped pines around sunrise with hardly anyone around. Carry on through the castle park to breakfast at Omicho Market and the teahouse streets before the crowds. Rest at the hotel at midday, spend a slow afternoon in the great round reading room of the Ishikawa Prefectural Library, and have fish for dinner at Syuraku, where the locals go.",
        "favName": "Kenrokuen at dawn",
        "favText": "The early opening is free. In winter 6:00–7:45 (last entry 7:30).",
        "favPhoto": [
          "kenrokuen",
          1
        ],
        "who": [
          "The early opening changes with the season: Nov–Feb 6:00–7:45; 16–31 Oct 5:00–7:45; March and 1 Sep–15 Oct 5:00–6:45; Apr–Aug 4:00–6:45",
          "First buses: 6:38 weekdays, 6:48 weekends and holidays (East Exit stop 6). Route buses don’t take Suica: pay cash or tap a contactless credit card",
          "The prefectural library is closed on Mondays, and from 21 Dec 2026 to 25 Jan 2027",
          "Syuraku is cash only, you write your order on paper, and staff mostly speak Japanese. Its hours are unconfirmed",
          "Pavements can be icy on winter mornings: wear shoes with grip"
        ],
        "day": [
          {
            "time": "6:38",
            "area": "Kanazawa Sta.",
            "title": "First bus to Kenrokuen",
            "text": "6:48 at weekends. 30 minutes on foot.",
            "photo": [
              "eki",
              2
            ]
          },
          {
            "time": "6:50",
            "area": "Kenrokuen",
            "title": "Early-morning opening (free)",
            "text": "Winter sunrise is about 6:45–7:05.",
            "photo": [
              "kenrokuen",
              0
            ]
          },
          {
            "time": "7:45",
            "area": "Castle park",
            "title": "The Sannomaru lawn in the morning",
            "text": "Open from 6:00 Nov–Feb.",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "8:40",
            "area": "Omicho",
            "title": "Breakfast at the market",
            "text": "Shops opening at 7:00 or 8:00.",
            "photo": [
              "omicho",
              0
            ]
          },
          {
            "time": "9:55",
            "area": "Kazuemachi",
            "title": "The Asano River in the morning",
            "text": "Almost nobody around.",
            "photo": [
              "kazue",
              1
            ]
          },
          {
            "time": "10:15",
            "area": "Higashi Chaya",
            "title": "While it’s still quiet",
            "text": "Shima opens at 9:30.",
            "photo": [
              "higashi",
              1
            ]
          },
          {
            "time": "14:30",
            "area": "Prefectural Library",
            "title": "A rest at the hotel, then the library",
            "text": "Coffee at HUM&Go.",
            "photo": [
              "library",
              0
            ]
          },
          {
            "time": "17:45",
            "area": "Syuraku",
            "title": "Fish where the locals eat",
            "text": "Cash only.",
            "photo": [
              "syuraku",
              2
            ]
          }
        ]
      },
      "west": {
        "kicker": "From Kanazawa Station (leave around 9:30)",
        "h1": "Earthen-walled lanes, a round glass museum, a white pavilion that seems to float.",
        "lead": "Walk the samurai lanes of Nagamachi and look at the Nomura family’s garden from the veranda. At the 21st Century Museum, circle the round glass building; then follow the Green Path to the D.T. Suzuki Museum and its still water garden. Across the Sai River: Myoryuji, the temple full of tricks known as the Ninja Temple, and the quiet Nishi Chaya district. Dinner at Uogashi Shokudo’s Central Market branch.",
        "favName": "The Water Mirror Garden",
        "favText": "D.T. Suzuki Museum: a place to sit and simply look at the water.",
        "favPhoto": [
          "suzuki",
          0
        ],
        "who": [
          "Myoryuji needs a phone booking (076-241-0888). Japanese-only tour, cash only, no children below primary-school age",
          "The 21st Century Museum’s exhibitions and the D.T. Suzuki Museum close on Mondays. The Pool underground is booked from 9:00 on the day",
          "No photos in the D.T. Suzuki Museum’s exhibition rooms",
          "Uogashi Shokudo’s Central Market branch takes cash or PayPay only; dinner from 17:00",
          "Ordinary route buses don’t take Suica (cash or a contactless credit card)"
        ],
        "day": [
          {
            "time": "9:30",
            "area": "Kanazawa Sta.",
            "title": "Bus to Korinbo",
            "text": "About 10 minutes, ¥220.",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "9:50",
            "area": "Nagamachi",
            "title": "Samurai lanes and the Nomura house",
            "text": "The house opens at 8:30.",
            "photo": [
              "nagamachi",
              0
            ]
          },
          {
            "time": "11:15",
            "area": "21st Century Museum",
            "title": "The round glass museum",
            "text": "Lunch on the Kakinokibatake lanes.",
            "photo": [
              "museum21",
              0
            ]
          },
          {
            "time": "13:40",
            "area": "D.T. Suzuki Museum",
            "title": "The Water Mirror Garden",
            "text": "Along the Green Path.",
            "photo": [
              "suzuki",
              0
            ]
          },
          {
            "time": "15:00",
            "area": "Myoryuji",
            "title": "A temple full of tricks",
            "text": "Your booked tour, about 40 minutes.",
            "photo": [
              "myoryuji",
              0
            ]
          },
          {
            "time": "15:50",
            "area": "Nishi Chaya",
            "title": "A break at Moroe-ya",
            "text": "Then the river at dusk from Saigawa-ohashi.",
            "photo": [
              "nishi",
              0
            ]
          },
          {
            "time": "17:30",
            "area": "Central market",
            "title": "Uogashi Shokudo, Central Market branch",
            "text": "You rarely have to wait here.",
            "photo": [
              "uogashi",
              3
            ]
          }
        ]
      }
    }
  }
};
