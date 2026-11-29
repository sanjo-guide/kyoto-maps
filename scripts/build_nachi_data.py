#!/usr/bin/env python3
"""那智山と勝浦（紀伊勝浦に泊まって1日）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_nachi_data.py   （そのあと python3 scripts/sync_nachi.py）
- data/routes/nachi.json        … late ＝9時ごろに出発。勝浦駅9:05のバス→大門坂→熊野那智大社→青岸渡寺・三重塔→那智の滝
                                   →12:34のバスで勝浦へ→にぎわい市場でお昼→ホテル浦島の忘帰洞→勝浦の夜
- data/routes/nachi-early.json  … early＝7時半に出発。7:35のバスで人の少ない朝の大門坂へ。10:34のバスで戻ってブランチ、午後は忘帰洞と港町
  （どちらも「選んで回る」で開く。最初は全部選んである）
- 起点は紀伊勝浦駅のまわりの宿（オーナーの方針 2026-11-30：那智山や熊野本宮は紀伊勝浦を拠点に）。熊野本宮・湯の峰は hongu/ のマップ
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → コースごとの時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- バスは熊野御坊南海バスの那智山線の時刻表（2026年4月1日改正、毎日同じ時刻）と運賃表。2027年2月25日に運賃改定の予定（申請中）
- 写真：オーナーの写真は images/nachi/<スポットのid>-<番号>.jpg（南紀のページ nanki/img の写真＝2024年9月・2025年7月と、
  写真アプリから書き出した紀伊勝浦駅の3枚）。ホテル浦島の忘帰洞は Wikimedia Commons（urashima-w<番号>.jpg。一覧は scripts/nachi_web_photos.json）
- 文章は南紀のページ（nanki/js/data.js）をもとにしている。体験の話（行った・食べた）は書かず、おすすめとして中立に書く（2026-11-30 オーナーの決まり）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/nachi"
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


WEB = json.load(open(f"{R}/scripts/nachi_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    eki=own("eki", 3),
    daimonzaka=own("daimonzaka", 8),
    taisha=own("taisha", 8),
    seigantoji=own("seigantoji", 5),
    taki=own("taki", 8),
    ichiba=own("ichiba", 7),
    urashima=W("urashima"),
    yoru=own("yoru", 6),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
KB = "https://kumanogobobus.nankai-nanki.jp"
KBU = KB + "/cms/wp-kumanogobobus/wp-content/uploads/"
NK = "https://nachikan.jp"
U = dict(
    bus_tt=KBU + urllib.parse.quote("★2026R8.4.1-那智山時刻表.pdf"),
    bus_fare=KBU + urllib.parse.quote("20241106_那智山線HP用運賃表.pdf"),
    bus_local=KB + "/local/" + urllib.parse.quote("熊野エリア") + "/",
    bus_touch=KB + "/tickets/" + urllib.parse.quote("クレジットカード　タッチ決済のご案内") + "/",
    bus_pass=KB + "/tickets/" + urllib.parse.quote("那智エリア世界遺産フリー乗車券") + "-2/",
    bus_fare2027=KB + "/news/" + urllib.parse.quote("【10月21日】路線バスの運賃変更認可申請につきま") + "/",
    bus_en=KB + "/english/",
    tb_bus="https://www.tb-kumano.jp/en/transport/bus/",
    tb_nachi="https://www2.tb-kumano.jp/en/transport/pdf/Nachi-Kii-Katsuura-bus.pdf",
    taisha="https://kumanonachitaisha.or.jp/", taisha_faq="https://kumanonachitaisha.or.jp/faq/",
    taisha_hm="https://kumanonachitaisha.or.jp/pavilion/houmotsuden/", taisha_taki="https://kumanonachitaisha.or.jp/pavilion/waterfall/",
    taisha_access="https://kumanonachitaisha.or.jp/access/",
    seigantoji="https://seigantoji.or.jp/services/",
    nk=NK + "/", nk_en=NK + "/en/", nk_tour=NK + "/activity/4482",
    nk_shige=NK + "/restaurant/2917/", nk_hinode=NK + "/restaurant/4380/", nk_kaihami=NK + "/restaurant/2951/",
    nk_mimuro=NK + "/restaurant/5223/", nk_masudaya=NK + "/restaurant/2725/", nk_takehara=NK + "/restaurant/2730/",
    nk_nachi=NK + "/restaurant/2739/", nk_yamaga=NK + "/restaurant/2713/", nk_toya=NK + "/restaurant/9363/", nk_senryu=NK + "/restaurant/1580/",
    nk_takinoyu=NK + "/spa/578/", nk_uminoyu=NK + "/spa/2084/", nk_hamayu=NK + "/spa/2609/",
    kenmin="https://www.pref.wakayama.lg.jp/bcms/prefg/000200/kenmin/web/202411/kiichan.html",
    urashima="https://urashimaresortsandspa.jp/wakayama-hotelurashima/spa/day/",
    urashima_access="https://urashimaresortsandspa.jp/wakayama-hotelurashima/access/",
    nicori="https://retty.me/restaurant/100001630610/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s3112.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s3106.html",
    nanki="../nanki/", hongu="../hongu/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("熊野御坊南海バス 那智山線 時刻表（2026年4月1日改正）", U["bus_tt"],
     "紀伊勝浦駅発 6:45・7:35・8:25・9:05・9:50・10:25・11:05・11:50・12:20・(12:40は3/1〜11/30だけ)・13:05・13:50・14:25・15:05・15:50・16:35・17:35。大門坂は18分後（9:05→9:23、7:35→7:53）、那智山は26分後（9:05→9:31）。"
     "那智山発 7:16・8:10・9:07・9:47・10:32・11:07・11:42・12:32・13:02・(13:27は3/1〜11/30)・13:57・14:32・15:07・15:42・16:27・17:12・18:04。那智の滝前は2分後（12:32→12:34）、紀伊勝浦駅着は26分後（12:34→12:58、10:34→10:58）。通年・毎日同じ時刻"),
    ("那智山線 運賃表（2023年10月1日改正）", U["bus_fare"], "紀伊勝浦駅→大門坂 480円、→那智山 630円。那智駅→大門坂 350円、→那智山 510円"),
    ("田辺市熊野ツーリズムビューロー 那智山行きバス（2026年4月1日）", U["tb_nachi"], "時刻は上と同じ。運賃 勝浦駅→大門坂480円・那智山/那智の滝前630円。那智山のバス停から熊野那智大社・青岸渡寺へ473段、徒歩10〜15分"),
    ("熊野御坊南海バス タッチ決済", U["bus_touch"], "全路線バスでVisa・Mastercard・JCB・American Express・Diners Club・Discover・銀聯のタッチ決済が使える。Suica・PASMOなどの全国共通ICカード、電子マネーは使えない"),
    ("那智エリア世界遺産フリー乗車券", U["bus_pass"], "大人1,260円・こども630円、当日限り。紀伊勝浦駅から乗って那智駅〜那智山は乗り降り自由。紀伊勝浦駅前きっぷ売り場 8:00〜10:30・11:30〜17:00（年中無休、PayPay可）、乗換案内アプリでも"),
    ("熊野御坊南海バス 運賃変更認可申請（2026年10月21日）", U["bus_fare2027"], "上限運賃の変更を申請。実施予定日 2027年2月25日（認可後に正式決定）、平均改定率 約13.2％、熊野エリア・御坊エリアの一般乗合バス全路線（一部を除く）"),
    ("熊野那智大社 よくあるご質問", U["taisha_faq"], "受付時間は熊野那智大社・飛瀧神社ともに概ね8:00〜16:30。日没後の参拝は遠慮を。飛瀧神社から大社まで徒歩で階段を登って15〜20分。大社から青岸渡寺は徒歩1分、三重塔まで3分"),
    ("熊野那智大社 宝物殿", U["taisha_hm"], "大人300円・小人200円、8:30〜15:30、毎週水曜休館（ほかに臨時休館あり）"),
    ("熊野那智大社 御瀧拝所舞台", U["taisha_taki"], "受付8:00〜16:00、参入料 大人500円・小中学生200円・未就学児無料。片道3分ほど"),
    ("青岸渡寺 拝観案内", U["seigantoji"], "境内は拝観無料、開門7:00〜16:30（年末年始・毎月1日は変わることあり）。三重塔 大人500円・小中学生300円、9:00〜15:40（天候で変わることあり）"),
    ("那智勝浦観光機構 紀伊勝浦駅前観光案内所", U["nk"], "JR紀伊勝浦駅前、9:00〜18:00（年中無休）、0735-52-5311。大門坂駐車場の休憩所前にも観光案内所（不定休）"),
    ("那智勝浦観光機構 生まぐろ市場競りガイドツアー", U["nk_tour"], "勝浦地方卸売市場の第1または第2売場の2階から、公認ガイドとイヤホンガイドで競りを見学。通年、市場の休みの日と毎週火曜はなし。ガイドのみのツアーは毎週水・木・金曜、前日7:00まで予約。朝食/試食付きは大人2名以上、終了8:30ごろ。料金は予約ページ（文中に記載なし）"),
    ("和歌山県「県民の友」2024年11月号（勝浦漁港にぎわい市場）", U["kenmin"], "8:00〜16:00（食堂LO15:30）、火曜休み"),
    ("那智勝浦観光機構 市場ごはんしげ", U["nk_shige"], "にぎわい市場内。8:00〜16:00（LO15:30）、火曜・にぎわい市場の定休日と同じ。英語メニューあり"),
    ("那智勝浦観光機構 足湯 滝乃湯", U["nk_takinoyu"], "紀伊勝浦駅前（築地6丁目）、6:00〜22:00、無料、無休（メンテナンスで休むことあり）"),
    ("那智勝浦観光機構 足湯 海乃湯", U["nk_uminoyu"], "築地7丁目12-12（にぎわい市場のとなり）、6:00〜22:00、無料、無休"),
    ("那智勝浦観光機構 天然温泉公衆浴場はまゆ", U["nk_hamayu"], "勝浦970。15:00〜21:00（開始時間は変わることあり）、日曜・火曜休み。大人490円・小学生170円。シャンプー等なし（番台で販売）"),
    ("那智勝浦観光機構 お食事処かいはみ", U["nk_kaihami"], "那智山712。11:00〜15:00、不定休。まぐろ丼、熊野そば・めはり定食。英語メニューあり"),
    ("那智勝浦観光機構 那智黒亭みむろ", U["nk_mimuro"], "那智山195。8:30〜16:30、不定休。那智黒ソフトクリーム、めはりのセットなど。現金・カード・PayPay"),
    ("那智勝浦観光機構 ハーバー食堂 日の出丸", U["nk_hinode"], "築地4-4-1。7:00〜13:30、17:00〜21:30（LO20:40）、月曜・不定休。現金・PayPay"),
    ("那智勝浦観光機構 まぐろ料理 ますだや", U["nk_masudaya"], "築地5-2-14。11:00〜14:00、17:00〜21:00、火曜休み。JCB・VISA・AMEX。英語メニューあり"),
    ("那智勝浦観光機構 まぐろお食事 竹原", U["nk_takehara"], "築地4-3-23。11:00〜14:00、17:00〜21:00、不定休。カウンター席のみ。英語メニューあり"),
    ("那智勝浦観光機構 まぐろ三昧那智", U["nk_nachi"], "築地2-3-10。11:00〜20:00（LO19:30）、不定休"),
    ("那智勝浦観光機構 ほんまもんまぐろ丼の店 山賀", U["nk_yamaga"], "築地5-2-6。11:00〜19:00、不定休"),
    ("那智勝浦観光機構 鮪十屋", U["nk_toya"], "築地8-6-5。11:00〜14:00、火曜休み。現金・カード・PayPay"),
    ("那智勝浦観光機構 川柳", U["nk_senryu"], "築地4-3-27。8:00〜16:00、不定休。鉄火丼など。英語メニューあり"),
    ("ホテル浦島 日帰り温泉（公式）", U["urashima"], "大人2,500円・子ども1,250円（3歳〜小学生）、タオル・バスタオル付き。受付9:00〜18:00（最終利用19:00）。4か所の温泉。清掃時間 忘帰洞10:00〜13:00、ハマユウの湯・滝の湯12:00〜15:00、玄武洞12:00〜16:00、磯の湯9:00〜12:00。年間計画休館日・臨時休館あり。タトゥーの記載は見つからない（よくあるご質問にもなし）"),
    ("ホテル浦島 アクセス（公式）", U["urashima_access"], "観光桟橋から送迎船。午前は7:30〜10:20、午後は15:10から15分間隔、桟橋発最終18:40。10:30〜14:50は桟橋発の送迎バス（20分ごと）、18:50以降もバス。代表電話0735-52-1011"),
    ("nicori（Retty。公式サイトなし）", U["nicori"], "kitchen nicori。昼11:30〜13:30、夜18:00〜21:30、日曜・第3月曜休み、紀伊勝浦駅から徒歩3分、PayPay可（Retty の情報）"),
    ("日の入り（和歌山市）12月", U["sun_dec"], "12/1 16:50、12/15 16:51"),
    ("日の入り（和歌山市）6月", U["sun_jun"], "6/1 19:06、6/15 19:13"),
]]

BUS = link("timetable", "那智山線の時刻表（PDF、2026年4月1日改正）", "Nachisan Line timetable (PDF)", U["bus_tt"], U["tb_nachi"])
NOTE_FARE = notice(
    "2027年2月25日から運賃が上がる予定", "Bus fares due to rise on 25 Feb 2027",
    "熊野御坊南海バスは、2027年2月25日から運賃を上げる予定です（国に申請中。平均で約13％）。決まったらバス会社のお知らせに出ます。",
    "Kumano Gobo Nankai Bus plans to raise fares from 25 February 2027 (awaiting approval; about 13% on average). Check the company’s notices nearer the time.",
    U["bus_fare2027"], start="2026-11-30", to="2027-03-31")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    eki=dict(
        name=T("紀伊勝浦駅（バスで那智山へ）", "Kii-Katsuura Station (bus to Mt. Nachi)"), kind=T("駅・バス乗り場", "Station and bus stop"),
        caution=T("バスは現金かクレジットカードのタッチ決済。交通系ICカードは使えません", "Bus: cash or contactless credit card. IC cards (Suica, ICOCA) don’t work"),
        blurb=T("駅前から那智山行きのバス。大門坂まで18分、480円。改札を出てすぐのところに、無料の足湯もあります。",
                "Buses for Mt. Nachi leave from in front of the station: 18 minutes and ¥480 to Daimonzaka. There is a free footbath just outside the gates, too."),
        lat=33.628108, lng=135.941826,
        body=T("・那智山行きは熊野御坊南海バスの「那智山線」。駅前のバス乗り場（バス停の名前は「勝浦駅」）から出て、大門坂まで18分・480円、那智の滝前・那智山まで23〜26分・630円です。毎日同じ時刻（2026年4月1日改正）。\n"
               "・行き（勝浦駅発）：7:35・8:25・9:05・9:50・10:25・11:05…。帰り（那智の滝前発）：10:34・11:09・11:44・12:34・13:04・13:59・14:34・15:09・15:44・16:29・17:14、最終18:06。\n"
               "・運賃は降りるときに払います。現金か、クレジットカードのタッチ決済（Visa・Mastercard・JCB・アメックスなど）。Suica・ICOCA などの交通系ICカードは使えません（バス会社の案内）。\n"
               "・「那智エリア世界遺産フリー乗車券」（1,260円、その日だけ、那智駅〜那智山は乗り降り自由）もあります。駅前のバスのきっぷ売り場（8:00〜10:30・11:30〜17:00）か「乗換案内」アプリで。大門坂で降りて那智山から帰るだけなら、片道ずつ（480円と630円）払えば足ります。\n"
               "・駅前の観光案内所は9:00〜18:00（年中無休）。改札を出てすぐの足湯「滝乃湯」は6:00〜22:00、無料（那智勝浦観光機構）。\n"
               "・熊野本宮大社と湯の峰温泉のつぼ湯へは、新宮で乗り換えて1時間半ほど。別のマップ「熊野本宮と湯の峰温泉」にしてあります。",
               "• Buses for Mt. Nachi are Kumano Gobo Nankai Bus’s Nachisan Line. They leave from the bus stop in front of the station (the stop is called “Katsuura-eki”): 18 minutes and ¥480 to Daimonzaka, 23–26 minutes and ¥630 to Nachi-no-Taki-mae (the falls) and Nachisan. Same times every day (timetable from 1 April 2026).\n"
               "• Out (from Katsuura-eki): 7:35, 8:25, 9:05, 9:50, 10:25, 11:05… Back (from Nachi-no-Taki-mae): 10:34, 11:09, 11:44, 12:34, 13:04, 13:59, 14:34, 15:09, 15:44, 16:29, 17:14, last 18:06.\n"
               "• Pay when you get off: cash or a contactless credit card (Visa, Mastercard, JCB, Amex and others). IC cards such as Suica and ICOCA are not accepted (bus company).\n"
               "• There is also a Nachi Area World Heritage day pass (¥1,260, hop on and off between Nachi Station and Nachisan), sold at the bus ticket window by the station (8:00–10:30, 11:30–17:00) or in the Norikae Annai app. If you only ride up to Daimonzaka and back from Nachisan, single fares (¥480 and ¥630) are enough.\n"
               "• The tourist information office by the station is open 9:00–18:00 every day. The free footbath Takinoyu, just outside the gates, is open 6:00–22:00 (Nachikatsuura Tourism Organization).\n"
               "• Kumano Hongu Taisha and the Tsuboyu bath are about 1½ hours away via Shingu: see the separate map “Kumano Hongu and Yunomine Onsen”."),
        gmaps=[gm("JR紀伊勝浦駅", "JR Kii-Katsuura Station", 33.628108, 135.941826, "紀伊勝浦駅")],
        links=[BUS, link("info", "タッチ決済の案内（熊野御坊南海バス）", "Contactless payment (bus company, Japanese)", U["bus_touch"]),
               link("info", "那智エリア世界遺産フリー乗車券", "Nachi Area World Heritage day pass (Japanese)", U["bus_pass"]),
               link("info", "那智勝浦観光機構（観光案内所）", "Nachikatsuura Tourism Organization", U["nk"], U["nk_en"])],
        rows=[row("bus", "勝浦駅→大門坂：7:35・8:25・9:05・9:50・10:25（18分）", "Katsuura-eki → Daimonzaka: 7:35, 8:25, 9:05, 9:50, 10:25 (18 min)"),
              row("bus", "那智の滝前→勝浦駅：10:34・11:09・12:34・13:04・13:59・14:34…最終18:06（24分）", "Nachi-no-Taki-mae → Katsuura-eki: 10:34, 11:09, 12:34, 13:04, 13:59, 14:34… last 18:06 (24 min)"),
              row("fee", "勝浦駅→大門坂 480円、→那智の滝前・那智山 630円", "Katsuura-eki → Daimonzaka ¥480; → Nachi-no-Taki-mae / Nachisan ¥630", until="2027-02-24"),
              row("pay", "現金かクレジットカードのタッチ決済（交通系ICカードは不可）", "Cash or contactless credit card (no IC cards)")],
        notices=[NOTE_FARE],
        tip=T("時刻と運賃は熊野御坊南海バスの時刻表（2026年4月1日改正）・運賃表と、田辺市熊野ツーリズムビューローの時刻表で確かめました。",
              "Times and fares from Kumano Gobo Nankai Bus’s timetable (from 1 April 2026) and fare table, and the Tanabe City Kumano Tourism Bureau’s timetable.")),

    daimonzaka=dict(
        name=T("大門坂（だいもんざか）", "Daimonzaka"), kind=T("熊野古道の石段", "Stone steps of the Kumano Kodo"),
        caution=T("石段はすべりやすい。歩きやすい靴で", "Slippery steps: wear good shoes"),
        blurb=T("2本の大きな杉「夫婦杉（めおとすぎ）」の間から、苔むした石段が杉並木の中をまっすぐ上っていきます。",
                "Between a pair of giant cedars, the “Meoto-sugi”, mossy stone steps climb straight up through an avenue of cedars."),
        lat=33.670609, lng=135.896504,
        body=T("熊野古道の一部で、那智山へ上る参詣道です。バスで那智山まで行くこともできますが、ここから歩いて上ると、杉の香りと石の冷たさの中で、少しずつ山に入っていくのがわかります。\n\n"
               "・バス停「大門坂」で降りて、坂の入口へ。入口の朱色の小さな橋を渡ると、夫婦杉です。\n"
               "・休みながら上って40分ほどで、熊野那智大社の参道の石段につながります。上りが続くので、飲み物を持って。\n"
               "・雨のあとは石段がとてもすべりやすくなります。底のしっかりした靴で。\n"
               "・入口近くの大門坂駐車場の休憩所前に、観光案内所があります（不定休。那智勝浦観光機構）。\n"
               "・写真は2024年9月と2025年7月。",
               "It is part of the Kumano Kodo, the pilgrims’ way up to Mt. Nachi. You can ride the bus all the way to the top, but walking up from here you feel yourself entering the mountain step by step, in the smell of cedar and the cool of the stone.\n\n"
               "• Get off at the Daimonzaka bus stop and walk to the foot of the slope. Cross the little vermilion bridge and you are at the twin cedars.\n"
               "• Taking breaks, it is about 40 minutes to the steps leading up to Kumano Nachi Taisha. It is uphill all the way, so bring something to drink.\n"
               "• After rain the stones get very slippery. Wear shoes with a good grip.\n"
               "• There is a small tourist information point by the rest area of the Daimonzaka car park near the start (irregular hours; Nachikatsuura Tourism Organization).\n"
               "• Photos from September 2024 and July 2025."),
        gmaps=[gm("大門坂（入口）", "Daimonzaka (start)", 33.670609, 135.896504, "大門坂 那智勝浦")],
        links=[BUS],
        rows=[row("hours", "自由に歩けます（無料）", "Open any time (free)")],
        tip=T("歩く時間は、休みながら上ったときの目安です。", "The walking time allows for breaks.")),

    taisha=dict(
        name=T("熊野那智大社（くまのなちたいしゃ）", "Kumano Nachi Taisha"), kind=T("神社（熊野三山のひとつ）", "Shrine (one of the three grand shrines of Kumano)"),
        caution=T("宝物殿は水曜休み", "Treasure hall closed on Wednesdays"),
        blurb=T("長い石段を上りきると、朱色の社殿。境内から那智の山々と、その先の海の方まで見渡せます。",
                "At the top of the long steps stand vermilion halls, with a view across the Nachi mountains toward the sea."),
        lat=33.668430, lng=135.890440,
        body=T("熊野三山（熊野本宮大社・熊野速玉大社・熊野那智大社）のひとつです。境内には、樹齢850年といわれる大きな楠（くすのき）があります。\n\n"
               "・境内は自由にお参りできます。社務所・授与所の受付は、だいたい8:00〜16:30。日が沈んでからの参拝は遠慮してほしい、とのことです（神社のよくある質問）。\n"
               "・宝物殿：8:30〜15:30、大人300円、水曜休み（臨時休館あり）。\n"
               "・となりの青岸渡寺までは歩いて1分、三重塔までは3分。\n"
               "・写真は2024年9月と2025年7月。",
               "It is one of the three grand shrines of Kumano (with Kumano Hongu Taisha and Kumano Hayatama Taisha). In the grounds stands a great camphor tree said to be about 850 years old.\n\n"
               "• The grounds are open to visit. The shrine office and amulet counter are open roughly 8:00–16:30, and the shrine asks people not to visit after dark (shrine FAQ).\n"
               "• Treasure hall: 8:30–15:30, ¥300, closed Wednesdays (and occasionally on other days).\n"
               "• Seiganto-ji next door is a minute’s walk; the pagoda is three minutes.\n"
               "• Photos from September 2024 and July 2025."),
        gmaps=[gm("熊野那智大社", "Kumano Nachi Taisha", 33.668430, 135.890440, "熊野那智大社")],
        links=[link("official", "熊野那智大社", "Kumano Nachi Taisha (Japanese)", U["taisha"]),
               link("info", "よくあるご質問（受付時間）", "FAQ (hours, Japanese)", U["taisha_faq"]),
               link("info", "宝物殿", "Treasure hall (Japanese)", U["taisha_hm"])],
        rows=[row("hours", "境内は自由。社務所・授与所 8:00〜16:30ごろ", "Grounds open; office and amulets about 8:00–16:30"),
              row("fee", "境内は無料。宝物殿 300円（8:30〜15:30）", "Grounds free; treasure hall ¥300 (8:30–15:30)"),
              row("closed", "宝物殿は水曜休み", "Treasure hall closed Wednesdays")],
        tip=T("受付時間は神社のよくある質問、宝物殿は神社の公式サイトで確かめました。", "Hours from the shrine’s FAQ; treasure hall from the shrine’s website.")),

    seigantoji=dict(
        name=T("青岸渡寺（せいがんとじ）と三重塔", "Seiganto-ji and the three-storey pagoda"), kind=T("お寺（西国三十三所の第一番）", "Temple (No. 1 of the Saigoku pilgrimage)"),
        caution=T("三重塔は9:00〜15:40", "Pagoda open 9:00–15:40"),
        blurb=T("朱色の三重塔の奥に、まっすぐ落ちる那智の滝。南紀でいちばん有名な眺めは、このお寺の先にあります。",
                "Behind the vermilion pagoda, Nachi Falls drops straight down: the most famous view in Nanki is just past this temple."),
        lat=33.669310, lng=135.889920,
        body=T("熊野那智大社のすぐとなりにある、西国三十三所の第一番札所のお寺です。本堂の横の道を少し下りると、三重塔と滝が一緒に見える場所に出ます。\n\n"
               "・境内は拝観無料、7:00〜16:30（年末年始や毎月1日は変わることあり）。\n"
               "・三重塔は中に入れて、上の階から滝が見えます。9:00〜15:40、大人500円（天気で変わることあり）。\n"
               "・本堂の秘仏のご本尊が開かれるのは、2月3日・4月第2日曜・8月17日（お寺の案内）。\n"
               "・写真は2025年7月（2024年9月は三重塔が工事の覆いの中でした）。",
               "It stands right next to Kumano Nachi Taisha and is the first temple of the Saigoku 33-temple pilgrimage. Walk a little way down the path beside the main hall and you reach the spot where the pagoda and the falls line up.\n\n"
               "• The grounds are free, 7:00–16:30 (may change over New Year and on the 1st of each month).\n"
               "• You can go inside the pagoda and see the falls from the upper floor: 9:00–15:40, ¥500 (may change with the weather).\n"
               "• The hidden main image of the hall is shown on 3 February, the second Sunday of April and 17 August (temple website).\n"
               "• Photos from July 2025 (in September 2024 the pagoda was under scaffolding)."),
        gmaps=[gm("那智山青岸渡寺", "Seiganto-ji", 33.669310, 135.889920, "那智山青岸渡寺"),
               gm("青岸渡寺 三重塔", "Seiganto-ji pagoda", 33.671068, 135.888867, "青岸渡寺 三重塔")],
        links=[link("official", "青岸渡寺（拝観案内）", "Seiganto-ji (visiting, Japanese)", U["seigantoji"])],
        rows=[row("hours", "境内 7:00〜16:30。三重塔 9:00〜15:40", "Grounds 7:00–16:30; pagoda 9:00–15:40"),
              row("fee", "境内は無料。三重塔 大人500円", "Grounds free; pagoda ¥500")],
        tip=T("時間・料金は青岸渡寺の公式サイトで確かめました。", "Hours and fees from the temple’s website.")),

    taki=dict(
        name=T("那智の滝と飛瀧神社（ひろうじんじゃ）", "Nachi Falls and Hiro Shrine"), kind=T("滝（飛瀧神社のご神体）", "Waterfall (the deity of Hiro Shrine)"),
        caution=T("御瀧拝所舞台は8:00〜16:00", "Viewing stage 8:00–16:00"),
        blurb=T("落差133m、一段の滝としては日本一の高さ。杉の森の石段を下りると、鳥居の向こうに真っ白な滝。",
                "A 133-metre single drop, the tallest in Japan. Walk down the steps through the cedars and the white falls appear beyond a torii gate."),
        lat=33.674188, lng=135.887666,
        body=T("滝そのものがご神体で、滝の下の飛瀧神社にお参りします。滝の近くの「御瀧拝所舞台」まで行くと、しぶきを感じるほどの近さです。\n\n"
               "・三重塔から石段の道を下りて、飛瀧神社の鳥居まで10〜15分ほど（逆に上ると、神社の案内では15〜20分）。\n"
               "・御瀧拝所舞台：受付8:00〜16:00、大人500円・小中学生200円。社務所の横から片道3分ほど（熊野那智大社の公式サイト）。\n"
               "・帰りのバスは、鳥居を出て坂を下りた国道沿いの「那智の滝前」から。\n"
               "・那智山でお昼にするなら、「お食事処かいはみ」（11:00〜15:00、不定休、まぐろ丼やめはり定食）。ひと休みは、那智黒総本舗の直営店「那智黒亭みむろ」（8:30〜16:30、不定休、黒糖を練りこんだ那智黒ソフトクリーム）。どちらも那智勝浦観光機構の案内です。\n"
               "・写真は2024年9月と2025年7月。",
               "The falls themselves are the deity, worshipped at Hiro Shrine below. From the Otaki-haisho viewing stage close to the falls you can feel the spray.\n\n"
               "• From the pagoda, walk down the stepped path to the torii of Hiro Shrine: 10–15 minutes (15–20 minutes going up, according to the shrine).\n"
               "• Otaki-haisho viewing stage: 8:00–16:00, ¥500 (children ¥200), about 3 minutes’ walk from the shrine office (Kumano Nachi Taisha website).\n"
               "• The bus back leaves from Nachi-no-Taki-mae, on the main road below the torii.\n"
               "• For lunch on the mountain, Kaihami (11:00–15:00, irregular closing days) serves tuna bowls and mehari-zushi. For a break, Nachiguro-tei Mimuro (8:30–16:30, irregular closing days), run by the Nachiguro candy maker, has a brown-sugar soft-serve. Both per the Nachikatsuura Tourism Organization.\n"
               "• Photos from September 2024 and July 2025."),
        gmaps=[gm("飛瀧神社（那智の滝）", "Hiro Shrine (Nachi Falls)", 33.674188, 135.887666, "飛瀧神社"),
               gm("バス停 那智の滝前", "Bus stop Nachi-no-Taki-mae", 33.672511, 135.889002, "那智の滝前 バス停")],
        links=[link("official", "飛瀧神社と御瀧拝所舞台（熊野那智大社）", "Hiro Shrine and viewing stage (Japanese)", U["taisha_taki"]),
               link("info", "お食事処かいはみ（那智勝浦観光機構）", "Kaihami (tourism organization, Japanese)", U["nk_kaihami"]),
               link("info", "那智黒亭みむろ（那智勝浦観光機構）", "Nachiguro-tei Mimuro (Japanese)", U["nk_mimuro"]), BUS],
        rows=[row("hours", "御瀧拝所舞台 8:00〜16:00", "Viewing stage 8:00–16:00"),
              row("fee", "御瀧拝所舞台 大人500円（滝の前の鳥居までは無料）", "Viewing stage ¥500 (free as far as the torii)")],
        tip=T("時間・料金と歩く時間は熊野那智大社の公式サイト、お店は那智勝浦観光機構の案内で確かめました。",
              "Hours, fees and walking times from Kumano Nachi Taisha’s website; restaurants from the Nachikatsuura Tourism Organization.")),

    ichiba=dict(
        name=T("勝浦漁港とにぎわい市場（まぐろのお昼）", "Katsuura port and Nigiwai Market (tuna lunch)"), kind=T("市場・食堂", "Market and canteen"),
        caution=T("火曜休み。食堂のラストオーダー15:30", "Closed Tuesdays. Canteen last order 15:30"),
        blurb=T("一度も冷凍していない生のまぐろが水揚げされる港。市場の食堂で、まぐろの丼を。",
                "A port that lands fresh tuna that has never been frozen. Have a tuna bowl in the market canteen."),
        lat=33.626590, lng=135.943940,
        body=T("勝浦は、はえ縄漁でとった生まぐろの水揚げで知られる港です（那智勝浦観光機構）。港の「にぎわい市場」には、魚屋さんや食堂が並びます。\n\n"
               "・にぎわい市場は8:00〜16:00、火曜休み（和歌山県の広報誌「県民の友」2024年11月号）。中の食堂「市場ごはんしげ」は8:00〜16:00（ラストオーダー15:30）、火曜休み、英語メニューあり（那智勝浦観光機構）。\n"
               "・市場のとなりに、海を見ながら入れる無料の足湯「海乃湯」（6:00〜22:00、無休）。底にまぐろの絵が描いてあります。\n"
               "・火曜は駅の近くの店へ。まぐろ三昧那智（11:00〜20:00）、ほんまもんまぐろ丼の店 山賀（11:00〜19:00）、川柳（8:00〜16:00、英語メニューあり）。どれも不定休なので、念のため電話で（那智勝浦観光機構の案内）。\n"
               "・朝の生まぐろの競りは、那智勝浦観光機構のガイドツアーで、市場の2階から見学できます（イヤホンガイドつき、要予約）。ガイドだけのツアーは水・木・金曜で、前日の7:00までに予約。火曜と市場の休みの日はありません。料金と集合時間は予約ページで確かめて（要確認）。\n"
               "・写真は2024年9月と2025年7月。",
               "Katsuura is known for landing fresh longline-caught tuna (Nachikatsuura Tourism Organization). Nigiwai Market on the harbour has fishmongers and canteens.\n\n"
               "• Nigiwai Market: 8:00–16:00, closed Tuesdays (Wakayama Prefecture’s newsletter, November 2024). Its canteen Ichiba Gohan Shige: 8:00–16:00 (last order 15:30), closed Tuesdays, English menu (Nachikatsuura Tourism Organization).\n"
               "• Right next to the market is Uminoyu, a free footbath facing the sea (6:00–22:00, every day), with a tuna painted on the bottom.\n"
               "• On Tuesdays, try places near the station: Maguro Zanmai Nachi (11:00–20:00), Yamaga (11:00–19:00), Senryu (8:00–16:00, English menu). All have irregular closing days, so call ahead if you can (per the tourism organization).\n"
               "• You can watch the early-morning fresh tuna auction from the market’s upper floor on a guided tour by the Nachikatsuura Tourism Organization (earphone guide, booking required). Guide-only tours run Wednesday to Friday; book by 7:00 the day before. No tours on Tuesdays or market holidays. Check the price and meeting time on the booking page.\n"
               "• Photos from September 2024 and July 2025."),
        gmaps=[gm("勝浦漁港にぎわい市場", "Katsuura Nigiwai Market", 33.626590, 135.943940, "勝浦漁港にぎわい市場"),
               gm("足湯 海乃湯", "Uminoyu footbath", 33.626400, 135.944300, "海乃湯 足湯 那智勝浦")],
        links=[link("info", "市場ごはんしげ（那智勝浦観光機構）", "Ichiba Gohan Shige (Japanese)", U["nk_shige"]),
               link("info", "生まぐろ市場競りガイドツアー（予約）", "Tuna auction guided tour (booking, Japanese)", U["nk_tour"]),
               link("info", "足湯 海乃湯", "Uminoyu footbath (Japanese)", U["nk_uminoyu"])],
        rows=[row("hours", "市場 8:00〜16:00（食堂のラストオーダー15:30）", "Market 8:00–16:00 (canteen last order 15:30)"),
              row("closed", "火曜", "Tuesdays")],
        tip=T("市場の時間は和歌山県の広報誌（2024年11月号。市場の公式サイトは見つかりませんでした）、食堂・ほかの店・足湯・競りのツアーは那智勝浦観光機構の案内で確かめました。",
              "Market hours from Wakayama Prefecture’s newsletter (Nov 2024; no market website found); the canteen, other restaurants, footbath and auction tour from the Nachikatsuura Tourism Organization.")),

    urashima=dict(
        name=T("ホテル浦島の「忘帰洞（ぼうきどう）」（日帰り入浴）", "Bokido cave bath at Hotel Urashima (day visit)"), kind=T("温泉（日帰り入浴 2,500円）", "Hot spring (day visit ¥2,500)"),
        caution=T("忘帰洞は10:00〜13:00清掃。タトゥーの決まりは公式に記載なし（要確認）", "Bokido closed for cleaning 10:00–13:00. Tattoo rules not stated (please check)"),
        blurb=T("太平洋に口を開けた天然の洞窟の中の温泉。勝浦の港から、ホテルの送迎船で渡ります。",
                "A hot spring inside a natural sea cave that opens onto the Pacific. You cross from Katsuura harbour on the hotel’s boat."),
        lat=33.625462, lng=135.951059,
        body=T("湯船につかったまま、洞窟の口の向こうに波が打ち寄せるのが見えます。港の向かいの半島がまるごとホテルで、日帰りでも入れます。\n\n"
               "・日帰り入浴は大人2,500円（3歳〜小学生1,250円）、タオル・バスタオル付き。受付9:00〜18:00、最終利用19:00。洞窟風呂の「忘帰洞」など4か所に入れます（ホテルの公式サイト）。\n"
               "・清掃中は入れません：忘帰洞10:00〜13:00、ハマユウの湯・滝の湯12:00〜15:00、玄武洞12:00〜16:00、磯の湯9:00〜12:00。\n"
               "・行き方：紀伊勝浦駅から歩いて6分ほどの観光桟橋から、ホテルの送迎船で。15:10からは15分ごと（桟橋発の最終18:40）。10:30〜14:50は、船の代わりに桟橋から送迎バス（20分ごと）。天気が悪いと船はバスに変わります。\n"
               "・タトゥーについては、公式サイトに記載が見つかりませんでした（要確認。代表電話0735-52-1011）。\n"
               "・年に何日か休館日があります（年間計画休館日・臨時休館）。\n"
               "・写真はすべて Wikimedia Commons。",
               "From the bath you watch the waves rolling in beyond the mouth of the cave. The whole peninsula across the harbour is the hotel, and day visitors can bathe.\n\n"
               "• Day visit ¥2,500 (age 3 to primary school ¥1,250), towels included. Reception 9:00–18:00, last use 19:00. Four baths, including the Bokido cave (hotel website).\n"
               "• Closed for cleaning: Bokido 10:00–13:00, Hamayu and Taki baths 12:00–15:00, Genbudo 12:00–16:00, Iso bath 9:00–12:00.\n"
               "• Getting there: the hotel’s boat leaves from the Kanko-sanbashi pier, about 6 minutes’ walk from Kii-Katsuura Station: every 15 minutes from 15:10 (last from the pier 18:40). From 10:30 to 14:50 a shuttle bus runs from the pier instead (every 20 minutes), and the bus also replaces the boat in bad weather.\n"
               "• We could not find tattoo rules on the hotel’s website (please check: 0735-52-1011).\n"
               "• The hotel has some planned closing days each year.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("ホテル浦島", "Hotel Urashima", 33.625462, 135.951059, "ホテル浦島"),
               gm("勝浦 観光桟橋（送迎船の乗り場）", "Kanko-sanbashi pier (hotel boat)", 33.627000, 135.943300, "勝浦 観光桟橋")],
        links=[link("official", "日帰り温泉（ホテル浦島）", "Day bathing (Hotel Urashima, Japanese)", U["urashima"]),
               link("info", "アクセス・送迎船の時刻（ホテル浦島）", "Access and boat times (Japanese)", U["urashima_access"])],
        rows=[row("hours", "受付9:00〜18:00（最終利用19:00）。忘帰洞は10:00〜13:00清掃", "Reception 9:00–18:00 (last use 19:00); Bokido cleaning 10:00–13:00"),
              row("fee", "大人2,500円（タオル付き）", "¥2,500 (towels included)")],
        tip=T("料金・時間・清掃時間・送迎船はホテル浦島の公式サイトで確かめました。タトゥーの決まりは見つかりませんでした。",
              "Fees, hours, cleaning times and the boat from Hotel Urashima’s website. No tattoo policy found.")),

    yoru=dict(
        name=T("勝浦の夜（まぐろの晩ごはんと湯）", "Evening in Katsuura (tuna dinner and a bath)"), kind=T("晩ごはん・公衆浴場・足湯", "Dinner, public bath and footbaths"),
        blurb=T("駅のまわりに、まぐろの店や居酒屋が集まっています。晩ごはんのあとは、地元の公衆浴場か駅前の足湯へ。",
                "Tuna restaurants and izakaya cluster around the station. After dinner, try the local public bath or the footbath by the station."),
        lat=33.627500, lng=135.943580,
        body=T("夜の勝浦は静かな港町です。駅から歩ける範囲で、晩ごはんとお風呂がそろいます。\n\n"
               "・いちりん：駅の近くの、勝浦の生まぐろと季節の料理の店（1〜2枚目の写真）。営業時間と休みは要確認。\n"
               "・nicori：駅前の通りの、木の外観の店。窯で焼くピザや、地元の魚の料理（3〜6枚目）。夜18:00〜21:30、日曜と第3月曜休み（Retty の情報。要確認）。\n"
               "・那智勝浦観光機構の案内で時間を確かめられた店：ハーバー食堂 日の出丸（17:00〜21:30・ラストオーダー20:40、月曜休み、現金かPayPay）、まぐろ料理 ますだや（17:00〜21:00、火曜休み、カード可）、まぐろお食事 竹原（17:00〜21:00、不定休、カウンターだけ）。\n"
               "・天然温泉公衆浴場「はまゆ」：地元の人が通う昔ながらの共同浴場。15:00〜21:00（始まる時間が変わることあり）、日曜・火曜休み、大人490円。シャンプーなどは置いていません（番台で販売）。タトゥーの決まりは記載なし（要確認）。\n"
               "・足湯「滝乃湯」（駅前）と「海乃湯」（にぎわい市場のとなり）は6:00〜22:00、無料。\n"
               "・写真は2025年7月。",
               "At night Katsuura is a quiet harbour town, and dinner and a bath are all within walking distance of the station.\n\n"
               "• Ichirin: near the station, fresh Katsuura tuna and seasonal dishes (photos 1–2). Hours and closing days: please check.\n"
               "• nicori: on the street by the station, with a wooden front. Oven-baked pizza and local fish (photos 3–6). Evenings 18:00–21:30, closed Sundays and the third Monday (Retty; please check).\n"
               "• Places whose hours we could confirm with the Nachikatsuura Tourism Organization: Harbor Shokudo Hinodemaru (17:00–21:30, last order 20:40, closed Mondays, cash or PayPay), Masudaya (17:00–21:00, closed Tuesdays, cards OK), Takehara (17:00–21:00, irregular closing days, counter only).\n"
               "• Hamayu public bath: an old-style bath used by locals. 15:00–21:00 (opening time can change), closed Sundays and Tuesdays, ¥490. No shampoo provided (sold at the counter). Tattoo rules not stated (please check).\n"
               "• The footbaths Takinoyu (by the station) and Uminoyu (next to Nigiwai Market) are free, 6:00–22:00.\n"
               "• Photos from July 2025."),
        gmaps=[gm("いちりん", "Ichirin", 33.627500, 135.943580, "いちりん 那智勝浦"),
               gm("nicori", "nicori", 33.627580, 135.942950, "kitchen nicori 那智勝浦"),
               gm("天然温泉公衆浴場はまゆ", "Hamayu public bath", 33.630629, 135.949112, "公衆浴場はまゆ 那智勝浦")],
        links=[link("info", "公衆浴場はまゆ（那智勝浦観光機構）", "Hamayu public bath (Japanese)", U["nk_hamayu"]),
               link("info", "ハーバー食堂 日の出丸", "Harbor Shokudo Hinodemaru (Japanese)", U["nk_hinode"]),
               link("info", "まぐろ料理 ますだや", "Masudaya (Japanese)", U["nk_masudaya"]),
               link("info", "足湯 滝乃湯（駅前）", "Takinoyu footbath (Japanese)", U["nk_takinoyu"])],
        rows=[row("hours", "はまゆ 15:00〜21:00（日・火曜休み）。足湯 6:00〜22:00", "Hamayu 15:00–21:00 (closed Sun, Tue); footbaths 6:00–22:00"),
              row("fee", "はまゆ 大人490円。足湯は無料", "Hamayu ¥490; footbaths free")],
        tip=T("はまゆ・足湯・日の出丸・ますだや・竹原は那智勝浦観光機構の案内、nicori は Retty の情報です。いちりんの時間は確かめられませんでした。",
              "Hamayu, the footbaths, Hinodemaru, Masudaya and Takehara from the Nachikatsuura Tourism Organization; nicori from Retty. We could not confirm Ichirin’s hours.")),
)

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
ORDER = ["eki", "daimonzaka", "taisha", "seigantoji", "taki", "ichiba", "urashima", "yoru"]

LATE = dict(
    file="nachi.json", course="late",
    spots=dict(
        eki=dict(
            pre=T("宿で朝ごはんを食べてから。勝浦駅9:05発のバスで、大門坂9:23着。乗り遅れたら次は9:50発（大門坂10:08着）で、あとの時間を45分ずつずらします。",
                  "After breakfast at your hotel, take the 9:05 bus from Katsuura-eki to Daimonzaka (9:23). If you miss it, the next is 9:50 (Daimonzaka 10:08); shift the rest of the day by 45 minutes."),
            time=(DEP, "9:05（勝浦駅のバス乗り場）", "9:05 (Katsuura-eki bus stop)")),
        daimonzaka=dict(
            pre=T("大門坂9:23着。夫婦杉をくぐって、休みながら石段を上ります。", "Arrive 9:23. Pass between the twin cedars and climb the steps at your own pace."),
            time=(VIS, "9:25〜10:10", "9:25–10:10")),
        taisha=dict(
            pre=T("大門坂の上から、さらに石段を上って大社へ。", "From the top of Daimonzaka, a few more flights of steps lead up to the shrine."),
            time=(VIS, "10:15〜10:50", "10:15–10:50")),
        seigantoji=dict(
            pre=T("大社のすぐとなり。三重塔に上るなら、ここでゆっくり。", "Right next to the shrine. If you want to go up the pagoda, take your time here."),
            time=(VIS, "10:50〜11:35", "10:50–11:35")),
        taki=dict(
            pre=T("三重塔から石段の道を下りて、飛瀧神社へ（10〜15分）。帰りは「那智の滝前」12:34発のバスで、紀伊勝浦駅12:58着（次は13:04発・13:28着）。",
                  "Walk down the stepped path from the pagoda to Hiro Shrine (10–15 minutes). Then take the 12:34 bus from Nachi-no-Taki-mae, arriving at Kii-Katsuura Station at 12:58 (next: 13:04, arriving 13:28)."),
            time=(VIS, "11:45〜12:30", "11:45–12:30")),
        ichiba=dict(
            pre=T("駅から港へ歩いて5分。お昼はここで。食堂のラストオーダーは15:30。", "A 5-minute walk from the station to the harbour. Lunch here; the canteen’s last order is 15:30."),
            time=(VIS, "13:05〜14:15", "13:05–14:15")),
        urashima=dict(
            pre=T("市場から観光桟橋はすぐ。14:50までは桟橋から送迎バス、15:10からは送迎船（15分ごと）。忘帰洞の清掃（10:00〜13:00）は終わっています。",
                  "The pier is just by the market. Until 14:50 the shuttle bus runs from the pier; from 15:10 the boat (every 15 minutes). Bokido’s cleaning (10:00–13:00) is over by now."),
            time=(VIS, "14:40〜17:15", "14:40–17:15")),
        yoru=dict(
            pre=T("送迎船で桟橋へ戻って、駅の近くで晩ごはん。", "Take the boat back to the pier and have dinner near the station."),
            time=(VIS, "18:00〜21:00", "18:00–21:00")),
    ),
)

EARLY = dict(
    file="nachi-early.json", course="early",
    spots=dict(
        eki=dict(
            pre=T("人の少ない朝の大門坂へ。勝浦駅7:35発のバスで、大門坂7:53着。朝ごはんは、戻ってから港の市場（8:00から）かハーバー食堂 日の出丸（13:30まで、月曜休み）でゆっくり。出る前は、駅前の足湯（6:00から）でひと息。",
                  "Head for Daimonzaka while it is quiet. The 7:35 bus from Katsuura-eki reaches Daimonzaka at 7:53. Have a late breakfast when you get back, at the harbour market (from 8:00) or Harbor Shokudo Hinodemaru (until 13:30, closed Mondays). The footbath by the station opens at 6:00 if you are early."),
            time=(DEP, "7:35（勝浦駅のバス乗り場）", "7:35 (Katsuura-eki bus stop)")),
        daimonzaka=dict(
            pre=T("大門坂7:53着。朝の光が杉並木に差しこむ時間です。", "Arrive 7:53, when the morning light slants through the cedars."),
            time=(VIS, "7:55〜8:40", "7:55–8:40")),
        taisha=dict(
            pre=T("社務所・授与所は8:00ごろから、宝物殿は8:30から（水曜休み）。", "The shrine office opens around 8:00; the treasure hall at 8:30 (closed Wednesdays)."),
            time=(VIS, "8:45〜9:15", "8:45–9:15")),
        seigantoji=dict(
            pre=T("三重塔は9:00に開きます。塔と滝の眺めは、団体のバスが着く前のこの時間が落ち着いています。",
                  "The pagoda opens at 9:00. The view of the pagoda and the falls is calmer now, before the tour buses arrive."),
            time=(VIS, "9:15〜10:00", "9:15–10:00")),
        taki=dict(
            pre=T("三重塔から石段の道を下りて、飛瀧神社へ（10〜15分）。御瀧拝所舞台は8:00から。帰りは「那智の滝前」10:34発のバスで、紀伊勝浦駅10:58着（次は11:09発・11:33着）。",
                  "Walk down from the pagoda to Hiro Shrine (10–15 minutes); the viewing stage opens at 8:00. Take the 10:34 bus from Nachi-no-Taki-mae, arriving at Kii-Katsuura Station at 10:58 (next: 11:09, arriving 11:33)."),
            time=(VIS, "10:10〜10:30", "10:10–10:30")),
        ichiba=dict(
            pre=T("駅から港へ歩いて5分。遅めの朝ごはん兼お昼に。", "A 5-minute walk to the harbour, for a late breakfast-cum-lunch."),
            time=(VIS, "11:05〜12:05", "11:05–12:05")),
        urashima=dict(
            pre=T("忘帰洞の清掃は13:00まで。観光桟橋13:10発の送迎バスで。帰りは15分ごとの送迎船（15:10から）。",
                  "Bokido is being cleaned until 13:00, so take the 13:10 shuttle bus from the pier. Come back on the boat, every 15 minutes from 15:10."),
            time=(VIS, "13:10〜15:30", "13:10–15:30")),
        yoru=dict(
            pre=T("夕方まで宿でひと休みしてから、駅の近くで晩ごはん。", "Rest at your hotel until evening, then have dinner near the station."),
            time=(VIS, "17:30〜21:00", "17:30–21:00")),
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
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [BUS])),
               notices=o.get("notices", []) + b.get("notices", []),
               info={"rows": o.get("rows", []) + b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED},
               photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


for C in (LATE, EARLY):
    N = {k: i for i, k in enumerate(ORDER, 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in ORDER if k != "eki"]
    auto = {str(N["eki"]): {"always": True}}
    sections = [
        {"first": 1, "last": N["eki"], "area": T("紀伊勝浦", "Kii-Katsuura"), "title": T("駅前からバスで那智山へ", "The bus to Mt. Nachi")},
        {"first": N["daimonzaka"], "last": N["taki"], "area": T("那智山", "Mt. Nachi"),
         "title": T("大門坂を上って、大社・お寺・滝へ", "Up Daimonzaka to the shrine, temple and falls")},
        {"first": N["ichiba"], "last": N["yoru"], "area": T("勝浦", "Katsuura"),
         "title": T("まぐろのお昼、洞窟の温泉、港町の夜", "Tuna for lunch, a cave bath, an evening by the harbour")},
    ]
    up = "9:05発なら9:31着" if C is LATE else "7:35発なら8:01着"
    up_en = "9:05 bus arrives 9:31" if C is LATE else "7:35 bus arrives 8:01"
    hints = [
        h("taisha", {"none": ns("daimonzaka")},
          f"大門坂を歩かない日は、そのままバスで終点の「那智山」へ（{up}）。バス停から大社とお寺までは、石段を473段、10〜15分です（田辺市熊野ツーリズムビューローの案内）。",
          f"Not walking Daimonzaka? Stay on the bus to the last stop, Nachisan ({up_en}). From there it is 473 steps, 10–15 minutes, to the shrine and temple (Tanabe City Kumano Tourism Bureau)."),
        h("yoru", {"none": ns("urashima")},
          "忘帰洞に行かない日のお風呂は、公衆浴場「はまゆ」（15:00〜21:00、日・火曜休み、490円）か、駅前と市場の横の無料の足湯へ。",
          "Skipping Bokido? Bathe at the Hamayu public bath (15:00–21:00, closed Sun and Tue, ¥490), or use the free footbaths by the station and the market."),
    ]
    if C is LATE:
        note = "「9時ごろに出発」。勝浦駅9:05→大門坂9:23→大社→青岸渡寺・三重塔→那智の滝→那智の滝前12:34→紀伊勝浦駅12:58→にぎわい市場→ホテル浦島の忘帰洞→勝浦の夜。"
    else:
        note = "「早めに出発」。勝浦駅7:35→大門坂7:53→大社→三重塔（9:00）→那智の滝→那智の滝前10:34→紀伊勝浦駅10:58→市場でブランチ→忘帰洞13:10→宿で休む→勝浦の夜。"
    data = {
        "id": "nachi", "course": C["course"],
        "_note": "那智山と勝浦（紀伊勝浦に泊まって1日。nachi/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（2024-09・2025-07。nanki/img と写真アプリ）と、忘帰洞は Wikimedia Commons（一覧は scripts/nachi_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_nachi_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 1, "last": len(ORDER)},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ（全部）。紀伊勝浦駅は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": picks, "auto": auto, "hints": hints},
        "photoBase": "../images/nachi/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(ORDER, 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]])
