#!/usr/bin/env python3
"""仁淀ブルーの1日（高知市内のホテルから、車なし）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_niyodo_data.py   （そのあと python3 scripts/sync_niyodo.py）
- data/routes/niyodo.json          … nikobuchi ＝にこ淵（毎日。最初に開く）6か所：
    高知駅バスターミナル8:52の路線バス → 程野入口から歩いて にこ淵 → 帰りのバスを岩村で降りて 土佐和紙工芸村くらうど（お昼・紙すき）
    →（名越屋沈下橋）→ 伊野の町と仁淀川 → JRで高知に戻って夜
- data/routes/niyodo-nakatsu.json  … nakatsu ＝中津渓谷（月〜土。日曜は帰りが遅くなる。祝日はバスがない）4か所：
    JRで佐川 → 黒岩観光バスで名野川 → ゆの森でお昼 → 中津渓谷 → 14:50のバスとJRで高知に戻って夜
- 車を運転しない人が前提。高知市内のホテル（高知駅〜はりまや橋）を9時前後に出る。
  にこ淵と中津渓谷はバスの本数が少なく、同じ日には回れない（にこ淵の帰りは伊野13:49着で、佐川10:55のバスに間に合わない）。
  安居渓谷（やすいけいこく）はバスの先が町民バス（1日2〜3本）だけで、仁淀ブルー観光協議会も「あまり現実的ではない」としているので、
  コースには入れず、3か所を1日で回る公式の観光タクシー（2026年12月31日までの設定）を紹介している
- 時刻：県交北部交通（程野入口・岩村）は乗換案内（2026年12月3日（木）・6日（日））といの町観光協会のアクセスガイド（2026年6月）。
  黒岩観光バスは公式の時刻表（2025年3月15日改正）と乗換案内。JRは乗換案内。JR四国は2027年3月ごろにダイヤ改正があるはずなので、そのあと確かめ直す
- いの町紙の博物館は改修工事で2026年11月16日〜2027年3月31日 臨時休館（公式）。紙すきは土佐和紙工芸村くらうどの体験実習館でできる
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 写真：オーナーの写真は images/niyodo/<スポットのid>-<番号>.jpg（いの町は 2025-09-12 と 2026-09-13、高知は 2025-09-12。写真アプリと四国のページ shikoku/img から）。
  にこ淵・中津渓谷・くらうど・名越屋沈下橋・佐川は Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/niyodo_web_photos.json）。
  オーナーはにこ淵・中津渓谷・くらうどには行っていないので、文章は中立に書いている
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "niyodo"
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
            "page": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/{ID}_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, *ns: [f"{sid}-{i}.jpg" for i in ns]
PHOTOS = dict(
    start=own("start", 1, 2),
    nikobuchi=W("nikobuchi"),
    qraud=W("qraud"),
    chinka=W("chinka"),
    ino=own("ino", 1, 2, 3, 4, 5, 6, 7),
    sakawa=W("sakawa"),
    nakatsu=W("nakatsu"),
    yoru=own("yoru", 2, 3, 1),
)

D1, D2, D3 = "2026-12-03", "2026-12-05", "2026-12-06"     # 乗換案内で確かめた日：木曜・土曜・日曜
U = dict(
    ino_bus="https://www.inofan.jp/information/news/n5068/",
    ino_spots="https://www.inofan.jp/spot/",
    qraud="https://www.inofan.jp/spot/lodging/n64/", kamisuki="https://www.inofan.jp/spot/recommended/n346/",
    chinka="https://www.inofan.jp/spot/nature/n139/", sugimoto="https://www.inofan.jp/spot/rest/n136/",
    kamihaku="https://kamihaku.com/", kamihaku_close="https://kamihaku.com/info/7473",
    nb_niko="https://niyodoblue.jp/feature/detail.php?id=6", nb_yasui="https://niyodoblue.jp/feature/detail.php?id=7",
    nb_naka="https://niyodoblue.jp/feature/detail.php?id=8", nb_taxi="https://niyodoblue.jp/taxi_new/detail.php?id=11",
    nb_yunomori="https://niyodoblue.jp/hotel/detail.php?id=26", nb_kamimachi="https://niyodoblue.jp/spot/detail.php?id=166",
    yunomori="https://www.yunomori.jp/", yunomori_rest="https://hpdsp.jp/nakatukeikokuyunomori/restaurant",
    kurokan="http://kurokan.net/charge.html", kurokan_go="http://kurokan.net/pdf/kawado_2025.pdf", kurokan_back="http://kurokan.net/pdf/sakawa_2025.pdf",
    tosaden_bus="https://www.tosaden.co.jp/bus/rosen/timetable/",
    icoca="https://www.jr-shikoku.co.jp/icoca/icoca03-area.html",
    jr_info="https://www.jr-shikoku.co.jp/info/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s4012.html",
    kochi="../kochi/", hirome="https://www.hirome.co.jp/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("高知駅バスターミナル→程野入口（平日）", q("高知駅バスターミナル", "程野入口", D1, "07:00"), "県交北部交通 北浦橋−長沢線 程野入口行 8:52発（1番のりば）→10:27着、1,830円。次は11:34発→13:09着、13:35発→15:10着"),
    ("高知→程野入口（土曜・日曜）", q("高知", "程野入口", D3, "08:30"), "8:52発→10:27着（12月5日・6日も同じ）"),
    ("JR伊野駅からバスで行く にこ淵アクセスガイド（いの町観光協会、2026年6月24日）", U["ino_bus"],
     "伊野駅→程野入口 約50分、1,430円。行き 7:34・9:32・10:49・12:14・14:15・15:20。帰り 程野入口 9:19・11:23・12:54・14:54・16:38・17:34（17:34は土日祝運休）。程野入口からにこ淵まで約2km・徒歩約30分、やや上り坂。入水・飲食・火気・喫煙・ポイ捨て禁止"),
    ("程野入口→岩村（平日・日曜）", q("程野入口", "岩村〔県交北部交通〕", D1, "12:50"), "12:54発→13:33着、1,160円（12月6日も同じ）"),
    ("岩村→高知（平日・日曜）", q("岩村〔県交北部交通〕", "高知", D1, "15:00"), "15:33発 高知駅バスターミナル行→高知駅バスターミナル16:32着（960円）。伊野駅15:49で降りてJR 16:02発→高知16:25着でも"),
    ("岩村→高知駅バスターミナル（夕方）", q("岩村〔県交北部交通〕", "高知駅バスターミナル", D1, "17:00"), "17:17発→18:16着、960円（12月6日も同じ）"),
    ("伊野→高知（夕方）", q("伊野", "高知", D1, "16:40"), "普通 16:57→17:22、17:26→17:45（330円）。特急あしずり12号 16:51→17:04"),
    ("にこ淵（仁淀ブルー観光協議会）", U["nb_niko"], "2025年2月26日に滝つぼまでの新しい遊歩道（前半ゆるいスロープ、後半は段差の小さな階段）。入口付近に公衆トイレ。入水・飲食は厳禁。遊歩道の入口に協力金箱。最寄りのバス停は程野入口か土居"),
    ("土佐和紙工芸村くらうど（いの町観光協会）", U["qraud"], "レストラン ランチ11:00〜14:30（LO14:00）、ティータイム10:00〜15:00。SPA（日帰り入浴）11:00〜20:00（19:30受付終了）大人800円。定休日 水曜（繁忙期は休みなし）。JR伊野駅からバスで15分、岩村下車すぐ"),
    ("紙漉き体験（いの町観光協会）", U["kamisuki"], "土佐和紙工芸村 和紙体験実習館 9:00〜17:00（最終受付16:00）、水曜休み（繁忙期は休みなし）。はがき8枚か色紙2枚 無地500円（約40分）・草花入り800円（約90分）。20人以上は予約"),
    ("いの町紙の博物館（公式）", U["kamihaku_close"], "施設の改修工事のため、2026年11月16日（月）〜2027年3月31日（水）臨時休館"),
    ("名越屋沈下橋（いの町観光協会）", U["chinka"], "吾川郡いの町勝賀瀬。仁淀川の最下流にある全長191mの沈下橋。今も住民の生活道で、車が来たら待避所へよける。くらうどから車で約3分"),
    ("中津渓谷（仁淀ブルー観光協議会）", U["nb_naka"], "雨竜の滝。入口から雨竜の滝を経て石柱までの往復は約1.5時間。佐川駅から黒岩観光バスの川渡行きで名野川下車、車道を約700m。佐川駅発の多くは大崎止まり。GW・お盆・11月の土日祝は混む。遊歩道はすべりやすい"),
    ("黒岩観光バス 佐川→川渡（2025年3月15日改正）", U["kurokan_go"], "佐川10:55発→名野川11:29（★印）。ほかに佐川13:45発→名野川14:19（○印）、16:10発→16:44（★印）。○は日曜・祝日運休、☆（表では★）は祝日運休、元日は全便運休"),
    ("黒岩観光バス 川渡→佐川（2025年3月15日改正）", U["kurokan_back"], "名野川12:02発（★）→佐川12:40、14:50発（○）→15:28、17:32発（★）→18:10"),
    ("黒岩観光バス 運賃表", "http://kurokan.net/pdf/c_kawado1.pdf", "佐川→名野川 980円"),
    ("高知→名野川（平日・日曜）", q("高知", "名野川", D1, "09:30"), "普通 9:34→佐川10:33（630円）、または特急あしずり1号 9:51→佐川10:15。佐川駅10:55発→名野川11:29（980円）。12月6日（日）も同じ"),
    ("名野川→高知（平日・土曜・日曜）", q("名野川", "高知", D2, "12:00"), "平日・土曜：12:02発、14:50発→佐川15:28、JR 15:37→高知16:41。日曜は14:50発がなく、17:32発→佐川18:10、JR 18:34→高知19:24"),
    ("佐川→高知（夕方）", q("佐川", "高知", D1, "15:30"), "普通15:37→16:41、16:16→17:22、特急あしずり12号16:38→17:04（自由席760円をたす）"),
    ("中津渓谷ゆの森（仁淀ブルー観光協議会）", U["nb_yunomori"], "日帰り入浴 大人850円（桜・紅葉・年末年始・GW・SW・夏は+100円）、11:00〜20:30（19:30受付終了）。レストラン ポンテ 11:30〜14:00（LO13:30）・17:00〜19:30。定休日 火曜（祝日なら翌日）、水曜（月2回ほど）、12/31〜1/1。12〜2月は火・水・木と3日続けて休む場合あり"),
    ("中津渓谷ゆの森（公式）", U["yunomori_rest"], "レストラン「ポンテ」ランチ11:30〜14:00（13:30ラストオーダー）。休業日 毎週火曜（祝日の場合翌日）・大晦日・元旦・水木不定休あり"),
    ("上町地区（仁淀ブルー観光協議会）", U["nb_kamimachi"], "佐川町の中心部、藩政時代の商家と酒蔵の町並み。司牡丹の酒蔵"),
    ("安居渓谷（仁淀ブルー観光協議会）", U["nb_yasui"], "狩山口から先は町民バス（1日3本、曜日によって2本）で「あまり現実的ではありません」"),
    ("仁淀ブルー3か所の観光タクシー（仁淀ブルー観光協議会）", U["nb_taxi"], "にこ淵・中津渓谷・安居渓谷と名越屋沈下橋、約8時間、昼食つき。1人当たり 1名58,900円・2名30,500円・3名21,100円・4名16,400円。利用日の5日前（土日祝を除く）までに申込。火・水曜と混雑日は除外。高知市内・伊野駅で乗り降り。期間 2025年3月24日〜2026年12月31日"),
    ("JR四国 ICOCAのご利用可能エリア（2024年3月現在）", U["icoca"], "高知県の駅は入っていない"),
    ("日の入り（高知）12月", U["sun_dec"], "12月1日16:58、12月15日16:59"),
]]

JR = link("info", "JR四国 列車運行情報", "JR Shikoku service status", U["jr_info"])
INO_BUS = link("timetable", "にこ淵へのバス（いの町観光協会）", "Bus guide to Nikobuchi (Ino tourism, Japanese)", U["ino_bus"])
TAXI = link("info", "仁淀ブルーの観光タクシー（3か所・8時間）", "Niyodo Blue sightseeing taxi (3 spots, 8 h, Japanese)", U["nb_taxi"])

N_TAXI_END = notice(
    "観光タクシーの設定は2026年12月31日まで", "Sightseeing taxi listed until 31 Dec 2026",
    "公式のページでは、3か所を回る観光タクシーの期間が2026年12月31日までになっています。2027年に使うときは、仁淀ブルー観光協議会のサイトで確かめてください。",
    "The official page lists the three-spot taxi until 31 December 2026. For 2027, check the Niyodo Blue tourism council’s site.",
    U["nb_taxi"], start="2026-12-01", to="2027-03-31")
N_KAMIHAKU = notice(
    "紙の博物館は2027年3月31日まで休館", "Paper Museum closed until 31 March 2027",
    "いの町紙の博物館は、改修工事で2026年11月16日〜2027年3月31日が臨時休館です（公式）。紙すきは土佐和紙工芸村くらうどでできます。",
    "The Ino-cho Paper Museum is closed for works from 16 November 2026 to 31 March 2027 (official). You can try paper-making at Tosa Washi Kogeimura Qraud instead.",
    U["kamihaku_close"], start="2026-11-16", to="2027-03-31")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    start=dict(
        name=T("高知駅バスターミナル（出発）", "Kochi Station bus terminal (start)"), kind=T("路線バス（県交北部交通）", "Local bus (Kenko Hokubu Kotsu)"),
        caution=T("バスもJRも交通系ICカード（Suica・ICOCAなど）は使えないと考えて、現金を用意", "Assume Suica/ICOCA won’t work on the buses or JR here. Carry cash"),
        blurb=T("にこ淵へは、高知駅の北側のバスターミナルから1本。山あいの川沿いを1時間半ほど走ります。",
                "One bus from the terminal on the north side of Kochi Station runs all the way, about 90 minutes along mountain rivers."),
        lat=33.56756, lng=133.54440,
        body=T("・にこ淵の最寄りのバス停「程野入口（ほどのいりぐち）」へは、県交北部交通の「程野入口行」が高知駅バスターミナル8:52発（1番のりば）→程野入口10:27着、1,830円。平日も土日も同じ時刻です（乗換案内、2026年12月）。高知城前や伊野駅前も通ります。\n"
               "・JRで伊野へ行き、伊野駅9:32発の同じバスに乗ってもかまいません（伊野駅→程野入口1,430円）。\n"
               "・JR四国でICOCAなどの交通系ICカードが使えるのは香川県の一部の区間だけで、高知県の駅は入っていません（JR四国、2024年3月現在）。バスも現金を用意しておくと安心です。\n"
               "・にこ淵では食べたり飲んだりできず、お昼は13時半すぎになります。朝ごはんをしっかり食べて、飲み物を持って行きましょう。",
               "• For Nikobuchi, the Kenko Hokubu Kotsu bus “bound for Hodono-iriguchi” leaves Kochi Station Bus Terminal at 8:52 (stand 1) and reaches Hodono-iriguchi at 10:27, ¥1,830, at the same time every day (route planner, Dec 2026). It also stops at Kochijo-mae and Ino Station.\n"
               "• You can also take JR to Ino and catch the same bus at Ino Station at 9:32 (Ino → Hodono-iriguchi ¥1,430).\n"
               "• On JR Shikoku, ICOCA and other IC cards only work on some lines in Kagawa; no station in Kochi Prefecture (JR Shikoku, March 2024). Have cash for the bus too.\n"
               "• You can’t eat or drink at Nikobuchi and lunch won’t be until after 13:30, so have a proper breakfast and bring a drink."),
        gmaps=[gm("高知駅バスターミナル", "Kochi Station Bus Terminal", 33.56756, 133.54440, "高知駅バスターミナル")],
        links=[INO_BUS, link("timetable", "県交北部交通の時刻表（とさでん交通）", "Kenko Hokubu bus timetables (Tosaden, Japanese)", U["tosaden_bus"]), JR],
        rows=[row("bus", "高知駅バスターミナル8:52発 → 程野入口10:27着（毎日）", "Kochi Sta. Bus Terminal 8:52 → Hodono-iriguchi 10:27 (daily)"),
              row("fee", "高知駅バスターミナル→程野入口 1,830円（伊野駅から1,430円）", "Kochi Sta. BT → Hodono-iriguchi ¥1,830 (¥1,430 from Ino Station)")],
        cash=True,
        tip=T("バスの時刻と運賃は乗換案内で2026年12月3日（木）・5日（土）・6日（日）を、いの町観光協会のアクセスガイド（2026年6月）と見くらべて確かめました。写真は2025年9月（高知駅）。",
              "Bus times and fares from a route planner (3, 5 and 6 Dec 2026), checked against the Ino tourism association’s access guide (June 2026). Photos: Kochi Station, September 2025.")),

    nikobuchi=dict(
        name=T("にこ淵（にこぶち）", "Nikobuchi"), kind=T("仁淀ブルーの滝つぼ", "Niyodo Blue waterfall pool"),
        caution=T("水に入る・飲食・喫煙は禁止。帰りのバスは程野入口12:54発", "No entering the water, eating, drinking or smoking. Bus back from Hodono-iriguchi at 12:54"),
        blurb=T("光が差すと、緑がかった青に光る滝つぼ。水の神様の化身の大蛇がすむと伝えられる場所です。",
                "A waterfall pool that glows green-blue when the light reaches it, said to be home to a great serpent, an incarnation of the water god."),
        lat=33.70514, lng=133.34110,
        body=T("・仁淀川（によどがわ）の支流の滝つぼで、地元の写真家が「この青こそ仁淀ブルー」と言った場所です（仁淀ブルー観光協議会）。地元の人は神聖な場所として近寄らなかったそうで、水に入ること・飲食・火気・喫煙・ポイ捨ては禁止。静かに眺めます。\n"
               "・バス停「程野入口」から約2km、歩いて30分ほど（少し上り坂の一本道。いの町観光協会）。\n"
               "・2025年2月に、滝つぼまでの新しい遊歩道（前半はゆるいスロープ、後半は段差の小さな階段）ができました。入口の近くに公衆トイレがあり、遊歩道の入口には環境を守るための協力金箱があります。\n"
               "・水の色は日の差し方で変わります。晴れた日の昼ごろがいちばん青く見えやすく、大雨のあとはにごることがあります。岩はすべりやすいので、すべりにくい靴で。\n"
               "・大型連休やお盆は、国道からの道が車で渋滞します。\n"
               "・3か所（にこ淵・中津渓谷・安居渓谷）を1日で回りたいなら、仁淀ブルー観光協議会の観光タクシー（約8時間・昼食つき。2人なら1人30,500円。利用日の5日前までに予約、火・水曜と混む日は設定なし）。\n"
               "・写真は Wikimedia Commons。",
               "• A waterfall pool on a tributary of the Niyodo River, the one a local nature photographer called the true “Niyodo Blue” (Niyodo Blue tourism council). Local people kept away from this sacred place, so entering the water, eating, drinking, fires, smoking and litter are all forbidden. Look quietly.\n"
               "• About 2 km from the Hodono-iriguchi bus stop: a 30-minute walk on a single road with a gentle climb (Ino tourism association).\n"
               "• A new path to the pool opened in February 2025: a gentle slope, then low steps. There are toilets near the entrance and a donation box for upkeep at the start of the path.\n"
               "• The colour changes with the light: around midday on a sunny day it is usually at its bluest; after heavy rain it can turn cloudy. The rocks are slippery, so wear shoes with grip.\n"
               "• In Golden Week and Obon the road in from the highway jams with cars.\n"
               "• To see all three spots (Nikobuchi, Nakatsu Gorge and Yasui Gorge) in one day, the Niyodo Blue tourism council runs a sightseeing taxi: about 8 hours with lunch, ¥30,500 each for two, book 5 days ahead, not on Tuesdays, Wednesdays or peak days.\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("にこ淵", "Nikobuchi", 33.70514, 133.34110, "にこ淵")],
        links=[link("official", "にこ淵（仁淀ブルー観光協議会）", "Nikobuchi (Niyodo Blue tourism council, Japanese)", U["nb_niko"]), INO_BUS, TAXI],
        notices=[N_TAXI_END],
        rows=[row("bus", "程野入口→伊野駅・岩村：9:19・11:23・12:54・14:54・16:38発（平日は17:34発も）", "Hodono-iriguchi → Ino / Iwamura: 9:19, 11:23, 12:54, 14:54, 16:38 (weekdays also 17:34)"),
              row("fee", "見学は無料（入口に協力金箱）", "Free to visit (donation box at the entrance)")],
        tip=T("歩く道とバスはいの町観光協会のアクセスガイド（2026年6月）、遊歩道とトイレは仁淀ブルー観光協議会の公式サイトで確かめました。",
              "Walk and buses from the Ino tourism association’s guide (June 2026); path and toilets from the Niyodo Blue tourism council.")),

    qraud=dict(
        name=T("土佐和紙工芸村 くらうど", "Tosa Washi Kogeimura Qraud"), kind=T("道の駅（お昼・紙すき・お風呂）", "Roadside station (lunch, paper-making, bath)"),
        caution=T("水曜は休み（繁忙期をのぞく）。ランチのラストオーダー14:00", "Closed Wednesdays (except peak seasons). Lunch last order 14:00"),
        blurb=T("仁淀川を見下ろす道の駅。お昼を食べて、土佐和紙の紙すきを体験できます。",
                "A roadside station above the Niyodo River: have lunch, then make your own sheet of Tosa washi."),
        lat=33.57351, lng=133.36605,
        body=T("・にこ淵からの帰りのバスを「岩村」で降りてすぐ。レストランはランチ11:00〜14:30（ラストオーダー14:00）、ティータイム10:00〜15:00（いの町観光協会）。\n"
               "・和紙体験実習館で紙すきができます（9:00〜17:00、最終受付16:00）。はがき8枚か色紙2枚、無地500円で約40分、草花入りは800円で約90分。20人以上でなければ予約はいりません。\n"
               "・薪でわかす薬草のお風呂（SPA、日帰り入浴）11:00〜20:00（19:30受付終了）、大人800円。タトゥーについての決まりは確かめられませんでした（要確認）。\n"
               "・いの町紙の博物館は、2026年11月16日〜2027年3月31日は改修工事で休館（公式）。そのあいだ、紙すきはここで。\n"
               "・写真は Wikimedia Commons。",
               "• Get off the bus back from Nikobuchi at “Iwamura” and it’s right there. Restaurant lunch 11:00–14:30 (last order 14:00), tea time 10:00–15:00 (Ino tourism association).\n"
               "• Paper-making at the washi workshop (9:00–17:00, last start 16:00): eight postcards or two boards, plain ¥500 (about 40 min) or ¥800 with pressed flowers (about 90 min). No booking needed for fewer than 20.\n"
               "• Wood-fired herbal bath (day use) 11:00–20:00 (last entry 19:30), ¥800. Tattoo rules not confirmed (please check).\n"
               "• The Ino-cho Paper Museum is closed for works from 16 Nov 2026 to 31 Mar 2027 (official), so this is the place for paper-making meanwhile.\n"
               "• Photo from Wikimedia Commons."),
        gmaps=[gm("道の駅 土佐和紙工芸村", "Tosa Washi Kogeimura roadside station", 33.57351, 133.36605, "道の駅 土佐和紙工芸村 くらうど")],
        links=[link("info", "土佐和紙工芸村くらうど（いの町観光協会）", "Qraud (Ino tourism association, Japanese)", U["qraud"]),
               link("info", "紙漉き体験（いの町観光協会）", "Paper-making (Ino tourism association, Japanese)", U["kamisuki"])],
        notices=[N_KAMIHAKU],
        rows=[row("hours", "ランチ11:00〜14:30（LO14:00）、紙すき9:00〜17:00（最終受付16:00）、SPA 11:00〜20:00（受付19:30まで）", "Lunch 11:00–14:30 (LO 14:00); paper-making 9:00–17:00 (last start 16:00); bath 11:00–20:00 (last entry 19:30)"),
              row("fee", "紙すき 無地500円・草花入り800円、SPA 大人800円", "Paper-making ¥500 plain / ¥800 with flowers; bath ¥800"),
              row("closed", "水曜（繁忙期は休みなし）", "Wednesdays (open every day in peak seasons)"),
              row("bus", "岩村→高知駅バスターミナル：15:33発（16:32着）、17:17発（18:16着）", "Iwamura → Kochi Sta. BT: 15:33 (16:32), 17:17 (18:16)")],
        tip=T("時間・料金・休みはいの町観光協会のサイト、バスは乗換案内（2026年12月3日・6日）で確かめました。タトゥーの決まりは公式の情報が見つからず要確認です。",
              "Hours, prices and closing days from the Ino tourism association; buses from a route planner (3 and 6 Dec 2026). Tattoo rules not found in official information.")),

    chinka=dict(
        name=T("名越屋沈下橋（なごやちんかばし）", "Nagoya chinkabashi (low-water bridge)"), kind=T("沈下橋（くらうどから歩いて約17分）", "Low-water bridge (about 17 min on foot from Qraud)"),
        caution=T("欄干のない橋で、車も通ります。端に寄りすぎない", "No railings, and cars use it. Keep away from the edges"),
        blurb=T("大水のときに川に沈むよう、欄干をつけずに架けた橋。仁淀川で、いちばん下流にある沈下橋です。",
                "A bridge built without railings so floods can pour over it: the lowest of the Niyodo’s submersible bridges."),
        lat=33.57245, lng=133.35630,
        body=T("・長さ191m。くらうどから川沿いに歩いて約1.3km、17分ほど（経路検索の目安）。\n"
               "・今も住民の生活の道で、車も通ります。車が来たら待避所によけます（いの町観光協会）。\n"
               "・寄るなら、くらうどで紙すきやお風呂を楽しんで、岩村17:17発のバスで高知駅バスターミナルへ（18:16着）。冬は17時ごろに日が沈むので、橋へは明るいうちに。\n"
               "・写真は Wikimedia Commons。",
               "• 191 m long. About 1.3 km along the river from Qraud, roughly 17 minutes on foot (route planner).\n"
               "• Still an everyday road for local people, so cars cross it too; step into a passing place when one comes (Ino tourism association).\n"
               "• If you come here, take your time at Qraud (paper-making, bath) and catch the 17:17 bus from Iwamura to Kochi Station Bus Terminal (18:16). In winter the sun sets around 17:00, so visit the bridge while it’s light.\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("名越屋沈下橋", "Nagoya chinkabashi", 33.57245, 133.35630, "名越屋沈下橋")],
        links=[link("info", "名越屋沈下橋（いの町観光協会）", "Nagoya chinkabashi (Ino tourism association, Japanese)", U["chinka"])],
        rows=[row("fee", "無料", "Free")],
        tip=T("場所はいの町観光協会、歩く時間は経路検索（OSRM）の目安、日の入りは国立天文台で確かめました。",
              "Location from the Ino tourism association; walking time from a routing service (OSRM); sunset from the National Astronomical Observatory.")),

    ino=dict(
        name=T("いの（伊野）の町と仁淀川", "Ino town and the Niyodo River"), kind=T("土佐和紙の町・川の土手", "Washi town and riverbank"),
        caution=T("紙の博物館は2027年3月31日まで休館", "Paper Museum closed until 31 March 2027"),
        blurb=T("土佐和紙の町。広い河原と鉄橋の向こうに、山が重なります。",
                "The town of Tosa washi, with a wide riverbed and iron bridges in front of layered hills."),
        lat=33.54988, lng=133.41655,
        body=T("・岩村15:33発のバスを伊野駅（15:49着）で降ります。駅から仁淀川の土手まで歩いて15分ほど。仁淀川橋の上からは、広い河原と山が見渡せます。\n"
               "・駅と川のあいだに、「いのの大国さま」と呼ばれる椙本（すぎもと）神社。石段の上に社殿があります。\n"
               "・いの町紙の博物館は、2026年11月16日〜2027年3月31日は改修工事で休館（公式）。ふだんは土佐和紙の歴史と紙すきの実演が見られます。\n"
               "・路面電車（とさでん交通 伊野線）の終点も伊野で、古い電車が走っています（市内均一の区間の外なので運賃は高くなります）。\n"
               "・高知へはJRの伊野16:57発（高知17:22着、330円）か17:26発（17:45着）。\n"
               "・写真は2025年9月と2026年9月。",
               "• Get off the 15:33 bus from Iwamura at Ino Station (15:49). The Niyodo riverbank is about 15 minutes on foot; from Niyodogawa Bridge you see the wide riverbed and the hills.\n"
               "• Between the station and the river is Sugimoto Shrine, known locally as “Ino no Daikoku-sama”, up a flight of stone steps.\n"
               "• The Ino-cho Paper Museum is closed for works from 16 Nov 2026 to 31 Mar 2027 (official). Normally it shows the history of Tosa washi and live paper-making.\n"
               "• The streetcar’s Ino Line ends here too, with old cars still running (outside the city flat-fare zone, so fares are higher).\n"
               "• Back to Kochi by JR: 16:57 from Ino (Kochi 17:22, ¥330) or 17:26 (17:45).\n"
               "• Photos from September 2025 and September 2026."),
        gmaps=[gm("JR伊野駅", "JR Ino Station", 33.54741, 133.43049, "伊野駅"),
               gm("仁淀川橋", "Niyodogawa Bridge", 33.54988, 133.41655, "仁淀川橋 いの町"),
               gm("椙本神社", "Sugimoto Shrine", 33.55064, 133.42110, "椙本神社")],
        links=[link("official", "いの町紙の博物館（公式）", "Ino-cho Paper Museum (official, Japanese)", U["kamihaku"]),
               link("info", "椙本神社（いの町観光協会）", "Sugimoto Shrine (Ino tourism association, Japanese)", U["sugimoto"]), JR],
        notices=[N_KAMIHAKU],
        rows=[row("train", "伊野→高知：16:57発（17:22着）、17:26発（17:45着）、330円", "Ino → Kochi: 16:57 (17:22), 17:26 (17:45), ¥330"),
              row("closed", "いの町紙の博物館：2026年11月16日〜2027年3月31日 臨時休館", "Ino-cho Paper Museum: closed 16 Nov 2026–31 Mar 2027", until="2027-03-31")],
        tip=T("博物館の休館は公式サイト、電車は乗換案内（2026年12月3日）で確かめました。歩く時間は経路検索の目安です。写真は2025年9月と2026年9月。",
              "Museum closure from its official site; trains from a route planner (3 Dec 2026); walking times are estimates. Photos from September 2025 and September 2026.")),

    sakawa=dict(
        name=T("佐川駅（黒岩観光バスに乗り換え）", "Sakawa Station (change to the Kuroiwa Kanko bus)"), kind=T("駅・バス乗り場", "Station and bus stop"),
        caution=T("名野川へ行くのは「川渡（かわど）行き」だけ。多くは途中の大崎止まり。祝日は運休", "Only buses “for Kawado” go to Nanokawa; most stop short at Osaki. No service on national holidays"),
        blurb=T("城下町の面影が残る佐川の駅前から、仁淀川の上流へ向かう小さなバスに乗ります。",
                "From Sakawa, an old castle town, a small bus heads up the Niyodo valley."),
        lat=33.50020, lng=133.29252,
        body=T("・佐川駅10:55発の黒岩観光バス「川渡行き」で、名野川（なのかわ）11:29着、980円。佐川駅を出るバスの多くは途中の大崎止まりなので、行き先を確かめて乗ります。\n"
               "・帰りは名野川14:50発（佐川15:28着。日曜・祝日は運休）か、17:32発（佐川18:10着）。12:02発もあります。\n"
               "・時刻表の印では、祝日は名野川へ行く便も帰りの便も運休です（○は日曜・祝日運休、☆は祝日運休。2025年3月15日改正）。元日は全便運休。祝日に行くなら、黒岩観光に確かめてください。\n"
               "・帰りに時間があれば、駅から歩いて数分の上町（うえまち）地区へ。商家と司牡丹（つかさぼたん）の酒蔵が並ぶ町並みです。そのあと佐川16:16発の普通（高知17:22着）か16:38発の特急（17:04着）で。\n"
               "・写真は Wikimedia Commons。",
               "• Take the 10:55 Kuroiwa Kanko bus “for Kawado” from Sakawa Station to Nanokawa (11:29, ¥980). Most buses from Sakawa stop short at Osaki, so check the destination.\n"
               "• Back from Nanokawa at 14:50 (Sakawa 15:28; not Sundays or holidays) or 17:32 (Sakawa 18:10). There is also a 12:02.\n"
               "• According to the timetable marks, buses to and from Nanokawa don’t run on national holidays (○ = no service Sundays and holidays, ☆ = no service on holidays; timetable from 15 March 2025). None run on 1 January. If you want to go on a holiday, ask Kuroiwa Kanko.\n"
               "• With time on the way back, walk a few minutes from the station to the Uemachi district, with old merchant houses and the Tsukasabotan sake brewery. Then the 16:16 local (Kochi 17:22) or the 16:38 limited express (17:04).\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("JR佐川駅", "JR Sakawa Station", 33.50020, 133.29252, "佐川駅"),
               gm("司牡丹酒造（上町）", "Tsukasabotan brewery (Uemachi)", 33.49921, 133.28927, "司牡丹酒造")],
        links=[link("timetable", "黒岩観光 時刻・運賃表", "Kuroiwa Kanko timetables (Japanese)", U["kurokan"]),
               link("info", "上町地区（仁淀ブルー観光協議会）", "Uemachi district (Niyodo Blue tourism council, Japanese)", U["nb_kamimachi"]), JR],
        rows=[row("bus", "佐川駅10:55発 → 名野川11:29着（祝日運休）", "Sakawa 10:55 → Nanokawa 11:29 (not on national holidays)"),
              row("bus", "名野川→佐川：12:02発、14:50発（日曜・祝日運休）、17:32発", "Nanokawa → Sakawa: 12:02, 14:50 (not Sundays/holidays), 17:32"),
              row("fee", "佐川→名野川 980円（現金）", "Sakawa → Nanokawa ¥980 (cash)")],
        cash=True,
        tip=T("バスは黒岩観光の公式の時刻表（2025年3月15日改正）と運賃表、乗換案内（2026年12月3日・5日・6日）で確かめました。",
              "Bus times from Kuroiwa Kanko’s official timetable (from 15 Mar 2025) and fare table, and a route planner (3, 5 and 6 Dec 2026).")),

    nakatsu=dict(
        name=T("中津渓谷（なかつけいこく）", "Nakatsu Gorge"), kind=T("仁淀ブルーの渓谷（往復1〜1.5時間）", "Niyodo Blue gorge (1–1.5 h return)"),
        caution=T("遊歩道はぬれてすべりやすい。ゆの森は火曜休み（12〜2月は水・木も休む週あり）", "The path is wet and slippery. Yunomori closed Tuesdays (some Wednesdays–Thursdays too, Dec–Feb)"),
        blurb=T("大きな岩のあいだを青い水が流れる渓谷。いちばん奥に、赤みのある岩を落ちる雨竜（うりゅう）の滝。",
                "Blue water threading between huge boulders, with Uryu Falls dropping over reddish rock at the far end."),
        lat=33.56382, lng=133.12573,
        body=T("・バス停「名野川」から車道を約700m歩くと渓谷の入口。入口に温泉宿「ゆの森」があります。\n"
               "・お昼は、ゆの森のレストラン「ポンテ」（11:30〜14:00、ラストオーダー13:30）。休みは毎週火曜（祝日なら翌日）、大晦日・元日、水・木曜にも不定休があり、12〜2月は火〜木曜と続けて休む週があります（公式のInstagramで営業日を確かめて）。休みの日は、お昼を持って行きます。\n"
               "・遊歩道は岩をぬうように続き、入口から雨竜の滝を見て戻るだけなら1時間ほど。その上の竜宮淵（りゅうぐうぶち）と石柱まで行くと往復1時間半ほど（仁淀ブルー観光協議会）。道はぬれてすべりやすく、写真に夢中になって足をふみ外す事故も起きています。\n"
               "・ゆの森の温泉は日帰り入浴もできます（11:00〜20:30、受付19:30まで、大人850円。季節により100円高い）。タトゥーの決まりは確かめられませんでした（要確認）。\n"
               "・冬は水の透明度がいちばん高いといわれます（仁淀ブルー観光協議会）。12月は17時ごろに日が沈み、谷の中はそれより早く暗くなります。\n"
               "・写真は Wikimedia Commons。",
               "• From the Nanokawa bus stop, walk about 700 m along the road to the gorge entrance, where the onsen inn Yunomori stands.\n"
               "• Lunch at Yunomori’s restaurant Ponte (11:30–14:00, last order 13:30). It closes every Tuesday (Wednesday if Tuesday is a holiday), on 31 Dec and 1 Jan, and some Wednesdays and Thursdays; in Dec–Feb it may close Tuesday to Thursday (check its Instagram). On closing days, bring lunch.\n"
               "• The path threads between the boulders: to Uryu Falls and back is about an hour, and on to Ryugu-buchi pool and the stone pillar about 1½ hours return (Niyodo Blue tourism council). It is wet and slippery, and people have fallen while concentrating on photos.\n"
               "• Yunomori’s hot spring takes day visitors (11:00–20:30, last entry 19:30, ¥850; ¥100 more in some seasons). Tattoo rules not confirmed (please check).\n"
               "• Winter is said to bring the clearest water (Niyodo Blue tourism council). In December the sun sets around 17:00 and the gorge darkens earlier.\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("中津渓谷 雨竜の滝", "Nakatsu Gorge, Uryu Falls", 33.56382, 133.12573, "雨竜の滝 中津渓谷"),
               gm("バス停 名野川", "Nanokawa bus stop", 33.56196, 133.13306, "名野川 バス停 仁淀川町")],
        links=[link("official", "中津渓谷（仁淀ブルー観光協議会）", "Nakatsu Gorge (Niyodo Blue tourism council, Japanese)", U["nb_naka"]),
               link("official", "中津渓谷ゆの森（公式）", "Yunomori (official, Japanese)", U["yunomori"]),
               link("info", "ゆの森の営業日（Instagram）", "Yunomori opening days (Instagram)", "https://www.instagram.com/nakatu.yunomori/"), TAXI],
        notices=[N_TAXI_END],
        rows=[row("hours", "ゆの森 レストラン11:30〜14:00（LO13:30）、日帰り入浴11:00〜20:30（受付19:30まで）", "Yunomori: restaurant 11:30–14:00 (LO 13:30); day bathing 11:00–20:30 (last entry 19:30)"),
              row("fee", "渓谷は無料。ゆの森の日帰り入浴 大人850円", "Gorge free. Yunomori bath ¥850"),
              row("closed", "ゆの森：火曜（祝日なら翌日）、12月31日・1月1日、水・木に不定休", "Yunomori: Tuesdays (next day if a holiday), 31 Dec, 1 Jan; some Wednesdays/Thursdays")],
        tip=T("渓谷の道と時間は仁淀ブルー観光協議会、ゆの森の時間と休みは公式サイトと仁淀ブルー観光協議会のページで確かめました。タトゥーの決まりは公式の情報が見つからず要確認です。",
              "Gorge path and times from the Niyodo Blue tourism council; Yunomori hours and closing days from its site and the council. Tattoo rules not found in official information.")),

    yoru=dict(
        name=T("高知に戻って夜（ひろめ市場・明神丸）", "Back in Kochi for the evening (Hirome Market, Myojinmaru)"), kind=T("晩ごはん", "Dinner"),
        caution=T("明神丸 本店は17:00から・月曜休み。ひろめ市場は23:00まで", "Myojinmaru main shop from 17:00, closed Mondays. Hirome Market until 23:00"),
        blurb=T("山の水を見た日の夜は、藁の炎で焼く鰹のたたきを。",
                "After a day of mountain water, straw-seared bonito for dinner."),
        lat=33.56045, lng=133.53569,
        body=T("・ひろめ市場（月〜土10:00〜23:00、日9:00〜23:00）は、高知駅から路面電車で大橋通まで（はりまや橋で乗り換え、230円）、歩いても20分ほど。藁焼きの鰹のたたきの店があり、夜はいつもにぎやかです。\n"
               "・座ってゆっくり食べるなら、明神丸 本店（17:00〜23:30、ラストオーダー23:00。月曜休み）。\n"
               "・高知市内の回り方は「高知で1日」のマップに。\n"
               "・写真は2025年9月。",
               "• Hirome Market (Mon–Sat 10:00–23:00, Sun 9:00–23:00) is a streetcar ride from Kochi Station to Ohashi-dori (change at Harimaya-bashi, ¥230), or about 20 minutes on foot. There are straw-seared bonito stalls and the evenings are always lively.\n"
               "• To sit down and take your time, Myojinmaru’s main shop (17:00–23:30, last order 23:00; closed Mondays).\n"
               "• For the rest of Kochi city, see the “A day in Kochi” map.\n"
               "• Photos from September 2025."),
        gmaps=[gm("ひろめ市場", "Hirome Market", 33.56045, 133.53569, "ひろめ市場"),
               gm("明神丸 本店", "Myojinmaru main shop", 33.55935, 133.53815, "明神丸 本店 高知")],
        links=[link("info", "高知で1日（このサイトのマップ）", "A day in Kochi (map on this site)", U["kochi"]),
               link("official", "ひろめ市場（公式）", "Hirome Market (official, Japanese)", U["hirome"])],
        rows=[row("hours", "ひろめ市場：月〜土10:00〜23:00、日9:00〜23:00。明神丸 本店：17:00〜23:30（月曜休み）", "Hirome Market: Mon–Sat 10:00–23:00, Sun 9:00–23:00. Myojinmaru main shop: 17:00–23:30 (closed Mondays)")],
        tip=T("ひろめ市場は公式サイト、明神丸は高知県観光コンベンション協会と明神丸の公式サイト（2026年11月19日のお知らせ）で確かめました。写真は2025年9月。",
              "Hirome Market from its site; Myojinmaru from the Kochi Visitors & Convention Association and its own notice (19 Nov 2026). Photos from September 2025.")),
)

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
NIKO = dict(
    file="niyodo.json", course="nikobuchi",
    order=["start", "nikobuchi", "qraud", "chinka", "ino", "yoru"],
    default=["nikobuchi", "qraud", "ino", "yoru"],
    auto=["start"],
    spots=dict(
        start=dict(
            pre=T("8:52発のバスに乗るため、8時半すぎにホテルを出ます。高知駅の北口を出たところのバスターミナル、1番のりば。",
                  "Leave the hotel a little after 8:30 for the 8:52 bus: stand 1 at the bus terminal outside the north exit of Kochi Station."),
            time=(DEP, "高知駅バスターミナル8:52 → 程野入口10:27", "Kochi Sta. BT 8:52 → Hodono-iriguchi 10:27")),
        nikobuchi=dict(
            pre=T("程野入口で降りて、30分ほど歩きます。滝つぼで1時間ほど過ごし、12時ごろに戻り始めれば、12:54発のバスに間に合います。",
                  "Get off at Hodono-iriguchi and walk about 30 minutes. Spend about an hour at the pool; start back around 12:00 and you’ll make the 12:54 bus."),
            time=(VIS, "11:00〜12:00（程野入口12:54発のバスで戻る）", "11:00–12:00 (bus back from Hodono-iriguchi at 12:54)")),
        qraud=dict(
            pre=T("12:54発のバスを岩村で降ります（13:33着、1,160円）。まずお昼（ラストオーダー14:00）、そのあと紙すき。",
                  "Get off the 12:54 bus at Iwamura (13:33, ¥1,160). Lunch first (last order 14:00), then paper-making."),
            time=(VIS, "13:35〜15:30（岩村15:33発のバスへ）", "13:35–15:30 (then the 15:33 bus from Iwamura)")),
        chinka=dict(
            pre=T("寄るなら、紙すきのあと川沿いを歩いて往復。伊野の町は外して、岩村17:17発のバスで高知駅バスターミナルへ（18:16着）。",
                  "If you go, walk there and back along the river after paper-making. Skip Ino town and take the 17:17 bus from Iwamura to Kochi Station Bus Terminal (18:16)."),
            time=(VIS, "15:00〜16:00（選んだとき）", "15:00–16:00 (if chosen)")),
        ino=dict(
            pre=T("岩村15:33発のバスを伊野駅で降ります（15:49着）。川と町を歩いて、伊野16:57発のJRで高知へ（17:22着）。",
                  "Get off the 15:33 bus from Iwamura at Ino Station (15:49). Walk the river and town, then JR from Ino at 16:57 (Kochi 17:22)."),
            time=(VIS, "15:50〜16:50", "15:50–16:50")),
        yoru=dict(
            pre=T("高知駅に17:22着（くらうどからバスでまっすぐ帰るなら16:32、沈下橋に寄った日は18:16）。晩ごはんは21時ごろまでゆっくり。",
                  "Back at Kochi Station at 17:22 (16:32 on the direct bus from Qraud, or 18:16 after the bridge). Take dinner slowly until about 21:00."),
            time=(VIS, "18:00〜21:00", "18:00–21:00")),
    ),
)

NAKA = dict(
    file="niyodo-nakatsu.json", course="nakatsu",
    order=["start", "sakawa", "nakatsu", "yoru"],
    default=["nakatsu", "yoru"],
    auto=["start", "sakawa"],
    spots=dict(
        start=dict(
            name=T("高知駅（出発）", "Kochi Station (start)"), kind=T("JR土讃線", "JR Dosan Line"),
            blurb=T("中津渓谷へは、JRで佐川へ行き、小さなバスに乗り換えます。",
                    "For Nakatsu Gorge, take JR to Sakawa and change to a small local bus."),
            pre=T("9時すぎにホテルを出て、高知9:34発の普通・須崎行きで佐川10:33着（630円）。もう少しゆっくりなら9:51発の特急あしずり1号（佐川10:15着、自由席で760円をたす）。JRは駅で切符を買います。",
                  "Leave a little after 9 for the 9:34 local to Susaki, reaching Sakawa at 10:33 (¥630). For a later start, the 9:51 Ashizuri 1 limited express reaches Sakawa at 10:15 (add ¥760 for a non-reserved seat). Buy JR tickets at the station."),
            rows=[row("train", "高知9:34発（普通）→佐川10:33着、または9:51発（特急）→10:15着", "Kochi 9:34 (local) → Sakawa 10:33, or 9:51 (limited express) → 10:15"),
                  row("fee", "高知→佐川 630円（特急の自由席は760円をたす）", "Kochi → Sakawa ¥630 (+¥760 for the limited express, non-reserved)")],
            time=(DEP, "高知9:34（特急なら9:51）", "Kochi 9:34 (or 9:51 by limited express)")),
        sakawa=dict(
            pre=T("佐川駅前から10:55発の「川渡行き」へ。",
                  "Catch the 10:55 bus “for Kawado” in front of Sakawa Station."),
            time=(MOV, "佐川10:55 → 名野川11:29", "Sakawa 10:55 → Nanokawa 11:29")),
        nakatsu=dict(
            pre=T("名野川から歩いて10分ほど。先にゆの森でお昼にして、12時半すぎから渓谷を雨竜の滝、竜宮淵まで。帰りは名野川14:50発（月〜土）。日曜は14:50発がないので、温泉に入って17:32発で。",
                  "About 10 minutes on foot from Nanokawa. Lunch at Yunomori first, then the gorge to Uryu Falls and Ryugu-buchi from about 12:30. Back on the 14:50 bus (Mon–Sat). On Sundays there is no 14:50, so have a bath and take the 17:32."),
            time=(VIS, "11:40〜14:35（日曜は17:20ごろまで）", "11:40–14:35 (Sundays until about 17:20)")),
        yoru=dict(
            pre=T("名野川14:50発→佐川15:28着、15:37発の普通で高知16:41着（日曜は17:32発→佐川18:10、18:34発→高知19:24着）。",
                  "Nanokawa 14:50 → Sakawa 15:28, then the 15:37 local to Kochi (16:41). Sundays: 17:32 → Sakawa 18:10, 18:34 → Kochi 19:24."),
            time=(VIS, "17:30〜21:00（日曜は19:30から）", "17:30–21:00 (Sundays from 19:30)")),
    ),
)

# 中津渓谷のコースの出発は JR の話。共通の body（バスの話）は使わない
NAKA_START_BODY = T(
    "・JR四国でICOCAなどの交通系ICカードが使えるのは香川県の一部の区間だけで、高知県の駅は入っていません（JR四国、2024年3月現在）。バスも現金を用意しておくと安心です。\n"
    "・中津渓谷へのバスは本数が少なく、行きは佐川10:55発の1本だけが昼前に着きます。乗り遅れると、その日は回れません。\n"
    "・祝日は名野川へ行くバスが運休です（黒岩観光の時刻表の印）。",
    "• On JR Shikoku, ICOCA and other IC cards only work on some lines in Kagawa; no station in Kochi Prefecture (JR Shikoku, March 2024). Have cash for the bus too.\n"
    "• Buses to Nakatsu Gorge are few: only the 10:55 from Sakawa gets there before noon. Miss it and the day won’t work.\n"
    "• On national holidays the buses to Nanokawa don’t run (Kuroiwa Kanko timetable marks).")


def spot(C, no, sid):
    b, o = S[sid], C["spots"][sid]
    name = o.get("name", b["name"])
    kind = o.get("kind", b["kind"])
    body = NAKA_START_BODY if (C is NAKA and sid == "start") else b["body"]
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for i, l in enumerate(("ja", "en")):
        parts = [name[l]] + ([pre[l]] if pre else []) + [body[l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": name, "kind": kind, "blurb": o.get("blurb", b["blurb"])}
    caution = o.get("caution", b.get("caution"))
    if caution:
        out["caution"] = caution
    gmaps = b["gmaps"]
    links = o.get("links", b.get("links", [JR]))
    lat, lng = b["lat"], b["lng"]
    rows = o.get("rows", []) + (b["rows"] if not (C is NAKA and sid == "start") else [])
    tip = b["tip"]
    if C is NAKA and sid == "start":
        gmaps = [gm("JR高知駅", "JR Kochi Station", 33.56721, 133.54349, "JR高知駅")]
        links = [JR, link("timetable", "黒岩観光 時刻・運賃表", "Kuroiwa Kanko timetables (Japanese)", U["kurokan"])]
        lat, lng = 33.56721, 133.54349
        tip = T("JRの時刻と運賃は乗換案内で2026年12月3日（木）・6日（日）のダイヤを確かめました。写真は2025年9月（高知駅）。",
                "JR times and fares from a route planner (3 and 6 Dec 2026). Photos: Kochi Station, September 2025.")
    out.update(lat=lat, lng=lng, text=text, gmaps=gmaps, links=links,
               notices=o.get("notices", []) + b.get("notices", []),
               info={"rows": rows, "cash": b.get("cash", False), "tip": tip, "checked": CHECKED},
               photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


for C in (NIKO, NAKA):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in C["order"] if k not in C["auto"]]
    auto = {str(N[k]): {"always": True} for k in C["auto"]}
    default = ns(*C["default"])
    if C is NIKO:
        sections = [
            {"first": 1, "last": N["nikobuchi"], "area": T("高知 → にこ淵", "Kochi → Nikobuchi"),
             "title": T("路線バスで山あいへ、歩いて青い滝つぼへ", "A local bus into the hills, then on foot to the blue pool")},
            {"first": N["qraud"], "last": N["ino"], "area": T("仁淀川", "Niyodo River"),
             "title": T("和紙の道の駅でお昼と紙すき、川の町を歩く", "Lunch and paper-making by the river, then the washi town")},
            {"first": N["yoru"], "last": N["yoru"], "area": T("高知の夜", "Kochi by night"),
             "title": T("藁焼きの鰹で晩ごはん", "Straw-seared bonito for dinner")},
        ]
        hints = [
            h("chinka", {"any": ns("chinka"), "andAny": ns("ino")},
              "沈下橋と伊野の町の両方は回れません。沈下橋に寄るなら岩村17:17発のバスで高知へ、伊野に寄るなら15:33発のバスで伊野駅へ。",
              "You can’t do both the bridge and Ino town. For the bridge, take the 17:17 bus from Iwamura to Kochi; for Ino, the 15:33 bus to Ino Station."),
            h("qraud", {"any": ns("qraud"), "none": ns("ino", "chinka")},
              "伊野にも沈下橋にも寄らない日は、岩村15:33発のバスにそのまま乗って高知駅バスターミナルへ（16:32着、960円）。",
              "Not stopping at Ino or the bridge? Stay on the 15:33 bus from Iwamura to Kochi Station Bus Terminal (16:32, ¥960)."),
            h("nikobuchi", {"any": ns("nikobuchi"), "none": ns("qraud")},
              "くらうどに寄らない日（水曜など）は、12:54発のバスを伊野駅まで乗ります（13:49着）。お昼は伊野駅のあたりで遅めに。",
              "Not stopping at Qraud (e.g. on Wednesdays)? Ride the 12:54 bus to Ino Station (13:49) and have a late lunch around the station."),
        ]
        note = "「にこ淵」。高知駅BT8:52→程野入口10:27→にこ淵11:00→程野入口12:54→岩村13:33（くらうど）→15:33→伊野駅15:49→伊野16:57（JR）→高知17:22。"
    else:
        sections = [
            {"first": 1, "last": N["sakawa"], "area": T("高知 → 佐川", "Kochi → Sakawa"),
             "title": T("JRで佐川へ、小さなバスで仁淀川の上流へ", "JR to Sakawa, then a small bus up the Niyodo")},
            {"first": N["nakatsu"], "last": N["nakatsu"], "area": T("中津渓谷", "Nakatsu Gorge"),
             "title": T("宿でお昼、岩のあいだの青い水と滝", "Lunch at the inn, blue water and a waterfall between the rocks")},
            {"first": N["yoru"], "last": N["yoru"], "area": T("高知の夜", "Kochi by night"),
             "title": T("藁焼きの鰹で晩ごはん", "Straw-seared bonito for dinner")},
        ]
        hints = [
            h("nakatsu", {"any": ns("nakatsu")},
              "日曜は帰りの14:50発がありません。ゆの森の温泉に入って、17:32発のバスで（高知19:24着）。祝日はバスが運休です。",
              "On Sundays there is no 14:50 bus back: have a bath at Yunomori and take the 17:32 (Kochi 19:24). No buses on national holidays."),
        ]
        note = "「中津渓谷」。高知9:34（JR）→佐川10:33→佐川駅10:55（黒岩観光バス）→名野川11:29→ゆの森でお昼→中津渓谷→名野川14:50→佐川15:28→15:37（JR）→高知16:41。日曜は17:32発。"
    data = {
        "id": ID, "course": C["course"],
        "_note": "仁淀ブルーの1日（niyodo/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真は、いの町と高知はオーナーの写真（2025-09・2026-09）、にこ淵・中津渓谷・くらうど・名越屋沈下橋・佐川は Wikimedia Commons（一覧は scripts/niyodo_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_niyodo_data.py で作る（直接直さない）。",
        "sections": sections,
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。出発の場所（中津渓谷のコースは佐川駅も）は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
