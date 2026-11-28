#!/usr/bin/env python3
"""福岡市内の1日（fukuoka-city）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_fukuoka_city_data.py   （そのあと python3 scripts/sync_fukuoka_city.py）
- data/routes/fukuoka-city.json       … late ＝9〜10時に出る街なかの1日（10か所）。博多旧市街→ひらお→福岡城→大濠公園→博物館→福岡タワー→キャナルシティ→中洲の屋台
- data/routes/fukuoka-city-noko.json  … early＝能古島へ渡る日（7か所）。姪浜からフェリー→アイランドパーク→博物館→福岡タワー→キャナルシティ→屋台
  （late / early はコース切り替えの仕組みの名前を借りているだけ。ファイル名の違いは scripts/sync_fukuoka_city.py）
- 起点は博多駅〜天神のホテル（九州のマップの決まり、2026-11-29）。オーナーが行った場所・店は fukuoka/js/data.js にある範囲だけ一人称を使う
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → コースごとの時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- 地下鉄・西鉄バスの時刻は乗換案内の2026年12月3日（木）・5日（土）。能古島の渡船は福岡市のページ（2026年11月19日更新）、島のバスはアイランドパークの公式サイト（2025年10月1日改正）
- 写真：オーナーの写真は fukuoka/img/ と同じもの（長辺1280px、<スポットのid>-<番号>.jpg）。ネットの写真は Wikimedia Commons（<スポットのid>-w<番号>.jpg、
  クレジットは scripts/fukuoka_city_web_photos.json）。オーナーの写真が増えたら PHOTOS の先頭にファイル名を足す
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/fukuoka-city"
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


def q(f, t, day, hm, kind="d"):
    """確かめた乗換案内（Yahoo!路線情報）の検索結果のURL。day は '2026-12-03' の形"""
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": {"d": 1, "l": 2, "a": 4}[kind],
         "ticket": "ic", "expkind": 1, "shin": 1, "ex": 1, "lb": 1, "al": 1, "hb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/fukuoka_city_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
w = lambda sid, n: cc(next(x for x in WEB[sid] if x["file"] == f"{sid}-w{n}.jpg"))
own = lambda sid, *ns: [f"{sid}-{n}.jpg" for n in ns]
PHOTOS = {
    "hakata": own("hakata", 1, 2, 3, 4, 5, 6, 7),
    "tochoji": W("tochoji"),
    "kushida": own("kushida", 1) + W("kushida") + own("kushida", 2, 3),
    "hirao": own("hirao", 1, 2, 3, 4, 5),
    "castle": W("castle"),
    "ohori": W("ohori"),
    "museum": W("museum"),
    "tower": [w("tower", 1), w("tower", 2), w("tower", 4), w("tower", 3)] + own("tower", 1),
    "canal": own("canal", 1, 2, 3, 4),
    "yatai": own("yatai", 1) + [w("yatai", 1)] + own("yatai", 2) + [w("yatai", 2)] + own("yatai", 3, 4) + [w("yatai", 3)],
    "meino": W("meino"),
    "noko": [w("noko", 2), w("noko", 1), w("noko", 3), w("noko", 4), w("noko", 5), w("noko", 6)],
}

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜と土曜
U = dict(
    tochoji="https://www.crossroadfukuoka.jp/spot/12556", jotenji="https://www.crossroadfukuoka.jp/spot/11507",
    tochoji_city="https://www.city.fukuoka.lg.jp/hakataku/t-shinko/luw/tochoji.html",
    kushida="https://www.crossroadfukuoka.jp/spot/12510", kushida_feat="https://www.crossroadfukuoka.jp/feature/kushidashrine",
    machiya="https://hakatamachiya.com/access/",
    hirao_hours="https://www.hirao-foods.net/open-hour/open-hour-783/", hirao_shop="https://www.hirao-foods.net/shop/",
    step="https://www.acros.or.jp/r_facilities/stepgarden.html",
    castle="https://fukuokajyo.com/", castle_tenshu="https://fukuokajyo.com/24704/", castle_kourokan="https://fukuokajyo.com/24803/",
    castle_shiomi="https://fukuokajyo.com/restored-shiomiyagura", castle_sannomaru="https://fukuokajyo.com/facility/sannomaru-square/",
    castle_tanbou="https://fukuokajyo.com/facility/mukashi-tanboukan/", castle_cr="https://www.crossroadfukuoka.jp/spot/12579",
    ohori="https://www.ohorikouen.jp/about/", teien="https://www.ohoriteien.jp/",
    museum="https://museum.city.fukuoka.jp/", museum_info="https://museum.city.fukuoka.jp/about/information.html",
    tower="https://www.fukuokatower.co.jp/charge/", tower_access="https://www.fukuokatower.co.jp/access/",
    canal_show="https://canalcity.co.jp/event/detail/40", canal="https://canalcity.co.jp/",
    yatai_qa="https://www.city.fukuoka.lg.jp/keizai/yatai/charm/yataiQA.html", yatai_yoka="https://yokanavi.com/features/257750",
    subway_1day="https://subway.city.fukuoka.lg.jp/fare/card/", subway_ic="https://subway.city.fukuoka.lg.jp/hayakaken/fare/norikata/",
    sugoca="https://www.jrkyushu.co.jp/sugoca/area/each/index.html",
    ferry="https://www.city.fukuoka.lg.jp/kowan/kyakusen/hakata-port/hyo.html",
    noko_access="https://nokonoshima.com/access", noko_info="https://nokonoshima.com/info", noko_poster="https://nokonoshima.com/access_poster",
    noko_sakimori="https://nokonoshima.com/restaurant_and_cafe/sakimori", noko_udon="https://nokonoshima.com/restaurant_and_cafe/kochan_udon",
    noko_flowers="https://nokonoshima.com/flowers", noko_en="https://nokonoshima.com/en",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s4112.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s4106.html",
    sun_jul="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s4107.html", sun_mar="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s4103.html",
    sun_sep="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s4109.html",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("天神→大濠公園（地下鉄）", q("天神", "大濠公園", D1, "12:45"), "12:48→赤坂12:50→大濠公園12:52、210円"),
    ("大濠公園→福岡タワー", q("大濠公園", "福岡タワー", D1, "14:40"), "地下鉄 大濠公園→西新（2駅・4分・210円）、西新から歩いて19分。または藤崎から西鉄バス306で福岡タワー南口"),
    ("福岡タワー→キャナルシティ博多 平日", q("福岡タワー", "キャナルシティ博多", D1, "17:40"), "福岡タワー南口17:52（西鉄バス312 博多駅行）→祇園町18:12、歩いて9分、18:23着、260円"),
    ("福岡タワー→キャナルシティ博多 土曜", q("福岡タワー", "キャナルシティ博多", D2, "17:40"), "福岡タワー南口17:46（西鉄バス306 博多駅行）→祇園町18:12、歩いて9分、18:23着、260円"),
    ("博多→能古渡船場 平日", q("博多駅", "能古渡船場", D1, "10:05", "a"), "地下鉄 博多9:25→姪浜9:45（300円）、姪浜駅北口9:51（西鉄バス98）→能古渡船場10:05（210円）。博多9:13発の西鉄バス312（直通）は9:53着、500円"),
    ("博多→能古渡船場 土曜", q("博多駅", "能古渡船場", D2, "10:05", "a"), "地下鉄 博多9:17→姪浜9:36、姪浜駅北口9:46（西鉄バス98）→能古渡船場10:02、510円"),
    ("天神→能古渡船場 土曜", q("天神", "能古渡船場", D2, "10:05", "a"), "地下鉄 天神9:25→姪浜9:39、バス98で10:02着、510円"),
    ("能古渡船場→福岡タワー 平日", q("能古渡船場", "福岡タワー", D1, "15:12"), "15:14（西鉄バス312）→福岡タワー南口15:30ごろ、240円。15:16発の300番も"),
    ("能古渡船場→福岡タワー 土曜", q("能古渡船場", "福岡タワー", D2, "15:12"), "15:17（西鉄バス312）→15:37着、240円"),
    ("能古渡船場→博物館北口 平日", q("能古渡船場", "博物館北口", D1, "15:12"), "15:14→博物館北口15:29、240円"),
    ("能古渡船場→博物館北口 平日16時台", q("能古渡船場", "博物館北口", D1, "16:10"), "16:18（312）→16:33"),
    ("能古渡船場→博物館北口 土曜16時台", q("能古渡船場", "博物館北口", D2, "16:10"), "16:17（312）→16:33"),
    ("中洲川端→博多 終電 平日", q("中洲川端", "博多", D1, "23:59", "l"), "最終 0:40→博多0:44、210円"),
    ("中洲川端→博多 終電 土曜", q("中洲川端", "博多", D2, "23:59", "l"), "最終 0:40→博多0:44"),
    ("福岡市営渡船 時刻表・運賃", U["ferry"], "2026年11月19日更新。能古〜姪浜は10分。姪浜発 9:15・10:15・11:15・12:15…（毎時15分）、17:15・17:45・18:15・18:45・19:45・20:30・21:00・22:00。能古発 13:00・14:00・15:00・16:00・17:00…。大人230円。運航状況は市営渡船のInstagramか姪浜旅客待合所 092-881-8709"),
    ("のこのしまアイランドパーク 行きかた", U["noko_access"], "渡船場前→アイランドパーク 7:57・8:45・9:39・10:35・11:32・13:00・13:46・14:39・15:39・16:39（13分）。アイランドパーク発 8:20・9:14・10:08・11:07・12:35・13:21・14:14・15:14・16:14・17:28。＊の18:05・18:35は日祝のみ（12/1からの冬季を除く）。2025年10月1日改正。博多駅・天神から能古渡船場行きの西鉄バス300・301・302・312、姪浜駅北口から98。券売機は現金とキャッシュレス、5か国語"),
    ("のこのしまアイランドパーク ポスター用ページ", U["noko_poster"], "島のバス 大人260円"),
    ("のこのしまアイランドパーク 利用案内", U["noko_info"], "平日（月〜土）9:00〜17:30、日祝9:00〜18:30（冬季は日祝も17:30まで）、年中無休。入園料 大人1,500円・小中学生800円・幼児500円。留学生は学生証で1,000円"),
    ("レストラン防人", U["noko_sakimori"], "月〜土 11:00〜17:30（オーダーストップ16:30）、日祝（冬季を除く）11:00〜18:30（OS17:30）。現金・PayPay・クレジットカード"),
    ("耕ちゃんうどん", U["noko_udon"], "12月1日〜2月28日は休み。期間中はレストラン防人でうどんのメニュー（一部を除く）"),
    ("アイランドパーク 季節の花", U["noko_flowers"], "春：菜の花・サクラ・チューリップ・ポピーなど。夏：ひまわり・あじさいなど。秋：コスモス（早咲き・遅咲き）・紅葉など。冬：梅・日本水仙・椿・サザンカ・寒緋桜など"),
    ("東長寺（クロスロードふくおか）", U["tochoji"], "9:00〜17:00（大仏殿は16:45まで）。福岡大仏は高さ約16.1mの木造釈迦仏で、坐像として日本一の大きさ。806年頃に空海が建立と伝わる"),
    ("承天寺（クロスロードふくおか）", U["jotenji"], "博多駅前1-29-9、祇園駅から徒歩約5分。石庭「洗濤庭」や川上音二郎の墓"),
    ("櫛田神社（クロスロードふくおか）", U["kushida"], "開門 4:00〜22:00、社務 9:00〜17:00、無休"),
    ("櫛田神社の特集（クロスロードふくおか）", U["kushida_feat"], "飾り山笠は6月を除く通年展示、高さ約13m、毎年7月1日に新しいものに。「櫛田の銀杏」は樹齢1,000年を超えるとされる"),
    ("博多町家ふるさと館", U["machiya"], "10:00〜18:00（入館17:30まで）、第4月曜休み（祝休日は翌平日）、一般200円"),
    ("天麩羅処ひらお 営業時間", U["hirao_hours"], "2025-03-24。天神アクロス店 10:30〜20:00（オーダーストップ20:00、20:30閉店）"),
    ("天麩羅処ひらお 店舗一覧", U["hirao_shop"], "天神アクロス店：アクロス福岡地下2F。全店舗予約不可"),
    ("アクロス福岡 ステップガーデン", U["step"], "3〜10月 9:00〜18:00、11〜2月 9:00〜17:00、無料。屋上展望台は土日祝（10:00〜16:00）のみ。12/31〜1/2・雨天は利用不可"),
    ("福岡城天守台 入場制限（2026-05-19）", U["castle_tenshu"], "発掘調査のため2026年5月26日から12月末（予定）まで立ち入り不可"),
    ("鴻臚館跡展示館 休館（2026-09-18）", U["castle_kourokan"], "展示リニューアルのため令和8年10月1日〜令和9年3月下旬（予定）休館"),
    ("潮見櫓 復元・公開", U["castle_shiomi"], "令和7年5月13日から通常公開、10時〜16時、月曜休館（祝日なら翌平日）、公開は1階。無料ガイドツアー10:00〜・13:00〜（休みの場合あり）"),
    ("三の丸スクエア", U["castle_sannomaru"], "9:00〜17:00（入館16:30まで）、年末年始12/29〜1/3休館、入館無料。着物レンタル（店休日 月曜ほか）"),
    ("福岡城むかし探訪館", U["castle_tanbou"], "9:00〜17:00、年末年始12/29〜1/3休館、入館無料"),
    ("福岡城跡（クロスロードふくおか）", U["castle_cr"], "黒田長政が1601年から7年かけて築城。現存する多聞櫓（重要文化財）。入場無料"),
    ("大濠公園 概要", U["ohori"], "福岡城の外濠として利用。池の周辺約2kmの周遊道、浮見堂、日本庭園"),
    ("大濠公園日本庭園", U["teien"], "10〜4月 9:00〜17:00（入園16:45まで）、5〜9月 9:00〜18:00（17:45まで）。月曜休み（休日なら翌日）、12/29〜1/3休み。一般250円"),
    ("福岡市博物館", U["museum"], "9:30〜17:30（入館17:00まで）、月曜休館（祝休日なら翌平日）、年末年始12/28〜1/4。金印は展示ケースの調整のため2026年11月21日から当面レプリカ展示"),
    ("福岡市博物館 観覧料", U["museum_info"], "常設展示・企画展示 一般200円。カード・電子マネー・QR決済可"),
    ("福岡タワー 料金・営業時間", U["tower"], "9:30〜22:00（最終入館21:30）、大人1,000円。休館日 2027年6月28日・29日。現金・クレジットカード・QRコード決済"),
    ("福岡タワー アクセス", U["tower_access"], "博多バスターミナル6番のりばから西鉄バス306。天神バスセンター前1Aのりばから W1・302。帰りは天神方面 302・W2・W1ほか、博多方面 312・306・139"),
    ("キャナルシティ博多 噴水ショー", U["canal_show"], "11/13〜2/28：昼10:00〜17:30は毎時（17:30も）、夜18:00 ダンシングウォーター、18:30・19:30・20:30・21:30 イルミネーションショー、19:00・21:00 アクアパノラマ（約10分）、20:00 アクアパノラマ（約5分）、22:00 ダンシングウォーター"),
    ("福岡市 屋台Q&A", U["yatai_qa"], "料金は見やすい場所に明示、時価表示は不可。お通しや注文のしかたを事前に確認"),
    ("よかなび 屋台特集", U["yatai_yoka"], "中洲・天神の屋台の例：営業時間18:00〜（閉店は24:00〜2:30など店ごと）、定休日は店ごと"),
    ("地下鉄 1日乗車券", U["subway_1day"], "地下鉄全線1日乗り放題、大人640円"),
    ("地下鉄 ICカード", U["subway_ic"], "全国相互利用サービス対象カードも利用可"),
    ("SUGOCA 相互利用", U["sugoca"], "SUGOCA1枚で福岡市地下鉄・西鉄電車・西鉄バス等に乗車可。Suica・ICOCA などのエリアとも相互利用"),
    ("日の入り（福岡）12月", U["sun_dec"], "12/1 17:10、12/15 17:12"),
    ("日の入り（福岡）3月", U["sun_mar"], "3/1 18:15、3/15 18:26"),
    ("日の入り（福岡）6月", U["sun_jun"], "6/1 19:23、6/15 19:30"),
    ("日の入り（福岡）7月", U["sun_jul"], "7/1 19:33"),
    ("日の入り（福岡）9月", U["sun_sep"], "9/1 18:45、9/15 18:26"),
]]

SUN = row("hours", "日の入り（福岡）：12月1日17:10、1月1日17:21、3月1日18:15、5月1日19:01、6月15日19:30、7月1日19:33、9月1日18:45、11月1日17:27",
          "Sunset (Fukuoka): 1 Dec 17:10, 1 Jan 17:21, 1 Mar 18:15, 1 May 19:01, 15 Jun 19:30, 1 Jul 19:33, 1 Sep 18:45, 1 Nov 17:27")

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_TENSHU = notice(
    "天守台は2026年12月末まで入れません", "Castle keep platform closed until end of December 2026",
    "発掘調査のため、2026年5月26日から12月末（予定）まで天守台には立ち入りできません。石垣のまわりと潮見櫓、三の丸スクエアは見られます。2027年からの再開は公式サイトのお知らせで確かめてください。",
    "Because of an excavation, the keep platform is closed from 26 May to the end of December 2026 (planned). You can still walk around the walls and visit the Shiomi Turret and Sannomaru Square. Check the official site for the reopening.",
    U["castle_tenshu"], to="2027-01-15")
N_KININ = notice(
    "金印は当面レプリカの展示", "The Gold Seal is shown as a replica for now",
    "国宝の金印「漢委奴国王」は、展示ケースの調整のため、2026年11月21日から当面のあいだレプリカが展示されています。本物に戻る日は博物館のサイトで。",
    "Because the display case is being adjusted, the national-treasure Gold Seal has been replaced by a replica since 21 November 2026, for the time being. Check the museum’s website for when the original returns.",
    U["museum"], to="2027-03-31")
N_KOUROKAN = notice(
    "鴻臚館跡展示館は2027年3月下旬まで休館", "Korokan exhibition hall closed until late March 2027",
    "展示のリニューアルのため、2026年10月1日から2027年3月下旬（予定）まで休館です。",
    "Closed for renewal from 1 October 2026 until late March 2027 (planned).",
    U["castle_kourokan"], to="2027-03-31")
N_YEAREND = notice(
    "年末年始は休む場所があります", "Some places close over New Year",
    "大濠公園日本庭園・三の丸スクエア・福岡城むかし探訪館は12月29日〜1月3日、福岡市博物館は12月28日〜1月4日が休みです。ステップガーデンは12月31日〜1月2日に入れません。屋台やお店の年末年始は店ごとに違います。",
    "The Ohori Japanese Garden, Sannomaru Square and the Fukuoka Castle history hall close 29 Dec–3 Jan, and the City Museum 28 Dec–4 Jan. The ACROS Step Garden is closed 31 Dec–2 Jan. Yatai and shops set their own New Year days.",
    U["teien"], start="2026-12-15", to="2027-01-04")
N_TOWER_OFF = notice(
    "6月28日・29日は福岡タワーが休館", "Fukuoka Tower closed 28–29 June",
    "2027年6月28日（月）・29日（火）は休館日です。", "The tower is closed on Monday 28 and Tuesday 29 June 2027.",
    U["tower"], start="2027-06-01", to="2027-06-29")
N_UDON = notice(
    "冬は「耕ちゃんうどん」がお休み", "The udon shop closes in winter",
    "島の名物、能古うどんの店「耕ちゃんうどん」は12月1日〜2月28日はお休み。そのあいだは丘の上のレストラン防人で、うどんのメニュー（一部をのぞく）を出しています。",
    "Kochan Udon, the park’s Noko-udon shop, closes from 1 December to 28 February. During that time Restaurant Sakimori serves most of its udon menu.",
    U["noko_udon"], start="2026-11-20", to="2027-02-28")
N_FERRY = notice(
    "フェリーの運航状況", "Is the ferry running?",
    "天気の悪い日は、出る前に運航状況を確かめてください。福岡市のページでは、市営渡船のInstagramか姪浜旅客待合所（092-881-8709）で確かめるよう案内しています。",
    "On a stormy day, check before you go. Fukuoka City points to the city ferry’s Instagram, or call the Meinohama terminal (092-881-8709).",
    U["ferry"])

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    hakata=dict(
        name=T("博多駅（JR博多シティ）", "Hakata Station (JR Hakata City)"), kind=T("駅・スタート", "Station / start"),
        blurb=T("博多口から歩いて10分ほどで、古い寺の集まる博多旧市街。天神のホテルからは地下鉄で。",
                "Ten minutes’ walk from the Hakata exit brings you to the old temple quarter. From a Tenjin hotel, take the subway."),
        lat=33.58966, lng=130.42063,
        body=T("・地下鉄と西鉄バスは、Suica・SUGOCA・nimoca・はやかけんなどの交通系ICカードで乗れます。地下鉄に何度も乗る日は「1日乗車券」（大人640円、地下鉄全線）がお得です。\n"
               "・駅の中で実際に行ったお店：焼きたてのミニクロワッサンを量り売りする「イル・フォルノ・デル・ミニヨン」（写真6枚目）と、地下街の「名代ラーメン亭」（7枚目）。どちらも営業時間は公式では確かめられませんでした（要確認）。\n"
               "・冬は駅前広場がイルミネーションで明るくなります。",
               "• The subway and Nishitetsu buses take IC cards such as Suica, SUGOCA, nimoca and Hayakaken. If you will ride the subway several times, the one-day pass (¥640, all subway lines) pays off.\n"
               "• Two places in the station I have been to: il FORNO del MIGNON, selling fresh mini croissants by weight (photo 6), and Nadai Ramen-tei in the underground mall (photo 7). Their hours could not be confirmed on an official site (please check).\n"
               "• In winter the station square is lit up with illuminations."),
        gmaps=[gm("JR博多シティ", "JR Hakata City", 33.58966, 130.42063, "JR博多シティ")],
        links=[link("timetable", "福岡市地下鉄 1日乗車券", "Fukuoka subway one-day pass (Japanese)", U["subway_1day"]),
               link("info", "交通系ICカードの使える範囲（SUGOCA）", "Where IC cards work (JR Kyushu, Japanese)", U["sugoca"])],
        rows=[row("fee", "地下鉄 1日乗車券 大人640円。博多〜天神・祇園・大濠公園などは1回210円", "Subway one-day pass ¥640. A single ride between Hakata and Tenjin, Gion or Ohori-koen is ¥210")],
        tip=T("1日乗車券は福岡市地下鉄、ICカードはJR九州（SUGOCA）と福岡市地下鉄のページ、運賃は乗換案内（2026年12月3日・5日）で確認しました。",
              "Pass and IC card details from Fukuoka City Subway and JR Kyushu; fares from a route planner for 3 and 5 December 2026.")),

    tochoji=dict(
        name=T("東長寺（とうちょうじ）と博多千年門", "Tochoji Temple and Hakata Sennen-mon Gate"), kind=T("寺・博多旧市街", "Temples / old Hakata"),
        blurb=T("朱色の五重塔と、木造の福岡大仏。手前の博多千年門をくぐると承天寺（じょうてんじ）。",
                "A vermilion pagoda and the wooden Fukuoka Daibutsu. Nearby, the Sennen-mon gate leads to Jotenji Temple."),
        lat=33.59523, lng=130.41387,
        body=T("東長寺は、唐から帰った空海（弘法大師）が806年ごろに建てたと伝わる寺です。大仏殿の「福岡大仏」は高さ約16.1mの木造の釈迦如来の座像で、座像としては日本一の大きさとされています。大仏殿は16:45まで。拝観の料金は公式では確かめられませんでした（要確認）。\n\n"
               "博多駅側から来ると、まず木造の博多千年門。くぐった先が承天寺で、石庭「洗濤庭（せんとうてい）」や、川上音二郎の墓がある寺です。境内に入るときは入口の掲示に従ってください。\n\n"
               "このあたりは博多の古い寺が並ぶ地区で、門の前の承天寺通りは石畳と塀が続く静かな道。朝の早い時間は人も車も少なめです。",
               "Tochoji is said to have been founded around 806 by Kukai (Kobo Daishi) on his return from China. In its Daibutsu hall sits the Fukuoka Daibutsu, a wooden seated Buddha about 16.1 m tall, said to be the largest seated wooden Buddha in Japan. The hall is open until 16:45. The fee could not be confirmed on an official site (please check).\n\n"
               "Coming from Hakata Station you pass the wooden Hakata Sennen-mon gate first. Beyond it is Jotenji, a temple with a dry stone garden, Sentei, and the grave of the performer Kawakami Otojiro. Follow the signs at the entrance about where you may go.\n\n"
               "This is Hakata’s old temple quarter. Jotenji-dori in front of the gate is a quiet street of stone paving and temple walls, with few people and cars in the morning."),
        gmaps=[gm("東長寺", "Tochoji Temple", 33.59523, 130.41387, "東長寺 福岡市博多区"),
               gm("博多千年門", "Hakata Sennen-mon Gate", 33.59441, 130.41712, "博多千年門"),
               gm("承天寺", "Jotenji Temple", 33.59514, 130.41710, "承天寺 福岡市博多区")],
        links=[link("info", "東長寺（福岡県の観光サイト）", "Tochoji (Fukuoka tourism site)", U["tochoji"], "https://www.crossroadfukuoka.jp/en/spot/12556"),
               link("info", "承天寺（福岡県の観光サイト）", "Jotenji (Fukuoka tourism site)", U["jotenji"], "https://www.crossroadfukuoka.jp/en/spot/11507")],
        rows=[row("hours", "東長寺 9:00〜17:00（大仏殿は16:45まで）", "Tochoji 9:00–17:00 (Daibutsu hall until 16:45)")],
        tip=T("東長寺・承天寺は福岡県の公式観光サイト「クロスロードふくおか」で確認しました（東長寺の公式サイトには拝観の案内がありません）。",
              "Checked on Crossroad Fukuoka, the prefecture’s official tourism site (the temple’s own site has no visiting information).")),

    kushida=dict(
        name=T("櫛田神社（くしだじんじゃ）と川端通商店街", "Kushida Shrine and Kawabata shopping arcade"), kind=T("神社", "Shrine"),
        blurb=T("祭りで使う高さ約13mの飾り山笠が、6月をのぞいて一年中境内に。北へ続く古いアーケードも。",
                "A 13-metre festival float stands in the grounds all year except June. An old covered arcade runs north."),
        lat=33.59307, lng=130.41068,
        body=T("博多の総鎮守で、地元では「お櫛田さん」。7月の博多祇園山笠で飾る「飾り山笠（かざりやま）」が、6月をのぞいて一年中境内に置かれています。高さ約13m、表と裏（見送り）で別の場面の人形が飾られていて、毎年7月1日に新しいものに替わります。\n\n"
               "楼門のそばの大イチョウ「櫛田の銀杏（ぎなん）」は、樹齢1,000年を超えるとされる御神木です。夜の境内も静かでいい雰囲気です（写真1枚目）。\n\n"
               "神社の北には昔からの川端通商店街のアーケード。神社の向かいの「博多町家ふるさと館」（10:00〜18:00、200円、第4月曜休み）では、明治・大正の博多の町家と暮らしを見られます。",
               "Hakata’s guardian shrine, known locally as O-Kushida-san. A decorated float (kazariyama) from the July Hakata Gion Yamakasa festival stands in the grounds all year except June. It is about 13 m tall, with different scenes of dolls on the front and the back, and is replaced with a new one every 1 July.\n\n"
               "The huge ginkgo by the gate, Kushida no Ginnan, is a sacred tree said to be over 1,000 years old. The grounds are quiet and lovely at night too (photo 1).\n\n"
               "North of the shrine runs the old Kawabata shopping arcade. Opposite the shrine, the Hakata Machiya Folk Museum (10:00–18:00, ¥200, closed fourth Monday) shows a Meiji–Taisho era merchant house and daily life."),
        gmaps=[gm("櫛田神社", "Kushida Shrine", 33.59307, 130.41068, "櫛田神社 福岡"),
               gm("博多町家ふるさと館", "Hakata Machiya Folk Museum", 33.59343, 130.41123, "博多町家ふるさと館"),
               gm("川端通商店街", "Kawabata arcade", 33.59496, 130.40793, "川端通商店街")],
        links=[link("info", "櫛田神社（福岡県の観光サイト）", "Kushida Shrine (Fukuoka tourism site)", U["kushida"], "https://www.crossroadfukuoka.jp/en/spot/12510"),
               link("official", "博多町家ふるさと館", "Hakata Machiya Folk Museum (Japanese)", U["machiya"], "https://hakatamachiya.com/en/")],
        rows=[row("hours", "開門 4:00〜22:00（社務所 9:00〜17:00）", "Gates open 4:00–22:00 (shrine office 9:00–17:00)"),
              row("fee", "境内は無料。博多町家ふるさと館 200円", "Shrine grounds free. Hakata Machiya Folk Museum ¥200")],
        tip=T("時間と飾り山笠は福岡県の公式観光サイト、ふるさと館は館の公式サイトで確認しました。",
              "Hours and the float from the prefecture’s official tourism site; the folk museum from its own website.")),

    hirao=dict(
        name=T("天麩羅処ひらお 天神アクロス店", "Tempura Hirao (Tenjin ACROS)"), kind=T("お昼：天ぷら定食", "Lunch: tempura set"),
        caution=T("予約はできません。昼どきは行列ができることも", "No reservations; expect a queue at lunchtime"),
        blurb=T("揚げたての天ぷらを、目の前のお皿に1品ずつ。食券を買ってカウンターへ。",
                "Tempura straight from the fryer, one piece at a time onto your plate. Buy a meal ticket and take a counter seat."),
        lat=33.59144, lng=130.40234,
        body=T("揚げたての天ぷらを、目の前のお皿に1品ずつ出してくれる天ぷら定食の店です。入口の券売機で食券を買って、カウンターへ。カウンターに置いてある「いかの塩辛」が白ごはんによく合います。\n\n"
               "アクロス福岡の地下2階。人気の店で、予約はできません（公式サイト）。昼どきは店の前に並ぶことがあります。\n\n"
               "食べたあとは、アクロス福岡の階段状の屋上庭園「ステップガーデン」へ（無料、11〜2月は9:00〜17:00、3〜10月は18:00まで）。天神中央公園側から緑の段を上がっていけます。いちばん上の屋上展望台は土日祝の10:00〜16:00だけ。雨の日は入れません。",
               "A tempura set-meal shop that serves each piece straight from the fryer onto the plate in front of you. Buy a ticket at the machine by the door and sit at the counter. The squid shiokara set out on the counter goes very well with rice.\n\n"
               "It is on the second basement floor of ACROS Fukuoka. It is popular and takes no reservations (official site). There can be a queue at lunchtime.\n\n"
               "After lunch, climb the ACROS Step Garden, the terraced green roof of the building (free; 9:00–17:00 from November to February, until 18:00 from March to October). The steps go up from the Tenjin Central Park side. The rooftop lookout at the very top opens only on weekends and holidays, 10:00–16:00. Closed in the rain."),
        gmaps=[gm("ひらお 天神アクロス店", "Hirao Tenjin ACROS", 33.59144, 130.40234, "天麩羅処ひらお 天神アクロス店"),
               gm("アクロス福岡 ステップガーデン", "ACROS Step Garden", 33.59148, 130.40244, "アクロス福岡 ステップガーデン")],
        links=[link("official", "天麩羅処ひらお 営業時間", "Tempura Hirao hours (Japanese)", U["hirao_hours"]),
               link("official", "アクロス福岡 ステップガーデン", "ACROS Step Garden (Japanese)", U["step"])],
        rows=[row("hours", "10:30〜20:00（オーダーストップ20:00、20:30閉店）", "10:30–20:00 (last order 20:00, closes 20:30)"),
              row("hours", "ステップガーデン 9:00〜17:00（3〜10月は18:00まで）、無料", "Step Garden 9:00–17:00 (until 18:00 Mar–Oct), free")],
        tip=T("営業時間はひらおの公式サイト（2025年3月24日のお知らせ）、ステップガーデンはアクロス福岡の公式サイトで確認しました。",
              "Hours from Hirao’s official site (notice of 24 March 2025); the Step Garden from ACROS Fukuoka’s site.")),

    castle=dict(
        name=T("福岡城跡（ふくおかじょうあと）", "Fukuoka Castle ruins"), kind=T("城跡", "Castle ruins"),
        caution=T("天守台は2026年12月末（予定）まで立ち入りできません", "Keep platform closed until end of Dec 2026 (planned)"),
        blurb=T("高い石垣と櫓が残る城跡。入場は無料。2025年から公開の潮見櫓（しおみやぐら）の中にも入れます。",
                "High stone walls and turrets, free to enter. The restored Shiomi Turret has been open inside since 2025."),
        lat=33.58654, lng=130.38048,
        body=T("関ケ原の戦いのあと、黒田長政が1601年から7年かけて築いた城の跡です。建物の多くは明治のあとに失われましたが、石垣と縄張りはほぼ当時のまま残り、多聞櫓（たもんやぐら）は国の重要文化財です。\n\n"
               "・潮見櫓：大濠公園側の櫓で、2025年5月13日から1階を公開しています（10:00〜16:00、月曜休み）。10:00と13:00には無料のガイドツアーがあります（休みの日もあります）。\n"
               "・三の丸スクエア（9:00〜17:00、無料）：福岡城と鴻臚館の歴史の展示と休憩所。着物のレンタルもあります。\n"
               "・福岡城むかし探訪館（9:00〜17:00、無料）：古地図や再現模型で城の姿がわかります。\n"
               "・天守台は、2026年12月末（予定）まで発掘調査で入れません。鴻臚館跡展示館も2027年3月下旬（予定）まで休館です。\n\n"
               "春は桜の名所です（写真4枚目は4月）。",
               "Kuroda Nagamasa built this castle over seven years from 1601, after the Battle of Sekigahara. Most buildings were lost after the Meiji era, but the walls and layout survive almost unchanged, and the Tamon Turret is an Important Cultural Property.\n\n"
               "• Shiomi Turret: on the Ohori Park side, its ground floor has been open since 13 May 2025 (10:00–16:00, closed Mondays). Free guided tours start at 10:00 and 13:00 (sometimes cancelled).\n"
               "• Sannomaru Square (9:00–17:00, free): exhibits on the castle and the ancient Korokan guesthouse, a rest area and kimono rental.\n"
               "• Fukuoka Castle Mukashi Tanbokan (9:00–17:00, free): old maps and a model of the castle.\n"
               "• The keep platform is closed for excavation until the end of December 2026 (planned), and the Korokan exhibition hall until late March 2027 (planned).\n\n"
               "In spring the grounds are full of cherry blossoms (photo 4, April)."),
        gmaps=[gm("三の丸スクエア", "Sannomaru Square", 33.58654, 130.38048, "三の丸スクエア 福岡城"),
               gm("潮見櫓", "Shiomi Turret", 33.58890, 130.37950, "福岡城 潮見櫓"),
               gm("福岡城むかし探訪館", "Mukashi Tanbokan", 33.58734, 130.38476, "福岡城むかし探訪館")],
        links=[link("official", "福岡城・鴻臚館（公式）", "Fukuoka Castle & Korokan (official, Japanese)", U["castle"]),
               link("official", "潮見櫓の公開", "Shiomi Turret opening (Japanese)", U["castle_shiomi"])],
        rows=[row("hours", "潮見櫓 10:00〜16:00（月曜休み、祝日なら翌平日）。三の丸スクエア・むかし探訪館 9:00〜17:00", "Shiomi Turret 10:00–16:00 (closed Mondays, or the next weekday after a holiday). Sannomaru Square and Mukashi Tanbokan 9:00–17:00"),
              row("fee", "無料", "Free")],
        tip=T("福岡城・鴻臚館の公式サイト（天守台のお知らせは2026年5月19日、鴻臚館跡展示館は9月18日）と、福岡県の公式観光サイトで確認しました。",
              "From the official Fukuoka Castle & Korokan site (notices of 19 May and 18 September 2026) and the prefecture’s tourism site.")),

    ohori=dict(
        name=T("大濠公園（おおほりこうえん）と日本庭園", "Ohori Park and its Japanese garden"), kind=T("公園", "Park"),
        blurb=T("城の外濠だった大きな池を、約2kmの道でぐるり。南の端に日本庭園（250円）。",
                "A big pond that was once the castle’s outer moat, with a 2 km path around it. A Japanese garden (¥250) at the south end."),
        lat=33.58612, lng=130.37636,
        body=T("福岡城を築くときに、博多湾の入江を外濠として使ったのが始まりの公園です。池のまわりに約2kmの周遊道があり、地元の人が散歩やジョギングをしています。池の中ほどの浮見堂（うきみどう）へは橋を渡って行けます。\n\n"
               "城跡から近い南の端の日本庭園は、池と滝、石を組んだ静かな庭（一般250円、月曜休み）。日本庭園を見てから、池の西側を歩いて浮見堂へ、最後に北東の大濠公園駅へ出ると、ちょうど一周の半分ほどです。",
               "The park began when the castle builders used an inlet of Hakata Bay as the outer moat. A path of about 2 km circles the pond, busy with locals walking and jogging. Bridges lead to Ukimido, a pavilion in the middle of the pond.\n\n"
               "At the south end, close to the castle, the Japanese garden is a quiet garden of ponds, a waterfall and set stones (¥250, closed Mondays). See the garden, walk up the west side of the pond to Ukimido, then out to Ohori-koen Station in the north-east: about half the loop."),
        gmaps=[gm("大濠公園日本庭園", "Ohori Park Japanese Garden", 33.58279, 130.37875, "大濠公園日本庭園"),
               gm("浮見堂", "Ukimido", 33.58777, 130.37559, "大濠公園 浮見堂"),
               gm("地下鉄 大濠公園駅", "Ohori-koen Station", 33.59010, 130.37876, "大濠公園駅")],
        links=[link("official", "大濠公園日本庭園", "Ohori Park Japanese Garden (official)", U["teien"], "https://www.ohoriteien.jp/en/"),
               link("official", "大濠公園", "Ohori Park (Japanese)", U["ohori"])],
        rows=[row("hours", "日本庭園 9:00〜17:00（入園16:45まで）、5〜9月は18:00まで。月曜休み（休日なら翌日）", "Japanese garden 9:00–17:00 (last entry 16:45), until 18:00 May–Sep. Closed Mondays (or the next day after a holiday)"),
              row("fee", "公園は無料。日本庭園 一般250円", "Park free. Japanese garden ¥250")],
        tip=T("大濠公園と日本庭園の公式サイトで確認しました。", "Checked on the official sites of Ohori Park and its Japanese garden.")),

    museum=dict(
        name=T("福岡市博物館", "Fukuoka City Museum"), kind=T("博物館", "Museum"),
        caution=T("月曜休館。金印は2026年11月21日から当面レプリカ", "Closed Mondays. Gold Seal shown as a replica from 21 Nov 2026"),
        blurb=T("国宝の金印「漢委奴国王」と、福岡・博多の歴史の常設展示。ももち浜のすぐ南。",
                "Home of the national-treasure Gold Seal and a permanent exhibition on Fukuoka’s history, just south of Momochi beach."),
        lat=33.58973, lng=130.35307,
        body=T("常設展示（一般200円）では、福岡・博多の歴史を時代を追って見られます。いちばんの目玉は国宝の金印「漢委奴国王（かんのわのなのこくおう）」ですが、展示ケースの調整のため、2026年11月21日から当面はレプリカの展示です。\n\n"
               "正面の大きな水盤に建物と空が映り、晴れた夕方はきれいです（写真1枚目は11月）。\n\n"
               "9:30〜17:30（入館は17:00まで）、月曜休館（祝休日なら翌平日）。カード・電子マネー・QRコード決済も使えます。",
               "The permanent exhibition (¥200) walks you through the history of Fukuoka and Hakata. Its star is the national-treasure Gold Seal, but because the display case is being adjusted, a replica has been shown since 21 November 2026, for the time being.\n\n"
               "The building is reflected in a large pool at the front, lovely on a clear late afternoon (photo 1, November).\n\n"
               "Open 9:30–17:30 (last entry 17:00), closed Mondays (or the next weekday after a holiday). Cards, e-money and QR payment accepted."),
        gmaps=[gm("福岡市博物館", "Fukuoka City Museum", 33.58973, 130.35307, "福岡市博物館")],
        links=[link("official", "福岡市博物館", "Fukuoka City Museum (official)", U["museum"])],
        rows=[row("hours", "9:30〜17:30（入館17:00まで）、月曜休館（祝休日なら翌平日）", "9:30–17:30 (last entry 17:00); closed Mondays, or the next weekday after a holiday"),
              row("fee", "常設展示 一般200円（特別展は別料金）", "Permanent exhibition ¥200 (special exhibitions extra)")],
        tip=T("福岡市博物館の公式サイトで確認しました。", "Checked on the museum’s official website.")),

    tower=dict(
        name=T("福岡タワーとももち浜", "Fukuoka Tower and Momochi beach"), kind=T("展望タワー・海辺", "Observation tower / seaside"),
        blurb=T("海辺のタワーから、博多湾に沈む夕日と街の灯り。足もとは砂浜のももち浜。",
                "From the seaside tower, the sun sets over Hakata Bay and the city lights come on. Momochi beach lies at its foot."),
        lat=33.59327, lng=130.35149,
        body=T("博多湾に面した、福岡でいちばん高いタワーです。展望室からは、海と能古島、街の向こうの山並みまで見渡せます。夕日の30分ほど前に上がると、明るい景色と夕焼けと夜景を続けて見られます。\n\n"
               "タワーの前は人工の砂浜「ももち浜」。上がる前か後に、海沿いを少し歩いてみてください（写真2枚目は1月の夕暮れ）。\n\n"
               "帰りは、福岡タワー南口のバス停から西鉄バスで。博多駅方面は306・312番（キャナルシティは「祇園町」で降りて歩いて9分）、天神方面は302・W1番です。",
               "The tallest tower in Fukuoka, right on Hakata Bay. From the observation deck you see the sea, Nokonoshima Island and the hills beyond the city. Go up about half an hour before sunset to see daylight, the sunset and the night view in one go.\n\n"
               "In front of the tower is Momochi, a man-made sandy beach. Take a short walk along the water before or after (photo 2: a January dusk).\n\n"
               "Back to the centre by Nishitetsu bus from the Fukuoka Tower Minamiguchi stop: 306 or 312 towards Hakata Station (for Canal City, get off at Gionmachi and walk 9 minutes), or 302 / W1 towards Tenjin."),
        gmaps=[gm("福岡タワー", "Fukuoka Tower", 33.59327, 130.35149, "福岡タワー"),
               gm("福岡タワー南口バス停", "Fukuoka Tower Minamiguchi bus stop", 33.59171, 130.35165, "福岡タワー南口 バス停")],
        links=[link("official", "福岡タワー 料金・営業時間", "Fukuoka Tower hours and prices (official)", U["tower"]),
               link("timetable", "福岡タワー アクセス（バス）", "Fukuoka Tower access by bus (Japanese)", U["tower_access"])],
        rows=[row("hours", "9:30〜22:00（最終入館21:30）", "9:30–22:00 (last entry 21:30)"),
              row("fee", "大人1,000円（現金・クレジットカード・QRコード決済）", "Adults ¥1,000 (cash, credit card, QR payment)"),
              SUN],
        tip=T("料金と時間は福岡タワーの公式サイト、日の入りは国立天文台（福岡）、バスは乗換案内（2026年12月3日・5日）で確認しました。",
              "Prices and hours from the tower’s official site; sunsets from the National Astronomical Observatory (Fukuoka); buses from a route planner for 3 and 5 December 2026.")),

    canal=dict(
        name=T("キャナルシティ博多", "Canal City Hakata"), kind=T("噴水ショー", "Fountain show"),
        blurb=T("建物の中を運河が流れるショッピングモール。夜は音楽に合わせた噴水と映像のショー。",
                "A shopping mall with a canal running through it. At night, fountains and projections dance to music."),
        lat=33.58967, lng=130.41114,
        body=T("建物に囲まれた運河の広場（サンプラザ）で、噴水ショーが毎時あります。夜は建物の壁とガラスに映像を映す「キャナルアクアパノラマ」も。地下1階から上の階の通路から見られます。\n\n"
               "2026年11月13日〜2027年2月28日の夜のスケジュール：18:00 噴水、18:30・19:30・20:30・21:30 イルミネーションショー、19:00・21:00 アクアパノラマ（約10分）、20:00 アクアパノラマ（約5分）、22:00 噴水。3月からの時間は公式サイトで。\n\n"
               "ショーが終わったら、運河の西側から中洲の屋台までは歩いて5分ほどです。雨の日は、ここでお店を見て過ごすのもいいと思います。",
               "There is a fountain show every hour in Sun Plaza, the canal-side court in the middle of the buildings. At night the Canal Aqua Panorama adds projections on the walls and glass. Watch from the walkways from B1 upward.\n\n"
               "Evening schedule from 13 November 2026 to 28 February 2027: 18:00 fountains, 18:30 / 19:30 / 20:30 / 21:30 illumination show, 19:00 and 21:00 Aqua Panorama (about 10 min), 20:00 Aqua Panorama (about 5 min), 22:00 fountains. Check the official site for March onward.\n\n"
               "After the show, the yatai in Nakasu are about five minutes’ walk from the west side of the canal. On a rainy evening, the shops here are a good place to spend time."),
        gmaps=[gm("キャナルシティ博多", "Canal City Hakata", 33.58967, 130.41114, "キャナルシティ博多")],
        links=[link("official", "噴水ショーのスケジュール", "Fountain show schedule (official)", U["canal_show"]),
               link("official", "キャナルシティ博多", "Canal City Hakata (official)", U["canal"])],
        rows=[row("hours", "夜のショー 18:00〜22:00（30分ごと。19:00・21:00 がアクアパノラマ）", "Evening shows 18:00–22:00 every 30 min (Aqua Panorama at 19:00 and 21:00)", until="2027-02-28"),
              row("fee", "無料", "Free")],
        tip=T("ショーの時間はキャナルシティ博多の公式サイト（11月13日〜2月28日のスケジュール）で確認しました。予告なく変わることがあります。",
              "Show times from Canal City’s official site (schedule for 13 November–28 February); they can change without notice.")),

    yatai=dict(
        name=T("中洲の屋台", "Nakasu yatai food stalls"), kind=T("晩ごはん：屋台", "Dinner: yatai"),
        caution=T("雨の日や定休日は休む店も。座る前に料金と注文のしかたを確認", "Some close in rain or on their day off. Check prices and how ordering works before you sit"),
        blurb=T("那珂川に中洲のネオンが映る川沿いに、夕方から屋台が並びます。",
                "In the evening, food stalls line the river where Nakasu’s neon shines on the water."),
        lat=33.58985, lng=130.40780,
        body=T("夜の福岡らしさをいちばん感じられる場所です。夕方、那珂川（なかがわ）沿いに屋台が並びはじめます。ラーメンやおでん、焼き鳥を、小さな屋台でほかのお客さんと肩を並べて。1軒で長居せず、軽く食べて次へ行くのが屋台の楽しみ方です。\n\n"
               "・開く時間は店ごとに違いますが、福岡市の観光サイトで紹介されている屋台は18:00ごろから。閉店は24時〜深夜2時台までさまざまです。\n"
               "・福岡市の条例で、屋台は料金を見やすい場所に表示することになっています（「時価」は不可）。「お通し」や注文のしかたは店ごとなので、座る前に確かめると安心です。\n"
               "・支払い方法も店ごとに違うので、現金も持っておくと困りません。\n"
               "・天神のあたりにも屋台が並んでいます。\n\n"
               "帰りは、中洲川端駅から地下鉄で博多駅・天神へ。博多行きの最終は0:40です（2026年12月の平日・土曜）。",
               "This is where Fukuoka’s nights feel most like Fukuoka. In the evening the yatai stalls set up along the Naka River. Sit shoulder to shoulder with other customers for ramen, oden or yakitori. Don’t settle in at one stall: eat a little and move on.\n\n"
               "• Opening times vary, but the stalls on the city’s tourism site open from about 18:00 and close anywhere from midnight to after 2:00.\n"
               "• By city rules, every stall must show its prices where you can see them (no “market price”). Table charges and how to order differ, so check before you sit down.\n"
               "• Payment methods vary too, so carry some cash.\n"
               "• There are also yatai around Tenjin.\n\n"
               "To get back, take the subway from Nakasu-Kawabata to Hakata or Tenjin. The last train to Hakata leaves at 0:40 (weekdays and Saturdays, December 2026)."),
        gmaps=[gm("中洲 清流公園の屋台", "Nakasu yatai (Seiryu Park)", 33.58985, 130.40780, "中洲 屋台 清流公園")],
        links=[link("info", "屋台の利用について（福岡市）", "Using the yatai (Fukuoka City, Japanese)", U["yatai_qa"]),
               link("info", "屋台の紹介（よかなび）", "Yatai guide (Yokanavi)", U["yatai_yoka"])],
        rows=[row("hours", "多くは18:00ごろから深夜まで（店ごとに違う）", "Most open from about 18:00 until late (varies by stall)"),
              row("train", "地下鉄 中洲川端→博多 最終0:40", "Subway: last train Nakasu-Kawabata → Hakata 0:40")],
        tip=T("屋台のルールは福岡市の屋台Q&A、時間はよかなび（福岡市の観光サイト）、最終の地下鉄は乗換案内（2026年12月3日・5日）で確認しました。",
              "Rules from Fukuoka City’s yatai Q&A; hours from Yokanavi (the city’s tourism site); last train from a route planner for 3 and 5 December 2026.")),

    meino=dict(
        name=T("姪浜渡船場（めいのはまとせんば）", "Meinohama ferry terminal"), kind=T("フェリー乗り場", "Ferry terminal"),
        blurb=T("能古島（のこのしま）へのフェリーは毎時15分発、島まで10分、片道230円。",
                "Ferries to Nokonoshima leave at quarter past each hour: 10 minutes, ¥230 one way."),
        lat=33.59722, lng=130.32742,
        body=T("乗船券は、姪浜旅客待合所に入って右手奥の券売機で（現金とキャッシュレス、5か国語の表示）。改札は券売機のそばです。\n\n"
               "姪浜発は 9:15・10:15・11:15・12:15…と毎時15分、能古島の帰りは 13:00・14:00・15:00・16:00…と毎時0分（17時台からは30分ごとの時間帯も）。片道大人230円。\n\n"
               "船からは、福岡タワーやドームの並ぶ街の海側が見えます。",
               "Buy your ticket from the machines at the back right of the Meinohama passenger terminal (cash and cashless, five languages). The gate is next to the machines.\n\n"
               "Ferries leave Meinohama at quarter past each hour (9:15, 10:15, 11:15, 12:15 …) and leave the island on the hour (13:00, 14:00, 15:00, 16:00 …; some half-hourly in the evening). ¥230 one way.\n\n"
               "From the boat you see the city’s waterfront, with Fukuoka Tower and the dome."),
        gmaps=[gm("姪浜旅客待合所", "Meinohama ferry terminal", 33.59722, 130.32742, "姪浜旅客待合所"),
               gm("能古渡船場バス停（姪浜側）", "Noko Tosenba bus stop", 33.59757, 130.32690, "能古渡船場 バス停")],
        links=[link("timetable", "福岡市営渡船 時刻表・運賃", "City ferry timetable and fares (Japanese)", U["ferry"]),
               link("official", "のこのしまアイランドパーク 行きかた", "Getting to Nokonoshima Island Park", U["noko_access"], U["noko_en"])],
        rows=[row("ferry", "姪浜発 毎時15分（9:15・10:15・11:15…）、能古発 毎時0分（13:00・14:00・15:00・16:00…）、10分", "From Meinohama at :15 past each hour; from Noko on the hour; 10 minutes"),
              row("fee", "片道 大人230円", "¥230 one way")],
        tip=T("渡船は福岡市のページ（2026年11月19日更新）、券売機はアイランドパークの公式サイトで確認しました。",
              "Ferry times from Fukuoka City (updated 19 November 2026); ticket machines from the Island Park website.")),

    noko=dict(
        name=T("のこのしまアイランドパーク", "Nokonoshima Island Park"), kind=T("島の花畑", "Island flower park"),
        blurb=T("島の北の丘に広がる花畑。春は菜の花と桜、秋はコスモス。海の向こうに志賀島（しかのしま）。",
                "Flower fields on the island’s northern hill: rapeseed and cherry in spring, cosmos in autumn, with Shikanoshima across the water."),
        lat=33.63252, lng=130.30108,
        body=T("能古島の港から西鉄バスで13分（大人260円）。船が着く時間に合わせてバスが出ます。フェリーを降りて左へ、横断歩道を渡った先がバス停です（右に行くと帰りのバス停）。\n\n"
               "季節の花（公式サイトの花の案内）：春は菜の花・桜・チューリップ・ポピー、夏はひまわり・あじさい、秋はコスモス、冬は梅・日本水仙・サザンカなど。冬は花が少なめなので、海の眺めと丘の散歩が中心になります。\n\n"
               "お昼は、いちばん奥の丘の上の「レストラン防人（さきもり）」で（月〜土 11:00〜17:30、オーダーストップ16:30。現金・PayPay・クレジットカード）。昔の町並みを再現した「思ひ出通り」には、駄菓子屋や民芸品の店があります。\n\n"
               "帰りのバス（アイランドパーク発）：12:35・13:21・14:14・15:14・16:14・17:28。",
               "From the island’s port, a Nishitetsu bus takes 13 minutes (¥260), timed to meet the ferries. Off the ferry, turn left and cross the road to the stop (turning right takes you to the return stop).\n\n"
               "Seasonal flowers (from the park’s flower guide): rapeseed, cherry, tulips and poppies in spring; sunflowers and hydrangeas in summer; cosmos in autumn; plum, narcissus and sasanqua in winter. Winter has fewer flowers, so the sea views and the walk on the hill are the main draw.\n\n"
               "For lunch, Restaurant Sakimori stands on the hill at the far end (Mon–Sat 11:00–17:30, last order 16:30; cash, PayPay, credit cards). Omoide-dori, a street of old-style buildings, has a sweet shop and folk-craft shops.\n\n"
               "Buses back from the park: 12:35, 13:21, 14:14, 15:14, 16:14, 17:28."),
        gmaps=[gm("のこのしまアイランドパーク", "Nokonoshima Island Park", 33.63252, 130.30108, "のこのしまアイランドパーク")],
        links=[link("official", "のこのしまアイランドパーク", "Nokonoshima Island Park (official)", U["noko_info"], U["noko_en"]),
               link("official", "今月のお花", "Flowers this month (official, Japanese)", U["noko_flowers"]),
               link("official", "レストラン防人", "Restaurant Sakimori (Japanese)", U["noko_sakimori"])],
        rows=[row("hours", "9:00〜17:30（日祝は18:30まで。冬は日祝も17:30まで）、年中無休", "9:00–17:30 (Sundays and holidays until 18:30, except in winter); open every day"),
              row("fee", "入園料 大人1,500円、小中学生800円", "Admission ¥1,500 adults, ¥800 children"),
              row("bus", "島のバス（渡船場前→アイランドパーク）10:35・11:32・13:00・13:46…、大人260円", "Island bus (port → park) 10:35, 11:32, 13:00, 13:46 …, ¥260")],
        tip=T("時間・料金・バスはアイランドパークの公式サイト（バスは2025年10月1日改正の時刻）で確認しました。",
              "Hours, prices and buses from the Island Park’s official site (bus timetable revised 1 October 2025).")),
)

# ---------------------------------------------------------------------------
# コースごとの時間割
# ---------------------------------------------------------------------------
LATE = dict(
    file="fukuoka-city.json", course="late",
    order=["hakata", "tochoji", "kushida", "hirao", "castle", "ohori", "museum", "tower", "canal", "yatai"],
    spots=dict(
        hakata=dict(
            pre=T("朝は博多の古い寺町を歩き、天神で揚げたての天ぷら。午後は福岡城跡と大濠公園、博物館を見て、福岡タワーから夕日。夜はキャナルシティの噴水ショーから、川沿いの屋台へ。\n\n"
                  "9:30に博多口を出て、北へ歩いて10分ほどで博多千年門（Googleマップの徒歩ルートで）。天神のホテルからは、地下鉄空港線で祇園駅へ（2駅、210円）。祇園駅から東長寺は歩いてすぐです。",
                  "Morning in Hakata’s old temple quarter, freshly fried tempura in Tenjin, then the castle ruins, Ohori Park and the city museum, and sunset from Fukuoka Tower. In the evening, the Canal City fountain show and the riverside yatai.\n\n"
                  "Leave the Hakata exit at 9:30 and walk north for about ten minutes to the Sennen-mon gate (follow Google Maps on foot). From a Tenjin hotel, take the Kuko subway line to Gion (two stops, ¥210); Tochoji is right by the station."),
            caution=T("月曜は日本庭園・潮見櫓・博物館が休み", "Japanese garden, Shiomi Turret and museum closed Mondays"),
            notices=[N_YEAREND],
            time=(DEP, "9:30", "9:30")),
        tochoji=dict(
            pre=T("博多千年門から承天寺通りを歩いて、東長寺へ。", "Through the Sennen-mon gate and along Jotenji-dori to Tochoji."),
            time=(VIS, "9:40〜10:35", "9:40–10:35")),
        kushida=dict(
            pre=T("東長寺から歩いて7分ほど。", "About seven minutes’ walk from Tochoji."),
            time=(VIS, "10:45〜11:25", "10:45–11:25")),
        hirao=dict(
            pre=T("川端通商店街を抜けて、中洲を渡って天神へ（歩いて15〜20分）。11時台に着けば、昼のいちばん混む時間より少し前です。",
                  "Through the Kawabata arcade and across Nakasu to Tenjin (15–20 minutes on foot). Arriving before noon puts you a little ahead of the busiest lunch hour."),
            time=(VIS, "11:45〜12:40（ステップガーデンを含む）", "11:45–12:40 (including the Step Garden)")),
        castle=dict(
            pre=T("天神駅から地下鉄で大濠公園駅へ（2駅・4分・210円）。5番出口から歩いて10分ほどで三の丸スクエア。",
                  "From Tenjin, the subway to Ohori-koen (two stops, 4 minutes, ¥210). Exit 5, then about ten minutes’ walk to Sannomaru Square."),
            notices=[N_TENSHU, N_KOUROKAN],
            time=(VIS, "13:05〜13:50", "13:05–13:50")),
        ohori=dict(
            pre=T("城跡から南へ歩いて日本庭園へ（10分ほど）。庭園を見たら池の西側を歩いて浮見堂へ、15:10ごろに大濠公園駅。",
                  "Walk south from the castle to the Japanese garden (about 10 minutes). Then up the west side of the pond to Ukimido, reaching Ohori-koen Station around 15:10."),
            time=(VIS, "13:55〜15:10", "13:55–15:10")),
        museum=dict(
            pre=T("大濠公園駅から地下鉄で西新駅へ（2駅・4分・210円）。1番出口から北へ歩いて15分ほど。",
                  "Subway from Ohori-koen to Nishijin (two stops, 4 minutes, ¥210). From exit 1, about 15 minutes’ walk north."),
            notices=[N_KININ],
            time=(VIS, "15:35〜16:30", "15:35–16:30")),
        tower=dict(
            pre=T("博物館から歩いて5分ほど。12月なら16:40に上がると、17:10ごろの日の入りに間に合います。春から秋は日の入りが遅いので、ももち浜でゆっくりしてから上がってください。帰りは17:46（土曜）か17:52（平日）のバスで祇園町へ（18:12着）。",
                  "About five minutes’ walk from the museum. In December, going up at 16:40 catches the sunset around 17:10. From spring to autumn the sun sets later, so spend longer on Momochi beach first. Back by the 17:46 (Saturday) or 17:52 (weekday) bus to Gionmachi (18:12)."),
            notices=[N_TOWER_OFF],
            time=(VIS, "16:40〜17:45（12月の日の入りは17:10ごろ）", "16:40–17:45 (December sunset around 17:10)")),
        canal=dict(
            pre=T("祇園町のバス停から歩いて9分。11月〜2月は19:00にアクアパノラマ（約10分）。",
                  "Nine minutes’ walk from the Gionmachi stop. From November to February, the Aqua Panorama starts at 19:00 (about 10 minutes)."),
            time=(VIS, "18:25〜19:10", "18:25–19:10")),
        yatai=dict(
            pre=T("キャナルシティから川の方へ歩いて5分ほど。", "About five minutes’ walk from Canal City towards the river."),
            time=(VIS, "19:15〜21:30", "19:15–21:30")),
    ),
)

EARLY = dict(
    file="fukuoka-city-noko.json", course="early",
    order=["hakata", "meino", "noko", "museum", "tower", "canal", "yatai"],
    spots=dict(
        hakata=dict(
            pre=T("博多湾に浮かぶ能古島へフェリーで渡り、丘の上の花畑で海を眺めてお昼。午後は博物館とももち浜、福岡タワーから夕日。夜はキャナルシティの噴水ショーと中洲の屋台。\n\n"
                  "平日は博多9:25の地下鉄（姪浜行き）で姪浜9:45着、姪浜駅北口9:51発の西鉄バス98番で能古渡船場10:05着。土曜は博多9:17→姪浜9:36、バス9:46→10:02。天神のホテルなら、同じ地下鉄に天神から乗れます（博多の6分ほどあと）。博多駅・天神からは能古渡船場行きの直通の西鉄バス（300・301・302・312番）もあります。",
                  "Take the ferry to Nokonoshima in Hakata Bay, look out over the sea from the flower fields on the hill and have lunch there. In the afternoon, the city museum, Momochi beach and sunset from Fukuoka Tower; in the evening, the Canal City fountain show and the Nakasu yatai.\n\n"
                  "On weekdays, take the 9:25 subway from Hakata (for Meinohama) to Meinohama (9:45), then the 9:51 Nishitetsu bus 98 from Meinohama Station north exit to Noko Tosenba (10:05). On Saturdays: Hakata 9:17 → Meinohama 9:36, bus 9:46 → 10:02. From Tenjin, catch the same train about six minutes later. Direct Nishitetsu buses to Noko Tosenba (300, 301, 302, 312) also run from Hakata Station and Tenjin."),
            notices=[N_FERRY, N_YEAREND],
            time=(DEP, "9:25（土曜は9:17）", "9:25 (Saturdays 9:17)")),
        meino=dict(
            pre=T("10:15のフェリーで能古島へ（10:25着）。", "Take the 10:15 ferry to Nokonoshima (arrive 10:25)."),
            notices=[N_FERRY],
            time=(DEP, "10:15", "10:15")),
        noko=dict(
            pre=T("10:35のバスでアイランドパークへ（10:48着）。11時ごろからお昼にして、花畑と海を見て回ります。14:14のバスで港へ（14:27着）、港のまわりを歩いて15:00のフェリーで姪浜へ（15:10着）。",
                  "Take the 10:35 bus to the park (10:48). Lunch from about 11:00, then wander the flower fields and sea views. The 14:14 bus back to the port (14:27), a stroll around the harbour, and the 15:00 ferry to Meinohama (15:10)."),
            notices=[N_UDON],
            time=(VIS, "10:50〜14:14", "10:50–14:14")),
        museum=dict(
            pre=T("姪浜の渡船場の前から西鉄バス312番（平日15:14、土曜15:17）で「博物館北口」へ（15時半ごろ着、240円）。",
                  "From the stop in front of the Meinohama terminal, Nishitetsu bus 312 (weekdays 15:14, Saturdays 15:17) to Hakubutsukan-kitaguchi (around 15:30, ¥240)."),
            notices=[N_KININ],
            time=(VIS, "15:35〜16:30", "15:35–16:30")),
        tower=dict(
            pre=T("博物館から歩いて5分ほど。12月なら16:40に上がると、17:10ごろの日の入りに間に合います。春から秋は日の入りが遅いので、ももち浜でゆっくりしてから。帰りは17:46（土曜）か17:52（平日）のバスで祇園町へ（18:12着）。",
                  "About five minutes’ walk from the museum. In December, going up at 16:40 catches the sunset around 17:10. From spring to autumn the sun sets later, so spend longer on the beach first. Back by the 17:46 (Saturday) or 17:52 (weekday) bus to Gionmachi (18:12)."),
            notices=[N_TOWER_OFF],
            time=(VIS, "16:40〜17:45（12月の日の入りは17:10ごろ）", "16:40–17:45 (December sunset around 17:10)")),
        canal=dict(
            pre=T("祇園町のバス停から歩いて9分。11月〜2月は19:00にアクアパノラマ（約10分）。",
                  "Nine minutes’ walk from the Gionmachi stop. From November to February, the Aqua Panorama starts at 19:00 (about 10 minutes)."),
            time=(VIS, "18:25〜19:10", "18:25–19:10")),
        yatai=dict(
            pre=T("キャナルシティから川の方へ歩いて5分ほど。", "About five minutes’ walk from Canal City towards the river."),
            time=(VIS, "19:15〜21:30", "19:15–21:30")),
    ),
)


def spot(C, no, sid):
    b, o = S[sid], C["spots"][sid]
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for i, l in enumerate(("ja", "en")):
        parts = [b["name"][l]] + ([pre[l]] if pre else []) + [b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": b["name"], "kind": b["kind"], "blurb": b["blurb"]}
    caution = o.get("caution", b.get("caution"))
    if caution:
        out["caution"] = caution
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b["links"],
               notices=o.get("notices", []),
               info={"rows": o.get("rows", []) + b["rows"], "cash": False, "tip": b["tip"], "checked": CHECKED},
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
    if C is LATE:
        fixed = ("hakata", "yatai")
        sections = [{"first": 1, "last": N["kushida"], "area": T("博多旧市街", "Old Hakata"), "title": T("博多駅から歩いて、寺と神社の町へ", "On foot from Hakata Station to the temple quarter")},
                    {"first": N["hirao"], "last": N["hirao"], "area": T("天神", "Tenjin"), "title": T("揚げたての天ぷらでお昼", "Lunch: tempura from the fryer")},
                    {"first": N["castle"], "last": N["ohori"], "area": T("城内・大濠", "Castle and Ohori"), "title": T("福岡城跡と大濠公園", "The castle ruins and Ohori Park")},
                    {"first": N["museum"], "last": N["tower"], "area": T("ももち", "Momochi"), "title": T("博物館と、タワーから夕日", "The museum and sunset from the tower")},
                    {"first": N["canal"], "last": N["yatai"], "area": T("中洲", "Nakasu"), "title": T("噴水のショーと、川沿いの屋台", "Fountains and the riverside yatai")}]
        hints = [
            h("ohori", {"none": ns("castle")},
              "福岡城跡を外すなら、天神から地下鉄で大濠公園駅へ（4分）。浮見堂から池を回って、南の日本庭園へ。",
              "Skipping the castle? Take the subway from Tenjin straight to Ohori-koen (4 minutes), walk round the pond via Ukimido to the Japanese garden at the south end."),
            h("tower", {"none": ns("museum")},
              "博物館に寄らない日（月曜など）は、西新駅から歩いて20分ほどでももち浜へ。日の入りまで砂浜を散歩してからタワーへ。",
              "Not visiting the museum (it closes on Mondays)? Walk about 20 minutes from Nishijin Station to Momochi beach and stroll the sand until it is time to go up the tower."),
            h("yatai", {"none": ns("canal")},
              "キャナルシティに寄らない日は、タワーから西鉄バス302番かW1番で天神へ出て、歩いて中洲へ（15分ほど）。",
              "Skipping Canal City? Take Nishitetsu bus 302 or W1 from the tower to Tenjin and walk to Nakasu (about 15 minutes)."),
        ]
        note = "「9〜10時に出る」。博多駅9:30→東長寺・承天寺→櫛田神社→ひらお（天神）→地下鉄→福岡城跡→大濠公園→地下鉄で西新→福岡市博物館→福岡タワー（夕日）→バスで祇園町→キャナルシティ→中洲の屋台。"
    else:
        fixed = ("hakata", "meino", "noko", "yatai")
        sections = [{"first": 1, "last": N["noko"], "area": T("姪浜・能古島", "Meinohama and Nokonoshima"), "title": T("フェリーで10分の島の花畑へ", "Ten minutes by ferry to the island’s flower fields")},
                    {"first": N["museum"], "last": N["tower"], "area": T("ももち", "Momochi"), "title": T("博物館と、タワーから夕日", "The museum and sunset from the tower")},
                    {"first": N["canal"], "last": N["yatai"], "area": T("中洲", "Nakasu"), "title": T("噴水のショーと、川沿いの屋台", "Fountains and the riverside yatai")}]
        hints = [
            h("tower", {"none": ns("museum")},
              "博物館に寄らない日（月曜など）は、島でもう1時間。アイランドパーク15:14のバス、16:00のフェリーで姪浜へ（16:10着）、渡船場前から16:17（土曜）・16:18（平日）の西鉄バス312番で「博物館北口」（16:33着）、歩いてタワーへ。",
              "Not visiting the museum (it closes on Mondays)? Stay an hour longer on the island: the 15:14 bus from the park, the 16:00 ferry to Meinohama (16:10), then Nishitetsu bus 312 at 16:17 (Saturdays) or 16:18 (weekdays) to Hakubutsukan-kitaguchi (16:33) and walk to the tower."),
            h("yatai", {"none": ns("canal")},
              "キャナルシティに寄らない日は、タワーから西鉄バス302番かW1番で天神へ出て、歩いて中洲へ（15分ほど）。",
              "Skipping Canal City? Take Nishitetsu bus 302 or W1 from the tower to Tenjin and walk to Nakasu (about 15 minutes)."),
        ]
        note = "「能古島へ渡る」。博多9:25（土曜9:17）→地下鉄で姪浜→バス98→姪浜渡船場10:15のフェリー→島のバス10:35→アイランドパーク→14:14のバス→15:00のフェリー→バス312で博物館北口→福岡市博物館→福岡タワー（夕日）→バスで祇園町→キャナルシティ→中洲の屋台。"
    picks = [N[k] for k in C["order"] if k not in fixed]
    auto = {str(N[k]): {"always": True} for k in fixed}
    data = {
        "id": "fukuoka-city", "course": C["course"],
        "_note": "福岡市内の1日（fukuoka-city/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真は images/fukuoka-city/（<id>-<n>.jpg はオーナーの写真＝fukuoka/img/ と同じ、<id>-w<n>.jpg は Wikimedia Commons。一覧は scripts/fukuoka_city_web_photos.json）。"
                 + "info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。このファイルは scripts/build_fukuoka_city_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 1, "last": len(C["order"])},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。最初と最後（と能古島のコースの島）は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": picks, "auto": auto, "hints": hints},
        "photoBase": "../images/fukuoka-city/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "picks", picks)
