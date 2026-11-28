#!/usr/bin/env python3
"""糸島（いとしま）の1日のデータを書き出す。コースごとに1ファイル。車なし（電車と昭和バス）で回る。

使い方: python3 scripts/build_itoshima_data.py   （そのあと python3 scripts/sync_itoshima.py）
- data/routes/itoshima.json          … late ＝芥屋の大門と二見ヶ浦（5か所）。筑前前原9:40の芥屋線→芥屋の大門（遊覧船・お昼）→12:31のバスで櫻井神社→二見ヶ浦の夕日→ウエストコーストライナーで博多・天神へ
- data/routes/itoshima-shiraito.json … early＝白糸の滝と二見ヶ浦（5か所）。筑前前原10:30（土日祝9:55）の白糸線→白糸の滝でお昼→14:35の野北・二見ヶ浦線で櫻井神社→二見ヶ浦の夕日
  （late / early はコース切り替えの仕組みの名前を借りているだけ。ファイル名の違いは scripts/sync_itoshima.py）
- 車なしで回れるかの確認（2026-11-29）：昭和バスの公式時刻表（PDF）で、芥屋線・野北・二見ヶ浦線・白糸線・西の浦線（糸島サンセットライン）・
  ウエストコーストライナーの時刻を確かめ、芥屋と二見ヶ浦をつなぐ便（西の浦線の快速）と、白糸の滝の往復が1日に収まることを確認した。
  白糸の滝と芥屋の大門を同じ日に回る便はない（前原で乗り継ぐと二見ヶ浦の夕日に間に合わない）ので、コースを分けた。
- 起点は博多駅〜天神のホテル（九州のマップの決まり、2026-11-29）。オーナーは糸島の名所には行っていない（写真は筑前前原駅だけ）ので文章は中立に
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- JR（地下鉄直通）の時刻は乗換案内の2026年12月3日（木）・5日（土）。バスは昭和バスの公式時刻表（ウエストコーストライナー・野北・二見ヶ浦線・西の浦線は
  2026年4月4日改正、芥屋線は2025年10月1日改正、白糸線は2026年4月1日改正）。改正があったら確かめ直す
- 写真：<スポットのid>-<番号>.jpg はオーナーの写真（筑前前原駅は写真アプリから、博多駅は fukuoka/img/ と同じ）、<スポットのid>-w<番号>.jpg は
  Wikimedia Commons（クレジットは scripts/itoshima_web_photos.json。keya-w3・shiraito-w3 は縦の写真を横長に切り抜いたもの）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/itoshima"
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


WEB = json.load(open(f"{R}/scripts/itoshima_web_photos.json", encoding="utf-8"))
w = lambda sid, n: cc(next(x for x in WEB[sid] if x["file"] == f"{sid}-w{n}.jpg"))
PHOTOS = {
    "hakata": ["hakata-1.jpg", "hakata-2.jpg"],
    "maebaru": ["maebaru-1.jpg", "maebaru-2.jpg"],
    "keya": [w("keya", 3), w("keya", 1), w("keya", 2)],
    "shiraito": [w("shiraito", 1), w("shiraito", 3), w("shiraito", 2)],
    "sakurai": [w("sakurai", 1), w("sakurai", 2), w("sakurai", 3)],
    "futami": [w("futami", 1), w("futami", 3), w("futami", 2), w("futami", 4), w("futami", 5), w("futami", 6)],
}

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜と土曜
SB = "https://www.showa-bus.jp/wp-content/uploads"
U = dict(
    wcl=f"{SB}/2026/03/0_04_westcoastliner_20260401.pdf", keya_bus=f"{SB}/2025/09/3_26_keya_20251001.pdf",
    nogita=f"{SB}/2026/03/3_28_nogita_futamigaura_20260404.pdf", shiraito_bus=f"{SB}/2026/03/3_36_shiraito_20260401.pdf",
    nishinoura=f"{SB}/2026/03/3_16_nishinoura_20260404.pdf", showa_tt="https://www.showa-bus.jp/bus_timetable/",
    showa_status="https://showa-bus.jp/prompt/unkoujokyo/", showa_tickets="https://www.showa-bus.jp/tickets/",
    showa_en="https://transfer.navitime.biz/showa-bus-en/pc/top/Top",
    freepass="https://www.crossroadfukuoka.jp/event/16787", maas="https://www.crossroadfukuoka.jp/course/maas-itoshima1",
    futami="https://www.crossroadfukuoka.jp/spot/12456", sakurai="https://www.crossroadfukuoka.jp/spot/14788",
    sakurai_official="https://sakuraijinja.com/", keya_park="https://www.crossroadfukuoka.jp/spot/16842",
    keya_boat="https://www.crossroadfukuoka.jp/experience/12362", kaki="https://www.crossroadfukuoka.jp/feature/itoshima-kaki",
    shiraito="https://shiraitonotaki.jp/", shiraito_faq="https://shiraitonotaki.jp/question/", shiraito_menu="https://shiraitonotaki.jp/menu/",
    shiraito_bus_page="https://shiraitonotaki.jp/bus/", shiraito_somen="https://shiraitonotaki.jp/somen/",
    shiraito_cr="https://www.crossroadfukuoka.jp/spot/10063",
    sugoca="https://www.jrkyushu.co.jp/sugoca/area/each/index.html",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s4112.html", sun_mar="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s4103.html",
    sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s4106.html", sun_sep="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s4109.html",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("博多→筑前前原 平日（芥屋のコース）", q("博多", "筑前前原", D1, "09:33", "a"), "博多8:47（地下鉄空港線 西唐津行き、JR筑肥線へ直通）→筑前前原9:30、640円。天神8:54発"),
    ("博多→筑前前原 土曜（芥屋のコース）", q("博多", "筑前前原", D2, "09:33", "a"), "博多8:44→筑前前原9:26、640円"),
    ("博多→筑前前原 平日（白糸の滝のコース）", q("博多", "筑前前原", D1, "10:24", "a"), "博多9:41→筑前前原10:23"),
    ("博多→筑前前原 土曜（白糸の滝のコース）", q("博多", "筑前前原", D2, "09:49", "a"), "博多9:07→筑前前原9:48"),
    ("芥屋線 時刻表（2025年10月1日改正）", U["keya_bus"], "前原駅北口→芥屋：平日・土日祝とも9:40→岐志10:01→芥屋購買店10:06→芥屋10:07、11:10→岐志11:31→芥屋11:37。芥屋→前原駅北口 平日12:05、土日祝11:50ほか。運賃は全区間200円"),
    ("西の浦線・糸島サンセットライン 時刻表（2026年4月4日改正）", U["nishinoura"], "芥屋購買店（大門公園入口）12:31（快速）→大口・櫻井神社西口12:47→二見ヶ浦・月と太陽糸島茶房前12:51（平日・土日祝とも）。大口・櫻井神社西口→二見ヶ浦 14:17→14:21、16:17→16:21（平日・土日祝とも）。二見ヶ浦→九大学研都市駅 平日の最終18:21→19:01、土日祝の最終19:36→20:12"),
    ("芥屋購買店→大口・櫻井神社西口の運賃", q("芥屋購買店", "大口・櫻井神社西口", D1, "12:25"), "12:31→12:47、570円（IC）"),
    ("大口・櫻井神社西口→二見ヶ浦の運賃", q("大口・櫻井神社西口", "二見ヶ浦・月と太陽糸島茶房前", D2, "14:10"), "14:17→14:21、240円"),
    ("櫻井神社→二見ヶ浦（歩きとバス）", q("櫻井神社", "二見ヶ浦・月と太陽糸島茶房前", D2, "15:00"), "神社から大口・櫻井神社西口まで歩いて10分、バス4分"),
    ("野北・二見ヶ浦線 時刻表（2026年4月4日改正）", U["nogita"], "前原駅北口14:35→大口・櫻井神社西口15:01→二見ヶ浦・月と太陽糸島茶房前15:05（平日・土日祝とも）。二見ヶ浦→前原駅北口 最終17:29→18:00。運賃は全区間200円"),
    ("白糸線 時刻表（2026年4月1日改正）", U["shiraito_bus"], "前原駅南口→白糸 平日10:30→10:58、土日祝9:55→10:23。白糸→前原駅南口 平日13:57→14:23、土日祝13:17→13:43。運賃は全区間200円"),
    ("ウエストコーストライナー 時刻表（2026年4月4日改正）", U["wcl"], "二見ヶ浦・月と太陽糸島茶房前→博多バスターミナル 平日 16:31・17:31（→天神四丁目18:24・博多BT18:35）、土日祝 16:31・17:36（→18:29・18:40）・18:36（→19:29・19:40）。今津運動公園前〜二見ヶ浦〜伊都営業所の間だけの乗車は不可。お盆・年末年始（12/30〜1/3）は土日祝ダイヤ"),
    ("ウエストコーストライナーの運賃", q("二見ヶ浦・月と太陽糸島茶房前", "博多", D1, "17:25"), "17:31→博多バスターミナル、1,400円（IC）"),
    ("九大学研都市→博多（夜）", q("九大学研都市", "博多", D1, "19:01"), "19:09→博多19:40、570円（平日）。土曜は20:23→20:54"),
    ("糸島半島 まるっと1dayフリーパス", U["freepass"], "my route アプリでだけ販売。高速バスなし券 大人1,000円（芥屋線・船越線・野北・二見ヶ浦線・糸島市コミュニティバス・九州大学線・西の浦線ほか）、高速バス付き券 大人2,000円（いと・しま号かウエストコーストライナーの往復つき）"),
    ("昭和バス 乗車券", U["showa_tickets"], "ICカードは nimoca の案内"),
    ("桜井二見ヶ浦（クロスロードふくおか）", U["futami"], "白い鳥居の沖約150mに夫婦岩。夕日の二見ヶ浦、6月の夏至の頃に夫婦岩の間に沈む夕日。日本の渚100選・日本の夕日100選"),
    ("櫻井神社（クロスロードふくおか）", U["sakurai"], "9:00〜17:00。1610年、黒田忠之が社殿を創建。拝殿と楼門は1997年に福岡県の重要文化財。4月下旬〜5月中旬の大潮の日祝祭日に夫婦岩の大しめ縄掛け"),
    ("芥屋の大門遊覧船（クロスロードふくおか）", U["keya_boat"], "例年3月中旬〜11月に運航、約30分、大人1,000円。平日は45分ごと（9:30〜12:30、13:30〜16:15）、土日祝は30分ごと（9:30〜12:30、13:30〜16:30）。芥屋バス停から歩いて約10分"),
    ("芥屋の大門公園（自然遊歩道）", U["keya_park"], "大祖神社の先、木のトンネルの遊歩道を10分ほどで展望所。大門の背面が見える"),
    ("MaaS 糸島モデルコース（クロスロードふくおか）", U["maas"], "大門茶屋いろり：11:00〜材料がなくなり次第終了、水曜定休（公式Instagram）"),
    ("糸島の牡蠣小屋 2026-2027（クロスロードふくおか）", U["kaki"], "糸島の牡蠣小屋は10月から4月頃まで。岐志漁港に12店舗、多くは10:00〜16:00か17:00、不定休"),
    ("白糸の滝 よくある質問", U["shiraito_faq"], "9:00〜17:00（7・8月は18時まで）。12〜3月は毎週水曜定休"),
    ("白糸の滝 四季の茶屋のメニュー", U["shiraito_menu"], "やまめの定食 梅2,400円・松3,400円、ざるそばセット1,800円〜、丸天うどん600円ほか"),
    ("白糸の滝 そうめん流し", U["shiraito_somen"], "4/29〜10/31、9:00〜17:00（7・8月は18時まで）、600円"),
    ("白糸の滝 コミュニティバス", U["shiraito_bus_page"], "白糸バス停から自然散策道を歩いて上る（約1.3km・約30分）"),
    ("白糸の滝（クロスロードふくおか）", U["shiraito_cr"], "落差24m。6月中旬〜7月上旬にあじさい"),
    ("日の入り（福岡）", U["sun_dec"], "12/1 17:10。3/15 18:26、6/15 19:30、9/15 18:26（各月のページ）"),
]]

SUN = row("hours", "日の入り（福岡）：12月1日17:10、1月15日17:33、3月1日18:15、4月15日18:49、6月15日19:30、9月1日18:45、10月15日17:46、11月15日17:16",
          "Sunset (Fukuoka): 1 Dec 17:10, 15 Jan 17:33, 1 Mar 18:15, 15 Apr 18:49, 15 Jun 19:30, 1 Sep 18:45, 15 Oct 17:46, 15 Nov 17:16")

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_BUS = notice(
    "バスは1時間に1本ほど", "Buses run about once an hour",
    "糸島の路線バスは本数が少なく、乗り遅れると1時間以上待つことがあります。このマップの時刻は昭和バスの公式時刻表（2025年10月〜2026年4月の改正）のものです。台風や大雨の日は、昭和バスの運行情報を見てから出てください。",
    "Itoshima’s buses are infrequent; miss one and you may wait an hour or more. Times here come from Showa Bus’s official timetables (revised October 2025–April 2026). On a stormy day, check Showa Bus’s service status before you go.",
    U["showa_status"])
N_KAKI = notice(
    "10〜4月は岐志の牡蠣小屋でお昼も", "October–April: lunch at the Kishi oyster huts",
    "糸島の牡蠣小屋は10月から4月ごろ。芥屋線の途中の岐志（きし）漁港に12軒が並びます（多くは10:00〜16:00か17:00、不定休）。9:40のバスを岐志で降りて（10:01）、炭火で焼く牡蠣で早めのお昼。岐志11:31のバスで芥屋へ（11:37）、大門公園を歩いてから12:31のバスへ。この時期は遊覧船が出ていません。",
    "Itoshima’s oyster huts open from October to about April. Twelve of them line Kishi fishing port, on the Keya bus line (most 10:00–16:00 or 17:00, irregular closing days). Get off the 9:40 bus at Kishi (10:01) for an early lunch of charcoal-grilled oysters, then take the 11:31 bus on to Keya (11:37), walk the park and catch the 12:31 bus. The cave boat does not run in this season.",
    U["kaki"], start="2026-11-20", to="2027-04-30")
N_BOAT_OFF = notice(
    "冬は遊覧船が出ません", "No cave boat in winter",
    "芥屋の大門の遊覧船は例年3月中旬〜11月の運航です。冬は大門公園の遊歩道と展望所、芥屋の浜を歩きます。",
    "The Keya no Oto boat usually runs from mid-March to November. In winter, walk the park trail to the lookout and along Keya beach instead.",
    U["keya_boat"], start="2026-12-01", to="2027-03-15")
N_SUNSET_WEEKDAY = notice(
    "この時期の平日は、夕日の前に最終バス", "On weekdays now, the last bus leaves before sunset",
    "3月中旬〜9月の平日は、二見ヶ浦の日の入り（18:20〜19:30ごろ）より前に最終のバス（西の浦線18:21）が出ます。夕日を見るなら土日祝に（西の浦線の最終19:36、6〜7月は日の入りとほぼ同じ時刻）。平日は17:31のウエストコーストライナーで帰ります。",
    "From mid-March to September, the last weekday bus (Nishinoura line, 18:21) leaves before sunset at Futamigaura (about 18:20–19:30). For the sunset, come on a weekend or holiday (last bus 19:36; in June and July that is about sunset time). On weekdays, take the 17:31 West Coast Liner.",
    U["nishinoura"], start="2027-03-08", to="2027-09-25")
N_SHIRAITO_WED = notice(
    "12〜3月の水曜は白糸の滝の施設が休み", "Wednesdays December–March: facilities at the falls closed",
    "白糸の滝ふれあいの里（食事処「四季の茶屋」）は12月〜3月の毎週水曜が定休日です。この日は前原でお昼を済ませてから行くか、芥屋のコースに。",
    "The Shiraito Falls visitor area, including the Shiki no Chaya restaurant, closes every Wednesday from December to March. On those days, have lunch in Maebaru first, or take the Keya course instead.",
    U["shiraito_faq"], start="2026-11-20", to="2027-03-31")
N_YEAREND = notice(
    "年末年始のバス", "Buses over New Year",
    "昭和バスは12月30日〜1月3日、土日祝のダイヤで走ります。お店の年末年始の休みは店ごとに違います。",
    "Showa buses run on the weekend/holiday timetable from 30 December to 3 January. Shops set their own New Year closing days.",
    U["wcl"], start="2026-12-15", to="2027-01-03")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    hakata=dict(
        name=T("博多駅・天神（スタート）", "Hakata Station / Tenjin (start)"), kind=T("駅・スタート", "Station / start"),
        blurb=T("地下鉄空港線がそのままJR筑肥線に乗り入れて、乗り換えなしで糸島の筑前前原（ちくぜんまえばる）へ。",
                "The Kuko subway line runs straight onto the JR Chikuhi line: no change of train to Chikuzen-Maebaru in Itoshima."),
        lat=33.58966, lng=130.42063,
        body=T("・地下鉄の博多駅・天神駅から、「筑前前原」「西唐津」行きなどに乗れば、乗り換えなしで筑前前原へ（約40分、640円）。交通系ICカード（Suica・SUGOCA など）で乗れます。\n"
               "・帰りは、二見ヶ浦から天神・中洲・博多バスターミナルへ直行するウエストコーストライナー（昭和バス）で。天神のホテルなら天神四丁目、博多駅なら終点で降ります。\n"
               "・夜は福岡の街で。中洲の屋台や晩ごはんは「福岡市内の1日」のマップに載せています。",
               "• From Hakata or Tenjin subway station, trains for Chikuzen-Maebaru or Nishi-Karatsu take you to Chikuzen-Maebaru with no change (about 40 minutes, ¥640). IC cards such as Suica and SUGOCA work.\n"
               "• Coming back, the West Coast Liner (Showa Bus) runs from Futamigaura straight to Tenjin, Nakasu and Hakata Bus Terminal. Get off at Tenjin 4-chome for Tenjin hotels, or ride to the end for Hakata Station.\n"
               "• Spend the evening in the city: the Nakasu yatai and dinner are on the “A day in Fukuoka” map."),
        gmaps=[gm("博多駅", "Hakata Station", 33.58966, 130.42063, "博多駅"),
               gm("博多バスターミナル（帰りの終点）", "Hakata Bus Terminal (end of the bus back)", 33.59045, 130.41939, "博多バスターミナル")],
        links=[link("info", "福岡市内の1日のマップ", "A day in Fukuoka (map)", "../fukuoka-city/"),
               link("info", "交通系ICカードの使える範囲（SUGOCA）", "Where IC cards work (JR Kyushu, Japanese)", U["sugoca"])],
        rows=[row("fee", "博多→筑前前原 640円（交通系ICカード可）", "Hakata → Chikuzen-Maebaru ¥640 (IC cards OK)")],
        tip=T("電車は乗換案内（2026年12月3日・5日）で確認しました。JR九州は春にダイヤ改正があります。", "Trains from a route planner for 3 and 5 December 2026. JR Kyushu revises its timetable in spring.")),

    maebaru=dict(
        name=T("筑前前原駅（ちくぜんまえばるえき）", "Chikuzen-Maebaru Station"), kind=T("バスの乗り継ぎ", "Bus connection"),
        blurb=T("糸島の中心の駅。北口から芥屋・二見ヶ浦方面、南口から白糸の滝へのバスが出ます。",
                "Itoshima’s main station. Buses to Keya and Futamigaura leave from the north exit; buses to Shiraito Falls from the south exit."),
        lat=33.55714, lng=130.19929,
        body=T("・芥屋（けや）線と野北・二見ヶ浦線は「前原駅北口」、白糸線は「前原駅南口」から。どれも運賃は全区間200円です。\n"
               "・昭和バスの公式サイトで案内している交通系ICカードは nimoca です。ほかのカード（Suica など）が使えるかは公式では確かめられませんでした（要確認）。小銭を用意しておくと安心です。\n"
               "・バスを何本も乗るなら、スマートフォンのアプリ「my route」で買う「糸島半島 まるっと1dayフリーパス」も（高速バスなし1,000円、ウエストコーストライナーの往復つき2,000円）。\n"
               "・糸島のバスは1時間に1本ほど。乗る便を先に決めておきます。",
               "• The Keya and Nogita–Futamigaura lines leave from Maebaru-eki Kitaguchi (north exit); the Shiraito line from Maebaru-eki Minamiguchi (south exit). Every fare on these lines is ¥200.\n"
               "• Showa Bus’s website mentions nimoca as its IC card. Whether other cards such as Suica work could not be confirmed (please check), so carry some coins.\n"
               "• If you will ride several buses, the Itoshima 1-day Free Pass, sold only in the “my route” smartphone app, may save money (¥1,000 without the highway bus, ¥2,000 with a West Coast Liner round trip).\n"
               "• Itoshima’s buses run about once an hour, so decide which bus you will take in advance."),
        gmaps=[gm("前原駅北口バス停", "Maebaru-eki Kitaguchi bus stop", 33.55770, 130.19930, "前原駅北口 バス停"),
               gm("前原駅南口バス停", "Maebaru-eki Minamiguchi bus stop", 33.55650, 130.19930, "前原駅南口 バス停")],
        links=[link("timetable", "昭和バス 時刻表（PDF）", "Showa Bus timetables (PDF, Japanese)", U["showa_tt"], U["showa_en"]),
               link("info", "糸島半島 まるっと1dayフリーパス", "Itoshima 1-day Free Pass (Japanese)", U["freepass"]),
               link("info", "昭和バスの運行情報", "Showa Bus service status (Japanese)", U["showa_status"])],
        rows=[row("fee", "芥屋線・野北・二見ヶ浦線・白糸線は全区間200円", "Keya, Nogita–Futamigaura and Shiraito lines: ¥200 any distance")],
        tip=T("時刻と運賃は昭和バスの公式時刻表（PDF）、フリーパスは福岡県の公式観光サイトで確認しました。写真は2025年3月の筑前前原駅。",
              "Times and fares from Showa Bus’s official timetables (PDF); the pass from the prefecture’s official tourism site. Photos: Chikuzen-Maebaru Station, March 2025.")),

    keya=dict(
        name=T("芥屋の大門（けやのおおと）", "Keya no Oto sea cave"), kind=T("海の洞窟・遊覧船", "Sea cave / boat"),
        caution=T("遊覧船は例年3月中旬〜11月。お昼の「いろり」は水曜休み", "Boat mid-Mar–Nov only. Irori (lunch) closed Wednesdays"),
        blurb=T("六角形の玄武岩の柱がそそり立つ岬と、その下の海の洞窟。遊覧船で洞窟の入口まで近づけます。",
                "A cape of towering hexagonal basalt columns with a sea cave at its foot. The boat takes you right to the cave mouth."),
        lat=33.59645, lng=130.10759,
        body=T("糸島半島の北西のはしの岬で、国の天然記念物です。玄武岩の柱が並ぶ崖の下に、海の洞窟が口を開けています。\n\n"
               "・遊覧船：洞窟の入口まで行って戻る約30分（大人1,000円）。例年3月中旬〜11月の運航で、出航は平日が45分ごと、土日祝は30分ごと（9:30〜12:30、13:30〜）。天気や波で変わります。芥屋のバス停から乗り場まで歩いて10分ほど。\n"
               "・大門公園の遊歩道：大祖（たいそ）神社の先から、木のトンネルのような道を10分ほど歩くと展望所。岬の裏側が見えます。\n"
               "・お昼：大門公園のそばの「大門茶屋いろり」で、海鮮重や地魚の漁師茶漬け（11:00〜材料がなくなるまで、水曜休み。福岡県の観光サイトの案内）。水曜は、10〜4月なら岐志の牡蠣小屋（お知らせを参照）、ほかの時期は二見ヶ浦のカフェで遅めのお昼に。\n\n"
               "二見ヶ浦方面へは、大門公園入口の「芥屋購買店」バス停から12:31の快速（九大学研都市駅行き）で。",
               "This cape at the north-west tip of the Itoshima peninsula is a national natural monument. Below cliffs of basalt columns, a sea cave opens onto the water.\n\n"
               "• Boat: about 30 minutes out to the cave mouth and back (¥1,000). It usually runs from mid-March to November, every 45 minutes on weekdays and every 30 minutes on weekends and holidays (9:30–12:30, from 13:30), depending on weather and waves. About 10 minutes’ walk from the Keya bus stop.\n"
               "• Park trail: past Taiso Shrine, a path like a tunnel of trees leads to a lookout in about 10 minutes, with a view of the back of the cape.\n"
               "• Lunch: Daimon Chaya Irori by the park serves seafood rice bowls and fishermen’s chazuke with local fish (11:00 until sold out, closed Wednesdays, per the prefecture’s tourism site). On Wednesdays, eat at the Kishi oyster huts from October to April (see the note), or have a late lunch at a Futamigaura cafe.\n\n"
               "For Futamigaura, take the 12:31 rapid bus (for Kyudai-Gakken-Toshi Station) from the Keya Kobaiten stop at the park entrance."),
        gmaps=[gm("芥屋の大門", "Keya no Oto", 33.59645, 130.10759, "芥屋の大門"),
               gm("大門茶屋いろり", "Daimon Chaya Irori", 33.59371, 130.10970, "大門茶屋いろり"),
               gm("芥屋購買店バス停（大門公園入口）", "Keya Kobaiten bus stop (park entrance)", 33.59330, 130.11080, "芥屋購買店 バス停")],
        links=[link("info", "芥屋の大門遊覧船（福岡県の観光サイト）", "Keya no Oto boat (Fukuoka tourism site)", U["keya_boat"], "https://www.crossroadfukuoka.jp/en/experience/12362"),
               link("info", "芥屋の大門公園の遊歩道", "Keya no Oto Park trail (Fukuoka tourism site)", U["keya_park"]),
               link("timetable", "西の浦線・糸島サンセットライン 時刻表（PDF）", "Nishinoura / Sunset Line timetable (PDF, Japanese)", U["nishinoura"])],
        rows=[row("fee", "遊覧船 大人1,000円（例年3月中旬〜11月）", "Boat ¥1,000 (usually mid-March to November)"),
              row("bus", "芥屋購買店12:31（快速）→大口・櫻井神社西口12:47→二見ヶ浦12:51（平日・土日祝とも）。芥屋→大口 570円", "Keya Kobaiten 12:31 (rapid) → Oguchi/Sakurai-jinja-nishiguchi 12:47 → Futamigaura 12:51 (every day). Keya → Oguchi ¥570")],
        tip=T("遊覧船・遊歩道・お昼の店は福岡県の公式観光サイト「クロスロードふくおか」、バスは昭和バスの公式時刻表で確認しました。",
              "Boat, trail and the lunch spot from Crossroad Fukuoka, the prefecture’s official tourism site; buses from Showa Bus’s timetables.")),

    shiraito=dict(
        name=T("白糸の滝（しらいとのたき）", "Shiraito Falls"), kind=T("滝・山", "Waterfall"),
        caution=T("12〜3月は水曜休み。バス停から歩いて上り30分", "Closed Wednesdays Dec–Mar. 30-minute uphill walk from the bus"),
        blurb=T("糸島の山の中腹、落差24mの滝。川沿いの遊歩道を上り、ヤマメの塩焼きでお昼。",
                "A 24-metre waterfall high on Itoshima’s mountain. Walk up the stream-side path and have grilled yamame trout for lunch."),
        lat=33.48008, lng=130.17549,
        body=T("羽金山（はがねやま）の中腹、標高の高いところにある滝で、岩肌を白い糸のように水が落ちます。\n\n"
               "・終点の「白糸」バス停から、渓流沿いの自然散策道を歩いて上ります（約1.3km・30分ほど）。足もとの悪いところもあるので、歩きやすい靴で。\n"
               "・滝のそばの「白糸の滝ふれあいの里」は9:00〜17:00（7・8月は18時まで）。12〜3月は毎週水曜が休みです。\n"
               "・お昼は食事処「四季の茶屋」で。ヤマメの塩焼き・唐揚げの定食（梅2,400円）、ざるそばセット（1,800円〜）、丸天うどん（600円）など。\n"
               "・4月29日〜10月31日は、そうめん流し（600円）とヤマメ釣り（3,000円）も。6月中旬〜7月上旬はあじさいの時期です。\n"
               "・冬は空気が澄んで、山の上から糸島の町と海まで見えます（写真3枚目）。",
               "The falls sit high on Mt. Hagane, the water dropping over the rock like white threads.\n\n"
               "• From the Shiraito bus stop at the end of the line, walk up the nature trail beside the stream (about 1.3 km, 30 minutes). Parts are rough underfoot, so wear good shoes.\n"
               "• The visitor area by the falls is open 9:00–17:00 (until 18:00 in July and August), closed Wednesdays from December to March.\n"
               "• For lunch, the Shiki no Chaya restaurant serves set meals of grilled and fried yamame trout (Ume ¥2,400), soba sets (from ¥1,800) and maruten udon (¥600).\n"
               "• From 29 April to 31 October there is nagashi-somen, noodles flowing down a bamboo chute (¥600), and trout fishing (¥3,000). Hydrangeas bloom from mid-June to early July.\n"
               "• In winter the air is clear and you can see down to the town and the sea (photo 3)."),
        gmaps=[gm("白糸の滝", "Shiraito Falls", 33.48008, 130.17549, "白糸の滝 糸島"),
               gm("白糸バス停", "Shiraito bus stop", 33.48650, 130.18300, "白糸 バス停 糸島市")],
        links=[link("official", "白糸の滝（公式）", "Shiraito Falls (official, Japanese)", U["shiraito"]),
               link("official", "四季の茶屋のメニュー", "Shiki no Chaya menu (Japanese)", U["shiraito_menu"]),
               link("timetable", "白糸線 時刻表（PDF）", "Shiraito line timetable (PDF, Japanese)", U["shiraito_bus"])],
        rows=[row("hours", "ふれあいの里 9:00〜17:00（7・8月は18:00まで）。12〜3月は水曜休み", "Visitor area 9:00–17:00 (until 18:00 Jul–Aug). Closed Wednesdays Dec–Mar"),
              row("bus", "白糸→前原駅南口 平日13:57→14:23、土日祝13:17→13:43（200円）", "Shiraito → Maebaru south exit: weekdays 13:57 → 14:23, weekends/holidays 13:17 → 13:43 (¥200)")],
        tip=T("時間・休み・メニューは白糸の滝の公式サイト、バスは昭和バスの公式時刻表で確認しました。",
              "Hours, closing days and menu from the falls’ official site; buses from Showa Bus’s timetables.")),

    sakurai=dict(
        name=T("櫻井神社（さくらいじんじゃ）", "Sakurai Shrine"), kind=T("神社", "Shrine"),
        blurb=T("二見ヶ浦の夫婦岩を社領にもつ神社。森の中に、檜皮葺（ひわだぶき）の楼門と拝殿が建ちます。",
                "The shrine that owns the Meoto-iwa rocks. Its gate and hall, roofed in cypress bark, stand in the woods."),
        lat=33.62819, lng=130.19198,
        body=T("二見ヶ浦の夫婦岩は、この神社の社領です。1610年ごろ、大雨で古墳の入口が開いたことをきっかけに、福岡藩2代藩主の黒田忠之が社殿を建てたと伝わります。拝殿と楼門は福岡県の重要文化財です（1997年指定）。\n\n"
               "バス停「大口・櫻井神社西口」から歩いて10分ほど。参拝は9:00〜17:00（福岡県の観光サイト）。\n\n"
               "4月下旬〜5月中旬の大潮の日（祝祭日）には、夫婦岩の大しめ縄を掛け替える祭りがあります。",
               "Futamigaura’s Meoto-iwa rocks belong to this shrine. According to its history, heavy rain around 1610 opened the entrance of an ancient burial mound, and the second lord of Fukuoka, Kuroda Tadayuki, then built the shrine. Its hall and gate are Fukuoka Prefecture Important Cultural Properties (1997).\n\n"
               "About ten minutes’ walk from the Oguchi/Sakurai-jinja-nishiguchi bus stop. Open 9:00–17:00 (prefecture tourism site).\n\n"
               "On a spring-tide holiday between late April and mid-May, the great rope between the Meoto-iwa rocks is replaced in a festival."),
        gmaps=[gm("櫻井神社", "Sakurai Shrine", 33.62819, 130.19198, "櫻井神社 糸島"),
               gm("大口・櫻井神社西口バス停", "Oguchi/Sakurai-jinja-nishiguchi bus stop", 33.63040, 130.18850, "大口・櫻井神社西口 バス停")],
        links=[link("official", "櫻井神社", "Sakurai Shrine (official, Japanese)", U["sakurai_official"]),
               link("info", "櫻井神社（福岡県の観光サイト）", "Sakurai Shrine (Fukuoka tourism site)", U["sakurai"], "https://www.crossroadfukuoka.jp/en/spot/14788")],
        rows=[row("hours", "9:00〜17:00", "9:00–17:00"),
              row("bus", "大口・櫻井神社西口→二見ヶ浦 14:17・16:17（4分、240円。平日・土日祝とも）", "Oguchi/Sakurai-jinja-nishiguchi → Futamigaura 14:17 and 16:17 (4 min, ¥240, every day)")],
        tip=T("由緒と時間は福岡県の公式観光サイト、バスは昭和バスの公式時刻表と乗換案内で確認しました。",
              "History and hours from the prefecture’s official tourism site; buses from Showa Bus’s timetables and a route planner.")),

    futami=dict(
        name=T("桜井二見ヶ浦（ふたみがうら）の夫婦岩と夕日", "Sakurai Futamigaura: the Meoto-iwa rocks at sunset"), kind=T("海・夕日", "Seaside / sunset"),
        blurb=T("白い鳥居の沖に、しめ縄で結ばれた夫婦岩。玄界灘に沈む夕日で知られる浜です。",
                "Off a white torii gate, two rocks joined by a sacred rope. The beach is known for its sunsets over the Genkai Sea."),
        lat=33.64016, lng=130.19669,
        body=T("浜辺の白い鳥居の沖、約150mのところに、大しめ縄で結ばれた2つの岩「夫婦岩（めおといわ）」が並びます。夏至のころは、夕日が2つの岩のあいだに沈みます（福岡県の観光サイト）。\n\n"
               "日が沈んだあとの、空が深い青に染まる時間もきれいです。浜沿いの道にはカフェが並んでいるので、寒い日は暖かいところで日の入りを待てます。\n\n"
               "帰りは、鳥居の前の「二見ヶ浦・月と太陽糸島茶房前」バス停から。\n"
               "・ウエストコーストライナー（天神・博多へ直行、1,400円）：平日16:31・17:31、土日祝16:31・17:36・18:36。17:31発は天神四丁目18:24、博多バスターミナル18:35着。\n"
               "・西の浦線（九大学研都市駅へ、そこからJRで博多へ）：平日の最終18:21、土日祝の最終19:36。\n"
               "冬は17時台の日の入りに合わせやすく、3月中旬〜9月の平日は日の入りが最終のバスより遅くなります。",
               "About 150 m off the white torii gate on the beach stand two rocks joined by a great sacred rope, the Meoto-iwa (“married couple”) rocks. Around the summer solstice, the sun sets right between them (prefecture tourism site).\n\n"
               "The deep blue after sunset is lovely too. Cafes line the road along the beach, so on a cold day you can wait for sunset somewhere warm.\n\n"
               "Go back from the Futamigaura Tsuki to Taiyo Itoshima Saboumae bus stop in front of the torii.\n"
               "• West Coast Liner (direct to Tenjin and Hakata, ¥1,400): weekdays 16:31 and 17:31; weekends and holidays 16:31, 17:36 and 18:36. The 17:31 reaches Tenjin 4-chome at 18:24 and Hakata Bus Terminal at 18:35.\n"
               "• Nishinoura line (to Kyudai-Gakken-Toshi Station, then JR to Hakata): last bus 18:21 on weekdays, 19:36 on weekends and holidays.\n"
               "Sunset is easy to catch in winter, when the sun goes down after 17:00; from mid-March to September, weekday sunsets come after the last bus."),
        gmaps=[gm("桜井二見ヶ浦", "Sakurai Futamigaura", 33.64016, 130.19669, "桜井二見ヶ浦 夫婦岩"),
               gm("二見ヶ浦・月と太陽糸島茶房前バス停", "Futamigaura bus stop", 33.63990, 130.19760, "二見ヶ浦・月と太陽糸島茶房前 バス停")],
        links=[link("timetable", "ウエストコーストライナー 時刻表（PDF）", "West Coast Liner timetable (PDF, Japanese)", U["wcl"]),
               link("timetable", "西の浦線 時刻表（PDF）", "Nishinoura line timetable (PDF, Japanese)", U["nishinoura"]),
               link("info", "桜井二見ヶ浦（福岡県の観光サイト）", "Sakurai Futamigaura (Fukuoka tourism site)", U["futami"], "https://www.crossroadfukuoka.jp/en/spot/12456")],
        rows=[row("bus", "ウエストコーストライナー（博多・天神行き）平日17:31、土日祝17:36・18:36。1,400円", "West Coast Liner to Tenjin/Hakata: weekdays 17:31; weekends/holidays 17:36, 18:36. ¥1,400"),
              row("bus", "西の浦線（九大学研都市駅行き）最終 平日18:21、土日祝19:36。九大学研都市から博多へJR 570円", "Nishinoura line to Kyudai-Gakken-Toshi: last bus 18:21 weekdays, 19:36 weekends/holidays; then JR to Hakata ¥570"),
              SUN],
        tip=T("夫婦岩と夕日は福岡県の公式観光サイト、バスは昭和バスの公式時刻表（2026年4月4日改正）と乗換案内、日の入りは国立天文台（福岡）で確認しました。",
              "Rocks and sunsets from the prefecture’s tourism site; buses from Showa Bus’s timetables (revised 4 April 2026) and a route planner; sunsets from the National Astronomical Observatory (Fukuoka).")),
)

# ---------------------------------------------------------------------------
# コースごとの時間割
# ---------------------------------------------------------------------------
LATE = dict(
    file="itoshima.json", course="late",
    order=["hakata", "maebaru", "keya", "sakurai", "futami"],
    spots=dict(
        hakata=dict(
            pre=T("岬の下の海の洞窟、森の中の神社、そして白い鳥居と夫婦岩の浜で夕日。糸島の海側を、電車と路線バスでつないで回る1日です。\n\n"
                  "平日は博多8:47（天神8:54）、土曜は博多8:44の地下鉄に乗り、そのまま筑前前原へ（9:30・9:26着）。",
                  "A sea cave beneath a cape, a shrine in the woods, then sunset at the beach with the white torii and the Meoto-iwa rocks: a day on Itoshima’s coast by train and local bus.\n\n"
                  "On weekdays take the 8:47 subway from Hakata (Tenjin 8:54); on Saturdays the 8:44. It runs straight through to Chikuzen-Maebaru (9:30 / 9:26)."),
            notices=[N_BUS, N_YEAREND],
            time=(DEP, "8:47（土曜は8:44、天神は7分ほどあと）", "8:47 (Saturdays 8:44; about 7 minutes later from Tenjin)")),
        maebaru=dict(
            pre=T("北口から9:40の芥屋線（芥屋行き）へ。終点の芥屋に10:07着（平日・土日祝とも）。", "Take the 9:40 Keya line bus from the north exit to Keya, arriving 10:07 (every day)."),
            notices=[N_KAKI],
            time=(DEP, "9:40（芥屋線）", "9:40 (Keya line)")),
        keya=dict(
            pre=T("遊歩道で展望所へ歩き、11:00ごろの遊覧船に乗って、いろりでお昼。12:25までに大門公園入口の「芥屋購買店」バス停へ。",
                  "Walk the trail to the lookout, take a boat around 11:00, then lunch at Irori. Be at the Keya Kobaiten stop at the park entrance by 12:25."),
            notices=[N_BOAT_OFF, N_KAKI],
            time=(VIS, "10:10〜12:31（お昼を含む）", "10:10–12:31 (including lunch)")),
        sakurai=dict(
            pre=T("12:31のバスを「大口・櫻井神社西口」で降りて（12:47）、歩いて10分。帰りは同じバス停から14:17のバスで二見ヶ浦へ（14:21着）。歩いても35分ほどです。",
                  "Get off the 12:31 bus at Oguchi/Sakurai-jinja-nishiguchi (12:47) and walk ten minutes. Back from the same stop on the 14:17 bus to Futamigaura (14:21), or walk it in about 35 minutes."),
            time=(VIS, "12:57〜14:05", "12:57–14:05")),
        futami=dict(
            pre=T("14:21に二見ヶ浦へ。鳥居と夫婦岩を見て、浜を歩き、カフェで休みながら日の入りを待ちます（12月は17:10ごろ）。",
                  "Reach Futamigaura at 14:21. See the torii and the rocks, walk the beach and rest in a cafe while you wait for sunset (about 17:10 in December)."),
            notices=[N_SUNSET_WEEKDAY],
            time=(VIS, "14:21〜17:31（平日17:31・土日祝17:36のバスで天神・博多へ）", "14:21–17:31 (the 17:31 bus on weekdays, 17:36 on weekends, to Tenjin and Hakata)")),
    ),
)

EARLY = dict(
    file="itoshima-shiraito.json", course="early",
    order=["hakata", "maebaru", "shiraito", "sakurai", "futami"],
    spots=dict(
        hakata=dict(
            pre=T("午前は山の中の白糸の滝でヤマメのお昼、午後は森の中の神社と、白い鳥居と夫婦岩の浜で夕日。糸島の山と海を、電車と路線バスでつなぐ1日です。\n\n"
                  "平日は博多9:41の地下鉄で筑前前原10:23着、土曜は博多9:07で9:48着。",
                  "Morning at Shiraito Falls in the hills with trout for lunch; afternoon at a shrine in the woods and sunset at the beach with the white torii and the Meoto-iwa rocks. Itoshima’s mountains and sea by train and local bus.\n\n"
                  "On weekdays take the 9:41 subway from Hakata to Chikuzen-Maebaru (10:23); on Saturdays the 9:07 (9:48)."),
            notices=[N_BUS, N_SHIRAITO_WED, N_YEAREND],
            time=(DEP, "9:41（土曜は9:07）", "9:41 (Saturdays 9:07)")),
        maebaru=dict(
            pre=T("南口から白糸線（白糸行き）へ。平日10:30→10:58、土日祝9:55→10:23。",
                  "Take the Shiraito line from the south exit: weekdays 10:30 → 10:58, weekends and holidays 9:55 → 10:23."),
            time=(DEP, "10:30（土日祝は9:55、白糸線）", "10:30 (weekends/holidays 9:55, Shiraito line)")),
        shiraito=dict(
            pre=T("バス停から30分ほど歩いて上り、滝を見てから四季の茶屋でお昼。帰りのバスは平日13:57、土日祝13:17。歩いて下る時間（25分ほど）を見て、早めに出ます。",
                  "Walk up from the bus stop (about 30 minutes), see the falls, then lunch at Shiki no Chaya. Buses back leave at 13:57 on weekdays and 13:17 on weekends and holidays; allow about 25 minutes to walk down."),
            notices=[N_SHIRAITO_WED],
            time=(VIS, "11:30〜13:25（土日祝は10:55〜12:45）", "11:30–13:25 (weekends/holidays 10:55–12:45)")),
        sakurai=dict(
            pre=T("前原駅南口から駅を通って北口へ。14:35の野北・二見ヶ浦線に乗り、「大口・櫻井神社西口」で降りて（15:01）、歩いて10分。土日祝は北口のバスまで50分ほどあるので、駅の近くで休憩を。帰りは16:17のバスで二見ヶ浦へ（16:21着）。",
                  "From the south exit, walk through the station to the north exit and take the 14:35 Nogita–Futamigaura bus to Oguchi/Sakurai-jinja-nishiguchi (15:01), then walk ten minutes. On weekends you have about 50 minutes before that bus, so rest near the station. Back on the 16:17 bus to Futamigaura (16:21)."),
            time=(VIS, "15:10〜16:05", "15:10–16:05")),
        futami=dict(
            pre=T("16:21に二見ヶ浦へ。鳥居と夫婦岩の浜で日の入りを待ちます（12月は17:10ごろ）。",
                  "Reach Futamigaura at 16:21 and wait on the beach by the torii and the rocks for sunset (about 17:10 in December)."),
            notices=[N_SUNSET_WEEKDAY],
            time=(VIS, "16:21〜17:31（平日17:31・土日祝17:36のバスで天神・博多へ）", "16:21–17:31 (the 17:31 bus on weekdays, 17:36 on weekends, to Tenjin and Hakata)")),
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
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    fixed = ("hakata", "maebaru", "futami")
    if C is LATE:
        sections = [{"first": 1, "last": N["maebaru"], "area": T("博多・前原", "Hakata to Maebaru"), "title": T("電車で筑前前原へ、バスで半島の先へ", "Train to Chikuzen-Maebaru, bus to the tip of the peninsula")},
                    {"first": N["keya"], "last": N["keya"], "area": T("芥屋", "Keya"), "title": T("玄武岩の岬と海の洞窟", "Basalt cape and sea cave")},
                    {"first": N["sakurai"], "last": N["futami"], "area": T("桜井・二見ヶ浦", "Sakurai and Futamigaura"), "title": T("森の神社と、夫婦岩の夕日", "A shrine in the woods and sunset at the rocks")}]
        hints = [
            h("futami", {"none": [N["sakurai"]]},
              "櫻井神社に寄らない日は、12:31のバスでそのまま二見ヶ浦へ（12:51着）。浜沿いのカフェで遅めのお昼にもできます。",
              "Skipping the shrine? Stay on the 12:31 bus to Futamigaura (12:51); the beach cafes are fine for a late lunch."),
            h("sakurai", {"none": [N["keya"]]},
              "芥屋に行かない日は、北口11:35（平日・土日祝とも）の野北・二見ヶ浦線で「大口・櫻井神社西口」へ（12:01着）。",
              "Not going to Keya? Take the 11:35 Nogita–Futamigaura bus from the north exit to Oguchi/Sakurai-jinja-nishiguchi (12:01), every day."),
        ]
        note = "「芥屋の大門と二見ヶ浦」。博多8:47（土曜8:44）→筑前前原→芥屋線9:40→芥屋10:07（遊歩道・遊覧船・お昼）→芥屋購買店12:31→大口・櫻井神社西口12:47→櫻井神社→14:17のバス→二見ヶ浦14:21→夕日→ウエストコーストライナー17:31（土日祝17:36）で天神・博多へ。"
    else:
        sections = [{"first": 1, "last": N["maebaru"], "area": T("博多・前原", "Hakata to Maebaru"), "title": T("電車で筑前前原へ、バスで山へ", "Train to Chikuzen-Maebaru, bus into the hills")},
                    {"first": N["shiraito"], "last": N["shiraito"], "area": T("白糸", "Shiraito"), "title": T("山の滝と、ヤマメのお昼", "A mountain waterfall and trout for lunch")},
                    {"first": N["sakurai"], "last": N["futami"], "area": T("桜井・二見ヶ浦", "Sakurai and Futamigaura"), "title": T("森の神社と、夫婦岩の夕日", "A shrine in the woods and sunset at the rocks")}]
        hints = [
            h("futami", {"none": [N["sakurai"]]},
              "櫻井神社に寄らない日は、14:35のバスでそのまま二見ヶ浦へ（15:05着）。",
              "Skipping the shrine? Stay on the 14:35 bus to Futamigaura (15:05)."),
        ]
        note = "「白糸の滝と二見ヶ浦」。博多9:41（土曜9:07）→筑前前原→白糸線10:30（土日祝9:55）→白糸の滝（お昼）→白糸13:57（土日祝13:17）→前原駅北口14:35→大口・櫻井神社西口15:01→櫻井神社→16:17のバス→二見ヶ浦16:21→夕日→ウエストコーストライナー17:31（土日祝17:36）。"
    picks = [N[k] for k in C["order"] if k not in fixed]
    auto = {str(N[k]): {"always": True} for k in fixed}
    data = {
        "id": "itoshima", "course": C["course"],
        "_note": "糸島の1日（itoshima/ のページ専用。形は eizan-line.json と同じ）。車なし（電車と昭和バス）。" + note
                 + "写真は images/itoshima/（<id>-<n>.jpg はオーナーの写真、<id>-w<n>.jpg は Wikimedia Commons。一覧は scripts/itoshima_web_photos.json）。"
                 + "info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。このファイルは scripts/build_itoshima_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 2, "last": len(C["order"])},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。博多・筑前前原・二見ヶ浦は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": picks, "auto": auto, "hints": hints},
        "photoBase": "../images/itoshima/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "picks", picks)
