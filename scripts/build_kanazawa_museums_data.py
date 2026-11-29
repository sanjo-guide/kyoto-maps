#!/usr/bin/env python3
"""金沢 本多の森と美術館（雨の日にも）（金沢駅のまわりのホテルから）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_kanazawa_museums_data.py   （そのあと python3 scripts/sync_kanazawa_museums.py）
- data/routes/kanazawa-museums.json … 9:30ごろ金沢駅 → 石浦神社 → 本多の森の散歩道 → 国立工芸館 → 石川県立美術館（カフェ）→ 石川県立歴史博物館 →
  成巽閣 → バスで石川県立図書館（夕方まで）
- 2026-11-29 オーナーの希望（金沢市内を京都のように何枚ものマップに）で作った。建物の中で過ごす時間が長いので、雨や雪の日にも向く
- 休みに注意：月曜は国立工芸館と県立図書館、水曜は成巽閣が休み。展示替えの休館もある（日付つきのお知らせにしてある）
- 写真：オーナーの写真（石浦神社・本多の森・国立工芸館・美術館と歴史博物館の外観 2025-11-11・2026-03-02・2026-03-04、図書館 2025〜2026）と、
  成巽閣・歴史博物館・美術館の一部は Wikimedia Commons（<id>-w<n>.jpg、一覧は scripts/kanazawa_museums_web_photos.json）。金沢駅と図書館は kanazawa-city と同じ写真
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/kanazawa-museums"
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


def q(f, t, day, hm):
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": 1,
         "ticket": "ic", "expkind": 1, "shin": 1, "ex": 1, "hb": 1, "al": 1, "lb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/kanazawa_museums_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
BJ, RK = W("bijutsukan"), W("rekihaku")
PHOTOS = dict(
    kanazawa=own("kanazawa", 3), ishiura=own("ishiura", 5), honda=own("honda", 7), kogeikan=own("kogeikan", 4),
    bijutsukan=[BJ[0], "bijutsukan-1.jpg", BJ[1]], rekihaku=[RK[0], RK[1], "rekihaku-1.jpg", RK[2]],
    seisonkaku=W("seisonkaku"), library=own("library", 9),
)

D1, D2 = "2026-12-03", "2026-12-05"
U = dict(
    kogei="https://www.momat.go.jp/craft-museum", kogei_t="https://www.momat.go.jp/craft-museum/tickets", vk_kogei="https://visitkanazawa.jp/en/attractions/detail_50488.html",
    ishibi="https://www.ishibi.pref.ishikawa.jp/", ishibi_h="https://www.ishibi.pref.ishikawa.jp/guide/hours/", ishibi_c="https://www.ishibi.pref.ishikawa.jp/guide/cafe/",
    rekihaku="https://ishikawa-rekihaku.jp/info/index.html", rk_mlit="https://www.mlit.go.jp/tagengo-db/R4-00057.html",
    seison="http://www.seisonkaku.com/", seison_en="http://www.seisonkaku.com/en/index.html", vk_seison="https://visitkanazawa.jp/en/attractions/detail_10160.html",
    library="https://www.library.pref.ishikawa.lg.jp/", daisetz="https://www.kanazawa-museum.jp/daisetz/access.html",
    loop="https://www.hokutetsu.co.jp/tourism-bus/castle-town/", touch="https://www.hokutetsu.co.jp/touch/",
    city="../kanazawa-city/", west="../kanazawa-west/",
)
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("金沢駅→広坂・21世紀美術館", q("金沢", "広坂・21世紀美術館/北陸鉄道バス", D1, "09:20"), "9:20ごろの便で9:39着、220円（本数が多い）"),
    ("城下まち金沢周遊バス（北陸鉄道）", U["loop"], "右回り 金沢駅東口7番 15分ごと、広坂・21世紀美術館まで21分、220円"),
    ("国立工芸館（公式）", U["kogei"], "9:30〜17:30（入館17:00まで）。休館日 月曜（祝休日は開館し翌平日休館）、展示替期間、年末年始。デザイン・クロニクル展 2026/10/9〜2027/1/11、次は「金継ぎ」展 2027/2/26〜6/6"),
    ("国立工芸館 観覧料（公式）", U["kogei_t"], "デザイン・クロニクル展 一般1,200円。文化の日（11/3）は無料"),
    ("国立工芸館（VISIT KANAZAWA）", U["vk_kogei"], "工芸の国立美術館。明治の旧陸軍の建物2棟を復元。2020年に東京から移転"),
    ("石川県立美術館 開館時間・休館日・観覧料（公式）", U["ishibi_h"], "9:30〜18:00（展示室への入室17:30まで）。会期中無休、展示替え期間と年末年始は展示室閉室：2026/12/8〜12/11、12/29〜2027/1/3、1/25〜2/10、3/25〜3/29。コレクション展 一般370円、毎月第1月曜は無料"),
    ("石川県立美術館 カフェ（公式）", U["ishibi_c"], "ル ミュゼ ドゥ アッシュ KANAZAWA 10:00〜18:00（17:00 L.O.）。カフェだけなら観覧料不要"),
    ("石川県立歴史博物館 開館時間・料金（公式）", U["rekihaku"], "9:00〜17:00（入館16:30まで）。休館：令和8年度は11/9・10、12/28〜1/3、3/23・24など。一般300円、高校生以下無料。展示室の撮影は原則禁止"),
    ("旧金沢陸軍兵器庫（観光庁 多言語解説文）", U["rk_mlit"], "石川県立歴史博物館の赤レンガの建物は旧陸軍の兵器庫（1909・1913・1914年）、国の重要文化財"),
    ("成巽閣（公式）", U["seison"], "9:00〜17:00（入館16:30まで）、水曜休み（祝日なら翌日）、12/29〜1/2休み。企画展700円、特別展1,000円。特別展「侯爵前田家展」2026/10/1〜12/14"),
    ("成巽閣（VISIT KANAZAWA）", U["vk_seison"], "1863年、前田家13代が母のために兼六園の中に建てた。2027年2月4日から一般700円→1,000円に改定。出羽町のバス停から2分"),
    ("石川県立図書館（公式）", U["library"], "火〜金9:00〜19:00、土日祝9:00〜18:00、月曜休み。2026/12/21〜2027/1/25 休館"),
    ("出羽町→石川県立図書館 平日", q("出羽町/北陸鉄道バス", "県立図書館/北陸鉄道バス", D1, "15:15"), "15:26→15:43、16:52→17:12、17:12→17:32、250円"),
    ("出羽町→石川県立図書館 土曜", q("出羽町/北陸鉄道バス", "県立図書館/北陸鉄道バス", D2, "15:15"), "15:18→15:32、15:53→16:07、16:08→16:22、250円"),
    ("石川県立図書館→金沢駅 夕方 平日", q("県立図書館/北陸鉄道バス", "金沢", D1, "17:30"), "17:45→18:25、18:42→19:20（このあとはなし）"),
]]

BUS = link("info", "北鉄バスのタッチ決済", "Contactless payment on Hokutetsu buses", U["touch"])
N_KOGEI_GAP = notice(
    "1月12日〜2月25日は展覧会のない期間", "No exhibition 12 Jan–25 Feb",
    "国立工芸館の展覧会は、今の「デザイン・クロニクル展」が2027年1月11日まで、次の「金継ぎ」展が2月26日から（公式サイト）。その間に開いているかは公式サイトで確かめてください。",
    "The National Crafts Museum’s current exhibition runs until 11 January 2027 and the next (Kintsugi) opens on 26 February (official site). Check the website for anything in between.",
    U["kogei"], start="2026-12-20", to="2027-02-25")
N_ISHIBI = notice(
    "美術館の展示室が閉まる日", "Days the art museum’s galleries close",
    "展示替えと年末年始で、2026年12月8〜11日、12月29日〜1月3日、2027年1月25日〜2月10日、3月25〜29日は展示室が閉まります（公式サイト）。カフェは開いていることがあります。",
    "The galleries close for changeovers and New Year on 8–11 Dec 2026, 29 Dec–3 Jan, 25 Jan–10 Feb and 25–29 Mar 2027 (official site). The café may still be open.",
    U["ishibi_h"], start="2026-11-29", to="2027-03-29")
N_LIB = notice(
    "図書館は2026年12月21日〜2027年1月25日 休館", "Library closed 21 Dec 2026–25 Jan 2027",
    "この期間は、成巽閣のあとは兼六園（随身坂口がすぐそば）を歩くか、金沢駅へ戻ります。",
    "During this period, walk Kenrokuen after Seisonkaku (the Zuijinzaka gate is right there) or head back to the station.",
    U["library"], start="2026-11-29", to="2027-01-25")

S = dict(
    kanazawa=dict(
        name=T("金沢駅（出発）", "Kanazawa Station (start)"), kind=T("駅・バス乗り場", "Station and bus terminal"),
        blurb=T("東口からバスで20分ほど。美術館が集まる兼六園の南の「本多の森」へ。", "About 20 minutes by bus from the East Exit to the Honda-no-mori museum quarter south of Kenrokuen."),
        lat=36.57779, lng=136.6491,
        body=T("・東口7番のりばの周遊バス右回り（15分ごと）か、路線バスで「広坂・21世紀美術館」へ。20分ほど、220円。\n"
               "・Suicaなどが使えるのは周遊バスだけ。路線バスは現金かクレジットカードのタッチ決済（北陸鉄道）。\n"
               "・休みに注意：月曜は国立工芸館と県立図書館、水曜は成巽閣が休み。火・木・金・土・日が回りやすい日です。",
               "• Take the right-loop Loop Bus from East Exit stop 7 (every 15 minutes) or a route bus to Hirosaka / 21st Century Museum: about 20 minutes, ¥220.\n"
               "• Suica works only on the Loop Bus; route buses take cash or a contactless credit card (Hokutetsu).\n"
               "• Closing days: the National Crafts Museum and the library close on Mondays, Seisonkaku on Wednesdays. Tuesday, Thursday, Friday and weekends work best."),
        gmaps=[gm("金沢駅 東口バスターミナル", "Kanazawa Station East Exit bus terminal", 36.57779, 136.6491, "金沢駅東口 バスターミナル")],
        links=[link("timetable", "城下まち金沢周遊バス", "Kanazawa Loop Bus", U["loop"]), BUS,
               link("info", "金沢 ひがし茶屋街と兼六園のマップ", "Kanazawa: teahouses & Kenrokuen map", U["city"]),
               link("info", "金沢 長町と美術館のマップ", "Kanazawa: Nagamachi & museums map", U["west"])],
        rows=[row("bus", "金沢駅→広坂・21世紀美術館 220円", "Station → Hirosaka ¥220")],
        tip=T("バスは乗換案内（2026年12月3日）と北陸鉄道の公式サイトで確かめました。", "Buses from a route planner (3 Dec 2026) and Hokutetsu.")),

    ishiura=dict(
        name=T("石浦神社（いしうらじんじゃ）", "Ishiura Shrine"), kind=T("神社（無料）", "Shrine (free)"),
        blurb=T("21世紀美術館のとなり。朱色の鳥居が、坂の上へと続いています。", "Right next to the 21st Century Museum: rows of vermilion torii climb the slope."),
        lat=36.56130, lng=136.65980,
        body=T("・朱塗りの門と社殿、その横から朱色の鳥居が坂の上へ続きます。\n"
               "・バス停「広坂・21世紀美術館」から歩いてすぐ。鳥居の坂を上ると、本多の森の美術館の方へ抜けられます。",
               "• A vermilion gate and hall, with a row of red torii climbing the slope beside them.\n"
               "• A short walk from the Hirosaka / 21st Century Museum bus stop. At the top of the torii path you come out towards the museums of Honda-no-mori."),
        gmaps=[gm("石浦神社", "Ishiura Shrine", 36.56130, 136.65980, "石浦神社 金沢")],
        links=[BUS], rows=[row("fee", "境内は自由に参拝できます", "Free to visit")],
        tip=T("場所と道順は地図とオーナーの写真の位置で確かめました。", "Location from the map.")),

    honda=dict(
        name=T("本多の森の散歩道（緑の小径）", "Honda-no-mori woodland paths (Green Path)"), kind=T("森の散歩道（無料）", "Woodland walk (free)"),
        blurb=T("美術館のあいだを抜ける森の小道。芝生の広場、竹林、冬は雪吊り。", "Woodland paths between the museums: a lawn, bamboo, and snow ropes on the trees in winter."),
        lat=36.55830, lng=136.66100,
        body=T("近くの緑の小径を散歩するのも気持ちがいいです。\n\n"
               "・鈴木大拙館の横から本多の森公園の芝生の広場へ、森の中の小道が続きます（無料）。美術館の合間に、雨が上がったら歩くのにちょうどいい道です。\n"
               "・鈴木大拙館（9:30〜17:00、月曜休み、310円）は道の途中。中は「金沢 長町と美術館」のマップで紹介しています。",
               "A walk along the nearby Green Path is also very pleasant.\n\n"
               "• Paths run through the woods from beside the D.T. Suzuki Museum to the lawn of Honda-no-mori Park (free). Good for a stroll between museums when the rain stops.\n"
               "• The D.T. Suzuki Museum (9:30–17:00, closed Mondays, ¥310) is on the way; it’s covered in the Kanazawa: Nagamachi & museums map."),
        gmaps=[gm("本多の森公園", "Honda-no-mori Park", 36.55830, 136.66100, "本多の森公園 金沢")],
        links=[link("info", "鈴木大拙館", "D.T. Suzuki Museum (Japanese)", U["daisetz"])],
        rows=[row("fee", "無料", "Free")],
        tip=T("鈴木大拙館の時間は鈴木大拙館の公式サイトで確かめました。", "D.T. Suzuki Museum hours from its website.")),

    kogeikan=dict(
        name=T("国立工芸館（こくりつこうげいかん）", "National Crafts Museum"), kind=T("工芸の美術館", "Crafts museum"),
        caution=T("月曜休み（祝日なら翌平日）", "Closed Mondays (next weekday if a holiday)"),
        blurb=T("明治の陸軍の建物2棟を、外観そのままに復元した工芸の国立美術館。", "Japan’s national crafts museum, in two Meiji-era army buildings restored to their original looks."),
        lat=36.55907, lng=136.66181,
        body=T("・9:30〜17:30（入館は17:00まで）。月曜休み（祝休日は開いて翌平日休み）、展示替えの期間と年末年始も休み（公式サイト）。\n"
               "・「デザイン・クロニクル展」は2027年1月11日まで、一般1,200円。次は「金継ぎ」展（2027年2月26日〜6月6日）。\n"
               "・工芸を専門にした国立の美術館で、2020年に東京から金沢へ移りました（VISIT KANAZAWA）。",
               "• 9:30–17:30 (last entry 17:00). Closed Mondays (open on holidays, closed the next weekday), between exhibitions and over New Year (official site).\n"
               "• Current exhibition until 11 January 2027: ¥1,200. Next: Kintsugi (26 Feb–6 Jun 2027).\n"
               "• Japan’s national museum dedicated to crafts, moved from Tokyo to Kanazawa in 2020 (VISIT KANAZAWA)."),
        gmaps=[gm("国立工芸館", "National Crafts Museum", 36.55907, 136.66181, "国立工芸館")],
        links=[link("official", "国立工芸館", "National Crafts Museum (official)", U["kogei"]),
               link("info", "国立工芸館（VISIT KANAZAWA）", "National Crafts Museum (VISIT KANAZAWA)", U["vk_kogei"])],
        rows=[row("hours", "9:30〜17:30（入館17:00まで）", "9:30–17:30 (last entry 17:00)"),
              row("fee", "デザイン・クロニクル展 一般1,200円", "Current exhibition ¥1,200", until="2027-01-11"),
              row("closed", "月曜、展示替えの期間、年末年始", "Mondays; between exhibitions; New Year")],
        notices=[N_KOGEI_GAP],
        tip=T("時間・休み・料金・展覧会の日程は国立工芸館の公式サイトで確かめました。", "Hours, closures, fees and exhibition dates from the museum’s website.")),

    bijutsukan=dict(
        name=T("石川県立美術館とカフェ", "Ishikawa Prefectural Museum of Art and café"), kind=T("美術館（コレクション展370円）", "Art museum (collection ¥370)"),
        blurb=T("石川の美術と工芸を集めた県の美術館。館内のカフェは、石川出身のパティシエ辻口博啓さんのプロデュースです。",
                "The prefecture’s museum of art and crafts. The café inside is produced by Ishikawa-born pastry chef Tsujiguchi Hironobu."),
        lat=36.56015, lng=136.66109,
        body=T("・9:30〜18:00（展示室への入室は17:30まで）。会期中は無休、展示替えと年末年始は展示室が閉まります。コレクション展は一般370円、毎月第1月曜は無料（公式サイト）。\n"
               "・カフェ「ル ミュゼ ドゥ アッシュ KANAZAWA」は10:00〜18:00（ラストオーダー17:00）。カフェだけなら観覧料はいりません。\n"
               "・1・3枚目の写真は Wikimedia Commons。",
               "• 9:30–18:00 (galleries until 17:30). Open daily during exhibitions; galleries close for changeovers and New Year. Collection exhibition ¥370; free on the first Monday of each month (official site).\n"
               "• The café, Le Musée de H KANAZAWA, is open 10:00–18:00 (last order 17:00); no museum ticket needed for the café.\n"
               "• Photos 1 and 3 are from Wikimedia Commons."),
        gmaps=[gm("石川県立美術館", "Ishikawa Prefectural Museum of Art", 36.56015, 136.66109, "石川県立美術館")],
        links=[link("official", "石川県立美術館 開館時間・休館日・観覧料", "Museum of Art hours and fees (Japanese)", U["ishibi_h"]),
               link("official", "カフェ（石川県立美術館）", "Café (Japanese)", U["ishibi_c"])],
        rows=[row("hours", "9:30〜18:00（入室17:30まで）。カフェ10:00〜18:00", "9:30–18:00 (galleries until 17:30). Café 10:00–18:00"),
              row("fee", "コレクション展 一般370円", "Collection exhibition ¥370")],
        notices=[N_ISHIBI],
        tip=T("時間・料金・閉室の日・カフェは石川県立美術館の公式サイトで確かめました。", "Hours, fees, closures and café from the museum’s website.")),

    rekihaku=dict(
        name=T("石川県立歴史博物館（赤レンガミュージアム）", "Ishikawa Prefectural Museum of History (red-brick buildings)"), kind=T("博物館（300円）", "Museum (¥300)"),
        blurb=T("明治の終わりから大正に建てられた陸軍の兵器庫、赤レンガの3棟。国の重要文化財です。",
                "Three red-brick army arsenal buildings from 1909–1914, now a National Important Cultural Property."),
        lat=36.55866, lng=136.66275,
        body=T("・赤レンガの建物は旧金沢陸軍兵器庫（1909・1913・1914年）で、国の重要文化財（観光庁の多言語解説文）。\n"
               "・9:00〜17:00（入館は16:30まで）。一般300円、高校生以下無料。休館は年末年始（2026年12月28日〜1月3日）と展示替えの日（公式サイト）。展示室の撮影は原則できません。\n"
               "・1・2・4枚目の写真は Wikimedia Commons。",
               "• The red-brick buildings were the army’s Kanazawa arsenal (1909, 1913, 1914) and are a National Important Cultural Property (Japan Tourism Agency multilingual text).\n"
               "• 9:00–17:00 (last entry 16:30). ¥300, free for high-school age and under. Closed over New Year (28 Dec 2026–3 Jan) and on changeover days (official site). Photography in the galleries is generally not allowed.\n"
               "• Photos 1, 2 and 4 are from Wikimedia Commons."),
        gmaps=[gm("石川県立歴史博物館", "Ishikawa Prefectural Museum of History", 36.55866, 136.66275, "石川県立歴史博物館")],
        links=[link("official", "石川県立歴史博物館 開館時間・料金", "Museum of History hours and fees (Japanese)", U["rekihaku"]),
               link("info", "旧金沢陸軍兵器庫（観光庁）", "Former army arsenal (Japan Tourism Agency)", U["rk_mlit"], "https://www.mlit.go.jp/tagengo-db/en/R4-00057,html")],
        rows=[row("hours", "9:00〜17:00（入館16:30まで）", "9:00–17:00 (last entry 16:30)"),
              row("fee", "一般300円、高校生以下無料", "¥300; free for high-school age and under"),
              row("closed", "2026年12月28日〜2027年1月3日、展示替えの日", "28 Dec 2026–3 Jan 2027; changeover days")],
        tip=T("時間・料金・休館は石川県立歴史博物館の公式サイト、建物の説明は観光庁の多言語解説文で確かめました。", "Hours, fees and closures from the museum’s website; the buildings’ history from the Japan Tourism Agency text.")),

    seisonkaku=dict(
        name=T("成巽閣（せいそんかく）", "Seisonkaku"), kind=T("大名の奥方の御殿（700円〜）", "Daimyo family villa (from ¥700)"),
        caution=T("水曜休み（祝日なら翌日）", "Closed Wednesdays (next day if a holiday)"),
        blurb=T("加賀藩の13代藩主が、母のために建てた御殿。鮮やかな青い天井の部屋も見られます。",
                "A villa built in 1863 by the 13th Maeda lord for his mother, including a room with a vivid blue ceiling."),
        lat=36.56105, lng=136.66318,
        body=T("・1863年、前田家13代が母のために兼六園の中に建てた御殿（VISIT KANAZAWA）。\n"
               "・9:00〜17:00（入館は16:30まで）。水曜休み（祝日なら翌日）、12月29日〜1月2日休み。企画展700円、特別展1,000円。特別展「侯爵前田家展」は2026年12月14日まで（公式サイト）。2027年2月4日から一般1,000円に改定（VISIT KANAZAWA）。\n"
               "・歴史博物館から歩いて5分ほど。兼六園の随身坂口のすぐ横です。\n"
               "・写真は Wikimedia Commons。",
               "• Built in 1863 within Kenrokuen by the 13th Maeda lord for his mother (VISIT KANAZAWA).\n"
               "• 9:00–17:00 (last entry 16:30). Closed Wednesdays (next day if a holiday) and 29 Dec–2 Jan. ¥700 for regular exhibitions, ¥1,000 for special ones; the current special exhibition runs until 14 December 2026 (official site). From 4 February 2027 the adult fee becomes ¥1,000 (VISIT KANAZAWA).\n"
               "• About 5 minutes’ walk from the history museum, right beside Kenrokuen’s Zuijinzaka gate.\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("成巽閣", "Seisonkaku", 36.56105, 136.66318, "成巽閣")],
        links=[link("official", "成巽閣", "Seisonkaku (official)", U["seison"], U["seison_en"]),
               link("info", "成巽閣（VISIT KANAZAWA）", "Seisonkaku (VISIT KANAZAWA)", U["vk_seison"])],
        rows=[row("hours", "9:00〜17:00（入館16:30まで）", "9:00–17:00 (last entry 16:30)"),
              row("fee", "企画展700円、特別展1,000円", "¥700 (¥1,000 for special exhibitions)", until="2027-02-03"),
              row("fee", "一般1,000円", "¥1,000", start="2027-02-04"),
              row("closed", "水曜（祝日なら翌日）、12月29日〜1月2日", "Wednesdays (next day if a holiday); 29 Dec–2 Jan")],
        tip=T("時間・休み・料金は成巽閣の公式サイト、改定はVISIT KANAZAWAで確かめました。", "Hours, closing days and fees from Seisonkaku’s website; the fee change from VISIT KANAZAWA.")),

    library=dict(
        name=T("石川県立図書館とカフェ HUM&Go", "Ishikawa Prefectural Library and HUM&Go café"), kind=T("図書館（無料）とカフェ", "Library (free) and café"),
        caution=T("月曜休み。2026年12月21日〜2027年1月25日は休館", "Closed Mondays, and 21 Dec 2026–25 Jan 2027"),
        blurb=T("円形の大きな閲覧室を、本棚がぐるりと囲む図書館。雨の日の午後を過ごすのにいちばんの場所です。",
                "A great round reading room ringed by bookshelves — the best place to spend a rainy afternoon."),
        lat=36.54869, lng=136.68037,
        body=T("とにかくおしゃれで、建物を見るだけでも行く価値があります。本をあまり読まない人でも楽しめます。雰囲気が本当に素敵で、強くおすすめの場所です。館内のカフェ HUM&Go は、コーヒーがおいしく、能登のミルクを使ったアイスもおすすめです。\n\n"
               "・火〜金 9:00〜19:00、土日祝 9:00〜18:00。月曜休み（祝日なら翌平日）。2026年12月21日〜2027年1月25日は休館（公式サイト）。\n"
               "・成巽閣の近くの「出羽町」から北鉄バス 錦町B線「石川県立図書館」行きで15〜20分、250円（平日15:26・16:52、土曜15:18・15:53など）。\n"
               "・帰りの図書館発は、平日は18:42が最後です（乗換案内）。晩ごはんは、近くの酒楽（「金沢 ひがし茶屋街と兼六園」のマップの早朝のコースで紹介）か、金沢駅の魚がし食堂へ。",
               "This place is incredibly stylish, and the building alone is worth seeing. Even if you’re not a big reader, you’ll enjoy it. The atmosphere is wonderful, and it is highly recommended. At HUM&Go, the café inside, the coffee is excellent, and the ice cream made with Noto milk is recommended too.\n\n"
               "• Tue–Fri 9:00–19:00, weekends and holidays 9:00–18:00; closed Mondays (next weekday if a holiday). Closed 21 Dec 2026–25 Jan 2027 (official site).\n"
               "• From the Dewamachi stop near Seisonkaku, take the Hokutetsu Nishikimachi B bus for Ishikawa Kenritsu Toshokan: 15–20 minutes, ¥250 (weekdays 15:26, 16:52; Saturdays 15:18, 15:53 and others).\n"
               "• On weekdays the last bus back from the library leaves at 18:42 (route planner). For dinner, try Syuraku nearby (in the dawn course of the Kanazawa: teahouses & Kenrokuen map) or Uogashi Shokudo at the station."),
        gmaps=[gm("石川県立図書館", "Ishikawa Prefectural Library", 36.54869, 136.68037, "石川県立図書館")],
        links=[link("official", "石川県立図書館", "Ishikawa Prefectural Library (Japanese)", U["library"]),
               link("info", "金沢 ひがし茶屋街と兼六園のマップ（酒楽）", "Kanazawa: teahouses & Kenrokuen map (Syuraku)", U["city"] + "?course=early")],
        rows=[row("hours", "火〜金 9:00〜19:00、土日祝 9:00〜18:00", "Tue–Fri 9:00–19:00; weekends/holidays 9:00–18:00"),
              row("closed", "月曜（祝日なら翌平日）", "Mondays (next weekday if a holiday)"),
              row("bus", "出羽町→石川県立図書館 250円", "Dewamachi → library ¥250")],
        notices=[N_LIB],
        tip=T("時間・休館は石川県立図書館の公式サイト、バスは乗換案内（2026年12月3日・5日）で確かめました。", "Hours and closures from the library’s website; buses from a route planner (3 and 5 Dec 2026).")),
)

COURSE = dict(
    order=["kanazawa", "ishiura", "honda", "kogeikan", "bijutsukan", "rekihaku", "seisonkaku", "library"],
    sections=[("kanazawa", "kanazawa", T("金沢駅 → 広坂", "Kanazawa Station → Hirosaka"), T("バスで20分", "20 minutes by bus")),
              ("ishiura", "seisonkaku", T("本多の森", "Honda-no-mori"), T("森の中の美術館と博物館", "Museums in the woods")),
              ("library", "library", T("小立野", "Kodatsuno"), T("雨の日の午後は図書館で", "A rainy afternoon at the library"))],
    spots=dict(
        kanazawa=dict(pre=T("9時半ごろにホテルを出て、バスで「広坂・21世紀美術館」へ（20分ほど）。", "Leave around 9:30 and take a bus to Hirosaka / 21st Century Museum (about 20 minutes)."),
                      time=(DEP, "9:30ごろ", "Around 9:30")),
        ishiura=dict(pre=T("バス停から歩いてすぐ。", "Just by the bus stop."), time=(VIS, "9:55〜10:10", "9:55–10:10")),
        honda=dict(pre=T("鳥居の坂から鈴木大拙館の横を抜けて、本多の森の芝生へ。雨なら短くして先へ。", "From the torii slope past the D.T. Suzuki Museum to the lawn of Honda-no-mori; keep it short if it’s raining."),
                   time=(VIS, "10:10〜10:30", "10:10–10:30")),
        kogeikan=dict(pre=T("森の道を上がってすぐ。開館は9:30。", "Just up the woodland path; opens at 9:30."), time=(VIS, "10:35〜11:45", "10:35–11:45")),
        bijutsukan=dict(pre=T("工芸館のとなり。お昼は美術館のカフェで甘いものを、または広坂の通りで。", "Next door. Have something sweet in the café for lunch, or eat on the Hirosaka streets."),
                        time=(VIS, "11:50〜13:20", "11:50–13:20")),
        rekihaku=dict(pre=T("美術館から歩いて3分ほど。", "About 3 minutes’ walk from the art museum."), time=(VIS, "13:25〜14:30", "13:25–14:30")),
        seisonkaku=dict(pre=T("歴史博物館から歩いて5分ほど。水曜は休み。", "About 5 minutes’ walk. Closed Wednesdays."), time=(VIS, "14:35〜15:15", "14:35–15:15")),
        library=dict(pre=T("出羽町から平日15:26（土曜15:18）のバスで図書館へ。閉館まで、円形の閲覧室とカフェで。", "Take the 15:26 bus from Dewamachi (15:18 on Saturdays) to the library and stay until closing in the round reading room and café."),
                     time=(VIS, "15:45〜18:00", "15:45–18:00")),
    ),
)


def spot(no, sid):
    b, o = S[sid], COURSE["spots"][sid]
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for l in ("ja", "en"):
        parts = [b["name"][l]] + ([pre[l]] if pre else []) + [b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": b["name"], "kind": b["kind"], "blurb": b["blurb"]}
    if b.get("caution"):
        out["caution"] = b["caution"]
    info = {"rows": b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED}
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b.get("links", [BUS]), notices=b.get("notices", []), info=info, photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


N = {k: i for i, k in enumerate(COURSE["order"], 1)}
data = {
    "id": "kanazawa-museums", "course": "late",
    "_note": "金沢 本多の森と美術館（雨の日にも）（金沢駅のまわりのホテルから。kanazawa-museums/ のページ専用。形は eizan-line.json と同じ）。1コース。"
             "写真はオーナーの写真と Wikimedia Commons（一覧は scripts/kanazawa_museums_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
             "このファイルは scripts/build_kanazawa_museums_data.py で作る（直接直さない）。",
    "sections": [{"first": N[a], "last": N[b], "area": area, "title": title} for a, b, area, title in COURSE["sections"]],
    "focus": {"first": 2, "last": N["library"]},
    "photoBase": "../images/kanazawa-museums/", "sources": SOURCES,
    "spots": [spot(i, k) for i, k in enumerate(COURSE["order"], 1)],
}
with open(f"{R}/data/routes/kanazawa-museums.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote kanazawa-museums.json", [(s["no"], s["id"]) for s in data["spots"]])
