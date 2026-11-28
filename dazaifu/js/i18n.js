/* Page texts in Japanese and English.
   Toshi 個人のマップ。太宰府と柳川（福岡から日帰り）。写真は Wikimedia Commons（撮影者とライセンスを写真に表示）と、天神の夜だけ Toshi の写真。
   太宰府・柳川はオーナーの写真がないので、文章は中立に書いている（行った・食べたとは書かない）。
   コースは2つ（一覧の上のボタン）：late＝9〜10時に出る・柳川が先（data/routes/dazaifu.json）、early＝6時台に出る・太宰府が先（dazaifu-early.json）。
   intro はどのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる。写真は [スポットの id, 写真の番号]。
   時刻・料金は2026年11月29日に確認（出典は data/routes/dazaifu.json の sources）。直すときはこのファイルを直接直してよい */
window.DAZAIFU_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "太宰府と柳川 福岡から日帰り Dazaifu & Yanagawa MAP",
    "titleMain": "太宰府と柳川",
    "titleSub": "Dazaifu & Yanagawa, a day trip from Fukuoka",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。電車の時刻は平日も土曜も同じです。点線は順番を示す線で、実際の道ではありません。",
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
    "credit": "文章：Toshi／写真：Wikimedia Commons（撮影者とライセンスを各写真に表示しています）。天神の夜の写真だけ Toshi<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "写真：",
    "loadError": "地図データを読み込めませんでした。再読み込みしてください。",
    "hours": "時間",
    "fee": "料金",
    "train": "電車",
    "bus": "バス",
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
    "pickNote": "最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。天神の駅と晩ごはんはいつも入ります。太宰府駅と参道・柳川駅は、その町の場所を選ぶと入ります。",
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
    "swCourse": "出発時間",
    "courseAria": "出発時間",
    "courseLate": "9〜10時に出る\n柳川が先",
    "courseEarly": "6時台に出る\n太宰府が先",
    "swMode": "回り方",
    "intro": {
      "favLabel": "いちばんの見どころ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "電車・舟・入場料",
      "dealsMore": "公式サイト・乗換案内で見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、西鉄・各施設の公式サイトと乗換案内（12月3日・5日のダイヤ）で確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "出発の時間を選ぶ",
          "text": "一覧の上のボタンで「9〜10時に出る（柳川が先）」と「6時台に出る（太宰府が先）」を選べます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。「行きたい」「行く」を押すと入れ替えられます。博物館の休みの月曜などは、外すと一言が出ます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの日・最終の受付・年末年始など、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "footer1": "Toshiが作った、オリジナルマップです（公式サイトなどの情報と、Wikimedia Commons の写真で紹介しています）。"
    },
    "introFor": {
      "late": {
        "kicker": "福岡から日帰り（9〜10時に出る）",
        "h1": "柳の掘割を舟でくだって、うなぎのせいろ蒸し。夕方は、人の減ってくる天満宮へ。",
        "lead": "柳川（やながわ）は、町じゅうを掘割（ほりわり）がめぐる水の町。太宰府（だざいふ）は、学問の神様をまつる天満宮の町です。朝のうちに柳川で舟に乗り、沖端でうなぎのお昼、御花の庭。午後は太宰府へ移って、閉館前の九州国立博物館と、団体の人が少なくなってくる夕方の天満宮へ。西鉄の観光きっぷ1枚で回れて、18時すぎには天神に戻れます。",
        "favName": "どんこ舟の川下り",
        "favText": "船頭さんの竿1本で、柳と石垣の水路を約60分。12〜2月は舟にこたつが入ります。（写真：Rick888chen / CC BY-SA 4.0）",
        "favPhoto": [
          "kawakudari",
          0
        ],
        "who": [
          "電車と川下りは、西鉄の「太宰府・柳川観光きっぷ」1枚で（デジタル3,620円）。ブラウザ版はメールアドレスで登録でき、外国の人も買えます",
          "川下りの受付は15:00まで。舟は30分ごと、約60分",
          "九州国立博物館は月曜休み（祝日なら翌日）。入館は16:30まで",
          "うなぎのせいろ蒸しは3,500〜4,800円。土日の昼は待つことがあります",
          "2月中旬の約10日間（水落ち）は、舟が御花まで行きません",
          "正月三が日の太宰府はとても混みます"
        ],
        "dayHead": "1日の流れ",
        "dealsLead": "電車と川下りは観光きっぷ（3,620円）で。そのほかは、うなぎ3,500円から、御花1,200円、博物館700円です。",
        "deals": [
          {
            "name": "西鉄「太宰府・柳川観光きっぷ」",
            "price": "3,620円",
            "text": "デジタル券（紙は3,730円）。天神→太宰府→柳川→天神の電車と川下りがセット、2日間有効。どちらの順でも使えます。",
            "url": "https://www.ensen24.jp/kippu/1"
          },
          {
            "name": "柳川の川下り（松月乗船場）",
            "price": "2,200円",
            "text": "きっぷなしで乗るとき。約60分、受付は15:00まで。",
            "url": "https://www.yanagawakk.co.jp/index.html"
          },
          {
            "name": "うなぎのせいろ蒸し",
            "price": "3,500円〜",
            "text": "六騎3,500円、元祖本吉屋4,800円。",
            "url": "https://www.yanagawakk.co.jp/rokkyu.html"
          },
          {
            "name": "御花（松濤園・大広間・史料館）",
            "price": "1,200円",
            "text": "10:00〜16:00。",
            "url": "https://ohana.co.jp/about/visit/"
          },
          {
            "name": "九州国立博物館（文化交流展）",
            "price": "700円",
            "text": "月曜休み。天満宮の宝物殿・菅公歴史館との共通券1,000円。",
            "url": "https://www.kyuhaku.jp/visit/visit_top.html"
          },
          {
            "name": "北原白秋生家・記念館",
            "price": "1,000円",
            "text": "9:00〜17:00。きっぷのクーポンで50円引き。",
            "url": "https://www.hakushu.or.jp/"
          }
        ],
        "day": [
          {
            "time": "9:30",
            "area": "天神",
            "title": "特急で柳川へ",
            "text": "乗り換えなし、10:19着。（写真：Asturio Cantabrio / CC BY-SA 4.0）",
            "photo": [
              "yanagawa",
              0
            ],
            "note": "柳川10:19"
          },
          {
            "time": "10:40",
            "area": "柳川",
            "title": "どんこ舟で川下り",
            "text": "松月乗船場から御花の近くまで約60分。（写真：Asturio Cantabrio / CC BY-SA 4.0）",
            "photo": [
              "kawakudari",
              1
            ]
          },
          {
            "time": "11:45",
            "area": "沖端",
            "title": "うなぎのせいろ蒸し",
            "text": "舟を降りたら、混む前に。（写真：Sakaori / CC BY 3.0）",
            "photo": [
              "unagi",
              0
            ]
          },
          {
            "time": "12:45",
            "area": "沖端",
            "title": "御花の松濤園",
            "text": "大広間から池と松の庭を眺める。（写真：そらみみ / CC BY-SA 4.0）",
            "photo": [
              "ohana",
              0
            ]
          },
          {
            "time": "14:35",
            "area": "柳川",
            "title": "電車で太宰府へ",
            "text": "14:00のシャトルバスで駅へ。太宰府15:26着。（写真：そらみみ / CC BY-SA 4.0）",
            "photo": [
              "sando",
              0
            ],
            "note": "太宰府15:26"
          },
          {
            "time": "15:45",
            "area": "太宰府",
            "title": "九州国立博物館",
            "text": "入館は16:30まで。（写真：Hajime NAKANO / CC BY 2.0）",
            "photo": [
              "kyuhaku",
              0
            ]
          },
          {
            "time": "16:50",
            "area": "太宰府",
            "title": "夕方の天満宮",
            "text": "太鼓橋を渡って御本殿へ。閉門は18:30（12〜3月）。（写真：STA3816 / CC BY-SA 3.0）",
            "photo": [
              "tenmangu",
              1
            ]
          },
          {
            "time": "18:01",
            "area": "太宰府",
            "title": "天神へ戻って晩ごはん",
            "text": "天ぷら定食か屋台で。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "天神18:38"
          }
        ]
      },
      "early": {
        "kicker": "福岡から日帰り（6時台に出る）",
        "h1": "開門したばかりの天満宮を、人の少ないうちに。焼きたての梅ヶ枝餅のあと、柳川で舟とうなぎ。",
        "lead": "昼は団体の人で込み合う太宰府天満宮の参道も、朝7時ごろはまだ人の少ない時間です。6:30の特急で太宰府へ行き、開門したばかりの境内を歩いてから、参道のスターバックスで朝ごはん、9時に焼きたての梅ヶ枝餅。開館に合わせて九州国立博物館に入り、昼前の電車で柳川へ。どんこ舟で掘割をくだり、うなぎのせいろ蒸しのお昼、御花と北原白秋の生家を回って、17時半に天神へ戻ります。",
        "favName": "朝の太宰府天満宮",
        "favText": "12〜3月の開門は6:30、春分の日からは6:00。朝早くは、昼よりずっと人の少ない時間です。（写真：Rick888chen / CC BY-SA 4.0）",
        "favPhoto": [
          "tenmangu",
          0
        ],
        "who": [
          "12〜3月の開門は6:30。参道の店は8〜9時に開きます（スターバックス8:00、かさの家9:00）",
          "電車と川下りは、西鉄の「太宰府・柳川観光きっぷ」1枚で（デジタル3,620円）",
          "九州国立博物館は月曜休み（祝日なら翌日）。その日は1本早い電車で柳川へ",
          "川下りの受付は15:00まで。舟は30分ごと、約60分",
          "うなぎの店は、平日は14:00〜14:30が最後の注文",
          "正月三が日の太宰府はとても混みます"
        ],
        "dayHead": "1日の流れ",
        "dealsLead": "電車と川下りは観光きっぷ（3,620円）で。そのほかは、博物館700円、うなぎ3,500円から、御花1,200円、白秋生家1,000円です。",
        "deals": [
          {
            "name": "西鉄「太宰府・柳川観光きっぷ」",
            "price": "3,620円",
            "text": "デジタル券（紙は3,730円）。天神→太宰府→柳川→天神の電車と川下りがセット、2日間有効。どちらの順でも使えます。",
            "url": "https://www.ensen24.jp/kippu/1"
          },
          {
            "name": "柳川の川下り（松月乗船場）",
            "price": "2,200円",
            "text": "きっぷなしで乗るとき。約60分、受付は15:00まで。",
            "url": "https://www.yanagawakk.co.jp/index.html"
          },
          {
            "name": "うなぎのせいろ蒸し",
            "price": "3,500円〜",
            "text": "六騎3,500円、元祖本吉屋4,800円。",
            "url": "https://www.yanagawakk.co.jp/rokkyu.html"
          },
          {
            "name": "御花（松濤園・大広間・史料館）",
            "price": "1,200円",
            "text": "10:00〜16:00。",
            "url": "https://ohana.co.jp/about/visit/"
          },
          {
            "name": "九州国立博物館（文化交流展）",
            "price": "700円",
            "text": "月曜休み。天満宮の宝物殿・菅公歴史館との共通券1,000円。",
            "url": "https://www.kyuhaku.jp/visit/visit_top.html"
          },
          {
            "name": "北原白秋生家・記念館",
            "price": "1,000円",
            "text": "9:00〜17:00。きっぷのクーポンで50円引き。",
            "url": "https://www.hakushu.or.jp/"
          }
        ],
        "day": [
          {
            "time": "6:30",
            "area": "天神",
            "title": "特急で太宰府へ",
            "text": "二日市で乗り換え、6:56着。（写真：そらみみ / CC BY-SA 4.0）",
            "photo": [
              "sando",
              0
            ],
            "note": "太宰府6:56"
          },
          {
            "time": "7:00",
            "area": "太宰府",
            "title": "開門したての天満宮",
            "text": "人の少ない太鼓橋と御本殿。（写真：Rick888chen / CC BY-SA 4.0）",
            "photo": [
              "tenmangu",
              0
            ]
          },
          {
            "time": "8:00",
            "area": "参道",
            "title": "朝ごはんと梅ヶ枝餅",
            "text": "8時にスターバックス、9時にかさの家。（写真：Immanuelle / CC BY 4.0）",
            "photo": [
              "sando",
              1
            ]
          },
          {
            "time": "9:30",
            "area": "太宰府",
            "title": "開館の九州国立博物館",
            "text": "虹のトンネルで上がって、4階の平常展へ。（写真：Hajime NAKANO / CC BY 2.0）",
            "photo": [
              "kyuhaku",
              0
            ]
          },
          {
            "time": "10:53",
            "area": "太宰府",
            "title": "電車で柳川へ",
            "text": "二日市で特急に乗り換え、11:49着。（写真：Asturio Cantabrio / CC BY-SA 4.0）",
            "photo": [
              "yanagawa",
              0
            ],
            "note": "柳川11:49"
          },
          {
            "time": "12:10",
            "area": "柳川",
            "title": "どんこ舟で川下り",
            "text": "松月乗船場から約60分。（写真：Rick888chen / CC BY-SA 4.0）",
            "photo": [
              "kawakudari",
              0
            ]
          },
          {
            "time": "13:15",
            "area": "沖端",
            "title": "うなぎのせいろ蒸し",
            "text": "舟を降りてすぐの店で。（写真：Sakaori / CC BY 3.0）",
            "photo": [
              "unagi",
              0
            ]
          },
          {
            "time": "14:15",
            "area": "沖端",
            "title": "御花と白秋生家",
            "text": "松濤園を眺めて、詩人の生家へ。（写真：そらみみ / CC BY-SA 4.0）",
            "photo": [
              "ohana",
              0
            ]
          },
          {
            "time": "16:35",
            "area": "柳川",
            "title": "特急で天神へ",
            "text": "16:00のシャトルバスで駅へ。天神17:25着。",
            "photo": [
              "kaeri",
              0
            ],
            "note": "天神17:25"
          }
        ]
      }
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "Dazaifu & Yanagawa MAP: a day trip from Fukuoka",
    "titleMain": "Dazaifu & Yanagawa",
    "titleSub": "太宰府と柳川 福岡から日帰り",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "Numbers show the order. Train times are the same on weekdays and Saturdays. The dotted line shows the order, not the actual path.",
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
    "credit": "Text: Toshi / Photos: Wikimedia Commons (the author and license are shown on each photo); the Tenjin evening photos are by Toshi<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors",
    "photoBy": "Photo: ",
    "loadError": "Could not load the map data. Please reload.",
    "hours": "Hours",
    "fee": "Fee",
    "train": "Train",
    "bus": "Bus",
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
    "pickNote": "The places that fit the timetable are selected to start with, and suggested times assume that set. Tenjin Station and dinner are always included; Dazaifu Station and the approach, and Yanagawa Station, come in when you pick a place in that town.",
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
    "courseLate": "Leave 9–10 am\nYanagawa first",
    "courseEarly": "Leave 6–7 am\nDazaifu first",
    "swMode": "How to go",
    "intro": {
      "favLabel": "Highlight",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "Trains, boat and admission",
      "dealsMore": "See official site or route planner",
      "dealsNote": "Per adult. Checked on Nov 29, 2026 with Nishitetsu, the official sites and a route planner (3 and 5 December timetables).",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose your start time",
          "text": "Use the buttons above the list: leave 9–10 am (Yanagawa first) or leave 6–7 am (Dazaifu first). The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "Only the places that fit the timetable are selected to start with. Tap “Want to go” or “Going” to change them. If you drop the museum, say on a Monday, a note tells you how the day shifts."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that could stop you at the door (closing days, last check-in, New Year) come first, with times and fees below."
        },
        {
          "title": "Get directions",
          "text": "Use “Open in Google Maps” at each spot for directions."
        }
      ],
      "cta": "Open the map",
      "footer1": "An original map by Toshi, put together from official websites and other sources, with photos from Wikimedia Commons."
    },
    "introFor": {
      "late": {
        "kicker": "A day trip from Fukuoka (leave 9–10 am)",
        "h1": "Down the willow-lined canals by boat, then steamed eel. In the late afternoon, the shrine as the crowds thin.",
        "lead": "Yanagawa is a town of water, laced with canals called horiwari; Dazaifu is the town of the great shrine to the god of learning. Ride a boat through Yanagawa in the morning, have eel for lunch in Okinohata and see the Ohana garden. In the afternoon, move to Dazaifu for the Kyushu National Museum before it closes and the shrine as the tour groups thin out. One Nishitetsu sightseeing ticket covers the trains and the boat, and you are back in Tenjin soon after 18:00.",
        "favName": "The donko boat ride",
        "favText": "About an hour between willows and stone banks, pushed by a boatman with a single pole. From December to February the boats carry a kotatsu. (Photo: Rick888chen / CC BY-SA 4.0)",
        "favPhoto": [
          "kawakudari",
          0
        ],
        "who": [
          "One Nishitetsu Dazaifu & Yanagawa Sightseeing Ticket covers the trains and the boat (digital ¥3,620). The browser version lets visitors from any country register with an email address",
          "Boat check-in closes at 15:00. Boats every 30 minutes, about an hour",
          "The Kyushu National Museum closes on Mondays (the next day after a holiday). Last entry 16:30",
          "Steamed eel costs ¥3,500–4,800. Expect a wait at weekend lunchtimes",
          "For about ten days in mid-February the boats don’t reach Ohana",
          "Dazaifu is extremely busy over the first three days of January"
        ],
        "dayHead": "The day",
        "dealsLead": "The sightseeing ticket (¥3,620) covers the trains and the boat. Otherwise: eel from ¥3,500, Ohana ¥1,200, the museum ¥700.",
        "deals": [
          {
            "name": "Nishitetsu Dazaifu & Yanagawa Sightseeing Ticket",
            "price": "¥3,620",
            "text": "Digital ticket (paper ¥3,730). Trains Tenjin → Dazaifu → Yanagawa → Tenjin plus the canal boat, valid for 2 days, in either order.",
            "url": "https://www.ensen24.jp/kippu/1"
          },
          {
            "name": "Yanagawa canal boat (Shogetsu)",
            "price": "¥2,200",
            "text": "Without the ticket. About 60 minutes; check-in until 15:00.",
            "url": "https://www.yanagawakk.co.jp/index.html"
          },
          {
            "name": "Steamed eel, seiro-mushi",
            "price": "from ¥3,500",
            "text": "Rokkyu ¥3,500, Ganso Motoyoshiya ¥4,800.",
            "url": "https://www.yanagawakk.co.jp/rokkyu.html"
          },
          {
            "name": "Ohana (garden, great hall, museum)",
            "price": "¥1,200",
            "text": "10:00–16:00.",
            "url": "https://ohana.co.jp/about/visit/"
          },
          {
            "name": "Kyushu National Museum (collection galleries)",
            "price": "¥700",
            "text": "Closed Mondays. ¥1,000 combined ticket with the shrine’s Treasure Hall and history hall.",
            "url": "https://www.kyuhaku.jp/visit/visit_top.html"
          },
          {
            "name": "Kitahara Hakushu birthplace",
            "price": "¥1,000",
            "text": "9:00–17:00; ¥50 off with the ticket coupon.",
            "url": "https://www.hakushu.or.jp/"
          }
        ],
        "day": [
          {
            "time": "9:30",
            "area": "Tenjin",
            "title": "Limited express to Yanagawa",
            "text": "No change; arrive 10:19. (Photo: Asturio Cantabrio / CC BY-SA 4.0)",
            "photo": [
              "yanagawa",
              0
            ],
            "note": "Yanagawa 10:19"
          },
          {
            "time": "10:40",
            "area": "Yanagawa",
            "title": "Down the canals by donko boat",
            "text": "About an hour from the Shogetsu landing to near Ohana. (Photo: Asturio Cantabrio / CC BY-SA 4.0)",
            "photo": [
              "kawakudari",
              1
            ]
          },
          {
            "time": "11:45",
            "area": "Okinohata",
            "title": "Steamed eel",
            "text": "Straight off the boat, before the queues. (Photo: Sakaori / CC BY 3.0)",
            "photo": [
              "unagi",
              0
            ]
          },
          {
            "time": "12:45",
            "area": "Okinohata",
            "title": "Ohana’s Shotoen garden",
            "text": "The pond and pines seen from the great hall. (Photo: そらみみ / CC BY-SA 4.0)",
            "photo": [
              "ohana",
              0
            ]
          },
          {
            "time": "14:35",
            "area": "Yanagawa",
            "title": "Train to Dazaifu",
            "text": "The 14:00 shuttle to the station; Dazaifu 15:26. (Photo: そらみみ / CC BY-SA 4.0)",
            "photo": [
              "sando",
              0
            ],
            "note": "Dazaifu 15:26"
          },
          {
            "time": "15:45",
            "area": "Dazaifu",
            "title": "Kyushu National Museum",
            "text": "Last entry 16:30. (Photo: Hajime NAKANO / CC BY 2.0)",
            "photo": [
              "kyuhaku",
              0
            ]
          },
          {
            "time": "16:50",
            "area": "Dazaifu",
            "title": "The shrine towards evening",
            "text": "Over the arched bridges to the main hall. Gates close 18:30 (Dec–Mar). (Photo: STA3816 / CC BY-SA 3.0)",
            "photo": [
              "tenmangu",
              1
            ]
          },
          {
            "time": "18:01",
            "area": "Dazaifu",
            "title": "Back to Tenjin for dinner",
            "text": "Tempura or the yatai stalls.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Tenjin 18:38"
          }
        ]
      },
      "early": {
        "kicker": "A day trip from Fukuoka (leave 6–7 am)",
        "h1": "Dazaifu Tenmangu just after the gates open, before the crowds. Fresh rice cakes, then a boat and eel in Yanagawa.",
        "lead": "The approach to Dazaifu Tenmangu fills with tour groups by midday, but around 7 am there are still few people about. Take the 6:30 limited express to Dazaifu, walk the grounds just after the gates open, have breakfast at the Starbucks on the approach and fresh umegae-mochi at 9:00. Go into the Kyushu National Museum as it opens, then a late-morning train to Yanagawa: a donko boat down the canals, steamed eel for lunch, Ohana and the poet Kitahara Hakushu’s house, and back in Tenjin by 17:30.",
        "favName": "Dazaifu Tenmangu in the morning",
        "favText": "From December to March the gates open at 6:30 (6:00 from the spring equinox). Early in the morning there are far fewer people than at midday. (Photo: Rick888chen / CC BY-SA 4.0)",
        "favPhoto": [
          "tenmangu",
          0
        ],
        "who": [
          "From December to March the gates open at 6:30. Shops on the approach open at 8–9 am (Starbucks 8:00, Kasanoya 9:00)",
          "One Nishitetsu Dazaifu & Yanagawa Sightseeing Ticket covers the trains and the boat (digital ¥3,620)",
          "The Kyushu National Museum closes on Mondays (the next day after a holiday); on those days take an earlier train to Yanagawa",
          "Boat check-in closes at 15:00. Boats every 30 minutes, about an hour",
          "On weekdays the eel restaurants take last orders at 14:00–14:30",
          "Dazaifu is extremely busy over the first three days of January"
        ],
        "dayHead": "The day",
        "dealsLead": "The sightseeing ticket (¥3,620) covers the trains and the boat. Otherwise: the museum ¥700, eel from ¥3,500, Ohana ¥1,200, the Hakushu house ¥1,000.",
        "deals": [
          {
            "name": "Nishitetsu Dazaifu & Yanagawa Sightseeing Ticket",
            "price": "¥3,620",
            "text": "Digital ticket (paper ¥3,730). Trains Tenjin → Dazaifu → Yanagawa → Tenjin plus the canal boat, valid for 2 days, in either order.",
            "url": "https://www.ensen24.jp/kippu/1"
          },
          {
            "name": "Yanagawa canal boat (Shogetsu)",
            "price": "¥2,200",
            "text": "Without the ticket. About 60 minutes; check-in until 15:00.",
            "url": "https://www.yanagawakk.co.jp/index.html"
          },
          {
            "name": "Steamed eel, seiro-mushi",
            "price": "from ¥3,500",
            "text": "Rokkyu ¥3,500, Ganso Motoyoshiya ¥4,800.",
            "url": "https://www.yanagawakk.co.jp/rokkyu.html"
          },
          {
            "name": "Ohana (garden, great hall, museum)",
            "price": "¥1,200",
            "text": "10:00–16:00.",
            "url": "https://ohana.co.jp/about/visit/"
          },
          {
            "name": "Kyushu National Museum (collection galleries)",
            "price": "¥700",
            "text": "Closed Mondays. ¥1,000 combined ticket with the shrine’s Treasure Hall and history hall.",
            "url": "https://www.kyuhaku.jp/visit/visit_top.html"
          },
          {
            "name": "Kitahara Hakushu birthplace",
            "price": "¥1,000",
            "text": "9:00–17:00; ¥50 off with the ticket coupon.",
            "url": "https://www.hakushu.or.jp/"
          }
        ],
        "day": [
          {
            "time": "6:30",
            "area": "Tenjin",
            "title": "Limited express to Dazaifu",
            "text": "Change at Futsukaichi; arrive 6:56. (Photo: そらみみ / CC BY-SA 4.0)",
            "photo": [
              "sando",
              0
            ],
            "note": "Dazaifu 6:56"
          },
          {
            "time": "7:00",
            "area": "Dazaifu",
            "title": "The shrine as it opens",
            "text": "The arched bridges and main hall with few people about. (Photo: Rick888chen / CC BY-SA 4.0)",
            "photo": [
              "tenmangu",
              0
            ]
          },
          {
            "time": "8:00",
            "area": "Approach",
            "title": "Breakfast and umegae-mochi",
            "text": "Starbucks at 8:00, Kasanoya at 9:00. (Photo: Immanuelle / CC BY 4.0)",
            "photo": [
              "sando",
              1
            ]
          },
          {
            "time": "9:30",
            "area": "Dazaifu",
            "title": "The museum at opening",
            "text": "Up the Rainbow Tunnel to the fourth-floor galleries. (Photo: Hajime NAKANO / CC BY 2.0)",
            "photo": [
              "kyuhaku",
              0
            ]
          },
          {
            "time": "10:53",
            "area": "Dazaifu",
            "title": "Train to Yanagawa",
            "text": "Change to the limited express at Futsukaichi; arrive 11:49. (Photo: Asturio Cantabrio / CC BY-SA 4.0)",
            "photo": [
              "yanagawa",
              0
            ],
            "note": "Yanagawa 11:49"
          },
          {
            "time": "12:10",
            "area": "Yanagawa",
            "title": "Down the canals by donko boat",
            "text": "About an hour from the Shogetsu landing. (Photo: Rick888chen / CC BY-SA 4.0)",
            "photo": [
              "kawakudari",
              0
            ]
          },
          {
            "time": "13:15",
            "area": "Okinohata",
            "title": "Steamed eel",
            "text": "At a restaurant near the boat landing. (Photo: Sakaori / CC BY 3.0)",
            "photo": [
              "unagi",
              0
            ]
          },
          {
            "time": "14:15",
            "area": "Okinohata",
            "title": "Ohana and the poet’s house",
            "text": "The Shotoen garden, then Kitahara Hakushu’s birthplace. (Photo: そらみみ / CC BY-SA 4.0)",
            "photo": [
              "ohana",
              0
            ]
          },
          {
            "time": "16:35",
            "area": "Yanagawa",
            "title": "Limited express to Tenjin",
            "text": "The 16:00 shuttle to the station; Tenjin 17:25.",
            "photo": [
              "kaeri",
              0
            ],
            "note": "Tenjin 17:25"
          }
        ]
      }
    }
  }
};
