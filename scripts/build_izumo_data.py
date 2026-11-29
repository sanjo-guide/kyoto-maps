#!/usr/bin/env python3
"""出雲大社と稲佐の浜（izumo。松江から一畑電車で1日）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_izumo_data.py   （そのあと python3 scripts/sync_izumo.py）
- data/routes/izumo.json        … winter＝10〜2月。出雲大社 → お昼 → 古代出雲歴史博物館 → 旧大社駅 → 稲佐の浜の夕日（17時ごろ）→ 18時台の電車で松江へ
- data/routes/izumo-summer.json … summer＝3〜9月。午後の早いうちに稲佐の浜 → 16:20の電車で松江へ → 足湯 → 宍道湖の夕日（19時すぎ）
  （どちらも「選んで回る」で開く。旧大社駅は冬だけ最初から選んである）
- 起点は松江駅のまわりのホテル。バスで松江しんじ湖温泉駅へ出て、朝の急行「出雲大社号」（平日9:26・土日祝9:02）に乗る
- 一畑電車の「行きは左側の席」というコツは、公式に書かれていないので載せていない（公式の英語ページに「南に宍道湖」とあるので、湖が南側だとだけ書いた）
- 電車の時刻は一畑電車の駅時刻表（2025年4月1日改正）と乗換案内（2026年12月3日（木）・5日（土））。運賃も乗換案内と公式のきっぷの案内
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 写真：出雲はオーナーの写真がないので、ほとんど Wikimedia Commons（<spot>-w<番号>.jpg、一覧は scripts/izumo_web_photos.json）。
  松江しんじ湖温泉駅と宍道湖の夕日の一部はオーナーの写真（2024-09-09）
- 体験の話（行った・食べた）は書かず、おすすめとして中立に書く（2026-11-30 オーナーの決まり）。お店は出雲観光協会のページで時間を確かめたものだけ
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "izumo"
IMG = f"{R}/images/{ID}"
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
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/izumo_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, *ns: [f"{sid}-{n}.jpg" for n in ns]
PHOTOS = dict(
    ichibata=W("ichibata")[:1] + own("ichibata", 1) + W("ichibata")[1:],
    taishamae=W("taishamae"),
    taisha=W("taisha"),
    goen=W("goen"),
    museum=W("museum"),
    kyutaisha=W("kyutaisha"),
    inasa=W("inasa"),
    kaeri=W("taishamae")[1:3] + own("ichibata", 1),
    shinjiko=W("shinjiko")[:1] + own("shinjiko", 1, 2) + W("shinjiko")[1:] + own("shinjiko", 3),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
IB = "https://railway.ichibata.co.jp"
U = dict(
    tt_onsen=f"{IB}/wp-content/media/P20250401new_22_matsueshinjikoonsen.pdf",
    tt_taisha=f"{IB}/wp-content/media/P20250401new_26_izumotaishamae.pdf",
    tt_list=f"{IB}/operate/timetable/list/",
    free=f"{IB}/tichet/free/", izm_set=f"{IB}/tichet/izm/", en=f"{IB}/lang/en/",
    ichibataguchi=f"{IB}/operate/route/%e4%b8%80%e7%95%91%e5%8f%a3/",
    tabipass="https://matsue-bus.jp/otoku",
    taisha_time="https://izumooyashiro.or.jp/archives/news/12552",
    kaguraden="https://izumooyashiro.or.jp/precinct/keidai-index/kaguraden",
    ik_taisha="https://www.izumo-kankou.gr.jp/676",
    ik_inasa="https://www.izumo-kankou.gr.jp/213",
    ik_goen="https://www.izumo-kankou.gr.jp/spot/gurumet/4634",
    ik_center="https://www.izumo-kankou.gr.jp/spot/gurumet/327",
    ik_tawara="https://www.izumo-kankou.gr.jp/spot/gurumet/205",
    museum="https://www.izm.ed.jp/cms/cms.php?mode=v&id=103",
    museum_ex="https://www.izm.ed.jp/cms/cms.php?mode=v&id=14",
    kyutaisha="https://www.city.izumo.shimane.jp/www/contents/1774490872516/files/shiryo3.pdf",
    lake_yome="https://matsue-bus.jp/wp-content/uploads/2024/11/Lakeline1001-yome-english.pdf",
    art="https://www.shimane-art-museum.jp/visit/",
    sunset_km="https://www.kankou-matsue.jp/omoshiro/sunset/266",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s3312.html",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("松江駅→松江しんじ湖温泉駅（バス）土曜", q("松江", "松江しんじ湖温泉", D2, "08:15"), "松江駅8:25（一畑バス八雲線）→8:46、8:30（松江市営バス北循環線外回り）→8:46、250円"),
    ("松江駅→松江しんじ湖温泉駅（バス）平日", q("松江", "松江しんじ湖温泉", D1, "08:30"), "松江駅8:35（市営バス）→8:52、8:45（一畑バス）→9:06、250円"),
    ("一畑電車 松江しんじ湖温泉駅の時刻表（2025年4月1日改正）", U["tt_onsen"], "平日 9:26 急行（出雲大社前直通）、休日 9:02 急行（出雲大社前直通）。ほかは川跡で乗り換え"),
    ("松江しんじ湖温泉→出雲大社前 平日", q("松江しんじ湖温泉", "出雲大社前", D1, "08:50"), "9:26 急行出雲大社号→10:11、乗り換えなし、900円。8:57→（川跡乗り換え）→9:58"),
    ("松江しんじ湖温泉→出雲大社前 土曜", q("松江しんじ湖温泉", "出雲大社前", D2, "08:50"), "9:02 急行出雲大社号→9:53、乗り換えなし、900円。次は9:45→10:48"),
    ("一畑電車 出雲大社前駅の時刻表（2025年4月1日改正）", U["tt_taisha"], "平日 15:20・16:20・17:26・18:07・18:51…、休日 15:20・16:20・17:08・18:04・18:59…（松江しんじ湖温泉方面は川跡で乗り換え。一部は直通）"),
    ("出雲大社前→松江しんじ湖温泉 平日 夕方", q("出雲大社前", "松江しんじ湖温泉", D1, "16:15"), "16:20→17:26、17:26→18:27、18:07→19:10、18:51→19:52"),
    ("出雲大社前→松江しんじ湖温泉 土曜 夕方", q("出雲大社前", "松江しんじ湖温泉", D2, "16:15"), "16:20→17:24、17:08→18:10、18:04→19:05、18:59→20:00"),
    ("出雲大社前→松江しんじ湖温泉 最終", q("出雲大社前", "松江しんじ湖温泉", D1, "21:00", "l"), "平日 最終21:41→22:42。土曜（12/5）は20:49→21:50"),
    ("一畑電車 1日フリー乗車券（公式）", U["free"], "1,800円（大人）、販売当日のみ全区間乗り降り自由。出雲大社前・電鉄出雲市・川跡・雲州平田・松江しんじ湖温泉で発売"),
    ("一畑電車 古代出雲歴史博物館入場券＆フリーチケット（公式）", U["izm_set"], "1日フリー乗車券と常設展入場券（680円）のセット1,900円（大人のみ）。松江しんじ湖温泉駅・雲州平田駅・電鉄出雲市駅・川跡駅で発売"),
    ("一畑電車 英語ページ（公式）", U["en"], "北に山並み、南に宍道湖。出雲大社前駅は約80年前の洋風の駅舎でステンドグラス。松江しんじ湖温泉駅に足湯"),
    ("一畑口駅（公式）", U["ichibataguchi"], "平地でスイッチバックする運行形態"),
    ("松江・出雲 旅PASS 2Days（松江市交通局）", U["tabipass"], "一畑電車・一畑バス・松江市交通局が2日間乗り放題のデジタルチケット、大人3,500円（JRは使えない）"),
    ("出雲大社 参拝時間等について（公式、2026年5月3日）", U["taisha_time"], "参拝6:00〜19:00。御本殿より裏側の区域は16:30に閉鎖。素鵞社でお砂取りをする人は16:30までに。御札・御守・御朱印 8:30〜16:30"),
    ("出雲大社 神楽殿（公式）", U["kaguraden"], "大注連縄は長さ約13m・重さ5.2トン。正面破風にステンドグラス"),
    ("出雲大社（出雲観光協会）", U["ik_taisha"], "参拝6時〜19時、宝物殿8時半〜16時半、年中無休"),
    ("稲佐の浜（出雲観光協会）", U["ik_inasa"], "出雲大社の西、約1km"),
    ("ご縁横丁（出雲観光協会）", U["ik_goen"], "勢溜の向かい、9つの専門店。9:00〜18:00（3〜11月）、9:00〜17:00（12〜2月）、不定休（年2、3回）"),
    ("観光センターいずも（出雲観光協会）", U["ik_center"], "9:00〜16:40、年中無休。お食事処で出雲そば・出雲ぜんざい"),
    ("俵屋菓舗 神門店（出雲観光協会）", U["ik_tawara"], "8:00〜18:30、年中無休、明治31年創業、神門通り沿い"),
    ("島根県立古代出雲歴史博物館 開館時間・料金（公式）", U["museum"], "9:00〜18:00（11〜2月は9:00〜17:00）、最終入館は閉館30分前。毎月第1・第3火曜休館（2026/12/1・12/15）。常設展 一般680円"),
    ("島根県立古代出雲歴史博物館 常設展（公式）", U["museum_ex"], "中央ロビーに2000年に出雲大社境内で見つかった宇豆柱。テーマ別展示室：出雲大社と神々の国のまつり、出雲國風土記の世界、青銅器と金色の大刀"),
    ("旧大社駅（出雲市の資料、2026年1月）", U["kyutaisha"], "2026年4月15日に再開館。9:00〜16:30、毎週水曜休み（祝日なら直後の平日）、一般300円・小学生150円"),
    ("レイクライン 嫁ヶ島ルート（夕日の便、2024年10月1日改正）", U["lake_yome"], "松江しんじ湖温泉駅は松江駅発の25分後。5〜8月は17:55・18:25・19:05、3・4・9月は17:25・17:55・18:35に松江しんじ湖温泉駅、県立美術館はその11〜10分後"),
    ("日の入り 松江 2026年12月（国立天文台）", U["sun_dec"], "12/1 16:55、12/15 16:56、12/31 17:05"),
]]

N_MUSEUM = notice(
    "第1・第3火曜は休館", "Closed 1st and 3rd Tuesdays",
    "古代出雲歴史博物館は毎月第1・第3火曜が休みです（2026年12月は1日と15日）。",
    "The Museum of Ancient Izumo closes on the first and third Tuesday of each month (1 and 15 December 2026).",
    U["museum"], start="2026-11-30", to="2027-12-31")
N_KYU_WED = notice(
    "水曜は休み", "Closed Wednesdays",
    "旧大社駅は毎週水曜（祝日なら直後の平日）が休みです。",
    "The old Taisha Station is closed on Wednesdays (or the next weekday when Wednesday is a holiday).",
    U["kyutaisha"])

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    ichibata=dict(
        name=T("松江しんじ湖温泉駅から一畑電車（いちばたでんしゃ）", "The Ichibata train from Matsue Shinjiko Onsen"),
        kind=T("電車（出雲大社前まで45〜60分）", "Local train (45–60 min to Izumo Taisha-mae)"),
        blurb=T("宍道湖の北の岸を走る小さな私鉄。朝の急行「出雲大社号」なら、乗り換えなしで出雲大社前まで行けます。",
                "A small private line along the north shore of Lake Shinji. The morning express “Izumo Taisha-go” runs straight through to Izumo Taisha-mae."),
        lat=35.46737, lng=133.04604,
        body=T("・JR松江駅から松江しんじ湖温泉駅へは、駅前のバス（松江市営バス・一畑バス）で15〜20分、250円。どちらも交通系ICカードが使えます。\n"
               "・平日は9:26発の急行「出雲大社号」が出雲大社前まで直通で10:11着。土日祝は9:02発の急行で9:53着。ほかの時間は川跡（かわと）で乗り換えて約1時間です。片道900円。\n"
               "・一畑電車で交通系ICカードが使えるかは、公式サイトに書かれていません。松江しんじ湖温泉駅の券売機か窓口できっぷを買います。\n"
               "・1日フリー乗車券は1,800円（その日だけ全線乗り降り自由）。古代出雲歴史博物館の常設展の入場券とセットになった券は1,900円（大人だけ。松江しんじ湖温泉駅などで発売）。一畑電車・一畑バス・松江の市営バスに2日乗れる「松江・出雲 旅PASS 2Days」（3,500円、スマホの券。JRは使えません）もあります。\n"
               "・電車はしばらく宍道湖の北の岸を走ります（湖は南側）。途中の一畑口（いちばたぐち）で進行方向が変わります。\n"
               "・松江しんじ湖温泉駅には温泉の足湯があります（一畑電車の公式サイト）。帰りに寄れます。\n"
               "・写真は2枚目（松江しんじ湖温泉駅）が2024年9月、ほかは Wikimedia Commons（1・3枚目は2010年の電車）。",
               "• From JR Matsue Station to Matsue Shinjiko Onsen Station, take a city or Ichibata bus from outside the station: 15–20 minutes, ¥250. IC cards work on both.\n"
               "• On weekdays the 9:26 express “Izumo Taisha-go” runs straight to Izumo Taisha-mae, arriving 10:11; at weekends and on holidays the 9:02 express arrives 9:53. Other trains need a change at Kawato and take about an hour. ¥900 one way.\n"
               "• The Ichibata website doesn’t say whether IC cards work on the train; buy a ticket from the machine or the counter at Matsue Shinjiko Onsen.\n"
               "• A one-day pass is ¥1,800 (unlimited rides that day). A set with entry to the Museum of Ancient Izumo’s permanent exhibition costs ¥1,900 (adults only; sold at Matsue Shinjiko Onsen and other main stations). The “Matsue–Izumo Tabi PASS 2Days” (¥3,500, a phone ticket) covers the Ichibata train, Ichibata buses and Matsue city buses for two days (not JR).\n"
               "• For a while the train runs along the north shore of Lake Shinji, with the lake to the south. At Ichibataguchi the train reverses direction.\n"
               "• Matsue Shinjiko Onsen Station has a hot-spring footbath (Ichibata website): try it on the way back.\n"
               "• Photo 2 (Matsue Shinjiko Onsen Station) from September 2024; the others from Wikimedia Commons (1 and 3 show trains in 2010)."),
        gmaps=[gm("松江しんじ湖温泉駅", "Matsue Shinjiko Onsen Station", 35.46737, 133.04604, "松江しんじ湖温泉駅"),
               gm("JR松江駅（バスのりば）", "JR Matsue Station (buses)", 35.46420, 133.06290, "JR松江駅")],
        links=[link("timetable", "一畑電車 各駅時刻表", "Ichibata timetables (Japanese)", U["tt_list"]),
               link("official", "1日フリー乗車券", "One-day pass (Japanese)", U["free"]),
               link("official", "博物館とのセット券", "Museum set ticket (Japanese)", U["izm_set"]),
               link("info", "一畑電車（英語）", "Ichibata Electric Railway (English)", U["en"], U["en"])],
        rows=[row("train", "平日 9:26 急行 → 出雲大社前10:11、土日祝 9:02 急行 → 9:53（乗り換えなし）", "Weekdays 9:26 express → Izumo Taisha-mae 10:11; weekends/holidays 9:02 → 9:53 (direct)"),
              row("fee", "片道900円、1日フリー乗車券1,800円、博物館セット1,900円", "¥900 one way; one-day pass ¥1,800; museum set ¥1,900")],
        tip=T("時刻は一畑電車の駅時刻表（2025年4月1日改正）と乗換案内（2026年12月3日・5日）、きっぷは一畑電車の公式サイトで確かめました。",
              "Times from Ichibata’s station timetables (from 1 April 2025) and a route planner (3 and 5 December 2026); tickets from the Ichibata website.")),

    taishamae=dict(
        name=T("出雲大社前駅と神門通り（しんもんどおり）", "Izumo Taisha-mae Station and Shinmon-dori"), kind=T("駅・参道の通り", "Station and approach street"),
        blurb=T("ステンドグラスの窓がある洋風の駅舎。駅前から出雲大社の大鳥居まで、店の並ぶ神門通りを歩いて10分ほど。",
                "A Western-style station with stained-glass windows. From the station, walk about 10 minutes up shop-lined Shinmon-dori to the shrine’s big torii."),
        lat=35.39353, lng=132.68710,
        body=T("・駅舎は約80年前に建てられた洋風の建物で、ステンドグラスの光が待合室に入ります（一畑電車の公式サイト）。\n"
               "・駅前から北へ延びるのが神門通り。そば屋や和菓子の店が並び、突き当たりが出雲大社の勢溜（せいだまり）の大鳥居です。\n"
               "・帰りの電車の時刻を、ここで先に見ておくと安心です。\n"
               "・写真はすべて Wikimedia Commons。",
               "• The station was built about 80 years ago in a Western style, and light from its stained glass falls into the waiting room (Ichibata website).\n"
               "• Shinmon-dori runs north from the station, lined with soba shops and sweet shops, and ends at the shrine’s Seidamari torii.\n"
               "• Check the time of your train back while you’re here.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("出雲大社前駅", "Izumo Taisha-mae Station", 35.39353, 132.68710, "出雲大社前駅")],
        links=[link("info", "一畑電車（英語）", "Ichibata Electric Railway (English)", U["en"])],
        rows=[],
        tip=T("駅舎のことは一畑電車の公式サイト（英語ページ）で確かめました。", "Station details from the Ichibata website (English page).")),

    taisha=dict(
        name=T("出雲大社（いずもおおやしろ）", "Izumo Taisha"), kind=T("神社（参拝は無料）", "Shrine (free)"),
        caution=T("御本殿の裏側（素鵞社など）は16:30に閉まります", "The area behind the main hall (incl. Soga-no-yashiro) closes at 16:30"),
        blurb=T("縁結びの神様、大国主大神（おおくにぬしのおおかみ）をまつる神社。写真でよく見る大しめ縄は、拝殿ではなく神楽殿にあります。",
                "The shrine of Okuninushi, the god of good matches. The giant straw rope in all the photos hangs not at the worship hall but at the Kagura-den."),
        lat=35.40121, lng=132.68551,
        body=T("・勢溜（せいだまり）の大鳥居から松の参道を下り、銅の鳥居をくぐると拝殿。その奥が国宝の御本殿です。お参りは「二礼四拍手一礼」。手を4回打つのが出雲大社の作法です。松の参道は根を守るため、真ん中を歩けません。\n"
               "・大しめ縄は、拝殿から西へ歩いて3分ほどの神楽殿（かぐらでん）。長さ約13m、重さ5.2トン。正面の破風にはステンドグラスも使われています（公式サイト）。\n"
               "・御本殿のすぐ後ろの素鵞社（そがのやしろ）は、御本殿の裏の区域にあり、16:30に閉まります。\n"
               "・参拝は6:00〜19:00、無料。御札・御守・御朱印は8:30〜16:30。宝物殿（神祜殿）は8:30〜16:30（料金は要確認）。\n"
               "・旧暦10月の神在祭（かみありさい）のころ（11月ごろ）はとても混みます。\n"
               "・写真はすべて Wikimedia Commons。",
               "• From the Seidamari torii, follow the pine-lined approach down and through the bronze torii to the worship hall; the National Treasure main hall stands behind it. Pray the Izumo way: bow twice, clap four times, bow once. On the pine approach the centre is closed to protect the roots.\n"
               "• The giant rope is at the Kagura-den, about 3 minutes’ walk west of the worship hall: about 13 m long and 5.2 tonnes. The gable above it even has stained glass (official site).\n"
               "• Soga-no-yashiro, right behind the main hall, is in the rear area that closes at 16:30.\n"
               "• Open 6:00–19:00, free. Amulets and goshuin 8:30–16:30. Treasure hall (Shinko-den) 8:30–16:30 (fee: please check).\n"
               "• Around the Kamiari Festival in the 10th lunar month (about November) it gets very crowded.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("出雲大社 拝殿", "Izumo Taisha worship hall", 35.40121, 132.68551, "出雲大社"),
               gm("出雲大社 神楽殿", "Izumo Taisha Kagura-den", 35.40153, 132.68443, "出雲大社 神楽殿")],
        links=[link("official", "出雲大社 参拝時間", "Izumo Taisha visiting hours (Japanese)", U["taisha_time"]),
               link("official", "神楽殿", "Kagura-den (Japanese)", U["kaguraden"])],
        rows=[row("hours", "参拝6:00〜19:00（御本殿の裏の区域は16:30まで）", "6:00–19:00 (area behind the main hall until 16:30)"),
              row("fee", "無料", "Free")],
        tip=T("参拝時間と神楽殿は出雲大社の公式サイト、宝物殿の時間は出雲観光協会で確かめました。宝物殿の料金は確かめられませんでした。",
              "Hours and the Kagura-den from the Izumo Taisha website; treasure-hall hours from the Izumo Tourism Association. The treasure-hall fee could not be confirmed.")),

    goen=dict(
        name=T("お昼：割子そばとぜんざい（大鳥居の前）", "Lunch: warigo soba and zenzai (by the big torii)"), kind=T("お昼・甘いもの", "Lunch and sweets"),
        caution=T("ご縁横丁は12〜2月は17:00まで", "Goen Yokocho closes at 17:00 Dec–Feb"),
        blurb=T("出雲そばは、丸い器に分けて盛ったそばに、つゆを直接かけて食べる「割子（わりご）そば」。食後は小豆の「ぜんざい」を。",
                "Izumo soba comes as warigo soba, in stacked round dishes with the sauce poured straight on. Follow it with zenzai, sweet azuki soup."),
        lat=35.39690, lng=132.68570,
        body=T("・ご縁横丁（勢溜の大鳥居の向かい）：出雲そば、ぜんざい餅、鯖寿司などの9つの店が並びます。9:00〜18:00（3〜11月）、9:00〜17:00（12〜2月）、休みは年に2〜3回（出雲観光協会）。\n"
               "・観光センターいずも（大鳥居の東）のお食事処でも、出雲そばと出雲ぜんざい。9:00〜16:40、年中無休（出雲観光協会）。\n"
               "・神門通りの俵屋菓舗 神門店は、明治31年創業の和菓子の店。8:00〜18:30、年中無休（出雲観光協会）。\n"
               "・写真は出雲そばとぜんざいの例で、ここの店の写真ではありません（Wikimedia Commons）。",
               "• Goen Yokocho (opposite the Seidamari torii) has nine shops selling Izumo soba, zenzai mochi, mackerel sushi and more. 9:00–18:00 (March–November), 9:00–17:00 (December–February), closed only two or three days a year (Izumo Tourism Association).\n"
               "• The restaurant at the Izumo Kanko Center, east of the torii, also serves Izumo soba and zenzai: 9:00–16:40, open every day (Izumo Tourism Association).\n"
               "• On Shinmon-dori, Tawaraya Kaho (founded 1898) sells Japanese sweets: 8:00–18:30, open every day (Izumo Tourism Association).\n"
               "• The photos show Izumo soba and zenzai in general, not these shops (Wikimedia Commons)."),
        gmaps=[gm("ご縁横丁", "Goen Yokocho", 35.39690, 132.68570, "ご縁横丁 出雲大社"),
               gm("観光センターいずも", "Izumo Kanko Center", 35.39760, 132.68700, "観光センターいずも"),
               gm("俵屋菓舗 神門店", "Tawaraya Kaho, Shinmon", 35.39520, 132.68650, "俵屋菓舗 神門店")],
        links=[link("info", "ご縁横丁（出雲観光協会）", "Goen Yokocho (Izumo Tourism Association, Japanese)", U["ik_goen"]),
               link("info", "観光センターいずも（出雲観光協会）", "Izumo Kanko Center (Japanese)", U["ik_center"])],
        rows=[row("hours", "ご縁横丁 9:00〜17:00（12〜2月）・18:00（3〜11月）、観光センターいずも 9:00〜16:40", "Goen Yokocho 9:00–17:00 (Dec–Feb) / 18:00 (Mar–Nov); Izumo Kanko Center 9:00–16:40")],
        tip=T("時間・休みは出雲観光協会の案内で確かめました。値段は載っていなかったので書いていません。",
              "Hours and closing days from the Izumo Tourism Association. Prices aren’t listed there, so none are given.")),

    museum=dict(
        name=T("島根県立古代出雲歴史博物館", "Shimane Museum of Ancient Izumo"), kind=T("博物館（常設展680円）", "Museum (permanent exhibition ¥680)"),
        caution=T("第1・第3火曜は休み。11〜2月は17:00まで（入館16:30まで）", "Closed 1st and 3rd Tuesdays. Until 17:00 Nov–Feb (last entry 16:30)"),
        blurb=T("出雲大社の境内で2000年に見つかった、杉の大木を3本束ねた柱「宇豆柱（うづばしら）」。昔の本殿の大きさが分かります。",
                "The Uzubashira, a giant pillar found in the shrine grounds in 2000, gives a sense of how huge the ancient main hall was."),
        lat=35.39878, lng=132.68856,
        body=T("・出雲大社のすぐ東隣。中央ロビーに宇豆柱、展示室には「出雲大社と神々の国のまつり」「出雲國風土記の世界」「青銅器と金色の大刀」など（公式サイト）。\n"
               "・常設展は一般680円。一畑電車の1日フリー乗車券とのセット券（1,900円）なら、こちらも入れます。\n"
               "・9:00〜18:00（11〜2月は9:00〜17:00）、入館は閉館の30分前まで。毎月第1・第3火曜が休み。\n"
               "・写真はすべて Wikimedia Commons。",
               "• Right next to the shrine on the east side. The Uzubashira stands in the central lobby, and the galleries cover Izumo Taisha and its festivals, the ancient Izumo-no-kuni Fudoki, and bronze ware and gilded swords (official site).\n"
               "• Permanent exhibition ¥680. The ¥1,900 set with the Ichibata one-day pass includes entry.\n"
               "• 9:00–18:00 (9:00–17:00 November–February), last entry 30 minutes before closing. Closed on the first and third Tuesday of each month.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("島根県立古代出雲歴史博物館", "Shimane Museum of Ancient Izumo", 35.39878, 132.68856, "島根県立古代出雲歴史博物館")],
        links=[link("official", "開館時間・料金", "Hours and admission (Japanese)", U["museum"]),
               link("official", "常設展", "Permanent exhibition (Japanese)", U["museum_ex"])],
        rows=[row("hours", "9:00〜18:00（11〜2月は17:00まで）、入館は30分前まで", "9:00–18:00 (until 17:00 Nov–Feb); last entry 30 min before"),
              row("fee", "常設展 一般680円", "Permanent exhibition ¥680"),
              row("closed", "毎月第1・第3火曜", "1st and 3rd Tuesday of each month")],
        notices=[N_MUSEUM],
        tip=T("時間・料金・休みは博物館の公式サイトで確かめました。", "Hours, fees and closing days from the museum website.")),

    kyutaisha=dict(
        name=T("旧大社駅（きゅうたいしゃえき）", "Old Taisha Station"), kind=T("昔の駅（国の重要文化財）", "Former station (Important Cultural Property)"),
        caution=T("水曜休み。16:30まで", "Closed Wednesdays. Until 16:30"),
        blurb=T("出雲大社への参拝客を迎えた、神社のような大きな木造の駅舎。修理を終えて2026年4月にまた見られるようになりました。",
                "The big wooden station, built like a shrine, that once welcomed pilgrims. It reopened in April 2026 after restoration."),
        lat=35.38671, lng=132.69025,
        body=T("・JR大社線の終点だった駅で、線路がなくなったあとも駅舎が残っています。保存修理を終えて、2026年4月15日に再び開館しました（出雲市の資料）。\n"
               "・9:00〜16:30、毎週水曜休み（祝日なら直後の平日）。駅舎の入館は一般300円、小学生150円。\n"
               "・出雲大社前駅から南へ歩いて15分ほど（約1.3km）。古代出雲歴史博物館からは20分ほど。\n"
               "・写真はすべて Wikimedia Commons（1枚目は修理のあと、2・3枚目は2008年、4枚目はホームのそばに置かれた蒸気機関車）。",
               "• The old terminus of the JR Taisha Line. The station building survived after the line closed, and it reopened on 15 April 2026 after restoration (Izumo City document).\n"
               "• 9:00–16:30, closed Wednesdays (or the next weekday if Wednesday is a holiday). Entry ¥300, elementary pupils ¥150.\n"
               "• About 15 minutes’ walk south of Izumo Taisha-mae Station (about 1.3 km), or 20 minutes from the museum.\n"
               "• All photos from Wikimedia Commons (1 after the restoration, 2 and 3 from 2008, 4 the steam locomotive kept by the platform)."),
        gmaps=[gm("旧大社駅", "Old Taisha Station", 35.38671, 132.69025, "旧大社駅")],
        links=[link("info", "出雲市の資料（旧大社駅の開館、PDF）", "Izumo City document on the reopening (PDF, Japanese)", U["kyutaisha"])],
        rows=[row("hours", "9:00〜16:30", "9:00–16:30"), row("fee", "一般300円、小学生150円", "¥300; elementary pupils ¥150"),
              row("closed", "水曜（祝日なら直後の平日）", "Wednesdays (next weekday after a holiday)")],
        notices=[N_KYU_WED],
        tip=T("時間・料金・休みは出雲市の資料（2026年1月の全員協議会）で確かめました。開館の前に作られた資料なので、行く前に確かめてください。",
              "Hours, fees and closing days from an Izumo City document (January 2026), written before the reopening, so please check before you go.")),

    inasa=dict(
        name=T("稲佐の浜（いなさのはま）", "Inasa Beach"), kind=T("神話の浜・夕日", "Beach of the myths, sunset"),
        blurb=T("出雲大社の西にある、神話の舞台の浜。旧暦10月に全国の神様をここでお迎えすると伝えられています。砂浜の岩が弁天島です。",
                "A beach from the myths, west of Izumo Taisha, where the gods of Japan are said to be welcomed ashore in the 10th lunar month. The rock on the sand is Bentenjima."),
        lat=35.40030, lng=132.67190,
        body=T("・砂浜にぽつんと立つ岩が弁天島（べんてんじま）で、上に小さな鳥居とお社があります。今は砂浜が広がって、岩の裏側まで歩けます。\n"
               "・西向きの浜なので、晴れた日は夕方がきれいです。日の入りは松江とほぼ同じ時刻です。\n"
               "・出雲大社から西へ歩いて約15分。出雲大社前駅までは歩いて25分ほどかかるので、乗る電車を先に決めてから浜へ。\n"
               "・写真はすべて Wikimedia Commons。",
               "• The lone rock on the sand is Bentenjima, with a small torii and shrine on top. The beach has grown, so you can walk right round behind it.\n"
               "• The beach faces west, so on a clear day it is best towards evening. Sunset is at about the same time as in Matsue.\n"
               "• About 15 minutes’ walk west of the shrine. It is about 25 minutes’ walk to Izumo Taisha-mae Station, so pick your train first.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("稲佐の浜（弁天島）", "Inasa Beach (Bentenjima)", 35.40030, 132.67190, "稲佐の浜")],
        links=[link("info", "稲佐の浜（出雲観光協会）", "Inasa Beach (Izumo Tourism Association, Japanese)", U["ik_inasa"])],
        rows=[],
        tip=T("浜のことは出雲観光協会の案内、日の入りは国立天文台の暦（松江）で確かめました。", "Beach details from the Izumo Tourism Association; sunset times from the National Astronomical Observatory (Matsue).")),

    kaeri=dict(
        name=T("出雲大社前駅から松江へ（帰りに足湯）", "Back to Matsue from Izumo Taisha-mae (footbath on the way)"), kind=T("駅", "Station"),
        blurb=T("帰りは同じ一畑電車で松江しんじ湖温泉駅へ。駅の足湯で冷えた足を温めて、松江の町で晩ごはん。",
                "Take the Ichibata train back to Matsue Shinjiko Onsen, warm your feet in the station footbath, and have dinner in Matsue."),
        lat=35.39353, lng=132.68710,
        body=T("・出雲大社前 → 松江しんじ湖温泉（川跡で乗り換え、約1時間、900円）：平日 16:20→17:26、17:26→18:27、18:07→19:10、18:51→19:52。土日祝 16:20→17:24、17:08→18:10、18:04→19:05、18:59→20:00。\n"
               "・最終は、平日21:41発（22:42着）、土日祝20:49発（21:50着）。\n"
               "・松江しんじ湖温泉駅からJR松江駅へはバスで15〜20分（250円）。\n"
               "・写真は1・2枚目が Wikimedia Commons、3枚目（松江しんじ湖温泉駅）は2024年9月。",
               "• Izumo Taisha-mae → Matsue Shinjiko Onsen (change at Kawato, about an hour, ¥900): weekdays 16:20→17:26, 17:26→18:27, 18:07→19:10, 18:51→19:52; weekends and holidays 16:20→17:24, 17:08→18:10, 18:04→19:05, 18:59→20:00.\n"
               "• The last train leaves at 21:41 on weekdays (arriving 22:42) and 20:49 at weekends and on holidays (21:50).\n"
               "• From Matsue Shinjiko Onsen to JR Matsue Station by bus: 15–20 minutes, ¥250.\n"
               "• Photos 1 and 2 from Wikimedia Commons; 3 (Matsue Shinjiko Onsen Station) from September 2024."),
        gmaps=[gm("出雲大社前駅", "Izumo Taisha-mae Station", 35.39353, 132.68710, "出雲大社前駅"),
               gm("松江しんじ湖温泉駅", "Matsue Shinjiko Onsen Station", 35.46737, 133.04604, "松江しんじ湖温泉駅")],
        links=[link("timetable", "出雲大社前駅の時刻表（PDF）", "Izumo Taisha-mae timetable (PDF, Japanese)", U["tt_taisha"])],
        rows=[row("train", "平日 16:20・17:26・18:07・18:51、土日祝 16:20・17:08・18:04・18:59（約1時間）", "Weekdays 16:20, 17:26, 18:07, 18:51; weekends 16:20, 17:08, 18:04, 18:59 (about 1 hr)"),
              row("train", "最終 平日21:41、土日祝20:49", "Last: weekdays 21:41, weekends 20:49")],
        tip=T("時刻は一畑電車の駅時刻表（2025年4月1日改正）と乗換案内（2026年12月3日・5日）で確かめました。",
              "Times from Ichibata’s timetable (from 1 April 2025) and a route planner (3 and 5 December 2026).")),

    shinjiko=dict(
        name=T("松江に戻って、宍道湖の夕日", "Back in Matsue: sunset over Lake Shinji"), kind=T("湖岸の夕日（島根県立美術館の前）", "Lakeside sunset (by the Shimane Art Museum)"),
        blurb=T("3〜9月は日の入りが遅いので、出雲から戻ってから、宍道湖に沈む夕日を見に行けます。",
                "From March to September the sun sets late enough to get back from Izumo and watch it go down over Lake Shinji."),
        lat=35.45950, lng=133.05160,
        body=T("・松江しんじ湖温泉駅から県立美術館の前の湖岸までは、レイクラインの夕日の便（嫁ヶ島ルート）で11分ほど。松江しんじ湖温泉駅を5〜8月は17:55・18:25・19:05、3・4・9月は17:25・17:55・18:35に通ります（250円、交通系ICカード可）。歩くと約2kmです。\n"
               "・6〜7月の日の入りは19:15〜19:30ごろ（3月18:00〜18:25、4月18:30〜18:50、5月18:55〜19:15、8月19:10〜18:35、9月18:35〜17:55）。日の入りの30〜40分前に岸へ。\n"
               "・3〜9月の島根県立美術館は、日の入りの30分後まで開いています（火曜休み）。1階のロビーは無料。\n"
               "・夕日のあとは、JR松江駅まで歩いて15分。駅のまわりで晩ごはん。\n"
               "・写真は1・4枚目が Wikimedia Commons、ほかは2024年9月。",
               "• From Matsue Shinjiko Onsen Station, the Lake Line sunset bus (Yomegashima route) takes about 11 minutes to the lakeshore by the art museum. It calls at Matsue Shinjiko Onsen at 17:55, 18:25 and 19:05 from May to August, and 17:25, 17:55 and 18:35 in March, April and September (¥250, IC cards OK). On foot it is about 2 km.\n"
               "• In June and July the sun sets about 19:15–19:30 (March 18:00–18:25, April 18:30–18:50, May 18:55–19:15, August 19:10–18:35, September 18:35–17:55). Get to the shore 30–40 minutes before.\n"
               "• From March to September the Shimane Art Museum stays open until 30 minutes after sunset (closed Tuesdays); the ground-floor lobby is free.\n"
               "• Afterwards it is a 15-minute walk to JR Matsue Station for dinner.\n"
               "• Photos 1 and 4 from Wikimedia Commons; the rest from September 2024."),
        gmaps=[gm("島根県立美術館前の湖岸", "Lakeshore by the Shimane Art Museum", 35.45950, 133.05160, "島根県立美術館")],
        links=[link("info", "今日の日の入りの時刻（松江観光協会）", "Today’s sunset time (Japanese)", U["sunset_km"]),
               link("timetable", "嫁ヶ島ルートの時刻表（英語、PDF）", "Yomegashima route timetable (PDF, English)", U["lake_yome"])],
        rows=[row("hours", "美術館 3〜9月 10:00〜日の入りの30分後（火曜休み）", "Museum: Mar–Sep 10:00 to 30 min after sunset (closed Tuesdays)")],
        tip=T("夕日の便はレイクラインの公式の時刻表（2024年10月1日改正）、美術館は公式サイト、日の入りは国立天文台の暦で確かめました。",
              "Sunset buses from the official Lake Line timetable (from 1 October 2024); the museum from its website; sunset times from the National Astronomical Observatory.")),
)

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
MORNING = dict(
    ichibata=dict(pre=T("JR松江駅前から8:30ごろのバスで松江しんじ湖温泉駅へ（平日は8:35発で8:52着、土日祝は8:30発で8:46着）。平日は9:26、土日祝は9:02の急行「出雲大社号」に乗ります。",
                        "Take a bus at about 8:30 from JR Matsue Station to Matsue Shinjiko Onsen (weekdays 8:35 → 8:52, weekends and holidays 8:30 → 8:46), then the express “Izumo Taisha-go” at 9:26 on weekdays or 9:02 at weekends and on holidays."),
                  time=(DEP, "平日9:26・土日祝9:02（松江しんじ湖温泉駅）", "Weekdays 9:26, weekends 9:02 (Matsue Shinjiko Onsen)")),
    taishamae=dict(pre=T("平日は10:11、土日祝は9:53に着きます。駅舎を見たら、神門通りを北へ。", "Arrive 10:11 on weekdays, 9:53 at weekends. Look round the station, then walk north up Shinmon-dori."),
                   time=(VIS, "10:10〜10:25（土日祝 9:55〜10:10）", "10:10–10:25 (weekends 9:55–10:10)")),
    taisha=dict(pre=T("勢溜の大鳥居から参道を下って拝殿へ。神楽殿の大しめ縄と、御本殿の裏の素鵞社まで回ります。", "Down the approach from the Seidamari torii to the worship hall, then the Kagura-den rope and Soga-no-yashiro behind the main hall."),
                time=(VIS, "10:25〜12:00", "10:25–12:00")),
    goen=dict(pre=T("参道を戻って、大鳥居の前でお昼。", "Walk back up the approach for lunch by the big torii."), time=(VIS, "12:00〜12:50", "12:00–12:50")),
    museum=dict(pre=T("お昼の場所から歩いて5分。宇豆柱と、出雲大社の昔の本殿の展示を見ます。", "Five minutes’ walk from lunch. See the Uzubashira and the displays on the ancient main hall."),
                time=(VIS, "13:00〜14:20", "13:00–14:20")),
)

WINTER = dict(
    file=f"{ID}.json", course="winter",
    order=["ichibata", "taishamae", "taisha", "goen", "museum", "kyutaisha", "inasa", "kaeri"],
    default=["taishamae", "taisha", "goen", "museum", "kyutaisha", "inasa"],
    spots=dict(
        **MORNING,
        kyutaisha=dict(pre=T("博物館から南へ歩いて20分。水曜は休みなので、その日は博物館をゆっくり見てから浜へ。", "Twenty minutes’ walk south of the museum. It is closed on Wednesdays; on those days spend longer at the museum and go to the beach."),
                       time=(VIS, "14:40〜15:20", "14:40–15:20")),
        inasa=dict(pre=T("旧大社駅から浜まで歩いて30分ほど（博物館からなら20分）。12月の日の入りは17時ごろ（10月は17:15〜17:55、1月は17:05〜17:35、2月は17:35〜18:00ごろ）。沈んだあとの赤い空まで見て、駅へ向かいます。",
                         "About 30 minutes’ walk from the old station to the beach (20 from the museum). In December the sun sets around 17:00 (October 17:15–17:55, January 17:05–17:35, February 17:35–18:00). Stay for the red sky, then head for the station."),
                   time=(VIS, "15:50〜17:15（12月）", "15:50–17:15 (December)")),
        kaeri=dict(pre=T("浜から出雲大社前駅まで歩いて25分。平日は18:07発（松江しんじ湖温泉19:10着）、土日祝は18:04発（19:05着）。駅の足湯で温まってから、バスで松江駅のほうへ晩ごはんに。",
                         "Walk 25 minutes from the beach to Izumo Taisha-mae. On weekdays take the 18:07 (Matsue Shinjiko Onsen 19:10), at weekends the 18:04 (19:05). Warm up in the station footbath, then take a bus towards Matsue Station for dinner."),
                   time=(DEP, "平日18:07・土日祝18:04", "Weekdays 18:07, weekends 18:04")),
    ),
)

SUMMER = dict(
    file=f"{ID}-summer.json", course="summer",
    order=["ichibata", "taishamae", "taisha", "goen", "museum", "inasa", "kyutaisha", "kaeri", "shinjiko"],
    default=["taishamae", "taisha", "goen", "museum", "inasa", "shinjiko"],
    spots=dict(
        **MORNING,
        inasa=dict(pre=T("博物館から西へ歩いて20分。昼の海もきれいです。夕日まで残るなら、日の入り（6〜7月は19:15〜19:30ごろ）のあと平日20:16発（松江しんじ湖温泉21:17着）・土日祝20:49発（21:50着）の電車で帰れます。",
                         "Twenty minutes’ walk west of the museum; the sea is lovely by day too. If you stay for the sunset (about 19:15–19:30 in June and July), take the 20:16 train on weekdays (Matsue Shinjiko Onsen 21:17) or the 20:49 at weekends (21:50)."),
                   time=(VIS, "14:40〜15:30", "14:40–15:30")),
        kyutaisha=dict(pre=T("選ぶなら、稲佐の浜のあとに（浜から歩いて30分。16:30まで、水曜休み）。帰りは平日17:26・土日祝17:08の電車に。",
                             "If you add it, go after the beach (30 minutes’ walk; open until 16:30, closed Wednesdays), then catch the 17:26 train on weekdays or 17:08 at weekends."),
                       time=(VIS, "16:00〜16:30（選んだとき）", "16:00–16:30 (if chosen)")),
        kaeri=dict(pre=T("浜から出雲大社前駅まで歩いて25分。16:20の電車で、平日は17:26、土日祝は17:24に松江しんじ湖温泉に着きます。駅の足湯でひと休み。",
                         "Walk 25 minutes to Izumo Taisha-mae for the 16:20 train, reaching Matsue Shinjiko Onsen at 17:26 on weekdays or 17:24 at weekends. Rest your feet in the station footbath."),
                   time=(DEP, "16:20", "16:20")),
        shinjiko=dict(pre=T("松江しんじ湖温泉駅から、レイクラインの夕日の便で湖岸へ（5〜8月なら18:25発で県立美術館18:36着）。",
                            "From Matsue Shinjiko Onsen, take the Lake Line sunset bus to the lakeshore (May–August: 18:25, reaching the art museum at 18:36)."),
                      time=(VIS, "18:40〜19:40（6〜7月）", "18:40–19:40 (June–July)")),
    ),
)


def spot(C, no, sid):
    b, o = S[sid], C["spots"][sid]
    name = o.get("name", b["name"])
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for l in ("ja", "en"):
        parts = [name[l]] + ([pre[l]] if pre else []) + [b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": name, "kind": o.get("kind", b["kind"]), "blurb": o.get("blurb", b["blurb"])}
    caution = o.get("caution", b.get("caution"))
    if caution:
        out["caution"] = caution
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b.get("links", []),
               notices=o.get("notices", []) + b.get("notices", []),
               info={"rows": o.get("rows", []) + b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED},
               photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


for C in (WINTER, SUMMER):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    win = C is WINTER
    picks = [N[k] for k in C["order"] if k not in ("ichibata", "kaeri")]
    auto = {str(N["ichibata"]): {"always": True}, str(N["kaeri"]): {"always": True}}
    sections = [
        {"first": 1, "last": N["taishamae"], "area": T("松江 → 出雲", "Matsue → Izumo"), "title": T("湖の岸を走る電車で、出雲大社前へ", "Along the lake by train to Izumo Taisha-mae")},
        {"first": N["taisha"], "last": N["museum"], "area": T("出雲大社", "Izumo Taisha"), "title": T("大しめ縄と御本殿、割子そば", "The giant rope, the main hall and warigo soba")},
    ]
    if win:
        sections.append({"first": N["kyutaisha"], "last": N["kaeri"], "area": T("夕方", "Evening"), "title": T("昔の駅を見て、稲佐の浜で夕日", "The old station, then sunset at Inasa Beach")})
        hints = [
            h("inasa", {"none": ns("kyutaisha")}, "旧大社駅に寄らない日（水曜など）は、博物館のあと神門通りで甘いものを食べてから浜へ。日の入りの30〜40分前に着けば十分です。",
              "Without the old station (e.g. on Wednesdays), have something sweet on Shinmon-dori after the museum, then go to the beach 30–40 minutes before sunset."),
            h("kaeri", {"always": True}, "日の入りのあとすぐ浜を出れば、平日は17:26発（18:27着）、土日祝は17:08発（18:10着）にも間に合うことがあります（10月の早い時期は日の入りが遅いので18時台の電車に）。",
              "If you leave the beach right after sunset you may make the 17:26 on weekdays or the 17:08 at weekends (in early October the sun sets later, so take an 18:00-something train)."),
        ]
    else:
        sections.append({"first": N["inasa"], "last": N["shinjiko"], "area": T("午後〜夜", "Afternoon to evening"), "title": T("稲佐の浜から松江へ戻って、宍道湖の夕日", "Inasa Beach, then back to Matsue for the Lake Shinji sunset")})
        hints = [
            h("kaeri", {"any": ns("kyutaisha")}, "旧大社駅を入れた日は、平日17:26発（18:27着）・土日祝17:08発（18:10着）に。宍道湖の夕日には、5〜8月ならまだ間に合います。",
              "With the old station, take the 17:26 on weekdays (18:27) or 17:08 at weekends (18:10). From May to August you can still make the Lake Shinji sunset."),
            h("shinjiko", {"none": ns("shinjiko")}, "", ""),
        ]
        hints = [x for x in hints if x["text"]["ja"]]
    data = {
        "id": ID, "course": C["course"],
        "_note": "出雲大社と稲佐の浜（松江から一畑電車で1日。izumo/ のページ専用。形は eizan-line.json と同じ）。"
                 + ("winter＝10〜2月（稲佐の浜の夕日で終わる）。" if win else "summer＝3〜9月（昼の稲佐の浜、松江に戻って宍道湖の夕日）。")
                 + "写真はほとんど Wikimedia Commons（一覧は scripts/izumo_web_photos.json）、松江しんじ湖温泉駅と宍道湖の一部はオーナーの写真（2024-09-09）。このファイルは scripts/build_izumo_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": N["taishamae"], "last": N["inasa"]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。行きの電車と帰りの駅は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": ns(*C["default"]), "auto": auto, "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]])
