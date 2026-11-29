/* Page texts in Japanese and English.
   Toshi 個人のマップ。阿蘇（福岡から電車とバスで）。福岡（博多〜天神）のホテルを9時前に出る。
   コースは2つ（一覧の上のボタン）：day＝福岡から日帰り（最初に開く。data/routes/aso.json）、stay＝阿蘇に1泊・2日目に南阿蘇（aso-stay.json）。
   intro はどちらのコースにも共通の項目で、コースで変わる項目は introFor[コース] が app.js で上書きされる（scripts/sync_aso.py）。
   写真は [スポットの id, 写真の番号]。上色見熊野座神社・白川水源（3・4枚目）・南阿蘇鉄道・立野・阿蘇駅の夜はオーナーの写真（2025年3月）、
   ほかは Wikimedia Commons（写真の文に撮影者とライセンスを書く）。
   時刻・料金は2026年11月29日に確認（出典は data/routes/aso*.json の sources）。直すときはこのファイルを直接直してよい */
window.ASO_I18N = {
  ja: {
    htmlLang: 'ja',
    docTitle: '阿蘇：草千里・中岳と南阿蘇 Aso MAP',
    titleMain: '阿蘇',
    titleSub: 'Aso from Fukuoka by train and bus',
    howto: '使い方',
    allMaps: '← マップ一覧',
    home: 'マップ一覧',
    tabMap: '地図',
    menu: 'メニュー',
    list: '一覧',
    listHead: 'スポット一覧',
    listNote: '番号は回る順番です。上のボタンで、福岡から日帰りか、阿蘇に1泊かを選びます。最初は、時間割どおりに回れる場所が選ばれています。点線は順番を示す線で、実際の道ではありません。',
    back: '一覧',
    close: '閉じる',
    showAll: '全体を表示',
    seeDetails: '詳しく見る',
    prevPhoto: '前の写真',
    nextPhoto: '次の写真',
    suggested: 'おすすめの時間：',
    suggestedLabel: 'めやすの時間',
    gmapsOne: 'Googleマップで開く',
    gmapsMany: 'Googleマップ：',
    copy: 'このスポットのリンクをコピー',
    copied: 'コピーしました',
    spot1Howto: 'このマップの使い方を見る',
    credit: '写真・文章：Toshi（草千里・米塚・中岳・阿蘇神社・大観峰などの写真は Wikimedia Commons より。撮影者とライセンスを各写真に表示しています）<br>地図：OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors',
    photoBy: '写真：',
    loadError: '地図データを読み込めませんでした。再読み込みしてください。',
    hours: '時間',
    fee: '料金',
    train: '電車',
    bus: 'バス',
    closed: '休み・規制',
    tattoo: 'タトゥー',
    food: '食事',
    cash: '現金を用意してください',
    checked: '{d}に公式サイトや公式の時刻表で確認しました。変わることがあるので、行く前に公式サイトも見てください。',
    unchecked: '{d}の時点で、公式サイトでは確認できなかった情報です（要確認）。行く前に最新の情報を確かめてください。',
    checkedDate: '2026年11月29日',
    noticeHead: 'お知らせ',
    more: '詳しく',
    linkKinds: { official: '公式サイト', timetable: '時刻表', info: '案内' },
    nextRoute: '次のスポットへの行き方',
    locate: '現在地',
    locating: '現在地を探しています…',
    locateErr: '現在地を取得できませんでした。端末の位置情報の設定を確認してください。',
    visitOff: '行ったら印を付ける',
    visitOn: '行った！',
    progress: '{n} / {t} か所 行った',
    reset: 'リセット',
    resetAsk: 'もう一度押すと、行った印をすべて消します',
    modeAria: '回り方',
    modeAll: '全部回る',
    modePick: '選んで回る',
    pickNote: '最初は、時間割どおりに回れる場所が選ばれています。おすすめの時間は、その組み合わせのときの目安です。出発・宿・帰りの駅と、バスの窓から見る米塚は自動で入ります。',
    pickCount: '選んだ場所 {n}か所 ・ ルート全体 {t}か所（全員共通の場所を含む）',
    pickEmpty: 'まだ選んでいません。下の一覧から、行きたい場所を選んでください。',
    pickAll: 'すべて選ぶ',
    pickNone: 'すべて外す',
    pickOff: '行きたい',
    pickOn: '行く',
    autoTag: '全員共通',
    autoOff: '今回は通りません',
    seasonHead: '季節営業の可能性',
    hintHead: 'あなたのルートでは',
    swCourse: '旅の形',
    courseAria: '旅の形',
    courseDay: '福岡から日帰り\n（博多9:06発）',
    courseStay: '阿蘇に1泊\n（2日目は南阿蘇）',
    swMode: '回り方',
    intro: {
      "favLabel": "いちばんの見どころ",
      "whoHead": "先に知っておくこと",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "交通費・料金",
      "dealsMore": "公式サイトで見る",
      "dealsNote": "大人1人の金額です。2026年11月29日に、乗換案内（12月3日・5日のダイヤ）と、バス会社・南阿蘇鉄道・各施設の公式サイトで確認しました。",
      "howHead": "このマップの使い方",
      "how": [
        {
          "title": "旅の形を選ぶ",
          "text": "一覧の上のボタンで「福岡から日帰り」か「阿蘇に1泊」を選びます。1泊のほうは、2日目に南阿蘇（白川水源・上色見熊野座神社）へ行きます。時間割と番号が変わります。"
        },
        {
          "title": "行きたい場所を入れ替える",
          "text": "最初は、時間割どおりに回れる場所が選んであります。「行きたい」「行く」を押すと入れ替えられます。土日祝なら、阿蘇神社の代わりに大観峰へ。"
        },
        {
          "title": "いちばん上のお知らせを読む",
          "text": "番号をタップすると、火口の規制・冬のバス・ICカードが使えない区間・タトゥーの決まりなど、現地で困ることが先に出ます。時刻と料金は、その下にあります。"
        },
        {
          "title": "Googleマップでルート検索",
          "text": "各スポットの「Googleマップで開く」から、そのままルート検索できます。"
        }
      ],
      "cta": "地図を見る",
      "footer1": "Toshiが作った、オリジナルマップです（上色見熊野座神社・白川水源・南阿蘇鉄道の写真は Toshi が2025年3月に撮ったもの。ほかは公式サイトなどの情報と Wikimedia Commons の写真で紹介しています）。"
    },
    introFor: {
      "day": {
        "kicker": "福岡から日帰り・一年中（冬は運休の日あり）",
        "h1": "草原の向こうで、火山が煙を上げている。",
        "lead": "阿蘇のカルデラの真ん中、烏帽子岳のふもとに広がる草千里（くさせんり）。夏は緑、冬は金色の草原に池があり、その奥で中岳（なかだけ）が白い煙を上げています。行きのバスの窓には、お椀を伏せたような米塚。お昼は、2023年に楼門が元の姿に戻った阿蘇神社の門前町で、あか牛丼を。博多から片道2時間半、車なしで回る1日です。",
        "favName": "草千里ヶ浜",
        "favText": "烏帽子岳のふもとの草原と池。バス停の前の展望所から。（写真：vault006 / CC BY 3.0）",
        "favPhoto": [
          "kusasenri",
          0
        ],
        "who": [
          "博多9:06の新幹線→熊本9:57の特急あそぼーい！（全車指定席）で宮地11:32着。帰りは阿蘇17:25発で博多19:40",
          "阿蘇・宮地の駅は SUGOCA・Suica が使えない区間です。博多で紙のきっぷを。JR九州レールパスなら指定席の予約を",
          "山上・草千里へのバスは予約なし、座席の数だけ先着順。Suica などは使えず、現金かクレジットカードのタッチ決済",
          "火口は規制中（2026年9月から噴火警戒レベル2）。山上広場から約1km先の噴煙を見ます。行く日の朝に規制情報を",
          "冬（12〜3月）は、雪や凍結で山へのバスが止まる日があります。12月の日の入りは17時過ぎ",
          "門前町の店は火・水・木曜の休みが多め。タトゥー：夢の湯は公式に書かれていない（要確認）、足湯は誰でも"
        ],
        "dayHead": "阿蘇の1日",
        "day": [
          {
            "time": "9:06",
            "area": "博多",
            "title": "新幹線と特急あそぼーい！で宮地へ",
            "text": "熊本で乗り換えて、宮地11:32着。（写真：the.Firebottle / CC BY-SA 2.0）",
            "photo": [
              "hakata",
              0
            ]
          },
          {
            "time": "11:50",
            "area": "宮地",
            "title": "門前町でお昼、阿蘇神社へ",
            "text": "あか牛丼を先に食べて、楼門と湧き水の水基を。宮地13:02の電車で阿蘇へ。（写真：Totti / CC BY-SA 4.0）",
            "photo": [
              "asojinja",
              0
            ]
          },
          {
            "time": "13:25",
            "area": "阿蘇駅",
            "title": "バスで山へ。右側に米塚",
            "text": "阿蘇駅前ののりばAから。草千里まで1,000円。（写真：Raita Futo / CC BY 2.0）",
            "photo": [
              "komezuka",
              0
            ]
          },
          {
            "time": "14:00",
            "area": "山上",
            "title": "中岳の噴煙を見る",
            "text": "火口から約1kmの山上広場。14:25のバスで草千里へ。（写真：そらみみ / CC BY-SA 3.0）",
            "photo": [
              "nakadake",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "草千里",
            "title": "草原を池まで歩く",
            "text": "火山博物館に寄っても。15:45のバスで下ります。（写真：Raita Futo / CC BY 2.0）",
            "photo": [
              "kusasenri",
              1
            ]
          },
          {
            "time": "16:15",
            "area": "阿蘇駅",
            "title": "夢の湯で温まって帰る",
            "text": "駅から3分の温泉、400円。阿蘇17:25発で博多19:40着。（写真：Rsa / CC BY-SA 3.0）",
            "photo": [
              "asoeki",
              0
            ],
            "note": "最終は19:52発"
          }
        ],
        "dealsLead": "福岡からの往復の列車と、バス・入館料・お風呂の分です。阿蘇神社と草千里の草原は無料。",
        "deals": [
          {
            "name": "行き：博多→宮地",
            "price": "3,740円＋4,920円",
            "text": "乗車券＋新幹線と特急あそぼーい！の指定席（乗換案内）。",
            "url": "https://www.jrkyushu.co.jp/trains/asoboy/"
          },
          {
            "name": "帰り：阿蘇→博多",
            "price": "3,740円＋3,640円",
            "text": "17:25の九州横断特急と新幹線。普通列車と新幹線なら3,740円＋2,890円（乗換案内）。",
            "url": "https://transit.yahoo.co.jp/search/result?to=%E5%8D%9A%E5%A4%9A&y=2026&m=12&d=03&hh=17&m1=2&m2=0&type=1&ticket=normal&expkind=1&shin=1&ex=1&hb=1&lb=1&al=1&sr=1&s=0&userpass=1&ws=3&from=%E9%98%BF%E8%98%87"
          },
          {
            "name": "JR九州レールパス（北部九州）",
            "price": "3日15,000円",
            "text": "新幹線（博多〜熊本）・あそぼーい！・九州横断特急に乗れる。指定席は6回まで。バスは別。",
            "url": "https://www.jrkyushu.co.jp/english/railpass/railpass.html"
          },
          {
            "name": "山上・草千里のバス",
            "price": "1回1,000円",
            "text": "阿蘇駅前〜草千里・山上。草千里〜山上は330円。現金かタッチ決済。",
            "url": "https://www.sankobus.jp/busportal/wp-content/uploads/tariff-asotozansen-20251001.pdf"
          },
          {
            "name": "阿蘇火山博物館",
            "price": "1,300円",
            "text": "草千里のバス停の前。小学生650円、65歳以上1,100円。",
            "url": "https://asomuse.jp/guide/"
          },
          {
            "name": "夢の湯",
            "price": "400円",
            "text": "阿蘇駅から3分。小学生200円。足湯は無料。",
            "url": "https://www.city.aso.kumamoto.jp/files/uploads/2024/11/9-10.pdf"
          }
        ]
      },
      "stay": {
        "kicker": "阿蘇に1泊・一年中",
        "h1": "1日目は火山の草原、2日目は苔の参道と湧き水。",
        "lead": "杉の森の中、苔むした灯籠と鳥居が奥へ奥へと続く上色見熊野座神社。砂を巻き上げて水が湧く白川水源。阿蘇山の南側は、草千里と同じ日には回れないので、阿蘇に1泊して2日目に回ります。1日目は日帰りのコースと同じで、阿蘇神社、中岳の山上、草千里。2日目の帰りは1両の南阿蘇鉄道で山を下りて、博多には17時過ぎに着きます。",
        "favName": "上色見熊野座神社",
        "favText": "杉の森に灯籠と鳥居が続く参道。写真は2025年3月18日の朝、うっすら雪の残る日。",
        "favPhoto": [
          "kamishikimi",
          0
        ],
        "who": [
          "1日目：博多9:06→宮地11:32。阿蘇神社、山上、草千里を回って、阿蘇駅の近くに泊まります",
          "2日目は阿蘇8:05の列車で出発。駅から歩ける宿が楽です",
          "南阿蘇のバスは1日数本。2日目は立野9:00・高森10:30・休暇村14:10のバスに合わせた時間割です",
          "SUGOCA・Suica は肥後大津まで。阿蘇・立野では使えません。バスも Suica は不可（現金かタッチ決済）",
          "火口は規制中（レベル2）。冬は雪や凍結で山へのバスが止まる日があります",
          "タトゥー：夢の湯と休暇村南阿蘇は、公式に書かれていません（要確認）"
        ],
        "dayHead": "1泊2日",
        "day": [
          {
            "time": "9:06",
            "area": "博多",
            "title": "宮地へ",
            "text": "新幹線と特急あそぼーい！で、宮地11:32着。（写真：the.Firebottle / CC BY-SA 2.0）",
            "photo": [
              "hakata",
              0
            ],
            "note": "1日目"
          },
          {
            "time": "11:50",
            "area": "宮地",
            "title": "門前町でお昼、阿蘇神社へ",
            "text": "あか牛丼のあと、楼門と湧き水の水基を。（写真：Totti / CC BY-SA 4.0）",
            "photo": [
              "asojinja",
              1
            ]
          },
          {
            "time": "13:25",
            "area": "阿蘇山",
            "title": "山上と草千里",
            "text": "バスで山上へ（米塚は右側）、14:25で草千里、15:45で下ります。（写真：Raita Futo / CC BY 2.0）",
            "photo": [
              "kusasenri",
              1
            ]
          },
          {
            "time": "16:15",
            "area": "阿蘇駅",
            "title": "夢の湯と、駅の近くの宿",
            "text": "駅から3分の温泉、400円。写真は夜の阿蘇駅（2025年3月）。",
            "photo": [
              "asoeki",
              1
            ]
          },
          {
            "time": "9:32",
            "area": "南阿蘇",
            "title": "白川水源",
            "text": "阿蘇8:05の列車で立野へ、9:00のバスで。（写真：ブルーノ・プラス / CC BY 4.0）",
            "photo": [
              "shirakawa",
              0
            ],
            "note": "2日目"
          },
          {
            "time": "10:46",
            "area": "高森",
            "title": "上色見熊野座神社",
            "text": "高森駅前10:30のバスで。参道と、大岩に穴のあいた穿戸岩。",
            "photo": [
              "kamishikimi",
              1
            ]
          },
          {
            "time": "12:25",
            "area": "高森",
            "title": "休暇村南阿蘇でお昼と温泉",
            "text": "歩いて40分。阿蘇五岳を正面に見る温泉。14:10のバスで高森駅へ。写真は近くの道から見た根子岳（2025年3月）。",
            "photo": [
              "kyukamura",
              0
            ]
          },
          {
            "time": "14:34",
            "area": "高森",
            "title": "南阿蘇鉄道で帰る",
            "text": "立野15:05、熊本16:15、博多17:21着。写真は高森駅と根子岳（2025年3月）。",
            "photo": [
              "takamori",
              0
            ],
            "note": "博多17:21着"
          }
        ],
        "dealsLead": "福岡からの往復と、2日目の南阿蘇の電車・バス・お風呂の分です。1日目の山のバスなどは日帰りのコースと同じ。",
        "deals": [
          {
            "name": "行き：博多→宮地",
            "price": "3,740円＋4,920円",
            "text": "乗車券＋新幹線と特急あそぼーい！の指定席（乗換案内）。",
            "url": "https://www.jrkyushu.co.jp/trains/asoboy/"
          },
          {
            "name": "山上・草千里のバス",
            "price": "1回1,000円",
            "text": "阿蘇駅前〜草千里・山上。草千里〜山上は330円。",
            "url": "https://www.sankobus.jp/busportal/wp-content/uploads/tariff-asotozansen-20251001.pdf"
          },
          {
            "name": "2日目：阿蘇→立野、バスで白川水源",
            "price": "450円＋500円",
            "text": "JRの普通列車と、南阿蘇ゆるっとバス（立野駅〜白川水源入口）。",
            "url": "https://www.sankobus.jp/busportal/wp-content/uploads/tariff-comm_minamiaso-hakusui-20251001.pdf"
          },
          {
            "name": "南阿蘇鉄道",
            "price": "230円・550円",
            "text": "白川水源→高森230円、高森→立野550円（2026年10月からの運賃）。",
            "url": "https://www.mt-torokko.com/wp-content/uploads/2026/09/11148b4d465881abc528853a36bfab01.pdf"
          },
          {
            "name": "高森町民バス",
            "price": "1回200円",
            "text": "高森駅前〜上色見熊野座神社、休暇村南阿蘇〜高森駅前。",
            "url": "https://www.sankobus.jp/bus/comm_takamori/jikoku/"
          },
          {
            "name": "休暇村南阿蘇の日帰り温泉",
            "price": "800円",
            "text": "11:30〜15:00（受付14:30まで）。昼ごはんは11:30〜14:00。",
            "url": "https://www.qkamura.or.jp/aso/oneday/"
          },
          {
            "name": "帰り：立野→博多",
            "price": "3,300円＋2,890円",
            "text": "普通列車と新幹線（乗換案内）。",
            "url": "https://transit.yahoo.co.jp/search/result?to=%E5%8D%9A%E5%A4%9A&y=2026&m=12&d=03&hh=15&m1=0&m2=5&type=1&ticket=normal&expkind=1&shin=1&ex=1&hb=1&lb=1&al=1&sr=1&s=0&userpass=1&ws=3&from=%E7%AB%8B%E9%87%8E"
          }
        ]
      }
    }
  },
  en: {
    htmlLang: 'en',
    docTitle: 'Aso: Kusasenri, Nakadake and Minami-Aso MAP',
    titleMain: 'Aso',
    titleSub: '阿蘇（福岡から電車とバスで）',
    howto: 'How to use',
    allMaps: '← All maps',
    home: 'All maps',
    tabMap: 'Map',
    menu: 'Menu',
    list: 'Spots',
    listHead: 'All spots',
    listNote: 'Numbers show the order. Use the buttons above to choose a day trip from Fukuoka or a night in Aso. The places that fit the timetable are selected to start with. The dotted line shows the order, not the actual path.',
    back: 'List',
    close: 'Close',
    showAll: 'Show all',
    seeDetails: 'See details',
    prevPhoto: 'Previous photo',
    nextPhoto: 'Next photo',
    suggested: 'Suggested time: ',
    suggestedLabel: 'Rough time',
    gmapsOne: 'Open in Google Maps',
    gmapsMany: 'Google Maps: ',
    copy: 'Copy link to this spot',
    copied: 'Link copied',
    spot1Howto: 'How to use this map',
    credit: 'Photos &amp; text: Toshi (photos of Kusasenri, Komezuka, Nakadake, Aso Shrine, Daikanbo and others are from Wikimedia Commons; the author and license are shown on each photo)<br>Map: OpenFreeMap / © OpenMapTiles / © OpenStreetMap contributors',
    photoBy: 'Photo: ',
    loadError: 'Could not load the map data. Please reload.',
    hours: 'Hours',
    fee: 'Fee',
    train: 'Train',
    bus: 'Bus',
    closed: 'Closed / restricted',
    tattoo: 'Tattoos',
    food: 'Food',
    cash: 'Bring cash',
    checked: 'Checked on official websites and timetables on {d}. Details can change, so please check before you go.',
    unchecked: 'Could not be confirmed on an official website as of {d}. Please check the latest information before you go.',
    checkedDate: 'Nov 29, 2026',
    noticeHead: 'Note',
    more: 'Details',
    linkKinds: { official: 'Official site', timetable: 'Timetable', info: 'Info' },
    nextRoute: 'Directions to the next stop',
    locate: 'My location',
    locating: 'Finding your location…',
    locateErr: 'Could not get your location. Please check your location settings.',
    visitOff: 'Mark as visited',
    visitOn: 'Visited!',
    progress: '{n} of {t} visited',
    reset: 'Reset',
    resetAsk: 'Tap again to clear all visited marks',
    modeAria: 'How to go',
    modeAll: 'Full route',
    modePick: 'Choose stops',
    pickNote: 'The places that fit the timetable are selected to start with, and suggested times assume that set. The start, the overnight stop, the way home and Komezuka (seen from the bus) are added automatically.',
    pickCount: '{n} places chosen · {t} stops in your route (incl. the shared ones)',
    pickEmpty: 'Nothing chosen yet. Pick the places you want from the list below.',
    pickAll: 'Choose all',
    pickNone: 'Clear all',
    pickOff: 'Want to go',
    pickOn: 'Going',
    autoTag: 'Everyone',
    autoOff: 'Not on your route',
    seasonHead: 'Possibly seasonal',
    hintHead: 'On your route',
    swCourse: 'Trip',
    courseAria: 'Trip',
    courseDay: 'Day trip from Fukuoka\n(Hakata 9:06)',
    courseStay: 'One night in Aso\n(Minami-Aso on day 2)',
    swMode: 'How to go',
    intro: {
      "favLabel": "Highlight",
      "whoHead": "Know before you go",
      "from": "",
      "timeSuffix": "",
      "dealsHead": "Fares and fees",
      "dealsMore": "See official site",
      "dealsNote": "Per adult. Checked on 29 Nov 2026 with a route planner (3 and 5 December timetables) and the websites of the bus companies, the Minamiaso Railway and each facility.",
      "howHead": "How to use this map",
      "how": [
        {
          "title": "Choose the trip",
          "text": "Use the buttons above the list: “Day trip from Fukuoka” or “One night in Aso”. The overnight trip adds Minami-Aso (the Shirakawa spring and Kamishikimi shrine) on day two. The timetable and numbers change."
        },
        {
          "title": "Swap places",
          "text": "Only the places that fit the timetable are selected to start with. Tap “Want to go” or “Going” to change them. At weekends and on holidays you can swap Aso Shrine for Daikanbo."
        },
        {
          "title": "Read the note at the top",
          "text": "Tap a number and what can catch you out comes first: crater restrictions, winter buses, where IC cards do not work, tattoo rules. Times and prices follow."
        },
        {
          "title": "Route search in Google Maps",
          "text": "Use “Open in Google Maps” on each spot to search a route straight away."
        }
      ],
      "cta": "View the map",
      "footer1": "An original map made by Toshi (the photos of Kamishikimi shrine, the Shirakawa spring and the Minamiaso Railway are Toshi’s own, from March 2025; the rest is based on official websites and similar sources, with photos from Wikimedia Commons)."
    },
    introFor: {
      "day": {
        "kicker": "Day trip from Fukuoka · all year (some winter cancellations)",
        "h1": "Beyond the grassland, a volcano is smoking.",
        "lead": "In the middle of the Aso caldera, at the foot of Mt. Eboshi, lies Kusasenri: a wide grassland with a pond, green in summer and gold in winter, with Nakadake sending up white smoke beyond it. From the bus window on the way up you pass Komezuka, a hill like an upturned rice bowl. Lunch is red-beef rice bowls in the shrine town of Aso Shrine, whose great gate was restored in 2023. Two and a half hours each way from Hakata, all by train and bus.",
        "favName": "Kusasenri",
        "favText": "The grassland and pond below Mt. Eboshi, from the viewpoint by the bus stop. (Photo: vault006 / CC BY 3.0)",
        "favPhoto": [
          "kusasenri",
          0
        ],
        "who": [
          "Hakata 9:06 shinkansen → Kumamoto 9:57 Aso Boy! limited express (reserved seats only) → Miyaji 11:32. Back from Aso at 17:25, Hakata 19:40",
          "IC cards such as SUGOCA and Suica do not work at Aso or Miyaji. Buy a paper ticket at Hakata. With a JR Kyushu Rail Pass, reserve a seat",
          "The bus to the summit and Kusasenri cannot be booked: first come, up to the number of seats. No Suica: cash or a contactless credit card",
          "The crater is closed (alert level 2 since September 2026). You watch the plume from the summit plaza, about 1 km away. Check the status on the morning you go",
          "In winter (Dec–Mar) snow or ice can stop the mountain bus. In December the sun sets just after 17:00",
          "Many shops in the shrine town close on Tue, Wed or Thu. Tattoos: Yume-no-yu does not say (please check); the footbath is open to all"
        ],
        "dayHead": "A day in Aso",
        "day": [
          {
            "time": "9:06",
            "area": "Hakata",
            "title": "Shinkansen and the Aso Boy! to Miyaji",
            "text": "Change at Kumamoto; Miyaji at 11:32. (Photo: the.Firebottle / CC BY-SA 2.0)",
            "photo": [
              "hakata",
              0
            ]
          },
          {
            "time": "11:50",
            "area": "Miyaji",
            "title": "Lunch in the shrine town, then Aso Shrine",
            "text": "Red-beef rice bowl first, then the gate and the spring-water spouts. The 13:02 train to Aso. (Photo: Totti / CC BY-SA 4.0)",
            "photo": [
              "asojinja",
              0
            ]
          },
          {
            "time": "13:25",
            "area": "Aso Station",
            "title": "Bus up the mountain; Komezuka on the right",
            "text": "From stop A outside Aso Station. ¥1,000 to Kusasenri. (Photo: Raita Futo / CC BY 2.0)",
            "photo": [
              "komezuka",
              0
            ]
          },
          {
            "time": "14:00",
            "area": "Summit",
            "title": "Nakadake’s plume",
            "text": "The summit plaza, about 1 km from the crater. The 14:25 bus down to Kusasenri. (Photo: そらみみ / CC BY-SA 3.0)",
            "photo": [
              "nakadake",
              0
            ]
          },
          {
            "time": "14:30",
            "area": "Kusasenri",
            "title": "Walk out to the pond",
            "text": "Add the Volcano Museum if you like. The 15:45 bus down. (Photo: Raita Futo / CC BY 2.0)",
            "photo": [
              "kusasenri",
              1
            ]
          },
          {
            "time": "16:15",
            "area": "Aso Station",
            "title": "Warm up at Yume-no-yu, then home",
            "text": "Baths three minutes from the station, ¥400. The 17:25 from Aso reaches Hakata at 19:40. (Photo: Rsa / CC BY-SA 3.0)",
            "photo": [
              "asoeki",
              0
            ],
            "note": "Last train 19:52"
          }
        ],
        "dealsLead": "Trains to and from Fukuoka, plus buses, the museum and the bath. Aso Shrine and the Kusasenri grassland are free.",
        "deals": [
          {
            "name": "Out: Hakata → Miyaji",
            "price": "¥3,740 + ¥4,920",
            "text": "Fare + shinkansen and a reserved seat on the Aso Boy! (route planner).",
            "url": "https://www.jrkyushu.co.jp/trains/asoboy/"
          },
          {
            "name": "Back: Aso → Hakata",
            "price": "¥3,740 + ¥3,640",
            "text": "The 17:25 Kyushu Odan Tokkyu and the shinkansen. By local train and shinkansen ¥3,740 + ¥2,890 (route planner).",
            "url": "https://transit.yahoo.co.jp/search/result?to=%E5%8D%9A%E5%A4%9A&y=2026&m=12&d=03&hh=17&m1=2&m2=0&type=1&ticket=normal&expkind=1&shin=1&ex=1&hb=1&lb=1&al=1&sr=1&s=0&userpass=1&ws=3&from=%E9%98%BF%E8%98%87"
          },
          {
            "name": "JR Kyushu Rail Pass (Northern Kyushu)",
            "price": "3 days ¥15,000",
            "text": "Covers the shinkansen (Hakata–Kumamoto), the Aso Boy! and the Kyushu Odan Tokkyu. Up to six seat reservations. Buses not included.",
            "url": "https://www.jrkyushu.co.jp/english/railpass/railpass.html"
          },
          {
            "name": "Summit and Kusasenri bus",
            "price": "¥1,000 a ride",
            "text": "Aso Station to Kusasenri or the summit. Kusasenri–summit ¥330. Cash or contactless card.",
            "url": "https://www.sankobus.jp/busportal/wp-content/uploads/tariff-asotozansen-20251001.pdf"
          },
          {
            "name": "Aso Volcano Museum",
            "price": "¥1,300",
            "text": "By the Kusasenri bus stop. Primary pupils ¥650, 65+ ¥1,100.",
            "url": "https://asomuse.jp/guide/"
          },
          {
            "name": "Yume-no-yu",
            "price": "¥400",
            "text": "Three minutes from Aso Station. Primary pupils ¥200. Footbath free.",
            "url": "https://www.city.aso.kumamoto.jp/files/uploads/2024/11/9-10.pdf"
          }
        ]
      },
      "stay": {
        "kicker": "One night in Aso · all year",
        "h1": "Day one, a volcanic grassland; day two, a mossy shrine and a spring.",
        "lead": "In a cedar forest, mossy stone lanterns and torii lead on and on to Kamishikimi Kumanoimasu Shrine. At the Shirakawa spring the water wells up hard enough to stir the sand on the bottom. You cannot fit southern Aso into the same day as Kusasenri, so stay a night and go on day two. Day one is the same as the day trip: Aso Shrine, the Nakadake summit and Kusasenri. On day two a one-car train takes you down off the mountain, and you are back in Hakata soon after 17:00.",
        "favName": "Kamishikimi Kumanoimasu Shrine",
        "favText": "Lanterns and torii up through the cedar forest. Photo: the morning of 18 March 2025, with a light dusting of snow.",
        "favPhoto": [
          "kamishikimi",
          0
        ],
        "who": [
          "Day 1: Hakata 9:06 → Miyaji 11:32. Aso Shrine, the summit and Kusasenri, then stay near Aso Station",
          "Day 2 starts with the 8:05 train from Aso, so a place within walking distance of the station is easiest",
          "Buses in Minami-Aso run only a few times a day; day two is built around the 9:00 (Tateno), 10:30 (Takamori) and 14:10 (Kyukamura) buses",
          "SUGOCA and Suica only work as far as Higo-Ozu, not at Aso or Tateno. No Suica on the buses either: cash or a contactless card",
          "The crater is closed (alert level 2). In winter snow or ice can stop the mountain bus",
          "Tattoos: Yume-no-yu and Kyukamura Minami-Aso say nothing on their websites (please check)"
        ],
        "dayHead": "Two days",
        "day": [
          {
            "time": "9:06",
            "area": "Hakata",
            "title": "To Miyaji",
            "text": "Shinkansen and the Aso Boy!; Miyaji at 11:32. (Photo: the.Firebottle / CC BY-SA 2.0)",
            "photo": [
              "hakata",
              0
            ],
            "note": "Day 1"
          },
          {
            "time": "11:50",
            "area": "Miyaji",
            "title": "Lunch in the shrine town, then Aso Shrine",
            "text": "A red-beef rice bowl, then the gate and the spring-water spouts. (Photo: Totti / CC BY-SA 4.0)",
            "photo": [
              "asojinja",
              1
            ]
          },
          {
            "time": "13:25",
            "area": "Mt. Aso",
            "title": "The summit and Kusasenri",
            "text": "Bus to the summit (Komezuka on the right), the 14:25 to Kusasenri, the 15:45 down. (Photo: Raita Futo / CC BY 2.0)",
            "photo": [
              "kusasenri",
              1
            ]
          },
          {
            "time": "16:15",
            "area": "Aso Station",
            "title": "Yume-no-yu and a room near the station",
            "text": "Baths three minutes from the station, ¥400. Photo: Aso Station at night (March 2025).",
            "photo": [
              "asoeki",
              1
            ]
          },
          {
            "time": "9:32",
            "area": "Minami-Aso",
            "title": "The Shirakawa spring",
            "text": "The 8:05 train from Aso to Tateno, then the 9:00 bus. (Photo: ブルーノ・プラス / CC BY 4.0)",
            "photo": [
              "shirakawa",
              0
            ],
            "note": "Day 2"
          },
          {
            "time": "10:46",
            "area": "Takamori",
            "title": "Kamishikimi Kumanoimasu Shrine",
            "text": "The 10:30 bus from Takamori. The lantern path and Ugeto-iwa, a huge rock with a hole through it.",
            "photo": [
              "kamishikimi",
              1
            ]
          },
          {
            "time": "12:25",
            "area": "Takamori",
            "title": "Lunch and a bath at Kyukamura Minami-Aso",
            "text": "A 40-minute walk. A bath facing the five peaks; the 14:10 bus to Takamori. Photo: Mt. Nekodake from the road nearby (March 2025).",
            "photo": [
              "kyukamura",
              0
            ]
          },
          {
            "time": "14:34",
            "area": "Takamori",
            "title": "Home on the Minamiaso Railway",
            "text": "Tateno 15:05, Kumamoto 16:15, Hakata 17:21. Photo: Takamori Station and Mt. Nekodake (March 2025).",
            "photo": [
              "takamori",
              0
            ],
            "note": "Hakata 17:21"
          }
        ],
        "dealsLead": "Trains to and from Fukuoka, and day two’s trains, buses and bath in Minami-Aso. Day one’s mountain bus and so on are as in the day trip.",
        "deals": [
          {
            "name": "Out: Hakata → Miyaji",
            "price": "¥3,740 + ¥4,920",
            "text": "Fare + shinkansen and a reserved seat on the Aso Boy! (route planner).",
            "url": "https://www.jrkyushu.co.jp/trains/asoboy/"
          },
          {
            "name": "Summit and Kusasenri bus",
            "price": "¥1,000 a ride",
            "text": "Aso Station to Kusasenri or the summit. Kusasenri–summit ¥330.",
            "url": "https://www.sankobus.jp/busportal/wp-content/uploads/tariff-asotozansen-20251001.pdf"
          },
          {
            "name": "Day 2: Aso → Tateno, bus to the spring",
            "price": "¥450 + ¥500",
            "text": "JR local train, then the Minami-Aso Yurutto bus (Tateno–Shirakawa Suigen).",
            "url": "https://www.sankobus.jp/busportal/wp-content/uploads/tariff-comm_minamiaso-hakusui-20251001.pdf"
          },
          {
            "name": "Minamiaso Railway",
            "price": "¥230 / ¥550",
            "text": "Shirakawa Suigen → Takamori ¥230, Takamori → Tateno ¥550 (fares from Oct 2026).",
            "url": "https://www.mt-torokko.com/wp-content/uploads/2026/09/11148b4d465881abc528853a36bfab01.pdf"
          },
          {
            "name": "Takamori town bus",
            "price": "¥200 a ride",
            "text": "Takamori to Kamishikimi shrine; Kyukamura Minami-Aso to Takamori.",
            "url": "https://www.sankobus.jp/bus/comm_takamori/jikoku/"
          },
          {
            "name": "Kyukamura Minami-Aso day bath",
            "price": "¥800",
            "text": "11:30–15:00 (last entry 14:30). Lunch 11:30–14:00.",
            "url": "https://hotel.qkamura.or.jp/en/minami-aso/"
          },
          {
            "name": "Back: Tateno → Hakata",
            "price": "¥3,300 + ¥2,890",
            "text": "Local train and shinkansen (route planner).",
            "url": "https://transit.yahoo.co.jp/search/result?to=%E5%8D%9A%E5%A4%9A&y=2026&m=12&d=03&hh=15&m1=0&m2=5&type=1&ticket=normal&expkind=1&shin=1&ex=1&hb=1&lb=1&al=1&sr=1&s=0&userpass=1&ws=3&from=%E7%AB%8B%E9%87%8E"
          }
        ]
      }
    }
  }
};
