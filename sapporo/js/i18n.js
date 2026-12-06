/* Page texts in Japanese and English.
   Toshi 個人のマップ。札幌の街なかで1日（起点は札幌駅〜大通〜すすきののホテル）。
   コースは2つ（一覧の上のボタン）：late＝9〜10時発・9:15に出る（data/routes/sapporo.json）、early＝朝いちばん・7:00発（sapporo-early.json）。
   2026-11-29 に札幌市内を4つのマップに分けた（ほかは sapporo-maruyama・sapporo-moerenuma・sapporo-kaitaku）。
   紹介ページの写真は [スポットの id, 写真の番号]。写真は Wikimedia Commons と、2026-12-05 からオーナーの写真（<id>-<番号>.jpg。並びは scripts/build_sapporo_data.py の OWN）。行った・食べたと書かない。
   時刻・料金は2026年11月29日に確認（出典は data/routes/sapporo*.json の sources）。
   このファイルは直接直してよい。直したら scripts/sync_sapporo.py の bump を上げてから sync を実行する */
window.SAPPORO_I18N = {
  "ja": {
    "htmlLang": "ja",
    "docTitle": "札幌の街なかで1日 時計台・赤れんが庁舎・大通公園・場外市場 Central Sapporo MAP",
    "titleMain": "札幌の街なか",
    "titleSub": "Central Sapporo",
    "howto": "使い方",
    "allMaps": "← マップ一覧",
    "home": "マップ一覧",
    "tabMap": "地図",
    "menu": "メニュー",
    "list": "一覧",
    "listHead": "スポット一覧",
    "listNote": "番号は回る順番です。上のボタンでコースを選べます。最初は、時間割どおりに回れる場所が選ばれています。点線は順番を示す線で、実際の道ではありません。",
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
    "swCourse": "コース",
    "courseAria": "コース",
    "courseLate": "9〜10時発",
    "courseEarly": "朝いちばん\n7:00発",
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
          "title": "コースを選ぶ",
          "text": "一覧の上のボタンで「9〜10時発」と「朝いちばん」を選べます。9〜10時発は9:15にホテルを出て、時計台の10:30の巻き上げ実演に合わせる1日。朝いちばんは7:00に出て、朝6時から開く場外市場で朝ごはんにしてから北海道大学を歩く1日です。"
        },
        {
          "title": "行き先を入れ替える",
          "text": "最初は、時間割どおりに回れる場所だけが選んであります。「行きたい」「行く」を押すと入れ替えられ、そのときの回り方がひとことで出ます。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、休みの日・冬の歩道・ICカードなど、入口で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。ラーメン横丁は最後の番号（すすきの）の中にあります。藻岩山の夜景、ビール博物館、開拓の村は、札幌のほかのマップにあります。"
        }
      ]
    },
    "introFor": {
      "late": {
        "kicker": "札幌の街なかで1日（9〜10時発：9:15にホテルを出る）",
        "h1": "雪の中の赤れんがと、手で巻かれる明治の時計。夕暮れはテレビ塔から、光りはじめる大通公園を見下ろす。",
        "lead": "1888年の赤れんが庁舎、1日1回だけ手で巻かれる時計台の時計、西へまっすぐ1.5km続く大通公園。お昼は地下鉄で場外市場へ行き、隣の中央卸売市場から仕入れる市場の食堂で海鮮丼か定食。街へ戻って屋根のかかった狸小路を抜け、中島公園の白と群青の洋館・豊平館へ。日が暮れるころにテレビ塔の展望台に上がって、街に明かりが点いていくのを見たら、夜はすすきので味噌ラーメンかジンギスカン。札幌駅・大通・すすきののホテルを9:15に出て、ほとんど歩きで回れる1日です。",
        "favName": "テレビ塔から見る日の入り",
        "favText": "地上90mの展望台から、西へ伸びる大通公園の向こうに日が沈み、街の明かりが点いていきます。12月の日の入りは16時ごろ。11月20日〜12月25日は、下りると公園のイルミネーションです。",
        "favPhoto": [
          "odori",
          5
        ],
        "who": [
          "赤れんが庁舎は8:45〜21:00（入館300円）。11月15日と12月29日〜1月3日は休館です",
          "時計台は8:45〜17:10（350円）、1月1日〜3日休館。10:30に時計の巻き上げ実演。中は暖房が効ききれないので、上着は着たまま",
          "札幌市資料館（無料）は月曜休館。豊平館（350円）は毎月第2火曜日が休館（2026年12月は8日）",
          "場外市場の食堂は14〜15時ごろから閉まりはじめます。メニューはほとんど日本語だけで、現金だけの店もあります",
          "テレビ塔の展望台は9:00〜22:00（1,200円）。2027年1月1日は終日休業",
          "地下鉄・市電・市内のバスは Suica・Kitaca などのICカードで乗れます。この日はほとんど歩きで、地下鉄は2〜3回",
          "12月から3月は歩道が凍ります。溝のある冬靴か滑り止めを。札幌駅から大通・すすきのは地下街でつながっています",
          "11月20日〜12月25日は大通公園のホワイトイルミネーションとミュンヘン・クリスマス市。さっぽろ雪まつりは2027年2月4日〜11日",
          "時刻は12月の日の入り（16時ごろ）に合わせてあります。1月は20分ほど、2月は1時間ほど、テレビ塔を遅らせてください"
        ],
        "dayHead": "1日の流れ（9〜10時発。平日・土日祝とも。12月の時刻）",
        "day": [
          {
            "time": "9:15",
            "area": "札幌駅・大通",
            "title": "ホテルを出て、歩いて赤れんが庁舎へ",
            "text": "札幌駅からも大通からも歩いて10分ほど。寒い日は地下街を通って行けます。",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "9:30",
            "area": "赤れんが庁舎",
            "title": "1888年の赤れんがと、前庭の池",
            "text": "5年あまりの改修を終えて2025年7月に再開館。八角塔に登る観覧もあります。",
            "photo": [
              "akarenga",
              0
            ]
          },
          {
            "time": "10:25",
            "area": "札幌市時計台",
            "title": "10:30の、時計の巻き上げ実演",
            "text": "重りで動く塔時計を手で巻き上げるのは、1日1回だけ。",
            "photo": [
              "tokeidai",
              0
            ]
          },
          {
            "time": "11:00",
            "area": "大通公園・札幌市資料館",
            "title": "大通公園を西の端まで歩く",
            "text": "20分ほどで、1926年の控訴院の建物へ（無料）。刑事法廷が残っています。",
            "photo": [
              "shiryokan",
              0
            ]
          },
          {
            "time": "12:25",
            "area": "場外市場",
            "title": "市場の食堂で海鮮丼か定食",
            "text": "西11丁目から地下鉄で7分。隣の中央卸売市場から仕入れる店が約60軒。",
            "photo": [
              "jogai",
              0
            ]
          },
          {
            "time": "13:55",
            "area": "狸小路",
            "title": "約900mのアーケードを東へ",
            "text": "雪の日でもぬれずに歩ける、明治からの商店街。",
            "photo": [
              "tanukikoji",
              0
            ]
          },
          {
            "time": "14:50",
            "area": "中島公園・豊平館",
            "title": "白と群青の、1880年のホテル",
            "text": "開拓使が建てた洋風ホテル。2階の広間とシャンデリア。",
            "photo": [
              "nakajima",
              0
            ]
          },
          {
            "time": "15:50",
            "area": "さっぽろテレビ塔",
            "title": "日の入りと、点いていく街の明かり",
            "text": "12月は16時ごろが日の入り。下りたらイルミネーションへ。",
            "photo": [
              "odori",
              3
            ]
          },
          {
            "time": "17:45",
            "area": "すすきの",
            "title": "味噌ラーメンか、ジンギスカン",
            "text": "ラーメン横丁には17軒ほど。札幌駅までは地下鉄で4分、終電は0時すぎです。",
            "photo": [
              "susukino",
              0
            ]
          }
        ],
        "dealsLead": "地下鉄・市電・バスはICカードで乗れます。入場料は大人1人の金額です。",
        "deals": [
          {
            "name": "北海道庁旧本庁舎（赤れんが庁舎）",
            "price": "300円",
            "text": "8:45〜21:00（最終入館20:30）。大学生・高校生200円、中学生以下無料。八角塔観覧は別に1,200円。",
            "url": "https://www.hokkaido-redbrick.jp/"
          },
          {
            "name": "札幌市時計台",
            "price": "350円",
            "text": "8:45〜17:10（入館17:00まで）。大学生150円、小中学生・高校生は無料。10:30に巻き上げ実演。",
            "url": "https://sapporoshi-tokeidai.jp/inspect/guide.php"
          },
          {
            "name": "札幌市資料館",
            "price": "無料",
            "text": "9:00〜19:00、月曜休館（祝日のときは翌平日）。",
            "url": "https://www.s-shiryokan.jp/aboutus/"
          },
          {
            "name": "豊平館（中島公園）",
            "price": "350円",
            "text": "9:00〜17:00（入館16:30まで）。高校生・大学生150円、中学生以下無料。毎月第2火曜日休館。",
            "url": "https://www.s-hoheikan.jp/"
          },
          {
            "name": "さっぽろテレビ塔 展望台",
            "price": "1,200円",
            "text": "9:00〜22:00（展望最終入場21:50）。小中学生600円、幼児無料。2027年1月1日は終日休業。",
            "url": "https://www.tv-tower.co.jp/pricetime.html"
          },
          {
            "name": "地下鉄の1日乗車券",
            "price": "830円／520円",
            "text": "平日は「地下鉄専用1日乗車券」830円、土日祝と12月29日〜1月3日は「ドニチカキップ」520円（現金のみ）。市電とバスには使えません。",
            "url": "https://www.city.sapporo.jp/st/josyaken/doni-chika/donichika.html"
          }
        ]
      },
      "early": {
        "kicker": "札幌の街なかで1日（朝いちばん：7:00にホテルを出る）",
        "h1": "朝6時から開く市場で海鮮丼。雪の北大を歩いて、街の真ん中へ。",
        "lead": "札幌の朝は市場から始まります。7:00にホテルを出て、地下鉄で二十四軒へ。場外市場の食堂で海鮮丼を食べたら、人のいない北海道大学の構内をポプラ並木まで歩いて、10:00に開く総合博物館（無料）へ。昼前に街の真ん中へ戻って、赤れんが庁舎と時計台。お昼は狸小路のラーメンかスープカレー。午後は中島公園の豊平館、日の入りにテレビ塔の展望台、夜はすすきの。",
        "favName": "北海道大学のポプラ並木",
        "favText": "札幌駅のすぐ北。朝の構内は人が少なく、冬は雪に縁取られた並木道が奥まで続きます。総合博物館は入館無料（10:00〜17:00、月曜休館）。",
        "favPhoto": [
          "hokudai",
          0
        ],
        "who": [
          "場外市場は6:00〜15:00（大型店は17:00まで）。公式サイトがなく、時間は札幌市の観光サイトの情報です。店によって違い、現金だけの店もあります",
          "北海道大学総合博物館は10:00〜17:00、月曜休館（入館無料）。構内そのものはいつでも歩けます",
          "赤れんが庁舎は8:45〜21:00（300円）、時計台は8:45〜17:10（350円）。時計台の巻き上げ実演は10:30の1回だけなので、このコースでは見られません",
          "豊平館（350円）は毎月第2火曜日休館（2026年12月は8日）。テレビ塔の展望台は9:00〜22:00（1,200円）",
          "このコースで地下鉄に乗るのは3〜4回。3回以上なら1日乗車券（平日830円／土日祝520円）が得です",
          "12月から3月は歩道が凍ります。朝いちばんは除雪前のこともあるので、溝のある冬靴か滑り止めを",
          "日の入りは12月が16時ごろ、2月11日で17:00（国立天文台）。外を歩く市場と北大を午前に入れてあります"
        ],
        "dayHead": "1日の流れ（朝いちばん。平日・土日祝とも。12月の時刻）",
        "day": [
          {
            "time": "7:00",
            "area": "札幌駅・大通",
            "title": "地下鉄東西線で二十四軒へ",
            "text": "大通7:13発→二十四軒7:22着（250円）。地下街を通って駅へ。",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "7:30",
            "area": "場外市場",
            "title": "朝6時から開く市場で海鮮丼",
            "text": "約60店。7:30なら席を選べます。",
            "photo": [
              "jogai",
              0
            ]
          },
          {
            "time": "9:20",
            "area": "北海道大学",
            "title": "雪のキャンパスとポプラ並木",
            "text": "総合博物館は10:00開館、入館無料。",
            "photo": [
              "hokudai",
              0
            ]
          },
          {
            "time": "11:10",
            "area": "赤れんが庁舎",
            "title": "1888年の赤れんが",
            "text": "2025年7月に再開館。入館300円。",
            "photo": [
              "akarenga",
              0
            ]
          },
          {
            "time": "12:05",
            "area": "札幌市時計台",
            "title": "明治の演武場と塔時計",
            "text": "2階の広間で椅子に座って見られます。",
            "photo": [
              "tokeidai",
              1
            ]
          },
          {
            "time": "12:50",
            "area": "狸小路",
            "title": "ラーメンかスープカレーのお昼",
            "text": "朝が海鮮なので、お昼は別のものを。",
            "photo": [
              "tanukikoji",
              0
            ]
          },
          {
            "time": "14:35",
            "area": "中島公園・豊平館",
            "title": "白と群青の、1880年のホテル",
            "text": "地下鉄ですすきのから1駅。",
            "photo": [
              "nakajima",
              0
            ]
          },
          {
            "time": "15:45",
            "area": "さっぽろテレビ塔",
            "title": "日の入りと、点いていく街の明かり",
            "text": "下りたら大通公園のイルミネーションへ。",
            "photo": [
              "odori",
              3
            ]
          },
          {
            "time": "17:45",
            "area": "すすきの",
            "title": "味噌ラーメンか、ジンギスカン",
            "text": "札幌駅までは地下鉄で4分、終電は0時すぎです。",
            "photo": [
              "susukino",
              0
            ]
          }
        ],
        "dealsLead": "地下鉄・市電・バスはICカードで乗れます。入場料は大人1人の金額です。",
        "deals": [
          {
            "name": "北海道大学総合博物館",
            "price": "無料",
            "text": "10:00〜17:00、月曜休館（祝日は開館し翌平日が休館）。",
            "url": "https://www.museum.hokudai.ac.jp/"
          },
          {
            "name": "北海道庁旧本庁舎（赤れんが庁舎）",
            "price": "300円",
            "text": "8:45〜21:00（最終入館20:30）。大学生・高校生200円、中学生以下無料。",
            "url": "https://www.hokkaido-redbrick.jp/"
          },
          {
            "name": "札幌市時計台",
            "price": "350円",
            "text": "8:45〜17:10（入館17:00まで）。大学生150円、小中学生・高校生は無料。",
            "url": "https://sapporoshi-tokeidai.jp/inspect/guide.php"
          },
          {
            "name": "豊平館（中島公園）",
            "price": "350円",
            "text": "9:00〜17:00（入館16:30まで）。毎月第2火曜日休館。",
            "url": "https://www.s-hoheikan.jp/"
          },
          {
            "name": "さっぽろテレビ塔 展望台",
            "price": "1,200円",
            "text": "9:00〜22:00（展望最終入場21:50）。小中学生600円。",
            "url": "https://www.tv-tower.co.jp/pricetime.html"
          },
          {
            "name": "地下鉄の1日乗車券",
            "price": "830円／520円",
            "text": "平日830円、土日祝と12月29日〜1月3日は「ドニチカキップ」520円（現金のみ）。市電とバスには使えません。",
            "url": "https://www.city.sapporo.jp/st/josyaken/doni-chika/donichika.html"
          }
        ]
      }
    }
  },
  "en": {
    "htmlLang": "en",
    "docTitle": "A day in central Sapporo — the Clock Tower, the Red Brick Office, Odori Park and the Curb Market",
    "titleMain": "Central Sapporo",
    "titleSub": "札幌の街なか",
    "howto": "How to use",
    "allMaps": "← All maps",
    "home": "All maps",
    "tabMap": "Map",
    "menu": "Menu",
    "list": "Spots",
    "listHead": "All spots",
    "listNote": "The numbers are the order you walk them. Pick a course with the buttons above. To start with, the places that fit the timetable are already chosen. The dotted line shows the order, not the actual streets.",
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
    "swCourse": "Course",
    "courseAria": "Course",
    "courseLate": "Leave 9–10",
    "courseEarly": "Early start\nleave 7:00",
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
          "title": "Pick a course",
          "text": "Use the buttons above the list to choose “Leave 9–10” or “Early start”. The first leaves your hotel at 9:15 in time for the Clock Tower’s 10:30 winding; the early course leaves at 7:00 for breakfast at a market that opens at 06:00, then a walk round Hokkaido University."
        },
        {
          "title": "Swap places in and out",
          "text": "Only the places that fit the timetable are chosen at first. Tap “Want to go” / “Going” to swap them, and a line appears telling you how the day then works."
        },
        {
          "title": "Read the notes at the top",
          "text": "Tap a number and the things that trip people up at the door come first: closing days, icy pavements, IC cards. Times and prices are below them."
        },
        {
          "title": "Search the route in Google Maps",
          "text": "“Open in Google Maps” on each spot takes you straight to directions. The ramen alley is inside the last stop, Susukino. The Mt. Moiwa night view, the Beer Museum and the Historical Village are on Sapporo’s other maps."
        }
      ]
    },
    "introFor": {
      "late": {
        "kicker": "A day in central Sapporo (leave your hotel at 9:15)",
        "h1": "Red brick in the snow and a Meiji clock wound by hand. At dusk, look down from the TV Tower as Odori Park lights up.",
        "lead": "The 1888 Red Brick Office, the Clock Tower whose clock is wound by hand once a day, and Odori Park running dead straight for 1.5 km to the west. Take the subway out to the Curb Market for a seafood bowl or set meal at a market diner stocked from the wholesale market next door, then back in town walk the roofed Tanukikoji arcade and on to Hoheikan, a white-and-ultramarine Western hotel of 1880 in Nakajima Park. As the sun goes down, ride up the TV Tower to watch the city’s lights come on, then finish with miso ramen or grilled lamb in Susukino. Leave your hotel by the station, Odori or Susukino at 9:15 and almost all of it is on foot.",
        "favName": "Sunset from the TV Tower",
        "favText": "From the 90 m observatory the sun sets beyond the long line of Odori Park and the city lights come on one by one. In December the sun sets around 16:00; from 20 November to 25 December the park below is lit up for the illumination.",
        "favPhoto": [
          "odori",
          5
        ],
        "who": [
          "The Red Brick Office is open 8:45–21:00 (¥300); closed on 15 November and 29 December – 3 January",
          "The Clock Tower is open 8:45–17:10 (¥350), closed 1–3 January; the clock is wound at 10:30. The heating cannot keep up in winter, so keep your coat on",
          "The Sapporo City Archive Museum (free) closes on Mondays; Hoheikan (¥350) closes on the second Tuesday of each month (8 December in 2026)",
          "The Curb Market diners start closing around 14:00–15:00. Menus are almost all in Japanese, and some take cash only",
          "The TV Tower observatory is open 9:00–22:00 (¥1,200); closed all day on 1 January 2027",
          "The subway, tram and city buses take Suica, Kitaca and other IC cards. Today is mostly on foot, with two or three subway rides",
          "From December to March the pavements turn to ice: wear winter boots with a deep tread or clip-on grips. An underground walkway links Sapporo Station, Odori and Susukino",
          "From 20 November to 25 December: the Sapporo White Illumination and the Munich Christmas Market in Odori Park. The Snow Festival runs 4–11 February 2027",
          "The times follow December’s sunset (around 16:00). In January go up the TV Tower about 20 minutes later, in February about an hour later"
        ],
        "dayHead": "The day, hour by hour (leave 9–10; the same every day of the week; December times)",
        "day": [
          {
            "time": "9:15",
            "area": "Sapporo Station / Odori",
            "title": "Walk to the Red Brick Office",
            "text": "About ten minutes from Sapporo Station or Odori, or underground on a cold day.",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "9:30",
            "area": "Red Brick Office",
            "title": "1888 red brick and the garden pond",
            "text": "Reopened in July 2025 after more than five years of restoration; you can also go up the octagonal tower.",
            "photo": [
              "akarenga",
              0
            ]
          },
          {
            "time": "10:25",
            "area": "Sapporo Clock Tower",
            "title": "The 10:30 winding of the clock",
            "text": "The weight-driven tower clock is wound by hand once a day.",
            "photo": [
              "tokeidai",
              0
            ]
          },
          {
            "time": "11:00",
            "area": "Odori Park & City Archive Museum",
            "title": "Walk Odori Park to its far west end",
            "text": "Twenty minutes to the 1926 Court of Appeals building (free), with its old criminal courtroom.",
            "photo": [
              "shiryokan",
              0
            ]
          },
          {
            "time": "12:25",
            "area": "Curb Market",
            "title": "A seafood bowl or set meal at a market diner",
            "text": "Seven minutes by subway from Nishi 11-chome; some sixty stalls stocked from the wholesale market next door.",
            "photo": [
              "jogai",
              0
            ]
          },
          {
            "time": "13:55",
            "area": "Tanukikoji",
            "title": "East along 900 m of arcade",
            "text": "A shopping street since 1873, roofed so you stay dry in the snow.",
            "photo": [
              "tanukikoji",
              0
            ]
          },
          {
            "time": "14:50",
            "area": "Nakajima Park & Hoheikan",
            "title": "A white-and-ultramarine hotel of 1880",
            "text": "Built by the Hokkaido Development Commission; the upstairs hall and its chandeliers.",
            "photo": [
              "nakajima",
              0
            ]
          },
          {
            "time": "15:50",
            "area": "Sapporo TV Tower",
            "title": "Sunset, and the city lights coming on",
            "text": "In December the sun sets around 16:00. Then down to the illumination.",
            "photo": [
              "odori",
              3
            ]
          },
          {
            "time": "17:45",
            "area": "Susukino",
            "title": "Miso ramen or grilled lamb",
            "text": "About seventeen shops in the ramen alley. Sapporo Station is 4 minutes by subway, with trains until after midnight.",
            "photo": [
              "susukino",
              0
            ]
          }
        ],
        "dealsLead": "The subway, tram and buses take IC cards. Admission prices are for one adult.",
        "deals": [
          {
            "name": "Red Brick Office",
            "price": "¥300",
            "text": "8:45–21:00 (last entry 20:30). University and high school students ¥200, younger free. The octagonal tower tour is ¥1,200 extra.",
            "url": "https://www.hokkaido-redbrick.jp/"
          },
          {
            "name": "Sapporo Clock Tower",
            "price": "¥350",
            "text": "8:45–17:10 (last entry 17:00). University students ¥150, school students free. Wound at 10:30.",
            "url": "https://sapporoshi-tokeidai.jp/inspect/guide.php"
          },
          {
            "name": "Sapporo City Archive Museum",
            "price": "Free",
            "text": "9:00–19:00, closed Mondays (the next weekday if Monday is a holiday).",
            "url": "https://www.s-shiryokan.jp/aboutus/"
          },
          {
            "name": "Hoheikan (Nakajima Park)",
            "price": "¥350",
            "text": "9:00–17:00 (last entry 16:30). High school and university students ¥150, younger free. Closed on the 2nd Tuesday of each month.",
            "url": "https://www.s-hoheikan.jp/"
          },
          {
            "name": "Sapporo TV Tower observatory",
            "price": "¥1,200",
            "text": "9:00–22:00 (last entry 21:50). School students ¥600, pre-school free. Closed all day on 1 January 2027.",
            "url": "https://www.tv-tower.co.jp/pricetime.html"
          },
          {
            "name": "Subway day passes",
            "price": "¥830 / ¥520",
            "text": "Weekdays: Subway 1-Day Card ¥830. Weekends, holidays and 29 Dec – 3 Jan: Donichika Kippu ¥520 (cash only). Not valid on trams or buses.",
            "url": "https://www.city.sapporo.jp/st/s107/77494.html"
          }
        ]
      },
      "early": {
        "kicker": "A day in central Sapporo (early start: leave your hotel at 7:00)",
        "h1": "A seafood bowl at a market open from 06:00, a snowy campus, then the centre of town.",
        "lead": "Sapporo’s morning begins at the market. Leave at 7:00, ride the subway to Nijuyonken and have a seafood rice bowl at the Curb Market. Then walk the empty campus of Hokkaido University out to the poplar avenue and go into its free museum when it opens at 10:00. Back in the centre before noon for the Red Brick Office and the Clock Tower; lunch is ramen or soup curry in the Tanukikoji arcade. In the afternoon, Hoheikan in Nakajima Park, the TV Tower at sunset, and Susukino at night.",
        "favName": "The poplar avenue at Hokkaido University",
        "favText": "Just north of Sapporo Station. The campus is almost empty in the morning, and in winter the avenue runs away between banks of snow. The university museum is free (10:00–17:00, closed Mondays).",
        "favPhoto": [
          "hokudai",
          0
        ],
        "who": [
          "The Curb Market is open 6:00–15:00 (larger shops to 17:00). It has no official website, so the hours come from the city’s tourism site; individual shops differ and some take cash only",
          "The Hokkaido University Museum is open 10:00–17:00 and closed on Mondays (free). The campus itself is open at any hour",
          "The Red Brick Office is open 8:45–21:00 (¥300) and the Clock Tower 8:45–17:10 (¥350). The clock is wound only once a day, at 10:30, which this course misses",
          "Hoheikan (¥350) closes on the second Tuesday of each month (8 December in 2026). The TV Tower observatory is open 9:00–22:00 (¥1,200)",
          "You ride the subway three or four times on this course; from three rides a day pass is cheaper (¥830 on weekdays, ¥520 at weekends)",
          "From December to March the pavements turn to ice, and first thing in the morning they may not be cleared yet. Wear winter boots with a deep tread, or clip-on grips",
          "Sunset is around 16:00 in December and 17:00 by 11 February (National Astronomical Observatory), so the outdoor parts — the market and the campus — come in the morning"
        ],
        "dayHead": "The day, hour by hour (early start; the same every day of the week; December times)",
        "day": [
          {
            "time": "7:00",
            "area": "Sapporo Station / Odori",
            "title": "The Tozai line to Nijuyonken",
            "text": "Odori 7:13 → Nijuyonken 7:22 (¥250), underground all the way to the platform.",
            "photo": [
              "eki",
              0
            ]
          },
          {
            "time": "7:30",
            "area": "Curb Market",
            "title": "A seafood bowl at a market open from 06:00",
            "text": "About sixty shops; at 07:30 you can pick your table.",
            "photo": [
              "jogai",
              0
            ]
          },
          {
            "time": "9:20",
            "area": "Hokkaido University",
            "title": "A snowy campus and the poplar avenue",
            "text": "The museum opens at 10:00 and is free.",
            "photo": [
              "hokudai",
              0
            ]
          },
          {
            "time": "11:10",
            "area": "Red Brick Office",
            "title": "Red brick from 1888",
            "text": "Reopened in July 2025; ¥300.",
            "photo": [
              "akarenga",
              0
            ]
          },
          {
            "time": "12:05",
            "area": "Sapporo Clock Tower",
            "title": "A Meiji drill hall and its tower clock",
            "text": "Sit in the upstairs hall.",
            "photo": [
              "tokeidai",
              1
            ]
          },
          {
            "time": "12:50",
            "area": "Tanukikoji",
            "title": "Ramen or soup curry for lunch",
            "text": "Seafood was breakfast, so something different.",
            "photo": [
              "tanukikoji",
              0
            ]
          },
          {
            "time": "14:35",
            "area": "Nakajima Park & Hoheikan",
            "title": "A white-and-ultramarine hotel of 1880",
            "text": "One subway stop from Susukino.",
            "photo": [
              "nakajima",
              0
            ]
          },
          {
            "time": "15:45",
            "area": "Sapporo TV Tower",
            "title": "Sunset, and the city lights coming on",
            "text": "Then down to the Odori Park illumination.",
            "photo": [
              "odori",
              3
            ]
          },
          {
            "time": "17:45",
            "area": "Susukino",
            "title": "Miso ramen or grilled lamb",
            "text": "Sapporo Station is 4 minutes by subway, with trains until after midnight.",
            "photo": [
              "susukino",
              0
            ]
          }
        ],
        "dealsLead": "The subway, tram and buses take IC cards. Admission prices are for one adult.",
        "deals": [
          {
            "name": "Hokkaido University Museum",
            "price": "Free",
            "text": "10:00–17:00, closed Mondays (open on holidays, closed the next weekday).",
            "url": "https://www.museum.hokudai.ac.jp/"
          },
          {
            "name": "Red Brick Office",
            "price": "¥300",
            "text": "8:45–21:00 (last entry 20:30). University and high school students ¥200, younger free.",
            "url": "https://www.hokkaido-redbrick.jp/"
          },
          {
            "name": "Sapporo Clock Tower",
            "price": "¥350",
            "text": "8:45–17:10 (last entry 17:00). University students ¥150, school students free.",
            "url": "https://sapporoshi-tokeidai.jp/inspect/guide.php"
          },
          {
            "name": "Hoheikan (Nakajima Park)",
            "price": "¥350",
            "text": "9:00–17:00 (last entry 16:30). Closed on the 2nd Tuesday of each month.",
            "url": "https://www.s-hoheikan.jp/"
          },
          {
            "name": "Sapporo TV Tower observatory",
            "price": "¥1,200",
            "text": "9:00–22:00 (last entry 21:50). School students ¥600.",
            "url": "https://www.tv-tower.co.jp/pricetime.html"
          },
          {
            "name": "Subway day passes",
            "price": "¥830 / ¥520",
            "text": "Weekdays ¥830; weekends, holidays and 29 Dec – 3 Jan the Donichika Kippu, ¥520 (cash only). Not valid on trams or buses.",
            "url": "https://www.city.sapporo.jp/st/s107/77494.html"
          }
        ]
      }
    }
  }
};
