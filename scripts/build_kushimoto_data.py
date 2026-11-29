#!/usr/bin/env python3
"""串本・潮岬の1日（白浜か紀伊勝浦のホテルから、電車とバスで）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_kushimoto_data.py   （そのあと python3 scripts/sync_kushimoto.py）
- data/routes/kushimoto.json        … late ＝「白浜から」。白浜駅10:12の特急くろしお1号→串本11:06→歩いて橋杭岩（お昼）→バスで串本駅14:00
                                      →14:26のバスで潮岬（灯台・望楼の芝・観光タワー、夕日）→17:47串本駅→萬口で晩ごはん→18:38の特急で白浜19:30
- data/routes/kushimoto-early.json  … early＝「紀伊勝浦から」。紀伊勝浦8:49の特急くろしお16号→串本9:22→歩いて橋杭岩→10:24のバスで串本駅
                                      →10:51のバスで潮岬→12:38串本駅、萬口でお昼→13:44のバスで紀伊大島（トルコ記念館・樫野埼灯台・海金剛）→17:40串本駅→18:17の普通で紀伊勝浦
  （内部の名前は late／early。どちらも「選んで回る」で開く。紀伊大島は「白浜から」では選んだときだけ）
- 2026-11-30 オーナーの指示：串本は白浜からでも紀伊勝浦からでも。那智・熊野は別の担当が紀伊勝浦を拠点に作る
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- JRの時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ（同じ時刻）。JR西日本のダイヤ改正（2027年3月ごろ）のあとは確かめ直す
- 串本町コミュニティバスの時刻は町の公式PDF（令和3年7月26日改正、潮岬・出雲線と大島線は令和6年4月1日一部変更、佐部・上田原線は令和4年9月1日一部変更）。毎日同じ時刻
- 写真：オーナーの写真は images/kushimoto/<スポットのid>-<番号>.jpg（潮岬 2023-01-01、串本駅 2023-01-01、紀伊勝浦駅 2024-09-24・2025-07-28、
  白浜駅とパンダくろしおは南紀のページ nanki/img（2024-09-26）からの写し）。橋杭岩・紀伊大島・潮岬の昼の写真は Wikimedia Commons
  （<スポットのid>-w<番号>.jpg。一覧は scripts/kushimoto_web_photos.json）
- オーナーの体験の話は書かない（2026-11-30 オーナーの決まり）。おすすめとして中立に書く
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/kushimoto"
CHECKED = "2026-11-30"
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


WEB = json.load(open(f"{R}/scripts/kushimoto_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    shirahama=own("shirahama", 5),
    katsuura=own("katsuura", 3),
    eki=own("eki", 2),
    hashikui=W("hashikui"),
    misaki=own("misaki", 1) + W("misaki")[:1] + own("misaki", 4)[1:] + W("misaki")[1:],
    oshima=W("oshima"),
    kaeri=own("eki", 2),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
KB = "https://www.town.kushimoto.wakayama.jp/kurashi/community-bus"
KK = "https://kankou-kushimoto.jp"
U = dict(
    cbus=f"{KB}/index.html",
    cb_misaki=f"{KB}/files/zikokuhyo_sionomisaki-izumo_202404.pdf",
    cb_oshima=f"{KB}/files/zikokuhyo_oshima_202404.pdf",
    cb_hashikui=f"{KB}/files/zikokuhyo_sabe-kamihtahara_202404.pdf",
    cycle=f"{KK}/access/cycle/", kk=KK, kk_eat=f"{KK}/eating",
    kk_tower=f"{KK}/eat/%e6%bd%ae%e5%b2%ac%e8%a6%b3%e5%85%89%e3%82%bf%e3%83%af%e3%83%bc/",
    kk_manko=f"{KK}/eat/%e6%96%99%e7%90%86-%e8%90%ac%e5%8f%a3/",
    kk_kukai=f"{KK}/eat/%e7%b4%80%e5%b7%9e%e6%bc%81%e9%a3%af%e3%80%80%e7%a9%ba%e6%b5%b7/",
    kk_hashikui_center=f"{KK}/eat/%e6%a9%8b%e6%9d%ad%e8%a6%b3%e5%85%89%e3%82%bb%e3%83%b3%e3%82%bf%e3%83%bc/",
    tower="https://kumanokanko.nankai-nanki.jp/shionomisaki/", michinoeki="https://kumanokanko.nankai-nanki.jp/kushimoto/",
    lighthouse="https://www.mlit.go.jp/sogoseisaku/region/infratourism/infralist/wakayama/index02.html",
    toruko="https://www.pref.wakayama.lg.jp/prefg/000200/nagomi/w58/23_t/index.html",
    kainan="https://www.town.kushimoto.wakayama.jp/kanko/kainan1890/index.html",
    marinepark="https://www.kushimoto.co.jp/guide_access.php",
    icoca="https://www.pref.wakayama.lg.jp/prefg/020500/index_d/fil/kuroshiozobin.pdf",
    jr_info="https://www.jr-odekake.net/railroad/service/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s3112.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s3106.html",
    shirahama="../shirahama/", nanki="../nanki/",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("乗換案内 白浜→串本 平日（朝）", q("白浜", "串本", D1, "06:00"), "普通 白浜6:41→7:52、8:05→9:14（990円）"),
    ("乗換案内 白浜→串本 平日・土曜", q("白浜", "串本", D1, "08:30"), "特急くろしお1号 白浜10:12→串本11:06（乗車券990円＋特別料金：平日1,530円、12/5（土）は1,730円）。普通10:59→12:09（990円）。くろしお5号12:01→12:55"),
    ("乗換案内 串本→白浜 平日・土曜（夕方）", q("串本", "白浜", D1, "15:00"), "くろしお30号15:57→16:50、普通16:55→18:02（土曜18:01）、普通18:16→19:44、くろしお36号18:38→19:30、普通20:13→21:24（これが最後）"),
    ("乗換案内 紀伊勝浦→串本 平日・土曜", q("紀伊勝浦", "串本", D1, "07:00"), "普通7:09→7:47、特急くろしお16号8:49→9:22（510円＋特別料金：平日1,090円、土曜1,290円）、普通10:05→10:43、くろしお22号11:49→12:22、普通12:09→12:47"),
    ("乗換案内 串本→紀伊勝浦 平日・土曜（夕方）", q("串本", "紀伊勝浦", D1, "17:30"), "普通18:17→18:57、くろしお17号18:38→19:10、くろしお21号20:50→21:23、普通20:59→21:38、普通21:57→22:36（これが最後）"),
    ("乗換案内 白良浜→白浜駅", q("白良浜(明光バス)", "白浜駅", D1, "09:15"), "白浜バスセンター9:24（白良浜9:22）→白浜駅9:37（340円）"),
    ("乗換案内 白浜駅→白浜バスセンター（夜）", q("白浜駅", "白浜バスセンター", D1, "19:30"), "白浜駅19:35→19:48、20:10→20:23、21:13→21:26（340円）"),
    ("紀勢本線活性化促進協議会の案内（和歌山県のサイト、2025年）", U["icoca"], "白浜・周参見・串本・古座・太地・紀伊勝浦・新宮はICOCAの使える駅（自動改札機でICOCAで入場・出場）"),
    ("串本町コミュニティバス（町の公式）", U["cbus"], "毎日運行（土日祝・年末年始も）。1乗車200円（串本駅〜串本町役場は100円）。回数券は車内でも買える。2026年6月27日に運行再開のお知らせ"),
    ("串本町コミュニティバス 潮岬・出雲線（令和6年4月1日一部変更）", U["cb_misaki"],
     "潮岬まわり：串本駅7:25・9:40・12:02・14:26・17:11→潮岬灯台前（15分後）→潮岬観光タワー（17分後）→串本駅8:01・10:16・12:38・15:02・17:47。"
     "出雲まわり：串本駅8:29・10:51・13:15・16:00・18:57→潮岬観光タワー8:48・11:10・13:34・16:19・19:16→潮岬灯台前（2分後）→串本駅9:05・11:27・13:51・16:36・19:33"),
    ("串本町コミュニティバス 大島線（令和6年4月1日一部変更）", U["cb_oshima"], "串本駅6:44・8:57・11:26・13:44・16:02・18:10→樫野灯台口7:28・9:41・12:10・14:28・16:46・18:54。樫野灯台口7:33・10:01・12:25・14:43・16:56・19:04→串本駅8:17・10:45・13:09・15:27・17:40・19:48"),
    ("串本町コミュニティバス 佐部・上田原線（令和4年9月1日一部変更）", U["cb_hashikui"], "串本駅8:40・10:18・12:08・13:55・15:55・17:10→橋杭岩（3分後）。橋杭岩8:02・10:24・11:57・13:57・15:34・17:39・18:49→串本駅（3分後）"),
    ("串本街中チョイのりサイクリング（南紀串本観光協会）", U["cycle"], "3時間まで1,500円、1日2,000円。串本駅（観光協会、8:30〜17:00、貸出は終了の1時間前まで）で借りて、潮岬観光タワー・串本海中公園などで返せる。中学生以上、身分証明書が必要"),
    ("潮岬観光タワー（熊野観光開発）", U["tower"], "9:00〜17:00、年中無休。レストラン11:00〜15:30（15:00 LO）。近大マグロ丼1,900円、紀州梅まだい丼1,300円、しらす丼1,300円"),
    ("潮岬灯台（国土交通省 インフラツーリズム）", U["lighthouse"], "参観 9:00〜16:30（5〜9月）、9:00〜16:00（10〜4月）。燈光会潮岬支所。参観の料金の記載なし"),
    ("道の駅 くしもと橋杭岩（熊野観光開発）", U["michinoeki"], "9:00〜18:00（4〜9月）、9:00〜17:00（10〜3月）、年中無休。2階に橋杭岩を見渡す展望スペース"),
    ("紀州漁飯 空海（南紀串本観光協会）", U["kk_kukai"], "橋杭岩の目の前。月・火・日 11:00〜17:00（L.O.16:30）、金・土 11:00〜15:00（L.O.14:30）と18:00〜20:30（L.O.20:00）。水・木曜休み。かつお茶漬け"),
    ("橋杭観光センター（南紀串本観光協会）", U["kk_hashikui_center"], "9:00〜15:00、水曜休み。橋杭岩を見ながら食事ができる"),
    ("料理 萬口（南紀串本観光協会）", U["kk_manko"], "11:30〜21:30、水曜休み（祝日なら翌日）。ケンケン漁のかつおの「かつお茶漬け」"),
    ("トルコ記念館（和歌山県の広報誌「和」vol.58）", U["toruko"], "9:00〜17:00、大人500円・小中高生250円。休館日は「年中無休」と「木曜日（夏休み期間は無休）」の両方の記載"),
    ("串本海中公園 営業案内・アクセス", U["marinepark"], "水族館・海中展望塔 9:00〜16:30（最終入館は30分前）、年中無休。JR串本駅から無料の送迎シャトルバス。支払いは現金のみ"),
    ("日の入り（和歌山市）12月", U["sun_dec"], "12/1 16:50、12/15 16:51、12/30 16:59"),
    ("日の入り（和歌山市）6月", U["sun_jun"], "6/1 19:06、6/15 19:13、6/30 19:15"),
]]

JR = link("timetable", "JR西日本 列車運行情報", "JR West train service status", "https://trafficinfo.westjr.co.jp/kinki.html", "https://trafficinfo.westjr.co.jp/en/kinki.html")
CBUS = link("timetable", "串本町コミュニティバス（時刻表）", "Kushimoto community bus timetables (Japanese)", U["cbus"])

N_WED = notice(
    "水曜は串本の店の多くが休み", "Many Kushimoto restaurants close on Wednesdays",
    "萬口・紀州漁飯 空海・橋杭観光センターは水曜休み（空海は木曜も）。水曜は潮岬観光タワーのレストラン（11:00〜15:30、年中無休）でお昼にするのが確実です。",
    "Manko, Kishu Ryomeshi Kukai and the Hashikui-iwa visitor centre all close on Wednesdays (Kukai on Thursdays too). On a Wednesday, the restaurant in the Shionomisaki tower (11:00–15:30, open every day) is the safe choice for lunch.",
    U["kk_eat"])

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    shirahama=dict(
        name=T("白浜駅（出発）", "Shirahama Station (start)"),
        kind=T("駅（JRきのくに線）", "Station (JR Kinokuni Line)"),
        blurb=T("白浜温泉のホテルからバスで白浜駅へ。特急くろしおで本州のいちばん南の町、串本まで約1時間です。",
                "Take the bus from your Shirahama Onsen hotel to Shirahama Station; the Kuroshio express reaches Kushimoto, the southernmost town on Honshu, in about an hour."),
        lat=33.675778, lng=135.387167,
        body=T("・白浜→串本は、特急くろしおで約55分（運賃990円＋特急料金。乗換案内では平日1,530円、土曜1,730円）、普通列車なら約1時間10分（990円）。\n"
               "・白浜・串本・紀伊勝浦は、ICOCAなど交通系ICカードで乗り降りできる駅です（特急に乗るときは特急券が別に必要）。\n"
               "・白浜を出ると、線路は海のすぐそばを走ります。進行方向の右側が海です。\n"
               "・白浜駅のホームには、パンダの飾りがあちこちにあります。",
               "• Shirahama → Kushimoto: about 55 minutes on the Kuroshio express (¥990 fare plus the express charge, which a route planner shows as ¥1,530 on weekdays and ¥1,730 on Saturdays), or about 1 hr 10 min by local train (¥990).\n"
               "• Shirahama, Kushimoto and Kii-Katsuura stations accept ICOCA and other IC cards (you need a separate express ticket for the Kuroshio).\n"
               "• After Shirahama the line runs right beside the sea, on the right-hand side.\n"
               "• The platforms at Shirahama are decorated with pandas."),
        gmaps=[gm("JR白浜駅", "JR Shirahama Station", 33.675778, 135.387167, "JR白浜駅")],
        links=[JR, link("info", "白浜の1日（このサイトの白浜のマップ）", "A day in Shirahama (this site’s Shirahama map)", U["shirahama"])],
        rows=[row("train", "白浜10:12 くろしお1号→串本11:06。普通 8:05→9:14、10:59→12:09", "Shirahama 10:12 Kuroshio 1 → Kushimoto 11:06. Local 8:05 → 9:14, 10:59 → 12:09"),
              row("fee", "990円（特急は＋特急料金）。ICOCA可", "¥990 (plus express charge on the Kuroshio). ICOCA OK"),
              row("bus", "白良浜9:22→白浜駅9:37（明光バス340円）", "Shirarahama 9:22 → Shirahama Station 9:37 (Meiko Bus ¥340)")],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました（同じ時刻）。JR西日本は2027年3月ごろにダイヤ改正があるはずです。",
              "Times from a route planner for 3 and 5 December 2026 (the same). JR West usually revises its timetable around March.")),

    katsuura=dict(
        name=T("紀伊勝浦駅（出発）", "Kii-Katsuura Station (start)"),
        kind=T("駅（JRきのくに線）", "Station (JR Kinokuni Line)"),
        blurb=T("まぐろの港町・勝浦から、特急で串本まで約30分。朝のうちに串本へ入ります。",
                "From the tuna port of Katsuura, the express reaches Kushimoto in about 30 minutes. Get there in the morning."),
        lat=33.628108, lng=135.941826,
        body=T("・紀伊勝浦→串本は、特急くろしおで約35分（運賃510円＋特急料金。乗換案内では平日1,090円、土曜1,290円）、普通列車なら約40分（510円）。\n"
               "・紀伊勝浦・串本はICOCAなど交通系ICカードで乗り降りできる駅です（特急券は別）。\n"
               "・串本へ向かうときは、進行方向の左側が海側です。",
               "• Kii-Katsuura → Kushimoto: about 35 minutes on the Kuroshio express (¥510 fare plus the express charge, which a route planner shows as ¥1,090 on weekdays and ¥1,290 on Saturdays), or about 40 minutes by local train (¥510).\n"
               "• Kii-Katsuura and Kushimoto accept ICOCA and other IC cards (express ticket extra).\n"
               "• Heading to Kushimoto, the sea is on the left."),
        gmaps=[gm("JR紀伊勝浦駅", "JR Kii-Katsuura Station", 33.628108, 135.941826, "JR紀伊勝浦駅")],
        links=[JR, link("info", "南紀のページ（那智・勝浦）", "Nanki page (Nachi and Katsuura)", U["nanki"])],
        rows=[row("train", "紀伊勝浦8:49 くろしお16号→串本9:22。普通 7:09→7:47、10:05→10:43", "Kii-Katsuura 8:49 Kuroshio 16 → Kushimoto 9:22. Local 7:09 → 7:47, 10:05 → 10:43"),
              row("fee", "510円（特急は＋特急料金）。ICOCA可", "¥510 (plus express charge on the Kuroshio). ICOCA OK")],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました（同じ時刻）。", "Times from a route planner for 3 and 5 December 2026 (the same).")),

    eki=dict(
        name=T("串本駅", "Kushimoto Station"),
        kind=T("駅・コミュニティバス・レンタサイクル", "Station, community buses, bike hire"),
        blurb=T("本州最南端の町の駅。潮岬・紀伊大島・橋杭岩へのバスは、ここから出ます。駅のすぐ前の萬口（まんこう）では、名物のかつお茶漬けを。",
                "The station of Honshu’s southernmost town. Buses to Shionomisaki, Kii-Oshima island and Hashikui-iwa all leave from here. Right in front, Manko serves the local katsuo-chazuke."),
        lat=33.475435, lng=135.781900,
        body=T("・駅の中に南紀串本観光協会（8:30〜17:30）。レンタサイクル（3時間まで1,500円、1日2,000円、中学生以上・身分証明書が必要）があり、潮岬観光タワーや串本海中公園で返せます。潮岬へは上り坂が続くので、電動アシストかどうかを借りるときに確かめてください。\n"
               "・町のコミュニティバスは毎日同じ時刻で、1回200円。交通系ICカードが使えるかは町の案内に書かれていないので、小銭を用意してください。潮岬・紀伊大島へは1〜2時間に1本なので、帰りのバスの時刻を先に決めてから乗ります。\n"
               "・料理 萬口：11:30〜21:30、水曜休み（祝日なら翌日）。ケンケン漁で釣ったかつおをたれに漬けてごはんにのせ、お茶をかけて食べる「かつお茶漬け」が人気です（南紀串本観光協会の案内）。\n"
               "・串本海中公園（海中展望塔と水族館、9:00〜16:30、年中無休、現金のみ）へは、駅前から無料の送迎シャトルバスがあります。時刻は公式サイトで。",
               "• The Nanki-Kushimoto Tourism Association is inside the station (8:30–17:30). It rents bicycles (¥1,500 up to 3 hours, ¥2,000 for the day; 13 and over, photo ID needed), which you can return at the Shionomisaki tower or Kushimoto Marine Park. The road to the cape climbs steadily, so ask whether the bike is electric-assisted.\n"
               "• The town’s community buses run the same times every day: ¥200 a ride. The town doesn’t say whether IC cards work, so carry coins. Buses to Shionomisaki and Kii-Oshima run only every 1–2 hours: decide on your bus back before you go.\n"
               "• Manko restaurant: 11:30–21:30, closed Wednesdays (the next day if Wednesday is a holiday). Known for katsuo-chazuke: bonito caught by trolling, marinated, laid on rice and finished with tea (per the tourism association).\n"
               "• For Kushimoto Marine Park (underwater observatory and aquarium, 9:00–16:30, open every day, cash only) there is a free shuttle bus from the station; times on its website."),
        gmaps=[gm("JR串本駅", "JR Kushimoto Station", 33.475435, 135.781900, "JR串本駅"),
               gm("料理 萬口", "Manko restaurant", 33.474623, 135.781708, "料理 萬口 串本")],
        links=[CBUS, link("official", "レンタサイクル（南紀串本観光協会）", "Bike hire (Nanki-Kushimoto Tourism Association, Japanese)", U["cycle"]),
               link("info", "料理 萬口（南紀串本観光協会）", "Manko (tourism association, Japanese)", U["kk_manko"]),
               link("official", "串本海中公園（アクセス・送迎バス）", "Kushimoto Marine Park (access and shuttle, Japanese)", U["marinepark"])],
        rows=[row("bus", "コミュニティバス 1回200円（毎日同じ時刻）", "Community bus ¥200 a ride (same times every day)"),
              row("hours", "萬口 11:30〜21:30（水曜休み）", "Manko 11:30–21:30 (closed Wed)"),
              row("fee", "レンタサイクル 3時間1,500円、1日2,000円", "Bike hire ¥1,500 (3 hrs), ¥2,000 (day)")],
        tip=T("バスは串本町の公式の時刻表、自転車と萬口は南紀串本観光協会の案内（萬口の店の公式サイトはありません）で確かめました。",
              "Buses from Kushimoto town’s official timetables; bikes and Manko from the Nanki-Kushimoto Tourism Association (Manko has no website)."),
        notices=[N_WED]),

    hashikui=dict(
        name=T("橋杭岩（はしくいいわ）", "Hashikui-iwa rocks"),
        kind=T("海に並ぶ岩の列（無料）・道の駅", "A line of rock pillars in the sea (free) and a roadside station"),
        blurb=T("大きな岩の柱が、串本から紀伊大島へ向かって一列に並んでいます。朝日が岩の間から昇る景色で知られています。",
                "Tall rock pillars stand in a line from Kushimoto out towards Kii-Oshima island, famous for the sunrise between them."),
        lat=33.489249, lng=135.795192,
        body=T("岩は海の東側に向かって並んでいるので、朝の光の中で見るのがいちばんきれいです。浜から岩の近くまで歩けますが、満ち潮のときや波の高い日は近づかないでください。\n\n"
               "・道の駅 くしもと橋杭岩（9:00〜17:00、4〜9月は18:00まで、年中無休）の2階に、岩の列を見渡す展望スペースがあります。\n"
               "・お昼：目の前の「紀州漁飯 空海（くうかい）」は、かつお茶漬けの店（月・火・日11:00〜17:00、金・土11:00〜15:00と18:00〜20:30、水・木休み）。「橋杭観光センター」（9:00〜15:00、水曜休み）でも、岩を見ながら食事ができます（どちらも南紀串本観光協会の案内）。\n"
               "・串本駅から国道42号を東へ歩いて25分ほど（約2km）。バスなら佐部・上田原線で3分、200円。橋杭岩から串本駅へは10:24・11:57・13:57・15:34・17:39発。",
               "The rocks run out to the east, so they look best in morning light. You can walk from the beach towards them, but stay back at high tide and when the waves are up.\n\n"
               "• The roadside station Michi-no-Eki Kushimoto Hashikui-iwa (9:00–17:00, to 18:00 Apr–Sep, open every day) has a viewing area upstairs overlooking the rocks.\n"
               "• Lunch: right in front, Kishu Ryomeshi Kukai serves katsuo-chazuke (Mon, Tue, Sun 11:00–17:00; Fri, Sat 11:00–15:00 and 18:00–20:30; closed Wed and Thu). The Hashikui-iwa visitor centre (9:00–15:00, closed Wed) also has a restaurant facing the rocks (both per the tourism association).\n"
               "• About 25 minutes’ walk east along Route 42 from Kushimoto Station (about 2 km), or 3 minutes on the Sabe–Kamitahara community bus (¥200). Buses back to the station leave at 10:24, 11:57, 13:57, 15:34 and 17:39."),
        gmaps=[gm("橋杭岩", "Hashikui-iwa", 33.489249, 135.795192, "橋杭岩"),
               gm("道の駅 くしもと橋杭岩", "Michi-no-Eki Kushimoto Hashikui-iwa", 33.488171, 135.794394, "道の駅 くしもと橋杭岩")],
        links=[link("official", "道の駅 くしもと橋杭岩", "Michi-no-Eki Kushimoto Hashikui-iwa (Japanese)", U["michinoeki"]),
               link("info", "紀州漁飯 空海（南紀串本観光協会）", "Kishu Ryomeshi Kukai (tourism association, Japanese)", U["kk_kukai"]), CBUS],
        rows=[row("hours", "岩はいつでも。道の駅 9:00〜17:00（4〜9月は18:00まで）", "Rocks: any time. Roadside station 9:00–17:00 (to 18:00 Apr–Sep)"),
              row("food", "空海（水・木休み）、橋杭観光センター（水曜休み）", "Kukai (closed Wed, Thu); visitor centre (closed Wed)"),
              row("bus", "串本駅⇔橋杭岩 3分、200円", "Kushimoto Station ⇔ Hashikui-iwa 3 min, ¥200")],
        tip=T("道の駅の時間は運営会社の公式サイト、店は南紀串本観光協会の案内、バスは串本町の時刻表で確かめました。",
              "Roadside-station hours from the operator’s website, restaurants from the tourism association, buses from the town timetable.")),

    misaki=dict(
        name=T("潮岬（しおのみさき）：灯台・望楼の芝・潮岬観光タワー", "Shionomisaki: the lighthouse, Boro-no-Shiba lawn and the tower"),
        kind=T("本州最南端の岬", "The southernmost cape on Honshu"),
        caution=T("灯台の参観は16:00まで（5〜9月は16:30）", "Lighthouse visits until 16:00 (16:30 May–Sep)"),
        blurb=T("太平洋に突き出た本州のいちばん南の岬。白い灯台、海を見下ろす広い芝生、タワーの展望台から、弧を描く水平線が見えます。",
                "Honshu’s southernmost cape, jutting into the Pacific: a white lighthouse, a wide lawn above the sea, and a tower from which the horizon curves."),
        lat=33.437799, lng=135.761470,
        body=T("岬の上は「望楼の芝（ぼうろうのしば）」という広い芝生。海に向かって歩くと、本州最南端の碑があります。西の端に白い潮岬灯台、東に潮岬観光タワー。この間は歩いて10分ほどです。\n\n"
               "・潮岬灯台：中に入って上まで登れる灯台です。参観は9:00〜16:00（5〜9月は16:30まで）。参観の料金は国の案内に書かれていないので、現地で確かめてください（要確認）。\n"
               "・潮岬観光タワー：9:00〜17:00、年中無休。展望台の料金は公式サイトに書かれていません（要確認）。海を見下ろすレストラン（11:00〜15:30、ラストオーダー15:00）では、近大マグロ丼1,900円、しらす丼1,300円など。\n"
               "・日の入りは和歌山市で12月なら16時50分ごろ（国立天文台）。冬は岬から海に沈む夕日を見て、タワー17:28発のバスで戻れます。\n"
               "・バス：串本駅から潮岬・出雲線で約15〜20分、200円。行き先は「潮岬まわり」と「出雲まわり」があり、どちらも岬を通って串本駅へ戻る輪の路線です。乗る前に、降りるバス停（潮岬灯台前・潮岬観光タワー）を運転手さんに確かめると安心です。\n"
               "・朝日の写真は1月1日（初日の出）のものです。",
               "The clifftop is a broad lawn called Boro-no-Shiba; walk towards the sea and you reach the monument marking Honshu’s southern tip. The white Shionomisaki lighthouse is at the west end, the tower to the east, about 10 minutes’ walk apart.\n\n"
               "• Shionomisaki lighthouse: you can climb to the top. Visits 9:00–16:00 (to 16:30 May–Sep). The government page gives no fee, so check on site (please check).\n"
               "• Shionomisaki Tower: 9:00–17:00, open every day. The observation deck fee is not on the website (please check). Its sea-view restaurant (11:00–15:30, last order 15:00) serves Kindai farmed-tuna bowls (¥1,900), whitebait bowls (¥1,300) and more.\n"
               "• Sunset in Wakayama is around 16:50 in December (National Astronomical Observatory). In winter you can watch the sun go down into the sea and still catch the 17:28 bus from the tower.\n"
               "• Bus: the Shionomisaki–Izumo line from Kushimoto Station, about 15–20 minutes, ¥200. Buses run either way round a loop (“Shionomisaki-mawari” and “Izumo-mawari”), both passing the cape and returning to the station. Tell the driver your stop (Shionomisaki Todai-mae or Shionomisaki Kanko Tower) if unsure.\n"
               "• The sunrise photos were taken on 1 January."),
        gmaps=[gm("潮岬観光タワー（バス停）", "Shionomisaki Tower (bus stop)", 33.437799, 135.761470, "潮岬観光タワー"),
               gm("望楼の芝", "Boro-no-Shiba lawn", 33.437381, 135.762813, "望楼の芝"),
               gm("潮岬灯台", "Shionomisaki lighthouse", 33.437574, 135.754370, "潮岬灯台")],
        links=[link("official", "潮岬観光タワー（営業時間・レストラン）", "Shionomisaki Tower (hours and restaurant, Japanese)", U["tower"]),
               link("info", "潮岬灯台（国土交通省）", "Shionomisaki lighthouse (MLIT, Japanese)", U["lighthouse"]), CBUS],
        rows=[row("hours", "灯台 9:00〜16:00（5〜9月16:30）。タワー 9:00〜17:00", "Lighthouse 9:00–16:00 (16:30 May–Sep). Tower 9:00–17:00"),
              row("food", "タワーのレストラン 11:00〜15:30（L.O.15:00）、年中無休", "Tower restaurant 11:00–15:30 (last order 15:00), open every day"),
              row("fee", "灯台・タワーの展望台の料金は要確認", "Lighthouse and tower fees: please check"),
              row("bus", "串本駅⇔潮岬 約15〜20分、200円", "Kushimoto Station ⇔ cape about 15–20 min, ¥200")],
        tip=T("灯台の参観時間は国土交通省のインフラツーリズムのページ、タワーは運営会社の公式サイト、バスは串本町の時刻表、日の入りは国立天文台の暦（和歌山市）で確かめました。",
              "Lighthouse hours from the MLIT infrastructure-tourism page, the tower from its operator’s website, buses from the town timetable, sunset from the National Astronomical Observatory (Wakayama city).")),

    oshima=dict(
        name=T("紀伊大島：トルコ記念館・樫野埼灯台・海金剛", "Kii-Oshima: the Turkish Memorial, Kashinozaki lighthouse and Kaikongo cliffs"),
        kind=T("島の東の端（橋でつながる島）", "The eastern tip of an island linked by bridge"),
        caution=T("帰りの最終バスは樫野灯台口16:56（その次は19:04）", "Last useful bus back: Kashino Todai-guchi 16:56 (next 19:04)"),
        blurb=T("1890年にトルコの軍艦エルトゥールル号が沈み、島の人たちが乗組員を助けた場所。白い石造りの灯台の先に、太平洋が広がります。",
                "Where the Ottoman frigate Ertuğrul sank in 1890 and the islanders rescued its crew. Beyond a white stone lighthouse, the Pacific opens out."),
        lat=33.46921, lng=135.85845,
        body=T("串本の町から、くしもと大橋を渡ってバスで約45分。バス停「樫野灯台口」で降りると、トルコ記念館、エルトゥールル号の慰霊碑、樫野埼灯台が歩いて数分の範囲にあります。\n\n"
               "・トルコ記念館：遭難と救助のできごとを、写真や船の模型で伝える記念館。9:00〜17:00、大人500円、小中高生250円（和歌山県の広報誌の案内）。休館日は資料によって「年中無休」と「木曜（夏休みは無休）」の両方の記載があるので要確認。\n"
               "・樫野埼灯台：白い石造りの灯台。灯台の先は、波の打ち寄せる岬です。\n"
               "・海金剛（うみこんごう）：とがった岩が海から突き出す断崖。樫野灯台口から南へ歩いて15分ほど。\n"
               "・バス（大島線、200円）：串本駅8:57・11:26・13:44・16:02発→樫野灯台口9:41・12:10・14:28・16:46着。帰りは樫野灯台口10:01・12:25・14:43・16:56・19:04発（串本駅まで44分）。冬は16:56のバスのころには暗くなり始めるので、海金剛から早めに戻ります。\n"
               "・まわりに食事のできる店はありますが、営業時間を公式で確かめられなかったので、お昼は串本で済ませてから行くのが安心です。",
               "From Kushimoto town, cross the Kushimoto Ohashi bridge: about 45 minutes by bus. From the Kashino Todai-guchi stop, the Turkish Memorial and Museum, the Ertuğrul memorial and Kashinozaki lighthouse are all within a few minutes’ walk.\n\n"
               "• Turkish Memorial and Museum: tells the story of the wreck and the rescue with photos and a model of the ship. 9:00–17:00, ¥500 (adult), ¥250 (school age), per a Wakayama prefecture publication. Sources disagree on closing days (“open every day” vs “Thursdays, except in summer holidays”), so please check.\n"
               "• Kashinozaki lighthouse: a white stone lighthouse, with the wave-beaten cape beyond.\n"
               "• Kaikongo: jagged rocks rising from the sea below the cliffs, about 15 minutes’ walk south of the bus stop.\n"
               "• Bus (Oshima line, ¥200): Kushimoto Station 8:57, 11:26, 13:44, 16:02 → Kashino Todai-guchi 9:41, 12:10, 14:28, 16:46. Back: 10:01, 12:25, 14:43, 16:56, 19:04 (44 minutes to the station). In winter it starts to get dark around the 16:56 bus, so leave Kaikongo early.\n"
               "• There are places to eat nearby, but their hours couldn’t be confirmed from official sources: have lunch in Kushimoto before you go."),
        gmaps=[gm("トルコ記念館", "Turkish Memorial and Museum", 33.46921, 135.85845, "トルコ記念館 串本"),
               gm("樫野埼灯台", "Kashinozaki lighthouse", 33.471603, 135.861936, "樫野埼灯台"),
               gm("海金剛", "Kaikongo cliffs", 33.461868, 135.853730, "海金剛 串本"),
               gm("樫野灯台口（バス停）", "Kashino Todai-guchi bus stop", 33.469037, 135.857014, "樫野灯台口")],
        links=[CBUS, link("info", "トルコ記念館（和歌山県の広報誌「和」）", "Turkish Memorial (Wakayama prefecture magazine, Japanese)", U["toruko"]),
               link("official", "「海難1890」と串本（串本町）", "Kushimoto and the 1890 shipwreck (Kushimoto town, Japanese)", U["kainan"])],
        rows=[row("hours", "トルコ記念館 9:00〜17:00（休館日は要確認）", "Turkish Memorial 9:00–17:00 (closing days: please check)"),
              row("fee", "トルコ記念館 大人500円", "Turkish Memorial ¥500 (adult)"),
              row("bus", "串本駅⇔樫野灯台口 44分、200円", "Kushimoto Station ⇔ Kashino Todai-guchi 44 min, ¥200")],
        tip=T("バスは串本町の時刻表で確かめました。トルコ記念館の時間・料金は和歌山県の広報誌「和」vol.58（2025年ごろ）の案内で、記念館の公式サイトは見つかりませんでした。",
              "Buses from the town timetable. Turkish Memorial hours and fee from the Wakayama prefecture magazine “Nagomi” vol.58 (around 2025); no official website was found.")),

    kaeri=dict(
        name=T("串本駅から帰る", "Back from Kushimoto Station"),
        kind=T("駅", "Station"),
        blurb=T("夕方の串本駅から、特急か普通列車で宿へ戻ります。", "From Kushimoto Station in the evening, take the express or a local train back to your hotel."),
        lat=33.475435, lng=135.781900,
        body=T("・串本→白浜：くろしお30号15:57→16:50、普通16:55→18:02、普通18:16→19:44、くろしお36号18:38→19:30、普通20:13→21:24（これが最後）。\n"
               "・白浜駅から白浜温泉へのバス：19:35・20:10・21:13発（白浜バスセンターまで13分、340円）。21:13が最後なので、20:13の普通に乗るとタクシーになります。\n"
               "・串本→紀伊勝浦：普通18:17→18:57、くろしお17号18:38→19:10、くろしお21号20:50→21:23、普通20:59→21:38、普通21:57→22:36（これが最後）。\n"
               "・水曜は萬口が休み。白浜に戻る人は、白浜駅からのバスで途中の「とれとれ市場前」で降りて、市場の海鮮寿司（観光協会の案内で21:15ラストオーダー、不定休）で晩ごはんにする手もあります。",
               "• Kushimoto → Shirahama: Kuroshio 30 15:57 → 16:50; local 16:55 → 18:02; local 18:16 → 19:44; Kuroshio 36 18:38 → 19:30; local 20:13 → 21:24 (the last).\n"
               "• Buses from Shirahama Station to the onsen town: 19:35, 20:10 and 21:13 (13 minutes to Shirahama Bus Center, ¥340). The 21:13 is the last, so if you take the 20:13 local you will need a taxi.\n"
               "• Kushimoto → Kii-Katsuura: local 18:17 → 18:57; Kuroshio 17 18:38 → 19:10; Kuroshio 21 20:50 → 21:23; local 20:59 → 21:38; local 21:57 → 22:36 (the last).\n"
               "• Manko is closed on Wednesdays. Heading back to Shirahama, you can get off the bus from Shirahama Station at Toretore Market and eat seafood sushi there (last order 21:15, irregular closures, per the tourism association)."),
        gmaps=[gm("JR串本駅", "JR Kushimoto Station", 33.475435, 135.781900, "JR串本駅")],
        links=[JR],
        rows=[row("train", "白浜へ 18:38 くろしお36号（19:30着）。最後は20:13の普通", "To Shirahama: Kuroshio 36 at 18:38 (19:30). Last: 20:13 local"),
              row("train", "紀伊勝浦へ 18:17 普通（18:57着）。最後は21:57の普通", "To Kii-Katsuura: 18:17 local (18:57). Last: 21:57 local")],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました（同じ時刻）。", "Times from a route planner for 3 and 5 December 2026 (the same).")),
)

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
LATE = dict(
    file="kushimoto.json", course="late",
    order=["shirahama", "eki", "hashikui", "misaki", "oshima", "kaeri"],
    default=["hashikui", "misaki"],
    spots=dict(
        shirahama=dict(
            pre=T("白良浜9:22（白浜バスセンター9:24）の明光バスで白浜駅9:37着（340円）。10:12の特急くろしお1号で串本11:06着。安く行くなら10:59の普通（串本12:09着）ですが、そのときは橋杭岩のお昼が遅くなります。",
                  "Take the 9:22 Meiko bus from Shirarahama (9:24 from Shirahama Bus Center) to Shirahama Station (9:37, ¥340), then the 10:12 Kuroshio 1 express to Kushimoto (11:06). The cheaper 10:59 local arrives at 12:09, which makes lunch at Hashikui-iwa late."),
            time=(DEP, "白浜10:12 くろしお1号（串本11:06）", "Shirahama 10:12, Kuroshio 1 (Kushimoto 11:06)")),
        eki=dict(
            name=T("串本駅（着）", "Kushimoto Station (arrive)"),
            pre=T("11:06着。橋杭岩へは駅前から国道42号を東へ歩いて25分ほど。バスなら12:08発（3分、200円）。自転車を借りるなら駅の中の観光協会で。",
                  "Arrive 11:06. Hashikui-iwa is about 25 minutes’ walk east along Route 42, or the 12:08 bus (3 minutes, ¥200). Bikes can be hired at the tourism office inside the station."),
            time=(MOV, "11:10ごろ 歩いて橋杭岩へ（25分）", "Around 11:10, walk to Hashikui-iwa (25 min)")),
        hashikui=dict(
            pre=T("岩の前でお昼。目の前の紀州漁飯 空海（月・火・金・土・日）か、橋杭観光センター（木曜も営業）で。水曜はどちらも休みなので、お昼は潮岬観光タワーのレストランへ（ラストオーダー15:00）。13:57のバスで串本駅14:00着。",
                  "Lunch facing the rocks: Kishu Ryomeshi Kukai (Mon, Tue, Fri, Sat, Sun) or the Hashikui-iwa visitor centre (also open Thursdays). Both close on Wednesdays; then eat at the Shionomisaki tower restaurant instead (last order 15:00). Take the 13:57 bus back to the station (14:00)."),
            time=(VIS, "11:35〜13:55（お昼を含む）", "11:35–13:55 (with lunch)")),
        misaki=dict(
            pre=T("串本駅14:26発の潮岬まわりのバスで潮岬灯台前14:41着。先に灯台（参観16:00まで）、それから望楼の芝を東へ歩いて、タワーへ。12月は16時50分ごろ日が沈みます。帰りは潮岬観光タワー17:28発のバスで串本駅17:47着。夏は日の入りが19時すぎなので、19:16発（串本駅19:33着）のバスまでいられます。",
                  "The 14:26 “Shionomisaki-mawari” bus from the station reaches Shionomisaki Todai-mae at 14:41. Lighthouse first (visits until 16:00), then walk east across the lawn to the tower. In December the sun sets around 16:50. Back on the 17:28 bus from the tower (station 17:47). In summer, with sunset after 19:00, you can stay for the 19:16 bus (station 19:33)."),
            time=(VIS, "14:41〜17:28", "14:41–17:28")),
        oshima=dict(
            pre=T("大島へ行く日は、橋杭岩のかわりに。串本駅11:26発のバスで樫野灯台口12:10着、14:43発で串本駅15:27着。そのあと16:00のバスで潮岬へ行けます（17:28発で戻る）。お昼は、串本駅のまわりで食べ物を用意してから乗るのが安心です。",
                  "If you go to the island, do it instead of Hashikui-iwa: the 11:26 bus from the station reaches Kashino Todai-guchi at 12:10; the 14:43 back arrives 15:27. You can then still take the 16:00 bus to the cape (back on the 17:28). Buy something to eat near the station before you board."),
            time=(VIS, "12:10〜14:43（選んだとき）", "12:10–14:43 (if chosen)")),
        kaeri=dict(
            name=T("串本駅で晩ごはん（萬口）、白浜へ", "Dinner at Manko by the station, then back to Shirahama"),
            pre=T("潮岬から17:47に戻ったら、駅のすぐ前の萬口でかつお茶漬け（水曜休み）。18:38の特急くろしお36号で白浜19:30着、駅前19:35のバスで白浜バスセンター19:48着。",
                  "Back from the cape at 17:47, have katsuo-chazuke at Manko right by the station (closed Wednesdays). The 18:38 Kuroshio 36 reaches Shirahama at 19:30; the 19:35 bus from the station gets you to Shirahama Bus Center at 19:48."),
            time=(DEP, "串本18:38 くろしお36号（白浜19:30）", "Kushimoto 18:38, Kuroshio 36 (Shirahama 19:30)")),
    ),
)

EARLY = dict(
    file="kushimoto-early.json", course="early",
    order=["katsuura", "hashikui", "misaki", "eki", "oshima", "kaeri"],
    default=["hashikui", "misaki", "oshima"],
    spots=dict(
        katsuura=dict(
            pre=T("8:49の特急くろしお16号で串本9:22着。普通列車なら7:09発（7:47着）。10:05発の普通（10:43着）にするなら、橋杭岩は外して、10:51のバスで潮岬へ。",
                  "Take the 8:49 Kuroshio 16 express to Kushimoto (9:22), or the 7:09 local (7:47). If you take the 10:05 local (10:43), skip Hashikui-iwa and catch the 10:51 bus to the cape."),
            time=(DEP, "紀伊勝浦8:49 くろしお16号（串本9:22）", "Kii-Katsuura 8:49, Kuroshio 16 (Kushimoto 9:22)")),
        hashikui=dict(
            pre=T("串本駅から国道42号を東へ歩いて25分ほど。朝の光の中の岩の列を見て、道の駅の2階の展望スペースへ（9:00から）。10:24のバスで串本駅10:27着。",
                  "About 25 minutes’ walk east along Route 42 from the station. See the rocks in the morning light and go up to the roadside station’s viewing area (from 9:00). The 10:24 bus gets you back to the station at 10:27."),
            time=(VIS, "9:50〜10:24", "9:50–10:24")),
        misaki=dict(
            pre=T("串本駅10:51発の出雲まわりのバスで潮岬観光タワー11:10着。タワーから望楼の芝を西へ歩いて灯台へ（10分ほど）。灯台前12:17発の潮岬まわりのバスで串本駅12:38着。水曜は串本の店が休みなので、タワーのレストラン（11:00から）でお昼を先に。",
                  "The 10:51 “Izumo-mawari” bus reaches Shionomisaki Tower at 11:10. Walk west across the lawn to the lighthouse (about 10 minutes). The 12:17 “Shionomisaki-mawari” bus from Todai-mae gets you to the station at 12:38. On Wednesdays, when Kushimoto’s restaurants close, eat at the tower restaurant first (from 11:00)."),
            time=(VIS, "11:10〜12:17", "11:10–12:17")),
        eki=dict(
            name=T("串本駅でお昼（萬口のかつお茶漬け）", "Lunch by Kushimoto Station (katsuo-chazuke at Manko)"),
            pre=T("潮岬から12:38に戻ったら、駅のすぐ前の萬口でお昼（水曜休み）。13:44の大島行きのバスに乗ります。",
                  "Back from the cape at 12:38, have lunch at Manko right by the station (closed Wednesdays), then catch the 13:44 bus to the island."),
            time=(VIS, "12:40〜13:40", "12:40–13:40")),
        oshima=dict(
            pre=T("串本駅13:44発の大島線で樫野灯台口14:28着。トルコ記念館（17:00まで）、慰霊碑、樫野埼灯台、海金剛へ。帰りは樫野灯台口16:56発で串本駅17:40着。",
                  "The 13:44 Oshima line bus reaches Kashino Todai-guchi at 14:28. Visit the Turkish Memorial (until 17:00), the memorial stone, Kashinozaki lighthouse and Kaikongo. Back on the 16:56 bus (station 17:40)."),
            time=(VIS, "14:28〜16:56", "14:28–16:56")),
        kaeri=dict(
            name=T("串本駅から紀伊勝浦へ", "Back from Kushimoto to Kii-Katsuura"),
            pre=T("17:40に串本駅に着いたら、18:17の普通（紀伊勝浦18:57着、510円）か、18:38の特急くろしお17号（19:10着）で勝浦へ。晩ごはんは勝浦の港町で。",
                  "Back at the station at 17:40, take the 18:17 local (Kii-Katsuura 18:57, ¥510) or the 18:38 Kuroshio 17 (19:10). Have dinner in the port town of Katsuura."),
            time=(DEP, "串本18:17 普通（紀伊勝浦18:57）", "Kushimoto 18:17 local (Kii-Katsuura 18:57)")),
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


for C in (LATE, EARLY):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    start = C["order"][0]
    fixed = (start, "eki", "kaeri")
    picks = [N[k] for k in C["order"] if k not in fixed]
    auto = {str(N[k]): {"always": True} for k in fixed}
    default = ns(*C["default"])
    if C is LATE:
        sections = [
            {"first": 1, "last": 1, "area": T("白浜 → 串本", "Shirahama → Kushimoto"), "title": T("特急くろしおで本州の南の端へ", "The Kuroshio express to the southern tip of Honshu")},
            {"first": N["eki"], "last": N["hashikui"], "area": T("串本", "Kushimoto"), "title": T("海に並ぶ岩の前でお昼", "Lunch facing the line of rocks")},
            {"first": N["misaki"], "last": N["oshima"], "area": T("潮岬・紀伊大島", "Shionomisaki and Kii-Oshima"), "title": T("本州最南端の岬で夕日を", "Sunset at Honshu’s southern tip")},
            {"first": N["kaeri"], "last": N["kaeri"], "area": T("串本 → 白浜", "Kushimoto → Shirahama"), "title": T("かつお茶漬けを食べて、白浜へ", "Katsuo-chazuke, then back to Shirahama")},
        ]
        hints = [
            h("oshima", {"any": ns("oshima"), "andAny": ns("hashikui")},
              "大島と橋杭岩の両方は、この時間割では回れません。大島に行く日は橋杭岩を外してください（11:26のバスで大島へ、14:43発で戻って16:00のバスで潮岬へ）。",
              "This timetable can’t fit both the island and Hashikui-iwa. On an island day, drop Hashikui-iwa (11:26 bus to the island, back on the 14:43, then the 16:00 bus to the cape)."),
            h("misaki", {"any": ns("oshima")},
              "大島へ行った日は、串本駅16:00発の出雲まわりのバスで潮岬観光タワー16:19着。夕日を見て、17:28発で戻ります。",
              "After the island, take the 16:00 “Izumo-mawari” bus to Shionomisaki Tower (16:19), watch the sunset and come back on the 17:28."),
            h("kaeri", {"none": ns("misaki")},
              "潮岬に寄らない日は、15:57の特急くろしお30号（白浜16:50着）で早めに帰り、白浜で円月島の夕日を見るのもおすすめです。",
              "Skipping the cape? Take the 15:57 Kuroshio 30 (Shirahama 16:50) and catch the sunset at Engetsu Island in Shirahama instead."),
        ]
        note = "「白浜から」。白良浜9:22→白浜駅10:12 くろしお1号→串本11:06→歩いて橋杭岩（お昼）→13:57のバス→串本駅14:26→潮岬14:41〜17:28→串本駅17:47、萬口→18:38 くろしお36号→白浜19:30。"
    else:
        sections = [
            {"first": 1, "last": 1, "area": T("紀伊勝浦 → 串本", "Kii-Katsuura → Kushimoto"), "title": T("朝の特急で串本へ", "A morning express to Kushimoto")},
            {"first": N["hashikui"], "last": N["misaki"], "area": T("橋杭岩・潮岬", "Hashikui-iwa and Shionomisaki"), "title": T("朝の岩の列と、本州最南端の岬", "The rocks in morning light, and Honshu’s southern tip")},
            {"first": N["eki"], "last": N["oshima"], "area": T("串本・紀伊大島", "Kushimoto and Kii-Oshima"), "title": T("かつお茶漬けを食べて、島の東の端へ", "Katsuo-chazuke, then out to the island’s eastern tip")},
            {"first": N["kaeri"], "last": N["kaeri"], "area": T("串本 → 紀伊勝浦", "Kushimoto → Kii-Katsuura"), "title": T("夕方の電車で勝浦へ", "An evening train back to Katsuura")},
        ]
        hints = [
            h("eki", {"none": ns("oshima")},
              "大島に行かない日は、お昼のあと串本海中公園へ（串本駅から無料の送迎シャトルバス。時刻は公式サイトで）。",
              "Not going to the island? After lunch, try Kushimoto Marine Park (free shuttle bus from the station; times on its website)."),
            h("misaki", {"none": ns("hashikui")},
              "橋杭岩に寄らない日は、10:05の普通（串本10:43着）でも10:51のバスに間に合います。",
              "Skipping Hashikui-iwa? The 10:05 local (Kushimoto 10:43) still makes the 10:51 bus."),
        ]
        note = "「紀伊勝浦から」。紀伊勝浦8:49 くろしお16号→串本9:22→歩いて橋杭岩→10:24のバス→串本駅10:51→潮岬11:10〜12:17→串本駅12:38、萬口でお昼→13:44のバス→紀伊大島14:28〜16:56→串本駅17:40→18:17 普通→紀伊勝浦18:57。"
    data = {
        "id": "kushimoto", "course": C["course"],
        "_note": "串本・潮岬の1日（白浜か紀伊勝浦に泊まって。kushimoto/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（潮岬・串本駅 2023-01-01、紀伊勝浦駅 2024-09・2025-07、白浜駅 2024-09）と、橋杭岩・紀伊大島・潮岬の昼の写真は Wikimedia Commons（一覧は scripts/kushimoto_web_photos.json）。"
                 + "info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。このファイルは scripts/build_kushimoto_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 2 if C is LATE else 2, "last": len(C["order"])},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。出発の駅、串本駅、帰りの電車は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": "../images/kushimoto/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
