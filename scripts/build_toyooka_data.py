#!/usr/bin/env python3
"""豊岡と出石の1日（豊岡に泊まって）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_toyooka_data.py   （そのあと python3 scripts/sync_toyooka.py）
- data/routes/toyooka.json … 豊岡駅9:49（土日祝10:12）の全但バス→玄武洞公園→城崎出石直通便で出石へ→皿そばのお昼→辰鼓楼と城下町→
  出石城跡と有子山稲荷→永楽館→出石15:33のバスで豊岡へ→カバンストリート→夜のふれあい公設市場と晩ごはん（Hostel Act）
  「選んで回る」で開く。豊岡駅は自動で入る。コウノトリの郷公園（玄武洞のかわりの朝）、夜の城崎温泉の外湯、夏の竹野浜は選んだときだけ
- 起点は豊岡駅のまわりの宿（各地の1日ルートの指示 2026-11-29）。泊まるなら Hostel Act をおすすめとして紹介（行った回数・体験は書かない）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → 時間割（pre）→ 説明（body）→ おすすめの時間」の順に組み立てる
- バスは全但バスの時刻表（2026年11月1日改正。団地バス線だけ2025年4月1日改正のものが載っている）と運賃表、
  電車は乗換案内の2026年12月3日（木）・5日（土）のダイヤ。JR西日本のダイヤ改正（2027年3月ごろ）のあとは確かめ直す
- 写真：オーナーの写真は丹後・但馬のページ（tango-tajima/img）と城崎温泉のマップ（images/kinosaki）から写したもの
  （station・market＝豊岡駅とふれあい公設市場・Hostel Act、takeno＝竹野浜 2024-06-26、kinosaki＝城崎温泉の夜と一の湯）。
  玄武洞・コウノトリの郷・出石・永楽館・カバンストリートは Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/toyooka_web_photos.json）
- 文章は丹後・但馬のページ（tango-tajima/js/data.js）をもとにしている。体験の話（行った・食べた）は書かず、おすすめとして中立に書く（2026-11-30 オーナーの決まり）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/toyooka"
CHECKED = "2026-11-30"
DEP = ("おすすめ出発時間", "Recommended departure time")
VIS = ("おすすめ訪問時間", "Recommended visit time")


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


WEB = json.load(open(f"{R}/scripts/toyooka_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    station=own("station", 2),
    genbudo=W("genbudo"),
    kounotori=W("kounotori"),
    soba=W("soba"),
    izushi=W("izushi"),
    castle=W("castle"),
    eirakukan=W("eirakukan"),
    caban=W("caban"),
    market=own("market", 7),
    kinosaki=own("kinosaki", 4),
    takeno=own("takeno", 6),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
ZB = "https://www.zentanbus.co.jp/wp-content/uploads/2026/10/"
U = dict(
    zb="https://www.zentanbus.co.jp/local_bus/", zb_how="https://www.zentanbus.co.jp/beginner/",
    tt_genbudo=ZB + "t-1_hiyoriyama-yokatoyooka_20261101.png",
    tt_direct=ZB + "t-1_kinosaki-izushi_20261101.png",
    tt_izushi=ZB + "t-2_toyooka-izushi_20261101.png",
    tt_danchi="https://www.zentanbus.co.jp/wp-content/uploads/2025/03/t-7_danchibus_20250401.png",
    fare_izushi=ZB + "f-01_kinosaki-izushi_20251001.png",
    fare_danchi="https://www.zentanbus.co.jp/wp-content/uploads/2025/02/f-07_danchibus_20250301.png",
    genbudo="https://genbudo-park.jp/",
    genbudo_winter="https://genbudo-park.jp/information/%e4%bc%91%e5%9c%92%e6%97%a5%e3%81%ae%e3%81%8a%e7%9f%a5%e3%82%89%e3%81%9b%ef%bc%88%e4%bb%a4%e5%92%8c8%e5%b9%b4%e5%ba%a612%e6%9c%88%ef%bd%9e2%e6%9c%88%ef%bc%89/",
    genbudo_cash="https://genbudo-park.jp/information/%e7%8e%84%e6%ad%a6%e6%b4%9e%e5%85%ac%e5%9c%92%e3%80%80%e3%82%ad%e3%83%a3%e3%83%83%e3%82%b7%e3%83%a5%e3%83%ac%e3%82%b9%e3%81%ae%e5%8f%96%e3%82%8a%e6%89%b1%e3%81%84%e9%96%8b%e5%a7%8b%e3%81%ab%e3%81%a4/",
    izushi="https://www.izushi.co.jp/", izushi_en="https://www.izushi.co.jp/en/",
    sobamap="https://www.izushi.co.jp/sobamap/", sobameguri="https://www.izushi.co.jp/sobameguri/",
    sobahistory="https://www.izushi.co.jp/sobahistory/", karou="https://www.izushi.co.jp/karouyasiki/",
    stork_pref="https://web.pref.hyogo.lg.jp/kk03/dayori2601.html",
    vk_toyooka="https://visitkinosaki.com/trip-ideas/kinosaki-plus-1-a-day-in-downtown-toyooka/",
    vk_caban="https://vnk.visitkinosaki.com/things-to-do/toyooka-kaban-artisan-avenue",
    hostelact="https://hostelact.com/", hostelact_room="https://hostelact.com/room-facility/", hostelact_access="https://hostelact.com/access/",
    hostelact_morime="https://hostelact.com/morime-shokudo/", hostelact_booking="https://hostelact.com/booking/",
    kinosaki_map="../kinosaki/", tango="../tango-tajima/",
    kinosaki_spa="https://kinosaki-spa.gr.jp/", vk_tattoo="https://visitkinosaki.com/about-kinosaki/the-7-mystic-onsen/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=d) for a, b, c, d in [
    ("全但バス 一般路線バス（時刻表・運賃表の一覧）", U["zb"], "時刻は2026年11月1日改正。運行記号：土×＝平日のみ、㊏㊐＝土日祝・お盆・年末年始のみ", CHECKED),
    ("全但バス バスの乗り方", U["zb_how"], "ICOCAやSuicaなどの交通系ICカードは使えない。現金のみ。運賃箱は両替式でおつりは出ない。両替できるのは小銭と1000円札だけ", CHECKED),
    ("全但バス 日和山線（城崎→豊岡）・八鹿豊岡線（豊岡→城崎）時刻表", U["tt_genbudo"],
     "豊岡駅→玄武洞公園：平日9:49→10:04、土日祝10:12→10:27（1-A）、ほかに平日11:52→12:07、土日祝12:15・13:15・14:30発の直通便など。玄武洞公園→豊岡駅：平日11:08（直通便）・13:11、毎日13:45、土日祝9:50・10:30・11:40・14:35", CHECKED),
    ("全但バス 城崎出石直通便 時刻表", U["tt_direct"],
     "城崎→出石：平日 玄武洞公園11:08→豊岡駅11:28→出石12:05。土日祝 玄武洞公園9:50・10:30・11:40→出石10:40・11:20・12:30。出石→城崎：平日14:30、土日祝11:50・12:50・14:05。運賃は降車時に現金、交通系ICカード不可。城崎温泉駅－出石800円", CHECKED),
    ("全但バス 豊岡出石線 時刻表", U["tt_izushi"],
     "出石→豊岡駅：13:38→14:13、15:33→16:08、16:05→16:30、17:30→18:00、17:38→18:13（毎日）。豊岡駅→出石：平日12:50→13:20、土日祝12:00→12:30（直通便）", CHECKED),
    ("全但バス 城崎出石線 運賃表（2025年10月1日）", U["fare_izushi"], "玄武洞公園－豊岡駅370円、玄武洞公園－出石740円、出石－豊岡駅630円、玄武洞公園－城崎温泉駅330円", CHECKED),
    ("全但バス 団地バス線 時刻表（2025年4月1日改正）", U["tt_danchi"], "豊岡駅9:30→コウノトリの郷公園9:45（毎日）。コウノトリの郷公園11:20→豊岡駅11:35、12:50→13:05、14:00→14:15（毎日）", CHECKED),
    ("全但バス 団地バス線 運賃表", U["fare_danchi"], "豊岡駅－コウノトリの郷公園290円", CHECKED),
    ("玄武洞公園 公式サイト", U["genbudo"], "9:00〜17:00（16:30以降は入園不可）。休園日12/29〜1/3（2026/12/29・30、2027/1/2・3は臨時開園）。大人500円・学生300円。ガイド（2洞を30分ほど）1名2,000円・要予約", CHECKED),
    ("玄武洞公園 休園日のお知らせ（令和8年度12月〜2月）", U["genbudo_winter"], "休園日 12/31、1/1、1/13、1/20、1/27、2/3", CHECKED),
    ("玄武洞公園 キャッシュレスの取り扱い", U["genbudo_cash"], "2026年3月7日から入園料はクレジットカード・電子マネー（iD・WAON・交通系・PiTaPa）が使える。ガイド料金は現金のみ", CHECKED),
    ("但馬國出石観光協会 出石皿そば巡り", U["sobameguri"], "巾着セット2,000円（税別）、永楽通宝3枚で3軒、1軒で1人前（3皿）。販売はいずしトラベルサービス（いずし観光センター内）。38店舗で使える。永楽館 9:30〜17:00（最終入館16:30）木曜休み。いずし観光センター 8:30〜17:00 年中無休", CHECKED),
    ("但馬國出石観光協会 出石そば屋一覧", U["sobamap"], "店ごとに時間と休みが違う（例：いずし堂本店 9:00〜17:00 年中無休、そば処出石城 10:00〜18:00 不定休、近又 10:00〜15:00 不定休）", CHECKED),
    ("但馬國出石観光協会 出石家老屋敷", U["karou"], "9:30〜17:00（最終入館16:30）、水曜・1/1・11/3・12/31休み。大人200円、高校・大学生120円、中学生以下無料", CHECKED),
    ("県民だより兵庫 2026年1月号（コウノトリの郷公園）", U["stork_pref"], "県立コウノトリの郷公園（豊岡市祥雲寺128）。人工繁殖を進め2005年に放鳥。2025年6月に全国の野外生息数が500羽を超えた", CHECKED),
    ("Visit Kinosaki（豊岡の町なかの1日）", U["vk_toyooka"], "カバンストリートの貸自転車でコウノトリの郷公園まで片道15分。まわりの田んぼで野生のコウノトリを見かける。居酒屋はカバンストリートと交わる通りに多い", CHECKED),
    ("Visit Kinosaki（Toyooka Kaban Artisan Avenue）", U["vk_caban"], "11:00〜17:30、水曜休み", CHECKED),
    ("Hostel Act 公式サイト", U["hostelact_room"], "ドミトリー（5人）1ベッド4,400円、和室の個室Aは1人5,900円から、個室Bは2人12,100円から（素泊まり・税込）。チェックイン15時から（22時以降は夜間受付で追加料金）。1階のもりめ食堂は2026年末まで臨時休業", "2026-11-20"),
    ("京都→豊岡 平日 夕方", q("京都", "豊岡(兵庫県)", D1, "17:00"), "17:28 特急きのさき13号→福知山で特急こうのとり17号→豊岡19:56。18:28 特急きのさき15号→豊岡20:58。乗車券2,640円＋特別料金2,190円", CHECKED),
    ("京都→豊岡 土曜 夕方", q("京都", "豊岡(兵庫県)", D2, "17:00"), "平日と同じ17:28→19:56、18:28→20:58。特別料金2,390円", CHECKED),
    ("豊岡→城崎温泉 平日・土曜 夕方", q("豊岡(兵庫県)", "城崎温泉", D1, "16:00"), "16:07→16:19、17:29→17:40（普通、200円）。土曜も同じ", CHECKED),
    ("豊岡→城崎温泉 平日・土曜 夜", q("豊岡(兵庫県)", "城崎温泉", D1, "18:05"), "18:40→18:52、19:03→19:14（普通、200円）。土曜も同じ", CHECKED),
    ("城崎温泉→豊岡 平日・土曜 夜", q("城崎温泉", "豊岡(兵庫県)", D1, "20:00"), "19:42→19:55、21:33→21:47（最終）。土曜も同じ", CHECKED),
    ("豊岡→竹野 平日・土曜", q("豊岡(兵庫県)", "竹野", D1, "10:30"), "10:56→11:19（普通、330円）。土曜も同じ", CHECKED),
    ("竹野→豊岡 平日・土曜", q("竹野", "豊岡(兵庫県)", D1, "16:00"), "16:06→16:32、16:52→17:15（普通、330円）。土曜も同じ", CHECKED),
]]

ZBUS = link("timetable", "全但バス 時刻表・運賃表", "Zentan Bus timetables (Japanese)", U["zb"])
CASH_BUS = T("全但バスは現金だけ（ICカード不可）。小銭か千円札を用意して。",
             "Zentan buses take cash only (no IC cards). Have coins or ¥1,000 notes.")

# ---------------------------------------------------------------------------
# お知らせ
# ---------------------------------------------------------------------------
N_GENBUDO_WINTER = notice(
    "冬は休む日があります", "Closed on some winter days",
    "玄武洞公園は 12月31日・1月1日と、1月13日・20日・27日、2月3日（いずれも水曜）が休みです（公式サイトのお知らせ）。12月29・30日と1月2・3日は臨時に開きます。",
    "Genbudo Park is closed on 31 December, 1 January, and on Wednesdays 13, 20 and 27 January and 3 February (park notice). It opens specially on 29–30 December and 2–3 January.",
    U["genbudo_winter"], start="2026-12-01", to="2027-02-03")
N_SNOW = notice(
    "雪の季節", "Snow season",
    "冬の豊岡は雪の日があります。バスが遅れることもあるので、乗り換えに余裕を。玄武洞と出石の石段は、すべりにくい靴で。",
    "Toyooka gets snow in winter. Buses can run late, so leave slack for connections, and wear shoes with grip for the steps at Genbudo and Izushi.",
    start="2026-12-01", to="2027-02-28")

# ---------------------------------------------------------------------------
# スポット
# ---------------------------------------------------------------------------
S = dict(
    station=dict(
        name=T("豊岡駅（とよおかえき）から出発", "Start at Toyooka Station"), kind=T("駅・バス乗り場", "Station and bus stop"),
        blurb=T("城崎温泉のひとつ手前、コウノトリとかばんの町。駅前から全但バスで、玄武洞と出石へ向かいます。",
                "The town of storks and bags, one stop before Kinosaki Onsen. Zentan buses from the station take you to Genbudo and Izushi."),
        lat=35.54369, lng=134.81390,
        pre=T("平日は9:49、土日祝は10:12の全但バス（城崎温泉方面）で玄武洞公園へ（15分、370円）。ふれあい公設市場のHostel Actからなら、駅まで歩いて6分ほどです。",
              "Take the Zentan bus towards Kinosaki at 9:49 on weekdays or 10:12 on weekends and holidays to Genbudo-koen (15 min, ¥370). From Hostel Act in the Fureai market it is about a 6-minute walk to the station."),
        body=T("・このマップは、豊岡に泊まった次の日の1日です。前の日に京都から来るなら、京都17:28の特急きのさき13号（福知山でこうのとり17号に乗り換え、豊岡19:56着）か、18:28のきのさき15号（乗り換えなし、20:58着）。乗車券2,640円と特急料金です。\n"
               "・全但バスは交通系ICカードが使えません。運賃は降りるときに現金で、おつりは出ないので、小銭と千円札を用意してください（車内で両替できるのは小銭と千円札だけ）。\n"
               "・今日のバス代は、豊岡駅→玄武洞公園370円、玄武洞公園→出石740円、出石→豊岡駅630円の合計1,740円です。\n"
               "・バスは平日と土日祝で時刻が違います。お盆と年末年始は土日祝の時刻です。",
               "• This map is for the day after a night in Toyooka. Coming from Kyoto the evening before: the 17:28 Kinosaki 13 limited express (change at Fukuchiyama to the Konotori 17, Toyooka 19:56) or the 18:28 Kinosaki 15 (direct, 20:58). ¥2,640 fare plus the limited-express charge.\n"
               "• Zentan buses do not take IC cards. Pay in cash as you get off; no change is given, so carry coins and ¥1,000 notes (only coins and ¥1,000 notes can be changed on board).\n"
               "• Today’s bus fares: Toyooka Sta. → Genbudo-koen ¥370, Genbudo-koen → Izushi ¥740, Izushi → Toyooka Sta. ¥630, ¥1,740 in all.\n"
               "• Weekday and weekend/holiday bus times differ. During Obon and the New Year holidays the weekend timetable runs."),
        gmaps=[gm("JR豊岡駅", "JR Toyooka Station", 35.54369, 134.81390, "JR豊岡駅 兵庫県")],
        links=[ZBUS, link("info", "乗換案内（京都→豊岡、12月3日）", "Route planner: Kyoto → Toyooka (3 Dec)", q("京都", "豊岡(兵庫県)", D1, "17:00"))],
        rows=[row("bus", "豊岡駅→玄武洞公園 平日9:49、土日祝10:12（15分、370円・現金のみ）", "Toyooka Sta. → Genbudo-koen 9:49 weekdays, 10:12 weekends (15 min, ¥370, cash only)"),
              row("train", "前の日：京都17:28→豊岡19:56（福知山で乗り換え）、18:28→20:58", "Night before: Kyoto 17:28 → Toyooka 19:56 (change at Fukuchiyama), 18:28 → 20:58")],
        cash=True, caution=CASH_BUS, notices=[N_SNOW],
        tip=T("バスの時刻と運賃は全但バスの公式の時刻表（2026年11月1日改正）と運賃表、電車は乗換案内の2026年12月3日（木）・5日（土）のダイヤで確かめました。JRは2027年3月ごろにダイヤ改正があるはずです。写真は豊岡駅（雪の日と夜）。",
              "Bus times and fares from Zentan Bus’s official timetables (revised 1 Nov 2026) and fare tables; trains from a route planner for 3 and 5 December 2026. JR usually revises its timetable around March. Photos: Toyooka Station in snow and at night.")),

    genbudo=dict(
        name=T("玄武洞公園（げんぶどうこうえん）", "Genbudo Park"), kind=T("国の天然記念物（大人500円）", "Natural monument (¥500)"),
        blurb=T("溶岩が冷えて六角形の柱に割れた岩の崖。「玄武岩」という名前は、ここから付けられました。",
                "Cliffs of lava that cracked into hexagonal columns as it cooled. Basalt’s Japanese name, genbugan, comes from here."),
        lat=35.58798, lng=134.80426,
        pre=T("玄武洞公園のバス停の前が入口です。1時間あれば、洞をひととおり見て回れます。平日は11:08、土日祝は11:40の城崎出石直通便で出石へ。",
              "The entrance faces the Genbudo-koen bus stop. An hour is enough to see the caves. Then take the Kinosaki–Izushi direct bus at 11:08 on weekdays or 11:40 on weekends and holidays."),
        body=T("・約160万年前の噴火で流れた溶岩が、冷えるときに六角形の柱の形に割れてできた崖です。柱が縦にも横にも、曲がりながら並んでいます。\n"
               "・公園には玄武洞・青龍洞などいくつかの洞があり、すぐ近くまで歩いて行けます。おすすめは、柱の断面が蜂の巣のように見える場所を探すこと。下から見上げるより、少し離れて全体を見ると形がよく分かります。\n"
               "・ガイドと一緒に2つの洞を30分ほどで歩くこともできます（1名2,000円、事前に予約、ガイド料は現金のみ）。\n"
               "・入園料は大人500円、学生300円。2026年3月からクレジットカードと交通系ICなどの電子マネーも使えます。\n"
               "・円山川（まるやまがわ）の東岸にあります。川の向こうのJR玄武洞駅からは渡れないので、バスで来てください。",
               "• Lava from an eruption about 1.6 million years ago cracked into hexagonal columns as it cooled. The columns run upright, sideways and in curves.\n"
               "• The park has several caves, including Genbudo and Seiryudo, and you can walk right up to them. Look for spots where the column ends show as a honeycomb; stepping back to see a whole cliff shows the shapes best.\n"
               "• A guide can walk you round two caves in about 30 minutes (¥2,000 per guide, book ahead, guide fee cash only).\n"
               "• Admission ¥500 adults, ¥300 students. Since March 2026 credit cards and e-money including IC cards are accepted.\n"
               "• The park is on the east bank of the Maruyama River. You can’t cross from JR Genbudo Station on the other side, so come by bus."),
        gmaps=[gm("玄武洞公園", "Genbudo Park", 35.58798, 134.80426, "玄武洞公園 豊岡")],
        links=[link("official", "玄武洞公園", "Genbudo Park (Japanese)", U["genbudo"]),
               link("timetable", "城崎出石直通便の時刻表", "Kinosaki–Izushi direct bus timetable", U["tt_direct"])],
        rows=[row("hours", "9:00〜17:00（16:30以降は入れない）", "9:00–17:00 (no entry after 16:30)"),
              row("closed", "12/29〜1/3（2026年度は12/31・1/1だけ休み）、冬の臨時休園あり", "29 Dec–3 Jan (this winter only 31 Dec and 1 Jan), plus some winter days"),
              row("fee", "大人500円、学生300円（カード・電子マネー可）", "¥500 adults, ¥300 students (cards and e-money OK)"),
              row("bus", "玄武洞公園→出石 平日11:08、土日祝11:40（直通便、740円・現金のみ）", "Genbudo-koen → Izushi 11:08 weekdays, 11:40 weekends (direct bus, ¥740, cash only)")],
        notices=[N_GENBUDO_WINTER],
        tip=T("時間・料金・休園日・支払いは玄武洞公園の公式サイト、バスは全但バスの時刻表と運賃表で確かめました。写真は Wikimedia Commons。",
              "Hours, fees, closures and payment from Genbudo Park’s website; buses from Zentan Bus’s timetables and fare tables. Photos from Wikimedia Commons.")),

    kounotori=dict(
        name=T("コウノトリの郷公園（こうのとりのさとこうえん）", "Hyogo Park of the Oriental White Stork"), kind=T("公園（玄武洞のかわりの朝に）", "Park (instead of Genbudo)"),
        blurb=T("日本の空から一度いなくなったコウノトリを、ここで増やして空へ返しました。まわりの田んぼで、野生のコウノトリに会えることもあります。",
                "Storks that had vanished from Japan’s skies were bred here and set free again. You may see wild ones feeding in the rice fields around the park."),
        lat=35.55233, lng=134.85448,
        pre=T("玄武洞のかわりに、朝はこちらへ。豊岡駅9:30の全但バス（団地バス線）でコウノトリの郷公園9:45着（290円）。帰りは11:20のバスで豊岡駅11:35着。土日祝は12:00の直通便で出石12:30着、平日は12:50のバスで出石13:20着です。",
              "Come here in the morning instead of Genbudo. The 9:30 Zentan bus (Danchi line) from Toyooka Station reaches the park at 9:45 (¥290). Back on the 11:20 bus to Toyooka Station (11:35). On weekends and holidays the 12:00 direct bus reaches Izushi at 12:30; on weekdays the 12:50 bus arrives at 13:20."),
        body=T("・兵庫県立の公園です。人工繁殖で数を増やしたコウノトリを2005年に放鳥し、2025年6月には全国の野外のコウノトリが500羽を超えました（兵庫県の広報）。\n"
               "・公園の中で飼育しているコウノトリを見られます。となりの市立コウノトリ文化館では、野生に戻すまでの歩みをパネルや映像で紹介しています。\n"
               "・行き帰りのバスから、田んぼに立つ巣塔（すとう）や、えさを探す野生のコウノトリが見えることがあります。\n"
               "・自転車でも行けます。カバンストリートの貸自転車から片道15分ほど（Visit Kinosaki の案内）。\n"
               "・開園時間と休みは、公式サイトで確かめられませんでした（要確認。豊岡市の案内では文化館は月曜休館）。鳥の病気の対策で、見学の範囲が変わることもあるので、行く前に電話（0796-23-5666）で確かめると安心です。",
               "• A prefectural park. Storks bred here were released in 2005, and by June 2025 more than 500 were living wild across Japan (Hyogo Prefecture newsletter).\n"
               "• You can see storks kept in the park, and the city’s Stork Museum next door tells the story of the return to the wild with panels and film.\n"
               "• From the bus you may spot nesting towers in the paddies, or wild storks hunting for food.\n"
               "• You can also cycle: about 15 minutes each way from the bike rental on Caban Street (Visit Kinosaki).\n"
               "• Opening hours and closing days could not be confirmed on an official website (please check; a city leaflet gives the museum as closed on Mondays). Viewing areas can change during bird-disease precautions, so phone ahead (0796-23-5666)."),
        gmaps=[gm("兵庫県立コウノトリの郷公園", "Hyogo Park of the Oriental White Stork", 35.55233, 134.85448, "兵庫県立コウノトリの郷公園")],
        links=[link("info", "県民だより兵庫（コウノトリの郷公園）", "Hyogo Prefecture newsletter (Japanese)", U["stork_pref"]),
               link("info", "Visit Kinosaki（豊岡の町なかと自転車）", "Visit Kinosaki: a day in downtown Toyooka", U["vk_toyooka"]),
               link("timetable", "団地バス線の時刻表", "Danchi bus line timetable", U["tt_danchi"])],
        rows=[row("bus", "豊岡駅9:30→9:45、帰り11:20→豊岡駅11:35（290円・現金のみ）", "Toyooka Sta. 9:30 → 9:45, back 11:20 → 11:35 (¥290, cash only)"),
              row("hours", "要確認", "Please check")],
        verified=False, caution=T("開園時間・休みは要確認（文化館は月曜休館の案内）", "Hours and closing days unconfirmed (museum said to close Mondays)"),
        tip=T("バスは全但バスの団地バス線の時刻表（2025年4月1日改正のものが掲載されていました）と運賃表、公園のことは兵庫県の広報誌、自転車の時間は Visit Kinosaki で確かめました。写真は Wikimedia Commons。",
              "Buses from Zentan Bus’s Danchi line timetable (the posted one is dated 1 April 2025) and fare table; park facts from the Hyogo Prefecture newsletter; cycling time from Visit Kinosaki. Photos from Wikimedia Commons.")),

    soba=dict(
        name=T("出石皿そば（いずしさらそば）のお昼", "Lunch: Izushi sara-soba"), kind=T("お昼（店ごとに休みが違う）", "Lunch (each shop has its own closing day)"),
        blurb=T("小さな白い皿に少しずつ盛ったそば。出石の町には、そば屋が40軒ほどあります。",
                "Soba served a little at a time on small white plates. Izushi has around forty soba shops."),
        lat=35.46150, lng=134.87300,
        pre=T("出石のバス停（全但バス出石営業所）に、平日は12:05、土日祝は12:30に着きます。町のまん中の辰鼓楼まで歩いて5分。まずはお昼に。",
              "The bus reaches Izushi (Zentan Bus Izushi office) at 12:05 on weekdays and 12:30 on weekends and holidays. The Shinkoro clock tower in the centre is a 5-minute walk. Lunch first."),
        body=T("・出石焼の小皿に盛ったそばを、何皿も食べるのが出石皿そばです。薬味は玉子・とろろ・ねぎなど。\n"
               "・初めてなら「出石皿そば巡り」がおすすめです。巾着セット（2,000円・税別）に入った永楽通宝1枚で、1軒で1人前（3皿）。3軒で食べくらべができます。セットは辰鼓楼の近くの、いずし観光センターの中で売っています。\n"
               "・店ごとに時間と休みが違い、売り切れで早く閉まる店もあります。出石観光協会のそば屋一覧で、その日開いている店を見てから行くと安心です（たとえば、いずし堂本店は9:00〜17:00・年中無休）。\n"
               "・支払い方法は店ごとに違うので、現金も用意しておいてください。",
               "• Izushi sara-soba is soba on small Izushi-ware plates, eaten plate after plate, with egg, grated yam and spring onion on the side.\n"
               "• First time? The Izushi Sara-soba Meguri set is the one to get: a silk pouch (¥2,000 + tax) holding three old coins, each good for one serving (3 plates) at a shop, so you can compare three. It is sold in the Izushi Tourist Center near the clock tower.\n"
               "• Hours and closing days differ, and some shops close early when they sell out. Check the tourist association’s soba shop list for who is open that day (for example, Izushido Honten is open 9:00–17:00 every day).\n"
               "• Payment varies by shop, so bring cash as well."),
        gmaps=[gm("いずし観光センター（皿そば巡りのセット）", "Izushi Tourist Center (soba set)", 35.46191, 134.87391, "いずし観光センター 出石"),
               gm("全但バス 出石（バス停）", "Zentan Bus Izushi (bus stop)", 35.46066, 134.87184, "全但バス 出石営業所")],
        links=[link("official", "出石そば屋一覧（時間と休み）", "Izushi soba shop list (Japanese)", U["sobamap"], U["izushi_en"]),
               link("info", "出石皿そば巡り", "Izushi sara-soba meguri (Japanese)", U["sobameguri"])],
        rows=[row("fee", "皿そば巡り 巾着セット2,000円（税別、3軒で1人前ずつ）", "Soba-meguri set ¥2,000 + tax (one serving at each of 3 shops)"),
              row("hours", "店ごとに違う（観光協会の一覧で確認）", "Varies by shop (see the association’s list)")],
        tip=T("皿そば巡りのセットと、店ごとの時間と休みは但馬國出石観光協会の公式サイトで確かめました。写真は Wikimedia Commons。",
              "The soba set and each shop’s hours from the Izushi tourist association’s official site. Photos from Wikimedia Commons.")),

    izushi=dict(
        name=T("辰鼓楼（しんころう）と出石の城下町", "Shinkoro clock tower and the castle town"), kind=T("町歩き", "Town walk"),
        blurb=T("「但馬の小京都」と呼ばれる城下町。まん中に、石垣の上の時計台・辰鼓楼が立っています。",
                "A castle town known as the “little Kyoto of Tajima”, with the Shinkoro clock tower on its stone base at the centre."),
        lat=35.46216, lng=134.87434,
        pre=T("お昼のあと、辰鼓楼のまわりを歩きます。通りは碁盤の目で、どこからでも時計台が目印になります。",
              "After lunch, walk around the clock tower. The streets form a grid, and the tower is always in sight."),
        body=T("・辰鼓楼は、町のまん中の石垣の上に立つ時計台です。石垣の下を水路が流れています。\n"
               "・出石家老屋敷は、江戸時代の上級武士の屋敷です。9:30〜17:00（最終入館16:30）、水曜休み、大人200円。\n"
               "・土壁の酒蔵や、格子の町家が並ぶ通りもあります。いずし観光センター（8:30〜17:00、年中無休）は、おみやげとトイレ休憩に。\n"
               "・町は小さいので、出石城跡と永楽館まで、ぜんぶ歩いて回れます。",
               "• Shinkoro is the clock tower on a stone base in the middle of town, with a channel of water running below the wall.\n"
               "• Izushi Karo Yashiki is the house of a senior samurai from the Edo period: 9:30–17:00 (last entry 16:30), closed Wednesdays, ¥200 adults.\n"
               "• Look out for the mud-walled sake brewery and streets of lattice-fronted townhouses. The Izushi Tourist Center (8:30–17:00, open daily) is good for souvenirs and a toilet break.\n"
               "• The town is small; you can walk everywhere, including the castle ruins and Eirakukan."),
        gmaps=[gm("辰鼓楼", "Shinkoro clock tower", 35.46216, 134.87434, "辰鼓楼 出石"),
               gm("出石家老屋敷", "Izushi Karo Yashiki", 35.46184, 134.87321, "出石家老屋敷")],
        links=[link("official", "但馬國出石観光協会", "Izushi tourist association", U["izushi"], U["izushi_en"]),
               link("info", "出石家老屋敷", "Izushi Karo Yashiki (Japanese)", U["karou"])],
        rows=[row("fee", "町歩きは無料。家老屋敷 大人200円", "Town walk free; Karo Yashiki ¥200"),
              row("closed", "家老屋敷は水曜休み", "Karo Yashiki closed Wednesdays")],
        tip=T("家老屋敷と観光センターの時間・料金は但馬國出石観光協会の公式サイトで確かめました。写真は Wikimedia Commons。",
              "Karo Yashiki and tourist centre details from the Izushi tourist association’s official site. Photos from Wikimedia Commons.")),

    castle=dict(
        name=T("出石城跡（いずしじょうあと）と有子山稲荷神社", "Izushi Castle ruins and Ariko-yama Inari Shrine"), kind=T("城跡・神社（無料）", "Castle ruins and shrine (free)"),
        blurb=T("石垣と白い隅櫓（すみやぐら）の城跡。その上へ、赤い鳥居が並ぶ石段が続きます。",
                "Stone walls and a white corner turret, with a stairway of red torii climbing above them."),
        lat=35.46042, lng=134.87454,
        pre=T("辰鼓楼から南へ歩いてすぐ。石段は上まで登ると息が切れるので、ゆっくり。",
              "A short walk south of the clock tower. The steps are steep; take them slowly."),
        body=T("・お堀にかかる橋を渡ると、石垣と隅櫓が見えてきます。城跡は公園になっていて、自由に歩けます。\n"
               "・石垣の上から、赤い鳥居の続く石段が有子山稲荷神社へ上がっています。上からは、出石の町の瓦屋根が見渡せます。\n"
               "・石段はぬれているとすべりやすいので、雨や雪の日は足もとに気をつけて。",
               "• Cross the bridge over the moat and the walls and corner turret come into view. The ruins are a park you can wander freely.\n"
               "• From the top of the walls, a stairway lined with red torii climbs to Ariko-yama Inari Shrine. From the top you look out over Izushi’s tiled roofs.\n"
               "• The steps get slippery when wet; take care in rain or snow."),
        gmaps=[gm("出石城跡", "Izushi Castle ruins", 35.46042, 134.87454, "出石城跡")],
        links=[link("official", "但馬國出石観光協会", "Izushi tourist association", U["izushi"], U["izushi_en"])],
        rows=[row("fee", "無料", "Free")],
        tip=T("写真は Wikimedia Commons。", "Photos from Wikimedia Commons.")),

    eirakukan=dict(
        name=T("出石永楽館（いずしえいらくかん）", "Izushi Eirakukan theatre"), kind=T("明治の芝居小屋（木曜休み）", "Meiji-era playhouse (closed Thursdays)"),
        blurb=T("明治に建てられた芝居小屋。畳の客席、花道、舞台の下の「奈落」まで見学できます。",
                "A playhouse built in the Meiji era. You can see the tatami seating, the runway stage and the trapdoor room under the stage."),
        lat=35.46191, lng=134.87157,
        pre=T("城跡から歩いて5分ほど。見学のあとは、出石のバス停からすぐです。15:33のバスで豊岡へ（豊岡駅16:08着、630円）。次は16:05発（16:30着）。",
              "About 5 minutes’ walk from the castle ruins, and right by the Izushi bus stop. Take the 15:33 bus to Toyooka (Toyooka Station 16:08, ¥630); the next is 16:05 (16:30)."),
        body=T("・近畿地方に今も残る、ただ一つの大衆芝居小屋です（出石観光協会）。いまも公演が行われています。\n"
               "・公演のない日は、館内を見学できます。客席から見上げる天井の看板、舞台の裏、回り舞台を回す「奈落」まで入れます。\n"
               "・見学は9:30〜17:00（最終入館16:30）、木曜休み。入館料は公式サイトで確かめられませんでした（要確認）。\n"
               "・木曜で入れない日は、そのぶん家老屋敷や町歩きをゆっくりどうぞ。",
               "• The only surviving popular playhouse in the Kinki region (Izushi tourist association), and still used for performances.\n"
               "• When there is no show you can tour the inside: the painted signboards over the seats, backstage, and the pit below where the revolving stage was turned by hand.\n"
               "• Open for visits 9:30–17:00 (last entry 16:30), closed Thursdays. The admission fee could not be confirmed on an official site (please check).\n"
               "• On Thursdays, spend the time at Karo Yashiki and in the streets instead."),
        gmaps=[gm("出石永楽館", "Izushi Eirakukan", 35.46191, 134.87157, "出石永楽館")],
        links=[link("info", "出石皿そば巡り（永楽館などの時間）", "Izushi soba meguri page (hours of Eirakukan etc., Japanese)", U["sobameguri"]),
               link("timetable", "豊岡出石線の時刻表", "Toyooka–Izushi bus timetable", U["tt_izushi"])],
        rows=[row("hours", "9:30〜17:00（最終入館16:30）", "9:30–17:00 (last entry 16:30)"),
              row("closed", "木曜", "Thursdays"),
              row("fee", "要確認", "Please check"),
              row("bus", "出石→豊岡駅 15:33→16:08、16:05→16:30、17:30→18:00（毎日、630円・現金のみ）", "Izushi → Toyooka Sta. 15:33→16:08, 16:05→16:30, 17:30→18:00 (daily, ¥630, cash only)")],
        caution=T("木曜休み", "Closed Thursdays"),
        tip=T("見学の時間と休みは但馬國出石観光協会の公式サイト（皿そば巡りの特典の案内）、バスは全但バスの時刻表で確かめました。入館料は確かめられませんでした。写真は Wikimedia Commons。",
              "Visiting hours and closing day from the Izushi tourist association’s site; buses from Zentan Bus’s timetable. Admission fee unconfirmed. Photos from Wikimedia Commons.")),

    caban=dict(
        name=T("カバンストリート（宵田商店街）", "Caban Street (Yoida shopping street)"), kind=T("かばんの店が並ぶ通り", "Street of bag shops"),
        blurb=T("柳で編んだ行李（こうり）から始まった、かばんの町・豊岡。かばんの店や工房が並ぶ通りです。",
                "Toyooka has made bags since the days of willow baskets. This street is lined with bag shops and workshops."),
        lat=35.54262, lng=134.82388,
        pre=T("豊岡駅に着いたら、駅前から東へのびるアーケードの通り（大開通り）を歩いて12分ほど。店は夕方に閉まるので、まっすぐこちらへ。",
              "From Toyooka Station walk east along the covered Daikai street, about 12 minutes. The shops close in the early evening, so come straight here."),
        body=T("・豊岡は、柳で編んだ行李から続く、日本有数のかばんの産地です。\n"
               "・Toyooka Kaban Artisan Avenue には、豊岡のかばんのブランドがいちばん多く並び、上の階はかばん職人を育てる学校です。11:00〜17:30、水曜休み。\n"
               "・通りには、かばんの形のお菓子を出すカフェや、自転車を貸す店もあります。\n"
               "・水曜は閉まっている店が多いので、その日はふれあい公設市場を先に。",
               "• Toyooka is one of Japan’s main bag-making towns, a craft that grew out of willow baskets.\n"
               "• Toyooka Kaban Artisan Avenue has the widest choice of Toyooka-made bags, with a bag-making school upstairs. 11:00–17:30, closed Wednesdays.\n"
               "• You’ll also find cafés with bag-shaped sweets and a bike rental shop along the street.\n"
               "• Many shops are shut on Wednesdays, so on that day head to the Fureai market first."),
        gmaps=[gm("Toyooka Kaban Artisan Avenue", "Toyooka Kaban Artisan Avenue", 35.54281, 134.82398, "Toyooka Kaban Artisan Avenue")],
        links=[link("info", "Visit Kinosaki（Toyooka Kaban Artisan Avenue）", "Visit Kinosaki: Toyooka Kaban Artisan Avenue", U["vk_caban"]),
               link("info", "Visit Kinosaki（豊岡の町なかの1日）", "Visit Kinosaki: a day in downtown Toyooka", U["vk_toyooka"])],
        rows=[row("hours", "Artisan Avenue 11:00〜17:30", "Artisan Avenue 11:00–17:30"),
              row("closed", "Artisan Avenue は水曜", "Artisan Avenue: Wednesdays")],
        caution=T("水曜は閉まる店が多い", "Many shops closed on Wednesdays"),
        tip=T("店の時間と休みは豊岡の公式観光サイト Visit Kinosaki で確かめました。写真は Wikimedia Commons。",
              "Shop hours from Visit Kinosaki, the official Toyooka tourism site. Photos from Wikimedia Commons.")),

    market=dict(
        name=T("ふれあい公設市場と晩ごはん（Hostel Act）", "The Fureai market, dinner and Hostel Act"), kind=T("夜の市場・泊まるならここ", "Evening market, and where to stay"),
        blurb=T("のれんと提灯が並ぶ、木造アーケードの市場。泊まるなら、この中のゲストハウス Hostel Act がおすすめです。",
                "A wooden arcade market lined with shop curtains and lanterns. To stay the night, Hostel Act, a guesthouse inside it, is the one to choose."),
        lat=35.54360, lng=134.81892,
        pre=T("カバンストリートから歩いて6分ほど。日が暮れて、市場の通りに明かりが入るころに。",
              "About 6 minutes’ walk from Caban Street. Come as the lights come on along the market lane."),
        body=T("・ふれあい公設市場は、昭和のはじめにできた木造アーケードの市場です。細い通りを歩くと、昔の町にもどったような気分になります。\n"
               "・晩ごはんは、駅からカバンストリートのあたりへ。カバンストリートと交わる通りに居酒屋が多く、夜遅くまで開いています（Visit Kinosaki）。\n"
               "・Hostel Act は市場の中ほど、豊岡駅から歩いて6分。2階が客室で、5人の相部屋（ドミトリー）と畳の個室が2部屋、1階に共用のリビングとキッチン、シャワー。ドミトリーは1ベッド4,400円、個室Aは1人5,900円から、個室Bは2人12,100円から（素泊まり・税込）。\n"
               "・チェックインは15時から。22時以降は夜間受付で追加料金がかかります。\n"
               "・1階の「もりめ食堂」は2026年末まで臨時休業中です。\n"
               "・豊岡は城崎温泉まで電車で約12分、天橋立まで京都丹後鉄道で1時間15〜25分。何泊かして、毎日ちがう場所へ出かける拠点にちょうどいい町です（丹後・但馬のページ）。",
               "• The Fureai public market is a wooden arcade from the early Showa era. Walking its narrow lane feels like stepping back in time.\n"
               "• For dinner, head between the station and Caban Street. Izakaya cluster on the street that crosses Caban Street, and many stay open late (Visit Kinosaki).\n"
               "• Hostel Act sits halfway along the market, 6 minutes’ walk from Toyooka Station. Rooms are upstairs: a five-bed dorm and two tatami private rooms, with a shared living room, kitchen and showers downstairs. Dorm ¥4,400 per bed; private room A from ¥5,900 for one; room B from ¥12,100 for two (room only, tax included).\n"
               "• Check-in from 15:00; arriving after 22:00 costs extra.\n"
               "• Morime Shokudo on the ground floor is closed until the end of 2026.\n"
               "• Toyooka is about 12 minutes by train from Kinosaki Onsen and 1 h 15–25 min from Amanohashidate on the Kyoto Tango Railway: a good base for a few nights, going somewhere different each day (see the Tango & Tajima page)."),
        gmaps=[gm("ふれあい公設市場", "Fureai public market", 35.54360, 134.81892, "ふれあい公設市場 豊岡"),
               gm("Hostel Act", "Hostel Act", 35.54360, 134.81892, "Hostel Act 豊岡")],
        links=[link("official", "Hostel Act（部屋と料金）", "Hostel Act: rooms and rates", U["hostelact_room"]),
               link("official", "Hostel Act（予約）", "Hostel Act: booking", U["hostelact_booking"]),
               link("info", "丹後・但馬のページ（泊まって回る）", "Tango & Tajima page (staying a few nights)", U["tango"])],
        rows=[row("fee", "Hostel Act ドミトリー1ベッド4,400円、個室A 1人5,900円から（素泊まり）", "Hostel Act dorm ¥4,400 per bed; private room A from ¥5,900 (room only)"),
              row("hours", "Hostel Act チェックイン15:00〜（22時以降は追加料金）", "Hostel Act check-in from 15:00 (extra after 22:00)"),
              row("closed", "もりめ食堂は2026年末まで休業", "Morime Shokudo closed until end of 2026", until="2026-12-31")],
        tip=T("Hostel Act の料金・チェックイン・食堂の休業は公式サイトで2026年11月20日に、居酒屋のことは Visit Kinosaki で確かめました。写真は市場の通り、Hostel Act の看板と入口、畳の個室。",
              "Hostel Act rates, check-in and the café closure from its website (20 Nov 2026); izakaya from Visit Kinosaki. Photos: the market lane, Hostel Act’s sign and entrance, and a tatami room.")),

    kinosaki=dict(
        name=T("夜の城崎温泉で外湯（足をのばすなら）", "Evening baths in Kinosaki Onsen (optional)"), kind=T("温泉街（外湯 800円・タトゥー可）", "Hot-spring town (¥800 a bath, tattoos OK)"),
        blurb=T("電車で12分。柳並木に明かりが入った夜の温泉街で、外湯をひとつ、ふたつ。",
                "Twelve minutes by train. Soak in a public bath or two as the willow-lined streets light up."),
        lat=35.62618, lng=134.80954,
        pre=T("カバンストリートのあと、ふれあい公設市場の通りを抜けて駅へ。豊岡駅18:40の電車で城崎温泉18:52着（200円）。17:10ごろにカバンストリートを出れば、17:29の電車（17:40着）にも乗れます。外湯に入って晩ごはんも城崎で。帰りは城崎温泉21:33の最終で豊岡21:47着（その前は19:42発）。",
              "After Caban Street, wander through the Fureai market to the station and take the 18:40 train from Toyooka to Kinosaki Onsen (18:52, ¥200). Leave Caban Street by about 17:10 and you can catch the 17:29 instead (17:40). Bathe and have dinner there. The last train back leaves Kinosaki at 21:33 (Toyooka 21:47); the one before is 19:42."),
        body=T("・外湯は1か所800円。2か所入るなら、1日券「ゆめぱ」（1,500円）が得です。\n"
               "・タトゥーがあっても、どの外湯にも入れます（城崎の公式観光サイト Visit Kinosaki の案内）。\n"
               "・外湯は曜日ごとに休みます：月曜＝地蔵湯、火曜＝鴻の湯、水曜＝一の湯・まんだら湯、木曜＝御所の湯・柳湯。\n"
               "・城崎から豊岡への電車は21:33が最終です。乗り遅れないように。\n"
               "・昼の城崎は、京都から日帰りの「城崎温泉」のマップで詳しく案内しています。",
               "• A bath costs ¥800; if you’ll try two, the Yumepa day pass (¥1,500) is cheaper.\n"
               "• Tattoos are fine at every public bath (Visit Kinosaki, the official tourism site).\n"
               "• Each bath closes one day a week: Mon Jizo-yu, Tue Kou-no-yu, Wed Ichi-no-yu and Mandara-yu, Thu Gosho-no-yu and Yanagi-yu.\n"
               "• The 21:33 is the last train from Kinosaki to Toyooka. Don’t miss it.\n"
               "• For Kinosaki by day, see the Kinosaki Onsen day-trip map."),
        gmaps=[gm("JR城崎温泉駅", "JR Kinosaki Onsen Station", 35.62375, 134.81342, "JR城崎温泉駅"),
               gm("一の湯", "Ichi-no-yu", 35.62618, 134.80954, "城崎温泉 一の湯")],
        links=[link("info", "城崎温泉のマップ（京都から日帰り）", "Kinosaki Onsen route map", U["kinosaki_map"]),
               link("official", "城崎温泉観光協会（外湯）", "Kinosaki Onsen tourist association (baths)", U["kinosaki_spa"]),
               link("info", "Visit Kinosaki（タトゥーの案内。英語）", "Visit Kinosaki: tattoos at the baths", U["vk_tattoo"])],
        rows=[row("train", "豊岡18:40→城崎温泉18:52、帰り城崎温泉21:33（最終）→豊岡21:47（200円）", "Toyooka 18:40 → Kinosaki Onsen 18:52; back 21:33 (last) → 21:47 (¥200)"),
              row("fee", "外湯1か所800円、1日券「ゆめぱ」1,500円", "¥800 per bath; Yumepa day pass ¥1,500")],
        caution=T("城崎→豊岡の最終は21:33", "Last train Kinosaki → Toyooka 21:33"),
        tip=T("電車は乗換案内の2026年12月3日・5日のダイヤ、外湯の料金・休み・タトゥーは城崎温泉のマップで確かめた内容（城崎温泉観光協会と Visit Kinosaki）です。写真は城崎温泉の夜と一の湯。",
              "Trains from a route planner (3 and 5 Dec 2026); bath fees, closing days and the tattoo policy as checked for the Kinosaki map (Kinosaki tourist association and Visit Kinosaki). Photos: Kinosaki at night and Ichi-no-yu.")),

    takeno=dict(
        name=T("竹野浜（たけのはま。夏に）", "Takeno beach (in summer)"), kind=T("海水浴場（出石のかわりに）", "Beach (instead of Izushi)"),
        blurb=T("透明な海と白い砂浜。夏の日は、出石のかわりに、ここで泳ぐ1日もおすすめです。",
                "Clear water and white sand. On a summer day, swapping Izushi for a swim here is a fine choice."),
        lat=35.66011, lng=134.76510,
        pre=T("出石のかわりに。豊岡駅10:56の電車で竹野11:19着（330円）、駅から浜まで歩いて20分ほど。帰りは竹野16:06（豊岡16:32着）か16:52（17:15着）。",
              "Instead of Izushi. The 10:56 train from Toyooka reaches Takeno at 11:19 (¥330); the beach is about 20 minutes’ walk from the station. Back at 16:06 (Toyooka 16:32) or 16:52 (17:15)."),
        body=T("・日本の渚百選にも選ばれた浜です。浜の東に猫崎（ねこざき）半島の山が突き出し、港には漁船が並びます。\n"
               "・海水浴場が開くのは夏だけです。期間はその年の発表で確かめてください（要確認）。ほかの季節は、波の音を聞きながら静かに散歩できます。\n"
               "・竹野は城崎温泉のひとつ先の駅です。帰りに城崎で降りて、外湯に寄ることもできます。\n"
               "・玄武洞のバス（平日9:49発）と同じ日に回るなら、玄武洞公園から城崎温泉駅へバスで出て（平日12:07、土日祝12:32発）、城崎から電車で竹野へ。",
               "• One of Japan’s “100 best beaches”. The hills of the Nekozaki peninsula jut out to the east, and fishing boats line the harbour.\n"
               "• The beach is open for swimming in summer only; check that year’s dates (unconfirmed). Out of season it is a quiet walk with the sound of the waves.\n"
               "• Takeno is one stop past Kinosaki Onsen, so you can stop off for a bath on the way back.\n"
               "• To combine with Genbudo (bus 9:49 on weekdays), take the bus on from Genbudo-koen to Kinosaki Onsen Station (12:07 weekdays, 12:32 weekends) and the train from there."),
        gmaps=[gm("竹野浜", "Takeno beach", 35.66011, 134.76510, "竹野浜海水浴場"),
               gm("JR竹野駅", "JR Takeno Station", 35.64996, 134.75638, "JR竹野駅 豊岡")],
        links=[link("info", "乗換案内（豊岡→竹野、12月3日）", "Route planner: Toyooka → Takeno (3 Dec)", q("豊岡(兵庫県)", "竹野", D1, "10:30"))],
        rows=[row("train", "豊岡10:56→竹野11:19、帰り16:06→豊岡16:32、16:52→17:15（330円）", "Toyooka 10:56 → Takeno 11:19; back 16:06 → 16:32, 16:52 → 17:15 (¥330)"),
              row("hours", "海水浴は夏だけ（期間は要確認）", "Swimming in summer only (dates unconfirmed)")],
        caution=T("海水浴は夏だけ（期間は要確認）", "Swimming in summer only (dates unconfirmed)"),
        tip=T("電車は乗換案内の2026年12月3日・5日のダイヤで確かめました。夏のダイヤは違うことがあります。写真は2024年6月の竹野浜。",
              "Trains from a route planner (3 and 5 Dec 2026); summer timetables may differ. Photos: Takeno beach, June 2024.")),
)

TIMES = dict(
    station=(DEP, "豊岡駅9:49（土日祝10:12）", "Toyooka Sta. 9:49 (weekends 10:12)"),
    genbudo=(VIS, "10:04〜11:08（土日祝10:27〜11:40）", "10:04–11:08 (weekends 10:27–11:40)"),
    kounotori=(VIS, "9:45〜11:20（玄武洞のかわりに）", "9:45–11:20 (instead of Genbudo)"),
    soba=(VIS, "12:10〜13:00（土日祝12:35〜13:25）", "12:10–13:00 (weekends 12:35–13:25)"),
    izushi=(VIS, "13:00〜13:45（土日祝13:25〜14:05）", "13:00–13:45 (weekends 13:25–14:05)"),
    castle=(VIS, "13:45〜14:25（土日祝14:05〜14:40）", "13:45–14:25 (weekends 14:05–14:40)"),
    eirakukan=(VIS, "14:30〜15:25 → バス15:33", "14:30–15:25 → bus 15:33"),
    caban=(VIS, "16:20〜17:25", "16:20–17:25"),
    market=(VIS, "17:30〜21:30", "17:30–21:30"),
    kinosaki=(VIS, "18:52〜21:33（選んだとき）", "18:52–21:33 (if chosen)"),
    takeno=(VIS, "11:19〜16:06（夏、出石のかわりに）", "11:19–16:06 (summer, instead of Izushi)"),
)

ORDER = ["station", "genbudo", "kounotori", "soba", "izushi", "castle", "eirakukan", "caban", "market", "kinosaki", "takeno"]
DEFAULT = ["genbudo", "soba", "izushi", "castle", "eirakukan", "caban", "market"]


def spot(no, sid):
    b = S[sid]
    label, tja, ten = TIMES[sid]
    text = {}
    for l in ("ja", "en"):
        parts = [b["name"][l], b["pre"][l], b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": b["name"], "kind": b["kind"], "blurb": b["blurb"]}
    if b.get("caution"):
        out["caution"] = b["caution"]
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b["links"], notices=b.get("notices", []),
               info={"rows": b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED},
               photos=PHOTOS[sid])
    if b.get("verified") is False:
        out["info"]["verified"] = False
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


N = {k: i for i, k in enumerate(ORDER, 1)}
ns = lambda *ks: [N[k] for k in ks]
h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
IZ = ns("soba", "izushi", "castle", "eirakukan")
hints = [
    h("kounotori", {"any": ns("kounotori"), "andAny": ns("genbudo")},
      "朝はコウノトリの郷か玄武洞のどちらか1つです。両方を選ぶと時間が合いません。コウノトリの郷にするなら、玄武洞を外してください（帰りは11:20のバスで豊岡駅、土日祝は12:00の直通便、平日は12:50のバスで出石へ）。",
      "In the morning it’s either the stork park or Genbudo, not both. For the stork park, drop Genbudo (bus back 11:20, then the 12:00 direct bus to Izushi on weekends or the 12:50 bus on weekdays)."),
    h("genbudo", {"any": ns("genbudo"), "none": IZ},
      "出石へ行かない日は、玄武洞公園から城崎温泉駅へもバスで出られます（平日12:07、土日祝12:32発、330円）。豊岡駅へ戻るバスは平日13:11、毎日13:45。",
      "Not going to Izushi? Buses also run from Genbudo-koen on to Kinosaki Onsen Station (12:07 weekdays, 12:32 weekends, ¥330). Buses back to Toyooka Station: 13:11 weekdays, 13:45 daily."),
    h("takeno", {"any": ns("takeno"), "andAny": IZ},
      "竹野浜は出石と同じ日には回れません。竹野浜の日は、出石の4つ（皿そば・辰鼓楼・城跡・永楽館）を外してください。",
      "Takeno beach and Izushi don’t fit in one day. On a beach day, drop the four Izushi stops (soba, clock tower, castle ruins, Eirakukan)."),
    h("caban", {"any": ns("kinosaki")},
      "城崎へ行く日も、カバンストリートは閉まる17:30まで歩けます。そのあと市場の通りを抜けて豊岡駅へ（12分ほど）、18:40の電車に乗ります。",
      "Going on to Kinosaki: you can still browse Caban Street until it closes at 17:30, then walk through the market to the station (about 12 minutes) for the 18:40 train."),
    h("eirakukan", {"any": ns("eirakukan")},
      "永楽館は木曜休み。木曜は家老屋敷（水曜休み）と町歩きをゆっくりどうぞ。",
      "Eirakukan is closed on Thursdays; on Thursdays take your time at Karo Yashiki (closed Wednesdays) and in the streets."),
    h("market", {"any": ns("kinosaki")},
      "城崎へ行く日は、晩ごはんも城崎で。市場の通りへは、城崎21:33の最終で豊岡に戻ってから（21:47着、駅から歩いて6分）。",
      "On a Kinosaki evening, eat there too, and walk back through the market after the last train (Kinosaki 21:33, Toyooka 21:47, 6 minutes on foot)."),
]
sections = [
    {"first": 1, "last": N["kounotori"], "area": T("豊岡の朝", "Morning in Toyooka"), "title": T("バスで玄武洞へ（またはコウノトリの郷へ）", "By bus to Genbudo (or the stork park)")},
    {"first": N["soba"], "last": N["eirakukan"], "area": T("出石", "Izushi"), "title": T("皿そばのお昼と、時計台の城下町", "Sara-soba lunch and the clock-tower town")},
    {"first": N["caban"], "last": N["market"], "area": T("夕方と夜の豊岡", "Toyooka in the evening"), "title": T("かばんの通りと、のれんの市場", "Bag street and the lantern-lit market")},
    {"first": N["kinosaki"], "last": N["takeno"], "area": T("足をのばすなら", "If you want more"), "title": T("夜の城崎温泉、夏の竹野浜", "Kinosaki at night, Takeno beach in summer")},
]
picks = [N[k] for k in ORDER if k != "station"]
note = ("豊岡駅9:49（土日祝10:12）の全但バス→玄武洞公園→直通便11:08（土日祝11:40）→出石12:05（12:30）→皿そば→辰鼓楼→出石城跡→永楽館→"
        "出石15:33→豊岡駅16:08→カバンストリート→ふれあい公設市場で晩ごはん。コウノトリの郷・夜の城崎・夏の竹野浜は選んだときだけ。")
data = {
    "id": "toyooka", "course": "late",
    "_note": "豊岡と出石の1日（豊岡に泊まって。toyooka/ のページ専用。形は eizan-line.json と同じ）。" + note
             + "写真は豊岡駅・ふれあい公設市場・Hostel Act・竹野浜・城崎温泉がオーナーの写真、玄武洞・コウノトリの郷・出石・永楽館・カバンストリートは Wikimedia Commons（一覧は scripts/toyooka_web_photos.json）。"
             + "info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。このファイルは scripts/build_toyooka_data.py で作る（直接直さない）。",
    "sections": sections, "focus": {"first": 1, "last": N["market"]},
    "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。豊岡駅は自動で入る。",
             "defaultMode": "pick", "picks": picks, "defaultPicks": ns(*DEFAULT),
             "auto": {str(N["station"]): {"always": True}}, "hints": hints},
    "photoBase": "../images/toyooka/", "sources": SOURCES,
    "spots": [spot(i, k) for i, k in enumerate(ORDER, 1)],
}
with open(f"{R}/data/routes/toyooka.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote toyooka.json", [(s["no"], s["id"]) for s in data["spots"]], "default", data["plan"]["defaultPicks"])
