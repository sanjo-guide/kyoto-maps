#!/usr/bin/env python3
"""高松の1日（高松駅のまわりのホテルから）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_takamatsu_data.py   （そのあと python3 scripts/sync_takamatsu.py）
- data/routes/takamatsu.json        … late ＝「9時ごろに出発」（どの曜日でも）。玉藻公園→ことでんで花園駅へ、うどんバカ一代で釜バターうどん→
                                       ことでんで栗林公園→JRで屋島→四国村（わら家）→シャトルバスで屋島山上（16:54の最終で下りる）→瓦町で骨付鳥→
                                       夜のシンボルタワー29階→赤灯台（せとしるべ）
- data/routes/takamatsu-early.json  … early＝「屋島で夕日と夜景」（金・土・祝前日だけ。屋島山上の夜のバスがこの日だけ走るため）。
                                       玉藻公園→シンボルタワー→うどんバカ一代→栗林公園→四国村→16:35に山上→夕日と夜景→18:30のバス→瓦町で晩ごはん
- うどんは「うどんバカ一代」（香川にしかない店。オーナーの希望 2026-11-29）。めりけんや 高松駅前店は、高松駅で乗り換えの時間がない
  ときの一言だけ（1番の高松駅の文章の中）。2026-11-29 に差し替えたので、スポットの番号が変わり、保存キーの末尾に -b を付けた（sync_takamatsu.py）
  （内部の名前は late／early。どちらも「選んで回る」で開き、最初は全部選ばれている）
- 起点は高松駅のまわりのホテル。四国のマップの決まり（2026-11-29、オーナー：高松は松山からの日帰りではなく、それだけで拠点にする）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → コースごとの時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- JR・ことでんの時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ（どちらも同じ時刻だった）。
  屋島山上シャトルバスはことでんバスの時刻表（2026年7月18日改正）。JR四国のダイヤ改正（2027年3月ごろ）のあとは確かめ直す
- 写真：オーナーの写真は images/takamatsu/<スポットのid>-<番号>.jpg。栗林公園（2025-04-01）・シンボルタワー（2023-08-06）は
  四国のページ（shikoku/img、長辺1280px）から、高松駅（2025-09・2026-09）、瓦町・丸亀町のアーケード（2025-09、Nikon）、
  うどんバカ一代（2025-04-01・2026-09-14。釜バターうどんは縦の写真を4:3の横に切り抜き、天ぷらの棚は人の顔が入らないように左を切った）は写真アプリから。玉藻公園・四国村・屋島・赤灯台は Wikimedia Commons
  （<スポットのid>-w<番号>.jpg。一覧は scripts/takamatsu_web_photos.json）
- オーナーが行った場所（栗林公園・シンボルタワー・めりけんや）の文章は、四国のページ（shikoku/js/data.js）の一人称を生かしている（回数は書かない）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/takamatsu"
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


WEB = json.load(open(f"{R}/scripts/takamatsu_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    eki=own("eki", 3),
    bakaichi=own("bakaichi", 4),
    tamamo=W("tamamo"),
    symboltower=own("symboltower", 7),
    ritsurin=own("ritsurin", 10),
    shikokumura=W("shikokumura"),
    yashima=W("yashima"),
    machi=own("machi", 5),
    setoshirube=W("setoshirube"),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
MK = "https://www.my-kagawa.jp"
RG = f"{MK}/ritsuringarden/feature/ritsuringarden"
KB = "https://www.kotoden.co.jp/publichtm/bus/new/2026/yashima_shuttle7.18"
U = dict(
    ritsurin=f"{RG}/guide", ritsurin_food=f"{RG}/foods", ritsurin_boat=f"{RG}/wasen", ritsurin_access=f"{RG}/access",
    ritsurin_en="https://www.my-kagawa.jp/en/ritsurin/",
    tamamo=f"{MK}/point/285", yashimaru=f"{MK}/point/4144",
    shuttle=f"{KB}/index.html", shuttle_time=f"{KB}/img/image.jpg", shuttle_map=f"{KB}/img/image5.jpg", shuttle_fare=f"{KB}/img/yashimashuttlefare.pdf",
    skm="https://www.shikokumura.or.jp/information/", skm_access="https://www.shikokumura.or.jp/access/",
    waraya="https://www.shikokumura.or.jp/guide/facilities/shikokumura-waraya-udon/",
    tower="https://maripla.jp/space/", merikenya="https://merikenya.com/index.php/merikenyashop",
    bakaichi="http://www.udonbakaichidai.co.jp/company.html", bakaichi_rule="http://www.udonbakaichidai.co.jp/original3.html",
    bakaichi_mk="https://www.my-kagawa.jp/udon/570",
    ikkaku="https://www.ikkaku.co.jp/shop-area-takamatsu.html", ikkaku_cal="https://www.ikkaku.co.jp/timetable.pdf",
    busshozan="https://busshozan.com/",
    port="https://www.pref.kagawa.lg.jp/takamatsukokanri/port_takamatsu/kaisou1st2.html",
    icoca="https://www.jr-odekake.net/icoca/pdf/area_icoca.pdf", jrs_icoca="https://www.jr-shikoku.co.jp/icoca/icoca03-area.html",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s3812.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s3806.html",
    shikoku="../shikoku/", naoshima="../naoshima/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("ことでん 高松築港→花園（木曜・土曜）", q("高松築港", "花園(香川県)", D1, "09:35"), "長尾線 9:43→9:52、10:08→10:16、10:32→10:40、IC 250円。12/5（土）も同じ"),
    ("ことでん 花園→栗林公園（木曜・土曜）", q("花園(香川県)", "栗林公園", D1, "10:25"), "瓦町で琴平線に乗り換え 10:39→10:52、11:03→11:22、11:27→11:37、IC 250円。12/5（土）も同じ"),
    ("手打十段 うどんバカ一代（公式・店舗紹介）", U["bakaichi"], "高松市多賀町1-6-7、087-862-4705。6時〜18時、年中無休（元旦だけ休み）、12月31日6時〜16時・1月2日10時〜16時。人気1位は釜バターうどん。セルフ。お品書き（令和8年7月18日更新）釜バターうどん 小590円・中730円・大890円、かけうどん小380円"),
    ("うどんバカ一代 バカイチルール（公式）", U["bakaichi_rule"], "並ぶ→トレーを取って注文→水→うどんを受け取る→トッピング→会計→席。お昼の時間帯は混雑"),
    ("手打十段 うどんバカ一代（香川県観光協会）", U["bakaichi_mk"], "6:00〜18:00、無休（元旦だけ休み）、42席、駐車場45台。元祖釜バターうどん。茹でてから10分以上経ったうどんは出さない。支払い方法の記載なし"),
    ("めりけんや 店舗一覧（公式）", U["merikenya"], "香川県のほか、大阪府（吹田市）・東京都（豊島区・台東区）・神奈川県（川崎市）にも店舗"),
    ("ことでん 高松築港→栗林公園（木曜・土曜）", q("高松築港", "栗林公園", D1, "09:15"), "琴平線 毎時0・15・30・45分発、7分、IC 250円（10:15→10:22、10:45→10:52）。12/5（土）も同じ"),
    ("JR 栗林公園北口→屋島（木曜・土曜）", q("栗林公園北口", "屋島", D1, "12:40"), "高徳線 12:48→12:58、13:48→13:58、14:21→14:31、IC 280円。12/5（土）も同じ"),
    ("ことでん 琴電屋島→瓦町（木曜・土曜）", q("琴電屋島", "瓦町", D1, "17:03"), "志度線 17:09→17:25、17:33→17:49、18:45→19:01、19:09→19:25、16分、IC 320円。12/5（土）も同じ"),
    ("ことでん 瓦町→高松築港", q("瓦町", "高松築港", D1, "20:00"), "20:07→20:11（長尾線）、20:08→20:13（琴平線）、IC 230円。12/4（金）20:53・20:55発もあり"),
    ("JR 屋島→高松（参考）", q("屋島", "高松(香川県)", D1, "17:10"), "高徳線 17:22→17:37、17:44→18:01、280円"),
    ("屋島山上シャトルバス 時刻表（2026年7月18日改正）", U["shuttle_time"],
     "毎日：JR屋島駅9:29・10:41・11:53・13:53・15:05・16:17発（琴電屋島は8分後、四國村は10分後）→山上9:47・10:59・12:11・14:11・15:23・16:35。"
     "山上発10:06・11:18・13:18・14:30・15:42・16:54（琴電屋島17:02、JR屋島17:11）。"
     "金・土・祝前日（やしまーる休館日は運休）：琴電屋島18:01・18:49・19:41・20:29発、山上発18:30・19:20・20:10・21:06（琴電屋島18:38・19:28・20:18・21:14）。"
     "土日祝・夏休み・冬休み（12/25〜1/7）：高松駅⑦のりば9:43・11:13・14:03・17:12発、山上発10:29・12:06・15:18・19:44（高松駅11:00・12:37・15:49・20:15）"),
    ("屋島山上シャトルバス（高松駅直通便）", U["shuttle"], "運行日 土曜・日曜・祝日、夏休み（7/18〜8/31）、冬休み（12/25〜1/7）。1日4往復"),
    ("屋島山上シャトルバス 運賃表（2026年7月18日改定）", U["shuttle_fare"], "JR屋島駅・琴電屋島・四國村→屋島山上 200円、高松駅→屋島山上 600円"),
    ("屋島の観光マップ（ことでんバスのページ）", U["shuttle_map"], "獅子の霊巌・やしまーる・屋島寺（84番札所）・屋嶋城。新屋島水族館は2027年春ごろリニューアルオープン予定。ボランティアガイド詰所は土日10〜15時（夏季・冬季休業あり）"),
    ("やしまーる（香川県観光協会）", U["yashimaru"], "9:00〜17:00（金曜・土曜・祝前日は21:00まで）、火曜休み（祝日なら翌平日）、無料（パノラマアート作品は高校生以上1,000円）"),
    ("栗林公園 利用案内（公式）", U["ritsurin"], "年中無休。開園 12月・1月7:00〜17:00、2月7:00〜17:30、3月6:30〜18:00、4・5月5:30〜18:30、6〜8月5:30〜19:00、9月5:30〜18:30、10月6:00〜17:30、11月6:30〜17:00。大人500円・小人170円。1/1・3/16・12/3は無料。コインロッカー東門30・北門6（200〜400円）。英語の定時ガイド 毎月第1・2日曜（7・8月を除く）10:30"),
    ("栗林公園 お土産・休憩・お食事処（公式）", U["ritsurin_food"], "掬月亭 9:00〜16:30（受付16:00）、抹茶付き大人800円。吹上亭8:30〜17:00（本場讃岐うどん・焼きだんご）、小松亭9:00〜16:30（不定休）。Café de Ritsurin 10:00〜16:00・月曜休み。花園亭 朝粥7:00〜10:00（LO9:30・要予約）1,300円〜"),
    ("栗林公園 南湖周遊和船（公式）", U["ritsurin_boat"], "大人850円・小人420円、約30分、定員6名。当日券は8:30から乗船券売場。予約は利用月の前月1日から前日まで（電話087-833-7413・ホームページ）"),
    ("栗林公園 アクセス（公式）", U["ritsurin_access"], "JR栗林公園北口駅から徒歩3分、ことでん栗林公園駅から徒歩7分"),
    ("玉藻公園（香川県観光協会）", U["tamamo"], "西門 12・1月7:00〜17:00、2月7:00〜17:30、3月6:30〜18:00、4・5月5:30〜18:30、6〜8月5:30〜19:00、9月5:30〜18:30、10月6:00〜17:30、11月6:30〜17:00。東門 10〜3月8:30〜17:00、4〜9月7:00〜18:00。休み12/29〜31。入園料300円、鯛のエサやり100円。JR高松駅から徒歩約3分、ことでん築港駅からすぐ"),
    ("四国村ミウゼアム 入村案内（公式）", U["skm"], "9:30〜17:00（入村受付16:30まで）、火曜休み（祝休日なら翌日）。大人2,200円、大学生1,000円、高校・中学生600円、小学生以下無料。現金・クレジットカード・電子マネー・コード決済"),
    ("四国村ミウゼアム アクセス（公式）", U["skm_access"], "ことでん志度線 琴電屋島駅から徒歩5分、JR屋島駅から徒歩10分。屋島山上シャトルバス「四國村」バス停から徒歩すぐ、山上まで約8分"),
    ("ざいごうどん 本家わら家（四国村）", U["waraya"], "9:30〜17:30（ラストオーダー17:00）、年中無休（臨時休業・時間短縮あり）。江戸末期の茅葺きの農家"),
    ("高松シンボルタワー 展望スペース（マリタイムプラザ高松）", U["tower"], "タワー棟29階、入場無料、10:00〜20:00。休業日も29階エレベーターホールから西側が見られる。ホール棟8階屋上広場も無料（悪天候・強風の日は閉鎖）"),
    ("めりけんや 高松駅前店（公式）", U["merikenya"], "高松市西の丸町6-20、全日7:00〜20:00"),
    ("骨付鳥 一鶴 営業案内（2026年11月17日現在）", U["ikkaku_cal"], "高松店（鍛冶屋町4-11、087-823-3711）：平日17〜23時、土日祝11〜23時。定休日 11/10・17・24、12/1・8・15（火）、12/21（月）・12/31は休業。ラストオーダーは閉店30分前。緑の期間（土日祝・年末年始）は予約を受けず来店順"),
    ("仏生山温泉 天平湯（公式）", U["busshozan"], "平日11:00〜24:00、土日祝9:00〜24:00、最終受付23:00、火曜休み（祝日なら翌日）、大人700円。ことでん仏生山駅から東へ徒歩10分。タトゥーについての記載なし"),
    ("赤灯台（香川県 高松港管理事務所）", U["port"], "サンポート高松のシンボルの赤灯台、愛称「せとしるべ」は世界初のガラス灯台"),
    ("ICOCAの相互利用他社等一覧（2026年3月14日時点）", U["icoca"], "ICOCAエリアに四国旅客鉄道・高松琴平電気鉄道・ことでんバスが入っている"),
    ("JR四国 ICOCAのご利用可能エリア", U["jrs_icoca"], "高松〜屋島駅間は表記の駅のみ利用可。地図に栗林公園北口・栗林・屋島"),
    ("日の入り（高松）12月", U["sun_dec"], "12/1 16:54、12/15 16:55、12/31 17:04"),
    ("日の入り（高松）6月", U["sun_jun"], "6/1 19:11、6/15 19:17、6/30 19:20"),
]]

SHUTTLE = link("timetable", "屋島山上シャトルバス（時刻表・運賃）", "Yashima summit shuttle bus (timetable, Japanese)", U["shuttle"])
KOTODEN = link("timetable", "ことでん 乗換検索", "Kotoden route search (Japanese)", "https://www.kotoden.co.jp/publichtm/kotoden/new/2019/gkensaku/index.html")

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_TUE = notice(
    "火曜は休みが重なります", "Tuesdays: several places close",
    "四国村ミウゼアム・やしまーる（屋島山上）・仏生山温泉は火曜が休み（祝日なら翌日など）。一鶴 高松店も火曜が定休日の週が多いです。火曜は四国村を外して、栗林公園をゆっくり回るのがおすすめです。",
    "Shikoku-mura, Yashimaru on Yashima and Busshozan Onsen close on Tuesdays (the next day if Tuesday is a holiday), and Ikkaku’s Takamatsu branch is usually closed on Tuesdays too. On a Tuesday, skip Shikoku-mura and take your time in Ritsurin Garden instead.",
    U["skm"])
N_NEWYEAR = notice(
    "年末の休み", "Year-end closures",
    "玉藻公園は12月29〜31日が休み。一鶴 高松店は12月31日が休業で、年末年始は予約を受けず来店順です。栗林公園は年中無休、元日は入園無料。",
    "Tamamo Park closes 29–31 December. Ikkaku’s Takamatsu branch is closed on 31 December and takes no bookings over New Year. Ritsurin Garden is open every day and free on 1 January.",
    U["tamamo"], start="2026-12-15", to="2027-01-04")
N_NIGHT = notice(
    "夜のバスは金・土・祝前日だけ", "Evening buses: Fri, Sat and before holidays only",
    "屋島山上から夜に下りるバス（山上発18:30・19:20・20:10・21:06）は、金曜・土曜・祝前日だけ走ります（やしまーるの休館日は運休）。ほかの曜日は「9時ごろに出発」のコースで、16:54の最終バスまでに下りてください。",
    "Evening buses down from the summit (18:30, 19:20, 20:10, 21:06) run only on Fridays, Saturdays and days before holidays (not when Yashimaru is closed). On other days use the “Leave around 9” course and be on the 16:54 bus.",
    U["shuttle"])
N_FREE = notice(
    "12月3日は入園無料", "Free entry on 3 December",
    "香川県民の日（12月3日）・元日・開園記念日（3月16日）は、栗林公園の入園料が無料です。",
    "Ritsurin Garden is free on Kagawa Prefecture Day (3 December), New Year’s Day and its founding day (16 March).",
    U["ritsurin"], start="2026-11-29", to="2026-12-03")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    eki=dict(
        name=T("高松駅（出発）", "Takamatsu Station (start)"), kind=T("駅・港（JR、ことでん高松築港駅、島への船）", "Station and port (JR, Kotoden Takamatsu-Chikko, island ferries)"),
        blurb=T("駅のまわりに、うどん屋、海の水を引いたお堀のお城の跡、29階の無料の展望スペース、島への船の乗り場が、歩いて5分ほどでまとまっています。",
                "Around the station, within about five minutes’ walk: an udon shop, a castle whose moats are filled from the sea, a free 29th-floor viewing floor and the ferries to the islands."),
        lat=34.35050, lng=134.04660,
        body=T("・このマップは、高松駅のまわりのホテルに泊まって、9時ごろに出る1日です。駅前から高松港（直島などへの船）までは歩いて5分。直島の1日は別のマップにあります。\n"
               "・JR（高松〜栗林公園北口〜屋島）、ことでんの電車とバスは、交通系ICカード（ICOCA・Suica など）で乗れます。屋島山上へのシャトルバスもことでんバスです。\n"
               "・ことでん（高松琴平電気鉄道）の高松築港駅は、玉藻公園のお堀のすぐ横。栗林公園へも、屋島のふもとへも、瓦町（夜の繁華街）へも、ことでんが便利です。\n"
               "・火曜は四国村・やしまーる・一鶴が休みになりやすいので、行く日を選べるなら火曜以外に。\n"
               "・高松駅で乗り換えまで時間がないときは、駅のすぐ東の「めりけんや 高松駅前店」（毎日7:00〜20:00、セルフ）が便利です。大阪・東京・神奈川にも店があるので、時間のある日は、このマップのうどんバカ一代へ。\n"
               "・写真は2025年9月と2026年9月。",
               "• This map is a day from a hotel near Takamatsu Station, leaving around 9. Takamatsu Port, with ferries to Naoshima and other islands, is five minutes’ walk away; Naoshima has its own map.\n"
               "• JR (Takamatsu – Ritsurin-koen Kitaguchi – Yashima) and Kotoden trains and buses all take IC cards such as ICOCA and Suica. The shuttle bus up Yashima is a Kotoden bus too.\n"
               "• Kotoden’s Takamatsu-Chikko Station is right beside the moat of Tamamo Park. Kotoden is the easy way to Ritsurin Garden, to the foot of Yashima and to Kawaramachi, the evening district.\n"
               "• Shikoku-mura, Yashimaru and Ikkaku tend to close on Tuesdays, so pick another day if you can.\n"
               "• Short on time while changing trains at Takamatsu Station? Merikenya Takamatsu Ekimae, just east of the station (daily 7:00–20:00, self-service), is handy. It also has branches in Osaka, Tokyo and Kanagawa, so on a day with time, go to Udon Baka Ichidai on this map instead.\n"
               "• Photos from September 2025 and September 2026."),
        gmaps=[gm("JR高松駅", "JR Takamatsu Station", 34.35050, 134.04660, "JR高松駅"),
               gm("ことでん 高松築港駅", "Kotoden Takamatsu-Chikko Station", 34.35073, 134.04949, "高松築港駅")],
        links=[KOTODEN, link("official", "めりけんや（店舗一覧）", "Merikenya shops (Japanese)", U["merikenya"]), link("info", "JR四国 ICカードが使える駅", "JR Shikoku IC card stations (Japanese)", U["jrs_icoca"]), link("info", "ICOCAが使える会社の一覧（PDF）", "Where ICOCA works (PDF, Japanese)", U["icoca"])],
        notices=[N_TUE],
        rows=[],
        tip=T("ICカードはJR四国のICOCAエリアのページ（高松〜屋島間は栗林公園北口・栗林・屋島だけ）と、JR西日本のICOCAの約款の「相互利用他社等一覧」（2026年3月14日時点）で確かめました。", "IC card coverage checked on JR Shikoku’s ICOCA area page (between Takamatsu and Yashima only Ritsurin-koen Kitaguchi, Ritsurin and Yashima) and JR West’s list of ICOCA partner operators (as of 14 March 2026).")),

    bakaichi=dict(
        name=T("手打十段 うどんバカ一代（うどんばかいちだい）", "Udon Baka Ichidai"), kind=T("さぬきうどん（セルフ）・朝6時から", "Sanuki udon (self-service), from 6 am"),
        blurb=T("ことでん花園駅から歩いて5分。いちばん人気は、ゆでたての麺にバターをのせた「釜バターうどん」。朝6時から開いています。",
                "Five minutes’ walk from Kotoden Hanazono Station. The favourite here is kama-butter udon: freshly boiled noodles topped with butter. Open from 6 am."),
        lat=34.33676, lng=134.05861,
        body=T("高松で朝に食べに行くうどん屋です。釜バターうどんは、ゆでたての熱い麺にバターと生卵、黒こしょう（写真の1枚目）。\n\n"
               "・6:00〜18:00、年中無休（元日だけ休み。12月31日は6:00〜16:00、1月2日は10:00〜16:00）。お昼どきは混むので、朝か午前中が楽です。\n"
               "・セルフのお店です。並んでトレーを取り、店の人に注文→水を入れる→うどんを受け取る→天ぷらなどを取る→会計→席へ、の順番。ゆでてから10分以上たったうどんは出さないそうです（香川県観光協会）。\n"
               "・お品書き（2026年7月18日更新）では、釜バターうどん 小590円・中730円・大890円、かけうどん小380円。支払い方法は公式に書かれていません（要確認。現金を持っていくと安心です）。\n"
               "・ことでん長尾線の花園駅から歩いて5分、瓦町駅から12分ほど。高松築港駅から花園駅までは8〜9分（250円）。\n"
               "・写真は2025年4月と2026年9月、どちらも朝。",
               "This is where I go for udon in the morning in Takamatsu. Kama-butter udon is hot, freshly boiled noodles with butter, a raw egg and black pepper (first photo).\n\n"
               "• 6:00–18:00, open every day except New Year’s Day (31 Dec 6:00–16:00, 2 Jan 10:00–16:00). It gets busy at lunchtime, so morning is easier.\n"
               "• It’s self-service: queue and take a tray, order from the staff, get water, collect your udon, add tempura or toppings, pay, then sit down. According to the Kagawa Tourism Association they never serve noodles more than 10 minutes after boiling.\n"
               "• On the menu (updated 18 July 2026): kama-butter udon ¥590 small, ¥730 medium, ¥890 large; kake udon ¥380 small. Payment methods aren’t listed officially (please check; bring cash to be safe).\n"
               "• Five minutes’ walk from Hanazono Station on the Kotoden Nagao Line, about 12 from Kawaramachi. Takamatsu-Chikko to Hanazono takes 8–9 minutes (¥250).\n"
               "• Photos from April 2025 and September 2026, both in the morning."),
        gmaps=[gm("手打十段 うどんバカ一代", "Udon Baka Ichidai", 34.33676, 134.05861, "手打十段 うどんバカ一代"),
               gm("ことでん 花園駅", "Kotoden Hanazono Station", 34.33416, 134.05943, "花園駅 高松")],
        links=[link("official", "うどんバカ一代（店舗紹介・お品書き）", "Udon Baka Ichidai (shop and menu, Japanese)", U["bakaichi"]),
               link("info", "うどんバカ一代（香川県観光協会）", "Udon Baka Ichidai (Kagawa tourism site, Japanese)", U["bakaichi_mk"]), KOTODEN],
        rows=[row("hours", "6:00〜18:00（12/31は16:00まで、1/2は10:00〜16:00）", "6:00–18:00 (31 Dec to 16:00; 2 Jan 10:00–16:00)"),
              row("closed", "1月1日だけ", "1 January only"),
              row("fee", "釜バターうどん 小590円", "Kama-butter udon ¥590 (small)"),
              row("pay", "公式に記載なし（要確認）", "Not listed officially (please check)")],
        tip=T("時間・休み・値段は店の公式サイトと香川県観光協会の公式サイトで確かめました（2026年11月29日）。歩く時間は地図の距離からの目安です。",
              "Hours, closing days and prices from the shop’s website and the Kagawa Tourism Association (29 November 2026). Walking times are estimates from map distances.")),

    tamamo=dict(
        name=T("玉藻公園（たまもこうえん）・高松城跡", "Tamamo Park (Takamatsu Castle ruins)"), kind=T("城跡・庭園", "Castle ruins and garden"),
        blurb=T("海のすぐそばに建てられた「水城（みずじろ）」。お堀には今も瀬戸内海の海水が引きこまれ、鯛が泳いでいます。",
                "A “water castle” built right by the sea. Its moats are still fed with seawater from the Inland Sea, and sea bream swim in them."),
        lat=34.35050, lng=134.05130,
        body=T("・天守は残っていませんが、江戸時代の月見櫓（つきみやぐら）と艮櫓（うしとらやぐら）、石垣、お堀が残っています。松の庭に囲まれた大正時代の御殿、披雲閣（ひうんかく）も見どころです。\n"
               "・お堀の鯛にエサをやれます（100円、くじ付き）。お堀の横を、ことでんの電車が走っていきます。\n"
               "・西門の開門は季節で変わり、12・1月は7:00〜17:00、2月は7:00〜17:30、3月は6:30〜18:00、4・5月は5:30〜18:30、6〜8月は5:30〜19:00、9月は5:30〜18:30、10月は6:00〜17:30、11月は6:30〜17:00。東門は10〜3月が8:30〜17:00、4〜9月が7:00〜18:00。休みは12月29〜31日。入園料300円。\n"
               "・JR高松駅から歩いて3分（西門）、ことでん高松築港駅のすぐ横。ひと回りして45分〜1時間。写真はほかの方の写真をお借りしています（撮影者とライセンスは各写真に）。",
               "• The keep is gone, but the Edo-period Tsukimi and Ushitora turrets, stone walls and moats survive, along with Hiunkaku, a Taisho-era residence set in a pine garden.\n"
               "• You can feed the sea bream in the moat (¥100, with a lucky-draw slip). Kotoden trains run right alongside the moat.\n"
               "• The west gate’s hours change with the season: Dec–Jan 7:00–17:00, Feb 7:00–17:30, Mar 6:30–18:00, Apr–May 5:30–18:30, Jun–Aug 5:30–19:00, Sep 5:30–18:30, Oct 6:00–17:30, Nov 6:30–17:00. The east gate opens 8:30–17:00 (Oct–Mar) and 7:00–18:00 (Apr–Sep). Closed 29–31 December. Admission ¥300.\n"
               "• Three minutes’ walk from JR Takamatsu Station (west gate), right beside Kotoden Takamatsu-Chikko. Allow 45 minutes to an hour. Photos by other photographers (credited on each photo)."),
        gmaps=[gm("玉藻公園 西門", "Tamamo Park (west gate)", 34.35000, 134.04930, "玉藻公園 西門")],
        links=[link("info", "玉藻公園（香川県観光協会）", "Tamamo Park (Kagawa tourism site, Japanese)", U["tamamo"])],
        notices=[N_NEWYEAR],
        rows=[row("hours", "西門 12・1月7:00〜17:00（季節で変わる）", "West gate Dec–Jan 7:00–17:00 (changes by season)"),
              row("fee", "300円", "¥300"),
              row("closed", "12月29〜31日", "29–31 Dec")],
        tip=T("時間・料金は香川県観光協会の公式サイト（うどん県旅ネット）で確かめました。", "Hours and fees from the Kagawa Tourism Association’s official site.")),

    symboltower=dict(
        name=T("高松シンボルタワーの展望スペース（29階）", "Takamatsu Symbol Tower viewing floor (29F)"), kind=T("無料の展望スペース", "Free viewing floor"),
        blurb=T("駅のすぐ横に立つ、四国でいちばん高いビル。29階の展望スペースは無料で、だれでも入れます。",
                "The tallest building in Shikoku, right next to the station. The 29th-floor viewing floor is free and open to anyone."),
        lat=34.35275, lng=134.04650,
        body=T("北側の窓からは、高松港と、女木島（めぎじま）・男木島（おぎじま）、その先の瀬戸内海の島々が見えます。フェリーが港を出入りするのを上から眺められます。東には屋島の平らな山、南には高松の街と玉藻公園の緑。窓ぎわにカウンター席があるので、座ってゆっくりできます。\n\n"
               "・10:00〜20:00、無料。休業日でも、29階のエレベーターホールから西側の景色は見られます。ホール棟8階の屋上広場も無料です（天気の悪い日・風の強い日は閉鎖）。\n"
               "・展望スペースの中は飲食禁止です。JR高松駅から歩いて約3分、タワー棟のエレベーターで29階へ。\n"
               "・写真は2023年8月6日の昼すぎ。晴れた日は海の色がきれいです。",
               "From the north windows you see Takamatsu Port, the islands of Megijima and Ogijima and the Inland Sea beyond, with ferries coming and going below. To the east is the flat top of Yashima, to the south the city and the green of Tamamo Park. There are counter seats along the windows, so you can sit and take your time.\n\n"
               "• 10:00–20:00, free. Even on days it is closed, you can see the western view from the 29th-floor lift lobby. The 8th-floor rooftop of the hall building is free too (closed in bad weather or strong wind).\n"
               "• No food or drink on the viewing floor. About 3 minutes’ walk from JR Takamatsu Station; take the tower lift to the 29th floor.\n"
               "• Photos from the early afternoon of 6 August 2023. On a clear day the sea is a beautiful colour."),
        gmaps=[gm("高松シンボルタワー", "Takamatsu Symbol Tower", 34.35275, 134.04650, "高松シンボルタワー")],
        links=[link("official", "展望スペース（マリタイムプラザ高松）", "Viewing floor (Maritime Plaza Takamatsu, Japanese)", U["tower"])],
        rows=[row("hours", "10:00〜20:00", "10:00–20:00"), row("fee", "無料", "Free")],
        tip=T("時間はマリタイムプラザ高松の公式サイトで確かめました。", "Hours from the Maritime Plaza Takamatsu website.")),

    ritsurin=dict(
        name=T("栗林公園（りつりんこうえん）", "Ritsurin Garden"), kind=T("大名庭園（国の特別名勝）", "Feudal lord’s garden (Special Place of Scenic Beauty)"),
        blurb=T("紫雲山（しうんざん）を背にした、江戸時代の大名庭園。池と築山、松の間を歩くと、場所ごとに景色が変わります。",
                "An Edo-period lord’s garden backed by Mt Shiun. Walk between the ponds, hills and pines and the view changes at every turn."),
        lat=34.32950, lng=134.04393,
        body=T("朱色の偃月橋（えんげつきょう）と、池に面した茶室の掬月亭（きくげつてい）がとくにきれいです。写真は2025年4月1日、桜の季節です。\n\n"
               "・掬月亭のお茶席は9:00〜16:30（受付16:00まで）、抹茶とお菓子で大人800円。池を目の前に座れます。\n"
               "・南湖を和船でめぐる舟遊び（約30分、大人850円、定員6名）。当日券は8:30から乗船券売場で。前の月の1日から前日まで、電話かホームページで予約できます。\n"
               "・園内でお昼なら、偃月橋を渡ったところの吹上亭（ふきあげてい、8:30〜17:00）で讃岐うどん。商工奨励館のCafé de Ritsurin（10:00〜16:00、月曜休み）もあります。\n"
               "・開園は日の出から日没ごろまで。12・1月は7:00〜17:00、2月は7:00〜17:30、3月は6:30〜18:00、4・5月は5:30〜18:30、6〜8月は5:30〜19:00、9月は5:30〜18:30、10月は6:00〜17:30、11月は6:30〜17:00。年中無休。入園料は大人500円・小中学生170円。\n"
               "・毎月第1・第2日曜日（7・8月を除く）の10:30から、英語の定時ガイド（約60分）があります。\n"
               "・荷物は東門（30個）と北門（6個）のコインロッカーへ（200〜400円）。ことでん栗林公園駅から東門まで歩いて7分、北門からJR栗林公園北口駅まで3分。",
               "The vermilion Engetsu Bridge and Kikugetsu-tei, the tea house on the pond, are especially beautiful. Photos from 1 April 2025, in cherry-blossom season.\n\n"
               "• Tea at Kikugetsu-tei 9:00–16:30 (last entry 16:00): matcha and a sweet for ¥800, sitting right over the pond.\n"
               "• A wooden boat takes you round the South Lake (about 30 min, ¥850, six people per boat). Same-day tickets from 8:30 at the boat ticket office; bookings by phone or online from the 1st of the previous month until the day before.\n"
               "• For lunch in the garden, Fukiage-tei across Engetsu Bridge (8:30–17:00) serves Sanuki udon. Café de Ritsurin in the Shoko Shoreikan (10:00–16:00, closed Mondays) is another option.\n"
               "• Open roughly sunrise to sunset: Dec–Jan 7:00–17:00, Feb 7:00–17:30, Mar 6:30–18:00, Apr–May 5:30–18:30, Jun–Aug 5:30–19:00, Sep 5:30–18:30, Oct 6:00–17:30, Nov 6:30–17:00. Open every day. ¥500 (school-age children ¥170).\n"
               "• Free English guided walks (about 60 min) leave at 10:30 on the first and second Sunday of each month (not July or August).\n"
               "• Coin lockers at the East Gate (30) and North Gate (6), ¥200–400. Seven minutes’ walk from Kotoden Ritsurin-koen Station to the East Gate; three minutes from the North Gate to JR Ritsurin-koen Kitaguchi."),
        gmaps=[gm("栗林公園 東門", "Ritsurin Garden (East Gate)", 34.32930, 134.04620, "栗林公園 東門"),
               gm("JR栗林公園北口駅", "JR Ritsurin-koen Kitaguchi Station", 34.33403, 134.04169, "栗林公園北口駅")],
        links=[link("official", "栗林公園 利用案内", "Ritsurin Garden (official)", U["ritsurin"], U["ritsurin_en"]),
               link("official", "南湖周遊和船（予約）", "Boat ride (booking, Japanese)", U["ritsurin_boat"]),
               link("official", "園内のお茶席・食事処", "Tea houses and food (Japanese)", U["ritsurin_food"])],
        notices=[N_FREE],
        rows=[row("hours", "12・1月7:00〜17:00（季節で変わる）", "Dec–Jan 7:00–17:00 (changes by season)"),
              row("fee", "大人500円・小中学生170円", "¥500 (children ¥170)")],
        tip=T("時間・料金・お茶席・和船は栗林公園の公式サイト（香川県観光協会）で確かめました。", "Hours, fees, tea and boat details from Ritsurin Garden’s official site.")),

    shikokumura=dict(
        name=T("四国村ミウゼアムと、わら家のうどん", "Shikoku-mura Museum and Waraya udon"), kind=T("野外博物館・うどん", "Open-air museum and udon"),
        caution=T("火曜休み・入村は16:30まで", "Closed Tue; last entry 16:30"),
        blurb=T("屋島のふもとの斜面に、四国の4県から移した古い民家や蔵が並ぶ野外博物館。入口の茅葺きの農家「わら家」で、うどんのお昼を。",
                "An open-air museum on the slopes at the foot of Yashima, with old farmhouses and storehouses moved here from all four prefectures of Shikoku. Have udon for lunch at Waraya, a thatched farmhouse by the entrance."),
        lat=34.34509, lng=134.10960,
        body=T("・四国村ミウゼアムは、四国の4県から移築して復元した33棟の建物が、林の中の坂道に沿って並びます。石段と坂が多いので、歩きやすい靴で。ひと回り1時間〜1時間半。\n"
               "・9:30〜17:00（入村受付は16:30まで）、火曜休み（祝休日なら翌日）。大人2,200円、大学生1,000円、高校・中学生600円、小学生以下無料。現金のほか、クレジットカード・電子マネー・コード決済も使えます。\n"
               "・ざいごうどん 本家わら家は、江戸時代末期の茅葺きの農家を使ったうどん屋で、9:30〜17:30（ラストオーダー17:00）、年中無休。四国村と同じ駐車場のところにあります。\n"
               "・JR屋島駅から歩いて10分、ことでん琴電屋島駅から5分。山上へのシャトルバスは「四國村」バス停から乗れます（山上まで8分、200円）。\n"
               "・写真はほかの方の写真をお借りしています（撮影者とライセンスは各写真に）。",
               "• Shikoku-mura Museum has 33 buildings moved here from the four prefectures of Shikoku and rebuilt along woodland paths. There are lots of stone steps and slopes, so wear good shoes. Allow 1 to 1½ hours.\n"
               "• 9:30–17:00 (last entry 16:30), closed Tuesdays (the next day if Tuesday is a holiday). Adults ¥2,200, university students ¥1,000, high and junior high ¥600, younger children free. Cash, cards, e-money and QR payments are all accepted.\n"
               "• Zaigo Udon Honke Waraya is an udon restaurant in a thatched farmhouse from the late Edo period: 9:30–17:30 (last order 17:00), open every day. It shares its car park with the museum.\n"
               "• Ten minutes’ walk from JR Yashima Station, five from Kotoden-Yashima. The shuttle bus up the mountain stops at “Shikoku-mura” (8 minutes to the top, ¥200).\n"
               "• Photos by other photographers (credited on each photo)."),
        gmaps=[gm("四国村ミウゼアム", "Shikoku-mura Museum", 34.34509, 134.10960, "四国村ミウゼアム"),
               gm("ざいごうどん 本家わら家", "Waraya udon", 34.34376, 134.10824, "ざいごうどん 本家わら家")],
        links=[link("official", "四国村ミウゼアム 入村案内", "Shikoku-mura Museum (visitor info)", U["skm"]),
               link("official", "ざいごうどん 本家わら家", "Waraya udon (Japanese)", U["waraya"]), SHUTTLE],
        notices=[N_TUE],
        rows=[row("hours", "9:30〜17:00（入村16:30まで）／わら家9:30〜17:30", "9:30–17:00 (last entry 16:30) / Waraya 9:30–17:30"),
              row("fee", "大人2,200円", "Adults ¥2,200"),
              row("closed", "火曜（祝休日なら翌日）。わら家は年中無休", "Tuesdays (next day after a holiday). Waraya: open daily")],
        tip=T("時間・料金は四国村ミウゼアムの公式サイトで確かめました。", "Hours and fees from the Shikoku-mura Museum website.")),

    yashima=dict(
        name=T("屋島（やしま）山上", "Yashima summit"), kind=T("山上の展望台・札所", "Mountain-top viewpoints and temple"),
        caution=T("平日の最終バス16:54", "Last bus down on weekdays 16:54"),
        blurb=T("高松の東にある、屋根のように平らな形の山。バスで山上に着けば、ほとんど坂のない道で、お寺と海の展望台を回れます。",
                "The flat, roof-shaped mountain east of Takamatsu. Once the bus drops you on top, almost level paths lead to the temple and the sea viewpoints."),
        lat=34.35810, lng=134.09863,
        body=T("・高さは約290m。源氏と平氏が戦った「屋島の戦い」の場所としても知られています。山上のバス停から歩いてすぐの屋島寺（やしまじ）は、四国八十八ヶ所の84番札所。本堂の横に、大きな狸の石像が並ぶ蓑山大明神（みのやまだいみょうじん）があります。宝物館の時間・料金は要確認です。\n"
               "・お寺から西へ歩いて5分ほどの「獅子の霊巌（ししのれいがん）」は、高松の街と瀬戸内海を見下ろす展望台。夕日と夜景でも知られ、素焼きの小さな皿を投げる「かわらけ投げ」ができます。\n"
               "・となりの「やしまーる」は、ガラスの回廊がぐるりと続く建物で、歩きながら景色を眺められます。9:00〜17:00（金・土・祝前日は21:00まで）、火曜休み（祝日なら次の平日）、入館無料（パノラマアートは高校生以上1,000円）。\n"
               "・シャトルバス（200円）は毎日、JR屋島駅9:29・10:41・11:53・13:53・15:05・16:17発（琴電屋島は8分後、四國村は10分後）。山上発は10:06・11:18・13:18・14:30・15:42・16:54で、16:54が平日の最終です。金・土・祝前日だけは夜の便があり、山上発18:30・19:20・20:10・21:06（琴電屋島まで、やしまーるの休館日は運休）。土日祝と冬休み（12/25〜1/7）・夏休みは、高松駅から直通の便も1日4往復あります（600円）。\n"
               "・山上の新屋島水族館は建て替え中で、2027年春ごろに開く予定です。\n"
               "・写真はほかの方の写真をお借りしています（撮影者とライセンスは各写真に）。",
               "• About 290 m high, Yashima is also known as the site of the Battle of Yashima between the Genji and Heike clans. A short walk from the bus stop is Yashima-ji, temple no. 84 of the Shikoku 88-temple pilgrimage, with a row of big stone tanuki at Minoyama Daimyojin beside the main hall. Treasure hall hours and fee: please check.\n"
               "• About five minutes west of the temple, Shishi-no-Reigan looks down on Takamatsu and the Inland Sea. It is known for sunsets and night views, and you can throw small clay plates (kawarake) off the edge for luck.\n"
               "• Next door, Yashimaru is a building with a long glass corridor that curves along the view. 9:00–17:00 (to 21:00 on Fridays, Saturdays and days before holidays), closed Tuesdays (the next weekday after a holiday), free (the panorama artwork is ¥1,000 for high-school age and up).\n"
               "• Shuttle buses (¥200) run daily from JR Yashima Station at 9:29, 10:41, 11:53, 13:53, 15:05 and 16:17 (8 minutes later from Kotoden-Yashima, 10 from Shikoku-mura). Buses down leave the summit at 10:06, 11:18, 13:18, 14:30, 15:42 and 16:54; 16:54 is the last on weekdays. On Fridays, Saturdays and days before holidays only, evening buses leave the summit at 18:30, 19:20, 20:10 and 21:06 for Kotoden-Yashima (not on days Yashimaru is closed). At weekends, on holidays and in the school holidays (including 25 Dec–7 Jan) there are also four direct buses a day to and from Takamatsu Station (¥600).\n"
               "• The New Yashima Aquarium on the summit is being rebuilt and is due to reopen around spring 2027.\n"
               "• Photos by other photographers (credited on each photo)."),
        gmaps=[gm("屋島山上（シャトルバスのバス停）", "Yashima summit (shuttle bus stop)", 34.35710, 134.10010, "屋島山上 バス停"),
               gm("獅子の霊巌", "Shishi-no-Reigan viewpoint", 34.35810, 134.09863, "獅子の霊巌"),
               gm("屋島寺", "Yashima-ji", 34.35668, 134.10132, "屋島寺")],
        links=[SHUTTLE, link("info", "やしまーる（香川県観光協会）", "Yashimaru (Kagawa tourism site, Japanese)", U["yashimaru"]),
               link("info", "屋島の観光マップ（画像）", "Yashima sightseeing map (image, Japanese)", U["shuttle_map"])],
        rows=[row("bus", "JR屋島駅→山上 毎日9:29〜16:17の6本、山上発の最終16:54（金・土・祝前日は21:06）。200円", "JR Yashima → summit: six buses 9:29–16:17 daily; last bus down 16:54 (21:06 Fri, Sat and before holidays). ¥200"),
              row("hours", "やしまーる9:00〜17:00（金・土・祝前日は21:00まで）", "Yashimaru 9:00–17:00 (to 21:00 Fri, Sat and before holidays)"),
              row("closed", "やしまーるは火曜", "Yashimaru: Tuesdays")],
        tip=T("バスはことでんバスの時刻表（2026年7月18日改正）、やしまーるは香川県観光協会の公式サイトで確かめました。屋島寺の公式サイトは見つからず、宝物館は要確認です。",
              "Bus times from Kotoden Bus’s timetable (revised 18 July 2026); Yashimaru from the Kagawa Tourism Association. No official site found for Yashima-ji, so the treasure hall is unconfirmed.")),

    machi=dict(
        name=T("瓦町・丸亀町のアーケード（晩ごはん）", "Kawaramachi and the Marugamemachi arcades (dinner)"), kind=T("繁華街・商店街", "Evening district and shopping arcades"),
        blurb=T("ことでんの瓦町駅のまわりが、高松の夜の中心。ガラスのドームのある丸亀町のアーケードが、駅の近くまで続いています。",
                "The streets around Kotoden’s Kawaramachi Station are the heart of Takamatsu at night, and the Marugamemachi arcades, with their glass dome, run up towards the station."),
        lat=34.34306, lng=134.04876,
        body=T("・香川の名物の骨付鳥（ほねつきどり）なら、骨付鳥 一鶴（いっかく）高松店（鍛冶屋町4-11、瓦町駅から歩いて8分ほど）。2026年11月17日の営業案内では、平日17:00〜23:00、土日祝11:00〜23:00で、ラストオーダーは閉店の30分前。定休日は火曜が多く（月ごとの営業案内で確認を）、12月31日は休業。土日祝と年末年始は予約を受けず、来た順の案内です。\n"
               "・食べたら、丸亀町のアーケードを北へ。ガラスのドームがある丸亀町壱番街の交差点から、高松駅まで歩いて10分ほどです。\n"
               "・温泉で締めるなら、ことでん琴平線で仏生山（ぶっしょうざん）駅へ（瓦町から約15分）。仏生山温泉は駅から歩いて10分、平日11:00〜24:00・土日祝9:00〜24:00（最終受付23:00）、火曜休み、大人700円。公式サイトにタトゥーの決まりは書かれていないので、要確認です。\n"
               "・写真は2025年9月の夜（アーケードと、ことでんの電車）。",
               "• For Kagawa’s famous honetsukidori (roast chicken leg on the bone), go to Ikkaku’s Takamatsu branch (4-11 Kajiyamachi, about 8 minutes’ walk from Kawaramachi Station). Its 17 November 2026 schedule shows weekdays 17:00–23:00 and weekends and holidays 11:00–23:00, last order 30 minutes before closing. It is usually closed on Tuesdays (check the monthly schedule) and closed on 31 December. At weekends and over New Year it takes no bookings: first come, first served.\n"
               "• Afterwards, walk north through the Marugamemachi arcade. From the glass dome at the Marugamemachi Ichibangai crossing it is about 10 minutes to Takamatsu Station.\n"
               "• To end the day in a hot spring, take the Kotoden Kotohira Line to Busshozan (about 15 minutes from Kawaramachi). Busshozan Onsen is 10 minutes’ walk from the station: weekdays 11:00–24:00, weekends and holidays 9:00–24:00 (last entry 23:00), closed Tuesdays, ¥700. Its website says nothing about tattoos, so please check.\n"
               "• Photos from a September 2025 evening (the arcades, and a Kotoden train)."),
        gmaps=[gm("骨付鳥 一鶴 高松店", "Ikkaku Takamatsu", 34.34306, 134.04876, "骨付鳥 一鶴 高松店"),
               gm("ことでん 瓦町駅", "Kotoden Kawaramachi Station", 34.33957, 134.05348, "瓦町駅"),
               gm("丸亀町壱番街（ドーム）", "Marugamemachi Ichibangai (dome)", 34.34573, 134.05025, "高松丸亀町壱番街"),
               gm("仏生山温泉", "Busshozan Onsen", 34.29240, 134.04970, "仏生山温泉")],
        links=[link("official", "一鶴 高松エリアの店舗", "Ikkaku Takamatsu (Japanese)", U["ikkaku"]),
               link("official", "一鶴 今月の営業案内（PDF）", "Ikkaku monthly schedule (PDF, Japanese)", U["ikkaku_cal"]),
               link("official", "仏生山温泉", "Busshozan Onsen (Japanese)", U["busshozan"]), KOTODEN],
        notices=[N_NEWYEAR],
        rows=[row("hours", "一鶴 高松店 平日17:00〜23:00、土日祝11:00〜23:00", "Ikkaku: weekdays 17:00–23:00, weekends 11:00–23:00"),
              row("closed", "一鶴は火曜が多い（月ごとの営業案内で確認）", "Ikkaku: usually Tuesdays (see the monthly schedule)"),
              row("train", "琴電屋島→瓦町 16分・320円", "Kotoden-Yashima → Kawaramachi 16 min, ¥320")],
        tip=T("一鶴は公式サイトの営業案内（2026年11月17日現在）、仏生山温泉は公式サイトで確かめました。歩く時間は地図の距離からの目安です。", "Ikkaku from its official schedule (as of 17 November 2026); Busshozan Onsen from its website. Walking times are estimates from map distances.")),

    setoshirube=dict(
        name=T("赤灯台「せとしるべ」", "The red glass lighthouse (Setoshirube)"), kind=T("港の灯台・夜の散歩", "Harbour lighthouse and an evening walk"),
        blurb=T("サンポートの防波堤の先に立つ、世界初のガラスの灯台。夜は赤く光り、港を出入りする船を見守っています。",
                "At the end of the Sunport breakwater stands the world’s first glass lighthouse. At night it glows red, watching over the ships in and out of the port."),
        lat=34.36148, lng=134.05177,
        body=T("・愛称は「せとしるべ」。地元では赤灯台とも呼ばれています。シンボルタワーの足もとから、海沿いのプロムナードを北へ歩き、玉藻防波堤を先まで行きます。\n"
               "・防波堤の上は風が強い日があります。冬の夜は上着を1枚多めに。\n"
               "・高松駅まで歩いて15〜20分。駅のまわりのホテルなら、ここで1日をしめくくれます。\n"
               "・写真はほかの方の写真をお借りしています（撮影者とライセンスは各写真に）。",
               "• Its nickname is Setoshirube; locals also just call it the red lighthouse. From the foot of Symbol Tower, follow the seafront promenade north and walk out along the Tamamo breakwater to the end.\n"
               "• It can be windy on the breakwater; on winter nights bring an extra layer.\n"
               "• It’s 15–20 minutes’ walk back to Takamatsu Station, a good way to end the day if your hotel is nearby.\n"
               "• Photos by other photographers (credited on each photo)."),
        gmaps=[gm("せとしるべ（赤灯台）", "Setoshirube lighthouse", 34.36148, 134.05177, "せとしるべ 赤灯台 高松")],
        links=[link("info", "玉藻地区の港湾施設（香川県 高松港管理事務所）", "Takamatsu Port facilities (Kagawa Prefecture, Japanese)", U["port"])],
        rows=[row("fee", "無料", "Free")],
        tip=T("灯台のことは香川県 高松港管理事務所のページで確かめました。歩く時間は地図の距離からの目安です。", "Lighthouse details from Kagawa Prefecture’s port office; walking times are estimates from map distances.")),
)

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
LATE = dict(
    file="takamatsu.json", course="late",
    order=["eki", "tamamo", "bakaichi", "ritsurin", "shikokumura", "yashima", "machi", "symboltower", "setoshirube"],
    spots=dict(
        eki=dict(
            pre=T("どの曜日でも回れる1日です（火曜は四国村が休み）。朝は海水のお堀の玉藻公園、ことでんで2駅先のうどんバカ一代で釜バターうどん、それから栗林公園。昼から屋島へ渡って、四国村と山上の展望台。夜は瓦町で骨付鳥、29階の夜景、赤く光る灯台。ホテルの朝ごはんは軽めに。",
                  "A day that works on any day of the week (Shikoku-mura is closed on Tuesdays). Morning: the seawater moats of Tamamo Park, then Kotoden a few stops to Udon Baka Ichidai for kama-butter udon, then Ritsurin Garden. Afternoon: over to Yashima for Shikoku-mura and the summit viewpoints. Evening: chicken in Kawaramachi, the night view from the 29th floor and the glowing red lighthouse. Keep breakfast at the hotel light."),
            time=(DEP, "8:45", "8:45")),
        tamamo=dict(
            pre=T("駅から西門まで歩いて3分。12・1月も7:00から開いています。次のことでん高松築港駅は、お堀のすぐ横です。",
                  "Three minutes’ walk from the station to the west gate, which opens at 7:00 even in winter. Kotoden Takamatsu-Chikko Station, for the next leg, is right by the moat."),
            time=(VIS, "8:50〜9:35", "8:50–9:35")),
        bakaichi=dict(
            pre=T("ことでん長尾線、高松築港9:43発で花園9:52着（250円）、歩いて5分。お昼どきより空いている時間に、早めのお昼のつもりで。",
                  "Kotoden Nagao Line from Takamatsu-Chikko at 9:43 to Hanazono (9:52, ¥250), then 5 minutes on foot. It’s quieter than at lunchtime, so treat it as an early lunch."),
            time=(VIS, "9:57〜10:30", "9:57–10:30")),
        ritsurin=dict(
            pre=T("花園10:39発、瓦町で琴平線に乗り換えて栗林公園駅10:52着（250円）、東門まで歩いて7分。園内を回って北門から出て、JR栗林公園北口12:48発に乗ります。",
                  "From Hanazono at 10:39, change at Kawaramachi to the Kotohira Line for Ritsurin-koen (10:52, ¥250) and walk 7 minutes to the East Gate. Leave by the North Gate for the 12:48 JR train from Ritsurin-koen Kitaguchi."),
            time=(VIS, "11:00〜12:40", "11:00–12:40")),
        shikokumura=dict(
            pre=T("JR栗林公園北口12:48発で屋島12:58着（280円）、歩いて10分。おなかがすいていれば、わら家で軽く。四国村を回ったら、15:15のシャトルバスに「四國村」バス停から乗ります。",
                  "JR from Ritsurin-koen Kitaguchi at 12:48 to Yashima (12:58, ¥280), then 10 minutes on foot. If you’re hungry again, have a light bowl at Waraya. After the museum, catch the 15:15 shuttle bus from the Shikoku-mura stop."),
            time=(VIS, "13:10〜15:10", "13:10–15:10")),
        yashima=dict(
            pre=T("四國村15:15発のシャトルバスで山上15:23着。屋島寺、獅子の霊巌、やしまーるを回ります。12月の日の入りは16時50分台なので、最終バスの前に、傾いた日の差す海が見られます。16:54のバス（平日の最終）で琴電屋島17:02着。",
                  "The 15:15 shuttle from Shikoku-mura reaches the summit at 15:23. Visit Yashima-ji, Shishi-no-Reigan and Yashimaru. In December the sun sets just before 17:00, so you see the sea in low evening light before the bus. Take the 16:54 bus down (the last on weekdays) to Kotoden-Yashima (17:02)."),
            time=(VIS, "15:23〜16:54", "15:23–16:54")),
        machi=dict(
            pre=T("琴電屋島17:09発のことでん志度線で瓦町17:25着（320円）。歩いて一鶴へ。食べたらアーケードを北へ歩いて、駅の方へ戻ります。",
                  "Kotoden Shido Line from Kotoden-Yashima at 17:09 to Kawaramachi (17:25, ¥320) and walk to Ikkaku. After dinner, stroll north through the arcade back towards the station."),
            time=(VIS, "17:35〜19:15", "17:35–19:15")),
        symboltower=dict(
            pre=T("夜は街の明かりと、港を出る船の灯り。展望スペースは20:00までなので、19時台に上がります。",
                  "At night you see the city lights and the lights of ships leaving port. The floor closes at 20:00, so go up before eight."),
            time=(VIS, "19:30〜19:55", "19:30–19:55")),
        setoshirube=dict(
            pre=T("シンボルタワーから海沿いを歩いて15分ほどで防波堤の先へ。灯台を見たら、駅のまわりのホテルへ。",
                  "About 15 minutes along the seafront from Symbol Tower to the end of the breakwater, then back to your hotel."),
            time=(VIS, "20:10〜20:30", "20:10–20:30")),
    ),
)

EARLY = dict(
    file="takamatsu-early.json", course="early",
    order=["eki", "tamamo", "symboltower", "bakaichi", "ritsurin", "shikokumura", "yashima", "machi", "setoshirube"],
    spots=dict(
        eki=dict(
            pre=T("金曜・土曜・祝日の前の日だけの1日です（屋島山上から夜にバスで下りられるのが、この日だけのため）。朝は駅のまわりを回って、ことでんでうどんバカ一代へ。昼は栗林公園。夕方、屋島の山上で瀬戸内海に沈む夕日を見て、街の夜景まで。下りたら瓦町で骨付鳥。",
                  "A day for Fridays, Saturdays and the day before a holiday only (the only days buses come down from the Yashima summit after dark). Morning around the station and Kotoden to Udon Baka Ichidai, Ritsurin Garden at midday, then the sunset over the Inland Sea from the top of Yashima and the city lights after dark. Down the mountain, dinner in Kawaramachi."),
            notices=[N_NIGHT],
            time=(DEP, "9:00", "9:00")),
        tamamo=dict(
            pre=T("駅から西門まで歩いて3分。お堀の鯛にエサをやって、披雲閣の庭へ。", "Three minutes’ walk from the station to the west gate. Feed the sea bream, then wander through the Hiunkaku garden."),
            time=(VIS, "9:05〜9:55", "9:05–9:55")),
        symboltower=dict(
            pre=T("10:00に開きます。玉藻公園から歩いて5分。夕方に屋島から見る景色を、先にこちら側から。見たら、ことでん高松築港駅へ（歩いて5分）。",
                  "Opens at 10:00, five minutes from Tamamo Park. See the view from this side before you look back from Yashima this evening, then walk 5 minutes to Kotoden Takamatsu-Chikko."),
            time=(VIS, "10:00〜10:20", "10:00–10:20")),
        bakaichi=dict(
            pre=T("ことでん長尾線、高松築港10:32発で花園10:40着（250円）、歩いて5分。お昼のいちばん混む時間の前に。",
                  "Kotoden Nagao Line from Takamatsu-Chikko at 10:32 to Hanazono (10:40, ¥250), then 5 minutes on foot, ahead of the lunchtime rush."),
            time=(VIS, "10:45〜11:20", "10:45–11:20")),
        ritsurin=dict(
            pre=T("花園11:27発、瓦町で琴平線に乗り換えて栗林公園駅11:37着（250円）、東門まで7分。ひと休みは園内の吹上亭（焼きだんご）か掬月亭のお茶で。北門から出て、JR栗林公園北口13:48発に乗ります。",
                  "From Hanazono at 11:27, change at Kawaramachi for Ritsurin-koen (11:37, ¥250), 7 minutes to the East Gate. Rest at Fukiage-tei (grilled dango) or with tea at Kikugetsu-tei, then leave by the North Gate for the 13:48 JR train."),
            time=(VIS, "11:45〜13:40", "11:45–13:40")),
        shikokumura=dict(
            pre=T("JR栗林公園北口13:48発で屋島13:58着（280円）、歩いて10分。四国村をゆっくり回って、わら家でひと休み。16:27のシャトルバスに「四國村」バス停から乗ります。",
                  "JR from Ritsurin-koen Kitaguchi at 13:48 to Yashima (13:58, ¥280), then 10 minutes on foot. Take your time in the museum, rest at Waraya, and catch the 16:27 shuttle from the Shikoku-mura stop."),
            time=(VIS, "14:10〜16:20", "14:10–16:20")),
        yashima=dict(
            pre=T("四國村16:27発で山上16:35着。12月の日の入りは16時50分台〜17時すぎ。獅子の霊巌で夕日を見て、暗くなったら高松の夜景。やしまーるはこの日は21:00まで開いています。18:30のバスで琴電屋島18:38着（夏は日の入りが19時すぎなので、19:20か20:10のバスで）。",
                  "The 16:27 from Shikoku-mura reaches the summit at 16:35. In December the sun sets between about 16:50 and just after 17:00. Watch it from Shishi-no-Reigan, then the lights of Takamatsu after dark; Yashimaru stays open until 21:00 on these days. Take the 18:30 bus down to Kotoden-Yashima (18:38). In summer the sun sets after 19:00, so take the 19:20 or 20:10 bus."),
            notices=[N_NIGHT],
            time=(VIS, "16:35〜18:30（冬）", "16:35–18:30 (winter)")),
        machi=dict(
            pre=T("琴電屋島18:45発のことでん志度線で瓦町19:01着（320円）。一鶴は金曜17:00〜23:00、土曜11:00〜23:00。土日は予約できないので、少し並ぶつもりで。",
                  "Kotoden Shido Line from Kotoden-Yashima at 18:45 to Kawaramachi (19:01, ¥320). Ikkaku opens 17:00–23:00 on Fridays and 11:00–23:00 on Saturdays; no bookings at weekends, so expect a short wait."),
            time=(VIS, "19:10〜20:40", "19:10–20:40")),
        setoshirube=dict(
            pre=T("まだ歩けるなら、ことでんで高松築港へ（瓦町から5分、230円）。駅の北の海沿いを歩いて、赤く光る灯台へ。",
                  "If you still have energy, take Kotoden to Takamatsu-Chikko (5 min, ¥230) and walk along the seafront north of the station to the glowing lighthouse."),
            time=(VIS, "21:00ごろ", "Around 21:00")),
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
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [])),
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
    picks = [N[k] for k in C["order"] if k != "eki"]
    auto = {str(N["eki"]): {"always": True}}
    if C is LATE:
        sections = [
            {"first": 1, "last": N["tamamo"], "area": T("高松駅のまわり", "Around Takamatsu Station"), "title": T("海の水のお堀の城跡", "The castle with seawater moats")},
            {"first": N["bakaichi"], "last": N["ritsurin"], "area": T("ことでんで南へ", "South by Kotoden"), "title": T("釜バターうどんと大名庭園", "Kama-butter udon and the lord’s garden")},
            {"first": N["shikokumura"], "last": N["yashima"], "area": T("屋島", "Yashima"), "title": T("ふもとの古い村と、平らな山の上", "The old village below and the flat summit above")},
            {"first": N["machi"], "last": N["setoshirube"], "area": T("夜の高松", "Takamatsu at night"), "title": T("骨付鳥、29階の夜景、赤い灯台", "Roast chicken, the 29th-floor view and the red lighthouse")},
        ]
        hints = [
            h("yashima", {"none": ns("shikokumura")},
              "四国村に行かない日（火曜など）は、栗林公園をゆっくり回って、JR栗林公園北口14:21発→屋島14:31着、JR屋島駅15:05発のバスで山上へ（15:23着）。",
              "Skipping Shikoku-mura (e.g. on a Tuesday)? Take your time in the garden, then JR from Ritsurin-koen Kitaguchi at 14:21 (Yashima 14:31) and the 15:05 bus from JR Yashima Station (summit 15:23)."),
            h("machi", {"none": ns("yashima")},
              "屋島に行かない日は、四国村のあと琴電屋島駅からことでん志度線で瓦町へ（16分、320円）。",
              "Not going up Yashima? From Shikoku-mura walk to Kotoden-Yashima and ride the Shido Line to Kawaramachi (16 min, ¥320)."),
        ]
        note = "「9時ごろに出発」（どの曜日でも）。玉藻公園8:50→ことでん9:43→花園9:52（うどんバカ一代）→花園10:39→栗林公園10:52→JR12:48→屋島→四国村（わら家）→バス15:15→山上→16:54の最終→ことでん17:09→瓦町（一鶴）→シンボルタワー→赤灯台20:30ごろ。"
    else:
        sections = [
            {"first": 1, "last": N["symboltower"], "area": T("高松駅のまわり", "Around Takamatsu Station"), "title": T("お堀の城跡と、29階から海", "The moats and the sea from the 29th floor")},
            {"first": N["bakaichi"], "last": N["ritsurin"], "area": T("ことでんで南へ", "South by Kotoden"), "title": T("釜バターうどんと大名庭園", "Kama-butter udon and the lord’s garden")},
            {"first": N["shikokumura"], "last": N["yashima"], "area": T("屋島", "Yashima"), "title": T("古い村から、山上の夕日と夜景へ", "From the old village to sunset and city lights on the summit")},
            {"first": N["machi"], "last": N["setoshirube"], "area": T("夜の高松", "Takamatsu at night"), "title": T("骨付鳥と、赤い灯台", "Roast chicken and the red lighthouse")},
        ]
        hints = [
            h("yashima", {"none": ns("shikokumura")},
              "四国村に行かない日は、JR栗林公園北口14:21発→屋島14:31着、JR屋島駅15:05発か16:17発のバスで山上へ（15:23・16:35着）。",
              "Skipping Shikoku-mura? Take JR from Ritsurin-koen Kitaguchi at 14:21 (Yashima 14:31) and the 15:05 or 16:17 bus from JR Yashima Station (summit 15:23 or 16:35)."),
        ]
        note = "「屋島で夕日と夜景」（金・土・祝前日）。玉藻公園9:05→シンボルタワー→ことでん10:32→花園10:40（うどんバカ一代）→花園11:27→栗林公園11:37→JR13:48→屋島→四国村→バス16:27→山上（夕日・夜景）→18:30のバス→ことでん18:45→瓦町19:01（一鶴）→赤灯台。"
    data = {
        "id": "takamatsu", "course": C["course"],
        "_note": "高松の1日（高松駅のまわりのホテルから。takamatsu/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（栗林公園・シンボルタワー・うどんバカ一代・高松駅・アーケード）と、玉藻公園・四国村・屋島・赤灯台は Wikimedia Commons（一覧は scripts/takamatsu_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_takamatsu_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 1, "last": N["machi"]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ（全部）。高松駅は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": picks, "auto": auto, "hints": hints},
        "photoBase": "../images/takamatsu/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]])
