#!/usr/bin/env python3
"""福岡 博多の1日（fukuoka-city）のデータを書き出す。あわせて、福岡市内のほかのマップ（天神・ももち・能古島・志賀島）が使う共通の部品もここに置く。

使い方: python3 scripts/build_fukuoka_city_data.py   （そのあと python3 scripts/sync_fukuoka_city.py）
- data/routes/fukuoka-city.json … 博多駅9:30→住吉神社→楽水園→櫛田神社→博多一双（お昼）→承天寺→東長寺→聖福寺→川端通・アジア美術館→キャナルシティ→中洲の屋台（11か所）
- 2026-11-30 に、福岡市内の1日（最初は2コース）を、エリアごとの別のマップに分けた（オーナーの決まり：大きな街はエリアごとに1日マップを何枚でも）:
    fukuoka-city（博多）・fukuoka-tenjin（天神と大濠公園）・fukuoka-momochi（ももちと西新）・nokonoshima（能古島）・shikanoshima（志賀島）
  ほかの4つは scripts/build_<id>_data.py が、このファイルの共通の部品（T・gm・link・row・notice・q・web_photos・build）を読み込んで書き出す。
  共通の部品を直したら、5つの build スクリプトを全部実行し直す
- 前の「能古島へ渡る」コース（data/routes/fukuoka-city-noko.json）は nokonoshima/ に移した。?course=early のリンクは sync_fukuoka_city.py が nokonoshima/ へ転送する
- 起点は博多駅〜天神のホテル。文章は中立に（オーナーの体験の話は書かない。2026-11-30 オーナーの決まり）。おすすめは「おすすめです」でよい
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → 時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- 写真：<スポットのid>-<番号>.jpg はオーナーの写真（fukuoka/img/ と同じもの）、<id>-w<番号>.jpg は Wikimedia Commons（クレジットは scripts/fukuoka_city_web_photos.json）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKED = "2026-11-30"
DEP = ("おすすめ出発時間", "Recommended departure time")
VIS = ("おすすめ訪問時間", "Recommended visit time")
D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜と土曜


# ---------------------------------------------------------------------------
# 共通の部品（ほかの福岡市内のマップも使う）
# ---------------------------------------------------------------------------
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


def web_photos(mid):
    """Wikimedia Commons の写真の一覧（scripts/<id>_web_photos.json）を読み、W(グループ) と w(グループ, 番号) を返す"""
    web = json.load(open(f"{R}/scripts/{mid.replace('-', '_')}_web_photos.json", encoding="utf-8"))

    def cc(x):
        return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
                "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}
    W = lambda g, *ns: [cc(x) for x in web[g] if not ns or int(x["file"].rsplit("-w", 1)[1][:-4]) in ns]
    w = lambda g, n: cc(next(x for x in web[g] if x["file"].endswith(f"-w{n}.jpg")))
    return W, w


own = lambda sid, *ns: [f"{sid}-{n}.jpg" for n in ns]

SUN = row("hours", "日の入り（福岡）：12月1日17:10、1月1日17:21、3月1日18:15、5月1日19:01、6月15日19:30、7月1日19:33、9月1日18:45、11月1日17:27",
          "Sunset (Fukuoka): 1 Dec 17:10, 1 Jan 17:21, 1 Mar 18:15, 1 May 19:01, 15 Jun 19:30, 1 Jul 19:33, 1 Sep 18:45, 1 Nov 17:27")
SUN_SOURCES = [
    ("日の入り（福岡）12月", "https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s4112.html", "12/1 17:10、12/15 17:12"),
    ("日の入り（福岡）3月", "https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s4103.html", "3/1 18:15、3/15 18:26"),
    ("日の入り（福岡）6月", "https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s4106.html", "6/1 19:23、6/15 19:30"),
    ("日の入り（福岡）9月", "https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s4109.html", "9/1 18:45、9/15 18:26"),
]
SUBWAY_SOURCES = [
    ("地下鉄 1日乗車券", "https://subway.city.fukuoka.lg.jp/fare/card/", "地下鉄全線1日乗り放題、大人640円"),
    ("地下鉄 ICカード", "https://subway.city.fukuoka.lg.jp/hayakaken/fare/norikata/", "全国相互利用サービス対象カードも利用可"),
    ("SUGOCA 相互利用", "https://www.jrkyushu.co.jp/sugoca/area/each/index.html", "SUGOCA1枚で福岡市地下鉄・西鉄電車・西鉄バス等に乗車可。Suica・ICOCA などのエリアとも相互利用"),
]
YATAI_ROWS = dict(
    qa="https://www.city.fukuoka.lg.jp/keizai/yatai/charm/yataiQA.html", yoka="https://yokanavi.com/features/257750")
YATAI_SOURCES = [
    ("福岡市 屋台Q&A", YATAI_ROWS["qa"], "料金は見やすい場所に明示、時価表示は不可。お通しや注文のしかたを事前に確認"),
    ("よかなび 屋台特集", YATAI_ROWS["yoka"], "中洲・天神の屋台の例：営業時間18:00〜（閉店は24:00〜2:30など店ごと）、定休日は店ごと"),
]


def sources(rows):
    return [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in rows]


def build(mid, script, C, S, PHOTOS, SOURCES, sections, hints, fixed, note, photo_note):
    """1つのコース C を data/routes/<C['file']> に書き出す。sections(N) と hints(N, h, ns) は番号に合わせて作る関数"""
    img = f"{R}/images/{mid}"
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks if k in N]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}

    def spot(no, sid):
        b, o = S[sid], C["spots"][sid]
        (label, tja, ten), pre = o["time"], o.get("pre")
        text = {}
        for l in ("ja", "en"):
            parts = [b["name"][l]] + ([pre[l]] if pre else []) + [b["body"][l]]
            parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
            text[l] = "\n\n".join(parts)
        out = {"no": no, "id": sid, "name": b["name"], "kind": b["kind"], "blurb": b["blurb"]}
        caution = o.get("caution", b.get("caution"))
        if caution:
            out["caution"] = caution
        out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b["links"],
                   notices=o.get("notices", []) + b.get("notices", []),
                   info={"rows": o.get("rows", []) + b["rows"], "cash": False, "tip": b["tip"], "checked": CHECKED},
                   photos=PHOTOS[sid])
        if b.get("verified") is False:
            out["info"]["verified"] = False
        assert out["photos"], sid
        for p in out["photos"]:
            f = p if isinstance(p, str) else p["file"]
            assert os.path.exists(f"{img}/{f}"), f
        return out

    picks = [N[k] for k in C["order"] if k not in fixed]
    data = {
        "id": mid, "course": C["course"],
        "_note": note + photo_note + "info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + f"このファイルは scripts/{script} で作る（直接直さない）。",
        "sections": sections(N), "focus": {"first": 1, "last": len(C["order"])},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。最初と最後（fixed）は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": picks,
                 "auto": {str(N[k]): {"always": True} for k in fixed}, "hints": hints(N, h, ns)},
        "photoBase": f"../images/{mid}/", "sources": SOURCES,
        "spots": [spot(i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"], len(s["photos"])) for s in data["spots"]], "picks", picks)
    return data


# ---------------------------------------------------------------------------
# 博多のマップ
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    MID = "fukuoka-city"
    W, w = web_photos(MID)
    PHOTOS = {
        "hakata": own("hakata", 1, 2, 3, 4, 5, 6, 7),
        "sumiyoshi": W("sumiyoshi"),
        "rakusuien": W("rakusuien"),
        "kushida": own("kushida", 1) + [w("kushida", 2), w("kushida", 3), w("kushida", 1), w("kushida", 4), w("kushida", 5)],
        "issou": own("issou", 1, 2, 3, 4),
        "jotenji": [w("jotenji", 1), w("jotenji", 6), w("jotenji", 2), w("jotenji", 3), w("jotenji", 4), w("jotenji", 7), w("jotenji", 5)],
        "tochoji": W("tochoji"),
        "shofukuji": W("shofukuji"),
        "ajibi": own("kawabata", 1, 2) + W("ajibi", 1, 2, 3),
        "canal": own("canal", 1, 2, 3, 4),
        "yatai": own("yatai", 1) + [w("yatai", 1)] + own("yatai", 2) + [w("yatai", 2)] + own("yatai", 3, 4) + [w("yatai", 3)],
    }

    U = dict(
        sumiyoshi="https://www.nihondaiichisumiyoshigu.jp/", sumiyoshi_about="https://www.nihondaiichisumiyoshigu.jp/about/",
        sumiyoshi_map="https://www.nihondaiichisumiyoshigu.jp/map/",
        rakusui="https://fukuoka-teien.com/rakusuien/", rakusui_info="https://fukuoka-teien.com/rakusuien/information/",
        rakusui_serv="https://fukuoka-teien.com/rakusuien/service/", rakusui_cal="https://fukuoka-teien.com/rakusuien/calendar/",
        kushida="https://www.crossroadfukuoka.jp/spot/12510", kushida_feat="https://www.crossroadfukuoka.jp/feature/kushidashrine",
        machiya="https://hakatamachiya.com/access/",
        issou="https://www.hakata-issou.com/access/",
        tochoji="https://www.crossroadfukuoka.jp/spot/12556", jotenji="https://www.crossroadfukuoka.jp/spot/11507",
        shofukuji="https://www.crossroadfukuoka.jp/spot/12554",
        ajibi="https://faam.city.fukuoka.lg.jp/visit/", ajibi_top="https://faam.city.fukuoka.lg.jp/",
        canal_show="https://canalcity.co.jp/event/detail/40", canal="https://canalcity.co.jp/",
        subway_1day="https://subway.city.fukuoka.lg.jp/fare/card/", sugoca="https://www.jrkyushu.co.jp/sugoca/area/each/index.html",
    )
    SOURCES = sources([
        ("天神→博多（地下鉄）", q("天神", "博多", D1, "09:10"), "空港線 3駅 210円"),
        ("住吉神社 公式", U["sumiyoshi_about"], "全国2,129社の住吉神社の最初の神社といわれる。「住吉本社」「日本第一住吉宮」。大阪の住吉大社・下関の住吉神社と日本三大住吉。社殿は住吉造、国の重要文化財"),
        ("住吉神社 境内のご案内", U["sumiyoshi_map"], "御神木 一夜松、古代力士像、恵比須神像、のぞき稲荷。御朱印 9:00〜17:00（社務所）"),
        ("楽水園 ご利用案内", U["rakusui_info"], "9:00〜17:00、火曜休（休日なら翌日）、12/29〜1/1休（1/2・3、5/4・5は開園）。入園料 大人100円、小人50円"),
        ("楽水園 サービス内容", U["rakusui_serv"], "茶室の一服 1,100円（入園料別、干菓子付き）。不定期開催。10:00・10:40・11:20・14:00・14:40・15:20。未就学児は入室不可。撮影は遠慮"),
        ("楽水園 公式トップ", U["rakusui"], "明治39年（1906）に博多商人 下澤善右衛門親正が住吉別荘を建てた跡。平成7年（1995）に福岡市が池泉回遊式の日本庭園として整備。博多塀、水琴窟"),
        ("櫛田神社（クロスロードふくおか）", U["kushida"], "開門 4:00〜22:00、社務 9:00〜17:00、無休"),
        ("櫛田神社の特集（クロスロードふくおか）", U["kushida_feat"], "飾り山笠は6月を除く通年展示、高さ約13m、毎年7月1日に新しいものに。「櫛田の銀杏」は樹齢1,000年を超えるとされる"),
        ("博多町家ふるさと館", U["machiya"], "10:00〜18:00（入館17:30まで）、第4月曜休み（祝休日は翌平日）、一般200円"),
        ("博多一双 アクセス", U["issou"], "祇園店：祇園町3-2、祇園駅 徒歩4分、11:00〜24:00、不定休、スープ売り切れ次第終了。博多駅東本店 11:00〜24:00。中洲店 19:00〜4:30"),
        ("承天寺（クロスロードふくおか）", U["jotenji"], "開祖 聖一国師（円爾）。山笠は聖一国師の祈祷がもととされる。うどん・そば・饅頭の製法を伝えたともいわれる。石庭「洗濤庭」、川上音二郎の墓。祇園駅から徒歩約5分"),
        ("東長寺（クロスロードふくおか）", U["tochoji"], "9:00〜17:00（大仏殿は16:45まで）。福岡大仏は高さ約16.1mの木造釈迦仏。806年頃に空海が建立と伝わる"),
        ("聖福寺（クロスロードふくおか）", U["shofukuji"], "禅宗の始祖 栄西が建立した日本最初の禅寺（1195年）。山門の勅額「扶桑最初禅窟」は後鳥羽上皇の宸筆。寺域は国指定史跡。祇園駅から徒歩約5分"),
        ("福岡アジア美術館 来館案内", U["ajibi"], "ギャラリー 9:30〜18:00（金・土は20:00まで、入室は閉室30分前まで）。毎週水曜休（休日なら翌平日）、12/26〜1/1休。リバレインセンタービル7・8階"),
        ("福岡アジア美術館 トップ", U["ajibi_top"], "アジア美術の歩き方 南アジア特別編 2026/9/19〜2027/1/11 一般1,000円。東南アジア編 2027/2/4〜 一般200円"),
        ("キャナルシティ博多 噴水ショー", U["canal_show"], "11/13〜2/28：昼10:00〜17:30は毎時、夜18:00 ダンシングウォーター、18:30・19:30・20:30・21:30 イルミネーションショー、19:00・21:00 アクアパノラマ（約10分）、20:00 アクアパノラマ（約5分）、22:00 ダンシングウォーター"),
        ("中洲川端→博多 終電 平日", q("中洲川端", "博多", D1, "23:59", "l"), "最終 0:40→博多0:44、210円"),
        ("中洲川端→博多 終電 土曜", q("中洲川端", "博多", D2, "23:59", "l"), "最終 0:40→博多0:44"),
    ] + YATAI_SOURCES + SUBWAY_SOURCES + SUN_SOURCES)

    N_YEAREND = notice(
        "年末年始は休む場所があります", "Some places close over New Year",
        "楽水園は12月29日〜1月1日、福岡アジア美術館は12月26日〜1月1日が休みです。屋台やお店の年末年始は店ごとに違います。",
        "Rakusuien closes 29 Dec–1 Jan and the Asian Art Museum 26 Dec–1 Jan. Yatai and shops set their own New Year days.",
        U["rakusui_info"], start="2026-12-15", to="2027-01-04")

    S = dict(
        hakata=dict(
            name=T("博多駅（JR博多シティ）", "Hakata Station (JR Hakata City)"), kind=T("駅・スタート", "Station / start"),
            blurb=T("博多口から南西へ歩いて15分ほどで住吉神社。天神のホテルからは地下鉄で。",
                    "Fifteen minutes’ walk south-west from the Hakata exit to Sumiyoshi Shrine. From a Tenjin hotel, take the subway."),
            lat=33.58966, lng=130.42063,
            body=T("・地下鉄と西鉄バスは、Suica・SUGOCA・nimoca・はやかけんなどの交通系ICカードで乗れます。この日は歩くのが中心で、地下鉄は帰りに1回乗るくらいです。\n"
                   "・駅の中のおすすめ：焼きたてのミニクロワッサンを量り売りする「イル・フォルノ・デル・ミニヨン」（写真6枚目）と、地下街の「名代ラーメン亭」（7枚目）。どちらも営業時間は公式では確かめられませんでした（要確認）。\n"
                   "・冬は駅前広場がイルミネーションで明るくなります。",
                   "• The subway and Nishitetsu buses take IC cards such as Suica, SUGOCA, nimoca and Hayakaken. Today is mostly on foot; you may ride the subway once on the way back.\n"
                   "• Recommended in the station: il FORNO del MIGNON, selling fresh mini croissants by weight (photo 6), and Nadai Ramen-tei in the underground mall (photo 7). Their hours could not be confirmed on an official site (please check).\n"
                   "• In winter the station square is lit up with illuminations."),
            gmaps=[gm("JR博多シティ", "JR Hakata City", 33.58966, 130.42063, "JR博多シティ")],
            links=[link("timetable", "福岡市地下鉄 1日乗車券", "Fukuoka subway one-day pass (Japanese)", U["subway_1day"]),
                   link("info", "交通系ICカードの使える範囲（SUGOCA）", "Where IC cards work (JR Kyushu, Japanese)", U["sugoca"])],
            rows=[row("fee", "地下鉄 天神〜博多・中洲川端・祇園は1回210円。1日乗車券 640円", "Subway: Tenjin to Hakata, Nakasu-Kawabata or Gion ¥210 a ride; one-day pass ¥640")],
            tip=T("運賃は乗換案内（2026年12月3日・5日）、1日乗車券は福岡市地下鉄、ICカードはJR九州（SUGOCA）のページで確認しました。",
                  "Fares from a route planner for 3 and 5 December 2026; pass from Fukuoka City Subway; IC cards from JR Kyushu.")),

        sumiyoshi=dict(
            name=T("住吉神社（すみよしじんじゃ）", "Sumiyoshi Shrine"), kind=T("神社・筑前国一之宮", "Shrine"),
            blurb=T("朱の柱に白い壁、まっすぐな屋根。最も古い神社建築の形のひとつ「住吉造」の本殿は国の重要文化財。",
                    "Vermilion pillars, white walls and a straight gabled roof: the main hall, in one of the oldest shrine styles, is an Important Cultural Property."),
            lat=33.58566, lng=130.41425,
            body=T("博多駅のすぐ南西にある、筑前国（ちくぜんのくに）の一之宮です。全国に2,129社ある住吉神社の中で最初の神社といわれ、古い書物には「住吉本社」「日本第一住吉宮」とも書かれています（神社の公式サイト）。大阪の住吉大社、下関の住吉神社とあわせて日本三大住吉のひとつです。\n\n"
                   "本殿は「住吉造（すみよしづくり）」。柱や垂木は丹塗り、壁は白、屋根はまっすぐな切妻で、国の重要文化財に指定されています。境内には御神木の「一夜松」、手に触れると力をもらえるという古代力士像、岩の鳥居の奥をのぞく「のぞき稲荷」も。\n\n"
                   "朝の境内は静かで、ビルの街の中とは思えない木立です。御朱印は社務所で9:00〜17:00。",
                   "Just south-west of Hakata Station, this is the first shrine of the old Chikuzen province. It is said to be the very first of Japan’s 2,129 Sumiyoshi shrines, and old texts call it the “head Sumiyoshi” (shrine website). With Sumiyoshi Taisha in Osaka and Sumiyoshi Shrine in Shimonoseki it is one of Japan’s three great Sumiyoshi shrines.\n\n"
                   "The main hall is in the Sumiyoshi style: vermilion pillars and rafters, white walls and a straight gabled roof. It is an Important Cultural Property. Also in the grounds: the sacred Ichiya pine, a statue of an ancient sumo wrestler whose hand is said to give you strength, and the Nozoki Inari, where you peer through a rock gate.\n\n"
                   "In the morning the grounds are quiet and green, hard to believe you are among office blocks. Goshuin stamps at the office, 9:00–17:00."),
            gmaps=[gm("住吉神社", "Sumiyoshi Shrine", 33.58566, 130.41425, "住吉神社 福岡市博多区住吉")],
            links=[link("official", "住吉神社（公式）", "Sumiyoshi Shrine (official, Japanese)", U["sumiyoshi"]),
                   link("info", "境内のご案内", "Shrine grounds guide (Japanese)", U["sumiyoshi_map"])],
            rows=[row("hours", "社務所・御朱印 9:00〜17:00", "Shrine office and goshuin 9:00–17:00"), row("fee", "境内は無料", "Grounds free")],
            tip=T("由緒と境内は住吉神社の公式サイトで確認しました。", "History and grounds from the shrine’s official website.")),

        rakusuien=dict(
            name=T("楽水園（らくすいえん）", "Rakusuien garden"), kind=T("日本庭園・茶室", "Japanese garden / tea room"),
            caution=T("火曜休み（休日なら翌日）", "Closed Tuesdays (next day if a holiday)"),
            blurb=T("ビルの谷間の池泉回遊式の庭。入園100円。開催日には茶室で抹茶の一服も。",
                    "A stroll garden with a pond, tucked between office blocks. ¥100. On some days, a bowl of matcha in the tea room."),
            lat=33.58655, lng=130.41327,
            body=T("明治39年（1906年）に博多の商人・下澤善右衛門親正（しもざわぜんえもんちかまさ）が住吉の別荘を建てた跡を、1995年に福岡市が日本庭園として整えた庭です。池のまわりを歩いて回る池泉回遊式で、滝の石組み、地中の水音を聴く水琴窟（すいきんくつ）があります。\n\n"
                   "入口の塀は「博多塀」。豊臣秀吉が戦で焼けた博多の町を立て直したとき、焼けた石や瓦を粘土で固めて築いた塀の様式です。\n\n"
                   "・茶室の一服（1,100円、入園料は別、干菓子付き）：10:00・10:40・11:20・14:00・14:40・15:20の各回、約30分。開くのは不定期なので、公式サイトの催し物カレンダーで日を確かめてください。受付は当日窓口。茶室の中の撮影はできません。未就学児は茶室に入れません。\n"
                   "・入園料 大人100円。9:00〜17:00、火曜休み（休日なら翌日）、12月29日〜1月1日休み。",
                   "Rakusuien stands on the site of a villa built in 1906 by the Hakata merchant Shimozawa Zen’emon Chikamasa; the city opened it as a Japanese garden in 1995. You walk around a pond past a stone waterfall and a suikinkutsu, a buried jar that rings when water drips into it.\n\n"
                   "The wall at the entrance is a “Hakata wall”, built the way Hakata was rebuilt under Toyotomi Hideyoshi: burnt stones and roof tiles from the war, set in clay.\n\n"
                   "• Matcha in the tea room (¥1,100 plus admission, with dry sweets): sittings at 10:00, 10:40, 11:20, 14:00, 14:40 and 15:20, about 30 minutes. It runs on some days only, so check the event calendar on the official site. Sign up at the counter on the day. No photos inside the tea room; no preschool children.\n"
                   "• Admission ¥100. 9:00–17:00, closed Tuesdays (next day if a holiday) and 29 Dec–1 Jan."),
            gmaps=[gm("楽水園", "Rakusuien", 33.58655, 130.41327, "楽水園 福岡市博多区住吉")],
            links=[link("official", "楽水園 ご利用案内", "Rakusuien visitor info (Japanese)", U["rakusui_info"]),
                   link("official", "催し物カレンダー（茶室の一服の日）", "Event calendar: tea-room days (Japanese)", U["rakusui_cal"])],
            rows=[row("hours", "9:00〜17:00、火曜休み（休日なら翌日）、12/29〜1/1休み", "9:00–17:00; closed Tuesdays (next day if a holiday) and 29 Dec–1 Jan"),
                  row("fee", "入園 大人100円。茶室の一服 1,100円（開催日のみ）", "Admission ¥100. Matcha in the tea room ¥1,100 (on some days)")],
            tip=T("時間・料金・茶室の一服は楽水園の公式サイト（福岡市の日本庭園）で確認しました。", "Hours, prices and the tea-room sittings from Rakusuien’s official site.")),

        kushida=dict(
            name=T("櫛田神社（くしだじんじゃ）と博多町家ふるさと館", "Kushida Shrine and Hakata Machiya Folk Museum"), kind=T("神社", "Shrine"),
            blurb=T("祭りで使う高さ約13mの飾り山笠が、6月をのぞいて一年中境内に。向かいに明治の町家。",
                    "A 13-metre festival float stands in the grounds all year except June. A Meiji-era merchant house opposite."),
            lat=33.59307, lng=130.41068,
            body=T("博多の総鎮守で、地元では「お櫛田さん」。7月の博多祇園山笠で飾る「飾り山笠（かざりやま）」が、6月をのぞいて一年中境内に置かれています。高さ約13m、表と裏（見送り）で別の場面の人形が飾られていて、毎年7月1日に新しいものに替わります。\n\n"
                   "楼門のそばの大イチョウ「櫛田の銀杏（ぎなん）」は、樹齢1,000年を超えるとされる御神木です。楼門の天井には十二支と方位の盤。夜の境内も静かでいい雰囲気です（写真1枚目）。\n\n"
                   "神社の向かいの「博多町家ふるさと館」（10:00〜18:00、200円、第4月曜休み）では、明治・大正の博多の町家と暮らしを見られます。",
                   "Hakata’s guardian shrine, known locally as O-Kushida-san. A decorated float (kazariyama) from the July Hakata Gion Yamakasa festival stands in the grounds all year except June. It is about 13 m tall, with different scenes of dolls on the front and the back, and is replaced with a new one every 1 July.\n\n"
                   "The huge ginkgo by the gate, Kushida no Ginnan, is a sacred tree said to be over 1,000 years old. Look up at the gate’s ceiling for a wheel of the twelve zodiac animals. The grounds are quiet and lovely at night too (photo 1).\n\n"
                   "Opposite the shrine, the Hakata Machiya Folk Museum (10:00–18:00, ¥200, closed fourth Monday) shows a Meiji–Taisho era merchant house and daily life."),
            gmaps=[gm("櫛田神社", "Kushida Shrine", 33.59307, 130.41068, "櫛田神社 福岡"),
                   gm("博多町家ふるさと館", "Hakata Machiya Folk Museum", 33.59343, 130.41123, "博多町家ふるさと館")],
            links=[link("info", "櫛田神社（福岡県の観光サイト）", "Kushida Shrine (Fukuoka tourism site)", U["kushida"], "https://www.crossroadfukuoka.jp/en/spot/12510"),
                   link("official", "博多町家ふるさと館", "Hakata Machiya Folk Museum", U["machiya"], "https://hakatamachiya.com/en/")],
            rows=[row("hours", "開門 4:00〜22:00（社務所 9:00〜17:00）", "Gates open 4:00–22:00 (shrine office 9:00–17:00)"),
                  row("fee", "境内は無料。博多町家ふるさと館 200円", "Shrine grounds free. Hakata Machiya Folk Museum ¥200")],
            tip=T("時間と飾り山笠は福岡県の公式観光サイト、ふるさと館は館の公式サイトで確認しました。",
                  "Hours and the float from the prefecture’s official tourism site; the folk museum from its own website.")),

        issou=dict(
            name=T("博多一双（はかたいっそう）祇園店", "Hakata Issou (Gion)"), kind=T("お昼：豚骨ラーメン", "Lunch: tonkotsu ramen"),
            caution=T("スープが売り切れると閉店。昼どきは並ぶことも", "Closes when the soup runs out; there can be a queue at lunchtime"),
            blurb=T("泡立つように濃い豚骨スープ。旧市街の真ん中、祇園駅から歩いて4分。",
                    "A rich, frothy tonkotsu broth, in the middle of the old town, four minutes from Gion Station."),
            lat=33.59195, lng=130.4128,
            body=T("泡立つような、とろっと濃い豚骨スープで知られるラーメン店です。細い麺で、食べ終わったら「替え玉」で麺だけおかわりもできます。おすすめです。\n\n"
                   "博多駅の東側には本店（博多駅東3-1-6、11:00〜24:00）、中洲には夜だけ開く中洲店（19:00〜翌4:30）もあります。写真は博多駅東本店。\n\n"
                   "祇園店は11:00〜24:00、不定休。スープが売り切れ次第終わります。",
                   "A ramen shop known for its rich, almost frothy tonkotsu (pork bone) broth with thin noodles. When you finish, order a kaedama: a second serving of noodles for the same bowl. Recommended.\n\n"
                   "There is also the main shop east of Hakata Station (11:00–24:00) and a late-night shop in Nakasu (19:00–4:30). The photos are from the main shop.\n\n"
                   "The Gion shop is open 11:00–24:00, closed on irregular days, and closes early if the soup runs out."),
            gmaps=[gm("博多一双 祇園店", "Hakata Issou Gion", 33.59195, 130.4128, "博多一双 祇園店"),
                   gm("博多一双 博多駅東本店", "Hakata Issou main shop", 33.58651, 130.42509, "博多一双 博多駅東本店")],
            links=[link("official", "博多一双 店舗と営業時間", "Hakata Issou shops and hours (Japanese)", U["issou"])],
            rows=[row("hours", "祇園店 11:00〜24:00、不定休（スープ売り切れ次第終了）", "Gion shop 11:00–24:00, irregular closing days (until the soup runs out)")],
            tip=T("店舗と営業時間は博多一双の公式サイトで確認しました。", "Shops and hours from Hakata Issou’s official site.")),

        jotenji=dict(
            name=T("承天寺（じょうてんじ）と博多千年門", "Jotenji Temple and Hakata Sennen-mon Gate"), kind=T("寺・博多旧市街", "Temple / old Hakata"),
            blurb=T("うどん・そば・饅頭の製法を伝えたといわれる聖一国師の寺。白い砂の石庭「洗濤庭」。",
                    "The temple of the monk Shoichi Kokushi, said to have brought udon, soba and manju to Japan. A white-gravel garden, Sentei."),
            lat=33.59514, lng=130.4171,
            body=T("宋で学んだ聖一国師（円爾）が開いた寺です。博多祇園山笠は、聖一国師が疫病を払うために行った祈祷がもとになったといわれ、うどん・そば・饅頭の作り方を中国から伝えたとも伝わります（福岡県の観光サイト）。\n\n"
                   "白い砂に波を描いた石庭「洗濤庭（せんとうてい）」、明治の興行師・川上音二郎の墓があります。境内で入れる場所は入口の掲示に従ってください。\n\n"
                   "寺の前の「承天寺通り」は、石畳と塀が続く静かな道。その入口に立つ木造の門が「博多千年門」です。",
                   "Founded by Shoichi Kokushi (Enni), a monk who studied in Song China. The Hakata Gion Yamakasa festival is said to have begun with his prayers against an epidemic, and he is said to have brought the making of udon, soba and manju from China (prefecture tourism site).\n\n"
                   "The temple has Sentei, a white-gravel garden raked into waves, and the grave of the Meiji showman Kawakami Otojiro. Follow the signs at the entrance about where you may go.\n\n"
                   "Jotenji-dori in front of the temple is a quiet street of stone paving and walls, with the wooden Hakata Sennen-mon gate at its entrance."),
            gmaps=[gm("承天寺", "Jotenji Temple", 33.59514, 130.4171, "承天寺 福岡市博多区"),
                   gm("博多千年門", "Hakata Sennen-mon Gate", 33.59441, 130.41712, "博多千年門")],
            links=[link("info", "承天寺（福岡県の観光サイト）", "Jotenji (Fukuoka tourism site)", U["jotenji"], "https://www.crossroadfukuoka.jp/en/spot/11507")],
            rows=[row("fee", "拝観の時間・料金は公式では確かめられませんでした（要確認）", "Visiting hours and fees could not be confirmed officially (please check)")],
            tip=T("由緒は福岡県の公式観光サイト「クロスロードふくおか」で確認しました。", "History from Crossroad Fukuoka, the prefecture’s official tourism site.")),

        tochoji=dict(
            name=T("東長寺（とうちょうじ）", "Tochoji Temple"), kind=T("寺・福岡大仏", "Temple / Fukuoka Daibutsu"),
            blurb=T("朱色の五重塔と、高さ約16mの木造の福岡大仏。", "A vermilion pagoda and the 16-metre wooden Fukuoka Daibutsu."),
            lat=33.59523, lng=130.41387,
            body=T("唐から帰った空海（弘法大師）が806年ごろに建てたと伝わる寺です。大仏殿の「福岡大仏」は高さ約16.1mの木造の釈迦如来の座像で、座像としては日本一の大きさとされています。大仏殿は16:45まで。拝観の料金は公式では確かめられませんでした（要確認）。\n\n"
                   "大通り（大博通り）に面した朱色の五重塔が目印。地下鉄の祇園駅を出てすぐです。",
                   "Tochoji is said to have been founded around 806 by Kukai (Kobo Daishi) on his return from China. In its Daibutsu hall sits the Fukuoka Daibutsu, a wooden seated Buddha about 16.1 m tall, said to be the largest seated wooden Buddha in Japan. The hall is open until 16:45. The fee could not be confirmed on an official site (please check).\n\n"
                   "Look for the vermilion pagoda on Taihaku-dori, right by Gion subway station."),
            gmaps=[gm("東長寺", "Tochoji Temple", 33.59523, 130.41387, "東長寺 福岡市博多区")],
            links=[link("info", "東長寺（福岡県の観光サイト）", "Tochoji (Fukuoka tourism site)", U["tochoji"], "https://www.crossroadfukuoka.jp/en/spot/12556")],
            rows=[row("hours", "9:00〜17:00（大仏殿は16:45まで）", "9:00–17:00 (Daibutsu hall until 16:45)")],
            tip=T("時間と由緒は福岡県の公式観光サイト「クロスロードふくおか」で確認しました（東長寺の公式サイトには拝観の案内がありません）。",
                  "Checked on Crossroad Fukuoka, the prefecture’s official tourism site (the temple’s own site has no visiting information).")),

        shofukuji=dict(
            name=T("聖福寺（しょうふくじ）", "Shofukuji Temple"), kind=T("寺・日本最初の禅寺", "Temple / Japan’s first Zen temple"),
            blurb=T("1195年、栄西が開いた日本最初の禅寺。山門の額は後鳥羽上皇の筆。", "Japan’s first Zen temple, founded by Eisai in 1195. The gate’s plaque was written by Emperor Go-Toba."),
            lat=33.59701, lng=130.4142,
            body=T("禅宗を日本に伝えた栄西（えいさい）が1195年に建てた、日本最初の禅寺です。山門に掲げられた「扶桑最初禅窟（ふそうさいしょぜんくつ）」の額は後鳥羽上皇の筆。総門・山門・仏殿がまっすぐ並ぶ禅寺らしい伽藍で、寺の範囲は国の史跡です。\n\n"
                   "池にかかる石の橋と、その奥の山門の眺めが見どころ。秋は池のまわりのモミジも色づきます。拝観の時間と入れる範囲は公式では確かめられませんでした（要確認）。",
                   "Founded in 1195 by Eisai, who brought Zen to Japan, this is Japan’s first Zen temple. The plaque on the main gate, “the first Zen temple in Japan”, was written by Emperor Go-Toba. The outer gate, main gate and Buddha hall stand in a straight line, a classic Zen layout; the precinct is a National Historic Site.\n\n"
                   "The view across the stone bridge over the pond to the main gate is the one to see, with maples around the pond in autumn. Visiting hours and which parts are open could not be confirmed officially (please check)."),
            gmaps=[gm("聖福寺", "Shofukuji Temple", 33.59701, 130.4142, "聖福寺 福岡市博多区")],
            links=[link("info", "聖福寺（福岡県の観光サイト）", "Shofukuji (Fukuoka tourism site)", U["shofukuji"], "https://www.crossroadfukuoka.jp/en/spot/12554")],
            rows=[row("hours", "拝観の時間は要確認", "Visiting hours: please check")],
            tip=T("由緒は福岡県の公式観光サイト「クロスロードふくおか」で確認しました。", "History from Crossroad Fukuoka, the prefecture’s official tourism site.")),

        ajibi=dict(
            name=T("川端通商店街と福岡アジア美術館", "Kawabata arcade and Fukuoka Asian Art Museum"), kind=T("商店街・美術館", "Arcade / museum"),
            caution=T("美術館は水曜休み（休日なら翌平日）", "The museum is closed on Wednesdays (next weekday if a holiday)"),
            blurb=T("櫛田神社の北へ続く古いアーケードを抜けて、アジアの近現代美術の美術館へ。", "Through the old covered arcade north of Kushida Shrine to a museum of modern Asian art."),
            lat=33.59504, lng=130.40576,
            body=T("櫛田神社の北には、昔からの川端通商店街のアーケード（写真1・2枚目）。抜けた先の博多リバレインの7・8階が福岡アジア美術館です。アジアの近現代美術を集めた美術館で、展覧会は時期ごとに替わります。\n\n"
                   "・2027年1月11日までは「アジア美術の歩き方 南アジア特別編」（一般1,000円）、2月4日からは「東南アジア編」（一般200円）。そのあいだの展示は公式サイトで。\n"
                   "・ギャラリーは9:30〜18:00（金・土は20:00まで）。入室は閉室の30分前まで。水曜休み、12月26日〜1月1日休み。\n\n"
                   "見終わったら、那珂川沿いを南へ歩いて「福博であい橋」へ。夕方は中洲のネオンが川に映りはじめます。",
                   "North of Kushida Shrine runs the old Kawabata shopping arcade (photos 1–2). At its far end, floors 7–8 of Hakata Riverain hold the Fukuoka Asian Art Museum, devoted to modern and contemporary Asian art, with changing exhibitions.\n\n"
                   "• Until 11 January 2027: “South Asia special” (¥1,000); from 4 February: “Southeast Asia” (¥200). Check the website for the weeks in between.\n"
                   "• Galleries 9:30–18:00 (Fridays and Saturdays until 20:00); last entry 30 minutes before closing. Closed Wednesdays and 26 Dec–1 Jan.\n\n"
                   "Afterwards, walk south along the Naka River to Fukuhaku Deai Bridge, where Nakasu’s neon starts to shine on the water in the evening."),
            gmaps=[gm("福岡アジア美術館", "Fukuoka Asian Art Museum", 33.59504, 130.40576, "福岡アジア美術館"),
                   gm("川端通商店街", "Kawabata arcade", 33.59496, 130.40793, "川端通商店街")],
            links=[link("official", "福岡アジア美術館 来館案内", "Fukuoka Asian Art Museum: visit", U["ajibi"], "https://faam.city.fukuoka.lg.jp/en/visit/")],
            rows=[row("hours", "ギャラリー 9:30〜18:00（金・土は20:00まで）、水曜休み、12/26〜1/1休み", "Galleries 9:30–18:00 (Fri–Sat until 20:00); closed Wednesdays and 26 Dec–1 Jan"),
                  row("fee", "南アジア特別編 一般1,000円（2027年1月11日まで）", "South Asia special ¥1,000 (until 11 Jan 2027)", until="2027-01-11"),
                  row("fee", "東南アジア編 一般200円（2027年2月4日から）", "Southeast Asia ¥200 (from 4 Feb 2027)", start="2027-01-12")],
            tip=T("時間・休み・観覧料は福岡アジア美術館の公式サイトで確認しました。", "Hours, closing days and prices from the museum’s official website.")),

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
            gmaps=[gm("キャナルシティ博多", "Canal City Hakata", 33.58967, 130.41114, "キャナルシティ博多"),
                   gm("福博であい橋", "Fukuhaku Deai Bridge", 33.59137, 130.40498, "福博であい橋")],
            links=[link("official", "噴水ショーのスケジュール", "Fountain show schedule (official)", U["canal_show"]),
                   link("official", "キャナルシティ博多", "Canal City Hakata (official)", U["canal"])],
            rows=[row("hours", "夜のショー 18:00〜22:00（30分ごと。19:00・21:00 がアクアパノラマ）", "Evening shows 18:00–22:00 every 30 min (Aqua Panorama at 19:00 and 21:00)", until="2027-02-28"),
                  row("fee", "無料", "Free"), SUN],
            tip=T("ショーの時間はキャナルシティ博多の公式サイト（11月13日〜2月28日のスケジュール）、日の入りは国立天文台で確認しました。予告なく変わることがあります。",
                  "Show times from Canal City’s official site (schedule for 13 November–28 February); sunsets from the National Astronomical Observatory. Times can change without notice.")),

        yatai=dict(
            name=T("中洲の屋台", "Nakasu yatai food stalls"), kind=T("晩ごはん：屋台", "Dinner: yatai"),
            caution=T("雨の日や定休日は休む店も。座る前に料金と注文のしかたを確認", "Some close in rain or on their day off. Check prices and how ordering works before you sit"),
            blurb=T("那珂川に中洲のネオンが映る川沿いに、夕方から屋台が並びます。",
                    "In the evening, food stalls line the river where Nakasu’s neon shines on the water."),
            lat=33.58985, lng=130.4078,
            body=T("夜の福岡らしさをいちばん感じられる場所です。夕方、那珂川（なかがわ）沿いに屋台が並びはじめます。ラーメンやおでん、焼き鳥を、小さな屋台でほかのお客さんと肩を並べて。1軒で長居せず、軽く食べて次へ行くのが屋台の楽しみ方です。\n\n"
                   "・開く時間は店ごとに違いますが、福岡市の観光サイトで紹介されている屋台は18:00ごろから。閉店は24時〜深夜2時台までさまざまです。\n"
                   "・福岡市の条例で、屋台は料金を見やすい場所に表示することになっています（「時価」は不可）。「お通し」や注文のしかたは店ごとなので、座る前に確かめると安心です。\n"
                   "・支払い方法も店ごとに違うので、現金も持っておくと困りません。\n\n"
                   "帰りは、中洲川端駅から地下鉄で博多駅・天神へ。博多行きの最終は0:40です（2026年12月の平日・土曜）。",
                   "This is where Fukuoka’s nights feel most like Fukuoka. In the evening the yatai stalls set up along the Naka River. Sit shoulder to shoulder with other customers for ramen, oden or yakitori. Don’t settle in at one stall: eat a little and move on.\n\n"
                   "• Opening times vary, but the stalls on the city’s tourism site open from about 18:00 and close anywhere from midnight to after 2:00.\n"
                   "• By city rules, every stall must show its prices where you can see them (no “market price”). Table charges and how to order differ, so check before you sit down.\n"
                   "• Payment methods vary too, so carry some cash.\n\n"
                   "To get back, take the subway from Nakasu-Kawabata to Hakata or Tenjin. The last train to Hakata leaves at 0:40 (weekdays and Saturdays, December 2026)."),
            gmaps=[gm("中洲 清流公園の屋台", "Nakasu yatai (Seiryu Park)", 33.58985, 130.4078, "中洲 屋台 清流公園")],
            links=[link("info", "屋台の利用について（福岡市）", "Using the yatai (Fukuoka City, Japanese)", YATAI_ROWS["qa"]),
                   link("info", "屋台の紹介（よかなび）", "Yatai guide (Yokanavi)", YATAI_ROWS["yoka"])],
            rows=[row("hours", "多くは18:00ごろから深夜まで（店ごとに違う）", "Most open from about 18:00 until late (varies by stall)"),
                  row("train", "地下鉄 中洲川端→博多 最終0:40", "Subway: last train Nakasu-Kawabata → Hakata 0:40")],
            tip=T("屋台のルールは福岡市の屋台Q&A、時間はよかなび（福岡市の観光サイト）、最終の地下鉄は乗換案内（2026年12月3日・5日）で確認しました。",
                  "Rules from Fukuoka City’s yatai Q&A; hours from Yokanavi (the city’s tourism site); last train from a route planner for 3 and 5 December 2026.")),
    )

    C = dict(
        file="fukuoka-city.json", course="late",
        order=["hakata", "sumiyoshi", "rakusuien", "kushida", "issou", "jotenji", "tochoji", "shofukuji", "ajibi", "canal", "yatai"],
        spots=dict(
            hakata=dict(
                pre=T("朝は住吉神社の木立と、ビルの谷間の日本庭園。昼は泡立つ豚骨ラーメン。午後は寺の並ぶ博多の旧市街と古いアーケードを歩き、夕方は川沿いで中洲のネオンが灯るのを見て、夜は噴水のショーと屋台。博多駅から歩いて回れる1日です。\n\n"
                      "9:30に博多口を出て、住吉通りを南西へ歩いて13分ほどで住吉神社（Googleマップの徒歩ルートで）。天神のホテルからは、地下鉄空港線で博多駅へ（3駅、210円）。",
                      "Morning among the trees of Sumiyoshi Shrine and in a garden hidden between office blocks; frothy tonkotsu ramen for lunch; an afternoon in Hakata’s old temple quarter and an old arcade; dusk by the river as Nakasu’s neon comes on; fountains and yatai at night. A day on foot from Hakata Station.\n\n"
                      "Leave the Hakata exit at 9:30 and walk south-west along Sumiyoshi-dori for about 13 minutes to the shrine (follow Google Maps on foot). From a Tenjin hotel, take the Kuko subway line to Hakata (three stops, ¥210)."),
                caution=T("火曜は楽水園、水曜はアジア美術館が休み", "Rakusuien closed Tuesdays, Asian Art Museum closed Wednesdays"),
                notices=[N_YEAREND],
                time=(DEP, "9:30", "9:30")),
            sumiyoshi=dict(time=(VIS, "9:45〜10:10", "9:45–10:10")),
            rakusuien=dict(pre=T("住吉神社の北の入口から歩いて2分。開催日なら10:40の回の茶室の一服に間に合います。",
                                 "Two minutes’ walk from the shrine’s north gate. On tea-room days you can join the 10:40 sitting."),
                           time=(VIS, "10:15〜11:00", "10:15–11:00")),
            kushida=dict(pre=T("キャナルシティの横を抜けて北へ、歩いて13分ほど。", "North past Canal City, about 13 minutes on foot."),
                         time=(VIS, "11:15〜12:00", "11:15–12:00")),
            issou=dict(pre=T("櫛田神社から東へ歩いて5分ほど。", "About five minutes’ walk east of Kushida Shrine."),
                       time=(VIS, "12:05〜12:50", "12:05–12:50")),
            jotenji=dict(pre=T("大博通りを渡って、承天寺通りへ（歩いて5分ほど）。", "Across Taihaku-dori to Jotenji-dori (about five minutes)."),
                         time=(VIS, "12:55〜13:20", "12:55–13:20")),
            tochoji=dict(pre=T("承天寺から歩いて4分ほど。", "About four minutes’ walk from Jotenji."), time=(VIS, "13:25〜14:05", "13:25–14:05")),
            shofukuji=dict(pre=T("東長寺から北へ歩いて3分ほど。", "About three minutes’ walk north of Tochoji."), time=(VIS, "14:10〜14:35", "14:10–14:35")),
            ajibi=dict(pre=T("聖福寺から西へ歩いて10分ほどで川端通商店街の北の端。博多リバレインの7階へ。",
                             "About ten minutes’ walk west to the north end of the Kawabata arcade, then up to the 7th floor of Hakata Riverain."),
                       time=(VIS, "14:45〜16:30", "14:45–16:30")),
            canal=dict(pre=T("那珂川沿いを南へ歩いて福博であい橋へ（10分ほど）。12月は17:10ごろが日の入りで、川沿いのネオンが灯りはじめます。そこから歩いて12分ほどでキャナルシティ。お店を見ながら、18:30のイルミネーションショーと19:00のアクアパノラマへ。",
                             "Walk south along the Naka River to Fukuhaku Deai Bridge (about 10 minutes). In December the sun sets around 17:10 and the riverside neon starts to glow. Canal City is about 12 minutes on foot from there; browse the shops until the 18:30 illumination show and the 19:00 Aqua Panorama."),
                       time=(VIS, "16:45〜19:10（であい橋の夕暮れを含む）", "16:45–19:10 (including dusk at Deai Bridge)")),
            yatai=dict(pre=T("キャナルシティから川の方へ歩いて5分ほど。", "About five minutes’ walk from Canal City towards the river."),
                       time=(VIS, "19:15〜21:30", "19:15–21:30")),
        ),
    )

    def sections(N):
        return [{"first": 1, "last": N["rakusuien"], "area": T("博多駅・住吉", "Hakata Station / Sumiyoshi"), "title": T("朝の神社と、ビルの谷間の庭", "A morning shrine and a hidden garden")},
                {"first": N["kushida"], "last": N["shofukuji"], "area": T("博多旧市街", "Old Hakata"), "title": T("櫛田神社と、寺の並ぶ旧市街", "Kushida Shrine and the temple quarter")},
                {"first": N["ajibi"], "last": N["yatai"], "area": T("川端・中洲", "Kawabata / Nakasu"), "title": T("古いアーケードから、川沿いの屋台へ", "From the old arcade to the riverside yatai")}]

    def hints(N, h, ns):
        return [
            h("kushida", {"none": ns("rakusuien")},
              "楽水園に寄らない日（火曜など）は、住吉神社からそのまま北へ。キャナルシティの昼の噴水（毎時0分）を見てから櫛田神社へ。",
              "Skipping Rakusuien (it closes on Tuesdays)? Walk straight north from Sumiyoshi Shrine and catch Canal City’s daytime fountain show (on the hour) on the way to Kushida Shrine."),
            h("canal", {"none": ns("ajibi")},
              "アジア美術館に寄らない日（水曜など）は、川端通商店街をゆっくり歩いて、中洲の川沿いへ。夕暮れまでキャナルシティでお店を見るのもいいと思います。",
              "Not going to the Asian Art Museum (it closes on Wednesdays)? Take your time in the Kawabata arcade, then the Nakasu riverside, and browse Canal City until dusk."),
            h("jotenji", {"none": ns("issou")},
              "お昼をラーメンにしない日は、キャナルシティや博多駅のレストラン街も近くです。",
              "Not having ramen? The restaurant floors of Canal City and Hakata Station are close by."),
            h("yatai", {"none": ns("canal")},
              "キャナルシティに寄らない日は、福博であい橋から川沿いを南へ歩いてそのまま屋台へ（5分ほど）。",
              "Skipping Canal City? From Fukuhaku Deai Bridge, walk south along the river straight to the yatai (about five minutes)."),
        ]

    build(MID, "build_fukuoka_city_data.py", C, S, PHOTOS, SOURCES, sections, hints, fixed=("hakata", "yatai"),
          note="福岡 博多の1日（fukuoka-city/ のページ専用。形は eizan-line.json と同じ）。博多駅9:30→住吉神社→楽水園→櫛田神社→博多一双 祇園店→承天寺→東長寺→聖福寺→川端通・福岡アジア美術館→福博であい橋の夕暮れ→キャナルシティ→中洲の屋台。",
          photo_note="写真は images/fukuoka-city/（<id>-<n>.jpg はオーナーの写真＝fukuoka/img/ と同じ。kawabata-1・2 は川端通商店街、issou は博多駅東本店。<id>-w<n>.jpg は Wikimedia Commons、一覧は scripts/fukuoka_city_web_photos.json）。")
