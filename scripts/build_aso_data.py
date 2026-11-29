#!/usr/bin/env python3
"""阿蘇（aso）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_aso_data.py   （そのあと python3 scripts/sync_aso.py）
- data/routes/aso.json      … 福岡から日帰り（day。最初に開く）7か所：阿蘇神社と門前町 → 米塚（バスの窓）→ 阿蘇山上 → 草千里 →（土日祝は大観峰）→ 阿蘇駅の夢の湯 → 帰り
- data/routes/aso-stay.json … 阿蘇に1泊（stay）12か所：1日目は日帰りと同じで阿蘇駅のまわりに泊まる。2日目は立野からバスで白川水源 → 高森 → 上色見熊野座神社 → 休暇村南阿蘇（お昼と温泉）→ 南阿蘇鉄道で帰る
- 車を運転しない人が前提。福岡（博多〜天神）のホテルを9時ごろに出る。博多9:06の新幹線と熊本9:57の特急あそぼーい！で宮地11:32着。
  福岡から日帰りできるのは阿蘇の北側（阿蘇谷・草千里・山上）まで。南阿蘇（上色見熊野座神社・白川水源）はバスが1日4本で、
  草千里と同じ日には回れないので、1泊2日のコースにした（熊本に泊まる人は、熊本9:57のあそぼーい！から同じ時間割）
- 時刻：JR は乗換案内の2026年12月3日（木）・5日（土）。JR九州は2027年3月ごろにダイヤ改正があるはずなので、そのあと確かめ直す。
  バスは産交バスの公式の時刻表（阿蘇登山線 2026-05-11、高森町民バス 2025-07-01、南阿蘇ゆるっとバス 2023-07-16）と、
  産交バスの時刻表検索（NAVITIME。大観峰を通る便は土日祝だけ、2024-10-01改定）。南阿蘇鉄道は2026-12-01改正の公式の時刻表
- 火口：2026年9月1日から噴火警戒レベル2（火口から約1kmは立入禁止、火口シャトル運休）。レベルが変わったら notices を直す
- 毎年直すもの：あそぼーい！の運転日（2027年3月以降は1月中旬に発表）、野焼きの通行止めの日、南阿蘇鉄道のトロッコの運行日
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 写真：上色見熊野座神社・白川水源・南阿蘇鉄道・立野・高森・阿蘇駅の夜はオーナーの写真（2025-03-17〜18）。
  ほかは Wikimedia Commons（scripts/aso_web_photos.json、<spot>-w<番号>.jpg）。ORDER で並び順を決める
- お店の名前は、阿蘇市の観光ガイドブック（2024年11月発行、市の公式サイトのPDF）で時間を確かめた店だけ。休暇村南阿蘇は公式サイト
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "aso"
IMG = f"{R}/images/{ID}"
CHECKED = "2026-11-29"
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


def yearly(hja, hen, ja, en, url=None, months=("12-01", "03-15")):
    """毎年同じ季節に出すお知らせを、2026〜2028年の分つくる（from / to は年つきの日付なので）"""
    out = []
    for y in (2026, 2027, 2028):
        y2 = y + 1 if months[1] < months[0] else y
        out.append(notice(hja, hen, ja, en, url, f"{y}-{months[0]}", f"{y2}-{months[1]}"))
    return out


def q(f, t, day, hm, kind="d"):
    """確かめた乗換案内（Yahoo!路線情報）の検索結果のURL。day は '2026/12/03' の形"""
    h, m = hm.split(":")
    y, mon, d = day.split("/")
    p = dict(to=t, y=y, m=mon, d=d, hh=h, m1=m[0], m2=m[1], type={"d": 1, "l": 2, "a": 4}[kind], ticket="normal",
             expkind=1, shin=1, ex=1, hb=1, lb=1, al=1, sr=1, s=0, userpass=1, ws=3)
    p["from"] = f
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/aso_web_photos.json", encoding="utf-8"))
WEBF = {x["file"]: x for v in WEB.values() for x in v}
# 写真の並び順。オーナーの写真は <sid>-<番号>.jpg、ネットの写真は <sid>-w<番号>.jpg。書いていないスポットは自分の写真が先
ORDER = {
    "hakata": ["hakata-w1.jpg", "hakata-1.jpg", "hakata-w2.jpg"],
    "shirakawa": ["shirakawa-w1.jpg", "shirakawa-w2.jpg", "shirakawa-1.jpg", "shirakawa-3.jpg"],
    "asoeki": ["asoeki-w1.jpg", "asoeki-1.jpg"],
    # 規制中に山上から見える景色を先に。火口の湯だまり（w1・w2）は、火口へ行ける日の景色として後ろに
    "nakadake": ["nakadake-w3.jpg", "nakadake-w5.jpg", "nakadake-w4.jpg", "nakadake-w1.jpg", "nakadake-w2.jpg"],
    "takamori": ["takamori-1.jpg", "takamori-2.jpg", "takamori-3.jpg", "takamori-4.jpg", "takamori-w1.jpg"],
}


def W(sid):
    if sid in ORDER:
        fs = ORDER[sid]
    else:
        own = sorted((f for f in os.listdir(IMG) if f.startswith(sid + "-") and not f.startswith(sid + "-w")),
                     key=lambda f: int(f[len(sid) + 1:-4]))
        fs = own + [x["file"] for x in WEB.get(sid, [])]
    return [cc(WEBF[f]) if f in WEBF else f for f in fs]


D1, D2 = "2026/12/03", "2026/12/05"   # 木曜・土曜
NV = "https://transfer.navitime.biz/sankobus/pc/diagram/"
U = dict(
    volcano="https://www.aso-volcano.jp/", volcano_info="https://www.aso-volcano.jp/info/",
    volcano_hours="https://www.aso-volcano.jp/html/hours.html", volcano_att="https://www.aso-volcano.jp/html/attention.html",
    jma="https://www.data.jma.go.jp/vois/data/tokyo/STOCK/activity_info/503.html",
    asosen="https://www.sankobus.jp/bus/asosen/jikoku/",
    asosen_pdf="https://www.sankobus.jp/busportal/wp-content/uploads/tt-asotozansen-20260511.pdf",
    asosen_fare="https://www.sankobus.jp/busportal/wp-content/uploads/tariff-asotozansen-20251001.pdf",
    asosanjo="https://www.sankobus.jp/bus/asosanjo/jikoku/",
    shuttle="https://www.sankobus.jp/site/aso/", terminal="https://www.sankobus.jp/site/aso/terminal/",
    shuttle_biz="https://www.sankobus.jp/site/aso/business/",
    unko="https://www.sankobus.jp/unkojokyo/", touch="https://www.sankobus.jp/news/20230306-credit-touch/",
    howtoride="https://www.sankobus.jp/bus/howtoride/",
    nv_aso=NV + "BusDiagram?orvCode=00270031&course=0005301948&stopNo=2",
    nv_dk=NV + "BusDiagram?orvCode=00275449&course=0005302305&stopNo=36",
    nv_dk_route=NV + "BusRouteTimetable?operation=81a20004&datetime=2026-11-28T11%3A00%3A00&node=00270031&course=0005302304&stop-no=1",
    tk="https://www.sankobus.jp/bus/comm_takamori/jikoku/",
    tk_pdf="https://www.sankobus.jp/busportal/wp-content/uploads/tt-comm_takamori-kamishikimi-20250701.pdf",
    yuru="https://www.sankobus.jp/bus/comm_minamiaso/jikoku/",
    yuru_pdf="https://www.sankobus.jp/busportal/wp-content/uploads/tt-comm_minamiaso-hakusui-20230716.pdf",
    yuru_fare="https://www.sankobus.jp/busportal/wp-content/uploads/tariff-comm_minamiaso-hakusui-20251001.pdf",
    mt="https://www.mt-torokko.com/",
    mt_dia="https://www.mt-torokko.com/wp-content/uploads/2026/10/17717d6e0e752c42ac1e0f939a7bb303.pdf",
    mt_fare="https://www.mt-torokko.com/wp-content/uploads/2026/09/11148b4d465881abc528853a36bfab01.pdf",
    mt_touch="https://www.mt-torokko.com/2026/10/28/8319/", mt_trolley="https://www.mt-torokko.com/trolley-train/",
    asoboy="https://www.jrkyushu.co.jp/trains/asoboy/",
    railpass="https://www.jrkyushu.co.jp/english/railpass/railpass.html",
    sugoca="https://www.jrkyushu.co.jp/sugoca/area/pdf/area_202606.pdf?20260601",
    jinja="https://asojinja.or.jp/", jinja_en="https://asojinja.or.jp/en/", jinja_access="https://asojinja.or.jp/access/",
    jinja_sanjo="https://asojinja.or.jp/wp-content/uploads/2026/09/54f814e3cad745720e405686d71b5a91.pdf",
    muse="https://asomuse.jp/guide/",
    guide_sanjo="https://www.city.aso.kumamoto.jp/files/uploads/2024/11/3-4.pdf",
    guide_monzen="https://www.city.aso.kumamoto.jp/files/uploads/2024/11/5-6.pdf",
    guide_onsen="https://www.city.aso.kumamoto.jp/files/uploads/2024/11/9-10.pdf",
    guide_view="https://www.city.aso.kumamoto.jp/files/uploads/2024/11/11-12.pdf",
    guide_food="https://www.city.aso.kumamoto.jp/files/uploads/2024/11/13-14.pdf",
    guide_activity="https://www.city.aso.kumamoto.jp/files/uploads/2024/11/7-8.pdf",
    noyaki="https://www.city.aso.kumamoto.jp/files/uploads/2025/01/Road-Closure-2.pdf",
    road="https://www.pref.kumamoto.jp/site/kenhoku/8335.html",
    kyuka="https://www.qkamura.or.jp/aso/oneday/", kyuka_en="https://hotel.qkamura.or.jp/en/minami-aso/",
    kyuka_access="https://www.qkamura.or.jp/aso/access/",
    sun="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s4412.html",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("博多→宮地（木曜）", q("博多", "宮地", D1, "09:00"), "博多9:06 さくら741号→熊本9:44、9:57 特急あそぼーい！1号→阿蘇11:27発→宮地11:32。乗車券3,740円・特別料金4,920円"),
    ("博多→宮地（土曜）", q("博多", "宮地", D2, "09:00"), "木曜と同じ（9:06→11:32、3,740円＋4,920円）"),
    ("博多→阿蘇（木曜）", q("博多", "阿蘇", D1, "08:00"), "9:06→阿蘇11:22（あそぼーい！1号）。普通なら熊本10:13→肥後大津10:47／11:22→阿蘇12:10（3,740円＋2,890円）"),
    ("あそぼーい！の時刻と運転日", U["asoboy"], "2026年3月14日改正。1号 熊本9:57→新水前寺10:04→肥後大津10:32→立野10:56→阿蘇11:27→宮地11:32。4号 宮地15:48→阿蘇15:56→立野16:26→熊本17:08。全車指定席。運転日カレンダー：2026年12月は毎日、2027年1月25〜28日・2月15〜19日は「かわせみ やませみ」を同じ停車駅で運転（時刻は時刻表で）、ほかの1・2月は運転。3月以降は2027年1月中旬に発表"),
    ("宮地→阿蘇（木曜・土曜）", q("宮地", "阿蘇", D1, "12:40"), "宮地13:02（普通）→阿蘇13:07、240円。13:51の九州横断特急4号→13:55"),
    ("阿蘇→博多（木曜・土曜）", q("阿蘇", "博多", D1, "17:20"), "阿蘇17:25 九州横断特急6号→熊本18:48、19:02 さくら406号→博多19:40（3,740円＋3,640円）。17:50 普通→熊本19:21→19:38 さくら772号→博多20:16（3,740円＋2,890円）。18:42→21:07。19:52→熊本21:20→21:56→博多22:45"),
    ("阿蘇→博多（土曜）", q("阿蘇", "博多", D2, "17:20"), "木曜と同じ（17:25→19:40、17:50→20:16、18:42→21:07、19:52→22:45）"),
    ("阿蘇→立野（2日目）", q("阿蘇", "立野", D1, "09:40", "a"), "阿蘇8:05（普通 肥後大津行）→立野8:33、450円。土曜も同じ"),
    ("立野→博多（木曜・土曜）", q("立野", "博多", D1, "15:05"), "立野15:15→肥後大津15:36→熊本16:15、16:42 新幹線→博多17:21（3,300円＋2,890円）。16:26 あそぼーい！4号→熊本17:08→博多18:09（3,300円＋4,670円）。17:17→熊本18:21→18:41 みずほ610号→博多19:13"),
    ("博多→高森（南阿蘇だけの日帰り）", q("博多", "高森", D1, "10:15", "a"), "高森10:15着の最終：博多7:24 つばめ311号→熊本8:12、8:25 九州横断特急1号→肥後大津9:03、9:26 普通（高森行）→立野9:42→高森10:15。乗車券3,850円＋特別料金3,390円。土曜も同じ"),
    ("南阿蘇白川水源→博多", q("南阿蘇白川水源", "博多", D1, "16:40"), "16:46→立野17:11、17:17→肥後大津17:29／17:44→熊本、新幹線→博多19:13。乗車券3,820円＋特別料金2,890円。土曜も同じ"),
    ("SUGOCA が使える駅", U["sugoca"], "豊肥本線は熊本〜肥後大津まで。立野・阿蘇・宮地は入っていない"),
    ("JR九州レールパス", U["railpass"], "北部九州 3日15,000円・5日17,000円。ASO BOY!・KAWASEMI YAMASEMI・KYUSHU ODAN TOKKYU に乗れる。北部九州は指定席6回まで。ほかの会社の鉄道とバスは対象外"),
    ("阿蘇登山線の時刻", U["asosen_pdf"], "2026年5月11日現在、平日・土曜・日祝共通。阿蘇駅前9:40・10:25・11:50・12:45・13:25・14:10・14:35→草千里阿蘇火山博物館前（26分後）→阿蘇山上ターミナル（35分後）。山上ターミナル11:05・11:55・12:40・13:15・13:50・14:25・14:50・15:40・16:30→草千里（5分後）→阿蘇駅前（33分後）。混雑傾向は上りの9:40・10:25・11:50と下りの13:50〜16:30が「混雑」"),
    ("阿蘇登山線のページ", U["asosen"], "予約不要（座席定員制、先着順乗車）。混雑状況によっては希望の時間に乗れない場合がある。他のバスやJRとの乗り継ぎは設定していない"),
    ("阿蘇登山線の運賃", U["asosen_fare"], "2025年10月1日現在。阿蘇駅前〜草千里阿蘇火山博物館前・阿蘇山上ターミナル1,000円、草千里〜山上ターミナル330円"),
    ("阿蘇駅前ののりば", U["nv_aso"], "のりばA：阿蘇山上ターミナル行き。のりばC：杖立行き（大観峰）"),
    ("産交バスの支払い", U["touch"], "一部の高速バスを除く全線（コミュニティバスを含む）でクレジットカード等のタッチ決済（Visa・Mastercard・JCB・American Express）"),
    ("産交バスの乗りかた", U["howtoride"], "全国相互利用交通系ICカードは2024年11月16日から利用できない。現金、タッチ決済、くまモンのICカード。1,000円札は両替できる"),
    ("熊本〜阿蘇山上ターミナル線", U["asosanjo"], "2023年4月1日改正。熊本駅前9:33→草千里阿蘇火山博物館11:32→山上ターミナル11:39。山上16:00→草千里16:07→熊本駅前17:59"),
    ("火口の規制（阿蘇火山防災会議協議会）", U["volcano_info"], "2026年11月29日2:37現在 1次規制。火口周辺警報（噴火警戒レベル2）発表中のため火口から概ね1kmの範囲内の立ち入りは禁止"),
    ("噴火警戒レベル（気象庁）", U["jma"], "レベル2（火口周辺規制）、2026年9月1日16時発表。11月27日の解説情報：火口縁上700mの白色の噴煙、二酸化硫黄1日900トン"),
    ("阿蘇山火口シャトル", U["shuttle"], "阿蘇山公園道路が閉鎖中のため運休（2026.09.02更新）。ぜん息、気管支疾患、心臓疾患、体調不良の人は火口周辺は立入禁止。運行するときは山上ターミナル〜火口 片道約5分"),
    ("登山時の注意", U["volcano_att"], "ぜんそく・気管支・心臓に疾患のある人、体調不良の人の火口見学を禁止"),
    ("阿蘇山公園道路の通行時間", U["volcano_hours"], "3/20〜10/31 8:30〜18:00、11/1〜11/30 8:30〜17:30、12/1〜3/19 9:00〜17:00。夜間は全面立入禁止"),
    ("阿蘇山上ターミナル", U["terminal"], "営業時間9:00〜16:30。待合所・インフォメーション、土産店（阿蘇山上茶店）、多目的トイレ"),
    ("阿蘇山上神社の工事", U["jinja_sanjo"], "拝殿の解体と再建、2026年9月12日〜2028年3月末の予定。工事中は工事区域の外から火口に向かって遥拝"),
    ("阿蘇火山博物館", U["muse"], "9:00〜17:00、最終入館16:30、観覧所要時間約40〜50分。大人1,300円・小学生650円・シニア1,100円。メンテナンス休館 毎年1月14日・7月14日"),
    ("阿蘇市の観光ガイドブック（山上・阿蘇神社）", U["guide_sanjo"], "山上広場は標高1150m。草千里ヶ浜では乗馬体験が可能。阿蘇神社は2021年に拝殿などが再建、楼門も2023年12月に復旧。火振り神事は3月中旬"),
    ("阿蘇神社", U["jinja"], "全国に約500社ある阿蘇神社の総本社。2023.12.23 楼門の災害復旧工事が完了。御札所9:00-17:00"),
    ("阿蘇神社へのアクセス", U["jinja_access"], "JR豊肥本線 宮地駅から徒歩15分"),
    ("門前町（阿蘇市の観光ガイドブック）", U["guide_monzen"], "水基（湧き水）が36か所。阿蘇とり宮 9:00〜17:50（揚げ物は10:00〜）水曜休。かんざらし結 10:00〜17:00 オーダーストップ 水曜休。丹波屋 8:00〜18:00（土日祝9:00〜）"),
    ("あか牛丼の店（阿蘇市の観光ガイドブック）", U["guide_food"], "阿蘇 はなびし（宮地）11:00〜16:00 オーダーストップ 火曜休。あか牛丼専門店 ごとう屋（宮地）11:00〜16:00（OS15:30）なくなり次第終了 火曜・第3月曜休。やよい（宮地）11:00〜21:00 木曜休"),
    ("夢の湯（阿蘇市の観光ガイドブック）", U["guide_onsen"], "阿蘇坊中温泉『夢の湯』阿蘇市黒川1538-3。10:00〜22:00（受付終了21:30）、400円（小学生200円）、第1・3月曜休（祝日の場合は翌日）。市営、屋根付きの露天風呂、サウナと水風呂、無料の足湯"),
    ("米塚・雲海（阿蘇市の観光ガイドブック）", U["guide_view"], "米塚：高さ約80m、約3300年前の噴火でできた。大観峰は阿蘇北外輪山の最高峰、運が良ければ雲海。野焼きは2月下旬〜3月"),
    ("野焼きの通行止め（2026年）", U["noyaki"], "2026年2月22日（日）9:00〜15:00 阿蘇パノラマライン、3月8日（日）北外輪山の県道など。雨の場合は延期"),
    ("阿蘇地域の道路情報", U["road"], "積雪・凍結による道路規制情報（防災情報くまもと）、国道57号は阿蘇国道維持出張所"),
    ("大観峰を通るバス", U["nv_dk"], "大観峰 時刻表（2024年10月1日改定）：土曜・日祝だけ。杖立行き 11:40・15:05、阿蘇駅前行き 12:18・15:43"),
    ("大観峰を通るバス（停留所の時刻と運賃）", U["nv_dk_route"], "土曜 阿蘇駅前11:00→内牧11:17→大観峰11:40、運賃860円。帰りの便は大観峰12:18→内牧12:41→阿蘇駅前12:58、15:43→内牧16:06→阿蘇駅前16:23"),
    ("南阿蘇ゆるっとバス 白水ルート", U["yuru_pdf"], "2023年7月16日現在、平日・土曜・日祝共通。立野駅9:00→白川駅前9:31→白川水源入口9:32→高森駅前9:43"),
    ("ゆるっとバスの運賃", U["yuru_fare"], "2025年10月1日改定。立野駅〜白川水源入口500円、立野駅〜高森駅前550円"),
    ("南阿蘇鉄道の時刻", U["mt_dia"], "2026年12月1日ダイヤ改正。下り 肥後大津9:26→立野9:42→阿蘇白川10:07→白川水源10:09→高森10:15。上り 高森14:34→白川水源14:40→立野15:05、16:40→立野17:11。土休日だけの8002・8003列車"),
    ("南阿蘇鉄道の運賃", U["mt_fare"], "2026年10月1日以降。高森〜南阿蘇白川水源230円、高森〜立野550円、白川水源〜立野520円"),
    ("南阿蘇鉄道のタッチ決済", U["mt_touch"], "対象のバス・市電・鉄道でクレジットカード等のタッチ決済（2026年10月29日〜11月23日は半額キャンペーン）"),
    ("トロッコ列車 ゆうすげ号", U["mt_trolley"], "2026年3月14日〜11月30日の土・日・祝日。高森〜立野 大人1,560円（運賃＋料金）、乗車日の30日前〜3日前にネット予約"),
    ("高森町民バス 上色見熊野座神社線", U["tk_pdf"], "2025年7月1日改正、毎日運行（1便は土日祝運休）。高森駅前7:23・10:30・13:40・16:27→休暇村南阿蘇7:35・10:42・13:52・16:39→上色見熊野座神社入口7:39・10:46・13:56・16:43→（洗川で折り返し）休暇村南阿蘇7:53・11:00・14:10・16:57→高森駅前8:04・11:14・14:24・17:11。運賃は乗車1回200円"),
    ("休暇村南阿蘇の日帰り温泉", U["kyuka"], "800円（4歳以上）。11:30〜15:00（14:30受付終了）。夕方以降は利用できない"),
    ("休暇村南阿蘇（英語の公式ページ）", U["kyuka_en"], "Lunch (Visitor) 11:30 a.m. ~ 2:00 p.m.、Shop 7:30 a.m. ~ 8:30 p.m.。タトゥーの記載なし"),
    ("休暇村南阿蘇へのアクセス", U["kyuka_access"], "阿蘇郡高森町高森3219。高森駅から送迎バス約10分（予約制、14:15・15:48着の列車のみ）"),
    ("日の入り（熊本、12月）", U["sun"], "2026年12月1日17:11、15日17:12"),
]]

# よく使うリンク
L_ASOBOY = link("official", "特急あそぼーい！（運転日カレンダー）", "Aso Boy! limited express (operating days, Japanese)", U["asoboy"])
L_ASOSEN = link("timetable", "阿蘇登山線（阿蘇駅〜草千里・山上）時刻表", "Aso Mountain Line bus timetable (PDF)", U["asosen_pdf"])
L_VOLC = link("official", "阿蘇山 火口規制情報（毎朝更新）", "Crater access status (Japanese, updated each morning)", U["volcano"])
L_UNKO = link("info", "産交バスの運行状況", "Sanko Bus service status (Japanese)", U["unko"])
L_ROAD = link("info", "阿蘇地域の道路情報（積雪・凍結）", "Aso road information (snow and ice, Japanese)", U["road"])
L_MT = link("timetable", "南阿蘇鉄道の時刻表（2026年12月1日改正）", "Minamiaso Railway timetable from 1 Dec 2026 (PDF)", U["mt_dia"])
L_TK = link("timetable", "高森町民バス 上色見熊野座神社線（PDF）", "Takamori town bus to Kamishikimi (PDF)", U["tk_pdf"])
L_YURU = link("timetable", "南阿蘇ゆるっとバス 白水ルート（PDF）", "Minami-Aso community bus, Hakusui route (PDF)", U["yuru_pdf"])

# 何か所かに出すお知らせ
N_CRATER = [notice(
    "火口は規制中（2026年11月29日の時点）", "The crater is closed (as of 29 Nov 2026)",
    "2026年9月1日から噴火警戒レベル2（火口周辺規制）で、中岳の火口から約1kmは立ち入り禁止。火口へのシャトルバスも運休しています。山上広場までは行けて、約1km先の噴煙が見えます。行く日の朝、阿蘇火山防災会議協議会の規制情報（下のリンク）を見てください。レベル1に戻り、火山ガスが少ない日だけ、火口の縁まで行けます。ぜん息・気管支や心臓の病気がある人、体調の悪い人は、火口の見学は禁止です。",
    "Since 1 September 2026 the volcanic alert level has been 2 (crater area restricted): the area within about 1 km of the Nakadake crater is off-limits, and the crater shuttle bus is suspended. You can still go up to the summit plaza and see the plume about 1 km away. Check the crater status page (link below) on the morning you go. Only when the level is back at 1 and the gas is light can you walk to the crater rim. People with asthma, bronchial or heart conditions, or who feel unwell, are not allowed near the crater.",
    U["volcano"])]
N_WINTER = yearly(
    "冬：雪と凍結で山上のバスが止まる日", "Winter: snow and ice can stop the mountain bus",
    "12月〜3月は、雪や路面の凍結で阿蘇山上への道が通行止めになり、草千里・山上へのバスが運休したり途中までになったりする日があります。朝、産交バスの運行状況と、熊本県の道路情報（積雪・凍結）を見てから出てください。山の上は風が強く、街なかよりずっと寒いので、手袋と帽子を。12月の日の入りは17時過ぎで、草千里からの最後のバスは16:35です。",
    "From December to March, snow or ice can close the road up the mountain, and the bus to Kusasenri and the summit may be cancelled or turn back part way. Check Sanko Bus’s service status and Kumamoto Prefecture’s road information (snow and ice) in the morning. It is windy and much colder at the top than in town: bring gloves and a hat. In December the sun sets just after 17:00, and the last bus down from Kusasenri leaves at 16:35.",
    U["unko"], months=("12-01", "03-19"))
N_NOYAKI = yearly(
    "2〜3月：野焼きの日は道路が通行止め", "February–March: roads close on field-burning days",
    "阿蘇の草原は、毎年2月下旬〜3月に野焼きをして守られています。野焼きの日（2026年は2月22日と3月8日の日曜、雨なら延期）は、米塚のまわりや北の外輪山の道路が9時ごろ〜15時ごろ通行止めになり、バスが迂回や運休になることがあります。日程は阿蘇市の公式サイトで発表されます。",
    "Aso’s grasslands are kept open by controlled burning every year from late February to March. On burning days (in 2026, Sundays 22 February and 8 March, postponed if it rained) the roads around Komezuka and on the northern rim close from about 9:00 to 15:00, and buses may detour or not run. Aso City announces the dates on its website.",
    U["noyaki"], months=("02-01", "03-31"))
N_ASOBOY = [notice(
    "あそぼーい！の3月からの運転日", "Aso Boy! operating days from March",
    "特急あそぼーい！は、2027年2月までは毎日走ります（1月25〜28日と2月15〜19日は、同じ停車駅で特急「かわせみ やませみ」。時刻は時刻表で確認を）。3月以降の運転日は、2027年1月中旬にJR九州が発表します。JR九州は3月ごろにダイヤ改正をすることが多いので、春からは時刻も確かめてください。",
    "The Aso Boy! runs every day until February 2027 (on 25–28 January and 15–19 February the Kawasemi Yamasemi limited express runs instead with the same stops; check its times). JR Kyushu will announce the days from March in mid-January 2027. JR Kyushu usually revises its timetable around March, so check the times from spring.",
    U["asoboy"], start="2026-12-20", to="2027-04-30")]
N_IC = [notice(
    "ICカードは肥後大津まで", "IC cards only as far as Higo-Ozu",
    "SUGOCA・Suica などの交通系ICカードが使えるのは、豊肥本線では熊本〜肥後大津まで。立野・阿蘇・宮地は使えない駅です。博多駅で「宮地まで」の紙のきっぷ（新幹線と特急あそぼーい！の指定席つき）を買ってください。JR九州レールパス（北部九州）なら、あそぼーい！にも乗れます（指定席の予約を）。",
    "IC cards such as SUGOCA and Suica only work on the Hohi Line between Kumamoto and Higo-Ozu; Tateno, Aso and Miyaji are outside the area. At Hakata, buy a paper ticket to Miyaji (with the shinkansen and a reserved seat on the Aso Boy!). The JR Kyushu Rail Pass (Northern Kyushu) covers the Aso Boy! too; reserve a seat.",
    U["sugoca"])]
N_BUSPAY = [notice(
    "バスは Suica など不可", "No Suica on the buses",
    "阿蘇・南阿蘇の産交バス（山上・草千里、大観峰、高森町民バス、ゆるっとバス）では、Suica などの交通系ICカードは2024年11月16日から使えません。現金か、クレジットカードのタッチ決済（Visa・Mastercard・JCB・American Express）で。車内で両替できるのは1,000円札まで。",
    "Sanko buses around Aso and Minami-Aso (to the summit and Kusasenri, to Daikanbo, the Takamori town bus and the Yurutto bus) have not accepted Suica or other transport IC cards since 16 November 2024. Pay cash or tap a contactless credit card (Visa, Mastercard, JCB, American Express). The change machine on board takes notes up to ¥1,000.",
    U["howtoride"])]
N_TRAFFIC = [notice(
    "山上へのバスは混む", "The mountain bus fills up",
    "草千里・山上へのバスは予約できず、座席の数だけ先着順に乗ります。時刻表では、上りの9:40・10:25・11:50と、下りの山上13:50〜16:30発が「混雑」。混む便は乗れないことがあるので、乗りたい便の15分前にはバス停へ。最後の便（山上16:30、草千里16:35）をあてにしないで、1本前で下りる時間割にしてあります。",
    "You cannot book the bus to Kusasenri and the summit; it is first come, first seated, up to the number of seats. The timetable marks the 9:40, 10:25 and 11:50 up and the 13:50–16:30 down from the summit as crowded, and on busy runs you may not get on. Be at the stop 15 minutes early. This timetable uses the second-last bus down, so you are not relying on the last one (summit 16:30, Kusasenri 16:35).",
    U["asosen"])]


def start_spot(course):
    stay = course == "stay"
    return dict(
        id="hakata", name=T("博多駅から阿蘇へ", "Hakata to Aso"), kind=T("出発・電車", "Start: train"),
        blurb=T("博多9:06の新幹線で熊本へ、9:57の特急あそぼーい！で宮地11:32着。片道2時間半。",
                "The 9:06 shinkansen to Kumamoto, then the 9:57 Aso Boy! limited express to Miyaji at 11:32. Two and a half hours."),
        caution=T("あそぼーい！は全車指定席。ICカードは使えない区間", "Aso Boy! is all reserved seats. IC cards not valid this far"),
        lat=33.58976, lng=130.42063,
        text=T("阿蘇は、福岡からも熊本からも車で行く人が多いところですが、電車とバスでも回れます。この時間割は、福岡（博多〜天神）のホテルを9時前に出る1日です。\n\n"
               "博多9:06発の新幹線さくら741号で熊本9:44着。熊本9:57発の特急あそぼーい！1号に乗り換えて、肥後大津・立野を通り、阿蘇11:27発、宮地（みやじ）11:32着。あそぼーい！は観光列車で、全車指定席です。博多駅で「宮地まで」のきっぷと指定席を一緒に買います（乗車券3,740円＋特急券・指定席4,920円、乗換案内の金額）。JR九州レールパス（北部九州）なら、指定席の予約だけでOK。\n\n"
               "立野（たての）では、列車が坂を登るために進む向きを変える「スイッチバック」をします。立野から先は、阿蘇のカルデラの中を走ります。\n\n"
               "あそぼーい！が満席の日は、熊本10:13発の普通列車で肥後大津へ、乗り換えて阿蘇12:10着。熊本に泊まっているなら、熊本9:57に乗るだけです。熊本駅前9:33発で草千里に直接行く産交バス（11:32着、1日1往復）もあります。"
               + ("\n\n1泊する日は荷物も持って出ます。宮地から阿蘇駅に戻った13:07から、山へのバスの13:25までの間に、駅から歩いてすぐの宿なら荷物を預けられます。" if stay else ""),
               "Most people drive to Aso from Fukuoka or Kumamoto, but you can do it by train and bus. This timetable starts from a hotel in Fukuoka (Hakata–Tenjin) just before 9:00.\n\n"
               "Take the 9:06 Sakura 741 shinkansen from Hakata to Kumamoto (9:44), then the 9:57 Aso Boy! No. 1 limited express via Higo-Ozu and Tateno: Aso at 11:27, Miyaji at 11:32. The Aso Boy! is a sightseeing train with reserved seats only. At Hakata, buy a ticket to Miyaji together with the seat reservation (fare ¥3,740 + limited express and seat ¥4,920, per a route planner). With a JR Kyushu Rail Pass (Northern Kyushu) you only need the seat reservation.\n\n"
               "At Tateno the train climbs by reversing direction on a switchback. Beyond Tateno it runs inside the Aso caldera.\n\n"
               "If the Aso Boy! is full, take the 10:13 local from Kumamoto, change at Higo-Ozu, and arrive at Aso at 12:10. If you are staying in Kumamoto, just board the 9:57 there. There is also one Sanko bus a day from Kumamoto Station (9:33) straight to Kusasenri (11:32)."
               + ("\n\nOn the overnight trip you carry your bags. Back at Aso Station from Miyaji at 13:07, you have until the 13:25 mountain bus to leave them at a hotel right by the station." if stay else "")),
        gmaps=[gm("博多駅", "Hakata Station", 33.58976, 130.42063, "博多駅")],
        links=[L_ASOBOY, link("info", "JR九州レールパス", "JR Kyushu Rail Pass", U["railpass"]),
               link("timetable", "乗換案内（博多→宮地、12月3日）", "Route planner: Hakata to Miyaji (3 Dec, Japanese)", q("博多", "宮地", D1, "09:00"))],
        rows=[row("train", "博多9:06（さくら741号）→熊本9:44、9:57（特急あそぼーい！1号）→阿蘇11:27→宮地11:32", "Hakata 9:06 (Sakura 741) → Kumamoto 9:44; 9:57 (Aso Boy! No. 1) → Aso 11:27 → Miyaji 11:32"),
              row("fee", "博多→宮地 乗車券3,740円＋特急券・指定席4,920円（乗換案内）", "Hakata → Miyaji: fare ¥3,740 + limited express and seat ¥4,920 (route planner)"),
              row("train", "あそぼーい！は2027年2月まで毎日（1月25〜28日・2月15〜19日は「かわせみ やませみ」）。3月以降は1月中旬に発表", "Aso Boy! runs daily until Feb 2027 (Kawasemi Yamasemi instead on 25–28 Jan and 15–19 Feb). Days from March announced in mid-January", until="2027-02-28")],
        notices=N_IC + N_ASOBOY,
        tip=T("時刻と運賃は乗換案内（2026年12月3日・5日）、あそぼーい！の時刻と運転日はJR九州の公式ページで、2026年11月29日に確認しました。",
              "Times and fares checked on a route planner (3 and 5 December 2026); the Aso Boy! times and operating days on JR Kyushu’s page, 29 November 2026."),
        time=(DEP, "9:06（博多駅）", "9:06 from Hakata")) | {"photo_id": "hakata"}


ASOJINJA = dict(
    id="asojinja", name=T("阿蘇神社（あそじんじゃ）と門前町", "Aso Shrine and Monzen-machi"), kind=T("神社・お昼", "Shrine & lunch"),
    blurb=T("2023年に元の姿に戻った楼門と、湧き水の出る門前町。お昼はあか牛丼を先に。",
            "The restored gate (2023) and the spring-water lanes of the shrine town. Eat first, then visit."),
    caution=T("門前町は火・水・木曜休みの店が多い", "Many shops close on Tue, Wed or Thu"),
    lat=32.94771, lng=131.11612,
    text=T("阿蘇神社は、全国に約500社ある阿蘇神社の総本社です。2016年の熊本地震で倒れた楼門（ろうもん）は、7年半の工事を終えて2023年12月に元の姿に戻りました。拝殿は2021年に再建されています。御札所は9:00〜17:00。宮地駅から歩いて15分です。\n\n"
           "神社の前から続く門前町には、「水基（みずき）」と呼ばれる湧き水の出る所が36か所あります。手ですくって飲める所もあります。\n\n"
           "お昼は12時前に先に食べて、そのあと参拝すると、13:02の電車に余裕をもって間に合います。阿蘇市の観光ガイドブック（2024年11月）で時間を確かめた店：\n"
           "・あか牛丼：阿蘇 はなびし（11:00〜16:00、火曜休み）、あか牛丼専門店 ごとう屋（11:00〜16:00、ラストオーダー15:30、なくなり次第終了、火曜・第3月曜休み）、やよい（11:00〜21:00、木曜休み）\n"
           "・食べ歩き：阿蘇 とり宮の馬肉コロッケ「馬ロッケ」（揚げ物は10:00〜、水曜休み）\n"
           "・甘いもの：かんざらし 結（10:00〜17:00、水曜休み）\n"
           "門前町は火・水・木曜に休む店が多いので、その曜日は行く前に確かめてください。\n\n"
           "3月中旬には、火のついたかや束を振り回す「火振り神事」があります。",
           "Aso Shrine is the head shrine of about 500 Aso shrines around Japan. Its great two-storey gate fell in the 2016 Kumamoto earthquakes; after seven and a half years of work it was restored to its original form in December 2023. The worship hall was rebuilt in 2021. The amulet office is open 9:00–17:00. Fifteen minutes on foot from Miyaji Station.\n\n"
           "The shrine town (monzen-machi) in front has 36 spring-water spouts called mizuki; at some you can drink from your hands.\n\n"
           "Eat lunch first, before noon, then visit the shrine, and you will make the 13:02 train easily. Places whose hours were checked in Aso City’s tourist guidebook (November 2024):\n"
           "• Akaushi-don (rare-cooked Aso red beef on rice): Aso Hanabishi (11:00–16:00, closed Tuesdays), Gotoya (11:00–16:00, last order 15:30, until sold out, closed Tuesdays and the third Monday), Yayoi (11:00–21:00, closed Thursdays)\n"
           "• Street snack: horse-meat croquettes at Aso Torimiya (fried food from 10:00, closed Wednesdays)\n"
           "• Sweets: Kanzarashi Yui (10:00–17:00, closed Wednesdays)\n"
           "Many shops close on Tuesday, Wednesday or Thursday, so check before you go on those days.\n\n"
           "In mid-March the shrine holds Hifuri Shinji, a festival where bundles of burning grass are swung in circles."),
    gmaps=[gm("阿蘇神社", "Aso Shrine", 32.94771, 131.11612, "阿蘇神社 阿蘇市"), gm("宮地駅", "Miyaji Station", 32.93709, 131.11778, "宮地駅 熊本")],
    links=[link("official", "阿蘇神社", "Aso Shrine", U["jinja"], U["jinja_en"]),
           link("info", "門前町の店（阿蘇市の観光ガイドブック PDF）", "Monzen-machi shops (Aso City guidebook, PDF, Japanese)", U["guide_monzen"]),
           link("info", "あか牛丼の店（同 PDF）", "Akaushi-don restaurants (guidebook PDF, Japanese)", U["guide_food"])],
    rows=[row("hours", "境内は自由に参拝できます。御札所9:00〜17:00", "Grounds open; amulet office 9:00–17:00"),
          row("train", "宮地13:02（普通）→阿蘇13:07、240円", "Miyaji 13:02 (local) → Aso 13:07, ¥240"),
          row("food", "あか牛丼：はなびし（火曜休）、ごとう屋（火曜・第3月曜休）、やよい（木曜休）", "Akaushi-don: Hanabishi (closed Tue), Gotoya (closed Tue and 3rd Mon), Yayoi (closed Thu)")],
    notices=[],
    cash=True,
    tip=T("阿蘇神社の公式サイト（2026年11月29日）、店の時間と休みは阿蘇市の観光ガイドブック（2024年11月発行）で確認しました。ガイドブックの発行から2年たつので、変わっていることがあります。",
          "Checked on Aso Shrine’s website (29 November 2026); shop hours and closing days from Aso City’s tourist guidebook (published November 2024), which is two years old, so details may have changed."),
    time=(VIS, "11:50〜12:45（先にお昼）", "11:50–12:45 (lunch first)"))

KOMEZUKA = dict(
    id="komezuka", name=T("米塚（こめづか）", "Komezuka"), kind=T("バスの窓から", "From the bus window"),
    blurb=T("お椀を伏せたような草の山。行きのバスの右側の窓に見えます。",
            "A grassy cone like an upturned rice bowl, on the right of the bus going up."),
    lat=32.90565, lng=131.04441,
    text=T("米塚は、高さ約80mの小さな火山で、約3300年前の噴火でできたといわれています（阿蘇市の観光ガイドブック）。春から夏は緑一色、秋から冬は枯れ草の色になります。\n\n"
           "阿蘇駅前から草千里へ行くバスは、米塚の東側の坂道を登ります。行きは進む方向の右側、帰りは左側の窓に見えます。バスは米塚には止まらないので、右側の席に座っておくと見逃しません。\n\n"
           "阿蘇駅前ののりばはAです。運賃は阿蘇駅前から草千里まで1,000円。Suica などは使えず、現金かクレジットカードのタッチ決済です。",
           "Komezuka is a small volcano about 80 m high, said to have formed in an eruption about 3,300 years ago (Aso City guidebook). It is all green in spring and summer and straw-coloured in autumn and winter.\n\n"
           "The bus from Aso Station climbs the slope on its east side: Komezuka is on the right going up and on the left coming down. The bus does not stop there, so sit on the right.\n\n"
           "The bus leaves from stop A outside Aso Station. ¥1,000 to Kusasenri. No Suica: cash or a contactless credit card."),
    gmaps=[gm("米塚", "Komezuka", 32.90565, 131.04441, "米塚 阿蘇")],
    links=[L_ASOSEN, link("info", "運賃表（PDF）", "Fare table (PDF, Japanese)", U["asosen_fare"])],
    rows=[row("bus", "阿蘇駅前（のりばA）13:25 → 草千里13:51 → 阿蘇山上ターミナル14:00", "Aso Station (stop A) 13:25 → Kusasenri 13:51 → summit terminal 14:00"),
          row("fee", "阿蘇駅前〜草千里・山上 1,000円、草千里〜山上 330円", "Aso Station to Kusasenri or the summit ¥1,000; Kusasenri to the summit ¥330")],
    notices=N_BUSPAY + N_NOYAKI,
    tip=T("時刻と運賃は産交バスの公式の時刻表（2026年5月11日現在）と運賃表（2025年10月1日）で、2026年11月29日に確認しました。どちらの窓に見えるかは、地図（OpenStreetMap）の道の形から。",
          "Times and fares checked on Sanko Bus’s timetable (as of 11 May 2026) and fare table (1 October 2025) on 29 November 2026. Which side it appears on is worked out from the road on the map (OpenStreetMap)."),
    time=(VIS, "13:40ごろ（バスの右側）", "About 13:40 (right side of the bus)"))

NAKADAKE = dict(
    id="nakadake", name=T("阿蘇山上（中岳の火口）", "Aso summit: Nakadake crater"), kind=T("火山", "Volcano"),
    blurb=T("今も噴煙を上げる中岳の火口。規制中は山上広場から約1km先の煙を見ます。",
            "Nakadake is still smoking. While the crater is closed you watch the plume from the summit plaza, about 1 km away."),
    caution=T("火口は規制中（レベル2、2026年11月29日）。ぜん息・心臓の病気の人は火口見学禁止", "Crater closed (level 2, 29 Nov 2026). No crater visits for people with asthma or heart conditions"),
    lat=32.87999, lng=131.07449,
    text=T("阿蘇山は、中岳（なかだけ）・高岳（たかだけ）など5つの山の総称で、いまも活動しているのが中岳です。噴火警戒レベル1で火山ガスが少ない日は、山上ターミナルからシャトルバス（約5分）で火口の縁まで行き、エメラルド色の湯だまりをのぞき込めます。\n\n"
           "2026年9月1日から噴火警戒レベル2で、火口から約1kmは立ち入り禁止、シャトルバスは運休中です（2026年11月29日の時点）。それでも、バスの終点の山上ターミナル（標高約1,150mの山上広場）までは行けます。ここから火口までは約1km。中岳から上がる白い噴煙と、荒々しい山肌が目の前です。広場には西巌殿寺（さいがんでんじ）奥之院と、売店・お手洗いのある山上ターミナル（9:00〜16:30）があります。阿蘇山上神社は拝殿の建て替え工事中（2028年3月末まで）で、境内には入れません。\n\n"
           "時間割：13:25のバスに草千里で降りずに乗り続けて、山上14:00着。14:25発のバスで草千里へ下ります（14:30着）。火口へ行ける日は、ここで1本あとの14:50発にして、そのぶん草千里を短く。\n\n"
           "行く日の朝、阿蘇火山防災会議協議会の規制情報（下のリンク）を見てください。ぜん息・気管支や心臓の病気がある人、体調の悪い人は、規制がなくても火口の見学は禁止です。",
           "Mount Aso is the name for five peaks, including Nakadake and Takadake; Nakadake is the active one. When the alert level is 1 and the gas is light, a shuttle bus (about 5 minutes) runs from the summit terminal to the crater rim, where you look down on a milky turquoise crater lake.\n\n"
           "Since 1 September 2026 the alert level has been 2: the area within about 1 km of the crater is off-limits and the shuttle is suspended (as of 29 November 2026). You can still ride the bus to its last stop, the summit terminal on the summit plaza (about 1,150 m), about 1 km from the crater, with the white plume rising from Nakadake and its raw, bare slopes right in front of you. The plaza has the Saigandenji Okunoin temple hall and the terminal building with a shop and toilets (9:00–16:30). The Aso Sanjo Shrine is being rebuilt (until the end of March 2028) and you cannot enter its grounds.\n\n"
           "Timetable: stay on the 13:25 bus past Kusasenri to the summit (14:00). Take the 14:25 down to Kusasenri (14:30). On days the crater is open, take the 14:50 instead and spend less time at Kusasenri.\n\n"
           "Check the crater status page (link below) on the morning you go. People with asthma, bronchial or heart conditions, or who feel unwell, may not visit the crater even when it is open."),
    gmaps=[gm("阿蘇山上ターミナル", "Aso summit terminal", 32.87999, 131.07449, "阿蘇山上ターミナル")],
    links=[L_VOLC, link("official", "噴火警戒レベル（気象庁）", "Alert level (Japan Meteorological Agency)", U["jma"]),
           link("official", "阿蘇山火口シャトル", "Crater shuttle bus (Japanese)", U["shuttle"]), L_ASOSEN],
    rows=[row("bus", "阿蘇駅前13:25 → 山上14:00。山上14:25 → 草千里14:30（火口へ行ける日は14:50 → 14:55）", "Aso Station 13:25 → summit 14:00. Summit 14:25 → Kusasenri 14:30 (on crater-open days 14:50 → 14:55)"),
          row("hours", "山上ターミナル9:00〜16:30。阿蘇山公園道路は12月1日〜3月19日 9:00〜17:00、3月20日〜10月31日 8:30〜18:00、11月 8:30〜17:30", "Summit terminal 9:00–16:30. Summit road open 9:00–17:00 (1 Dec–19 Mar), 8:30–18:00 (20 Mar–31 Oct), 8:30–17:30 (Nov)"),
          row("fee", "バス 阿蘇駅前〜山上1,000円、山上〜草千里330円", "Bus: Aso Station–summit ¥1,000; summit–Kusasenri ¥330"),
          row("closed", "火口は2026年9月1日から立ち入り禁止（噴火警戒レベル2）。阿蘇山上神社は2028年3月末まで工事", "Crater off-limits since 1 Sep 2026 (alert level 2). Aso Sanjo Shrine under rebuilding until end of Mar 2028")],
    notices=N_CRATER + N_TRAFFIC + N_WINTER,
    tip=T("火口の規制は阿蘇火山防災会議協議会の規制情報と気象庁、シャトルバスと山上ターミナルは産交バス、阿蘇山上神社の工事は阿蘇神社のお知らせで、2026年11月29日に確認しました。",
          "Crater status from the Aso Volcano Disaster Prevention Council and the Japan Meteorological Agency; shuttle and terminal from Sanko Bus; shrine works from Aso Shrine’s notice; all checked on 29 November 2026."),
    time=(VIS, "14:00〜14:25", "14:00–14:25"))

KUSASENRI = dict(
    id="kusasenri", name=T("草千里ヶ浜（くさせんりがはま）", "Kusasenri"), kind=T("草原", "Grassland"),
    blurb=T("烏帽子岳のふもとに広がる草原と池。馬に乗ることもできます。最後のバスの1本前、15:45発で下ります。",
            "A wide meadow and pond below Mt. Eboshi, with horse rides. Leave on the 15:45, one before the last bus."),
    caution=T("帰りは15:45発（最後の便は16:35）。冬は運休の日あり", "Leave on the 15:45 (last bus 16:35). Winter cancellations possible"),
    lat=32.88400, lng=131.05300,
    text=T("草千里は、烏帽子岳（えぼしだけ）の北のふもとにある、大きな火口の跡の草原です。真ん中に池があり、その奥に中岳の噴煙が見えます。夏は一面の緑、秋から冬は枯れ草の金色、雪の日は真っ白。草原は、毎年の野焼きと放牧で千年以上守られてきたものです（阿蘇市の観光ガイドブック）。\n\n"
           "バス停の前の展望所から見下ろしたら、草原に下りて池のそばまで歩いてみてください。池までは片道500mほどです。乗馬体験もできます（料金と時間は要確認）。\n\n"
           "バス停の前の阿蘇火山博物館（9:00〜17:00、最終入館16:30、大人1,300円）は、火口のライブ映像と阿蘇の成り立ちの展示。見て回るのに40〜50分です。毎年1月14日と7月14日は休館。\n\n"
           "駐車場の向かいに、食堂やカフェ、土産物の店があります（時間は要確認）。\n\n"
           "帰りは15:45発のバスで阿蘇駅前16:13着。最後の便は16:35発ですが、混む便で、乗れないことがあります。",
           "Kusasenri is a grassland in an old crater at the northern foot of Mt. Eboshi, with a pond in the middle and Nakadake’s plume beyond. Green all over in summer, golden from autumn to winter, white after snow. The grassland has been kept open for over a thousand years by yearly burning and grazing (Aso City guidebook).\n\n"
           "Look down from the viewpoint in front of the bus stop, then walk out across the grass to the pond, about 500 m each way. Horse rides are available (prices and hours unconfirmed).\n\n"
           "The Aso Volcano Museum by the bus stop (9:00–17:00, last entry 16:30, adults ¥1,300) shows live footage of the crater and how Aso formed; allow 40–50 minutes. Closed every 14 January and 14 July.\n\n"
           "Across the car park are a restaurant, a café and souvenir shops (hours unconfirmed).\n\n"
           "Leave on the 15:45 bus (Aso Station 16:13). The last bus is at 16:35, but it is often crowded and you may not get on."),
    gmaps=[gm("草千里ヶ浜", "Kusasenri", 32.88147, 131.05355, "草千里ヶ浜"), gm("阿蘇火山博物館", "Aso Volcano Museum", 32.88553, 131.05214, "阿蘇火山博物館")],
    links=[link("official", "阿蘇火山博物館", "Aso Volcano Museum (Japanese)", U["muse"]), L_ASOSEN, L_UNKO],
    rows=[row("bus", "帰り 草千里15:45 → 阿蘇駅前16:13（最後の便は16:35 → 17:03）", "Back: Kusasenri 15:45 → Aso Station 16:13 (last bus 16:35 → 17:03)"),
          row("hours", "阿蘇火山博物館 9:00〜17:00（最終入館16:30）。1月14日・7月14日休館", "Volcano Museum 9:00–17:00 (last entry 16:30). Closed 14 Jan and 14 Jul"),
          row("fee", "草原は無料。博物館 大人1,300円・小学生650円・65歳以上1,100円", "Grassland free. Museum adults ¥1,300, primary pupils ¥650, 65+ ¥1,100")],
    notices=N_TRAFFIC + N_WINTER,
    cash=True,
    tip=T("博物館は公式サイトのご利用案内、バスは産交バスの時刻表（2026年5月11日現在）で、2026年11月29日に確認しました。乗馬と食堂の料金・時間は確認できていません。",
          "Museum checked on its website and the bus on Sanko Bus’s timetable (as of 11 May 2026) on 29 November 2026. Horse-riding and restaurant prices and hours could not be confirmed."),
    time=(VIS, "14:30〜15:45（山上に行かない日は13:51から）", "14:30–15:45 (from 13:51 if you skip the summit)"))

DAIKANBO = dict(
    id="daikanbo", name=T("大観峰（だいかんぼう）", "Daikanbo"), kind=T("展望所・土日祝", "Viewpoint (weekends)"),
    blurb=T("北の外輪山のいちばん高い所から、カルデラと阿蘇五岳を見渡します。バスが近くまで行くのは土日祝だけ。",
            "The highest point of the northern caldera rim, looking over the caldera to the five peaks. The bus only goes close at weekends and on holidays."),
    caution=T("土日祝だけ（阿蘇駅前14:25発、帰りは15:43発）", "Weekends and holidays only (Aso Station 14:25, back 15:43)"),
    lat=32.99567, lng=131.06709,
    text=T("大観峰は、阿蘇の北の外輪山のいちばん高い所（阿蘇市の観光ガイドブック）。眼下に田んぼと町の広がるカルデラ、その向こうに阿蘇五岳が横になって見えます。五岳の形は、お釈迦様が横たわった姿にたとえられます。\n\n"
           "展望所の近くまで行くバス（産交バス 杖立行き）は、土曜・日曜・祝日だけです。阿蘇駅前（のりばC）14:25発で大観峰15:05着、片道860円。展望所まではバス停から歩いて10分ほど。帰りは大観峰15:43発で、内牧16:06、阿蘇駅前16:23着。38分しかないので、展望所まで行ったらすぐ戻るつもりで。平日は、展望所から約2km下の「大観峰入口」までしかバスが行きません。\n\n"
           "この日は阿蘇神社をやめて、阿蘇駅で降ります（11:27）。11:50のバスで草千里（12:16、お昼もここで）、13:20発で阿蘇駅13:48、14:25のバスで大観峰へ。\n\n"
           "大観峰の雲海は、秋から冬の晴れた朝のもの。このバスの時刻では見られません。",
           "Daikanbo is the highest point of Aso’s northern caldera rim (Aso City guidebook). Below you the caldera floor of rice fields and towns; beyond it the five peaks of Aso lie in a line, likened to the reclining Buddha.\n\n"
           "The bus that goes close to the viewpoint (Sanko Bus for Tsuetate) runs only on Saturdays, Sundays and holidays: Aso Station (stop C) 14:25 → Daikanbo 15:05, ¥860. The viewpoint is about 10 minutes’ walk from the stop. Back at 15:43 (Uchinomaki 16:06, Aso Station 16:23). You only have 38 minutes, so walk out and come straight back. On weekdays the bus only goes to Daikanbo-iriguchi, about 2 km below.\n\n"
           "On this day skip Aso Shrine and get off at Aso (11:27). Take the 11:50 bus to Kusasenri (12:16, have lunch there), the 13:20 back to Aso Station (13:48), then the 14:25 to Daikanbo.\n\n"
           "Daikanbo’s sea of clouds is a morning thing in autumn and winter; you will not see it at these bus times."),
    gmaps=[gm("大観峰 展望所", "Daikanbo viewpoint", 32.99567, 131.06709, "大観峰 阿蘇市")],
    links=[link("timetable", "大観峰のバス停の時刻表（産交バス）", "Daikanbo bus stop timetable (Sanko Bus, Japanese)", U["nv_dk"])],
    rows=[row("bus", "土日祝：阿蘇駅前（のりばC）14:25 → 大観峰15:05。帰り 大観峰15:43 → 内牧16:06 → 阿蘇駅前16:23", "Weekends/holidays: Aso Station (stop C) 14:25 → Daikanbo 15:05. Back 15:43 → Uchinomaki 16:06 → Aso Station 16:23"),
          row("bus", "朝の便：阿蘇駅前11:00 → 大観峰11:40、帰り12:18 → 阿蘇駅前12:58", "Morning run: Aso Station 11:00 → Daikanbo 11:40, back 12:18 → Aso Station 12:58"),
          row("fee", "阿蘇駅前〜大観峰 860円", "Aso Station–Daikanbo ¥860")],
    notices=N_BUSPAY + N_NOYAKI,
    cash=True,
    tip=T("バスの時刻と運賃は産交バスの時刻表検索（大観峰のバス停、2024年10月1日改定）で、2026年11月29日に確認しました。展望所までの歩く時間は地図（OpenStreetMap）から。",
          "Bus times and fare checked on Sanko Bus’s timetable search (Daikanbo stop, revised 1 October 2024) on 29 November 2026. The walk to the viewpoint is from the map (OpenStreetMap)."),
    time=(VIS, "土日祝 15:05〜15:43", "Weekends/holidays 15:05–15:43"))


def asoeki_spot(course):
    stay = course == "stay"
    yume_ja = ("阿蘇駅から歩いて3分の阿蘇坊中（ぼうちゅう）温泉「夢の湯」は、阿蘇市の温泉館です。茶色がかった温泉で、屋根つきの露天風呂、サウナと水風呂、畳の休憩所があります。10:00〜22:00（受付21:30まで）、400円。第1・3月曜休み（祝日なら翌日）。無料の足湯もあります（阿蘇市の観光ガイドブック、2024年11月）。タトゥーの決まりは確認できていません。入る前に受付で聞いてください（電話0967-35-5777）。足湯なら誰でも入れます。")
    yume_en = ("Yume-no-yu, Aso Botchu Onsen, three minutes from Aso Station, is Aso City’s public bathhouse: brownish iron-rich water, a covered outdoor bath, sauna and cold plunge, and a tatami rest room. 10:00–22:00 (last entry 21:30), ¥400. Closed on the first and third Monday (next day if a holiday). There is a free footbath too (Aso City guidebook, November 2024). Its tattoo policy could not be confirmed: ask at the desk before going in (tel. 0967-35-5777). Anyone can use the footbath.")
    if stay:
        text = T("1日目は阿蘇駅のまわりに泊まります。2日目は阿蘇駅8:05の列車で出るので、駅から歩ける宿が楽です。\n\n" + yume_ja + "\n\n"
                 "晩ごはんは宿でとるか、宿で近くの店を聞いてください（駅のまわりで夜に開いている店は確認できていません）。\n\n"
                 "温泉街に泊まりたいなら内牧（うちのまき）温泉。阿蘇駅前から17:15発の杖立行きのバス（のりばC、毎日）で20分ほど。大観峰に行った土日祝は、帰りのバスを内牧（16:06）で降ります。内牧は、JRの内牧駅から約4km離れています。2日目の朝8:05の列車に乗るには、阿蘇駅までタクシー（料金は要確認）。",
                 "On the first night stay near Aso Station. On day two you leave on the 8:05 train, so a place within walking distance of the station is easiest.\n\n" + yume_en + "\n\n"
                 "Have dinner at your inn, or ask there for a nearby restaurant (we could not confirm places open in the evening around the station).\n\n"
                 "For an onsen town, stay at Uchinomaki Onsen: the 17:15 bus for Tsuetate (stop C, daily) takes about 20 minutes. If you went to Daikanbo at the weekend, get off the return bus at Uchinomaki (16:06). Uchinomaki is about 4 km from JR Uchinomaki Station: to catch the 8:05 train from Aso on day two, take a taxi to Aso Station (fare unconfirmed).")
        rows = [row("hours", "夢の湯 10:00〜22:00（受付21:30まで）。第1・3月曜休み（祝日なら翌日）", "Yume-no-yu 10:00–22:00 (last entry 21:30). Closed 1st and 3rd Monday (next day if a holiday)"),
                row("fee", "夢の湯 400円（小学生200円）。足湯は無料", "Yume-no-yu ¥400 (primary pupils ¥200). Footbath free"),
                row("tattoo", "夢の湯：公式の記載なし（要確認）。足湯は誰でも", "Yume-no-yu: not stated (please check). Footbath: anyone"),
                row("bus", "内牧温泉へ：阿蘇駅前17:15（杖立行き、のりばC）。平日は16:40発（内牧経由の循環）も", "To Uchinomaki Onsen: Aso Station 17:15 (for Tsuetate, stop C); on weekdays also the 16:40 loop via Uchinomaki")]
        blurb = T("駅から3分の温泉「夢の湯」。2日目は8:05の列車で出るので、駅の近くに泊まると楽。",
                  "Yume-no-yu baths three minutes from the station. Day two starts with the 8:05 train, so stay close.")
        name = T("阿蘇駅のまわりに泊まる（夢の湯）", "Stay near Aso Station (Yume-no-yu)")
        kind = T("温泉・泊まる", "Onsen & overnight")
        caution = T("夢の湯のタトゥーの決まりは要確認。第1・3月曜休み", "Yume-no-yu tattoo policy unconfirmed. Closed 1st and 3rd Mon")
        tm = (VIS, "16:15〜（泊まる）", "From 16:15 (overnight)")
    else:
        text = T(yume_ja + "\n\n"
                 "16:13に阿蘇駅前に着いたら、お風呂に1時間。阿蘇駅の隣は、土産物の店がある道の駅です。\n\n"
                 "帰りの列車（12月3日・5日の乗換案内）：\n"
                 "・阿蘇17:25（九州横断特急6号）→熊本18:48、19:02の新幹線で博多19:40。乗車券3,740円＋特急券3,640円。\n"
                 "・阿蘇17:50（普通、肥後大津で乗り換え）→熊本19:21、19:38の新幹線で博多20:16。3,740円＋2,890円。\n"
                 "・18:42発なら博多21:07。最後は19:52発（博多22:45）。\n"
                 "晩ごはんは、熊本駅で途中下車するか、博多に戻ってから。阿蘇・宮地はICカードが使えないので、帰りも紙のきっぷを買います。",
                 yume_en + "\n\n"
                 "Arriving at Aso Station at 16:13, you have an hour for a bath. Next to the station is a roadside station with souvenir shops.\n\n"
                 "Trains back (route planner, 3 and 5 December):\n"
                 "• Aso 17:25 (Kyushu Odan Tokkyu No. 6) → Kumamoto 18:48, 19:02 shinkansen → Hakata 19:40. Fare ¥3,740 + limited express ¥3,640.\n"
                 "• Aso 17:50 (local, change at Higo-Ozu) → Kumamoto 19:21, 19:38 shinkansen → Hakata 20:16. ¥3,740 + ¥2,890.\n"
                 "• The 18:42 reaches Hakata at 21:07. The last is the 19:52 (Hakata 22:45).\n"
                 "Eat dinner at Kumamoto Station on the way, or back in Hakata. IC cards do not work at Aso, so buy a paper ticket for the way back too.")
        rows = [row("train", "阿蘇17:25（九州横断特急6号）→熊本18:48→博多19:40。17:50→博多20:16。18:42→博多21:07。最終19:52→博多22:45", "Aso 17:25 (Odan Tokkyu 6) → Kumamoto 18:48 → Hakata 19:40. 17:50 → Hakata 20:16. 18:42 → 21:07. Last 19:52 → 22:45"),
                row("hours", "夢の湯 10:00〜22:00（受付21:30まで）。第1・3月曜休み（祝日なら翌日）", "Yume-no-yu 10:00–22:00 (last entry 21:30). Closed 1st and 3rd Monday (next day if a holiday)"),
                row("fee", "夢の湯 400円（小学生200円）。足湯は無料", "Yume-no-yu ¥400 (primary pupils ¥200). Footbath free"),
                row("tattoo", "夢の湯：公式の記載なし（要確認）。足湯は誰でも", "Yume-no-yu: not stated (please check). Footbath: anyone")]
        blurb = T("駅から3分の温泉「夢の湯」で1時間。17:25の特急なら博多19:40着。",
                  "An hour at Yume-no-yu baths, three minutes from the station. The 17:25 gets you to Hakata at 19:40.")
        name = T("阿蘇駅で夢の湯、そして帰り", "Yume-no-yu at Aso Station, then home")
        kind = T("温泉・帰り", "Onsen & return")
        caution = T("夢の湯のタトゥーの決まりは要確認。第1・3月曜休み", "Yume-no-yu tattoo policy unconfirmed. Closed 1st and 3rd Mon")
        tm = (VIS, "16:15〜17:15、帰り17:25", "16:15–17:15, train 17:25")
    return dict(
        id="asoeki", name=name, kind=kind, blurb=blurb, caution=caution,
        lat=32.93651, lng=131.07884, text=text,
        gmaps=[gm("阿蘇坊中温泉 夢の湯", "Yume-no-yu", 32.93651, 131.07884, "阿蘇坊中温泉 夢の湯"), gm("阿蘇駅", "Aso Station", 32.93740, 131.08006, "阿蘇駅 熊本")],
        links=[link("info", "温泉（阿蘇市の観光ガイドブック PDF）", "Hot springs (Aso City guidebook, PDF, Japanese)", U["guide_onsen"]),
               link("timetable", "乗換案内（阿蘇→博多、12月3日）", "Route planner: Aso to Hakata (3 Dec, Japanese)", q("阿蘇", "博多", D1, "17:20"))],
        rows=rows, notices=[], cash=True,
        tip=T("夢の湯は阿蘇市の観光ガイドブック（2024年11月発行）、列車は乗換案内（2026年12月3日・5日）で、2026年11月29日に確認しました。夢の湯の支払い方法とタトゥーの決まりは確認できていません。",
              "Yume-no-yu from Aso City’s tourist guidebook (published November 2024) and trains on a route planner (3 and 5 December 2026), checked 29 November 2026. Yume-no-yu’s payment methods and tattoo policy could not be confirmed."),
        time=tm)


TATENO = dict(
    id="tateno", name=T("2日目：立野からバスで南阿蘇へ", "Day 2: bus from Tateno to Minami-Aso"), kind=T("出発・電車とバス", "Start: train & bus"),
    blurb=T("阿蘇8:05の列車で立野へ。9:00の村のバスで、白川水源の入口まで。",
            "The 8:05 train from Aso to Tateno, then the 9:00 village bus to the Shirakawa spring."),
    caution=T("ゆるっとバスは1日4本。立野駅9:00発に乗る", "The village bus runs four times a day: catch the 9:00"),
    lat=32.87749, lng=130.96553,
    text=T("2日目は、阿蘇山の南側、南郷谷（なんごうだに）へ。阿蘇の北と南の谷をつなぐバスはないので、西の入口の立野（たての）まで列車で戻って、南阿蘇に入ります。\n\n"
           "阿蘇8:05発の普通列車（肥後大津行き）で立野8:33着、450円。立野は、列車が向きを変えて坂を登る「スイッチバック」の駅です。\n\n"
           "立野駅前から9:00発の南阿蘇ゆるっとバス（白水ルート、毎日）に乗り、白川水源入口9:32着（500円）。立野で30分ほど待ちます。\n\n"
           "南阿蘇鉄道の列車で行く場合は、立野9:42発（肥後大津から直通の普通列車）で南阿蘇白川水源10:09着。白川水源は短くなりますが、立野で1時間待つかわりに、そのまま高森（10:15）へ行けます。\n\n"
           "南阿蘇だけなら、福岡から日帰りもできます。博多7:24発の新幹線で熊本8:12、8:25発の九州横断特急で肥後大津9:03、9:26発の南阿蘇鉄道直通の列車で高森10:15着（乗換案内）。上色見熊野座神社と休暇村南阿蘇のあと、白川水源は帰りに（高森14:34→南阿蘇白川水源14:40、16:46発→立野17:11→博多19:13）。",
           "Day two goes to the southern valley of Aso, Nango-dani. No bus links the northern and southern valleys, so you go back by train to Tateno, the western gateway, and enter Minami-Aso from there.\n\n"
           "Take the 8:05 local from Aso (for Higo-Ozu) to Tateno (8:33), ¥450. Tateno is a switchback station where trains reverse to climb.\n\n"
           "From outside Tateno Station take the 9:00 Minami-Aso Yurutto community bus (Hakusui route, daily) to Shirakawa Suigen Iriguchi (9:32), ¥500. You wait about half an hour at Tateno.\n\n"
           "Alternatively take the Minamiaso Railway: the 9:42 from Tateno (a local through from Higo-Ozu) reaches Minamiaso-Shirakawasuigen at 10:09. Less time at the spring, but it goes straight on to Takamori (10:15).\n\n"
           "Minami-Aso on its own also works as a day trip from Fukuoka: the 7:24 shinkansen from Hakata to Kumamoto (8:12), the 8:25 Kyushu Odan Tokkyu to Higo-Ozu (9:03), and the 9:26 Minamiaso Railway through train to Takamori (10:15) (route planner). After the shrine and Kyukamura, see the spring on the way back (Takamori 14:34 → Minamiaso-Shirakawasuigen 14:40; 16:46 → Tateno 17:11 → Hakata 19:13)."),
    gmaps=[gm("立野駅", "Tateno Station", 32.87749, 130.96553, "立野駅 熊本")],
    links=[L_YURU, link("info", "ゆるっとバスの運賃表（PDF）", "Yurutto bus fare table (PDF)", U["yuru_fare"]), L_MT],
    rows=[row("train", "阿蘇8:05（普通）→立野8:33、450円", "Aso 8:05 (local) → Tateno 8:33, ¥450"),
          row("bus", "立野駅9:00（ゆるっとバス 白水ルート）→白川水源入口9:32→高森駅前9:43", "Tateno Station 9:00 (Yurutto bus, Hakusui route) → Shirakawa Suigen Iriguchi 9:32 → Takamori-ekimae 9:43"),
          row("fee", "バス 立野駅〜白川水源入口500円、〜高森駅前550円", "Bus: Tateno–Shirakawa Suigen ¥500, to Takamori ¥550")],
    notices=N_BUSPAY,
    tip=T("列車は乗換案内（2026年12月3日・5日）、バスは産交バスの時刻表（2023年7月16日現在）と運賃表（2025年10月1日改定）、南阿蘇鉄道は2026年12月1日改正の時刻表で、2026年11月29日に確認しました。",
          "Train on a route planner (3 and 5 December 2026); bus on Sanko Bus’s timetable (as of 16 July 2023) and fare table (1 October 2025); Minamiaso Railway on its timetable from 1 December 2026; checked 29 November 2026."),
    time=(DEP, "8:05（阿蘇駅）", "8:05 from Aso Station"))

SHIRAKAWA = dict(
    id="shirakawa", name=T("白川水源（しらかわすいげん）", "Shirakawa spring"), kind=T("湧き水", "Spring"),
    blurb=T("砂を巻き上げて湧く、透き通った水。熊本市を流れる白川のはじまり。",
            "Crystal water welling up through the sand: the source of the river that flows through Kumamoto."),
    lat=32.82447, lng=131.09453,
    text=T("白川水源は、熊本市の真ん中を流れる白川の源流です。池の底の砂が動いて見えるほど、水が勢いよく湧いています。現地の案内板によると、湧く量は「毎分60トン」（2025年3月の時点）。水は飲めて、くんで持ち帰る人のために空のボトルも売っています。\n\n"
           "入口で協力金を払って入ります（金額は要確認）。バス停「白川水源入口」から歩いてすぐ。池をひと回りして、15〜20分で見られます。\n\n"
           "9:32にバスを降りたら、10:00ごろに南阿蘇鉄道の南阿蘇白川水源駅（歩いて7分）へ。10:09発の列車で高森10:15着（230円）。\n\n"
           "写真の3枚目と4枚目は、2025年3月の雨の日のもの。阿蘇の草原にしみ込んだ雨が、ここで湧いています。",
           "Shirakawa Suigen is the source of the Shirakawa river that runs through the middle of Kumamoto city. The water wells up so strongly that the sand on the bottom moves. According to the sign on site, 60 tonnes a minute (as of March 2025). You can drink it, and empty bottles are sold for people who want to take some home.\n\n"
           "You pay a conservation contribution at the entrance (amount unconfirmed). A short walk from the Shirakawa Suigen Iriguchi bus stop. Fifteen to twenty minutes is enough to walk around the pool.\n\n"
           "Getting off the bus at 9:32, walk to Minamiaso-Shirakawasuigen Station (7 minutes) by about 10:00 and take the 10:09 train to Takamori (10:15, ¥230).\n\n"
           "The third and fourth photos were taken on a rainy day in March 2025. This is rain that soaked into Aso’s grasslands, coming back up."),
    gmaps=[gm("白川水源", "Shirakawa spring", 32.82447, 131.09453, "白川水源 南阿蘇村"),
           gm("南阿蘇白川水源駅", "Minamiaso-Shirakawasuigen Station", 32.82220, 131.09162, "南阿蘇白川水源駅")],
    links=[L_MT, link("info", "南阿蘇鉄道の運賃（2026年10月から）", "Minamiaso Railway fares from Oct 2026 (PDF)", U["mt_fare"])],
    rows=[row("train", "南阿蘇白川水源10:09 → 高森10:15、230円", "Minamiaso-Shirakawasuigen 10:09 → Takamori 10:15, ¥230"),
          row("fee", "協力金（金額は要確認）", "Conservation contribution (amount unconfirmed)")],
    notices=[],
    cash=True,
    tip=T("南阿蘇鉄道の時刻（2026年12月1日改正）と運賃（2026年10月1日改定）は公式サイトで、2026年11月29日に確認しました。白川水源の協力金と時間は、南阿蘇村の公式の情報で確認できていません。",
          "Minamiaso Railway times (from 1 December 2026) and fares (from 1 October 2026) checked on its website on 29 November 2026. The spring’s contribution and hours could not be confirmed with Minami-Aso Village."),
    time=(VIS, "9:35〜10:00", "9:35–10:00"))

KAMISHIKIMI = dict(
    id="kamishikimi", name=T("上色見熊野座神社（かみしきみくまのいますじんじゃ）", "Kamishikimi Kumanoimasu Shrine"), kind=T("神社", "Shrine"),
    blurb=T("杉の森に苔むした灯籠と鳥居が続く参道。奥には大岩に穴のあいた穿戸岩。",
            "Mossy lanterns and torii up through a cedar forest, and a huge rock with a hole through it behind the shrine."),
    caution=T("バスは1日4本の循環。石段は苔で滑りやすい", "Loop bus four times a day. Mossy steps are slippery"),
    lat=32.85380, lng=131.15850,
    text=T("杉の森の中に、苔むした石灯籠がずらりと並ぶ参道が続きます。いくつもの鳥居をくぐって石段を上ると、森の奥に小さな社殿。社殿の奥には、大きな岩に穴があいた穿戸岩（うげといわ）もあります。3月でも、朝はうっすら雪が残ることがあります（2025年3月18日の朝など）。帰りの道からは根子岳（ねこだけ）のぎざぎざの山並みがよく見えます。\n\n"
           "高森駅前10:30発の高森町民バス（上色見熊野座神社線、毎日、200円）で、上色見熊野座神社入口10:46着。バス停から歩いてすぐです。\n\n"
           "このバスは町をひと回りする循環で、神社の前を通るのは1日4回（7:39〔平日だけ〕・10:46・13:56・16:43）。10:46に降りると、次のバスは13:56です。神社と穿戸岩で1時間ほど過ごしたら、歩いて40分の休暇村南阿蘇へ向かうのがおすすめ。お昼と温泉のあと、14:10のバスで高森駅前に戻れます。\n\n"
           "石段は苔と落ち葉で滑りやすいので、歩きやすい靴で。冬は朝に凍ることがあります。",
           "A path of mossy stone lanterns runs up through the cedar forest. Pass under torii after torii and climb the steps to a small shrine deep in the woods. Behind it is Ugeto-iwa, a huge rock with a hole right through it. Even in March there can be a light dusting of snow in the morning (as on 18 March 2025). On the way out there is a clear view of the jagged ridge of Mt. Nekodake.\n\n"
           "Take the 10:30 Takamori town bus (the line to Kamishikimi shrine, daily, ¥200) from Takamori-ekimae to the shrine stop, 上色見熊野座神社入口 (10:46). The shrine is a short walk from the stop.\n\n"
           "The bus is a loop around the town and passes the shrine only four times a day (7:39 weekdays only, 10:46, 13:56, 16:43). Get off at 10:46 and the next bus is at 13:56. After about an hour at the shrine and the rock, walk 40 minutes to Kyukamura Minami-Aso for lunch and a bath, then take the 14:10 bus back to Takamori.\n\n"
           "The steps are slippery with moss and leaves: wear good shoes. In winter they can be icy in the morning."),
    gmaps=[gm("上色見熊野座神社", "Kamishikimi Kumanoimasu Shrine", 32.85380, 131.15850, "上色見熊野座神社")],
    links=[L_TK],
    rows=[row("bus", "高森駅前10:30 → 上色見熊野座神社入口10:46（200円）。神社の前を通るのは7:39（平日）・10:46・13:56・16:43", "Takamori-ekimae 10:30 → shrine stop 10:46 (¥200). The bus passes the shrine at 7:39 (weekdays), 10:46, 13:56, 16:43"),
          row("hours", "境内は自由に参拝できます", "Grounds always open"),
          row("fee", "無料", "Free")],
    notices=N_BUSPAY,
    tip=T("バスは産交バス（高森町民バス）の時刻表（2025年7月1日改正）で、2026年11月29日に確認しました。",
          "Bus checked on the Takamori town bus timetable (Sanko Bus, revised 1 July 2025) on 29 November 2026."),
    time=(VIS, "10:46〜11:45", "10:46–11:45"))

KYUKAMURA = dict(
    id="kyukamura", name=T("休暇村南阿蘇（お昼と温泉）", "Kyukamura Minami-Aso: lunch and a bath"), kind=T("お昼・温泉", "Lunch & onsen"),
    blurb=T("阿蘇五岳を正面に見る温泉ホテル。昼ごはんと日帰り温泉。14:10のバスで高森へ。",
            "A hot-spring hotel facing the five peaks of Aso. Lunch and a day bath, then the 14:10 bus to Takamori."),
    caution=T("日帰り温泉は14:30受付終了。タトゥーの決まりは要確認", "Day bath: last entry 14:30. Tattoo policy unconfirmed"),
    lat=32.84412, lng=131.14822,
    text=T("神社から車道沿いに歩いて40分ほど（約2.6km）。休暇村南阿蘇は、根子岳・高岳など阿蘇五岳を正面に見る、高原のホテルです。\n\n"
           "・お昼：レストランの昼（宿に泊まらない人も）11:30〜14:00（英語の公式ページ）\n"
           "・日帰り温泉：11:30〜15:00（受付14:30まで）、800円（4歳以上）。露天風呂から阿蘇五岳が見えます\n"
           "・売店 7:30〜20:30。高森の高菜漬けやお酒、味噌など\n"
           "タトゥーの決まりは公式サイトに書かれていません。入る前にフロントで聞いてください（電話0967-62-2111）。\n\n"
           "帰りは、ホテルの入口のバス停「休暇村南阿蘇」から14:10発の高森町民バスで、高森駅前14:24着（200円）。\n\n"
           "神社のあと歩かない人は、神社入口のバス停で13:56のバスを待ちます（同じく高森駅前14:24着）。",
           "About 40 minutes’ walk (about 2.6 km) from the shrine along the road. Kyukamura Minami-Aso is a highland hotel facing the five peaks of Aso, Nekodake and Takadake among them.\n\n"
           "• Lunch: the restaurant serves visitors 11:30–14:00 (English official page)\n"
           "• Day bath: 11:30–15:00 (last entry 14:30), ¥800 (age 4 and over); the outdoor bath looks at the five peaks\n"
           "• Shop 7:30–20:30, with Takamori pickled greens, sake and miso\n"
           "The tattoo policy is not on the website: ask at the front desk before going in (tel. 0967-62-2111).\n\n"
           "Back: the 14:10 Takamori town bus from the “Kyukamura Minami-Aso” stop at the hotel entrance to Takamori-ekimae (14:24), ¥200.\n\n"
           "If you would rather not walk after the shrine, wait at the shrine stop for the 13:56 bus (also Takamori 14:24)."),
    gmaps=[gm("休暇村南阿蘇", "Kyukamura Minami-Aso", 32.84412, 131.14822, "休暇村南阿蘇")],
    links=[link("official", "休暇村南阿蘇 日帰り温泉", "Kyukamura Minami-Aso: day bathing", U["kyuka"], U["kyuka_en"]), L_TK],
    rows=[row("hours", "昼ごはん11:30〜14:00。日帰り温泉11:30〜15:00（受付14:30まで）", "Lunch 11:30–14:00. Day bath 11:30–15:00 (last entry 14:30)"),
          row("fee", "日帰り温泉800円（4歳以上）", "Day bath ¥800 (age 4 and over)"),
          row("tattoo", "公式の記載なし（要確認）", "Not stated (please check)"),
          row("bus", "休暇村南阿蘇14:10 → 高森駅前14:24（200円）", "Kyukamura Minami-Aso 14:10 → Takamori-ekimae 14:24 (¥200)")],
    notices=[],
    tip=T("休暇村南阿蘇の公式サイト（日帰り入浴のページと英語のページ）で2026年11月29日に確認しました。歩く時間は地図（OpenStreetMap）から。",
          "Checked on Kyukamura Minami-Aso’s website (day-bathing page and English page) on 29 November 2026. Walking time from the map (OpenStreetMap)."),
    time=(VIS, "12:25〜14:10", "12:25–14:10"))

TAKAMORI = dict(
    id="takamori", name=T("高森駅から南阿蘇鉄道で帰る", "Home on the Minamiaso Railway from Takamori"), kind=T("帰り・電車", "Return: train"),
    blurb=T("1両の列車で南郷谷を立野へ。博多には17:21着。",
            "A one-car train down the southern valley to Tateno; Hakata by 17:21."),
    lat=32.81933, lng=131.12253,
    text=T("高森は南阿蘇鉄道の終点。2016年の熊本地震で長く止まっていた鉄道で、2023年7月に全線がまた走るようになりました。今は朝と午前の一部の列車が、JRの肥後大津まで乗り入れています。\n\n"
           "高森14:34発で立野15:05着（550円）。南阿蘇鉄道はクレジットカードのタッチ決済も使えます。途中の阿蘇白川駅は、白い教会のような駅舎です（写真は2025年3月、雪の日）。\n\n"
           "立野15:15発の普通列車（肥後大津で乗り換え）で熊本16:15、16:42の新幹線で博多17:21着（乗車券3,300円＋2,890円、乗換案内）。立野16:26発の特急あそぼーい！4号なら博多18:09。\n\n"
           "高森をもう少し歩きたい日は、高森16:40発（立野17:11）、立野17:17発で博多19:13着。\n\n"
           "春から秋の土日祝には、窓のないトロッコ列車「ゆうすげ号」が走ります（2026年は11月30日まで。2027年の運行日は公式サイトで）。",
           "Takamori is the end of the Minamiaso Railway. The line was cut for years by the 2016 Kumamoto earthquakes and reopened throughout in July 2023; some morning trains now run through to JR Higo-Ozu.\n\n"
           "Take the 14:34 from Takamori to Tateno (15:05), ¥550. The Minamiaso Railway also takes contactless credit cards. On the way, Aso-Shirakawa Station looks like a small white church (photo: a snowy day in March 2025).\n\n"
           "From Tateno, the 15:15 local (change at Higo-Ozu) reaches Kumamoto at 16:15; the 16:42 shinkansen gets to Hakata at 17:21 (fare ¥3,300 + ¥2,890, per a route planner). The 16:26 Aso Boy! No. 4 from Tateno reaches Hakata at 18:09.\n\n"
           "To spend longer in Takamori, take the 16:40 (Tateno 17:11) and the 17:17 from Tateno: Hakata 19:13.\n\n"
           "From spring to autumn an open-sided trolley train, the Yusuge, runs at weekends and on holidays (until 30 November in 2026; see the official site for 2027)."),
    gmaps=[gm("高森駅", "Takamori Station", 32.81933, 131.12253, "高森駅 南阿蘇鉄道")],
    links=[L_MT, link("official", "トロッコ列車 ゆうすげ号", "Yusuge trolley train (Japanese)", U["mt_trolley"]),
           link("timetable", "乗換案内（立野→博多、12月3日）", "Route planner: Tateno to Hakata (3 Dec, Japanese)", q("立野", "博多", D1, "15:05"))],
    rows=[row("train", "高森14:34 → 立野15:05（550円）。立野15:15 → 熊本16:15 → 博多17:21", "Takamori 14:34 → Tateno 15:05 (¥550). Tateno 15:15 → Kumamoto 16:15 → Hakata 17:21"),
          row("train", "遅い帰り：高森16:40 → 立野17:11、17:17 → 熊本18:21 → 博多19:13", "Later: Takamori 16:40 → Tateno 17:11, 17:17 → Kumamoto 18:21 → Hakata 19:13"),
          row("fee", "立野→博多 乗車券3,300円＋新幹線2,890円（乗換案内）", "Tateno → Hakata: fare ¥3,300 + shinkansen ¥2,890 (route planner)")],
    notices=[],
    tip=T("南阿蘇鉄道の時刻（2026年12月1日改正）と運賃（2026年10月1日改定）は公式サイト、JRは乗換案内（2026年12月3日・5日）で、2026年11月29日に確認しました。",
          "Minamiaso Railway times (from 1 December 2026) and fares (from 1 October 2026) from its website; JR on a route planner (3 and 5 December 2026); checked 29 November 2026."),
    time=(DEP, "14:34（高森駅）", "14:34 from Takamori"))


def strip(d):
    d = dict(d)
    d.pop("photo_id", None)
    return d


COURSES = [
    dict(file=f"{ID}.json", course="day",
         spots=[strip(start_spot("day")), ASOJINJA, KOMEZUKA, NAKADAKE, KUSASENRI, DAIKANBO, asoeki_spot("day")],
         note="福岡から日帰り。博多9:06→宮地11:32→阿蘇神社と門前町でお昼→宮地13:02→阿蘇13:07→13:25のバス（米塚は右側）→山上14:00→14:25→草千里14:30→15:45→阿蘇駅前16:13→夢の湯→阿蘇17:25→博多19:40。土日祝は大観峰に替えられる。",
         sections=[(1, 1, T("福岡から", "From Fukuoka"), T("博多9:06→宮地11:32", "Hakata 9:06 → Miyaji 11:32")),
                   (2, 2, T("宮地", "Miyaji"), T("阿蘇神社と門前町でお昼", "Aso Shrine and lunch")),
                   (3, 5, T("阿蘇山", "Mt. Aso"), T("バスで米塚・山上・草千里", "By bus: Komezuka, the summit, Kusasenri")),
                   (6, 6, T("北の外輪山", "Northern rim"), T("土日祝だけ", "Weekends and holidays only")),
                   (7, 7, T("帰り", "Home"), T("夢の湯、博多19:40", "Yume-no-yu; Hakata 19:40"))],
         focus=(2, 6), auto={"hakata": "always", "asoeki": "always", "komezuka": ["nakadake", "kusasenri"]},
         default_off=["daikanbo"],
         hints=[("daikanbo", ["daikanbo"], [], ["asojinja"],
                 "大観峰に行けるのは土日祝だけです。阿蘇神社は外して、あそぼーい！を阿蘇（11:27）で降りる→11:50のバスで草千里（12:16、お昼もここで）→13:20発で阿蘇駅前13:48→14:25のバス（のりばC）で大観峰15:05→15:43発で阿蘇駅前16:23→夢の湯→阿蘇17:25か17:50の列車。",
                 "You can only reach Daikanbo at weekends and on holidays. Skip Aso Shrine and get off the Aso Boy! at Aso (11:27) → 11:50 bus to Kusasenri (12:16, lunch there) → 13:20 back to Aso Station (13:48) → 14:25 bus (stop C) to Daikanbo (15:05) → 15:43 back to Aso Station (16:23) → Yume-no-yu → the 17:25 or 17:50 train."),
                ("daikanbo", ["daikanbo"], ["asojinja"], [],
                 "大観峰と阿蘇神社は、1日では両方回れません。どちらかを外してください。",
                 "You cannot do both Daikanbo and Aso Shrine in one day. Drop one of them."),
                ("kusasenri", ["kusasenri"], [], ["nakadake", "daikanbo"],
                 "山上に行かない日は、13:51に草千里で降りて15:45発まで。阿蘇火山博物館（40〜50分）にも入れます。",
                 "Skipping the summit, get off at Kusasenri at 13:51 and stay until the 15:45. You have time for the Volcano Museum (40–50 minutes)."),
                ("hakata", ["nakadake", "kusasenri"], [], ["asojinja", "daikanbo"],
                 "阿蘇神社に行かない日は、あそぼーい！を阿蘇（11:27）で降りて、11:50のバス（のりばA）で草千里へ（12:16）。お昼は草千里で。",
                 "Not going to Aso Shrine: get off the Aso Boy! at Aso (11:27) and take the 11:50 bus (stop A) to Kusasenri (12:16). Have lunch there.")]),
    dict(file=f"{ID}-stay.json", course="stay",
         spots=[strip(start_spot("stay")), ASOJINJA, KOMEZUKA, NAKADAKE, KUSASENRI, DAIKANBO, asoeki_spot("stay"),
                TATENO, SHIRAKAWA, KAMISHIKIMI, KYUKAMURA, TAKAMORI],
         note="阿蘇に1泊。1日目は日帰りと同じで阿蘇駅のまわりに泊まる。2日目は阿蘇8:05→立野8:33、9:00のゆるっとバス→白川水源入口9:32→南阿蘇白川水源10:09→高森10:15、10:30のバス→上色見熊野座神社10:46→歩いて休暇村南阿蘇（お昼と温泉）→14:10のバス→高森14:34→立野15:05→博多17:21。",
         sections=[(1, 1, T("1日目", "Day 1"), T("博多9:06→宮地11:32", "Hakata 9:06 → Miyaji 11:32")),
                   (2, 2, T("宮地", "Miyaji"), T("阿蘇神社と門前町でお昼", "Aso Shrine and lunch")),
                   (3, 5, T("阿蘇山", "Mt. Aso"), T("バスで米塚・山上・草千里", "By bus: Komezuka, the summit, Kusasenri")),
                   (6, 6, T("北の外輪山", "Northern rim"), T("土日祝だけ", "Weekends and holidays only")),
                   (7, 7, T("泊まる", "Overnight"), T("阿蘇駅のまわり・夢の湯", "Near Aso Station; Yume-no-yu")),
                   (8, 9, T("2日目", "Day 2"), T("立野から白川水源へ", "Tateno to the Shirakawa spring")),
                   (10, 11, T("高森", "Takamori"), T("苔の参道と、阿蘇五岳を見る温泉", "The mossy shrine; a bath facing the five peaks")),
                   (12, 12, T("帰り", "Home"), T("南阿蘇鉄道、博多17:21", "Minamiaso Railway; Hakata 17:21"))],
         focus=(2, 11), auto={"hakata": "always", "asoeki": "always", "tateno": "always", "takamori": "always",
                              "komezuka": ["nakadake", "kusasenri"]},
         default_off=["daikanbo"],
         hints=[("daikanbo", ["daikanbo"], [], ["asojinja"],
                 "大観峰に行けるのは土日祝だけです。阿蘇神社は外して、あそぼーい！を阿蘇（11:27）で降りる→11:50のバスで草千里（12:16、お昼もここで）→13:20発で阿蘇駅前13:48→14:25のバス（のりばC）で大観峰15:05→15:43発のバスで阿蘇駅前16:23（内牧温泉に泊まるなら内牧16:06で降りる）。",
                 "You can only reach Daikanbo at weekends and on holidays. Skip Aso Shrine and get off the Aso Boy! at Aso (11:27) → 11:50 bus to Kusasenri (12:16, lunch there) → 13:20 back to Aso Station (13:48) → 14:25 bus (stop C) to Daikanbo (15:05) → 15:43 bus to Aso Station (16:23), or get off at Uchinomaki (16:06) if you stay at Uchinomaki Onsen."),
                ("daikanbo", ["daikanbo"], ["asojinja"], [],
                 "大観峰と阿蘇神社は、1日では両方回れません。どちらかを外してください。",
                 "You cannot do both Daikanbo and Aso Shrine in one day. Drop one of them."),
                ("kusasenri", ["kusasenri"], [], ["nakadake", "daikanbo"],
                 "山上に行かない日は、13:51に草千里で降りて15:45発まで。阿蘇火山博物館（40〜50分）にも入れます。",
                 "Skipping the summit, get off at Kusasenri at 13:51 and stay until the 15:45. You have time for the Volcano Museum (40–50 minutes)."),
                ("hakata", ["nakadake", "kusasenri"], [], ["asojinja", "daikanbo"],
                 "阿蘇神社に行かない日は、あそぼーい！を阿蘇（11:27）で降りて、宿に荷物を預けてから11:50のバス（のりばA）で草千里へ（12:16）。お昼は草千里で。",
                 "Not going to Aso Shrine: get off the Aso Boy! at Aso (11:27), leave your bags at your hotel, and take the 11:50 bus (stop A) to Kusasenri (12:16). Have lunch there."),
                ("tateno", ["kamishikimi", "kyukamura"], [], ["shirakawa"],
                 "白川水源に寄らない日は、バスを降りずに高森駅前（9:43）まで。10:30のバスまで、高森駅のまわりで。",
                 "Skipping the spring: stay on the bus to Takamori-ekimae (9:43) and wait there for the 10:30 bus."),
                ("kamishikimi", ["kamishikimi"], [], ["kyukamura"],
                 "休暇村に行かない日は、帰りは神社入口のバス停13:56発（高森駅前14:24着）。それまで約3時間あります。高森駅まで歩いて戻る（約7km、1時間半）こともできます。",
                 "Not going to Kyukamura: the bus back leaves the shrine stop at 13:56 (Takamori 14:24), about three hours later. You can also walk back to Takamori Station (about 7 km, 1½ hours)."),
                ("kyukamura", ["kyukamura"], [], ["kamishikimi"],
                 "神社に寄らない日は、高森駅前10:30のバスで休暇村南阿蘇へ（10:42）。お昼は11:30から。",
                 "Not going to the shrine: take the 10:30 bus from Takamori to Kyukamura Minami-Aso (10:42). Lunch starts at 11:30.")]),
]


def build(C):
    spots_src = C["spots"]
    N = {s["id"]: i for i, s in enumerate(spots_src, 1)}
    out_spots = []
    for no, s in enumerate(spots_src, 1):
        label, tja, ten = s["time"]
        text = {"ja": s["text"]["ja"] + f"\n\n{label[0]}：{tja}", "en": s["text"]["en"] + f"\n\n{label[1]}: {ten}"}
        text = {l: s["name"][l] + "\n\n" + text[l] for l in ("ja", "en")}
        o = {"no": no, "id": s["id"], "name": s["name"], "kind": s["kind"], "blurb": s["blurb"]}
        if s.get("caution"):
            o["caution"] = s["caution"]
        o.update(lat=s["lat"], lng=s["lng"], text=text, gmaps=s["gmaps"], links=s["links"], notices=s.get("notices", []),
                 info={"rows": s["rows"], "cash": s.get("cash", False), "tip": s["tip"], "checked": CHECKED},
                 photos=W(s["id"]))
        assert o["photos"], s["id"]
        for p in o["photos"]:
            f = p if isinstance(p, str) else p["file"]
            assert os.path.exists(f"{IMG}/{f}"), f
        out_spots.append(o)
    picks = [N[s["id"]] for s in spots_src if s["id"] not in C["auto"]]
    default = [n for n in picks if spots_src[n - 1]["id"] not in C["default_off"]]
    auto = {}
    for k, v in C["auto"].items():
        auto[str(N[k])] = {"always": True} if v == "always" else {"any": [N[x] for x in v]}
    hints = []
    for sid, any_, with_, without, ja, en in C["hints"]:
        rule = {"any": [N[x] for x in any_]}
        if with_:
            rule["andAny"] = [N[x] for x in with_]
        if without:
            rule["none"] = [N[x] for x in without]
        hints.append({"spot": N[sid], "rule": rule, "text": T(ja, en)})
    data = {
        "id": ID, "course": C["course"],
        "_note": "阿蘇（aso/ のページ専用。形は eizan-line.json と同じ）。" + C["note"]
                 + "写真は上色見熊野座神社・白川水源・南阿蘇鉄道などがオーナーの写真（2025-03）、ほかは Wikimedia Commons（scripts/aso_web_photos.json）。"
                 + "info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。このファイルは scripts/build_aso_data.py で作る（直接直さない）。",
        "sections": [{"first": a, "last": b, "area": area, "title": title} for a, b, area, title in C["sections"]],
        "focus": {"first": C["focus"][0], "last": C["focus"][1]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ（大観峰は土日祝だけなので最初は外す）。出発・泊まる・帰りは自動で入る。米塚は山上か草千里を選ぶと入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": out_spots,
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"], len(s["photos"])) for s in out_spots], "default", default)


for C in COURSES:
    build(C)
