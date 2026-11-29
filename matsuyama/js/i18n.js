/* Page texts in Japanese and English.
   Toshi 個人のマップ。松山・道後の1日。写真はオーナーの写真（2025年9月・2026年2月）と、萬翠荘・伊佐爾波神社・石手寺・飛鳥乃湯泉と椿の湯・坊っちゃん列車は Wikimedia Commons。
   コースは2つ（一覧の上のボタン）：late＝9時ごろに出発（data/routes/matsuyama.json）、early＝朝6時の本館から（matsuyama-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/matsuyama.json の sources）。直すときはこのファイルを直接直してよい */
window.MATSUYAMA_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "松山・道後の1日 Matsuyama MAP",
    "titleMain": "松山・道後の1日",
    "titleSub": "Matsuyama & Dogo",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。路面電車の時刻は平日も土日も同じです（坊っちゃん列車は土日祝だけ）。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "写真・文章：Toshi（萬翠荘・伊佐爾波神社・石手寺・飛鳥乃湯泉と椿の湯・坊っちゃん列車の写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
    "closed": "休み",
    "cash": "現金を用意してください",
    "checked": "{d}に公式サイトや松山市の観光サイト、乗換案内で確認しました。変わることがあるので、行く前に公式サイトも見てください。",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。大街道、道後温泉駅、夜の道後は、どの組み合わせでも入ります。",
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
    "courseEarly": "朝6時の本館から",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんのおすすめ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dayHead": "1日の流れ",
      "dealsHead": "電車・お風呂・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、各施設と伊予鉄の公式サイト、乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "出発の時間を選ぶ",
          "text": "一覧の上のボタンで「9時ごろに出発」と「朝6時の本館から」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。外したい場所は「行く」を押すと外れます。月曜は萬翠荘が休みです。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、予約なし・1回60分・タトゥー・休みの日など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "favName": "夜の道後温泉本館",
      "favText": "明かりのついた本館は、正面の広場から。夕方6時には屋根の上の振鷺閣で刻太鼓が鳴ります（2025年9月）。",
      "favPhoto": [
        "honkan",
        0
      ],
      "dealsLead": "路面電車はICカードで1回230円。ロープウェイかリフトの往復と松山城の天守で1,040円、道後温泉本館は700円。3つのお湯に入るなら周湯チケット（1,440円）が得です。",
      "deals": [
        {
          "name": "伊予鉄の路面電車",
          "price": "230円",
          "text": "交通系ICカードで1回230円（現金250円）。大街道→道後温泉12分。",
          "url": "https://www.iyotetsu.co.jp/railbus/ticket/"
        },
        {
          "name": "松山城ロープウェイ・リフト",
          "price": "往復520円",
          "text": "片道270円。同じきっぷでどちらにも乗れます。",
          "url": "https://www.matsuyamajo.jp/guide/"
        },
        {
          "name": "松山城 天守",
          "price": "520円",
          "text": "小学生160円。本丸広場は無料。",
          "url": "https://www.matsuyamajo.jp/guide/"
        },
        {
          "name": "萬翠荘",
          "price": "400円",
          "text": "月曜休み（祝日は開館）。",
          "url": "https://www.bansuisou.org/"
        },
        {
          "name": "道後温泉本館 神の湯階下",
          "price": "700円",
          "text": "60分。タオルは売店で（110円）。",
          "url": "https://dogo.jp/onsen/honkan"
        },
        {
          "name": "道後温泉 周湯チケット",
          "price": "1,440円",
          "text": "本館・椿の湯・飛鳥乃湯泉に1回ずつ。買った日と次の日。",
          "url": "https://dogo.jp/onsen/honkan"
        },
        {
          "name": "坊っちゃん列車",
          "price": "1,300円",
          "text": "土日祝だけ。子ども650円。",
          "url": "https://www.iyotetsu.co.jp/botchan/"
        }
      ],
      "footer1": "Toshiが作った、オリジナルマップです（萬翠荘・伊佐爾波神社・石手寺・飛鳥乃湯泉と椿の湯・坊っちゃん列車は、公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "松山・道後の1日（9時ごろに出発）",
        "h1": "リフトで山の上の天守へ。夕方は、明治の湯屋に明かりがともる。",
        "lead": "1人乗りのリフトで木々の間を上って、江戸時代から残る松山城の天守へ。最上階からは松山の街と瀬戸内海。お昼はロープウェイ乗り場の前で宇和島鯛めし、みかんジュースを3種類飲み比べて、フランス風の洋館・萬翠荘へ。午後は路面電車で道後に移り、朱塗りの伊佐爾波神社と、国宝の門がある石手寺を歩いて、日暮れどきに道後温泉本館のお湯に。夕方6時の刻太鼓を聞いて、夜の商店街で晩ごはん。松山の街なか（JR松山駅〜大街道）か道後のホテルから、最後の路面電車（道後温泉22:00発）まで。",
        "who": [
          "道後温泉の公式サイトに、タトゥーの決まりは書かれていません（要確認）。人と湯船を分けたいなら飛鳥乃湯泉の家族風呂（要予約）",
          "本館の神の湯は1回60分。タオルは持っていくか売店で",
          "丸水は予約なし・来た順。鯛がなくなると閉店",
          "萬翠荘は月曜休み（祝日は開館）。天守は12月の第3水曜休み",
          "路面電車は交通系ICカードで230円。リフトは雨の日は止まります",
          "街なかへの最後の路面電車は道後温泉22:00発（松山市駅行きは21:50）"
        ],
        "day": [
          {
            "time": "9:00",
            "area": "大街道",
            "title": "ロープウェイ街を歩いて乗り場へ",
            "text": "道後からは路面電車で11分。土日祝は坊っちゃん列車も。",
            "photo": [
              "okaido",
              0
            ]
          },
          {
            "time": "9:10",
            "area": "松山城",
            "title": "1人乗りのリフトで山の上へ",
            "text": "約6分。雨の日はロープウェイで。",
            "photo": [
              "ropeway",
              0
            ]
          },
          {
            "time": "9:25",
            "area": "松山城",
            "title": "高い石垣の上の天守",
            "text": "最上階から松山の街と瀬戸内海。",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "11:15",
            "area": "ロープウェイ街",
            "title": "宇和島鯛めし",
            "text": "丸水。鯛の刺身を卵入りのたれで。",
            "photo": [
              "gansui",
              2
            ]
          },
          {
            "time": "12:20",
            "area": "ロープウェイ街",
            "title": "みかんジュースを飲み比べ",
            "text": "10 FACTORY。品種で甘さと香りがちがう。",
            "photo": [
              "tenfactory",
              2
            ]
          },
          {
            "time": "12:55",
            "area": "城山のふもと",
            "title": "1922年の洋館、萬翠荘",
            "text": "ステンドグラスの階段。（写真：Rekishi-JAPAN / CC0）",
            "photo": [
              "bansuiso",
              1
            ]
          },
          {
            "time": "13:35",
            "area": "大街道 → 道後",
            "title": "路面電車で道後温泉へ",
            "text": "12分、230円。",
            "photo": [
              "dogost",
              3
            ],
            "note": "道後温泉13:47"
          },
          {
            "time": "14:00",
            "area": "道後",
            "title": "石段の上の伊佐爾波神社",
            "text": "朱塗りの回廊。（写真：Zairon / CC BY 4.0）",
            "photo": [
              "isaniwa",
              0
            ]
          },
          {
            "time": "14:55",
            "area": "道後",
            "title": "石手寺",
            "text": "国宝の二王門と三重塔。（写真：Reggaeman / CC BY-SA 3.0）",
            "photo": [
              "ishiteji",
              0
            ]
          },
          {
            "time": "16:00",
            "area": "道後",
            "title": "道後温泉本館",
            "text": "上がるころに本館の明かりがつきます。",
            "photo": [
              "honkan",
              1
            ]
          },
          {
            "time": "18:00",
            "area": "道後",
            "title": "刻太鼓と晩ごはん",
            "text": "屋根の上で太鼓が6回。商店街で晩ごはん。",
            "photo": [
              "haikara",
              0
            ]
          },
          {
            "time": "19:45",
            "area": "道後",
            "title": "飛鳥乃湯泉で2回目のお湯",
            "text": "周湯チケットなら追加なし。（写真：松山市役所 / CC BY 4.0）",
            "photo": [
              "asuka",
              0
            ],
            "note": "最終 22:00"
          }
        ]
      },
      "early": {
        "kicker": "松山・道後の1日（朝6時の本館から）",
        "h1": "朝6時、太鼓の音で道後温泉本館が開く。",
        "lead": "本館の屋根の上の振鷺閣（しんろかく）で刻太鼓が6回鳴ると、明治の湯屋が開きます。朝湯のあとは、人の少ない伊佐爾波神社の石段を上って、ホテルで朝ごはん。土日祝は坊っちゃん列車で街なかへ。午前は松山城の天守、お昼は宇和島鯛めし、午後は石手寺を歩いて、飛鳥乃湯泉の大広間でひと休み。夜は明かりのついた本館と商店街へ。道後に泊まる人向けのコースです（街なかからだと、始発の路面電車は道後温泉6:38着）。",
        "who": [
          "本館は6:00に開きます。冬（12〜1月）は7時ごろまで暗い",
          "道後温泉の公式サイトに、タトゥーの決まりは書かれていません（要確認）。人と湯船を分けたいなら飛鳥乃湯泉の家族風呂（要予約）",
          "坊っちゃん列車は土日祝だけ。道後温泉発の整理券は8:30から",
          "丸水は予約なし・来た順。鯛がなくなると閉店",
          "萬翠荘は月曜休み（祝日は開館）。天守は12月の第3水曜休み",
          "街なかへの最後の路面電車は道後温泉22:00発（松山市駅行きは21:50）"
        ],
        "day": [
          {
            "time": "6:00",
            "area": "道後",
            "title": "刻太鼓で本館が開く",
            "text": "屋根の上で太鼓が6回。神の湯は60分。",
            "photo": [
              "honkan",
              0
            ]
          },
          {
            "time": "7:15",
            "area": "道後",
            "title": "朝の伊佐爾波神社",
            "text": "石段の上から道後の町。（写真：Zairon / CC BY 4.0）",
            "photo": [
              "isaniwa",
              1
            ]
          },
          {
            "time": "9:19",
            "area": "道後 → 大街道",
            "title": "坊っちゃん列車で街なかへ",
            "text": "土日祝だけ。平日は路面電車（9:14発）。（写真：Jyo81 / CC BY 3.0）",
            "photo": [
              "dogost",
              2
            ],
            "note": "大街道9:30"
          },
          {
            "time": "9:35",
            "area": "松山城",
            "title": "リフトで山の上へ",
            "text": "約6分。雨の日はロープウェイで。",
            "photo": [
              "ropeway",
              0
            ]
          },
          {
            "time": "9:50",
            "area": "松山城",
            "title": "天守から瀬戸内海",
            "text": "天守の中は急な木の階段。",
            "photo": [
              "castle",
              4
            ]
          },
          {
            "time": "11:25",
            "area": "ロープウェイ街",
            "title": "宇和島鯛めし",
            "text": "丸水。予約なし、来た順。",
            "photo": [
              "gansui",
              2
            ]
          },
          {
            "time": "12:30",
            "area": "ロープウェイ街",
            "title": "みかんジュースを飲み比べ",
            "text": "10 FACTORY。",
            "photo": [
              "tenfactory",
              2
            ]
          },
          {
            "time": "13:05",
            "area": "城山のふもと",
            "title": "萬翠荘",
            "text": "1922年のフランス風の洋館。（写真：Ippukucho / CC BY 3.0）",
            "photo": [
              "bansuiso",
              0
            ]
          },
          {
            "time": "14:20",
            "area": "道後",
            "title": "石手寺",
            "text": "国宝の二王門。（写真：Reggaeman / CC BY-SA 3.0）",
            "photo": [
              "ishiteji",
              0
            ]
          },
          {
            "time": "15:30",
            "area": "道後",
            "title": "飛鳥乃湯泉でひと休み",
            "text": "2階の大広間で浴衣とお茶。（写真：松山市役所 / CC BY 4.0）",
            "photo": [
              "asuka",
              3
            ]
          },
          {
            "time": "18:00",
            "area": "道後",
            "title": "夜の本館と刻太鼓",
            "text": "晩ごはんは商店街で。",
            "photo": [
              "haikara",
              0
            ],
            "note": "最終 22:00"
          }
        ]
      }
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Matsuyama & Dogo MAP: one day",
    "titleMain": "Matsuyama & Dogo",
    "titleSub": "松山・道後の1日",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Streetcar times are the same on weekdays and at weekends (the Botchan train runs only at weekends and on holidays). The dotted line shows the order, not the actual path.",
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
    "credit": "Photos &amp; text: Toshi (photos of Bansuiso, Isaniwa Shrine, Ishite-ji, Asuka-no-Yu and Tsubaki-no-Yu and the Botchan train are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
    "closed": "Closed",
    "cash": "Bring cash",
    "checked": "Checked on official websites, the Matsuyama city tourism site and a route planner on {d}. Details can change, so please check before you go.",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Okaido, Dogo Onsen Station and Dogo at night are always included.",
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
    "courseEarly": "Start at the\n6 a.m. bath",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Don’t miss",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dayHead": "Your day",
      "dealsHead": "Trams, baths and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 29, 2026 with the official sites of each place and Iyotetsu, and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose a start time",
          "text": "Use the buttons above the list: leave around 9, or start with the 6 a.m. bath. The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "The places that fit the timetable are selected to start with. Tap “Going” on a place to drop it. Bansuiso is closed on Mondays."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (no bookings, 60-minute baths, tattoos, closing days) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "favName": "Dogo Onsen Honkan at night",
      "favText": "See the lit-up Honkan from the square in front. At 18:00 the drum sounds from the little tower on its roof (September 2025).",
      "favPhoto": [
        "honkan",
        0
      ],
      "dealsLead": "Streetcars are ¥230 a ride by IC card. The ropeway or chairlift return plus the castle keep is ¥1,040, and the Honkan ¥700. For all three bathhouses, the three-bath ticket (¥1,440) saves money.",
      "deals": [
        {
          "name": "Iyotetsu streetcar",
          "price": "¥230",
          "text": "¥230 a ride by IC card (¥250 cash). Okaido → Dogo Onsen 12 minutes.",
          "url": "https://www.iyotetsu.co.jp/en/"
        },
        {
          "name": "Castle ropeway or chairlift",
          "price": "¥520 return",
          "text": "¥270 one way. One ticket for either.",
          "url": "https://www.matsuyamajo.jp/en/"
        },
        {
          "name": "Matsuyama Castle keep",
          "price": "¥520",
          "text": "Children ¥160. The castle grounds are free.",
          "url": "https://www.matsuyamajo.jp/en/"
        },
        {
          "name": "Bansuiso",
          "price": "¥400",
          "text": "Closed Mondays (open on holidays).",
          "url": "https://www.bansuisou.org/"
        },
        {
          "name": "Dogo Onsen Honkan (Kami-no-Yu)",
          "price": "¥700",
          "text": "60 minutes. Towel rental ¥110 at the shop.",
          "url": "https://dogo.jp/en"
        },
        {
          "name": "Dogo three-bath ticket",
          "price": "¥1,440",
          "text": "One visit each to the Honkan, Tsubaki-no-Yu and Asuka-no-Yu, on the day and the next day.",
          "url": "https://dogo.jp/en"
        },
        {
          "name": "Botchan train",
          "price": "¥1,300",
          "text": "Weekends and holidays only. Children ¥650.",
          "url": "https://www.iyotetsu.co.jp/en/"
        }
      ],
      "footer1": "An original map made by Toshi (Bansuiso, Isaniwa Shrine, Ishite-ji, Asuka-no-Yu and Tsubaki-no-Yu and the Botchan train are introduced with information from official sites and photos from Wikimedia Commons)."
    },
    "introFor": {
      "late": {
        "kicker": "A day in Matsuyama and Dogo (leave around 9)",
        "h1": "Up to the castle by chairlift; at dusk, into a Meiji-era bathhouse as its lights come on.",
        "lead": "Ride a single-seat chairlift up through the trees to Matsuyama Castle, whose keep has stood since the Edo period; from the top floor you see the city and the Seto Inland Sea. Lunch on Uwajima-style sea bream rice by the ropeway, taste three mandarin juices side by side, and look inside Bansuiso, a 1922 French-style villa. In the afternoon take the streetcar to Dogo: the vermilion Isaniwa Shrine, Ishite-ji with its National Treasure gate, then a bath at Dogo Onsen Honkan as the sun goes down. Hear the 18:00 drum and eat along the lit-up arcade. Planned from a hotel in central Matsuyama (JR Matsuyama Station to Okaido) or in Dogo, until the last streetcar (22:00 from Dogo Onsen).",
        "who": [
          "The official Dogo Onsen site says nothing about tattoos (please check). For a bath away from others, book a family bath at Asuka-no-Yu",
          "Kami-no-Yu at the Honkan is 60 minutes per visit. Bring a towel or rent one",
          "Gansui takes no bookings and closes when the sea bream runs out",
          "Bansuiso is closed on Mondays (open on holidays); the castle keep on the third Wednesday of December",
          "Streetcars are ¥230 by IC card. The chairlift stops in rain",
          "The last streetcar back to town leaves Dogo Onsen at 22:00 (21:50 for Matsuyama-shi Station)"
        ],
        "day": [
          {
            "time": "9:00",
            "area": "Okaido",
            "title": "Walk up Ropeway-gai to the ropeway",
            "text": "11 minutes by streetcar from Dogo; the Botchan train at weekends.",
            "photo": [
              "okaido",
              0
            ]
          },
          {
            "time": "9:10",
            "area": "Castle",
            "title": "Up the hill on a single chairlift",
            "text": "About 6 minutes. Take the ropeway if it rains.",
            "photo": [
              "ropeway",
              0
            ]
          },
          {
            "time": "9:25",
            "area": "Castle",
            "title": "The keep on its high stone walls",
            "text": "The city and the Inland Sea from the top floor.",
            "photo": [
              "castle",
              0
            ]
          },
          {
            "time": "11:15",
            "area": "Ropeway-gai",
            "title": "Uwajima tai-meshi",
            "text": "Gansui: sea bream sashimi in an egg sauce over rice.",
            "photo": [
              "gansui",
              2
            ]
          },
          {
            "time": "12:20",
            "area": "Ropeway-gai",
            "title": "Mandarin juice tasting",
            "text": "10 FACTORY: each variety tastes different.",
            "photo": [
              "tenfactory",
              2
            ]
          },
          {
            "time": "12:55",
            "area": "Below the castle",
            "title": "Bansuiso, a 1922 villa",
            "text": "The stained-glass staircase. (Photo: Rekishi-JAPAN / CC0)",
            "photo": [
              "bansuiso",
              1
            ]
          },
          {
            "time": "13:35",
            "area": "Okaido → Dogo",
            "title": "Streetcar to Dogo Onsen",
            "text": "12 minutes, ¥230.",
            "photo": [
              "dogost",
              3
            ],
            "note": "Dogo 13:47"
          },
          {
            "time": "14:00",
            "area": "Dogo",
            "title": "Isaniwa Shrine at the top of the steps",
            "text": "A vermilion cloister. (Photo: Zairon / CC BY 4.0)",
            "photo": [
              "isaniwa",
              0
            ]
          },
          {
            "time": "14:55",
            "area": "Dogo",
            "title": "Ishite-ji",
            "text": "The National Treasure gate and the pagoda. (Photo: Reggaeman / CC BY-SA 3.0)",
            "photo": [
              "ishiteji",
              0
            ]
          },
          {
            "time": "16:00",
            "area": "Dogo",
            "title": "Dogo Onsen Honkan",
            "text": "The lights come on as you finish your bath.",
            "photo": [
              "honkan",
              1
            ]
          },
          {
            "time": "18:00",
            "area": "Dogo",
            "title": "The evening drum and dinner",
            "text": "Six beats from the roof, then dinner in the arcade.",
            "photo": [
              "haikara",
              0
            ]
          },
          {
            "time": "19:45",
            "area": "Dogo",
            "title": "A second bath at Asuka-no-Yu",
            "text": "Included in the three-bath ticket. (Photo: Matsuyama City / CC BY 4.0)",
            "photo": [
              "asuka",
              0
            ],
            "note": "Last tram 22:00"
          }
        ]
      },
      "early": {
        "kicker": "A day in Matsuyama and Dogo (start at the 6 a.m. bath)",
        "h1": "At 6 a.m. a drum sounds, and Dogo Onsen Honkan opens its doors.",
        "lead": "When the drum in the little tower on the Honkan’s roof is beaten six times, the Meiji-era bathhouse opens. After an early soak, climb the quiet steps of Isaniwa Shrine and go back for breakfast. At weekends ride the Botchan train into town. Castle keep in the morning, sea bream rice for lunch, Ishite-ji in the afternoon and a rest in the big upstairs room at Asuka-no-Yu, then the lit-up Honkan and the arcade at night. Best if you are staying in Dogo (from town, the first streetcar reaches Dogo Onsen at 6:38).",
        "who": [
          "The Honkan opens at 6:00. In winter (Dec–Jan) it is dark until about 7",
          "The official Dogo Onsen site says nothing about tattoos (please check). For a bath away from others, book a family bath at Asuka-no-Yu",
          "The Botchan train runs only at weekends and on holidays; numbered tickets at Dogo Onsen from 8:30",
          "Gansui takes no bookings and closes when the sea bream runs out",
          "Bansuiso is closed on Mondays (open on holidays); the castle keep on the third Wednesday of December",
          "The last streetcar back to town leaves Dogo Onsen at 22:00 (21:50 for Matsuyama-shi Station)"
        ],
        "day": [
          {
            "time": "6:00",
            "area": "Dogo",
            "title": "The drum opens the Honkan",
            "text": "Six beats from the roof. 60 minutes at Kami-no-Yu.",
            "photo": [
              "honkan",
              0
            ]
          },
          {
            "time": "7:15",
            "area": "Dogo",
            "title": "Isaniwa Shrine in the morning",
            "text": "Dogo from the top of the steps. (Photo: Zairon / CC BY 4.0)",
            "photo": [
              "isaniwa",
              1
            ]
          },
          {
            "time": "9:19",
            "area": "Dogo → Okaido",
            "title": "The Botchan train into town",
            "text": "Weekends and holidays only; on weekdays the 9:14 streetcar. (Photo: Jyo81 / CC BY 3.0)",
            "photo": [
              "dogost",
              2
            ],
            "note": "Okaido 9:30"
          },
          {
            "time": "9:35",
            "area": "Castle",
            "title": "Up the hill by chairlift",
            "text": "About 6 minutes. Take the ropeway if it rains.",
            "photo": [
              "ropeway",
              0
            ]
          },
          {
            "time": "9:50",
            "area": "Castle",
            "title": "The Inland Sea from the keep",
            "text": "Steep wooden stairs inside.",
            "photo": [
              "castle",
              4
            ]
          },
          {
            "time": "11:25",
            "area": "Ropeway-gai",
            "title": "Uwajima tai-meshi",
            "text": "Gansui. No bookings, first come first served.",
            "photo": [
              "gansui",
              2
            ]
          },
          {
            "time": "12:30",
            "area": "Ropeway-gai",
            "title": "Mandarin juice tasting",
            "text": "10 FACTORY.",
            "photo": [
              "tenfactory",
              2
            ]
          },
          {
            "time": "13:05",
            "area": "Below the castle",
            "title": "Bansuiso",
            "text": "A French-style villa from 1922. (Photo: Ippukucho / CC BY 3.0)",
            "photo": [
              "bansuiso",
              0
            ]
          },
          {
            "time": "14:20",
            "area": "Dogo",
            "title": "Ishite-ji",
            "text": "The National Treasure gate. (Photo: Reggaeman / CC BY-SA 3.0)",
            "photo": [
              "ishiteji",
              0
            ]
          },
          {
            "time": "15:30",
            "area": "Dogo",
            "title": "A rest at Asuka-no-Yu",
            "text": "Yukata and tea in the big upstairs room. (Photo: Matsuyama City / CC BY 4.0)",
            "photo": [
              "asuka",
              3
            ]
          },
          {
            "time": "18:00",
            "area": "Dogo",
            "title": "The Honkan at night, and the drum",
            "text": "Dinner in the arcade.",
            "photo": [
              "haikara",
              0
            ],
            "note": "Last tram 22:00"
          }
        ]
      }
    }
  }
};
