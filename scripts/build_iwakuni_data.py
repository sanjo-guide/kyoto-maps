#!/usr/bin/env python3
"""岩国・錦帯橋の1日（広島から）のデータを書き出す。コースは1つ（data/routes/iwakuni.json）。

使い方: python3 scripts/build_iwakuni_data.py   （そのあと python3 scripts/sync_iwakuni.py）
- 起点は広島駅〜八丁堀のあたりのホテル（各地の1日ルートの指示 2026-11-29）。9時ごろに出る
- 流れ：広島9:08（土日祝9:00）→岩国→バスで錦帯橋→河原から橋を見上げる→11:00にたもとでお昼（岩国寿司）→橋を渡って吉香公園・吉川史料館→
  ロープウエーで岩国城→シロヘビの館→橋を戻って、たもとの日帰り温泉→夕暮れと夜の錦帯橋→晩ごはん→19:11のバス→岩国19:46→広島20:37
  夕方は「夜の錦帯橋」のかわりに「宮島口で降りて夕暮れの大鳥居」も選べる（どちらか一方）。最初から「選んで回る」で開く
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → 時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる（build_miyajima_data.py と同じ形）
- 電車の時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ。JR西日本のダイヤ改正（2027年3月ごろ）のあとは確かめ直す
- いわくにバスの時刻は、いわくにバスの公式サイトにある GTFS-JP データ（https://gtfs-st.busit.jp/api/IwakuniBus 、2026-11-30 に取得）。
  市内のバスは平日・土日とも同じ時刻になっている。乗換案内の いわくにバスは「最新情報は準備中」と出ていて、数分ずれていた（10:05 発など）
- 写真：オーナーは岩国に行っていない（写真アプリには電車の中の写真だけ）。岩国の写真は全部 Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/iwakuni_web_photos.json）。
  宮島の夕暮れ（miyajima-1〜4.jpg）だけ、オーナーの写真（images/miyajima/yuugure-3・4・6、guchi-2 の写し。2023-08-21 と 2024-12）
- 体験の話（行った・食べた）は書かず、おすすめとして中立に書く（2026-11-30 オーナーの決まり）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/iwakuni"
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


WEB = json.load(open(f"{R}/scripts/iwakuni_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    eki=W("eki"),
    kintaikyo=W("kintaikyo"),
    lunch=W("lunch"),
    kikko=W("kikko"),
    castle=W("castle"),
    shirohebi=W("shirohebi"),
    yoru=W("yoru"),
    miyajima=own("miyajima", 4),
    kaeri=W("kaeri"),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
U = dict(
    kintai="https://kintaikyo.iwakuni-city.net/summary.html", kintai_en="https://kintaikyo.iwakuni-city.net/en/",
    kintai_kankou="https://kankou.iwakuni-city.net/kintaikyo.html",
    jyo="https://kankou.iwakuni-city.net/iwakunijyo.html", ropeway="https://kankou.iwakuni-city.net/ropeway.html",
    rw_closed="https://kankou.iwakuni-city.net/%e5%b2%a9%e5%9b%bd%e5%9f%8e%e3%83%ad%e3%83%bc%e3%83%97%e3%82%a6%e3%82%a8%e3%83%bc%e9%81%8b%e4%bc%91%e6%97%a5%e5%8f%8a%e3%81%b3%e5%b2%a9%e5%9b%bd%e5%9f%8e%e4%bc%91%e9%a4%a8%e6%97%a5%e3%81%ab%e3%81%a4.html",
    fee_rev="https://kankou.iwakuni-city.net/%e8%a6%b3%e5%85%89%e6%96%bd%e8%a8%ad%e5%88%a9%e7%94%a8%e6%96%99%e3%81%ae%e6%94%b9%e5%ae%9a.html",
    lightup_news="https://kankou.iwakuni-city.net/%e9%8c%a6%e5%b8%af%e6%a9%8b%e3%83%95%e3%83%ab%e3%82%ab%e3%83%a9%e3%83%bc%e3%83%a9%e3%82%a4%e3%83%88%e3%82%a2%e3%83%83%e3%83%97%e3%81%ae%e5%86%8d%e9%96%8b%e3%81%ab%e3%81%a4%e3%81%84%e3%81%a6.html",
    lightup="https://yamaguchi-tourism.jp/event/detail_17430.html",
    sushimap="https://kankou.iwakuni-city.net/iwakuni-sushimap.html",
    hotel_food="https://www.iwakunikankohotel.co.jp/cuisine/", hotel_onsen="https://www.iwakunikankohotel.co.jp/onsen/",
    kikkawa="https://www.kikkawa7.or.jp/usage/",
    shirohebi="https://www.shirohebi.com/location.html", shirohebi_kankou="https://kankou.iwakuni-city.net/%e5%b2%a9%e5%9c%8b%e7%99%bd%e8%9b%87%e7%a5%9e%e7%a4%be.html",
    bus="https://www.iwakuni-bus.com/", gtfs="https://gtfs-st.busit.jp/api/IwakuniBus",
    ferry_tt="https://jr-miyajimaferry.co.jp/timetable", ferry_en="https://jr-miyajimaferry.co.jp/en/", ferry_fare="https://jr-miyajimaferry.co.jp/fare",
    tide="https://www.miyajima.or.jp/sio/sio01.html", faq_miyajima="https://www.miyajima.or.jp/faq.html",
    shrine="https://www.itsukushimajinja.jp/jp/admission.html",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s3512.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s3506.html",
    miyajima_map="../miyajima/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("広島→岩国 平日 9時", q("広島", "岩国", D1, "09:00"), "9:08→9:57（岩国行き、乗り換えなし、IC 770円）。9:00発は大野浦で乗り換えて9:57"),
    ("広島→岩国 土曜 9時", q("広島", "岩国", D2, "09:00"), "9:00→9:49（岩国行き）、9:24→10:08（快速シティライナー）、9:30→10:19"),
    ("広島→錦帯橋 平日 9時（バスつき）", q("広島", "錦帯橋", D1, "09:00"), "9:08→岩国9:57、いわくにバス10:05発→錦帯橋。バス300円。いわくにバスは「最新情報は準備中」の注記つき"),
    ("広島→新岩国 平日 9時", q("広島", "新岩国", D1, "09:00"), "こだま937号 9:07→9:21（1,640円）、こだま941号 10:10→10:24"),
    ("岩国→宮島口 平日 15時台", q("岩国", "宮島口", D1, "15:40"), "15:40→16:02、15:55→16:17、16:09→16:31（IC 330円）"),
    ("岩国→宮島口 平日・土曜 16時台", q("岩国", "宮島口", D2, "16:15"), "16:22→16:44（平日も土曜も）、16:56→17:18。平日は16:38→17:00も"),
    ("岩国→広島 平日・土曜 16時台", q("岩国", "広島", D1, "16:15"), "16:22→17:13（土曜 17:12）、16:38→17:29（平日）"),
    ("岩国→広島 平日 夕方", q("岩国", "広島", D1, "18:30"), "18:40→19:33、18:56→19:47"),
    ("岩国→広島 土曜 夕方", q("岩国", "広島", D2, "18:35"), "18:40→19:33。次の普通は19:46"),
    ("岩国→広島 平日・土曜 夜", q("岩国", "広島", D2, "19:30"), "19:46→20:37（平日20:38）、20:14→21:03"),
    ("岩国→広島 最終のころ", q("岩国", "広島", D1, "22:00"), "21:33→22:22、22:09→22:59、23:05→0:01（平日・土曜とも）"),
    ("いわくにバス 公式 GTFS-JP データ（市内路線・高速バス）", U["gtfs"],
     "岩国駅（西口1番のりば）→錦帯橋：9:50→10:05、10:00→10:15、10:20→10:35、10:35→10:55、10:45→11:00（約15分、日中10〜20分おき）。"
     "錦帯橋→岩国駅：15:39→15:55、15:57→16:12、16:15→16:30、17:39、17:58、18:17→18:32、18:42→18:57、19:11→19:26、19:38→19:51、20:07→20:20、20:42→20:55、最終21:17→21:30。"
     "運賃 岩国駅〜錦帯橋300円、新岩国駅〜錦帯橋350円。市内路線の時刻は毎日同じ（運行日の区分が1つ）"),
    ("いわくにバス 公式サイト", U["bus"], "時刻表・運賃は公式サイト（Notion のページ）。岩国〜広島高速バスは2026年10月24日改正"),
    ("錦帯橋 公式（岩国市）概要・入橋", U["kintai"],
     "入橋券（往復のみ）大人500円・小学生250円。セット券（入橋券・ロープウエー往復・岩国城）大人1,550円（通常1,750円）・小学生700円、所要1時間30分〜2時間。"
     "料金所8:00〜17:00（観光シーズン18:00、夏期19:00）。24時間入橋可、22:00から消灯、人がいない時間は夜間料金箱。橋上での飲食はご遠慮ください。増水・台風の日は入橋禁止のことあり。"
     "1673年架橋、1950年キジア台風で流失、1953年再建、2004年3月平成の架け替え完成。4月29日 錦帯橋まつり"),
    ("錦帯橋（岩国市観光振興課）", U["kintai_kankou"], "長さ約193m・幅約5m。春は桜、夏は鵜飼いや花火、秋は城山の紅葉、冬は雪化粧"),
    ("錦帯橋周辺観光施設の料金改定", U["fee_rev"], "錦帯橋・岩国城・ロープウエーの料金を2026年9月1日から改定"),
    ("岩国城ロープウエー", U["ropeway"], "山麓駅（吉香公園前）→山頂駅 約3分。9:00〜17:00、毎時0・15・30・45分発。往復 大人900円・小学生400円、片道 大人500円・小学生250円"),
    ("岩国城", U["jyo"], "1608年 吉川広家が築城、1615年の一国一城令で取り壊し、1962年 天守を再建。錦帯橋の模型・武具の展示、天守は展望台（宮島まで見える）。9:00〜16:45（入館16:30まで）、大人350円・小学生200円"),
    ("ロープウエー運休日・岩国城休館日（R8.11.5更新）", U["rw_closed"],
     "2026年12/23・12/31は14:00から。2027年1/12〜2/19は終日（12か月検査・工事）、3/16は14:00から、4/22・5/27・6/30・7/15・8/31・9/30・10/28・11/30は終日、12/23・12/31は14:00から"),
    ("錦帯橋フルカラーライトアップの再開", U["lightup_news"], "台風の影響で中断していたライトアップを2026年11月6日から再開"),
    ("錦帯橋ライトアップ（山口県観光サイト）", U["lightup"], "毎年3月下旬〜5月末、8月上旬〜1月下旬。日没〜22:00。季節や曜日で色が変わる"),
    ("岩国寿司の店（岩国市観光振興課）", U["sushimap"], "錦帯橋周辺で岩国寿司を出す店16軒（岩国国際観光ホテル 錦帯橋ダイニング桜、平清、むさし、佐々木屋小次郎商店 など）。詳しくは各店へ"),
    ("岩国国際観光ホテル お食事", U["hotel_food"], "錦帯橋ダイニング桜：ランチ11:00〜14:30（L.O.13:30）、ディナー17:00〜21:30（L.O.20:30）、水曜定休。岩国寿司（3〜5段の押し寿司、別名 殿様寿司）と大平"),
    ("岩国国際観光ホテル 温泉（錦帯橋温泉 いつつばしの里）", U["hotel_onsen"],
     "日帰り入浴：日〜木曜は22:00まで（最終受付21:00）、金・土・祝日・祝前日は17:00まで（最終受付16:00）。大人1,700円・子ども800円（タオル・バスタオル付）、"
     "ホテルのレストランで1人2,000円以上の食事で特別価格 大人900円。入湯税150円別。露天風呂・サウナあり。タトゥーについての記載はなし（よくある質問にもなし）"),
    ("吉川史料館 利用案内", U["kikkawa"], "9:00〜17:00（最終入館16:30）。大人700円・大学高校生500円・小中学生300円。休館：水曜（祝日なら翌日）、年末〜1月1日、展示替え（年4回）"),
    ("吉川史料館（山口県観光サイト）", "https://yamaguchi-tourism.jp/spot/detail_11245.html", "吉川家に伝来した歴史資料・美術工芸品 約7,000点を収蔵、年4回の展示替え。国宝の太刀「狐ヶ崎」など"),
    ("岩国白蛇保存会 施設所在地", U["shirohebi"], "シロヘビの館（吉香公園内、ロープウエー駅前）9:00〜17:00、年中無休、大人200円・小中学生100円"),
    ("岩國白蛇神社（岩国市観光振興課）", U["shirohebi_kankou"], "白蛇は天然記念物。吉香公園のロープウエー乗り場前に岩国シロヘビの館"),
    ("JR西日本宮島フェリー 時刻表（通常ダイヤ）", U["ferry_tt"], "宮島口発 8:10〜17:55は15分ごと。宮島発 18:10・18:25・18:45 など。約10分"),
    ("JR西日本宮島フェリー 運賃", U["ferry_fare"], "大人片道200円。入島時に宮島訪問税100円が別"),
    ("宮島観光協会 よくある質問", U["faq_miyajima"], "大鳥居のライトアップは日没後30分〜23時"),
    ("嚴島神社 拝観時間", U["shrine"], "12月は6:30〜17:00"),
    ("宮島口→広島（宮島のマップで確認）", q("宮島口", "広島", D1, "18:30"), "18:32→19:01、18:47→19:15（土曜 18:31→19:01、18:46→19:14）"),
    ("日の入り（広島）12月", U["sun_dec"], "12/1 17:00"),
    ("日の入り（広島）6月", U["sun_jun"], "6/1 19:17、6/21ごろ19:2x"),
]]

BUS = link("official", "いわくにバス（時刻表・運賃）", "Iwakuni Bus (timetables, Japanese)", U["bus"])
KINTAI = link("official", "錦帯橋（岩国市）", "Kintaikyo Bridge (Iwakuni City)", U["kintai"], U["kintai_en"])

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_RW_WINTER = notice(
    "1月12日〜2月19日はロープウエーと岩国城が休み", "Ropeway and castle closed 12 Jan – 19 Feb",
    "岩国城ロープウエーと岩国城（天守）は、12か月検査・工事のため2027年1月12日（火）〜2月19日（金）は終日休みです（岩国市）。この期間は、橋と吉香公園、吉川史料館、シロヘビの館をゆっくり回ってください。",
    "The Iwakuni Castle Ropeway and the castle keep are closed all day from Tuesday 12 January to Friday 19 February 2027 for the annual inspection and works (Iwakuni City). On those days, take your time on the bridge, in Kikko Park, at the Kikkawa Museum and the White Snake Museum.",
    U["rw_closed"], start="2026-12-24", to="2027-02-19")
N_RW_DAYS = notice(
    "ロープウエーと岩国城の休み", "Ropeway and castle closing days",
    "12月23日と12月31日は14:00から運休・休館。2027年は3月16日が14:00から、4月22日・5月27日・6月30日・7月15日・8月31日・9月30日・10月28日・11月30日が終日休みです（岩国市、2026年11月5日更新）。",
    "Closed from 14:00 on 23 and 31 December. In 2027: from 14:00 on 16 March, and all day on 22 April, 27 May, 30 June, 15 July, 31 August, 30 September, 28 October and 30 November (Iwakuni City, updated 5 Nov 2026).",
    U["rw_closed"], start="2026-11-30", to="2027-12-31")
N_LUNCH_WED = notice(
    "水曜はお昼の店が休み", "The lunch restaurant is closed on Wednesdays",
    "錦帯橋ダイニング桜は水曜定休です。水曜は、岩国市観光振興課の「岩国寿司」の一覧（錦帯橋のまわりの16軒）から。時間と休みは店ごとに違うので、電話か店頭で確かめてください（要確認）。吉川史料館も水曜は休みです。",
    "Kintaikyo Dining Sakura is closed on Wednesdays. On a Wednesday, pick another place from Iwakuni City’s list of 16 Iwakuni-zushi restaurants around the bridge; hours vary, so check by phone or at the door. The Kikkawa Museum is also closed on Wednesdays.",
    U["sushimap"])

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    eki=dict(
        name=T("広島駅からJRで岩国へ、バスで錦帯橋", "Hiroshima → Iwakuni by JR, then the bus to the bridge"), kind=T("駅・バス（JR 770円＋バス300円）", "Train and bus (JR ¥770 + bus ¥300)"),
        blurb=T("広島からJR山陽本線で西へ50分。宮島口を過ぎて川を渡ると山口県の岩国です。駅からバスで15分、錦川（にしきがわ）のほとりへ。",
                "Fifty minutes west of Hiroshima on the JR Sanyo Line, past Miyajimaguchi and over the river into Yamaguchi Prefecture. From Iwakuni Station a 15-minute bus takes you to the Nishiki River."),
        lat=34.17185, lng=132.22491,
        body=T("・広島駅からJR山陽本線の岩国行きで、岩国まで約50分、770円（ICカード）。\n"
               "・岩国駅の西口1番のりばから、いわくにバスの錦帯橋方面（室の木・錦帯橋行き、新岩国駅行きなど）で約15分、300円。日中は10〜20分おきです。「錦帯橋」で降りると、橋の町側のたもとです。\n"
               "・いわくにバスで交通系ICカードが使えるかは、公式サイトで確かめられませんでした（要確認）。小銭か千円札を用意しておくと安心です。\n"
               "・新幹線なら、広島から新岩国までこだまで14分（1,640円、9時台は9:07発）。新岩国駅から錦帯橋へはバスで約13分、350円。\n"
               "・広島バスセンターから錦帯橋へ直通の高速バス（いわくにバス）もあります。時刻はいわくにバスの公式サイトで（2026年10月24日改正）。",
               "• JR Sanyo Line trains for Iwakuni take about 50 minutes from Hiroshima, ¥770 with an IC card.\n"
               "• From stop 1 at the west exit of Iwakuni Station, take an Iwakuni Bus towards Kintaikyo (for Muronoki/Kintaikyo, Shin-Iwakuni Station and others): about 15 minutes, ¥300, every 10–20 minutes in the daytime. Get off at “Kintaikyo”, at the town end of the bridge.\n"
               "• We could not confirm on the official site whether Iwakuni Bus takes IC cards (please check). Have coins or ¥1,000 notes ready.\n"
               "• By Shinkansen: the Kodama takes 14 minutes from Hiroshima to Shin-Iwakuni (¥1,640; at 9:07 in the 9 o’clock hour), then a bus to Kintaikyo in about 13 minutes, ¥350.\n"
               "• There is also a direct express bus from Hiroshima Bus Center to Kintaikyo (Iwakuni Bus); see its website for times (revised 24 Oct 2026)."),
        gmaps=[gm("JR岩国駅 西口", "JR Iwakuni Station, west exit", 34.17185, 132.22491, "JR岩国駅 西口 バスのりば")],
        links=[BUS],
        rows=[row("train", "広島→岩国 約50分 770円（ICカード可）", "Hiroshima → Iwakuni about 50 min, ¥770 (IC cards OK)"),
              row("bus", "岩国駅 西口1番→錦帯橋 約15分 300円（ICカードは要確認）", "Iwakuni Stn west exit stop 1 → Kintaikyo about 15 min, ¥300 (IC cards: please check)")],
        tip=T("電車の時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤ、バスの時刻と運賃はいわくにバスの公式の時刻データ（2026年11月30日に取得）で確かめました。JRは2027年3月ごろにダイヤ改正があるはずです。",
              "Train times from a route planner for 3 and 5 December 2026; bus times and fares from Iwakuni Bus’s official timetable data (downloaded 30 Nov 2026). JR usually revises its timetable around March."),
        ),

    kintaikyo=dict(
        name=T("錦帯橋（きんたいきょう）を、まず河原から", "Kintaikyo Bridge, first from the riverbed"), kind=T("木の橋（往復500円）", "Wooden bridge (¥500 return)"),
        blurb=T("5つのアーチが連なる木の橋。渡る前に河原へ下りて、アーチの裏の木組みを下から見上げます。",
                "Five wooden arches in a row. Before you cross, go down to the riverbed and look up at the timberwork under the arches."),
        lat=34.16764, lng=132.17832,
        body=T("・長さ約193m、幅約5m。1673年に岩国藩主の吉川広嘉（きっかわひろよし）が架け、1950年の台風で流されたあと、1953年に木の橋として再建。いまの橋は2004年に架け替えが終わったものです（岩国市）。\n"
               "・バス停のある町側から河原へ下りると、アーチの真下に立てます。木を組み上げた裏側と、石を積んだ橋脚がよく見えます。\n"
               "・入橋料は往復だけで、大人500円・小学生250円（2026年9月1日から）。料金所は8:00〜17:00（観光シーズンは18:00、夏は19:00まで）。橋は24時間渡れて、料金所に人がいない時間は夜間料金箱へ。\n"
               "・ロープウエーと岩国城にも行く日は、橋・ロープウエー往復・岩国城のセット券（大人1,550円、別々だと1,750円）。途中からセット券に替えることはできません。\n"
               "・橋の上での飲食は禁止。階段の段差があり、雨や雪の日はすべりやすくなります。増水や台風の日は渡れないことがあります。\n"
               "・春は桜、夏は鵜飼い、秋は城山の紅葉。4月29日は錦帯橋まつり（岩国市）。",
               "• About 193 m long and 5 m wide. Lord Kikkawa Hiroyoshi built it in 1673; after a typhoon swept it away in 1950 it was rebuilt in wood in 1953, and the present bridge was completed in 2004 after a full renewal (Iwakuni City).\n"
               "• From the town side, where the bus stops, walk down to the riverbed and stand right under the arches to see the timber framework and the stone piers.\n"
               "• Tickets are return only: ¥500 adults, ¥250 elementary pupils (from 1 Sep 2026). The booth is open 8:00–17:00 (to 18:00 in the tourist season, 19:00 in summer). The bridge is open 24 hours; when the booth is unstaffed, put the fare in the night box.\n"
               "• If you will also ride the ropeway and visit the castle, buy the set ticket (bridge, ropeway return, castle: ¥1,550 for adults instead of ¥1,750). You cannot upgrade to it later.\n"
               "• No eating or drinking on the bridge. There are steps, and it gets slippery in rain or snow. It may close when the river is high or in a typhoon.\n"
               "• Cherry blossom in spring, cormorant fishing in summer, the castle hill in autumn colour. The Kintaikyo Festival is on 29 April (Iwakuni City)."),
        gmaps=[gm("錦帯橋", "Kintaikyo Bridge", 34.16764, 132.17832, "錦帯橋"),
               gm("錦帯橋バス停（町側）", "Kintaikyo bus stop (town side)", 34.16758, 132.17972, "錦帯橋 バス停 いわくにバス")],
        links=[KINTAI],
        rows=[row("fee", "往復 大人500円・小学生250円／セット券（橋・ロープウエー・岩国城）大人1,550円", "Return ¥500 adults, ¥250 children / set ticket (bridge, ropeway, castle) ¥1,550 adults"),
              row("hours", "料金所 8:00〜17:00（観光シーズン18:00、夏19:00）。橋は24時間、照明は22:00まで", "Booth 8:00–17:00 (season 18:00, summer 19:00). Bridge open 24 h, lit until 22:00")],
        tip=T("料金・時間・歴史は岩国市の錦帯橋の公式サイトと観光振興課のページで確かめました。",
              "Fees, hours and history from Iwakuni City’s official Kintaikyo pages.")),

    lunch=dict(
        name=T("たもとでお昼：岩国寿司（いわくにずし）", "Lunch by the bridge: Iwakuni-zushi"), kind=T("お昼（錦帯橋ダイニング桜 11:00〜）", "Lunch (Kintaikyo Dining Sakura, from 11:00)"),
        blurb=T("酢飯と具を何段にも重ねて、大きな木の型で押す岩国の押し寿司。別名「殿様寿司」。町側のたもとで、開店の11時に。",
                "Iwakuni’s pressed sushi, rice and toppings layered several times over in a big wooden frame, also called “lord’s sushi”. Eat on the town side of the bridge when it opens at 11."),
        lat=34.16829, lng=132.17989,
        caution=T("水曜休み。L.O.13:30", "Closed Wednesdays. Last order 13:30"),
        body=T("・岩国寿司は、3段から5段も重ねて押した華やかな押し寿司です（岩国国際観光ホテル）。\n"
               "・おすすめは、橋の町側のたもとにある岩国国際観光ホテルの「錦帯橋ダイニング桜」。昼は11:00〜14:30（L.O.13:30）、夜は17:00〜21:30（L.O.20:30）、水曜定休。岩国寿司と、具だくさんの汁物「大平（おおひら）」などの郷土料理があります。\n"
               "・ここで1人2,000円以上食べると、同じホテルの日帰り温泉が特別料金（大人900円、ふだん1,700円）になります（公式）。夕方に温泉に入る日は、お昼のときに受付で使い方を聞いておくと安心です。\n"
               "・ほかにも、錦帯橋のまわりには岩国寿司を出す店が16軒あります（岩国市観光振興課の一覧。時間と休みは各店に要確認）。\n"
               "・橋の上では食べられません。",
               "• Iwakuni-zushi is a showy pressed sushi built up in three to five layers (Iwakuni Kokusai Kanko Hotel).\n"
               "• We recommend Kintaikyo Dining Sakura in the Iwakuni Kokusai Kanko Hotel, right at the town end of the bridge: lunch 11:00–14:30 (last order 13:30), dinner 17:00–21:30 (last order 20:30), closed Wednesdays. Try Iwakuni-zushi and ohira, a hearty local soup.\n"
               "• Spend ¥2,000 or more per person here and the hotel’s day spa costs ¥900 instead of ¥1,700 (official). If you plan to bathe in the late afternoon, ask at lunch how to use the discount.\n"
               "• Iwakuni City lists 16 places around the bridge serving Iwakuni-zushi (hours vary; please check with each).\n"
               "• No eating on the bridge."),
        gmaps=[gm("岩国国際観光ホテル（錦帯橋ダイニング桜）", "Iwakuni Kokusai Kanko Hotel (Kintaikyo Dining Sakura)", 34.16829, 132.17989, "岩国国際観光ホテル")],
        links=[link("official", "岩国国際観光ホテル お食事", "Iwakuni Kokusai Kanko Hotel: dining (Japanese)", U["hotel_food"]),
               link("info", "岩国寿司を出す店の一覧（岩国市）", "Iwakuni-zushi restaurants (Iwakuni City, Japanese)", U["sushimap"])],
        rows=[row("hours", "錦帯橋ダイニング桜 昼11:00〜14:30（L.O.13:30）、夜17:00〜21:30（L.O.20:30）", "Kintaikyo Dining Sakura lunch 11:00–14:30 (LO 13:30), dinner 17:00–21:30 (LO 20:30)"),
              row("closed", "水曜", "Wednesdays")],
        tip=T("店の時間と温泉の特別料金はホテルの公式サイト、岩国寿司の店の一覧は岩国市観光振興課のページで確かめました。写真は錦帯橋の町側の入口と、たもとの通り（Wikimedia Commons）。",
              "Hours and the spa discount from the hotel’s website; the list of restaurants from Iwakuni City. Photos show the town-side entrance of the bridge and the street by it (Wikimedia Commons).")),

    kikko=dict(
        name=T("橋を渡って、吉香公園（きっこうこうえん）と吉川史料館", "Across the bridge: Kikko Park and the Kikkawa Museum"), kind=T("公園・史料館（史料館700円）", "Park and museum (museum ¥700)"),
        blurb=T("橋の向こうは、岩国藩主の吉川（きっかわ）家の屋敷があった場所。お堀に映る錦雲閣（きんうんかく）、武家屋敷の門、吉川家の宝を見せる史料館。",
                "Over the bridge lies the old estate of the Kikkawa lords: Kin’unkaku reflected in the moat, samurai-house gates, and a museum of the family’s treasures."),
        lat=34.16987, lng=132.17559,
        caution=T("吉川史料館は水曜休み（祝日なら翌日）", "Kikkawa Museum closed Wednesdays (day after if a holiday)"),
        body=T("・錦帯橋を山側へ渡って、まっすぐ5分ほどで吉香公園。お堀のまわりに錦雲閣、香川家の長屋門、旧目加田家住宅などがあります。\n"
               "・吉川史料館は、800年続く吉川家に伝わる約7,000点（国宝の太刀「狐ヶ崎（きつねがさき）」など）を、年4回の展示替えで順に見せる史料館です。9:00〜17:00（最終入館16:30）、大人700円・大学高校生500円・小中学生300円。水曜休み（祝日なら翌日）、年末〜1月1日と展示替え（年4回）も休みです。\n"
               "・秋は、公園の奥の紅葉谷公園（もみじだにこうえん）の紅葉もおすすめです（岩国市）。\n"
               "・公園の奥にロープウエーの山麓駅と、シロヘビの館があります。",
               "• Cross to the hill side and walk straight on for about 5 minutes to Kikko Park. Around the moat are Kin’unkaku, the Nagaya gate of the Kagawa family and the Mekata samurai house.\n"
               "• The Kikkawa Historical Museum holds some 7,000 items handed down over 800 years in the Kikkawa family, including the National Treasure sword Kitsunegasaki, shown in turn through four exhibitions a year: 9:00–17:00 (last entry 16:30), ¥700 adults, ¥500 high school and university students, ¥300 children. Closed Wednesdays (the next day if a holiday), from the end of the year to 1 January, and for exhibit changes four times a year.\n"
               "• In autumn, Momijidani Park at the back of the park is a good place for the leaves (Iwakuni City).\n"
               "• The ropeway’s lower station and the White Snake Museum are at the far end of the park."),
        gmaps=[gm("吉香公園", "Kikko Park", 34.16987, 132.17559, "吉香公園 岩国"),
               gm("吉川史料館", "Kikkawa Historical Museum", 34.17045, 132.17771, "吉川史料館")],
        links=[link("official", "吉川史料館 利用案内", "Kikkawa Historical Museum (Japanese)", U["kikkawa"])],
        rows=[row("hours", "吉川史料館 9:00〜17:00（入館16:30まで）", "Kikkawa Museum 9:00–17:00 (last entry 16:30)"),
              row("closed", "吉川史料館 水曜（祝日なら翌日）、年末〜1月1日、展示替え", "Kikkawa Museum: Wednesdays (next day if a holiday), end of year to 1 Jan, exhibit changes"),
              row("fee", "吉川史料館 大人700円", "Kikkawa Museum ¥700 adults")],
        tip=T("吉川史料館の時間・料金・休みは史料館の公式サイト、収蔵品は山口県観光サイトで確かめました。",
              "Kikkawa Museum hours, fees and closing days from its official website; the collection from the Yamaguchi tourism site.")),

    castle=dict(
        name=T("ロープウエーで岩国城（いわくにじょう）へ", "Up to Iwakuni Castle by ropeway"), kind=T("ロープウエー・城（往復900円＋天守350円）", "Ropeway and castle (¥900 return + ¥350)"),
        blurb=T("3分のロープウエーで、標高約200mの城山へ。天守の上から、川をまたぐ錦帯橋と城下町、晴れた日は瀬戸内海の島々と宮島まで。",
                "A 3-minute ropeway up the 200 m castle hill. From the top of the keep: the bridge across the river, the old town, and on a clear day the Inland Sea islands as far as Miyajima."),
        lat=34.17525, lng=132.17427,
        caution=T("ロープウエーは15分おき・最終17:00、天守の入館は16:30まで", "Ropeway every 15 min, last 17:00; keep last entry 16:30"),
        body=T("・ロープウエーは吉香公園の奥の山麓駅から。9:00〜17:00、毎時0・15・30・45分発、約3分。往復 大人900円・小学生400円、片道 大人500円（2026年9月1日から）。\n"
               "・岩国城は、1608年に吉川広家が築いた山城。一国一城令で7年後に取り壊され、いまの天守は1962年の再建です。中は錦帯橋の精密な模型や武具の展示、最上階が展望台です（岩国市）。\n"
               "・天守は9:00〜16:45（入館16:30まで）、大人350円・小学生200円。橋・ロープウエー・天守のセット券（大人1,550円）は錦帯橋の料金所で。\n"
               "・天守のそばには、築いたころの天守台の石垣が残っています。",
               "• The ropeway leaves from the lower station at the back of Kikko Park: 9:00–17:00, departures at :00, :15, :30 and :45, about 3 minutes. Return ¥900 adults, ¥400 children; one way ¥500 adults (from 1 Sep 2026).\n"
               "• Kikkawa Hiroie built the hilltop castle in 1608; it was pulled down seven years later under the “one castle per province” order, and the present keep was rebuilt in 1962. Inside are a detailed model of the bridge and arms and armour; the top floor is a lookout (Iwakuni City).\n"
               "• The keep is open 9:00–16:45 (last entry 16:30): ¥350 adults, ¥200 children. The set ticket (bridge, ropeway, keep: ¥1,550) is sold at the bridge booth.\n"
               "• Near the keep, the stone base of the original keep survives."),
        gmaps=[gm("岩国城ロープウエー 山麓駅", "Iwakuni Castle Ropeway, lower station", 34.17125, 132.17535, "岩国城ロープウエー 山麓駅"),
               gm("岩国城", "Iwakuni Castle", 34.17525, 132.17427, "岩国城")],
        links=[link("official", "岩国城ロープウエー（岩国市）", "Iwakuni Castle Ropeway (Iwakuni City, Japanese)", U["ropeway"]),
               link("official", "岩国城（岩国市）", "Iwakuni Castle (Iwakuni City, Japanese)", U["jyo"])],
        rows=[row("ropeway", "9:00〜17:00 毎時0・15・30・45分発、往復 大人900円", "9:00–17:00, every :00/:15/:30/:45, ¥900 return"),
              row("hours", "天守 9:00〜16:45（入館16:30まで）", "Keep 9:00–16:45 (last entry 16:30)"),
              row("fee", "天守 大人350円・小学生200円", "Keep ¥350 adults, ¥200 children")],
        tip=T("時間・料金・休みは岩国市観光振興課のページ（ロープウエー・岩国城・運休日、2026年11月5日更新）で確かめました。",
              "Hours, fees and closing days from Iwakuni City’s pages (ropeway, castle and closing days, updated 5 Nov 2026).")),

    shirohebi=dict(
        name=T("岩国シロヘビの館", "Iwakuni White Snake Museum"), kind=T("資料館（200円）", "Museum (¥200)"),
        blurb=T("岩国で大切に守られてきた、真っ白なヘビ（天然記念物）。ロープウエーの山麓駅の前で、生きたシロヘビを見られます。",
                "Iwakuni’s pure-white snakes, a protected natural monument. Right by the ropeway station, you can see them alive."),
        lat=34.17103, lng=132.17571,
        body=T("・白いヘビは、ねずみから米蔵を守ってきたとして大切にされ、いつのころからか弁財天と結びつけられて、岩国のあちこちに白蛇のお堂やほこらが作られました。いまは金運・商売繁盛の神様としてもお参りされています（岩国市）。\n"
               "・9:00〜17:00、年中無休。大人200円・小中学生100円（岩国白蛇保存会）。\n"
               "・館の中では、白いヘビの歴史や生き方を模型や映像で紹介しています。",
               "• White snakes were cherished for protecting rice stores from mice, came to be linked with the goddess Benzaiten, and small shrines to them stand all over Iwakuni; today people also pray to them for wealth and business luck (Iwakuni City).\n"
               "• 9:00–17:00, open every day. ¥200 adults, ¥100 children (Iwakuni White Snake Preservation Society).\n"
               "• Models and videos explain the snakes’ history and life."),
        gmaps=[gm("岩国シロヘビの館", "Iwakuni White Snake Museum", 34.17103, 132.17571, "岩国シロヘビの館")],
        links=[link("official", "岩国白蛇保存会", "Iwakuni White Snake Preservation Society (Japanese)", U["shirohebi"])],
        rows=[row("hours", "9:00〜17:00、年中無休", "9:00–17:00, open daily"),
              row("fee", "大人200円・小中学生100円", "¥200 adults, ¥100 children")],
        tip=T("時間と料金は岩国白蛇保存会の公式サイト、白蛇のいわれは岩国市観光振興課のページで確かめました。",
              "Hours and fees from the Iwakuni White Snake Preservation Society; background from Iwakuni City.")),

    yoru=dict(
        name=T("たもとの温泉と、夕暮れ・夜の錦帯橋", "A hot bath, then the bridge at dusk and lit up"), kind=T("温泉・夕方〜夜（照明は22:00まで）", "Hot spring, evening (lit until 22:00)"),
        blurb=T("日が傾くと木のアーチに影が落ち、日が沈むと明かりが入ります。待つあいだは、たもとの日帰り温泉で温まって。",
                "As the sun drops, shadows fall across the wooden arches; after sunset the lights come on. While you wait, warm up in the day spa by the bridge."),
        lat=34.16740, lng=132.17900,
        caution=T("温泉は金・土・祝日・祝前日は17:00まで（受付16:00）", "Spa: Fri, Sat, holidays and holiday eves until 17:00 (last entry 16:00)"),
        body=T("・錦帯橋温泉「いつつばしの里」（岩国国際観光ホテル）：日帰り入浴は11:00から、日〜木曜は22:00まで（最終受付21:00）、金・土・祝日・祝前日は17:00まで（最終受付16:00）。大人1,700円・子ども800円（タオル・バスタオル付き）、ホテルのレストランで1人2,000円以上食べた人は大人900円。入湯税150円が別。露天風呂とサウナがあります。\n"
               "・タトゥーの決まりは、ホテルの公式サイトに書かれていません（要確認）。\n"
               "・日の入りは、12月はじめが17:00ごろ、6月は19:20ごろ（広島、国立天文台）。橋の照明は22:00まで。季節や曜日で色の変わるライトアップは、例年3月下旬〜5月末と8月上旬〜1月下旬です（山口県観光サイト）。\n"
               "・晩ごはんは、お昼と同じ錦帯橋ダイニング桜（17:00〜21:30、L.O.20:30、水曜休み）で。\n"
               "・錦帯橋から岩国駅へのバス（約15分）：18:17・18:42・19:11・19:38・20:07・20:42、最終21:17（いわくにバス）。",
               "• Kintaikyo Onsen “Itsutsubashi no Sato” (Iwakuni Kokusai Kanko Hotel): day bathing from 11:00, until 22:00 Sunday–Thursday (last entry 21:00) and until 17:00 on Fridays, Saturdays, holidays and holiday eves (last entry 16:00). ¥1,700 adults, ¥800 children, towels included; ¥900 for adults who spent ¥2,000 or more at the hotel restaurants. Bathing tax ¥150 extra. Open-air baths and saunas.\n"
               "• The hotel’s website says nothing about tattoos (please check).\n"
               "• Sunset is around 17:00 in early December and around 19:20 in June (Hiroshima, National Astronomical Observatory). The bridge is lit until 22:00. The colour light-up, which changes with the season and day, usually runs from late March to the end of May and from early August to late January (Yamaguchi tourism site).\n"
               "• For dinner, Kintaikyo Dining Sakura again (17:00–21:30, last order 20:30, closed Wednesdays).\n"
               "• Buses from Kintaikyo to Iwakuni Station (about 15 min): 18:17, 18:42, 19:11, 19:38, 20:07, 20:42, last 21:17 (Iwakuni Bus)."),
        gmaps=[gm("岩国国際観光ホテル（錦帯橋温泉）", "Iwakuni Kokusai Kanko Hotel (Kintaikyo Onsen)", 34.16829, 132.17989, "岩国国際観光ホテル"),
               gm("錦帯橋", "Kintaikyo Bridge", 34.16764, 132.17832, "錦帯橋")],
        links=[link("official", "錦帯橋温泉 いつつばしの里", "Kintaikyo Onsen (Japanese)", U["hotel_onsen"]),
               link("info", "錦帯橋ライトアップ（山口県観光サイト）", "Kintaikyo light-up (Yamaguchi tourism)", U["lightup"]), BUS],
        rows=[row("hours", "日帰り入浴 日〜木 11:00〜22:00（受付21:00まで）、金・土・祝・祝前日 11:00〜17:00（受付16:00まで）", "Day bathing Sun–Thu 11:00–22:00 (last 21:00); Fri, Sat, holidays, holiday eves 11:00–17:00 (last 16:00)"),
              row("fee", "大人1,700円（食事2,000円以上で900円）＋入湯税150円", "¥1,700 adults (¥900 with a ¥2,000 meal) + ¥150 tax"),
              row("tattoo", "公式サイトに記載なし（要確認）", "Not stated on the official site (please check)"),
              row("light", "橋の照明は22:00まで。色の変わるライトアップは例年3月下旬〜5月末・8月上旬〜1月下旬", "Bridge lit until 22:00; colour light-up usually late Mar–May and early Aug–late Jan")],
        tip=T("温泉はホテルの公式サイト、ライトアップは岩国市と山口県観光サイト、日の入りは国立天文台、バスはいわくにバスの公式の時刻データで確かめました。写真は Wikimedia Commons。",
              "Spa from the hotel’s website; light-up from Iwakuni City and the Yamaguchi tourism site; sunset from the National Astronomical Observatory; buses from Iwakuni Bus’s official data. Photos from Wikimedia Commons.")),

    miyajima=dict(
        name=T("帰りに宮島口で降りて、夕暮れの大鳥居", "On the way back: the great torii at dusk on Miyajima"), kind=T("寄り道（JR 330円＋船200円）", "Detour (JR ¥330 + ferry ¥200)"),
        blurb=T("広島へ戻る電車の途中、宮島口で降りて船で10分。日が沈むころの大鳥居に寄ってから帰ります。",
                "Get off at Miyajimaguchi on the way back to Hiroshima and take the 10-minute ferry to see the great torii as the sun goes down."),
        lat=34.29620, lng=132.32110,
        body=T("・錦帯橋15:57のバスで岩国駅16:12、16:22のJR（平日も土日も）で宮島口16:44（IC 330円）。宮島口駅からフェリー乗り場までは歩いて5分。\n"
               "・JR西日本宮島フェリーは、宮島口発17:55まで15分おき、約10分、200円。島に入るときに宮島訪問税100円が別にかかります。交通系ICカードで乗れます。\n"
               "・12月の日の入りは17:00ごろ。大鳥居のライトアップは日没30分後から23:00まで（宮島観光協会）。厳島神社の門は12月は17:00に閉まるので、夜は外から見ます。\n"
               "・帰りはフェリー（宮島発18:10・18:25・18:45など）で宮島口へ、宮島口18:32（土日祝18:31）か18:47（18:46）のJRで広島19:01・19:15ごろ。\n"
               "・宮島を1日かけて回るなら、宮島のマップへ。",
               "• Take the 15:57 bus from Kintaikyo to Iwakuni Station (16:12) and the 16:22 JR train (every day) to Miyajimaguchi (16:44, IC ¥330). The ferry pier is 5 minutes’ walk.\n"
               "• JR Miyajima Ferry sails every 15 minutes from Miyajimaguchi until 17:55, about 10 minutes, ¥200, plus the ¥100 Miyajima visitor tax. IC cards are accepted.\n"
               "• Sunset in December is around 17:00; the torii is lit from 30 minutes after sunset until 23:00 (Miyajima Tourist Association). The shrine gate closes at 17:00 in December, so in the evening you look from outside.\n"
               "• Back by ferry (from Miyajima at 18:10, 18:25, 18:45 and others), then JR from Miyajimaguchi at 18:32 (weekends 18:31) or 18:47 (18:46), reaching Hiroshima around 19:01 or 19:15.\n"
               "• To spend a whole day on the island, see the Miyajima map."),
        gmaps=[gm("宮島口桟橋（フェリー乗り場）", "Miyajimaguchi ferry pier", 34.31110, 132.30523, "宮島口 フェリーのりば 旅客ターミナル"),
               gm("御笠浜（大鳥居の正面の浜）", "Mikasa-no-hama beach (facing the torii)", 34.29620, 132.32110, "御笠浜 宮島")],
        links=[link("info", "宮島の1日マップ", "Miyajima day map", U["miyajima_map"]),
               link("timetable", "JR西日本宮島フェリー 時刻表", "JR Miyajima Ferry timetable", U["ferry_tt"], U["ferry_en"]),
               link("info", "宮島観光協会 潮見表", "Miyajima tide table (Japanese)", U["tide"])],
        rows=[row("train", "岩国16:22→宮島口16:44 330円", "Iwakuni 16:22 → Miyajimaguchi 16:44, ¥330"),
              row("ferry", "宮島口→宮島 約10分 200円＋宮島訪問税100円", "Miyajimaguchi → Miyajima about 10 min, ¥200 + ¥100 visitor tax"),
              row("hours", "大鳥居のライトアップ 日没30分後〜23:00", "Torii lit 30 min after sunset – 23:00")],
        tip=T("電車は乗換案内（2026年12月3日・5日）、フェリーはJR西日本宮島フェリーの時刻表、ライトアップは宮島観光協会で確かめました。写真は2023年8月21日の夕方と2024年12月の宮島。",
              "Trains from a route planner (3 and 5 Dec 2026), ferries from JR Miyajima Ferry’s timetable, light-up from the Miyajima Tourist Association. Photos: Miyajima on the evening of 21 August 2023 and in December 2024.")),

    kaeri=dict(
        name=T("岩国駅から広島へ", "Iwakuni Station back to Hiroshima"), kind=T("駅（JR 770円）", "Station (JR ¥770)"),
        blurb=T("岩国駅からJRで約50分。最終は23:05発（広島0:01着）。", "About 50 minutes by JR from Iwakuni. The last train leaves at 23:05 (Hiroshima 0:01)."),
        lat=34.17220, lng=132.22560,
        body=T("・岩国→広島のJR（約50分、770円）：18:40（広島19:33）、19:46（20:37）、20:14（21:03）、21:33（22:22）、22:09（22:59）、最終23:05（0:01）。平日は18:56（19:47）も。\n"
               "・夕暮れを待たずに帰るなら、錦帯橋15:57のバスで岩国駅16:12、16:22のJRで広島17:13ごろ。\n"
               "・宮島に寄った日は、宮島口から広島へ（宮島口18:32→広島19:01など）。",
               "• JR from Iwakuni to Hiroshima (about 50 min, ¥770): 18:40 (Hiroshima 19:33), 19:46 (20:37), 20:14 (21:03), 21:33 (22:22), 22:09 (22:59), last 23:05 (0:01). Weekdays also 18:56 (19:47).\n"
               "• Not waiting for dusk? Take the 15:57 bus from Kintaikyo (Iwakuni Station 16:12) and the 16:22 train, reaching Hiroshima around 17:13.\n"
               "• If you stopped at Miyajima, ride back from Miyajimaguchi (e.g. 18:32 → Hiroshima 19:01)."),
        gmaps=[gm("JR岩国駅", "JR Iwakuni Station", 34.17220, 132.22560, "JR岩国駅")],
        links=[BUS],
        rows=[row("train", "岩国→広島 770円、最終23:05", "Iwakuni → Hiroshima ¥770, last 23:05"),
              row("bus", "錦帯橋→岩国駅 最終21:17", "Kintaikyo → Iwakuni Stn, last bus 21:17")],
        tip=T("電車は乗換案内（2026年12月3日・5日のダイヤ）、バスはいわくにバスの公式の時刻データで確かめました。",
              "Trains from a route planner (3 and 5 Dec 2026), buses from Iwakuni Bus’s official timetable data.")),
)
S["kintaikyo"]["notices"] = []
S["lunch"]["notices"] = [N_LUNCH_WED]
S["kikko"]["notices"] = [N_RW_WINTER]
S["castle"]["notices"] = [N_RW_WINTER, N_RW_DAYS]

# ---------------------------------------------------------------------------
# コース（1つ）
# ---------------------------------------------------------------------------
C = dict(
    order=["eki", "kintaikyo", "lunch", "kikko", "castle", "shirohebi", "yoru", "miyajima", "kaeri"],
    default=["kintaikyo", "lunch", "kikko", "castle", "shirohebi", "yoru"],
    spots=dict(
        eki=dict(
            pre=T("9時ごろに出ます。平日は広島9:08発の岩国行き（岩国9:57着）、土日祝は9:00発（9:49着）。岩国駅西口1番のりばから10:00か10:20のバスで、錦帯橋に10:15〜10:35ごろ。",
                  "Leave around 9. Weekdays: the 9:08 from Hiroshima for Iwakuni (arr. 9:57). Weekends and holidays: the 9:00 (arr. 9:49). From stop 1 at the west exit, take the 10:00 or 10:20 bus, reaching Kintaikyo around 10:15–10:35."),
            time=(DEP, "広島9:08（土日祝9:00）→岩国駅のバス10:00ごろ", "Hiroshima 9:08 (weekends 9:00) → bus about 10:00")),
        kintaikyo=dict(
            pre=T("バスを降りたら、まず河原へ。アーチの下から見上げて、橋の全体を見ます。渡るのはお昼のあと。",
                  "Off the bus, head straight down to the riverbed and look up from under the arches. You cross after lunch."),
            time=(VIS, "10:20〜11:00", "10:20–11:00")),
        lunch=dict(
            pre=T("開店の11:00に入って、昼どきの前に食べ終えます。食べたら、料金所でセット券（橋・ロープウエー・岩国城）を。",
                  "Go in at 11:00 when it opens and finish before the lunch rush, then buy the set ticket (bridge, ropeway, castle) at the booth."),
            time=(VIS, "11:00〜11:50", "11:00–11:50")),
        kikko=dict(
            pre=T("錦帯橋を山側へ渡って（往復券の「行き」）、吉香公園へ。お堀と錦雲閣を見て、吉川史料館へ。",
                  "Cross to the hill side (the outward half of your ticket) and walk to Kikko Park: the moat and Kin’unkaku, then the Kikkawa Museum."),
            time=(VIS, "12:00〜12:50", "12:00–12:50")),
        castle=dict(
            pre=T("13:00の便で上がって、天守の上から錦帯橋を見下ろします。14:00か14:15の便で下ります。",
                  "Ride up at 13:00 and look down on the bridge from the top of the keep. Come down on the 14:00 or 14:15 car."),
            time=(VIS, "13:00〜14:15", "13:00–14:15")),
        shirohebi=dict(
            pre=T("ロープウエーを降りたら、山麓駅の前。", "Right in front of the lower ropeway station."),
            time=(VIS, "14:15〜14:40", "14:15–14:40")),
        yoru=dict(
            pre=T("14:45ごろ錦帯橋を町側へ戻って（往復券の「帰り」）、温泉で温まります。金・土・祝日・祝前日は受付が16:00まで。日の入りの少し前に河原へ。12月は17:00ごろ日が沈み、明かりが入ります。晩ごはんをたもとで食べて、19:11のバスで岩国駅へ。夏は日の入りが19:20ごろなので、晩ごはんのあとに橋を見て、20:42のバス（岩国21:33発→広島22:22）で。",
                  "Cross back to the town side around 14:45 (the return half of your ticket) and soak in the spa; on Fridays, Saturdays, holidays and holiday eves the last entry is 16:00. Go down to the riverbed just before sunset: in December the sun sets around 17:00 and the lights come on. Have dinner by the bridge, then take the 19:11 bus to Iwakuni Station. In summer the sun sets around 19:20: look at the bridge after dinner and take the 20:42 bus (Iwakuni 21:33 → Hiroshima 22:22)."),
            time=(VIS, "15:00〜19:10（12月）", "15:00–19:10 (December)")),
        miyajima=dict(
            pre=T("温泉と夜の錦帯橋のかわりに。14:45ごろ橋を戻って、15:57のバスまでは河原をもう一度歩くか、たもとでひと休み。宮島に17:05ごろ着いて、日が沈んだあとの大鳥居を見ます。",
                  "Instead of the spa and the bridge at night: cross back around 14:45, walk the riverbed again or rest by the bridge, and take the 15:57 bus to Iwakuni Station. You reach Miyajima around 17:05, just after sunset."),
            time=(VIS, "17:05〜18:10（12月）", "17:05–18:10 (December)")),
        kaeri=dict(
            pre=T("19:11のバスで岩国駅19:26、19:46のJRで広島20:37ごろ。", "The 19:11 bus reaches Iwakuni Station at 19:26; the 19:46 train gets to Hiroshima around 20:37."),
            time=(DEP, "岩国19:46 → 広島20:37", "Iwakuni 19:46 → Hiroshima 20:37")),
    ),
)


def spot(no, sid):
    b, o = S[sid], C["spots"][sid]
    name, kind = b["name"], b["kind"]
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for l in ("ja", "en"):
        parts = [name[l]] + ([pre[l]] if pre else []) + [b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": name, "kind": kind, "blurb": b["blurb"]}
    if b.get("caution"):
        out["caution"] = b["caution"]
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b.get("links", []),
               notices=b.get("notices", []),
               info={"rows": b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED},
               photos=PHOTOS[sid])
    if b.get("verified") is False:
        out["info"]["verified"] = False
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


N = {k: i for i, k in enumerate(C["order"], 1)}
ns = lambda *ks: [N[k] for k in ks]
h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
picks = [N[k] for k in C["order"] if k not in ("eki", "kaeri")]
auto = {str(N["eki"]): {"always": True}, str(N["kaeri"]): {"always": True}}
default = ns(*C["default"])
sections = [
    {"first": N["eki"], "last": N["eki"], "area": T("広島 → 岩国", "Hiroshima → Iwakuni"), "title": T("JRとバスで錦帯橋へ", "JR and the bus to the bridge")},
    {"first": N["kintaikyo"], "last": N["lunch"], "area": T("錦帯橋の町側", "The town side of the bridge"), "title": T("河原から見上げて、たもとでお昼", "Look up from the riverbed, lunch by the bridge")},
    {"first": N["kikko"], "last": N["shirohebi"], "area": T("錦帯橋の山側", "The hill side of the bridge"), "title": T("橋を渡って、吉香公園と岩国城", "Across the bridge: Kikko Park and the castle")},
    {"first": N["yoru"], "last": N["kaeri"], "area": T("夕方", "Evening"), "title": T("夜の錦帯橋か、宮島の夕暮れ", "The bridge at night, or Miyajima at dusk")},
]
hints = [
    h("yoru", {"any": ns("yoru"), "andAny": ns("miyajima")},
      "夕方は、夜の錦帯橋か宮島の夕暮れか、どちらか一方を選んでください。両方は回れません。",
      "For the evening, choose either the bridge at night or Miyajima at dusk; there is no time for both."),
    h("miyajima", {"any": ns("miyajima"), "andAny": ns("yoru")},
      "夕方は、夜の錦帯橋か宮島の夕暮れか、どちらか一方を選んでください。両方は回れません。",
      "For the evening, choose either the bridge at night or Miyajima at dusk; there is no time for both."),
    h("kaeri", {"any": ns("miyajima"), "none": ns("yoru")},
      "宮島に寄る日は、帰りは宮島口から。フェリー18:10か18:25で宮島口へ、18:32（土日祝18:31）か18:47（18:46）のJRで広島19:01・19:15ごろ。",
      "On a Miyajima evening, go home from Miyajimaguchi: ferry at 18:10 or 18:25, then JR at 18:32 (weekends 18:31) or 18:47 (18:46), reaching Hiroshima around 19:01 or 19:15."),
    h("kaeri", {"none": ns("yoru", "miyajima")},
      "夕方を待たずに帰るなら、錦帯橋15:57のバスで岩国駅16:12、16:22のJRで広島17:13ごろ。",
      "Not staying for the evening? Take the 15:57 bus from Kintaikyo (Iwakuni Station 16:12) and the 16:22 train, reaching Hiroshima around 17:13."),
    h("castle", {"any": ns("castle"), "none": ns("lunch")},
      "お昼を外すときは、錦帯橋のあとすぐ橋を渡って、ロープウエーを先に（9:00から15分おき）。",
      "Skipping lunch? Cross the bridge right away and ride the ropeway first (every 15 minutes from 9:00)."),
]
data = {
    "id": "iwakuni",
    "_note": "岩国・錦帯橋の1日（広島から。iwakuni/ のページ専用。形は eizan-line.json と同じ）。"
             "広島9:08（土日祝9:00）→岩国→バス→錦帯橋10:20→お昼11:00→吉香公園12:00→ロープウエーと岩国城13:00→シロヘビの館→橋を戻って温泉15:00→夕暮れと夜の錦帯橋→バス19:11→岩国19:46→広島20:37。"
             "夕方は宮島口で降りて大鳥居の夕暮れも選べる（どちらか一方）。写真は岩国が Wikimedia Commons（一覧は scripts/iwakuni_web_photos.json）、宮島の夕暮れだけオーナーの写真。"
             "info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。このファイルは scripts/build_iwakuni_data.py で作る（直接直さない）。",
    "sections": sections, "focus": {"first": N["kintaikyo"], "last": N["yoru"]},
    "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ（夕方は夜の錦帯橋）。広島→岩国と、帰りは自動で入る。",
             "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
    "photoBase": "../images/iwakuni/", "sources": SOURCES,
    "spots": [spot(i, k) for i, k in enumerate(C["order"], 1)],
}
with open(f"{R}/data/routes/iwakuni.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote iwakuni.json", [(s["no"], s["id"], len(s["photos"])) for s in data["spots"]], "default", default)
