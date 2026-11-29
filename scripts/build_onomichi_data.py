#!/usr/bin/env python3
"""尾道の1日（広島から／京都・大阪から広島へ移る途中に）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_onomichi_data.py   （そのあと python3 scripts/sync_onomichi.py）
- data/routes/onomichi.json       … late＝広島から日帰り（9時ごろに出発）。広島8:49（土日祝8:48）→糸崎で乗り換え→尾道10:15→海沿いを歩いて浄土寺→西國寺→
                                    本通り商店街→尾道ラーメン→天寧寺と坂の路地・猫の細道→千光寺→千光寺公園の頂上 PEAK で夕暮れ→ロープウェイで下りる→
                                    ぽっぽ家で晩ごはん→尾道19:02→広島20:07（新幹線）。
- data/routes/onomichi-stop.json  … stop＝京都・新大阪から広島へ移る途中に立ち寄る。京都8:47（新大阪9:02）ののぞみ5号→福山→尾道10:36、
                                    駅のロッカーに荷物→同じ順に回って、夕暮れのあと尾道18:09→広島19:07（新幹線）。逆向き（広島→京都・大阪）の時刻も1番に書いた
  （どちらも「選んで回る」で開く。1番と10番は自動で入る）
- 起点は広島駅のまわりのホテル（担当への指示 2026-11-30）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → コースごとの時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- 電車の時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ（平日と土曜で同じ）。JR西日本のダイヤ改正（2027年3月ごろ）のあとは確かめ直す
- 千光寺山ロープウェイは2026年12月7日〜25日に年次点検で運休（毎年12月に点検）。お知らせは from/to つき。来年の点検の日程が出たら直す
- 写真：オーナーの写真は images/onomichi/<スポットのid>-<番号>.jpg（広島のページ hiroshima/img の写真と、写真アプリから。2022-10-10・2024-11-08・2026-02-17）。
  浄土寺と西國寺は Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/onomichi_web_photos.json）。
  文章は広島のページ（hiroshima/js/data.js の g-onomichi）をもとにしている。体験の話（行った・食べた）は書かず、おすすめとして中立に書く（2026-11-30 オーナーの決まり）
- 駅のロッカーの料金は、2026年2月17日に尾道駅で撮られた案内表示の写真（写真アプリ）と、広島県の観光サイトの案内で確かめた
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/onomichi"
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


def q(f, t, day, hm, shin=1):
    """確かめた乗換案内（Yahoo!路線情報）の検索結果のURL。day は '2026-12-03' の形。shin=0 は新幹線を使わない検索"""
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": 1,
         "ticket": "ic", "expkind": 1, "shin": shin, "ex": 1, "hb": 1, "al": 1, "lb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/onomichi_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    start=own("start", 2),
    jodoji=W("jodoji"),
    saikokuji=W("saikokuji"),
    hondori=own("hondori", 4),
    ramen=own("ramen", 6),
    saka=own("saka", 5),
    senkoji=own("senkoji", 4),
    peak=own("peak", 8),
    poppoya=own("poppoya", 3),
    kaeri=own("kaeri", 1) + ["start-1.jpg"],
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
U = dict(
    ropeway="https://mt-senkoji-rw.jp/", rw_fare="https://mt-senkoji-rw.jp/fare/", rw_hours="https://mt-senkoji-rw.jp/fare/service/",
    rw_mente="https://mt-senkoji-rw.jp/news/mente-info12/", rw_en="https://mt-senkoji-rw.jp/en/en-fare/",
    shuttle="https://onomichibus.jp/info/30170/",
    senkoji="https://senkouji.jp/", senkoji_faq="https://www.senkouji.jp/faq/", senkoji_access="https://www.senkouji.jp/access/",
    jodoji="https://jyodoji-onomichi.jp/", saikokuji="https://www.saikokuji.jp/haikan/",
    ononavi="https://www.ononavi.jp/", locker="https://dive-hiroshima.com/information/post-77631/",
    faq_parallel="https://support-faq.westjr.co.jp/westjr/faq/show/1403?site_domain=default",
    faq_stop="https://support-faq.westjr.co.jp/westjr/faq/show/1461?site_domain=default",
    ex="https://smart-ex.jp/product/plan/service/", reserved="https://jr-central.co.jp/news/release/_pdf/000045592.pdf",
    baggage="https://smart-ex.jp/reservation/reserve_smart/oversized-baggage/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s3512.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s3506.html",
    jr_info="https://trafficinfo.westjr.co.jp/sanyo.html",
    hiroshima="../hiroshima/", okayama="../okayama/?course=stop",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=d) for a, b, c, d in [
    ("広島→尾道 平日 朝（在来線）", q("広島", "尾道", D1, "08:20", 0), "8:49→糸崎10:06着・10:08発→尾道10:15（1,520円）。9:50→三原11:04・11:28発→尾道11:42", CHECKED),
    ("広島→尾道 土曜 朝（在来線）", q("広島", "尾道", D2, "08:45", 0), "8:48→糸崎10:06・10:08→尾道10:15（1,520円）", CHECKED),
    ("広島→尾道 平日・土曜 朝（新幹線）", q("広島", "尾道", D1, "08:30"), "8:40 こだま942号→三原9:04、9:15発→尾道9:39（IC 2,510円＝乗車券1,520円＋特急990円）。土曜も同じ。9:38 こだま944号→三原10:03・10:30発→尾道10:45", CHECKED),
    ("尾道→広島 平日 夕方〜夜（新幹線）", q("尾道", "広島", D1, "17:30"), "18:09→三原→こだま959号18:41→広島19:07。19:02→こだま961号19:41→広島20:07。20:01→こだま963号20:22→20:46。20:16→こだま965号20:41→21:07。21:05→こだま967号21:41→22:06（いずれも2,510円）", CHECKED),
    ("尾道→広島 土曜 夕方〜夜（新幹線）", q("尾道", "広島", D2, "18:00"), "平日と同じ：18:09→19:07、19:02→20:07、20:01→20:46、20:16→21:07、21:05→22:06", CHECKED),
    ("尾道→広島 平日 夜（在来線）", q("尾道", "広島", D1, "19:30", 0), "20:01→21:36、21:05→22:37、21:59→23:37（1,520円。糸崎で乗り換え）", CHECKED),
    ("尾道→広島 土曜 夜（在来線）", q("尾道", "広島", D2, "20:00", 0), "20:01→21:36、21:05→22:37、21:59→23:37", CHECKED),
    ("京都→尾道 平日・土曜 朝", q("京都", "尾道", D1, "08:00"), "8:47 のぞみ5号（新大阪9:02）→福山10:03、10:17発→尾道10:36。8:09 のぞみ1号→福山9:26、9:48発→尾道10:07。IC：乗車券5,170円＋特急3,400円。土曜も同じ", CHECKED),
    ("新大阪→尾道 平日 朝", q("新大阪", "尾道", D1, "08:30"), "9:02 のぞみ5号→尾道10:36。乗車券4,510円＋特急3,400円", CHECKED),
    ("京都→広島 通しの乗車券", q("京都", "広島", D1, "08:45"), "乗車券6,600円（380.6km）", CHECKED),
    ("新大阪→広島 通しの乗車券", q("新大阪", "広島", D1, "09:00"), "乗車券5,720円（341.6km）", CHECKED),
    ("尾道→京都 平日・土曜 夕方", q("尾道", "京都", D1, "18:00"), "18:10→福山18:31・のぞみ54号18:41→新大阪19:45・京都19:58。18:46→福山19:05・19:16→京都20:46", CHECKED),
    ("JR西日本 並行する在来線", U["faq_parallel"], "東海道・山陽新幹線（東京〜熱海・新下関〜博多を除く）は、新幹線経由の普通乗車券で並行する在来線に乗れる", CHECKED),
    ("JR西日本 途中下車", U["faq_stop"], "普通乗車券は後戻りしない限り何回でも途中下車できる。100kmまでの乗車券などは不可", CHECKED),
    ("スマートEX", U["ex"], "途中下車はできない（岡山のマップの担当が2026-11-22に確認）", "2026-11-22"),
    ("のぞみ全席指定の期間（JR東海）", U["reserved"], "12/25〜1/5、1/9〜11、3/20〜22（岡山のマップの担当が2026-11-22に確認）", "2026-11-22"),
    ("千光寺山ロープウェイ 運賃", U["rw_fare"], "中学生以上 片道500円・往復700円、小学生以下 片道250円・往復350円。JR-WEST RAIL PASS 等の提示で片道450円・往復630円（購入前に提示）", CHECKED),
    ("千光寺山ロープウェイ 運行時間", U["rw_hours"], "基本的に9:00〜17:15、15分おきに両駅を発車。満員なら臨時運行。花見などで延長あり", CHECKED),
    ("千光寺山ロープウェイ 運休", U["rw_mente"], "2026年12月7日（月）〜25日（金）年次点検で運休。徒歩で上り下りできる（片道約30分）。山頂展望台（PEAK）は24時間開放。点検は毎年12月", CHECKED),
    ("おのみちバス 臨時シャトルバス", U["shuttle"], "12/12・13・19・20、長江口（長江通り）⇔千光寺公園、大人250円・現金。長江口発9:00〜15:40、千光寺公園発9:20〜16:00、40分間隔。国道2号の長江口バス停には停まらない", CHECKED),
    ("千光寺 拝観時間", U["senkoji"], "9:00〜17:00", CHECKED),
    ("千光寺 よくあるご質問", U["senkoji_faq"], "境内にトイレなし。千光寺から石段で麓まで約10分。山頂駅・展望台から文学のこみち経由で約10分（上りは+5分）。猫の細道は本堂下の石段を5分下りた場所", CHECKED),
    ("千光寺 交通", U["senkoji_access"], "尾道駅から市営バスで長江口、ロープウェイ山頂駅から文学のこみちで千光寺へ（約5分）", CHECKED),
    ("千光寺 お知らせ", U["senkoji"], "鼓岩（ポンポン岩）が日本音響学会の「音響遺産」に選定（2026-05-31）", CHECKED),
    ("浄土寺 公式", U["jodoji"], "国宝の本堂・多宝塔。拝観9:00〜16:00（受付15:45）、大人300円・中学生以下150円。2027年1月1日から大人500円・中学生以下250円。休観日1/1〜1/4。尾道駅からバス約5分「浄土寺下」、石段3分。徒歩は古寺めぐりコースで約25分", CHECKED),
    ("西國寺 拝観案内", U["saikokuji"], "参拝8:00〜17:00（参拝約50分）。持佛堂の内拝9:00〜16:30・500円。仁王門に願掛けわらじ（トップページ）", CHECKED),
    ("尾道駅の荷物預かり（広島県の観光サイト Dive! Hiroshima）", U["locker"], "尾道駅のロッカー 4:00〜23:59。小200〜900円・中300〜1,200円・大400〜1,500円、最初の60分無料。駅の中にコインロッカーもある", CHECKED),
    ("尾道駅のロッカーの案内表示（写真アプリ 2026-02-17 15:27 の写真）", "", "コインを使わないコインロッカー：全サイズ1時間無料、2時間ごとに小300円・中400円・大600円、24時間で最大900円・1,200円・1,500円。交通系ICカード・クレジットカード（タッチ）", CHECKED),
    ("日の入り（広島）12月", U["sun_dec"], "12/1 17:00、12/12 17:01", CHECKED),
    ("日の入り（広島）6月", U["sun_jun"], "6/1 19:17", CHECKED),
]]

ROPEWAY = link("official", "千光寺山ロープウェイ", "Mt. Senkoji Ropeway", U["ropeway"], U["rw_en"])
JR = link("timetable", "乗換案内（Yahoo!路線情報）", "Route planner (Yahoo! Japan, Japanese)", "https://transit.yahoo.co.jp/")

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_RW = notice(
    "12月7日〜25日はロープウェイが運休", "Ropeway closed 7–25 December",
    "千光寺山ロープウェイは年次点検で2026年12月7日（月）〜25日（金）運休です。山は歩いて上り下りできます（片道約30分）。山頂の展望台 PEAK は24時間開いています。12月12・13・19・20日（土日）だけ、長江口（長江通り）と千光寺公園を結ぶ臨時シャトルバスが出ます（大人250円・現金。長江口発9:00〜15:40、千光寺公園発9:20〜16:00、40分おき。国道2号の長江口バス停には停まりません）。",
    "The Mt. Senkoji Ropeway is closed for its annual inspection from Monday 7 to Friday 25 December 2026. You can walk up and down (about 30 minutes each way), and the PEAK deck at the top is open 24 hours. On 12, 13, 19 and 20 December only, a shuttle bus runs between Nagaeguchi (on Nagae-dori) and Senkoji Park: ¥250, cash only, every 40 minutes, 9:00–15:40 up and 9:20–16:00 down. It does not stop at the Nagaeguchi stop on Route 2.",
    U["rw_mente"], start="2026-11-30", to="2026-12-25")
N_TICKET = notice(
    "きっぷ：乗車券は広島まで1枚、特急券は分ける", "Tickets: one fare ticket to Hiroshima, separate express tickets",
    "新幹線と山陽本線は、普通乗車券では同じ線として扱われます（JR西日本）。京都（新大阪）→広島の乗車券1枚で、尾道で途中下車できます（後戻りしなければ）。特急券は途中下車できないので、京都（新大阪）→福山と、三原→広島（新幹線に乗るとき）に分けて買います。スマートEXは途中下車ができないので、区間ごとに予約してください。",
    "On ordinary fare tickets the Shinkansen and the Sanyo Line count as the same line (JR West), so one fare ticket from Kyoto or Shin-Osaka to Hiroshima lets you stop over at Onomichi, as long as you don’t double back. Express tickets don’t allow stopovers: buy Kyoto (or Shin-Osaka)–Fukuyama and, if you take the Shinkansen again, Mihara–Hiroshima. smartEX allows no stopovers, so book each section.",
    U["faq_parallel"])
N_RESERVED = notice(
    "のぞみに自由席がない日", "Days with no unreserved seats on the Nozomi",
    "2026年12月25日〜2027年1月5日、1月9〜11日、3月20〜22日は、のぞみが全席指定です。指定席を先に買ってください。",
    "From 25 December 2026 to 5 January 2027, on 9–11 January and 20–22 March 2027, every Nozomi seat is reserved. Buy a seat first.",
    U["reserved"], to="2027-03-22")
N_BAGS = notice(
    "荷物は尾道駅のロッカーへ", "Leave bags in the lockers at Onomichi Station",
    "尾道駅の中に、硬貨を使わないロッカーがあります。最初の1時間は無料、そのあと2時間ごとに小300円・中400円・大600円、24時間で最大900円・1,200円・1,500円。交通系ICカードかクレジットカードで払います（2026年2月の駅の案内表示）。硬貨で使うコインロッカーもあります（料金は要確認）。坂と石段の町なので、大きな荷物は持って歩かないでください。",
    "Onomichi Station has coin-free lockers: the first hour is free, then ¥300 / ¥400 / ¥600 (small / medium / large) per 2 hours, up to ¥900 / ¥1,200 / ¥1,500 for 24 hours, paid by IC card or credit card (station sign, February 2026). There are coin lockers too (prices not confirmed). The town is all slopes and steps, so don’t walk around with a big bag.",
    U["locker"])

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    start=dict(
        name=T("尾道駅に着いて、海沿いへ", "Arriving at Onomichi Station"), kind=T("駅・海沿い", "Station and waterfront"),
        blurb=T("駅を出ると、すぐ目の前が海。細い尾道水道（おのみちすいどう）の向こうに、向島（むかいしま）の造船所のクレーンが並びます。",
                "Step out of the station and the sea is right there: the narrow Onomichi Channel, with the shipyard cranes of Mukaishima on the other side."),
        lat=34.40482, lng=133.19311,
        body=T("・尾道（おのみち）は、山の斜面にお寺と家が重なる坂の町です。駅の南は海、北は線路のすぐ上から坂と石段が始まります。\n"
               "・広島からはJR山陽本線で1時間25分ほど（1,520円）。三原まで新幹線を使うと1時間ほど（2,510円）。どちらも交通系ICカードで乗れます。\n"
               "・駅の南の桟橋から、向島への小さな渡船が出ています（駅前渡船）。海の上から町を見られます。運賃と時刻は要確認なので、乗り場の案内を見てください。\n"
               "・しまなみ海道を自転車で四国の今治まで渡るのは、それだけで1日がかりです。このマップとは別の日に。\n"
               "・尾道駅から東へ、海沿いの道と本通り商店街が並んで続きます。このマップは東の浄土寺から始めて、町の真ん中の千光寺へ戻ってきます。",
               "• Onomichi is a hillside town where temples and houses climb the slope. South of the station is the sea; to the north, lanes and stone steps start right above the railway.\n"
               "• From Hiroshima the JR Sanyo Line takes about 1 h 25 min (¥1,520); with the Shinkansen as far as Mihara, about an hour (¥2,510). IC cards work on both.\n"
               "• Small ferries cross to Mukaishima from the pier just south of the station (Ekimae ferry). It gives you a view of the town from the water. Fares and times not confirmed; check at the pier.\n"
               "• Cycling the Shimanami Kaido across to Imabari in Shikoku takes a full day on its own. Keep it for another day.\n"
               "• The waterfront road and the Hondori arcade run east from the station side by side. This map starts at Jodo-ji in the east and works back to Senko-ji in the middle of town."),
        gmaps=[gm("JR尾道駅", "JR Onomichi Station", 34.40482, 133.19311, "JR尾道駅"),
               gm("駅前桟橋（向島への渡船）", "Ekimae pier (ferry to Mukaishima)", 34.40344, 133.19375, "駅前渡船 尾道")],
        links=[JR, link("info", "尾道観光協会「おのなび」", "Onomichi Tourist Association (Japanese)", U["ononavi"])],
        rows=[row("train", "広島→尾道 在来線1,520円・約1時間25分／三原まで新幹線 2,510円・約1時間", "Hiroshima → Onomichi: local trains ¥1,520, about 1 h 25 min; Shinkansen to Mihara ¥2,510, about 1 h")],
        tip=T("電車の時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤで確かめました（平日と土曜で同じ）。JRは2027年3月ごろにダイヤ改正があるはずです。写真は2022年10月と2026年2月。",
              "Train times from a route planner for Thursday 3 and Saturday 5 December 2026 (the same on both days). JR usually revises its timetable around March. Photos from October 2022 and February 2026.")),

    jodoji=dict(
        name=T("浄土寺（じょうどじ）", "Jodo-ji Temple"), kind=T("お寺・国宝の本堂と多宝塔（大人300円）", "Temple with a National Treasure hall and pagoda (¥300)"),
        blurb=T("海を見下ろす高台に、国宝の本堂と多宝塔。聖徳太子が開いたと伝わる、尾道の東のはずれのお寺です。",
                "On a rise above the sea stand a main hall and a two-storey pagoda that are both National Treasures. The temple, said to have been founded by Prince Shotoku, sits at the eastern edge of town."),
        lat=34.41196, lng=133.21078,
        body=T("・本堂と多宝塔は国宝。足利尊氏が戦勝を祈ったお寺としても知られています（浄土寺の公式サイト）。\n"
               "・拝観は9:00〜16:00（受付は15:45まで）、大人300円・中学生以下150円。2027年1月1日から大人500円・中学生以下250円になります。1月1〜4日は拝観休み。\n"
               "・尾道駅から海沿いを歩いて25〜30分。疲れていたら、駅からバスで約5分の「浄土寺下」で降りて石段を3分。\n"
               "・山門の前の石段から振り返ると、尾道水道と向島がすぐそこに見えます。朝のうちは人が少なく、静かです。",
               "• The main hall and the pagoda are National Treasures. Ashikaga Takauji is said to have prayed here for victory (temple website).\n"
               "• Open for visits 9:00–16:00 (last entry 15:45). ¥300 adults, ¥150 junior high and under; from 1 January 2027, ¥500 and ¥250. Closed to visitors 1–4 January.\n"
               "• 25–30 minutes’ walk along the waterfront from the station, or about 5 minutes by bus to Jodoji-shita, then 3 minutes up the steps.\n"
               "• Turn round on the steps below the gate and the channel and Mukaishima are right in front of you. Mornings are quiet."),
        gmaps=[gm("浄土寺", "Jodo-ji Temple", 34.41196, 133.21078, "浄土寺 尾道市東久保町"),
               gm("浄土寺下バス停", "Jodoji-shita bus stop", 34.41120, 133.21017, "浄土寺下 バス停 尾道")],
        links=[link("official", "浄土寺 公式サイト", "Jodo-ji official website (Japanese)", U["jodoji"])],
        rows=[row("hours", "拝観 9:00〜16:00（受付15:45まで）", "Visits 9:00–16:00 (last entry 15:45)"),
              row("fee", "大人300円・中学生以下150円", "¥300 adults, ¥150 junior high and under", until="2026-12-31"),
              row("fee", "大人500円・中学生以下250円（2027年1月1日から）", "¥500 adults, ¥250 junior high and under (from 1 January 2027)", start="2027-01-01"),
              row("closed", "1月1日〜4日（行事で休むこともある）", "1–4 January (also some event days)")],
        tip=T("時間と料金は浄土寺の公式サイトで確かめました。写真は Wikimedia Commons。",
              "Hours and fees from the temple’s website. Photos from Wikimedia Commons.")),

    saikokuji=dict(
        name=T("西國寺（さいこくじ）", "Saikoku-ji Temple"), kind=T("お寺（境内の参拝 8:00〜17:00）", "Temple (grounds 8:00–17:00)"),
        blurb=T("長い石段の途中の仁王門に、人の背丈より大きなわらじ。上まで登ると、朱色の三重塔と町が見えます。",
                "Halfway up a long flight of steps, giant straw sandals taller than a person hang on the Nio gate. At the top, a vermilion three-storey pagoda and the town below."),
        lat=34.41543, lng=133.20314,
        body=T("・天平年間に行基が開いたと伝わる、真言宗醍醐派の大本山です（西國寺の公式サイト）。\n"
               "・仁王門に掛かる大わらじは、足腰の健康を願って奉納されるもの。門をくぐって石段を上ると金堂、さらに上に三重塔。\n"
               "・境内の参拝は8:00〜17:00（ゆっくり回って50分ほど）。持佛堂（じぶつどう）の中の拝観は9:00〜16:30、500円。\n"
               "・浄土寺から歩いて15〜20分。上りの石段が続くので、水を持って。",
               "• Said to have been founded by the monk Gyoki in the 8th century; the head temple of the Daigo branch of Shingon Buddhism (temple website).\n"
               "• The giant sandals on the Nio gate are offered in prayer for strong legs. Through the gate the steps lead to the main hall, and above it the pagoda.\n"
               "• Grounds open 8:00–17:00 (about 50 minutes at an easy pace). The inside of the Jibutsu-do hall is open 9:00–16:30 for ¥500.\n"
               "• 15–20 minutes’ walk from Jodo-ji, mostly up steps. Bring water."),
        gmaps=[gm("西國寺 仁王門", "Saikoku-ji Nio gate", 34.41430, 133.20330, "西國寺 仁王門 尾道"),
               gm("西國寺 三重塔", "Saikoku-ji pagoda", 34.41620, 133.20250, "西國寺 三重塔")],
        links=[link("official", "西國寺 拝観案内", "Saikoku-ji visiting information (Japanese)", U["saikokuji"])],
        rows=[row("hours", "参拝 8:00〜17:00／持佛堂の拝観 9:00〜16:30", "Grounds 8:00–17:00; Jibutsu-do hall 9:00–16:30"),
              row("fee", "持佛堂の拝観 500円（境内の参拝の料金は公式に記載なし）", "Jibutsu-do hall ¥500 (no fee listed for the grounds)")],
        tip=T("時間と料金は西國寺の公式サイトで確かめました。写真は Wikimedia Commons（仁王門の写真は2006年のもので、わらじは掛け替えられています）。",
              "Hours and fees from the temple’s website. Photos from Wikimedia Commons (the gate photo is from 2006; the sandals have since been replaced).")),

    hondori=dict(
        name=T("尾道本通り商店街", "Onomichi Hondori arcade"), kind=T("商店街", "Shopping arcade"),
        blurb=T("駅から東へ長く続くアーケード。古い建物を生かした店やカフェが並び、ところどころで路地が山側へ分かれていきます。",
                "A long covered street running east from the station, with shops and cafés in old buildings and lanes branching off up the hill."),
        lat=34.40760, lng=133.19900,
        body=T("・海沿いの道と線路の間を、東西にまっすぐ続く商店街です。古い建物を生かした店や喫茶店が並びます。\n"
               "・店の時間は店ごとに違います。多くは昼前に開いて、夕方には閉まります。\n"
               "・山側へ分かれる路地をのぞくと、すぐ石段と坂。どこを上っても、千光寺の方へつながっています。\n"
               "・ロープウェイの山麓駅は、本通りの途中（長江口）から山側へすぐです。",
               "• The arcade runs straight east–west between the waterfront road and the railway, with shops and coffee houses in old buildings.\n"
               "• Each shop keeps its own hours; most open late morning and close in the early evening.\n"
               "• Look up any side lane and you see steps and slopes; they all lead up towards Senko-ji.\n"
               "• The ropeway base station is just uphill from Nagaeguchi, halfway along the arcade."),
        gmaps=[gm("尾道本通り商店街（駅側の入口）", "Hondori arcade (station end)", 34.40620, 133.19560, "尾道本通り商店街")],
        links=[link("info", "尾道観光協会「おのなび」", "Onomichi Tourist Association (Japanese)", U["ononavi"])],
        rows=[row("hours", "店ごとに違う", "Varies by shop")],
        tip=T("写真は2022年10月・2024年11月・2026年2月。", "Photos from October 2022, November 2024 and February 2026.")),

    ramen=dict(
        name=T("尾道ラーメン（お昼）", "Onomichi ramen (lunch)"), kind=T("ラーメン（時間・休みは要確認）", "Ramen (hours not confirmed)"),
        blurb=T("しょうゆ味のスープに、豚の背脂のつぶ。あっさりしているのにコクがある、尾道のラーメンです。",
                "A soy-sauce broth dotted with little bits of pork back fat: light but rich, Onomichi’s own ramen."),
        lat=34.40589, lng=133.19594,
        body=T("おすすめの3軒：\n"
               "・しょうや飯店：本通り商店街の駅に近いほう。\n"
               "・くいしん坊 千両：本通り商店街の中。\n"
               "・朱鳶（あかとび）本店：駅の西側。ネギがたっぷりのった一杯。\n\n"
               "・3軒とも、営業時間と休みは公式の案内が見つからず要確認です。行く前にGoogleマップで確かめてください。\n"
               "・人気の店は昼どきに並ぶことがあります。少し時間をずらすと入りやすくなります。",
               "Three to try:\n"
               "• Shoya Hanten: in the Hondori arcade, near the station end.\n"
               "• Kuishinbo Senryo: in the Hondori arcade.\n"
               "• Akatobi (main shop): west of the station, a bowl piled with green onion.\n\n"
               "• No official hours or closing days could be found for any of the three. Check Google Maps before you go.\n"
               "• Popular shops can have a queue at lunchtime; going a little earlier or later helps."),
        gmaps=[gm("しょうや飯店", "Shoya Hanten", 34.40589, 133.19594, "尾道ラーメン しょうや飯店"),
               gm("くいしん坊 千両", "Kuishinbo Senryo", 34.40589, 133.19594, "尾道ラーメン くいしん坊 千両"),
               gm("朱鳶 本店", "Akatobi main shop", 34.40482, 133.19311, "朱鳶 本店 尾道")],
        links=[],
        rows=[row("hours", "要確認（Googleマップで確かめて）", "Not confirmed (check Google Maps)")],
        verified=False,
        tip=T("店の名前は広島のページと同じ3軒です。写真は2022年10月と2026年2月。",
              "The same three shops as on the Hiroshima page. Photos from October 2022 and February 2026.")),

    saka=dict(
        name=T("天寧寺（てんねいじ）と坂の路地、猫の細道", "Tennei-ji, the hill lanes and Cat Alley"), kind=T("坂・路地・お寺", "Lanes, steps and a temple"),
        blurb=T("三重塔の屋根ごしに、町と海。石垣のあいだの細い坂を上ると、頭の上をロープウェイがゆっくり通っていきます。",
                "The town and the sea beyond the roof of a pagoda. Climb the narrow lanes between stone walls while the ropeway glides overhead."),
        lat=34.40957, lng=133.20079,
        body=T("・ロープウェイの山麓駅の横、艮神社（うしとらじんじゃ）のあたりから坂を上ります。\n"
               "・天寧寺の三重塔の上の坂からは、塔の屋根ごしに尾道の町と尾道水道が見えます。尾道でいちばんよく知られた景色のひとつです。\n"
               "・猫の細道は、千光寺の本堂の下から石段を5分ほど下りたあたりの、細い路地です（千光寺の案内）。石に描かれた猫や小さな店があります。\n"
               "・人が住んでいる路地です。玄関先や庭はのぞかず、静かに歩いてください。\n"
               "・天寧寺から千光寺までは、ずっと上りの石段です。ゆっくり上がって30分ほど。",
               "• Start up from beside the ropeway base station, around Ushitora Shrine.\n"
               "• From the lane above Tennei-ji’s pagoda you look over its roof to the town and the channel: one of Onomichi’s best-known views.\n"
               "• Cat Alley (Neko no Hosomichi) is the narrow lane about five minutes down the steps from below Senko-ji’s main hall (temple guide), with cats painted on stones and a few small shops.\n"
               "• People live in these lanes. Don’t peer into doorways or gardens, and keep your voice down.\n"
               "• From Tennei-ji to Senko-ji it’s steps all the way up: about 30 minutes at an easy pace."),
        gmaps=[gm("天寧寺 三重塔", "Tennei-ji pagoda", 34.40957, 133.20079, "天寧寺 三重塔 尾道"),
               gm("猫の細道", "Neko no Hosomichi (Cat Alley)", 34.41081, 133.20069, "猫の細道 尾道"),
               gm("艮神社", "Ushitora Shrine", 34.41072, 133.20057, "艮神社 尾道")],
        links=[link("info", "千光寺 よくあるご質問（猫の細道への行き方）", "Senko-ji FAQ (Japanese)", U["senkoji_faq"])],
        rows=[row("hours", "いつでも（路地は住宅地）", "Any time (residential lanes)"), row("fee", "無料", "Free")],
        tip=T("猫の細道の場所と歩く時間は千光寺の公式サイトの案内で確かめました。写真は2022年10月と2026年2月。",
              "Cat Alley’s location and walking times from Senko-ji’s website. Photos from October 2022 and February 2026.")),

    senkoji=dict(
        name=T("千光寺（せんこうじ）", "Senko-ji Temple"), kind=T("お寺（9:00〜17:00）", "Temple (9:00–17:00)"),
        blurb=T("大きな岩の上に、朱色の本堂。舞台に立つと、尾道水道としまなみの島々が足もとに広がります。",
                "A vermilion hall built on great boulders. From its terrace the channel and the Shimanami islands spread out below you."),
        lat=34.41036, lng=133.19868,
        body=T("・岩の上にせり出した本堂（赤堂）と、鐘楼。境内のあちこちに大きな岩があります。\n"
               "・鼓岩（つづみいわ。通称ポンポン岩）は、石でたたくとポンポンと音がする岩。2026年に日本音響学会の「音響遺産」に選ばれました（千光寺の公式サイト）。\n"
               "・拝観は9:00〜17:00。境内にトイレはないので、山頂か千光寺公園の駐車場で。\n"
               "・山頂（ロープウェイ山頂駅・展望台）へは、文学のこみちを上って15分ほど。下りは10分ほど。千光寺から麓までは石段で10分ほどです（千光寺の案内）。",
               "• The main hall (the “red hall”) juts out over the rocks, with a bell tower beside it; there are huge boulders all over the grounds.\n"
               "• Tsuzumi-iwa, the “pon-pon rock”, rings like a drum when tapped with a stone. In 2026 the Acoustical Society of Japan named it an “acoustic heritage” site (temple website).\n"
               "• Open 9:00–17:00. There are no toilets in the temple: use those at the summit or the Senkoji Park car park.\n"
               "• To the summit (ropeway top station and the deck), about 15 minutes up the Literature Path; about 10 minutes down. From the temple to the foot of the hill is about 10 minutes by the steps (temple guide)."),
        gmaps=[gm("千光寺", "Senko-ji Temple", 34.41036, 133.19868, "大宝山 千光寺 尾道")],
        links=[link("official", "千光寺 公式サイト", "Senko-ji official website (Japanese)", U["senkoji"]),
               link("info", "千光寺 よくあるご質問", "Senko-ji FAQ (Japanese)", U["senkoji_faq"])],
        rows=[row("hours", "9:00〜17:00", "9:00–17:00")],
        tip=T("時間と歩く時間は千光寺の公式サイトで確かめました。写真は2022年10月と2024年11月。",
              "Hours and walking times from the temple’s website. Photos from October 2022 and November 2024.")),

    peak=dict(
        name=T("千光寺公園の頂上展望台 PEAK と夕暮れ", "The PEAK deck at the top of Senkoji Park, at dusk"), kind=T("展望台（24時間・無料）・ロープウェイ", "Lookout (24 hours, free) and ropeway"),
        blurb=T("山の上の展望台から、尾道の町と尾道水道、その先のしまなみの島々。夕方は島の向こうに日が沈んでいきます。",
                "From the deck on top of the hill: the town, the channel and the Shimanami islands beyond. Late in the day the sun sets behind the islands."),
        lat=34.41075, lng=133.19760,
        body=T("・頂上展望台「PEAK」は、ロープウェイ山頂駅のすぐ横。24時間開いていて無料です。\n"
               "・日の入りは、12月はじめが17:00ごろ、6月はじめが19:17ごろ（広島の時刻、国立天文台。尾道は数分早い）。日が沈んだあとの20〜30分、町に明かりがつきはじめる時間もおすすめです。\n"
               "・千光寺山ロープウェイは、山頂駅と山麓駅を3分で結びます。9:00〜17:15に15分おき。大人片道500円・往復700円。JR-WEST RAIL PASS などを買う前に見せると片道450円・往復630円。\n"
               "・冬は夕日を見てから最後のロープウェイ（17:15ごろ）で下りられます。夏は夕日がロープウェイの時間のあとなので、下りは歩き（文学のこみちで千光寺まで10分、そこから石段で10分）。暗くなると足もとが見えにくいので、スマホのライトを。\n"
               "・ロープウェイは毎年12月に点検で運休します。2026年は12月7日〜25日。",
               "• The PEAK deck stands right beside the ropeway top station. It is free and open 24 hours.\n"
               "• Sunset is around 17:00 in early December and 19:17 in early June (Hiroshima times, National Astronomical Observatory; Onomichi is a few minutes earlier). The 20–30 minutes after sunset, as the town lights come on, are worth staying for.\n"
               "• The Mt. Senkoji Ropeway links the top and base stations in 3 minutes, every 15 minutes 9:00–17:15. ¥500 one way, ¥700 return; show a JR-WEST RAIL PASS or similar before buying and it is ¥450 / ¥630.\n"
               "• In winter you can watch the sunset and ride the last car down (around 17:15). In summer sunset comes after the ropeway stops, so walk down: 10 minutes by the Literature Path to Senko-ji, then 10 minutes down the steps. Use your phone light once it gets dark.\n"
               "• The ropeway closes for inspection every December; in 2026, from 7 to 25 December."),
        gmaps=[gm("千光寺公園 頂上展望台 PEAK", "Senkoji Park summit deck PEAK", 34.41075, 133.19760, "千光寺公園 頂上展望台 PEAK"),
               gm("千光寺山ロープウェイ 山麓駅", "Mt. Senkoji Ropeway base station", 34.40925, 133.20125, "千光寺山ロープウェイ 山麓駅")],
        links=[ROPEWAY, link("info", "千光寺山ロープウェイ 運賃", "Ropeway fares", U["rw_fare"], U["rw_en"])],
        rows=[row("hours", "展望台 24時間／ロープウェイ 9:00〜17:15（15分おき）", "Deck 24 hours; ropeway 9:00–17:15 (every 15 min)"),
              row("fee", "ロープウェイ 大人片道500円・往復700円", "Ropeway ¥500 one way, ¥700 return")],
        tip=T("ロープウェイの時間・運賃・運休は千光寺山ロープウェイの公式サイト、日の入りは国立天文台で確かめました。写真は2022年10月・2024年11月・2026年2月の夕方。",
              "Ropeway hours, fares and closures from its official website; sunset from the National Astronomical Observatory. Photos from evenings in October 2022, November 2024 and February 2026.")),

    poppoya=dict(
        name=T("ぽっぽ家（お好み焼き）", "Poppoya (okonomiyaki)"), kind=T("お好み焼き（時間・休みは要確認）", "Okonomiyaki (hours not confirmed)"),
        blurb=T("海沿いの道の、お好み焼きの店。尾道のお好み焼きは、砂ずり（砂肝）やイカ天が入るのが特徴です。",
                "An okonomiyaki shop on the waterfront road. Onomichi-style okonomiyaki adds chicken gizzard and squid-tempura bits."),
        lat=34.40781, lng=133.20221,
        body=T("・ロープウェイの山麓駅から海の方へ下りて、すぐの海沿いの道にあります。\n"
               "・鉄板で焼きたてを食べる店です。おすすめです。\n"
               "・営業時間と休みは公式の案内が見つからず要確認です。行く前にGoogleマップで確かめてください。開いていなければ、駅のまわりで尾道ラーメンを。\n"
               "・ここから尾道駅までは、海沿いを歩いて15分ほど。",
               "• On the waterfront road just below the ropeway base station.\n"
               "• Eat it straight off the griddle. Recommended.\n"
               "• No official hours or closing days could be found; check Google Maps before you go. If it’s closed, have Onomichi ramen near the station instead.\n"
               "• About 15 minutes’ walk along the waterfront to the station."),
        gmaps=[gm("尾道 お好み焼き ぽっぽ家", "Poppoya okonomiyaki", 34.40781, 133.20221, "尾道 お好み焼き ぽっぽ家")],
        links=[],
        rows=[row("hours", "要確認（Googleマップで確かめて）", "Not confirmed (check Google Maps)")],
        verified=False,
        tip=T("店の名前は広島のページと同じです。写真は2026年2月。", "The same shop as on the Hiroshima page. Photos from February 2026.")),

    kaeri=dict(
        name=T("尾道駅から広島へ", "Onomichi Station, back to Hiroshima"), kind=T("駅", "Station"),
        blurb=T("夜の坂の町をあとに、駅へ。広島へは新幹線を使うと1時間ほど、在来線だけなら1時間半ほどです。",
                "Leave the hillside town lit up behind you. Back to Hiroshima in about an hour with the Shinkansen, or 1½ hours on local trains."),
        lat=34.40470, lng=133.19330,
        body=T("・新幹線を使う（三原で乗り換え、2,510円）：尾道18:09→広島19:07、19:02→20:07、20:01→20:46、20:16→21:07、21:05→22:06。\n"
               "・在来線だけ（1,520円）：尾道20:01→広島21:36、21:05→22:37。最終は21:59→23:37。\n"
               "・平日も土曜も同じ時刻です（2026年12月のダイヤ）。",
               "• With the Shinkansen (change at Mihara, ¥2,510): Onomichi 18:09 → Hiroshima 19:07, 19:02 → 20:07, 20:01 → 20:46, 20:16 → 21:07, 21:05 → 22:06.\n"
               "• Local trains only (¥1,520): 20:01 → 21:36, 21:05 → 22:37. The last is 21:59 → 23:37.\n"
               "• The same on weekdays and Saturdays (December 2026 timetable)."),
        gmaps=[gm("JR尾道駅", "JR Onomichi Station", 34.40482, 133.19311, "JR尾道駅")],
        links=[JR, link("info", "JR西日本 運行情報（山陽線）", "JR West service status (Japanese)", U["jr_info"])],
        rows=[row("train", "尾道→広島 新幹線で2,510円・在来線で1,520円。最終21:59", "Onomichi → Hiroshima ¥2,510 with the Shinkansen, ¥1,520 by local train. Last 21:59")],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤで確かめました。写真は2026年2月の夜の天寧寺の三重塔。",
              "Times from a route planner for 3 and 5 December 2026. Photo: Tennei-ji’s pagoda at night, February 2026.")),
)
S["peak"]["notices"] = [N_RW]
S["saka"]["notices"] = [N_RW]

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
ORDER = ["start", "jodoji", "saikokuji", "hondori", "ramen", "saka", "senkoji", "peak", "poppoya", "kaeri"]

LATE = dict(
    file="onomichi.json", course="late",
    default=["jodoji", "saikokuji", "hondori", "ramen", "saka", "senkoji", "peak", "poppoya"],
    spots=dict(
        start=dict(
            name=T("広島駅から尾道へ", "Hiroshima → Onomichi"),
            pre=T("広島駅8:49発の普通（糸崎行き）に乗ります（土日祝は8:48発）。糸崎で向かいの電車に乗り換えて（2分）、尾道10:15着。1,520円。\n"
                  "早く着きたいなら、広島8:40の新幹線こだまで三原へ（9:04着）、9:15の普通で尾道9:39着（2,510円）。",
                  "Take the 8:49 local for Itozaki from Hiroshima (8:48 at weekends and holidays). At Itozaki change across the platform (2 minutes) and reach Onomichi at 10:15. ¥1,520.\n"
                  "To arrive earlier, take the 8:40 Kodama Shinkansen to Mihara (9:04) and the 9:15 local, reaching Onomichi at 9:39 (¥2,510)."),
            time=(DEP, "広島8:49（土日祝8:48）→尾道10:15", "Hiroshima 8:49 (weekends 8:48) → Onomichi 10:15")),
        jodoji=dict(
            pre=T("駅から海沿いの道を東へ歩いて25〜30分。朝の尾道水道を見ながら。", "Walk 25–30 minutes east along the waterfront, watching the morning channel."),
            time=(VIS, "10:45〜11:25", "10:45–11:25")),
        saikokuji=dict(
            pre=T("浄土寺から歩いて15〜20分。", "15–20 minutes’ walk from Jodo-ji."),
            time=(VIS, "11:45〜12:25", "11:45–12:25")),
        hondori=dict(
            pre=T("西國寺から坂を下りて、本通り商店街を駅の方へ。店を見ながら30分ほど。", "Walk down from Saikoku-ji and stroll the arcade towards the station, about 30 minutes."),
            time=(VIS, "12:35〜13:05", "12:35–13:05")),
        ramen=dict(
            pre=T("昼どきのいちばん混む時間を少し過ぎてから。", "Just after the busiest part of lunchtime."),
            time=(VIS, "13:05〜13:50", "13:05–13:50")),
        saka=dict(
            pre=T("本通りを東へ戻って、長江口から山側へ。ゆっくり坂と路地を上ります。", "Walk back east along the arcade and turn uphill at Nagaeguchi. Take the lanes slowly."),
            time=(VIS, "14:05〜15:05", "14:05–15:05")),
        senkoji=dict(
            pre=T("拝観は17:00まで。15時台のうちに。", "Open until 17:00; arrive by mid-afternoon."),
            time=(VIS, "15:05〜15:45", "15:05–15:45")),
        peak=dict(
            pre=T("文学のこみちを上って、山頂へ。12月は17:00ごろ日が沈みます。夕日を見たら、最後のロープウェイ（17:15ごろ）で下りるか、歩いて下ります。\n"
                  "夏は日の入りが19時すぎなので、それまで公園や町で過ごして、19時ごろに上がり直すか、夕日をあきらめて先に晩ごはんに。",
                  "Climb the Literature Path to the top. In December the sun sets around 17:00; then take the last ropeway car down (about 17:15) or walk.\n"
                  "In summer sunset is after 19:00: spend the time in the park or town and come back up around 19:00, or skip the sunset and eat first."),
            time=(VIS, "16:00〜17:15（12月）", "16:00–17:15 (December)")),
        poppoya=dict(
            pre=T("ロープウェイの山麓駅から海の方へ下りてすぐ。", "Just down towards the sea from the ropeway base station."),
            time=(VIS, "17:30〜18:40", "17:30–18:40")),
        kaeri=dict(
            pre=T("ぽっぽ家から駅まで海沿いを歩いて15分。尾道19:02発で、三原から新幹線こだま、広島20:07着（2,510円）。ゆっくりするなら20:01発（広島20:46着）か、在来線だけで20:01発（広島21:36着、1,520円）。",
                  "Fifteen minutes’ walk along the waterfront to the station. The 19:02 from Onomichi connects with the Kodama at Mihara, reaching Hiroshima at 20:07 (¥2,510). Staying longer: the 20:01 (Hiroshima 20:46), or local trains only, 20:01 → 21:36 (¥1,520)."),
            time=(DEP, "尾道19:02 → 広島20:07", "Onomichi 19:02 → Hiroshima 20:07")),
    ),
)

STOP = dict(
    file="onomichi-stop.json", course="stop",
    default=["jodoji", "saikokuji", "hondori", "ramen", "saka", "senkoji", "peak"],
    spots=dict(
        start=dict(
            name=T("京都・大阪から、広島へ行く途中に尾道で降りる", "Stopping at Onomichi on the way from Kyoto or Osaka to Hiroshima"),
            pre=T("京都8:47（新大阪9:02）ののぞみ5号で福山へ（10:03着）。10:17の普通に乗りかえて、尾道10:36着。駅のロッカーに荷物を入れて、身軽に歩きます。夕暮れを見たら、18:09の電車で三原から新幹線、広島19:07着。\n\n"
                  "時間が短い日（3〜4時間）は、浄土寺と西國寺を外して、ロープウェイで山頂へ上がり、文学のこみち→千光寺→猫の細道→本通り→ラーメンと、上から下りてくる順に。\n\n"
                  "きっぷ（IC・自由席の金額。乗換案内）：\n"
                  "・京都→尾道：乗車券5,170円＋特急券3,400円。新大阪から：4,510円＋3,400円。\n"
                  "・尾道→広島：1,520円（三原から新幹線に乗るなら特急券990円を足す）。\n"
                  "・通しの乗車券：京都→広島6,600円、新大阪→広島5,720円。これ1枚で尾道で途中下車できます。特急券は分けて買います。\n\n"
                  "逆向き（広島→京都・大阪）なら、広島8:49発で尾道10:15着。同じ順に回って、尾道18:10発の普通で福山へ、のぞみ54号で新大阪19:45・京都19:58着。もう少しいるなら18:46発で京都20:46着。",
                  "Take the 8:47 Nozomi 5 from Kyoto (9:02 from Shin-Osaka) to Fukuyama (10:03), then the 10:17 local to Onomichi, arriving 10:36. Put your bags in a station locker and walk light. After the sunset, the 18:09 train connects with the Shinkansen at Mihara, reaching Hiroshima at 19:07.\n\n"
                  "Short on time (3–4 hours)? Skip Jodo-ji and Saikoku-ji, ride the ropeway up and work your way down: the Literature Path, Senko-ji, Cat Alley, the arcade and ramen.\n\n"
                  "Tickets (IC, unreserved; route planner):\n"
                  "• Kyoto → Onomichi: fare ¥5,170 + express ¥3,400. From Shin-Osaka: ¥4,510 + ¥3,400.\n"
                  "• Onomichi → Hiroshima: ¥1,520 (add a ¥990 express ticket for the Shinkansen from Mihara).\n"
                  "• Through fare ticket: Kyoto–Hiroshima ¥6,600, Shin-Osaka–Hiroshima ¥5,720. It allows a stopover at Onomichi; buy the express tickets separately.\n\n"
                  "Going the other way (Hiroshima to Kyoto or Osaka): leave Hiroshima at 8:49 and reach Onomichi at 10:15. Do the same round, then take the 18:10 local to Fukuyama and the Nozomi 54 to Shin-Osaka (19:45) and Kyoto (19:58). To stay longer, the 18:46 reaches Kyoto at 20:46."),
            caution=T("荷物は尾道駅のロッカーへ。スマートEXの通しでは途中下車できない", "Leave bags in a station locker. No stopovers on a through smartEX booking"),
            notices=[N_BAGS, N_TICKET, N_RESERVED],
            links=[JR, link("info", "途中下車（JR西日本）", "Stopovers (JR West, Japanese)", U["faq_stop"]),
                   link("info", "新幹線と並行する在来線（JR西日本）", "Parallel lines (JR West, Japanese)", U["faq_parallel"])],
            rows=[row("train", "京都8:47（新大阪9:02）→福山10:03・10:17→尾道10:36（平日・土曜とも）", "Kyoto 8:47 (Shin-Osaka 9:02) → Fukuyama 10:03, 10:17 → Onomichi 10:36 (weekdays and Saturdays)"),
                  row("fee", "通しの乗車券：京都→広島6,600円、新大阪→広島5,720円（尾道で途中下車できる）", "Through fare ticket: Kyoto–Hiroshima ¥6,600, Shin-Osaka–Hiroshima ¥5,720 (stopover at Onomichi allowed)")],
            time=(DEP, "京都8:47（新大阪9:02）→尾道10:36", "Kyoto 8:47 (Shin-Osaka 9:02) → Onomichi 10:36")),
        jodoji=dict(
            pre=T("荷物を預けたら、海沿いの道を東へ歩いて25〜30分。", "After leaving your bags, walk 25–30 minutes east along the waterfront."),
            time=(VIS, "11:10〜11:50", "11:10–11:50")),
        saikokuji=dict(
            pre=T("浄土寺から歩いて15〜20分。", "15–20 minutes’ walk from Jodo-ji."),
            time=(VIS, "12:10〜12:45", "12:10–12:45")),
        hondori=dict(
            pre=T("坂を下りて、本通り商店街を駅の方へ。", "Down the hill and along the arcade towards the station."),
            time=(VIS, "12:55〜13:20", "12:55–13:20")),
        ramen=dict(
            pre=T("お昼は尾道ラーメン。", "Onomichi ramen for lunch."),
            time=(VIS, "13:20〜14:05", "13:20–14:05")),
        saka=dict(
            pre=T("本通りを東へ戻って、長江口から山側へ。", "Back east along the arcade and uphill at Nagaeguchi."),
            time=(VIS, "14:20〜15:15", "14:20–15:15")),
        senkoji=dict(
            pre=T("拝観は17:00まで。", "Open until 17:00."),
            time=(VIS, "15:15〜15:50", "15:15–15:50")),
        peak=dict(
            pre=T("12月は17:00ごろ日が沈みます。夕日を見たら17:15ごろの最後のロープウェイで下りて、山麓駅から駅まで歩いて15分。ロッカーから荷物を出して、18:09の電車へ。\n"
                  "夏は夕日を待たずに、夕方の早いうちに下りて駅へ（次の電車は乗換案内で確かめて）。",
                  "In December the sun sets around 17:00. After it, take the last ropeway car down (about 17:15) and walk 15 minutes to the station, collect your bags and catch the 18:09.\n"
                  "In summer don’t wait for the sunset: come down in the late afternoon and check the next train on a route planner."),
            time=(VIS, "16:00〜17:15（12月）", "16:00–17:15 (December)")),
        poppoya=dict(
            pre=T("晩ごはんも尾道で食べるなら。19:02の電車で広島20:07着。", "If you eat in Onomichi too: the 19:02 train reaches Hiroshima at 20:07."),
            time=(VIS, "17:30〜18:40（選んだとき）", "17:30–18:40 (if chosen)")),
        kaeri=dict(
            name=T("尾道駅から広島へ（荷物を出して）", "Onomichi Station, on to Hiroshima (collect your bags)"),
            pre=T("ロッカーから荷物を出して、尾道18:09発。糸崎・三原で乗り換えて、新幹線こだまで広島19:07着。乗車券は通しのまま、三原→広島の特急券（990円）を足します。",
                  "Collect your bags and take the 18:09 from Onomichi, changing at Mihara for the Kodama Shinkansen to Hiroshima (19:07). Your through fare ticket still covers it; add a Mihara–Hiroshima express ticket (¥990)."),
            notices=[N_BAGS],
            time=(DEP, "尾道18:09 → 広島19:07", "Onomichi 18:09 → Hiroshima 19:07")),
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
    if b.get("verified") is False:
        out["info"]["verified"] = False
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


for C in (LATE, STOP):
    N = {k: i for i, k in enumerate(ORDER, 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in ORDER if k not in ("start", "kaeri")]
    auto = {str(N["start"]): {"always": True}, str(N["kaeri"]): {"always": True}}
    default = ns(*C["default"])
    sections = [
        {"first": 1, "last": 1, "area": T("尾道駅", "Onomichi Station"),
         "title": T("広島から電車で" if C is LATE else "京都・大阪から、広島へ行く途中に", "By train from Hiroshima" if C is LATE else "On the way from Kyoto or Osaka to Hiroshima")},
        {"first": N["jodoji"], "last": N["saikokuji"], "area": T("尾道の東", "East Onomichi"), "title": T("海を見下ろす2つのお寺", "Two temples above the sea")},
        {"first": N["hondori"], "last": N["ramen"], "area": T("本通り", "Hondori"), "title": T("商店街と尾道ラーメン", "The arcade and Onomichi ramen")},
        {"first": N["saka"], "last": N["peak"], "area": T("千光寺山", "Mt. Senkoji"), "title": T("坂と路地を上って、山の上で夕暮れ", "Up the lanes to the hilltop for dusk")},
        {"first": N["poppoya"], "last": N["kaeri"], "area": T("夜の尾道", "Onomichi at night"),
         "title": T("お好み焼きと、帰りの電車" if C is LATE else "晩ごはん（選んだとき）と、広島へ", "Okonomiyaki and the train back" if C is LATE else "Dinner (if chosen) and on to Hiroshima")},
    ]
    if C is LATE:
        note = "「広島から日帰り」。広島8:49（土日祝8:48）→尾道10:15→浄土寺10:45→西國寺→本通り→尾道ラーメン13:05→天寧寺と坂の路地→千光寺15:05→PEAKの夕暮れ→ロープウェイ17:15ごろ→ぽっぽ家→尾道19:02→広島20:07。"
    else:
        note = "「移動の途中に立ち寄る」。京都8:47（新大阪9:02）→福山→尾道10:36→ロッカー→浄土寺→西國寺→本通り→ラーメン→坂の路地→千光寺→PEAKの夕暮れ→尾道18:09→広島19:07。逆向きの時刻も1番に。"
    hints = [
        h("peak", {"any": ns("peak"), "none": ns("saka", "senkoji")},
          "坂を上らないなら、山麓駅からロープウェイで山頂へ（3分、片道500円）。12月7〜25日は運休なので、歩いて上ります（約30分）。",
          "Not climbing the lanes? Take the ropeway from the base station (3 minutes, ¥500 one way). From 7 to 25 December it is closed, so walk up (about 30 minutes)."),
        h("jodoji", {"any": ns("jodoji"), "none": ns("saikokuji")},
          "浄土寺だけなら、帰りは海沿いを駅の方へ戻りながら本通りへ（20分ほど）。",
          "Just Jodo-ji? Walk back west along the waterfront to the arcade (about 20 minutes)."),
        h("ramen", {"any": ns("ramen", "poppoya")},
          "お店の営業時間は公式の案内が見つかりませんでした。行く前にGoogleマップで確かめてください。",
          "No official opening hours could be found for the restaurants. Check Google Maps before you go."),
    ]
    if C is LATE:
        hints.append(h("kaeri", {"none": ns("poppoya")},
                       "晩ごはんを広島で食べるなら、夕日のあと尾道18:09発で広島19:07着（新幹線、2,510円）。",
                       "Eating in Hiroshima instead? After the sunset take the 18:09 from Onomichi, reaching Hiroshima at 19:07 (Shinkansen, ¥2,510)."))
    else:
        hints.append(h("kaeri", {"any": ns("poppoya")},
                       "尾道で晩ごはんを食べる日は、尾道19:02発で広島20:07着（新幹線）。遅くても21:05発で広島22:06着。",
                       "If you eat in Onomichi, the 19:02 reaches Hiroshima at 20:07 (Shinkansen); at the latest, the 21:05 arrives at 22:06."))
    data = {
        "id": "onomichi", "course": C["course"],
        "_note": "尾道の1日（onomichi/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（2022-10〜2026-02。広島のページの写真と写真アプリ）と、浄土寺・西國寺は Wikimedia Commons（一覧は scripts/onomichi_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_onomichi_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 2, "last": N["poppoya"]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。1番（尾道駅）と10番（帰り）は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": "../images/onomichi/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(ORDER, 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
