#!/usr/bin/env python3
"""熊野本宮と湯の峰温泉（紀伊勝浦に泊まって1日）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_hongu_data.py   （そのあと python3 scripts/sync_hongu.py）
- data/routes/hongu.json        … late ＝9時半に出発。勝浦駅9:30のバス→熊野速玉大社→10:54のバス→熊野本宮大社でお昼→大斎原
                                   →（大日越を歩くかバス）→湯の峰温泉のつぼ湯→（冬は川湯の仙人風呂）→新宮→勝浦
- data/routes/hongu-early.json  … early＝7時台に出発。JR7:40→新宮8:40のバス→本宮大社→大斎原→熊野古道の大日越→湯の峰でお昼とつぼ湯
                                   →14:34のバス→熊野速玉大社（→神倉神社）→勝浦
  （どちらも「選んで回る」で開く）
- 起点は紀伊勝浦駅のまわりの宿（オーナーの方針 2026-11-30：那智山や熊野本宮は紀伊勝浦を拠点に、新宮経由のバスで）。那智山は nachi/ のマップ
- 熊野古道（中辺路）を何日も歩く人向けの話は、短い説明だけにする（このマップは1日の時間割）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- バス：熊野御坊南海バス 川丈線（51・52・53・54系統、2026年4月1日改正）、新宮〜勝浦（2026年4月1日）、奈良交通 八木新宮線（301・302、
  田辺市熊野ツーリズムビューローの2026年7月21日版）、龍神バス（2026年9月19日版）。JR は乗換案内（2026年12月3日・5日）
- 写真：オーナーの写真は images/hongu/<スポットのid>-<番号>.jpg（湯の峰は2024年9月24〜25日、紀伊勝浦駅は2024年9月・2025年7月、
  新宮駅は2024年9月24日。南紀のページ nanki/img と写真アプリから）。熊野速玉大社・本宮大社・大斎原・大日越・川湯・神倉神社は
  Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/hongu_web_photos.json）
- 体験の話（行った・食べた）は書かず、おすすめとして中立に書く（2026-11-30 オーナーの決まり）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/hongu"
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
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": {"d": 1, "l": 2, "a": 4}[kind],
         "ticket": "ic", "expkind": 1, "shin": 1, "ex": 1, "hb": 1, "al": 1, "lb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/hongu_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    eki=own("eki", 2),
    hayatama=W("hayatama"),
    hongu=W("hongu"),
    oyunohara=W("oyunohara"),
    dainichi=W("dainichi"),
    yunomine=own("yunomine", 10),
    kawayu=W("kawayu"),
    kamikura=W("kamikura"),
    kaeri=own("kaeri", 2),
)

D1, D2 = "2026-12-03", "2026-12-05"
KB = "https://kumanogobobus.nankai-nanki.jp"
KBU = KB + "/cms/wp-kumanogobobus/wp-content/uploads/"
HJ = "https://www.hongu.jp"
U = dict(
    kawatake=KBU + urllib.parse.quote("※2026R8.4.1-川丈線（日本語）.pdf"),
    kawatake_fare=KBU + "fare_kawatake-1.pdf",
    shinkatsu=KBU + "20260401_ShinKatsuLine_v3HP.pdf",
    bus_local=KB + "/local/" + urllib.parse.quote("熊野エリア") + "/",
    bus_touch=KB + "/tickets/" + urllib.parse.quote("クレジットカード　タッチ決済のご案内") + "/",
    yuyu=KB + "/tickets/free-pass-ticket/",
    yuyu_area=KBU + urllib.parse.quote("悠遊フリー乗車区間-1024x697.png"),
    bus_fare2027=KB + "/news/" + urllib.parse.quote("【10月21日】路線バスの運賃変更認可申請につきま") + "/",
    tb_bus="https://www.tb-kumano.jp/en/transport/bus/",
    tb_shingu_hongu="https://www2.tb-kumano.jp/en/transport/pdf/Shingu-to-Hongu-Totsukawa-Gojo-bus.pdf",
    tb_hongu_shingu="https://www2.tb-kumano.jp/en/transport/pdf/Gojo-Totsukawa-Hongu-to-Shingu-bus.pdf",
    tb_local="https://www2.tb-kumano.jp/en/transport/pdf/Hongu-Kawayu-Yunomine-bus.pdf",
    tb_hosshinmon_bus="https://www2.tb-kumano.jp/en/transport/pdf/Tanabe-Hongu-Hosshinmon-oji-bus.pdf",
    tb_katsu_shingu="https://www2.tb-kumano.jp/en/transport/pdf/Katsuura-Nachi-Shingu-bus.pdf",
    tb_shingu_katsu="https://www2.tb-kumano.jp/en/transport/pdf/Shingu-Nachi-Katsuura-bus.pdf",
    tb_dainichi="https://www.tb-kumano.jp/en/kumano-kodo/nakahechi/dainichi-goe/",
    tb_hosshinmon="https://www.tb-kumano.jp/en/kumano-kodo/nakahechi/tsugizakura-oji-to-kumano-hongu-taisha/hosshinmon-oji-to-kumano-hongu-taisha/",
    tb_nakahechi="https://www.tb-kumano.jp/en/kumano-kodo/nakahechi/",
    hongutaisha="https://www.hongutaisha.jp/", hongu_treasure="https://www.hongutaisha.jp/tresure",
    hj=HJ + "/", hj_en=HJ + "/en/", hj_taisha=HJ + "/kumanokodo/hongu-taisya/", hj_oyunohara=HJ + "/kumanokodo/hongu-taisya/ooyunohara/",
    hj_tsuboyu=HJ + "/onsen/yunomine/tuboyu/", hj_eat=HJ + "/eat/",
    hj_sennin=HJ + "/onsen/kawayu/senninburo/", hj_kawayu=HJ + "/onsen/kawayu/", hj_kawayu_bath=HJ + "/onsen/kawayu/kawayu-kousyuu/",
    hj_wataze=HJ + "/onsen/wataze/",
    hayatama="https://kumanohayatama.jp/", gotobiki="https://kumanohayatama.jp/gotobiki/",
    jrw_ic="https://www.westjr.co.jp/press/article/2026/07/10/items/260710_00_press_kiseihonsen.pdf",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s3112.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s3106.html",
    nachi="../nachi/", nanki="../nanki/",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("熊野御坊南海バス 新宮〜勝浦（2026年4月1日、田辺市熊野ツーリズムビューローの時刻表）", U["tb_katsu_shingu"],
     "紀伊勝浦駅発 平日・土日祝とも 7:30（16系統）→新宮駅8:18、9:00（26）→速玉大社前9:48、9:30（12）→速玉大社前10:03・新宮駅10:07。運賃 紀伊勝浦駅→速玉大社前580円・→新宮駅630円"),
    ("同 新宮→勝浦", U["tb_shingu_katsu"],
     "新宮駅発 平日・土日祝とも 17:30→速玉大社前17:34→紀伊勝浦駅18:09、18:30→19:05、19:00→19:35、20:00→20:35、21:00→21:37（土日祝21:35）。運賃 新宮駅→紀伊勝浦駅630円、速玉大社前→紀伊勝浦駅580円"),
    ("JR 紀伊勝浦→新宮 平日朝", q("紀伊勝浦", "新宮", D1, "06:30"), "7:18→7:42、7:40→8:03（240円）。土曜（12/5）も同じ"),
    ("JR 紀伊勝浦→新宮 9時台", q("紀伊勝浦", "新宮", D1, "08:30"), "9:00→9:22（240円）、10:06→10:29。特急南紀4号 8:54→9:11（自由席で1,000円）"),
    ("JR 新宮→紀伊勝浦 平日夕方", q("新宮", "紀伊勝浦", D1, "17:58"), "18:04→18:26、19:03→19:28（240円）。最終22:23→22:45"),
    ("JR 新宮→紀伊勝浦 土曜夕方", q("新宮", "紀伊勝浦", D2, "17:58"), "18:04発はなし。19:03→19:28（240円）。バス18:26（新宮駅前）→19:09"),
    ("熊野御坊南海バス 川丈線 時刻表（2026年4月1日改正）", U["kawatake"],
     "新宮駅発 51系統（本宮大社前ゆき、温泉は通らない）7:10・8:40・10:50・12:10・13:25・14:50・17:05。8:40→速玉大社前8:44→大日越登り口9:37→大斎原前9:38→本宮大社前9:39。10:50→速玉大社前10:54→本宮大社前11:49。"
     "53系統（温泉経由）15:55・18:15（川湯温泉16:53・湯の峰温泉17:01→本宮大社前17:12）。本宮大社前発 52系統（新宮駅ゆき）7:25・10:00・12:15・13:25・14:45・16:10・17:35（17:35→速玉大社前18:30→新宮駅18:34）。54系統（温泉経由）6:35・8:20"),
    ("川丈線 運賃表（2020年10月1日改定）", U["kawatake_fare"], "新宮駅→本宮大社前1,560円、→湯の峰温泉1,570円。速玉大社前→本宮大社前1,450円、→湯の峰温泉1,570円。湯の峰温泉→本宮大社前310円、→大日越登り口280円。川湯温泉→本宮大社前310円"),
    ("新宮→本宮（奈良交通を含む。田辺市熊野ツーリズムビューロー 2026年7月21日）", U["tb_shingu_hongu"],
     "奈良交通302（新宮駅発）5:53・7:46・平日9:59・土日祝10:18（湯の峰温泉 平日11:09・土日祝11:28、本宮大社前11:20・11:39）。運賃 新宮駅→本宮大社1,560円"),
    ("本宮→新宮（奈良交通を含む。同 2026年7月21日）", U["tb_hongu_shingu"],
     "奈良交通301 本宮大社前14:23→湯の峰温泉14:34→川湯温泉14:44→速玉大社前15:40→新宮駅15:47。平日16:58→湯の峰17:09→川湯17:19→新宮駅18:24。土日祝16:23→湯の峰16:34→川湯16:44→新宮駅17:49。18:58→湯の峰19:09→川湯19:19→新宮駅20:22（毎日）"),
    ("乗換案内 湯の峰温泉→新宮（平日・土曜）", q("湯の峰温泉", "新宮", D1, "16:20"), "平日 湯の峰温泉17:09（奈良交通301）→新宮、1,570円。土曜は16:34発。14:34発は両日"),
    ("本宮大社⇔湯の峰温泉（田辺市熊野ツーリズムビューロー 2026年4月1日）", U["tb_local"], "本宮大社前→湯の峰温泉：14:23（奈良交通）→14:34。運賃 本宮大社前⇔温泉郷 310円"),
    ("紀伊田辺⇔本宮⇔発心門王子（龍神バスほか、2026年9月19日）", U["tb_hosshinmon_bus"],
     "本宮大社前→湯の峰温泉（龍神80系統、川湯・渡瀬経由）12:57→13:21、15:05→15:29、16:40→17:04。本宮大社前→発心門王子 9:30→9:45、10:30→10:45、12:15→12:30（4/1〜11/30は7:20・15:11も）"),
    ("熊野御坊南海バス タッチ決済", U["bus_touch"], "全路線バスでVisa・Mastercard・JCBなどのタッチ決済が使える。Suica・PASMOなどの交通系ICカードは使えない"),
    ("悠遊フリー乗車券（2026年10月1日改正）", U["yuyu"], "1日3,600円・2日4,200円。熊野御坊南海バスの路線バスの乗車区間（紀伊勝浦駅・那智山・新宮・本宮・湯の峰・渡瀬・川湯）で乗り降り自由。新宮駅前きっぷ売り場8:30〜17:00、紀伊勝浦駅前8:00〜10:30・11:30〜17:00、乗換案内アプリ"),
    ("熊野御坊南海バス 運賃変更認可申請（2026年10月21日）", U["bus_fare2027"], "実施予定日 2027年2月25日（認可後に正式決定）、平均改定率 約13.2％"),
    ("JR西日本 紀勢本線 新宮・白浜間の利用促進（2026年7月10日）", U["jrw_ic"], "新宮・紀伊勝浦などの駅から ICOCA を利用して乗車する人が対象のポイント還元（2026年8月1日〜9月30日）。ICOCA 通勤定期券の助成も"),
    ("熊野速玉大社（公式 よくあるご質問）", U["hayatama"], "開門 午前6時〜午後5時、授与所8:00〜17:00、熊野神宝館9:00〜16:00（祭礼や催事で変わることあり）"),
    ("神倉神社（熊野速玉大社の公式）", U["gotobiki"], "538段の急な石段「男坂」。なだらかな女坂もある。スニーカーなど歩きやすい靴で、歩きながらの撮影はやめること。毎年2月6日に御燈祭り"),
    ("熊野本宮大社（公式）", U["hongutaisha"], "参拝時間 午前8:00〜午後5:00"),
    ("熊野本宮大社 宝物殿（公式）", U["hongu_treasure"], "土日祝だけ開館、9:00〜16:00（12:00〜13:30は閉館）、大人300円・小人100円（2026-11-24 の確認）"),
    ("熊野本宮観光協会 熊野本宮大社", U["hj_taisha"], "本殿へと続く158段の石段"),
    ("熊野本宮観光協会 大斎原", U["hj_oyunohara"], "本宮大社から500mほど、大鳥居は高さ約34m・幅約42m、本宮大社から徒歩10分ほど"),
    ("熊野本宮観光協会 つぼ湯", U["hj_tsuboyu"], "6:00〜21:00（20:30受付終了）、不定休。大人800円・12歳未満400円、30分交代制、公衆浴場の番台で番号札。2〜3人まで。つぼ湯の券で一般湯かくすり湯に1回入れる。公衆浴場 一般湯400円・くすり湯600円（6:00〜21:00）。タトゥーの記載なし（更新 2026-01-05）"),
    ("熊野本宮観光協会 食べる", U["hj_eat"],
     "茶房 珍重庵 本宮店 9:00〜16:00 水曜休み（夏・秋・GWは無休）／お食事しもじ 9:00〜14:00（食事は11時から）水曜休み／喫茶きっちん 9:30〜15:30 第四日曜休み／茶房 靖 9:00〜17:30（LO17:00）水曜休み（不定休）／"
     "B&B Cafe ほんぐう ランチ11:00〜15:00（LO14:30）不定休／湯の峰温泉売店食堂 11:00〜20:30（15〜17時は休憩の場合あり）月曜休み／喫茶こぶち（川湯）11:00〜14:00・17:00〜20:00（LO19:30）不定休／御食事処ときわや（川湯）17:00〜22:30（LO22:00）不定休"),
    ("熊野本宮観光協会 仙人風呂", U["hj_sennin"], "期間 12月〜2月末日（天候で開湯が遅れることあり）、6:30〜22:00（最終入場21:30）、無料、更衣室あり。天候・川の水位・水温で入れない日あり"),
    ("熊野本宮観光協会 川湯温泉", U["hj_kawayu"], "仙人風呂は12月から翌年2月まで。水着着用。宿泊者以外は川原を掘るスコップを持参"),
    ("熊野本宮観光協会 川湯温泉公衆浴場", U["hj_kawayu_bath"], "6:30〜20:00（19:30受付まで）、火曜休み、大人300円"),
    ("熊野本宮観光協会 渡瀬温泉", U["hj_wataze"], "わたらせ温泉 大露天風呂 6:00〜22:00（最終受付21:30）大人1,000円。家族専用貸切露天風呂 8:00〜19:00 大人1,800円"),
    ("田辺市熊野ツーリズムビューロー 大日越", U["tb_dainichi"], "熊野本宮大社〜湯の峰温泉、約2km、1〜2時間、上り約250m・下り約190m。鼻欠地蔵、月見ヶ丘神社。両端にバスがある"),
    ("田辺市熊野ツーリズムビューロー 発心門王子〜本宮大社", U["tb_hosshinmon"], "約7.5km、2〜3時間、上り約190m・下り約460m。伏拝王子に休憩所"),
    ("日の入り（和歌山市）12月", U["sun_dec"], "12/1 16:50、12/15 16:51"),
    ("日の入り（和歌山市）6月", U["sun_jun"], "6/1 19:06、6/15 19:13"),
]]

BUSKAWA = link("timetable", "川丈線の時刻表（PDF、2026年4月1日改正）", "Shingu–Hongu buses (PDF, English)", U["kawatake"], U["tb_shingu_hongu"])
NOTE_FARE = notice(
    "2027年2月25日から運賃が上がる予定", "Bus fares due to rise on 25 Feb 2027",
    "熊野御坊南海バスは、2027年2月25日から運賃を上げる予定です（国に申請中。平均で約13％）。",
    "Kumano Gobo Nankai Bus plans to raise fares from 25 February 2027 (awaiting approval; about 13% on average).",
    U["bus_fare2027"], start="2026-11-30", to="2027-03-31")
NOTE_SENNIN = notice(
    "仙人風呂は12月〜2月末", "Sennin-buro: December to end of February",
    "川をせき止めた大きな露天風呂「仙人風呂」は、毎年12月から2月末まで（天候で始まりが遅れることがあります）。雨のあとは川の水位で入れない日があるので、熊野本宮観光協会（0735-42-0735）で確かめると安心です。",
    "The big river bath Sennin-buro runs from December to the end of February each year (the start can be delayed by the weather). After rain the river can be too high, so check with the Kumano Hongu Tourist Association (0735-42-0735).",
    U["hj_sennin"], start="2026-11-20", to="2027-02-28")

S = dict(
    eki=dict(
        name=T("紀伊勝浦駅（新宮へ）", "Kii-Katsuura Station (to Shingu)"), kind=T("駅・バス乗り場", "Station and bus stop"),
        caution=T("バスは現金かクレジットカードのタッチ決済。交通系ICカードは使えません", "Buses: cash or contactless credit card. IC cards don’t work"),
        blurb=T("新宮までは、JRで20分ほど（240円）か、駅前からバスで35〜50分（630円）。新宮から本宮へは、川沿いを1時間ほどバスで上ります。",
                "To Shingu: about 20 minutes by JR (¥240) or 35–50 minutes by bus from in front of the station (¥630). From Shingu, the bus climbs along the river to Hongu in about an hour."),
        lat=33.628108, lng=135.941826,
        body=T("・勝浦から新宮へ：JR（ICOCA などの交通系ICカードで乗れます）か、駅前から熊野御坊南海バス（30分ごと、新宮駅まで630円、熊野速玉大社前まで580円）。\n"
               "・新宮から本宮へ：熊野御坊南海バスの川丈線（51〜54系統）と、奈良交通の八木新宮線（301・302系統）。どちらも本宮大社前まで1時間ほど（新宮駅から1,560円）。1日に数本なので、乗る便を先に決めておきます。\n"
               "・熊野御坊南海バスは、現金かクレジットカードのタッチ決済（Visa・Mastercard・JCB など）。交通系ICカードは使えません。奈良交通・龍神バスの支払い方法は要確認なので、現金も持って。\n"
               "・熊野御坊南海バスだけで回る日は「悠遊フリー乗車券」（1日3,600円・2日4,200円）も。勝浦・那智山・新宮・本宮・湯の峰・川湯の路線で乗り降り自由です（奈良交通・龍神バスは使えません）。勝浦駅前・新宮駅前のバスのきっぷ売り場か「乗換案内」アプリで。\n"
               "・熊野古道の中辺路（なかへち）を何日も歩く人の多くは、紀伊田辺からバスで山に入り、本宮まで歩いて、本宮からバスで新宮へ出ます。このマップは、その終わりの部分（本宮・湯の峰・新宮）を、勝浦の宿から1日で回る形です。",
               "• Katsuura to Shingu: JR (IC cards such as ICOCA work) or the Kumano Gobo Nankai bus from in front of the station (every 30 minutes; ¥630 to Shingu Station, ¥580 to Hayatama Taisha-mae).\n"
               "• Shingu to Hongu: Kumano Gobo Nankai’s Kawatake Line (routes 51–54) and Nara Kotsu’s Yagi–Shingu Line (routes 301/302). Both take about an hour to Hongu Taisha-mae (¥1,560 from Shingu Station). There are only a few a day, so decide which bus you’ll take first.\n"
               "• Kumano Gobo Nankai buses take cash or contactless credit cards (Visa, Mastercard, JCB and others); IC cards don’t work. For Nara Kotsu and Ryujin buses, check how to pay and carry cash.\n"
               "• If you ride only Kumano Gobo Nankai buses, the Yuyu Free Pass (¥3,600 for 1 day, ¥4,200 for 2) covers its routes around Katsuura, Mt. Nachi, Shingu, Hongu, Yunomine and Kawayu (not Nara Kotsu or Ryujin). Buy it at the bus ticket windows at Katsuura or Shingu station, or in the Norikae Annai app.\n"
               "• Most people walking the Nakahechi route of the Kumano Kodo over several days take a bus from Kii-Tanabe into the mountains, walk to Hongu, then ride the bus from Hongu down to Shingu. This map covers the end of that journey (Hongu, Yunomine and Shingu) as a day out from a hotel in Katsuura."),
        gmaps=[gm("JR紀伊勝浦駅", "JR Kii-Katsuura Station", 33.628108, 135.941826, "紀伊勝浦駅")],
        links=[link("timetable", "勝浦〜新宮のバス（PDF）", "Katsuura–Shingu buses (PDF)", U["tb_katsu_shingu"]), BUSKAWA,
               link("info", "悠遊フリー乗車券", "Yuyu Free Pass (Japanese)", U["yuyu"]),
               link("info", "タッチ決済の案内（熊野御坊南海バス）", "Contactless payment (Japanese)", U["bus_touch"]),
               link("info", "熊野古道 中辺路（田辺市熊野ツーリズムビューロー）", "Kumano Kodo Nakahechi (Tanabe City Kumano Tourism Bureau)", U["tb_nakahechi"])],
        rows=[row("fee", "勝浦→新宮 JR240円・バス630円。新宮駅→本宮大社前 バス1,560円", "Katsuura → Shingu: JR ¥240, bus ¥630. Shingu Sta. → Hongu Taisha-mae: bus ¥1,560", until="2027-02-24"),
              row("pay", "バスは現金かタッチ決済（ICカード不可）。JRはICOCAなどOK", "Buses: cash or contactless card (no IC cards). JR: ICOCA etc. OK")],
        notices=[NOTE_FARE],
        tip=T("バスの時刻と運賃は熊野御坊南海バスの時刻表・運賃表と田辺市熊野ツーリズムビューローの時刻表、JRは乗換案内（2026年12月3日・5日）で確かめました。",
              "Bus times and fares from Kumano Gobo Nankai Bus and the Tanabe City Kumano Tourism Bureau; JR from a route planner (3 and 5 Dec 2026).")),

    hayatama=dict(
        name=T("熊野速玉大社（くまのはやたまたいしゃ）", "Kumano Hayatama Taisha"), kind=T("神社（熊野三山のひとつ）", "Shrine (one of the three grand shrines of Kumano)"),
        caution=T("門は6:00〜17:00。熊野神宝館は9:00〜16:00", "Gates 6:00–17:00; treasure museum 9:00–16:00"),
        blurb=T("新宮の町なかにある、朱塗りの社殿の神社。熊野三山のうち、ここだけが海に近い町の中にあります。",
                "A shrine of vermilion halls in the middle of Shingu town: of the three grand shrines of Kumano, the only one in a town near the sea."),
        lat=33.732297, lng=135.983682,
        body=T("朱色の鳥居と太鼓橋をくぐると、白い砂利の境内に朱塗りの社殿が並びます。境内には、大きな梛（なぎ）の木があります。\n\n"
               "・門は6:00〜17:00、授与所は8:00〜17:00、熊野神宝館は9:00〜16:00（祭りや行事で変わることあり。神社のよくある質問）。神宝館の料金は要確認。\n"
               "・バス停「速玉大社前」から歩いて5分ほど。新宮駅からは歩いて15分ほど。\n"
               "・那智（熊野那智大社）、本宮（熊野本宮大社）とあわせて熊野三山。那智山は別のマップ「那智山と勝浦」にあります。\n"
               "・写真はすべて Wikimedia Commons。",
               "Pass under the vermilion torii and over the arched bridge, and vermilion halls stand on a courtyard of white gravel. In the grounds is a great nagi tree.\n\n"
               "• Gates 6:00–17:00, amulet counter 8:00–17:00, Kumano Treasure Museum 9:00–16:00 (can change for festivals; shrine FAQ). Museum fee: please check.\n"
               "• About 5 minutes’ walk from the Hayatama Taisha-mae bus stop, or 15 minutes from Shingu Station.\n"
               "• With Kumano Nachi Taisha and Kumano Hongu Taisha it forms the three grand shrines of Kumano. Mt. Nachi has its own map, “Mt. Nachi & Katsuura”.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("熊野速玉大社", "Kumano Hayatama Taisha", 33.732297, 135.983682, "熊野速玉大社"),
               gm("バス停 速玉大社前", "Bus stop Hayatama Taisha-mae", 33.731557, 135.984881, "速玉大社前 バス停")],
        links=[link("official", "熊野速玉大社", "Kumano Hayatama Taisha (Japanese)", U["hayatama"])],
        rows=[row("hours", "門 6:00〜17:00。熊野神宝館 9:00〜16:00", "Gates 6:00–17:00; museum 9:00–16:00"),
              row("fee", "境内は無料", "Grounds free")],
        tip=T("時間は熊野速玉大社の公式サイトで確かめました。", "Hours from the shrine’s website.")),

    hongu=dict(
        name=T("熊野本宮大社（くまのほんぐうたいしゃ）とお昼", "Kumano Hongu Taisha, and lunch"), kind=T("神社（熊野三山の中心）", "Shrine (the heart of Kumano)"),
        caution=T("参拝は8:00〜17:00。宝物殿は土日祝だけ", "Open 8:00–17:00. Treasure hall weekends and holidays only"),
        blurb=T("のぼりが並ぶ158段の石段を上ると、檜皮葺（ひわだぶき）の社殿。全国の熊野神社の総本宮で、熊野古道の目的地です。",
                "Climb 158 steps lined with banners to halls roofed in cypress bark. This is the head shrine of all Kumano shrines in Japan, and the goal of the Kumano Kodo."),
        lat=33.840351, lng=135.773633,
        body=T("杉木立の中の石段を上りきると神門があり、その奥に社殿が並びます。お参りのあとは、国道を渡って10分ほどの大斎原へ。\n\n"
               "・参拝は8:00〜17:00（公式サイト）。宝物殿は土日祝だけ、9:00〜16:00（12:00〜13:30は閉館）、大人300円。\n"
               "・バス停「本宮大社前」は、鳥居のすぐ前（世界遺産熊野本宮館の前）。\n"
               "・お昼は鳥居のまわりで（熊野本宮観光協会の案内）：茶房 珍重庵（9:00〜16:00、水曜休み、もうで餅・めはり寿し・そば）、お食事しもじ（食事は11:00〜14:00、水曜休み）、喫茶きっちん（9:30〜15:30、第4日曜休み、から揚げ定食・うどん）、B&B Cafe ほんぐう（ランチ11:00〜15:00、不定休、ビーガン対応のカレー）。水曜は、きっちんかB&B Cafeへ。\n"
               "・写真はすべて Wikimedia Commons。",
               "At the top of the steps through the cedars is the shrine gate, with the halls beyond. After your visit, cross the main road and walk 10 minutes to Oyunohara.\n\n"
               "• Open 8:00–17:00 (shrine website). Treasure hall on weekends and holidays only, 9:00–16:00 (closed 12:00–13:30), ¥300.\n"
               "• The Hongu Taisha-mae bus stop is right in front of the torii (outside the Kumano Hongu Heritage Center).\n"
               "• Lunch near the torii (Kumano Hongu Tourist Association): Chinchoan (9:00–16:00, closed Wednesdays; mode-mochi, mehari-zushi, soba), Shimoji (meals 11:00–14:00, closed Wednesdays), Kissa Kitchen (9:30–15:30, closed the 4th Sunday; fried chicken set, udon), B&B Cafe Hongu (lunch 11:00–15:00, irregular closing days; vegan curry). On Wednesdays, go to Kitchen or B&B Cafe.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("熊野本宮大社", "Kumano Hongu Taisha", 33.840351, 135.773633, "熊野本宮大社"),
               gm("バス停 本宮大社前", "Bus stop Hongu Taisha-mae", 33.838631, 135.775364, "本宮大社前 バス停")],
        links=[link("official", "熊野本宮大社", "Kumano Hongu Taisha (Japanese)", U["hongutaisha"]),
               link("info", "本宮の食事処（熊野本宮観光協会）", "Places to eat in Hongu (Japanese)", U["hj_eat"]),
               link("info", "熊野本宮観光協会", "Kumano Hongu Tourist Association", U["hj"], U["hj_en"])],
        rows=[row("hours", "参拝 8:00〜17:00", "Open 8:00–17:00"),
              row("fee", "境内は無料。宝物殿300円（土日祝）", "Grounds free; treasure hall ¥300 (weekends/holidays)")],
        tip=T("参拝時間は熊野本宮大社の公式サイト、石段の数とお店は熊野本宮観光協会の案内で確かめました。",
              "Hours from the shrine’s website; the steps and restaurants from the Kumano Hongu Tourist Association.")),

    oyunohara=dict(
        name=T("大斎原（おおゆのはら）", "Oyunohara"), kind=T("本宮大社のもとの場所・大鳥居", "Original site of Hongu Taisha, great torii"),
        blurb=T("田んぼの中のまっすぐな道の先に、高さ約34mの大鳥居。近づくほど、その大きさがわかります。",
                "At the end of a straight path through the rice fields stands a torii about 34 metres tall. The closer you get, the bigger it feels."),
        lat=33.834654, lng=135.774411,
        body=T("熊野本宮大社がもともとあった、川の中州です。1889年（明治22年）の大水害で社殿の多くが流され、残った社殿がいまの場所に移されました。鳥居の奥の森の中には、石の祠が静かに残っています。\n\n"
               "・本宮大社から歩いて10分ほど。大鳥居は高さ約34m・幅約42m（熊野本宮観光協会）。\n"
               "・自由に歩けます（無料）。春は桜がきれいです。\n"
               "・すぐ横のバス停「大日越登り口」から、湯の峰温泉へ山を越える熊野古道「大日越」が始まります。\n"
               "・写真はすべて Wikimedia Commons。",
               "This river island is where Kumano Hongu Taisha originally stood. Most of its halls were swept away in the great flood of 1889, and the surviving ones were moved to today’s site. In the woods behind the torii, stone shrines still stand quietly.\n\n"
               "• About 10 minutes’ walk from Hongu Taisha. The great torii is about 34 m tall and 42 m wide (Kumano Hongu Tourist Association).\n"
               "• Open any time, free. Lovely with cherry blossom in spring.\n"
               "• Right by the Dainichi-goe Nobori-guchi bus stop, the Dainichi-goe trail of the Kumano Kodo starts its climb over the hill to Yunomine Onsen.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("大斎原", "Oyunohara", 33.834654, 135.774411, "大斎原")],
        links=[link("info", "大斎原（熊野本宮観光協会）", "Oyunohara (Kumano Hongu Tourist Association, Japanese)", U["hj_oyunohara"])],
        rows=[row("hours", "自由に歩けます（無料）", "Open any time (free)")],
        tip=T("大鳥居の大きさと歩く時間は熊野本宮観光協会の案内で確かめました。", "Torii size and walking time from the Kumano Hongu Tourist Association.")),

    dainichi=dict(
        name=T("熊野古道 大日越（だいにちごえ）", "Kumano Kodo: the Dainichi-goe trail"), kind=T("山道（1〜2時間）", "Mountain trail (1–2 hours)"),
        caution=T("上り下りのある山道。暗くなる前に歩き終える", "A real mountain path: finish before dark"),
        blurb=T("大斎原から山をひとつ越えて、湯の峰温泉へ下りる熊野古道。杉林の石段と木の根の道を、1〜2時間。",
                "A Kumano Kodo trail over one hill from Oyunohara down to Yunomine Onsen: stone steps and root-laced paths through the cedars, 1–2 hours."),
        lat=33.832210, lng=135.769080,
        body=T("昔の人も、本宮にお参りしたあと、この道で湯の峰へ湯垢離（ゆごり）に向かいました。尾根には鼻欠地蔵（はなかけじぞう）、斜面の古い森の中には月見ヶ丘神社があります。\n\n"
               "・約2km、1〜2時間、上り約250m・下り約190m（田辺市熊野ツーリズムビューロー）。本宮側はバス停「大日越登り口」（大斎原のすぐ横）から。\n"
               "・山道なので、歩きやすい靴と飲み物を。雨のあとは石と木の根がすべります。\n"
               "・冬は日が短く、12月の日の入りは16時50分ごろ（和歌山市。国立天文台）。山の中はそれより早く暗くなるので、15時ごろまでには歩き始めます。\n"
               "・もっと歩きたい人は、本宮大社前から龍神バスで発心門王子（ほっしんもんおうじ）へ上がり（9:30・10:30・12:15発、15分）、本宮大社まで下る道（約7.5km、2〜3時間）も。途中の伏拝王子（ふしおがみおうじ）には休憩所があります。\n"
               "・写真はすべて Wikimedia Commons。",
               "Pilgrims of old took this path after visiting Hongu, heading to Yunomine to purify themselves in the hot water. On the ridge stands the Hanakake Jizo, and in an old grove on the slope is Tsukimigaoka Shrine.\n\n"
               "• About 2 km, 1–2 hours, about 250 m up and 190 m down (Tanabe City Kumano Tourism Bureau). On the Hongu side it starts by the Dainichi-goe Nobori-guchi bus stop, next to Oyunohara.\n"
               "• It is a mountain path: wear good shoes and carry water. After rain the stones and roots get slippery.\n"
               "• Winter days are short: sunset in December is about 16:50 (Wakayama City, National Astronomical Observatory), and it gets dark earlier in the hills, so start by about 15:00.\n"
               "• Want a longer walk? Take the Ryujin bus from Hongu Taisha-mae up to Hosshinmon-oji (9:30, 10:30, 12:15; 15 minutes) and walk back down to Hongu Taisha (about 7.5 km, 2–3 hours), passing a rest stop at Fushiogami-oji.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("大日越（本宮側の入口）", "Dainichi-goe (Hongu end)", 33.832210, 135.769080, "大日越 登り口 本宮"),
               gm("発心門王子", "Hosshinmon-oji", 33.861746, 135.720600, "発心門王子")],
        links=[link("info", "大日越（田辺市熊野ツーリズムビューロー）", "Dainichi-goe (Tanabe City Kumano Tourism Bureau)", U["tb_dainichi"]),
               link("info", "発心門王子〜本宮大社", "Hosshinmon-oji to Hongu Taisha", U["tb_hosshinmon"]),
               link("timetable", "発心門王子へのバス（PDF）", "Buses to Hosshinmon-oji (PDF)", U["tb_hosshinmon_bus"])],
        rows=[row("hours", "約2km・1〜2時間（無料）", "About 2 km, 1–2 hours (free)")],
        tip=T("距離・時間・高低差は田辺市熊野ツーリズムビューロー、日の入りは国立天文台の暦で確かめました。",
              "Distance, time and climb from the Tanabe City Kumano Tourism Bureau; sunset from the National Astronomical Observatory.")),

    yunomine=dict(
        name=T("湯の峰温泉のつぼ湯", "Tsuboyu at Yunomine Onsen"), kind=T("温泉（世界遺産の湯、30分交代）", "Hot spring (World Heritage bath, 30-minute turns)"),
        caution=T("30分交代で、混むと待ちます。タトゥーの決まりは公式に記載なし（要確認）", "30-minute turns; you may wait. Tattoo rules not stated (please check)"),
        blurb=T("川のほとりの小さな小屋の中に、岩をくりぬいたような湯船。世界遺産の一部で、実際に入れる温泉です。",
                "Inside a small hut by the stream is a bath that looks hollowed out of the rock. It is part of a World Heritage Site, and you can actually bathe in it."),
        lat=33.829189, lng=135.757721,
        body=T("谷あいの小さな温泉地で、川のあちこちから湯けむりが上がります。湯の色は日によって変わるといわれます。\n\n"
               "・つぼ湯：6:00〜21:00（受付20:30まで）、不定休。大人800円・12歳未満400円。貸し切りで30分ずつ交代、2〜3人まで（熊野本宮観光協会）。\n"
               "・受付は近くの公衆浴場の番台で、番号札をもらって順番を待ちます。つぼ湯の券で、公衆浴場の一般湯かくすり湯にも1回入れます（シャンプーと石けんは一般湯だけ）。\n"
               "・つぼ湯のタトゥーの決まりは、公式の案内に書かれていません（要確認）。\n"
               "・川沿いの「湯筒（ゆづつ）」では、92℃の源泉で卵や野菜をゆでられます（材料は近くの店で）。\n"
               "・食事は湯の峰温泉売店食堂（11:00〜20:30、15〜17時は休むことあり、月曜休み。熊野本宮観光協会）。\n"
               "・人目が気になる人には、バスで10分ほどの渡瀬温泉に、家族専用の貸切露天風呂もあります（わたらせ温泉、8:00〜19:00、大人1,800円。タトゥーの決まりは要確認）。\n"
               "・写真は2024年9月24〜25日。",
               "A small hot-spring village in a narrow valley, with steam rising from the stream here and there. The water is said to change colour from day to day.\n\n"
               "• Tsuboyu: 6:00–21:00 (last entry 20:30), irregular closing days. ¥800, under-12s ¥400. Private use in 30-minute turns, up to 2–3 people (Kumano Hongu Tourist Association).\n"
               "• Get a numbered ticket at the counter of the public bath nearby and wait for your turn. The Tsuboyu ticket also gets you one bath at the public bath (shampoo and soap only in the general bath).\n"
               "• Tsuboyu’s tattoo rules are not stated in the official information (please check).\n"
               "• At the yuzutsu by the stream you can boil eggs and vegetables in the 92°C spring water (buy them at the shops nearby).\n"
               "• Food: Yunomine Onsen Baiten Shokudo (11:00–20:30, may break 15:00–17:00, closed Mondays; Kumano Hongu Tourist Association).\n"
               "• If you’d rather bathe out of sight, Watarase Onsen, about 10 minutes away by bus, has private family open-air baths (Watarase Onsen, 8:00–19:00, ¥1,800; tattoo rules: please check).\n"
               "• Photos from 24–25 September 2024."),
        gmaps=[gm("つぼ湯", "Tsuboyu", 33.829189, 135.757721, "つぼ湯 湯の峰温泉"),
               gm("バス停 湯の峰温泉", "Bus stop Yunomine Onsen", 33.828724, 135.757448, "湯の峰温泉 バス停")],
        links=[link("official", "つぼ湯・公衆浴場（熊野本宮観光協会）", "Tsuboyu and public bath (Japanese)", U["hj_tsuboyu"]),
               link("info", "渡瀬温泉（貸切露天風呂）", "Watarase Onsen (private baths, Japanese)", U["hj_wataze"]),
               link("timetable", "本宮・湯の峰・川湯のバス（PDF）", "Hongu–Yunomine–Kawayu buses (PDF)", U["tb_local"])],
        rows=[row("hours", "つぼ湯 6:00〜21:00（受付20:30まで）", "Tsuboyu 6:00–21:00 (last entry 20:30)"),
              row("fee", "つぼ湯 大人800円（公衆浴場にも1回入れる）", "Tsuboyu ¥800 (includes one public bath)"),
              row("bus", "湯の峰温泉→本宮大社前 310円", "Yunomine Onsen → Hongu Taisha-mae ¥310", until="2027-02-24")],
        tip=T("時間・料金は熊野本宮観光協会の案内（2026年1月5日更新）で確かめました。タトゥーの決まりは見つかりませんでした。",
              "Hours and fees from the Kumano Hongu Tourist Association (updated 5 Jan 2026). No tattoo policy found.")),

    kawayu=dict(
        name=T("川湯温泉と仙人風呂（12〜2月）", "Kawayu Onsen and Sennin-buro (Dec–Feb)"), kind=T("川原の露天風呂（無料、水着で）", "River bath (free, swimsuit)"),
        caution=T("仙人風呂は12月〜2月末だけ。水着を着て入ります", "Sennin-buro only Dec–end of Feb. Wear a swimsuit"),
        blurb=T("川底から温泉が湧く川。冬は川をせき止めた大きな露天風呂「仙人風呂」ができ、星空の下で入れます。",
                "A river where hot water wells up from the bed. In winter the river is dammed into a huge open-air bath, Sennin-buro, where you can soak under the stars."),
        lat=33.812844, lng=135.774374,
        body=T("川原を掘ると、どこからでも温泉が湧いてきます。冬の仙人風呂は、73℃の源泉に川の水を引き入れて40℃くらいにした、大きな川の湯です。\n\n"
               "・仙人風呂：12月〜2月末（天候で始まりが遅れることあり）、6:30〜22:00（最終入場21:30）、無料、更衣室あり。水着で入ります。雨のあとは入れない日があります（熊野本宮観光協会）。\n"
               "・ほかの季節は、川原を自分で掘る露天風呂（宿に泊まらない人はスコップを持参）か、川湯温泉公衆浴場（6:30〜20:00、火曜休み、大人300円）。\n"
               "・晩ごはんは、御食事処ときわや（17:00〜22:30、不定休）か喫茶こぶち（夜17:00〜20:00、不定休、天然鮎定食・めはり寿し）（熊野本宮観光協会）。\n"
               "・帰りは川湯温泉19:19発の奈良交通バスで新宮駅20:22着。新宮駅21:00発のバスで紀伊勝浦駅21:35〜21:37着（JRなら22:23発・22:45着）。\n"
               "・写真はすべて Wikimedia Commons（川湯の川原。仙人風呂の写真ではありません）。",
               "Dig into the riverbank anywhere and hot water seeps up. In winter, Sennin-buro mixes the 73°C spring with river water to make a big river bath of about 40°C.\n\n"
               "• Sennin-buro: December to end of February (the start can be delayed), 6:30–22:00 (last entry 21:30), free, with changing rooms. Wear a swimsuit. Closed on some days after rain (Kumano Hongu Tourist Association).\n"
               "• In other seasons, dig your own pool in the riverbed (bring a shovel if you are not staying here), or use the Kawayu public bath (6:30–20:00, closed Tuesdays, ¥300).\n"
               "• Dinner: Tokiwaya (17:00–22:30, irregular closing days) or Kissa Kobuchi (evenings 17:00–20:00, irregular closing days; wild ayu set, mehari-zushi) (Kumano Hongu Tourist Association).\n"
               "• Back: the 19:19 Nara Kotsu bus from Kawayu Onsen reaches Shingu Station at 20:22; the 21:00 bus from Shingu reaches Kii-Katsuura Station at 21:35–21:37 (or JR at 22:23, arriving 22:45).\n"
               "• All photos from Wikimedia Commons (the Kawayu riverbed, not Sennin-buro itself)."),
        gmaps=[gm("川湯温泉（仙人風呂）", "Kawayu Onsen (Sennin-buro)", 33.812844, 135.774374, "川湯温泉 仙人風呂")],
        links=[link("official", "仙人風呂（熊野本宮観光協会）", "Sennin-buro (Japanese)", U["hj_sennin"]),
               link("info", "川湯温泉公衆浴場", "Kawayu public bath (Japanese)", U["hj_kawayu_bath"]),
               link("timetable", "本宮→新宮のバス（PDF）", "Hongu → Shingu buses (PDF)", U["tb_hongu_shingu"])],
        rows=[row("hours", "仙人風呂 6:30〜22:00（12月〜2月末）", "Sennin-buro 6:30–22:00 (Dec–end Feb)"),
              row("fee", "仙人風呂は無料。公衆浴場300円", "Sennin-buro free; public bath ¥300"),
              row("bus", "川湯温泉19:19→新宮駅20:22（毎日）", "Kawayu Onsen 19:19 → Shingu Sta. 20:22 (daily)")],
        notices=[NOTE_SENNIN],
        tip=T("仙人風呂・公衆浴場・お店は熊野本宮観光協会、バスは田辺市熊野ツーリズムビューローの時刻表（2026年7月21日）で確かめました。2026〜27年の仙人風呂の始まる日は、まだ発表されていません。",
              "Sennin-buro, the public bath and restaurants from the Kumano Hongu Tourist Association; buses from the Tanabe City Kumano Tourism Bureau (21 Jul 2026). The 2026–27 opening date had not been announced yet.")),

    kamikura=dict(
        name=T("神倉神社（かみくらじんじゃ）とゴトビキ岩", "Kamikura Shrine and Gotobiki-iwa"), kind=T("神社（538段の石段の上）", "Shrine (at the top of 538 steps)"),
        caution=T("急な石段。暗くなってからは登らない", "Very steep steps: don’t climb after dark"),
        blurb=T("538段の急な石段の上に、大きな岩「ゴトビキ岩」と小さな社。新宮の町と海を見下ろします。",
                "At the top of 538 steep steps, a huge rock, Gotobiki-iwa, and a small shrine, looking down over Shingu and the sea."),
        lat=33.724250, lng=135.984110,
        body=T("熊野の神々が最初に降りたと伝わる岩です。源頼朝が寄進したと伝わる、自然石を積んだ急な石段「男坂」を上ります。\n\n"
               "・石段はとても急です。スニーカーなど歩きやすい靴で、歩きながらの撮影はやめましょう（熊野速玉大社の案内）。なだらかな「女坂」もあります。\n"
               "・熊野速玉大社から歩いて15〜20分ほど。\n"
               "・冬（11〜2月ごろ）は16時台に暗くなるので、速玉大社のあとでは時間が足りません。昼の長い季節に。\n"
               "・毎年2月6日の夜は「御燈祭り（おとうまつり）」。松明を持った白装束の人たちが石段を駆け下ります。\n"
               "・写真はすべて Wikimedia Commons。",
               "The rock where, it is said, the gods of Kumano first came down to earth. You climb the Otoko-zaka, a steep stair of natural stones said to have been donated by Minamoto no Yoritomo.\n\n"
               "• The steps are very steep. Wear trainers or similar, and don’t take photos while climbing (Kumano Hayatama Taisha). There is a gentler path, Onna-zaka, too.\n"
               "• About 15–20 minutes’ walk from Kumano Hayatama Taisha.\n"
               "• In winter (roughly November to February) it gets dark before 17:00, so there isn’t time after Hayatama Taisha. Go in the long days of the year.\n"
               "• On the night of 6 February every year is the Oto Matsuri fire festival, when men in white race down the steps with torches.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("神倉神社", "Kamikura Shrine", 33.724250, 135.984110, "神倉神社 新宮")],
        links=[link("official", "神倉神社（熊野速玉大社）", "Kamikura Shrine (Japanese)", U["gotobiki"])],
        rows=[row("fee", "無料", "Free")],
        tip=T("石段と注意は熊野速玉大社の公式サイトで確かめました。歩く時間は地図上の道のりからの目安です。",
              "Steps and safety notes from Kumano Hayatama Taisha’s website; the walking time is estimated from map distances.")),

    kaeri=dict(
        name=T("新宮駅から勝浦へ（夜は勝浦で）", "Back from Shingu to Katsuura (evening in Katsuura)"), kind=T("駅・バス乗り場", "Station and bus stop"),
        blurb=T("新宮駅から紀伊勝浦駅まで、JRで20分ほどか、バスで35〜50分。晩ごはんは勝浦の駅のまわりで。",
                "From Shingu Station to Kii-Katsuura: about 20 minutes by JR, or 35–50 minutes by bus. Dinner near Katsuura station."),
        lat=33.725606, lng=135.994150,
        body=T("・JR 新宮→紀伊勝浦（240円）：平日 18:04→18:26、毎日 19:03→19:28、最終22:23→22:45（土日祝は18:04発がありません）。\n"
               "・バス 新宮駅→紀伊勝浦駅（630円、速玉大社前からは580円）：毎日 17:30・18:30・19:00・20:00・21:00発。速玉大社前は4分あと。\n"
               "・勝浦の晩ごはんと温泉は、別のマップ「那智山と勝浦」の「勝浦の夜」に。\n"
               "・写真は2024年9月（1枚目は新宮駅の川丈線のバス）。",
               "• JR Shingu → Kii-Katsuura (¥240): weekdays 18:04→18:26; daily 19:03→19:28; last 22:23→22:45 (no 18:04 at weekends).\n"
               "• Bus Shingu Station → Kii-Katsuura Station (¥630; ¥580 from Hayatama Taisha-mae): daily at 17:30, 18:30, 19:00, 20:00, 21:00. It passes Hayatama Taisha-mae 4 minutes later.\n"
               "• For dinner and baths in Katsuura, see “Evening in Katsuura” on the separate map “Mt. Nachi & Katsuura”.\n"
               "• Photos from September 2024 (photo 1: a Kawatake Line bus at Shingu Station)."),
        gmaps=[gm("JR新宮駅", "JR Shingu Station", 33.725606, 135.994150, "新宮駅 和歌山")],
        links=[link("timetable", "新宮→勝浦のバス（PDF）", "Shingu → Katsuura buses (PDF)", U["tb_shingu_katsu"]),
               link("info", "那智山と勝浦のマップ（勝浦の夜）", "Mt. Nachi & Katsuura map (evening)", U["nachi"])],
        rows=[row("train", "JR 平日18:04、毎日19:03・22:23発（25分）", "JR weekdays 18:04; daily 19:03, 22:23 (25 min)"),
              row("bus", "新宮駅 17:30・18:30・19:00・20:00・21:00発", "From Shingu Sta. 17:30, 18:30, 19:00, 20:00, 21:00")],
        tip=T("JRは乗換案内（2026年12月3日・5日）、バスは田辺市熊野ツーリズムビューローの時刻表（2026年4月1日）で確かめました。",
              "JR from a route planner (3 and 5 Dec 2026); buses from the Tanabe City Kumano Tourism Bureau (1 Apr 2026).")),
)

LATE = dict(
    file="hongu.json", course="late",
    order=["eki", "hayatama", "hongu", "oyunohara", "dainichi", "yunomine", "kawayu", "kaeri"],
    default=["hayatama", "hongu", "oyunohara", "yunomine"],
    spots=dict(
        eki=dict(
            pre=T("宿で朝ごはんを食べてから。紀伊勝浦駅9:30発のバス（新宮駅ゆき）で、熊野速玉大社前10:03着（580円、毎日同じ時刻）。JRなら9:00発で新宮9:22着、駅から速玉大社まで歩いて15分。",
                  "After breakfast, take the 9:30 bus from Kii-Katsuura Station (for Shingu Station) to Hayatama Taisha-mae, arriving 10:03 (¥580, same every day). By JR: 9:00, arriving Shingu 9:22, then 15 minutes’ walk to the shrine."),
            time=(DEP, "9:30（紀伊勝浦駅前のバス）", "9:30 (bus in front of Kii-Katsuura Station)")),
        hayatama=dict(
            pre=T("まず熊野三山のひとつ目。本宮へのバスは「速玉大社前」10:54発（新宮駅10:50発の51系統）なので、それまでに戻ります。",
                  "The first of the three grand shrines. The bus to Hongu leaves Hayatama Taisha-mae at 10:54 (route 51, from Shingu Station at 10:50), so be back by then."),
            time=(VIS, "10:05〜10:45", "10:05–10:45")),
        hongu=dict(
            pre=T("速玉大社前10:54発のバスで、本宮大社前11:49着（1,450円）。先にお昼を食べて（店は14〜16時に閉まるところが多い）、それから石段を上ります。",
                  "The 10:54 bus from Hayatama Taisha-mae reaches Hongu Taisha-mae at 11:49 (¥1,450). Eat lunch first (most places close at 14:00–16:00), then climb the steps."),
            time=(VIS, "11:50〜13:25（お昼をふくむ）", "11:50–13:25 (including lunch)")),
        oyunohara=dict(
            pre=T("本宮大社から歩いて10分。", "Ten minutes’ walk from the shrine."),
            time=(VIS, "13:30〜14:00", "13:30–14:00")),
        dainichi=dict(
            pre=T("歩くなら、大斎原の横から山道へ。湯の峰温泉に15:45ごろ着きます。歩かない日は、本宮大社前14:23発の奈良交通バスで湯の峰温泉14:34着（310円）。",
                  "If you walk, the trail starts beside Oyunohara and reaches Yunomine Onsen around 15:45. Otherwise take the 14:23 Nara Kotsu bus from Hongu Taisha-mae to Yunomine Onsen (14:34, ¥310)."),
            time=(VIS, "14:05〜15:45（選んだとき）", "14:05–15:45 (if chosen)")),
        yunomine=dict(
            pre=T("着いたら、まず公衆浴場の番台でつぼ湯の番号札を。待つあいだに湯筒で卵をゆでたり、公衆浴場に入ったり。帰りは湯の峰温泉17:01発（53系統）で本宮大社前17:12、17:35発（52系統）で新宮駅18:34着。平日は17:09発の奈良交通バスで新宮駅18:24着でも。",
                  "On arrival, get a Tsuboyu number at the public bath counter first. While you wait, boil eggs in the yuzutsu or try the public bath. To go back: the 17:01 bus (route 53) to Hongu Taisha-mae (17:12), then the 17:35 (route 52) to Shingu Station (18:34). On weekdays the 17:09 Nara Kotsu bus reaches Shingu Station at 18:24."),
            time=(VIS, "14:35〜17:00（大日越を歩いた日は15:45から）", "14:35–17:00 (from 15:45 if you walked)")),
        kawayu=dict(
            pre=T("冬の夜の寄り道。湯の峰温泉から奈良交通バスで川湯温泉へ（平日17:09発・17:19着、土日祝16:34発・16:44着）。晩ごはんと仙人風呂のあと、川湯温泉19:19発で新宮駅20:22着。",
                  "A winter-evening detour. Take the Nara Kotsu bus from Yunomine to Kawayu Onsen (weekdays 17:09→17:19; weekends and holidays 16:34→16:44). After dinner and Sennin-buro, the 19:19 bus reaches Shingu Station at 20:22."),
            time=(VIS, "17:20〜19:15（選んだとき）", "17:20–19:15 (if chosen)")),
        kaeri=dict(
            pre=T("新宮駅18:34着なら、JR19:03発（紀伊勝浦19:28着）か19:00発のバス（19:35着）。仙人風呂に寄った日は、新宮駅21:00発のバスで。",
                  "Arriving at Shingu at 18:34, take JR at 19:03 (Kii-Katsuura 19:28) or the 19:00 bus (19:35). After Sennin-buro, take the 21:00 bus from Shingu."),
            time=(DEP, "19:03（JR新宮駅）", "19:03 (JR Shingu)")),
    ),
)

EARLY = dict(
    file="hongu-early.json", course="early",
    order=["eki", "hongu", "oyunohara", "dainichi", "yunomine", "hayatama", "kamikura", "kaeri"],
    default=["hongu", "oyunohara", "dainichi", "yunomine", "hayatama"],
    spots=dict(
        eki=dict(
            pre=T("JR紀伊勝浦7:40発で新宮8:03着（240円）。新宮駅前8:40発のバス（51系統、本宮大社前ゆき）で本宮大社前9:39着（1,560円）。バスだけなら、紀伊勝浦駅7:30発で新宮駅8:18着。朝ごはんは、宿で早めにとるか、本宮の茶店（珍重庵は9:00から）で。",
                  "JR from Kii-Katsuura at 7:40 to Shingu (8:03, ¥240). The 8:40 bus from Shingu Station (route 51, for Hongu Taisha) arrives at Hongu Taisha-mae at 9:39 (¥1,560). By bus only: 7:30 from Kii-Katsuura Station, Shingu Station 8:18. Eat breakfast early at your hotel, or at a tea house in Hongu (Chinchoan opens at 9:00)."),
            time=(DEP, "7:40（JR紀伊勝浦駅）", "7:40 (JR Kii-Katsuura)")),
        hongu=dict(
            pre=T("本宮大社前9:39着。団体のバスが来る前の、静かな時間です。", "Arrive 9:39, before the tour buses, while it is quiet."),
            time=(VIS, "9:40〜10:20", "9:40–10:20")),
        oyunohara=dict(
            pre=T("本宮大社から歩いて10分。", "Ten minutes’ walk from the shrine."),
            time=(VIS, "10:25〜10:50", "10:25–10:50")),
        dainichi=dict(
            pre=T("大斎原の横から山道へ。休みながら歩いて、湯の峰温泉に12:40ごろ。", "From beside Oyunohara into the hills, reaching Yunomine Onsen around 12:40 with breaks."),
            time=(VIS, "10:55〜12:40", "10:55–12:40")),
        yunomine=dict(
            pre=T("お昼は湯の峰温泉売店食堂（月曜休み）で。そのあと、公衆浴場の番台でつぼ湯の番号札を。帰りは湯の峰温泉14:34発の奈良交通バスで、熊野速玉大社前15:40着（新宮駅まで1,570円）。",
                  "Lunch at the Yunomine Onsen shop canteen (closed Mondays), then get a Tsuboyu number at the public bath. Leave on the 14:34 Nara Kotsu bus, arriving at Hayatama Taisha-mae at 15:40 (¥1,570 to Shingu Station)."),
            time=(VIS, "12:40〜14:30", "12:40–14:30")),
        hayatama=dict(
            pre=T("速玉大社前15:40着。門は17:00、神宝館は16:00まで。", "Arrive at Hayatama Taisha-mae at 15:40. Gates close at 17:00, the museum at 16:00."),
            time=(VIS, "15:45〜16:30", "15:45–16:30")),
        kamikura=dict(
            pre=T("昼の長い季節（4〜9月ごろ）だけ。速玉大社から歩いて15〜20分、石段を上り下りして1時間ほど。", "Only in the long days (about April to September): 15–20 minutes’ walk from Hayatama Taisha, then about an hour up and down the steps."),
            time=(VIS, "16:35〜17:40（選んだとき）", "16:35–17:40 (if chosen)")),
        kaeri=dict(
            pre=T("速玉大社前17:34発のバスで紀伊勝浦駅18:09着（580円、毎日）。神倉神社に上った日は、JR新宮19:03発（19:28着）か新宮駅19:00発のバス（19:35着）。",
                  "The 17:34 bus from Hayatama Taisha-mae reaches Kii-Katsuura Station at 18:09 (¥580, daily). After Kamikura Shrine, take JR at 19:03 from Shingu (19:28) or the 19:00 bus from Shingu Station (19:35)."),
            time=(DEP, "17:34（速玉大社前のバス）", "17:34 (Hayatama Taisha-mae bus)")),
    ),
)


def spot(C, no, sid):
    b, o = S[sid], C["spots"][sid]
    name = o.get("name", b["name"])
    kind = o.get("kind", b["kind"])
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for l in ("ja", "en"):
        parts = [name[l]] + ([pre[l]] if pre else []) + [b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": name, "kind": kind, "blurb": o.get("blurb", b["blurb"])}
    caution = o.get("caution", b.get("caution"))
    if caution:
        out["caution"] = caution
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [BUSKAWA])),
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
    h = lambda sid, rule, ja, en, **kw: dict({"spot": N[sid], "rule": rule, "text": T(ja, en)}, **kw)
    picks = [N[k] for k in C["order"] if k not in ("eki", "kaeri")]
    auto = {str(N["eki"]): {"always": True}, str(N["kaeri"]): {"always": True}}
    default = ns(*C["default"])
    if C is LATE:
        sections = [
            {"first": 1, "last": N["hayatama"], "area": T("勝浦 → 新宮", "Katsuura → Shingu"), "title": T("バスで新宮へ、熊野速玉大社", "By bus to Shingu and Hayatama Taisha")},
            {"first": N["hongu"], "last": N["dainichi"], "area": T("本宮", "Hongu"), "title": T("熊野本宮大社と大斎原", "Kumano Hongu Taisha and Oyunohara")},
            {"first": N["yunomine"], "last": N["kawayu"], "area": T("湯の峰・川湯", "Yunomine and Kawayu"), "title": T("世界遺産の湯、つぼ湯", "Tsuboyu, the World Heritage bath")},
            {"first": N["kaeri"], "last": N["kaeri"], "area": T("新宮 → 勝浦", "Shingu → Katsuura"), "title": T("夜は勝浦へ", "Back to Katsuura for the evening")},
        ]
        hints = [
            h("yunomine", {"none": ns("dainichi")},
              "大日越を歩かない日は、大斎原のあと本宮大社前14:23発の奈良交通バスで湯の峰温泉14:34着（310円）。龍神バスなら15:05発・15:29着。",
              "Not walking Dainichi-goe? After Oyunohara, take the 14:23 Nara Kotsu bus from Hongu Taisha-mae to Yunomine Onsen (14:34, ¥310), or the 15:05 Ryujin bus (15:29)."),
            h("kaeri", {"any": ns("kawayu")},
              "仙人風呂に寄った日は、川湯温泉19:19発で新宮駅20:22着、新宮駅21:00発のバスで紀伊勝浦駅21:35〜21:37着（JRなら22:23発）。",
              "After Sennin-buro: the 19:19 bus from Kawayu reaches Shingu Station at 20:22; then the 21:00 bus to Kii-Katsuura (21:35–21:37), or JR at 22:23."),
            h("kawayu", {"any": ns("kawayu")},
              "仙人風呂は12月〜2月末だけ。ほかの季節は川湯温泉公衆浴場（6:30〜20:00、火曜休み）か、川原を掘る露天風呂（スコップを持参）。",
              "Sennin-buro runs only from December to the end of February. Other times, use the Kawayu public bath (6:30–20:00, closed Tuesdays) or dig your own pool in the riverbed (bring a shovel).",
              **{"from": "2027-03-01", "to": "2027-11-30"}),
            h("kawayu", {"any": ns("kawayu")},
              "仙人風呂は12月1日から（例年。天候で遅れることあり）。11月までは川湯温泉公衆浴場（6:30〜20:00、火曜休み）か、川原を掘る露天風呂（スコップを持参）。",
              "Sennin-buro usually opens on 1 December (weather permitting). Until then, use the Kawayu public bath (6:30–20:00, closed Tuesdays) or dig your own pool in the riverbed (bring a shovel).",
              **{"from": "2026-11-01", "to": "2026-11-30"}),
        ]
        note = "「9時半に出発」。紀伊勝浦駅9:30のバス→速玉大社前10:03→熊野速玉大社→10:54のバス→本宮大社前11:49→お昼・本宮大社→大斎原→（大日越か14:23のバス）→湯の峰温泉・つぼ湯→17:01・17:35のバス→新宮駅18:34→JR19:03→紀伊勝浦19:28。冬は川湯の仙人風呂に寄れる。"
    else:
        sections = [
            {"first": 1, "last": N["eki"], "area": T("勝浦 → 本宮", "Katsuura → Hongu"), "title": T("JRとバスで本宮へ", "JR and bus to Hongu")},
            {"first": N["hongu"], "last": N["dainichi"], "area": T("本宮", "Hongu"), "title": T("朝の本宮大社から、熊野古道の大日越", "Morning at Hongu Taisha, then the Dainichi-goe trail")},
            {"first": N["yunomine"], "last": N["yunomine"], "area": T("湯の峰", "Yunomine"), "title": T("お昼とつぼ湯", "Lunch and Tsuboyu")},
            {"first": N["hayatama"], "last": N["kaeri"], "area": T("新宮 → 勝浦", "Shingu → Katsuura"), "title": T("熊野速玉大社に寄って勝浦へ", "Hayatama Taisha on the way back")},
        ]
        hints = [
            h("yunomine", {"none": ns("dainichi")},
              "大日越を歩かない日は、本宮でお昼を食べてから、本宮大社前12:57発の龍神バスで湯の峰温泉13:21着（310円）。帰りは同じく14:34発。",
              "Not walking Dainichi-goe? Have lunch in Hongu, then take the 12:57 Ryujin bus from Hongu Taisha-mae to Yunomine Onsen (13:21, ¥310). Leave on the same 14:34 bus."),
            h("kaeri", {"any": ns("kamikura")},
              "神倉神社に上った日は、JR新宮19:03発（紀伊勝浦19:28着）か、新宮駅19:00発のバス（19:35着）。平日はJR18:04発も。",
              "After Kamikura Shrine, take JR from Shingu at 19:03 (Kii-Katsuura 19:28) or the 19:00 bus from Shingu Station (19:35). On weekdays there is also JR at 18:04."),
        ]
        note = "「早めに出発」。JR紀伊勝浦7:40→新宮8:03→新宮駅8:40のバス→本宮大社前9:39→本宮大社→大斎原→大日越→湯の峰温泉でお昼・つぼ湯→14:34のバス→速玉大社前15:40→熊野速玉大社→（神倉神社）→速玉大社前17:34のバス→紀伊勝浦駅18:09。"
    data = {
        "id": "hongu", "course": C["course"],
        "_note": "熊野本宮と湯の峰温泉（紀伊勝浦に泊まって1日。hongu/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（湯の峰 2024-09-24〜25、紀伊勝浦駅、新宮駅）と、ほかは Wikimedia Commons（一覧は scripts/hongu_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_hongu_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": N["hongu"], "last": N["kawayu"] if C is LATE else N["yunomine"]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。紀伊勝浦駅と帰りの新宮駅は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": "../images/hongu/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
