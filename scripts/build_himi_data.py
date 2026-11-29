#!/usr/bin/env python3
"""氷見（金沢から日帰り）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_himi_data.py   （そのあと python3 scripts/sync_himi.py）
- data/routes/himi.json        … late ＝9時ごろに出発。金沢8:50→高岡→氷見線で雨晴10:02→雨晴海岸→氷見11:44→魚市場食堂でお昼→まんがロード
                                    →ひみ番屋街→総湯→（番屋街16:50のバス）→氷見17:12→金沢18:42（夜まで氷見にいるなら19:35・20:17の電車）
- data/routes/himi-early.json  … early＝6時台に出発。金沢6:02→雨晴7:08（朝の立山）→氷見8:41→魚市場食堂で朝ごはん→ひみ番屋街→総湯→まんがロード→氷見12:46→金沢14:17
- 起点は金沢駅のまわりのホテル（担当への指示 2026-11-29）。乗り換えは高岡（IRいしかわ鉄道・あいの風とやま鉄道→JR氷見線）
- オーナーは氷見の写真を持っていない（写真アプリに氷見・雨晴の写真なし）。写真は Wikimedia Commons（<スポットのid>-w<番号>.jpg、一覧は scripts/himi_web_photos.json）。
  スタートの金沢駅だけオーナーの写真（images/gokayama と同じもの）
- 文章は金沢のページ（kanazawa/js/data.js の g-himi・amaharashi・himi-onsen・himi-gyoko）の文を生かしている
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 電車の時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ（同じ時刻）。JR西日本・あいの風とやま鉄道は2027年3月ごろダイヤ改正があるはず
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "himi"
IMG = f"{R}/images/{ID}"
CHECKED = "2026-11-29"
DEP = ("おすすめ出発時間", "Recommended departure time")
VIS = ("おすすめ訪問時間", "Recommended visit time")
MOV = ("おすすめ移動時間", "Recommended travel time")


def T(ja, en):
    return {"ja": ja, "en": en}


def gm(ja, en, lat, lng, q):
    return {"label": T(ja, en), "lat": lat, "lng": lng, "url": "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(q)}


def link(kind, ja, en, url_ja, url_en=None):
    return {"kind": kind, "label": T(ja, en), "url": {"ja": url_ja, "en": url_en or url_ja}}


def row(kind, ja, en, until=None, start=None):
    return {"kind": kind, "text": T(ja, en), "until": until, "from": start}


def notice(hja, hen, ja, en, url=None, start=None, to=None):
    d = {"head": T(hja, hen), "text": T(ja, en), "from": start, "to": to}
    if url:
        d["url"] = url
    return d


def q(f, t, day, hm, kind="d"):
    """確かめた乗換案内（Yahoo!路線情報）の検索結果のURL。day は '2026-12-03' の形"""
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": {"d": 1, "l": 2, "a": 4}[kind],
         "ticket": "ic", "expkind": 1, "shin": 1, "ex": 1, "hb": 1, "al": 1, "lb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/himi_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    kanazawa=own("kanazawa", 2),
    amaharashi=W("amaharashi"),
    gyoko=W("gyoko"),
    machi=W("machi"),
    banya=W("banya"),
    soyu=W("soyu"),
    kaeri=W("kaeri"),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
KK = "https://www.kitokitohimi.com"
U = dict(
    gourmet=f"{KK}/site/gourmet/304.html",
    banyagai=f"{KK}/site/gourmet/banyagai.html",
    dayspa=f"{KK}/site/stay/451.html",
    shiokaze=f"{KK}/site/tourism-guide/shiokaze.html",
    karakuri=f"{KK}/site/tourism-guide/276.html",
    mangaroad=f"{KK}/site/tourism-guide/294.html",
    directbus=f"{KK}/site/news/direct-bus.html",
    kanburi=f"{KK}/site/news/himikanburi.html",
    kk_en=f"{KK}/site/global/foreign.html",
    soyu="https://himi-banya.jp/onsen/",
    banya="https://himi-banya.jp/",
    michinoeki="https://michinoeki-amaharashi.jp/",
    michinoeki_access="https://michinoeki-amaharashi.jp/access",
    michinoeki_tour="https://michinoeki-amaharashi.jp/tourism",
    citybus="https://www.kaetsunou.co.jp/regular/himi-banyagai",
    icoca="https://www.westjr.co.jp/press/article/items/251212_00_press_icoca_hokurikuarea.pdf",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s1712.html",
    kanazawa="../kanazawa/",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("金沢→雨晴 9時ごろ（平日・土曜）", q("金沢", "雨晴", D1, "08:40"), "IRいしかわ鉄道 金沢8:50→高岡9:29、JR氷見線 9:43→雨晴10:02。IC 1,110円。土曜（12/5）も同じ。次の氷見線は高岡11:16発"),
    ("金沢→雨晴 早朝", q("金沢", "雨晴", D1, "07:40", "a"), "金沢6:02→高岡6:41、6:48→雨晴7:08。金沢5:14→高岡5:52、5:56→雨晴6:16。土曜も同じ"),
    ("雨晴→氷見 昼（平日・土曜）", q("雨晴", "氷見", D1, "10:50"), "11:36→11:44、12:30→12:38、14:07→14:16。190円。土曜も同じ"),
    ("雨晴→氷見 朝", q("雨晴", "氷見", D1, "08:00"), "8:02→8:10、8:33→8:41、9:04→9:12。土曜も同じ"),
    ("氷見→金沢 昼", q("氷見", "金沢", D1, "12:00"), "12:46→14:17（高岡で乗り換え）、14:23→15:44。土曜も同じ"),
    ("氷見→金沢 夕方", q("氷見", "金沢", D1, "16:30"), "17:12→高岡17:42、18:02→金沢18:42（1,200円）。18:50→高岡19:21、平日は19:44のあいの風ライナー（指定席300円）で金沢20:14、土曜は新幹線経由で20:48"),
    ("氷見→金沢 夜", q("氷見", "金沢", D1, "19:00"), "19:35→20:50、20:17→21:31、21:29→22:44（実用上の最終）。土曜も同じ"),
    ("氷見市街地周遊バス（ひみ番屋街線、加越能バス）", U["citybus"], "1回100円。氷見駅前→ひみ番屋街：平日7:24・8:50・9:25・12:40・14:20・16:05（約12分）、土曜は10:23・11:48・17:15も、日祝8:50〜16:05。ひみ番屋街→氷見駅前：平日8:02・10:05・10:40・11:33・15:40・16:50、土曜10:05・11:33・12:05・13:55・15:40・16:50、日祝10:05〜16:50。比美町・氷見漁港前にも止まる"),
    ("道の駅 雨晴（公式）", U["michinoeki"], "9:00〜17:00（季節により最長19:00）、定休日なし。トイレ・1階情報コーナー・2階3階の展望デッキは24時間開放"),
    ("道の駅 雨晴 アクセス・近隣観光（公式）", U["michinoeki_tour"], "JR氷見線雨晴駅から徒歩約5分。義経岩：義経が雨の晴れるのを待った岩、地名の由来。女岩：天候に恵まれれば富山湾越しに立山連峰"),
    ("魚市場食堂（氷見市観光協会）", U["gourmet"], "平日6:30〜15:00、土日6:30〜15:30。1月1日〜3日休み、臨時休業あり。昼の予算1,800〜2,500円。氷見市比美町435"),
    ("ひみ番屋街（氷見市観光協会）", U["banyagai"], "鮮魚・物販・フードコート8:30〜18:00、飲食11:00〜18:00、回転寿司10:00〜20:00。1月1日休み。無料の足湯、立山連峰を望む展望台。氷見駅から徒歩約25分。クレジットカードは一部の店で使えない"),
    ("氷見温泉郷 総湯（ひみ番屋街公式）", U["soyu"], "10:00〜23:00（最終入館22:00）、土・日・祝は朝風呂7:00〜。大人950円、小人500円。タオル200円、バスタオル貸し300円。年中無休（臨時休業あり）。総湯内ほっこり食堂11:00〜21:00（LO20:00）。タトゥーについての記載なし"),
    ("日帰り入浴（氷見市観光協会）", U["dayspa"], "氷見温泉郷 総湯：大人950円。平日10:00〜23:00（最終受付22:00）、土日祝7:00〜23:00"),
    ("氷見市潮風ギャラリー（氷見市観光協会）", U["shiokaze"], "藤子不二雄Ⓐの作品の展示。大人200円（高校生以下無料）、10:00〜17:00（最終入館16:30）、12/29〜1/3休み、加越能バス「氷見中央」すぐ"),
    ("忍者ハットリくんカラクリ時計（氷見市観光協会）", U["karakuri"], "湊川の橋。朝9時〜夜7時（夏は夜9時）、毎正時（土日祝は30分ごと）。故障で一部のキャラクターが出ない（2026年11月20日更新）。比美町バス停から徒歩2分、氷見駅から徒歩約15分"),
    ("まんがロード（氷見市観光協会）", U["mangaroad"], "比美町から中央町の商店街。藤子Ⓐのキャラクターのモニュメント、富山湾の魚を擬人化した「氷見のサカナ紳士録」8種16体（両側600m）"),
    ("金沢⇔ひみ番屋街 直通バス（氷見市観光協会）", U["directbus"], "2026年9月5日〜12月27日の土日祝。金沢駅西広場9:30→ひみ番屋街10:40、ひみ番屋街16:00→金沢駅17:10。大人片道1,000円。予約（発車オ〜ライネット、JapanBusOnline、電話0766-72-2179）、空席があれば予約なしでも可。キャッシュレス決済が原則（現金も可）"),
    ("ひみ寒ぶり（氷見市観光協会）", U["kanburi"], "2026年11月20日から出荷開始。今シーズンの期間は2026年11月20日〜2027年2月20日（予定）"),
    ("城端線・氷見線のICOCA（JR西日本の発表、2025年12月12日）", U["icoca"], "2026年3月14日から城端線・氷見線でICOCA（全国相互利用のICカードも）。PDFの本文はこの環境で読めず、報道（Impress Watch）と乗換案内のIC運賃で確認"),
    ("日の出・日の入り（富山）12月", U["sun_dec"], "日の出 12/1 6:44、12/15 6:56、12/31 7:03。日の入り 16:35〜16:45"),
]]

JR = link("timetable", "乗換案内（電車の時刻）", "Route planner (train times, Japanese)", "https://transit.yahoo.co.jp/")
CITYBUS = link("timetable", "氷見市街地周遊バス（ひみ番屋街線）", "Himi town loop bus (Japanese)", U["citybus"])

N_DIRECT = notice(
    "土日祝は金沢⇔番屋街の直通バス（12月27日まで）", "Weekend direct bus Kanazawa ⇔ Banya-gai (until 27 Dec)",
    "2026年12月27日までの土日祝は、金沢駅西広場9:30発→ひみ番屋街10:40着、帰りは番屋街16:00発→金沢17:10着の直通バスがあります（大人片道1,000円、予約制。空席があれば予約なしでも可）。行きに使うなら、番屋街→魚市場食堂→まんがロード→雨晴の順に回って、氷見線と在来線で帰ります。",
    "Until 27 December 2026, on weekends and holidays a direct bus runs from Kanazawa Station West Plaza at 9:30 to Himi Banya-gai (10:40), and back at 16:00 (Kanazawa 17:10). ¥1,000 one way, booking required (seats can be taken without a booking if free). If you use it in the morning, do the day in reverse: Banya-gai, the market cafeteria, Manga Road, then Amaharashi, and take the train back.",
    U["directbus"], start="2026-11-29", to="2026-12-27")
N_KANBURI = notice(
    "冬は「ひみ寒ぶり」の季節（2月20日まで）", "Winter is kan-buri season (until 20 Feb)",
    "氷見の魚市場で競られた8kg以上のブリが「ひみ寒ぶり」として出荷される期間は、2026年11月20日〜2027年2月20日（予定、氷見市観光協会）。この時期は店も宿も混みます。",
    "Yellowtail of 8 kg or more auctioned at Himi’s market is sold as “Himi kan-buri” from 20 November 2026 to 20 February 2027 (planned, Himi tourism association). Restaurants and inns are busy in this season.",
    U["kanburi"], start="2026-11-20", to="2027-02-20")
N_NEWYEAR = notice(
    "年末年始の休み", "New Year closures",
    "魚市場食堂は1月1〜3日、ひみ番屋街は1月1日、潮風ギャラリーは12月29日〜1月3日が休み。総湯は年中無休です（臨時休業あり）。",
    "The market cafeteria closes 1–3 January, Banya-gai on 1 January and the Shiokaze Gallery 29 December–3 January. The Soyu bath is open every day (except occasional maintenance).",
    U["gourmet"], start="2026-12-20", to="2027-01-03")

S = dict(
    kanazawa=dict(
        name=T("金沢駅（出発）", "Kanazawa Station (start)"), kind=T("駅（高岡で氷見線に乗り換え）", "Station (change at Takaoka for the Himi Line)"),
        blurb=T("在来線で高岡へ、そこからJR氷見線で海沿いの雨晴まで。乗り換え1回で1時間あまり。",
                "A local train to Takaoka, then the JR Himi Line to Amaharashi on the coast: one change, a little over an hour."),
        lat=36.578070, lng=136.647904,
        body=T("・金沢から高岡まではIRいしかわ鉄道・あいの風とやま鉄道の普通（富山行き・泊行きなど、乗り換えなし）で約40分。高岡でJR氷見線に乗り換えます。\n"
               "・金沢→雨晴は1,110円（ICカード）。氷見線は2026年3月14日からICOCAなどの交通系ICカードが使えるようになりました（JR西日本の発表）。\n"
               "・氷見線はだいたい1時間に1本。乗り遅れると次まで1時間以上あくことがあるので、時刻は先に見ておきます。\n"
               "・写真は金沢駅の鼓門（つづみもん）。2024年9月と2026年3月。",
               "• From Kanazawa, a local IR Ishikawa / Ainokaze Toyama train (bound for Toyama, Tomari etc., no change) takes about 40 minutes to Takaoka. Change there for the JR Himi Line.\n"
               "• Kanazawa → Amaharashi is ¥1,110 by IC card. Since 14 March 2026, ICOCA and other IC cards work on the Himi Line too (JR West).\n"
               "• The Himi Line runs roughly once an hour, so check the times before you go: miss one and the next can be over an hour later.\n"
               "• Photos: the Tsuzumi-mon gate of Kanazawa Station, September 2024 and March 2026."),
        gmaps=[gm("金沢駅", "Kanazawa Station", 36.578070, 136.647904, "金沢駅")],
        links=[JR],
        rows=[row("train", "金沢8:50→高岡9:29、氷見線9:43→雨晴10:02", "Kanazawa 8:50 → Takaoka 9:29; Himi Line 9:43 → Amaharashi 10:02"),
              row("fee", "金沢→雨晴 1,110円（ICカード）", "Kanazawa → Amaharashi ¥1,110 (IC card)")],
        tip=T("時刻と運賃は乗換案内で、2026年12月3日（木）と5日（土）のダイヤを確かめました（同じ時刻）。2027年3月ごろのダイヤ改正のあとは確かめ直してください。",
              "Times and fares from a route planner for 3 and 5 December 2026 (the same on both days). Check again after the timetable change around March 2027.")),

    amaharashi=dict(
        name=T("雨晴海岸（あまはらしかいがん）と女岩", "Amaharashi Coast and Meiwa rock"), kind=T("海岸（富山湾越しに立山連峰）", "Coast with the Tateyama range across the bay"),
        blurb=T("海に浮かぶ小さな岩の島「女岩（めいわ）」の向こうに、3,000m級の立山連峰。晴れた日だけの景色です。",
                "Beyond the little rock island of Meiwa, the 3,000-metre Tateyama range rises across the bay. A view for clear days only."),
        lat=36.81471, lng=137.04179,
        body=T("晴れた日は、海の向こうに立山連峰が見えます。空気の澄んだ冬の朝が、いちばん見えやすいと言われています。雲がかかって見えない日も多いので、天気予報で晴れの日を選んで。\n\n"
               "・雨晴駅から海側へ歩いて5分で道の駅雨晴（9:00〜17:00、季節によって19:00まで、休みなし）。2階のカフェと2・3階の展望デッキから女岩と立山が見えます。トイレと展望デッキは24時間開いています。\n"
               "・道の駅のすぐそばの義経岩（よしつねいわ）は、源義経がにわか雨の晴れるのを待ったという岩で、「雨晴」の名前の由来（道の駅雨晴の案内）。\n"
               "・氷見線は海のすぐ横を走ります。女岩と電車を一緒に撮る人が多い場所です。\n"
               "・冬の海風は冷たいので、手袋と帽子を。\n"
               "・写真はすべて Wikimedia Commons。",
               "On a clear day you can see the Tateyama mountains across the sea. Crisp winter mornings are said to give the best chance. Clouds often hide them, so pick a sunny day from the forecast.\n\n"
               "• Five minutes’ walk seaward from Amaharashi Station is Michi-no-Eki Amaharashi (9:00–17:00, until 19:00 in some seasons, open daily). The 2nd-floor café and the 2nd/3rd-floor decks look out at Meiwa rock and Tateyama. Toilets and decks are open 24 hours.\n"
               "• Right by the Michi-no-Eki, Yoshitsune-iwa is the rock where the warrior Minamoto no Yoshitsune is said to have waited for a shower to pass, which gave the place its name, “rain clears” (Michi-no-Eki Amaharashi).\n"
               "• The Himi Line runs right beside the sea here; many people photograph the train with the rock.\n"
               "• The sea wind is cold in winter: bring gloves and a hat.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("道の駅 雨晴", "Michi-no-Eki Amaharashi", 36.81471, 137.04179, "道の駅 雨晴"),
               gm("義経岩", "Yoshitsune-iwa rock", 36.814975, 137.042283, "義経岩 高岡"),
               gm("JR雨晴駅", "JR Amaharashi Station", 36.816549, 137.037395, "雨晴駅")],
        links=[link("official", "道の駅 雨晴", "Michi-no-Eki Amaharashi (Japanese)", U["michinoeki"]),
               link("info", "近くの見どころ（義経岩・女岩）", "Nearby sights (Japanese)", U["michinoeki_tour"]), JR],
        rows=[row("hours", "道の駅 9:00〜17:00（季節で19:00まで）。展望デッキ・トイレは24時間", "Michi-no-Eki 9:00–17:00 (to 19:00 in some seasons). Decks and toilets 24 hours"),
              row("train", "雨晴→氷見 11:36・12:30・14:07発（8分、190円）", "Amaharashi → Himi 11:36, 12:30, 14:07 (8 min, ¥190)")],
        tip=T("道の駅の時間と義経岩・女岩の説明は道の駅雨晴の公式サイト、電車は乗換案内（2026年12月3日・5日）で確かめました。",
              "Michi-no-Eki hours and the stories of the rocks from its website; trains from a route planner (3 and 5 Dec 2026).")),

    gyoko=dict(
        name=T("氷見漁港 魚市場食堂", "Himi fish market cafeteria"), kind=T("食堂（氷見漁港の魚市場）", "Cafeteria at the Himi harbour fish market"),
        caution=T("平日は15:00、土日は15:30まで。1月1〜3日休み", "Until 15:00 on weekdays, 15:30 at weekends. Closed 1–3 Jan"),
        blurb=T("氷見はブリで有名。漁港の魚市場の中の食堂で、その日の魚の海鮮丼や定食を。",
                "Himi is famous for yellowtail. Eat a seafood bowl or set meal of the day’s fish in the cafeteria inside the harbour fish market."),
        lat=36.858501, lng=136.990903,
        body=T("氷見はブリで有名で、本当においしいです。海鮮好きなら、食べてほしいです。しっかり海鮮を食べたいときにぴったりです。\n\n"
               "・平日6:30〜15:00、土日6:30〜15:30。1月1〜3日休み、臨時休業あり。昼の予算は1,800〜2,500円くらい（氷見市観光協会）。\n"
               "・朝6時半から開いているので、朝ごはんにも。昼どきは並ぶことがあります。\n"
               "・氷見駅から歩いて15分ほど。市街地周遊バスの「氷見漁港前」からも近いです。\n"
               "・支払い方法は要確認。\n"
               "・写真はすべて Wikimedia Commons（1枚目はブリ丼）。",
               "Himi is famous for its yellowtail, and it’s absolutely delicious. If you like seafood, this is a strong recommendation, and a great place for a solid seafood meal.\n\n"
               "• Weekdays 6:30–15:00, weekends 6:30–15:30. Closed 1–3 January and occasionally at other times. Lunch is about ¥1,800–2,500 (Himi tourism association).\n"
               "• It opens at 6:30, so it works for breakfast too. There can be a queue at lunchtime.\n"
               "• About 15 minutes’ walk from Himi Station; also near the Himi-gyoko-mae stop of the town loop bus.\n"
               "• Payment methods: please check.\n"
               "• All photos from Wikimedia Commons (photo 1: a yellowtail bowl)."),
        gmaps=[gm("氷見漁港 魚市場食堂", "Himi fish market cafeteria", 36.858501, 136.990903, "氷見漁港 魚市場食堂")],
        links=[link("info", "魚市場食堂（氷見市観光協会）", "Fish market cafeteria (Himi tourism association, Japanese)", U["gourmet"]),
               link("info", "ひみ寒ぶり", "Himi kan-buri yellowtail (Japanese)", U["kanburi"])],
        rows=[row("hours", "平日6:30〜15:00、土日6:30〜15:30", "Weekdays 6:30–15:00, weekends 6:30–15:30"),
              row("closed", "1月1〜3日（臨時休業あり）", "1–3 Jan (and occasional closures)")],
        tip=T("時間・休み・予算は氷見市観光協会の案内で確かめました（店の公式サイトは見つかりませんでした）。",
              "Hours, closing days and prices from the Himi tourism association (no official site for the cafeteria was found).")),

    machi=dict(
        name=T("まんがロードと潮風ギャラリー（藤子不二雄Ⓐの町）", "Manga Road and the Shiokaze Gallery"), kind=T("商店街・ギャラリー", "Shopping street and gallery"),
        blurb=T("氷見は『忍者ハットリくん』の藤子不二雄Ⓐの出身地。商店街のあちこちにキャラクターがいます。",
                "Himi is the hometown of Fujiko Fujio Ⓐ, creator of Ninja Hattori-kun, and his characters pop up all along the shopping street."),
        lat=36.858100, lng=136.987500,
        body=T("・比美町（ひみまち）から中央町までの商店街が「まんがロード」。藤子不二雄Ⓐのキャラクターの像や、富山湾の魚をキャラクターにした「氷見のサカナ紳士録」が両側600mに並びます（近づくと反応する像も）。\n"
               "・湊川（みなとがわ）にかかる橋の「忍者ハットリくんカラクリ時計」は朝9時から夜7時まで、毎正時（土日祝は30分ごと）に動きます。2026年11月現在、故障で一部のキャラクターが出ていません。\n"
               "・氷見市潮風ギャラリーは藤子不二雄Ⓐの作品の展示。10:00〜17:00（入館16:30まで）、大人200円（高校生以下無料）、12月29日〜1月3日休み。\n"
               "・魚市場食堂から歩いて5分ほど。ひみ番屋街までは歩いて15分ほど、市街地周遊バスなら「比美町」から8分。\n"
               "・写真はすべて Wikimedia Commons。",
               "• The shopping street from Himi-machi to Chuo-machi is “Manga Road”: statues of Fujiko Fujio Ⓐ’s characters and “Himi’s Fish Gentlemen”, Toyama Bay fish turned into characters, line both sides for 600 m (some react as you walk past).\n"
               "• The Ninja Hattori-kun clock on the bridge over the Minato River performs on the hour from 9:00 to 19:00 (every 30 minutes at weekends and holidays). As of November 2026 some characters don’t appear because of a fault.\n"
               "• The Himi City Shiokaze Gallery shows Fujiko Fujio Ⓐ’s work: 10:00–17:00 (last entry 16:30), ¥200 (free for high-school age and under), closed 29 December–3 January.\n"
               "• About 5 minutes’ walk from the market cafeteria, 15 minutes’ walk to Banya-gai, or 8 minutes on the town loop bus from Himi-machi.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("氷見市潮風ギャラリー", "Shiokaze Gallery", 36.859151, 136.987330, "氷見市潮風ギャラリー"),
               gm("忍者ハットリくんカラクリ時計", "Ninja Hattori-kun clock", 36.857500, 136.988000, "忍者ハットリくんカラクリ時計 氷見")],
        links=[link("info", "まんがロード（氷見市観光協会）", "Manga Road (Himi tourism association, Japanese)", U["mangaroad"]),
               link("info", "潮風ギャラリー", "Shiokaze Gallery (Japanese)", U["shiokaze"]),
               link("info", "ハットリくんカラクリ時計", "Hattori-kun clock (Japanese)", U["karakuri"])],
        rows=[row("hours", "潮風ギャラリー 10:00〜17:00（入館16:30まで）。カラクリ時計 9:00〜19:00の毎正時", "Gallery 10:00–17:00 (last entry 16:30). Clock on the hour 9:00–19:00"),
              row("fee", "潮風ギャラリー 大人200円（高校生以下無料）", "Gallery ¥200 (free for high-school age and under)"),
              row("closed", "潮風ギャラリー 12月29日〜1月3日", "Gallery 29 Dec–3 Jan")],
        tip=T("時間・料金は氷見市観光協会の案内で確かめました。", "Hours and fees from the Himi tourism association.")),

    banya=dict(
        name=T("ひみ番屋街（道の駅 氷見）", "Himi Banya-gai (roadside station)"), kind=T("魚市場の場外市場・おみやげ・食事", "Fish market stalls, souvenirs and food"),
        blurb=T("漁港の場外市場。鮮魚、干物、回転寿司、無料の足湯、立山が見える展望台が一か所に。",
                "The harbour’s outer market: fresh fish, dried fish, conveyor-belt sushi, a free foot bath and a lookout towards Tateyama, all in one place."),
        lat=36.86405, lng=136.98706,
        body=T("・鮮魚・おみやげ・フードコートは8:30〜18:00、食事処は11:00〜18:00、回転寿司は10:00〜20:00。休みは1月1日（氷見市観光協会）。クレジットカードは使えない店もあります。\n"
               "・無料の足湯と、富山湾越しの立山連峰を見る展望台があります。\n"
               "・氷見駅から歩いて約25分。市街地周遊バス（1回100円）なら駅から12分。番屋街から駅へのバスの最終は16:50発です。\n"
               "・写真はすべて Wikimedia Commons。",
               "• Fish, souvenirs and the food court 8:30–18:00, restaurants 11:00–18:00, conveyor-belt sushi 10:00–20:00. Closed 1 January (Himi tourism association). Some shops don’t take credit cards.\n"
               "• There’s a free foot bath and a lookout towards the Tateyama range across the bay.\n"
               "• About 25 minutes’ walk from Himi Station, or 12 minutes on the town loop bus (¥100 a ride). The last bus from here to the station is at 16:50.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("ひみ番屋街", "Himi Banya-gai", 36.86405, 136.98706, "ひみ番屋街")],
        links=[link("official", "ひみ番屋街", "Himi Banya-gai (Japanese)", U["banya"]),
               link("info", "ひみ番屋街（氷見市観光協会）", "Himi Banya-gai (Himi tourism association, Japanese)", U["banyagai"]), CITYBUS],
        rows=[row("hours", "物販・フードコート8:30〜18:00、食事処11:00〜18:00、回転寿司10:00〜20:00", "Shops/food court 8:30–18:00, restaurants 11:00–18:00, sushi 10:00–20:00"),
              row("closed", "1月1日", "1 Jan"),
              row("bus", "番屋街→氷見駅前（100円）：平日8:02・10:05・10:40・11:33・15:40・16:50発", "Banya-gai → Himi Station (¥100): weekdays 8:02, 10:05, 10:40, 11:33, 15:40, 16:50")],
        tip=T("時間は氷見市観光協会、バスは加越能バスの公式時刻表で確かめました。", "Hours from the Himi tourism association; buses from Kaetsuno Bus’s timetable.")),

    soyu=dict(
        name=T("氷見温泉郷 総湯（そうゆ）", "Himi Onsenkyo Soyu (hot spring bath)"), kind=T("日帰り温泉（番屋街の敷地内）", "Day-use hot spring (on the Banya-gai site)"),
        caution=T("タトゥーの決まりは公式サイトに書かれていません（要確認）", "Tattoo policy not stated on the official site (please check)"),
        blurb=T("番屋街の敷地の中にある日帰り温泉。露天風呂とサウナ。歩いたあとに体を温めて帰れます。",
                "A day-use hot spring on the Banya-gai site, with an outdoor bath and sauna: a warm soak before heading home."),
        lat=36.86440, lng=136.98680,
        body=T("日帰りでも気軽に立ち寄れる温泉で、日帰り旅の途中に寄るのにぴったりです。\n\n"
               "・10:00〜23:00（最終入館22:00）。土・日・祝は朝風呂で7:00から。年中無休（設備の点検で休むことあり）。\n"
               "・大人950円、小学生以下500円。タオル200円、バスタオルは貸し出し300円。露天風呂とサウナがあります（ひみ番屋街の公式サイト）。\n"
               "・タトゥーについては公式サイトに書かれていません。入る前に受付で確かめてください（0766-74-2611）。番屋街には無料の足湯もあります。\n"
               "・中の「ほっこり食堂」は11:00〜21:00（ラストオーダー20:00）。食事だけでも入れます。\n"
               "・写真は Wikimedia Commons。",
               "It’s an easy hot spring stop for day visitors and fits a day trip very well.\n\n"
               "• 10:00–23:00 (last entry 22:00); from 7:00 on Saturdays, Sundays and holidays. Open every day (occasional maintenance closures).\n"
               "• Adults ¥950, children ¥500. Towel ¥200, bath towel rental ¥300. Outdoor bath and sauna (Himi Banya-gai website).\n"
               "• The website says nothing about tattoos, so ask at reception before you go in (0766-74-2611). Banya-gai also has a free foot bath.\n"
               "• The Hokkori Shokudo restaurant inside is open 11:00–21:00 (last order 20:00), also for meals only.\n"
               "• Photo from Wikimedia Commons."),
        gmaps=[gm("氷見温泉郷 総湯", "Himi Onsenkyo Soyu", 36.86440, 136.98680, "氷見温泉郷 総湯")],
        links=[link("official", "氷見温泉郷 総湯（ひみ番屋街）", "Soyu (Himi Banya-gai, Japanese)", U["soyu"])],
        rows=[row("hours", "10:00〜23:00（最終入館22:00）。土日祝は7:00から", "10:00–23:00 (last entry 22:00); from 7:00 at weekends and holidays"),
              row("fee", "大人950円、小学生以下500円。タオル200円", "Adults ¥950, children ¥500. Towel ¥200"),
              row("closed", "年中無休（臨時休業あり）", "Open daily (occasional closures)")],
        tip=T("時間・料金はひみ番屋街の公式サイトで確かめました。タトゥーの決まりは公式サイトに見当たらず、要確認です。",
              "Hours and prices from the Himi Banya-gai website. No tattoo policy was found there, so please check.")),

    kaeri=dict(
        name=T("氷見駅から金沢へ", "Back to Kanazawa from Himi Station"), kind=T("駅（高岡で乗り換え）", "Station (change at Takaoka)"),
        blurb=T("氷見線の始発駅。ハットリくんの絵の列車が走っていることも。高岡で乗り換えて金沢まで1時間半ほど。",
                "The end of the Himi Line, where trains painted with Hattori-kun sometimes run. About an hour and a half to Kanazawa with a change at Takaoka."),
        lat=36.849403, lng=136.990797,
        body=T("・氷見→金沢：17:12発→18:42着（1,200円）。夜まで氷見にいるなら19:35発→20:50着、20:17発→21:31着、21:29発→22:44着。平日は18:50発で高岡からあいの風ライナー（指定席300円）に乗ると金沢20:14着。\n"
               "・番屋街から駅へは、市街地周遊バス16:50発（駅17:02着）が最終。そのあとは歩いて25分ほどかタクシー。\n"
               "・土日祝は12月27日まで、番屋街16:00発の金沢駅行き直通バス（予約制、1,000円）もあります。\n"
               "・写真は Wikimedia Commons。",
               "• Himi → Kanazawa: 17:12 → 18:42 (¥1,200). Staying for the evening: 19:35 → 20:50, 20:17 → 21:31, 21:29 → 22:44. On weekdays the 18:50 connects at Takaoka with the Ainokaze Liner (reserved seat ¥300), arriving 20:14.\n"
               "• The last town loop bus from Banya-gai to the station leaves at 16:50 (station 17:02). After that, walk about 25 minutes or take a taxi.\n"
               "• On weekends and holidays until 27 December there’s also a direct bus from Banya-gai to Kanazawa Station at 16:00 (booking required, ¥1,000).\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("JR氷見駅", "JR Himi Station", 36.849403, 136.990797, "氷見駅")],
        links=[JR, CITYBUS],
        rows=[row("train", "氷見17:12→金沢18:42、19:35→20:50、20:17→21:31、21:29→22:44", "Himi 17:12 → Kanazawa 18:42; 19:35 → 20:50; 20:17 → 21:31; 21:29 → 22:44"),
              row("fee", "氷見→金沢 1,200円", "Himi → Kanazawa ¥1,200")],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました（同じ時刻。あいの風ライナーは平日だけ）。",
              "Times from a route planner for 3 and 5 December 2026 (the same, except the weekday-only Ainokaze Liner).")),
)

LATE = dict(
    file="himi.json", course="late",
    order=["kanazawa", "amaharashi", "gyoko", "machi", "banya", "soyu", "kaeri"],
    spots=dict(
        kanazawa=dict(
            pre=T("海、魚、温泉の1日。金沢8:50発の普通（富山行き）で高岡9:29着、9:43発の氷見線で雨晴10:02着。",
                  "A day of sea, fish and a hot bath. The 8:50 local train (for Toyama) reaches Takaoka at 9:29; the 9:43 Himi Line train gets to Amaharashi at 10:02."),
            time=(DEP, "金沢8:50", "Kanazawa 8:50")),
        amaharashi=dict(
            pre=T("駅から海沿いを歩いて道の駅と義経岩へ。2階のカフェでひと休みしてから、11:36の電車で氷見へ（8分）。",
                  "Walk from the station along the shore to the Michi-no-Eki and Yoshitsune-iwa. Take a break in the 2nd-floor café, then the 11:36 train to Himi (8 min)."),
            time=(VIS, "10:02〜11:30", "10:02–11:30")),
        gyoko=dict(
            pre=T("氷見駅11:44着。駅から歩いて15分。昼どきは並ぶこともあります。",
                  "Arrive in Himi at 11:44 and walk 15 minutes. There can be a queue at lunchtime."),
            time=(VIS, "12:00〜13:00", "12:00–13:00")),
        machi=dict(
            pre=T("魚市場から歩いて5分。カラクリ時計は毎正時（土日祝は30分ごと）に動くので、時間を合わせて橋へ。",
                  "Five minutes’ walk from the market. The clock performs on the hour (every half hour at weekends), so time your visit to the bridge."),
            time=(VIS, "13:05〜14:15", "13:05–14:15")),
        banya=dict(
            pre=T("比美町から歩いて15分（または市街地周遊バス14:24発、番屋街14:32着）。展望台と足湯、おみやげを。",
                  "Fifteen minutes’ walk from Himi-machi (or the 14:24 town loop bus, arriving 14:32). The lookout, the foot bath and souvenirs."),
            time=(VIS, "14:30〜15:15", "14:30–15:15")),
        soyu=dict(
            pre=T("帰る前に温泉で温まります。16:50の駅行きバスに乗るなら16:40には出て。夜までいるなら、ほっこり食堂か回転寿司で晩ごはんを。",
                  "Warm up before heading home. For the 16:50 bus to the station, be out by 16:40. Staying on? Have dinner at Hokkori Shokudo or the sushi place."),
            time=(VIS, "15:15〜16:40", "15:15–16:40")),
        kaeri=dict(
            pre=T("番屋街16:50発のバスで氷見駅17:02着、17:12発の電車で金沢18:42着。晩ごはんを氷見で食べたら、19:35か20:17の電車で。",
                  "The 16:50 bus from Banya-gai reaches Himi Station at 17:02 for the 17:12 train (Kanazawa 18:42). After dinner in Himi, take the 19:35 or 20:17."),
            time=(DEP, "氷見17:12 → 金沢18:42", "Himi 17:12 → Kanazawa 18:42")),
    ),
)

EARLY = dict(
    file="himi-early.json", course="early",
    order=["kanazawa", "amaharashi", "gyoko", "banya", "soyu", "machi", "kaeri"],
    spots=dict(
        kanazawa=dict(
            pre=T("立山がいちばん見えやすい朝の雨晴へ。金沢6:02発の普通で高岡6:41着、6:48発の氷見線で雨晴7:08着。冬に日の出を見たいなら5:14発（雨晴6:16着）。",
                  "Reach Amaharashi in the morning, when Tateyama is most often visible. The 6:02 local train reaches Takaoka at 6:41; the 6:48 Himi Line train arrives at Amaharashi at 7:08. For the winter sunrise itself, take the 5:14 (Amaharashi 6:16)."),
            time=(DEP, "金沢6:02", "Kanazawa 6:02")),
        amaharashi=dict(
            pre=T("12月の日の出は6時44分〜7時03分（富山）。朝の光の女岩と立山を。道の駅は9時からですが、展望デッキとトイレは24時間開いています。8:33の電車で氷見へ。",
                  "December sunrise is 6:44–7:03 (Toyama). See Meiwa rock and Tateyama in the morning light. The Michi-no-Eki opens at 9:00, but its decks and toilets are open 24 hours. Take the 8:33 train to Himi."),
            time=(VIS, "7:08〜8:25", "7:08–8:25")),
        gyoko=dict(
            pre=T("氷見駅8:41着、歩いて15分。朝6時半から開いているので、朝ごはんに。並ばずに入れることが多い時間です。",
                  "Arrive in Himi at 8:41 and walk 15 minutes. It opens at 6:30, so have breakfast here, usually without a queue."),
            time=(VIS, "9:00〜9:50", "9:00–9:50")),
        banya=dict(
            pre=T("魚市場から歩いて10分ほど。物販は8:30から。展望台から、朝の立山をもう一度。",
                  "About 10 minutes’ walk from the market. Shops open at 8:30. Another look at Tateyama from the lookout."),
            time=(VIS, "10:00〜10:30", "10:00–10:30")),
        soyu=dict(
            pre=T("平日は10:00、土日祝は7:00から。朝の海風で冷えた体を温めます。",
                  "Opens at 10:00 on weekdays and 7:00 at weekends. Warm up after the cold sea wind."),
            time=(VIS, "10:30〜11:45", "10:30–11:45")),
        machi=dict(
            pre=T("番屋街から歩いて15分。12:00のカラクリ時計に合わせて橋へ。潮風ギャラリーも見て、駅へ歩いて15分。",
                  "Fifteen minutes’ walk from Banya-gai. Be at the bridge for the 12:00 clock show, see the gallery, then walk 15 minutes to the station."),
            time=(VIS, "11:55〜12:25", "11:55–12:25")),
        kaeri=dict(
            pre=T("氷見12:46発で金沢14:17着（高岡で乗り換え）。午後は金沢の街なかへ。",
                  "The 12:46 from Himi reaches Kanazawa at 14:17 (change at Takaoka). Spend the afternoon in Kanazawa."),
            time=(DEP, "氷見12:46 → 金沢14:17", "Himi 12:46 → Kanazawa 14:17")),
    ),
)


def spot(C, no, sid):
    b, o = S[sid], C["spots"][sid]
    name = o.get("name", b["name"])
    kind = o.get("kind", b["kind"])
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for i, l in enumerate(("ja", "en")):
        parts = [name[l]] + ([pre[l]] if pre else []) + [b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": name, "kind": kind, "blurb": o.get("blurb", b["blurb"])}
    caution = o.get("caution", b.get("caution"))
    if caution:
        out["caution"] = caution
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [JR])),
               notices=o.get("notices", []) + b.get("notices", []),
               info={"rows": o.get("rows", []) + b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED},
               photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


S["kanazawa"]["notices"] = [N_DIRECT]
S["gyoko"]["notices"] = [N_KANBURI, N_NEWYEAR]
S["banya"]["notices"] = [N_NEWYEAR]
S["kaeri"]["notices"] = [N_DIRECT]

NOTES = {
    "late": "「9時ごろに出発」。金沢8:50→高岡9:29→氷見線9:43→雨晴10:02→11:36→氷見11:44→魚市場食堂→まんがロード→ひみ番屋街→総湯→番屋街16:50のバス→氷見17:12→金沢18:42。",
    "early": "「6時台に出発（朝の雨晴）」。金沢6:02→雨晴7:08→8:33→氷見8:41→魚市場食堂で朝ごはん→ひみ番屋街→総湯→まんがロード→氷見12:46→金沢14:17。",
}
for C in (LATE, EARLY):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    town = [N[k] for k in ("gyoko", "machi", "banya", "soyu")]
    sections = [
        {"first": 1, "last": 1, "area": T("金沢 → 高岡", "Kanazawa → Takaoka"), "title": T("在来線で高岡へ、氷見線に乗り換え", "Local train to Takaoka, then the Himi Line")},
        {"first": N["amaharashi"], "last": N["amaharashi"], "area": T("雨晴", "Amaharashi"), "title": T("海の向こうに立山連峰", "The Tateyama range across the sea")},
        {"first": min(town), "last": max(town), "area": T("氷見", "Himi"), "title": T("魚市場の食堂、まんがの町、温泉", "The market cafeteria, the manga town and a hot bath")},
        {"first": N["kaeri"], "last": N["kaeri"], "area": T("氷見 → 金沢", "Himi → Kanazawa"), "title": T("氷見線と在来線で金沢へ", "Back to Kanazawa by train")},
    ]
    data = {
        "id": ID, "course": C["course"],
        "_note": "氷見（金沢から日帰り。himi/ のページ専用。形は eizan-line.json と同じ）。" + NOTES[C["course"]]
                 + "写真は Wikimedia Commons（一覧は scripts/himi_web_photos.json）と、金沢駅だけオーナーの写真。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_himi_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 2, "last": N["kaeri"]},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]])
