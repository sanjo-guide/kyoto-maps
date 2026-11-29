#!/usr/bin/env python3
"""富山（金沢から日帰り）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_toyama_data.py   （そのあと python3 scripts/sync_toyama.py）
- data/routes/toyama.json        … late ＝路面電車で岩瀬へ（一年中）。金沢9:17→富山9:39→ガラス美術館→富山城→（電車）岩瀬：KOBO Brew Pubでお昼・馬場家・沙石・展望台
                                     →富山駅→環水公園の夕暮れ→駅のまわりで寿司→金沢へ
- data/routes/toyama-early.json  … early＝運河の船で岩瀬へ（富岩水上ラインの運航期間だけ。2026年は3月20日〜11月23日）。
                                     環水公園10:10の船→岩瀬11:10→お昼・馬場家・沙石→（電車）ガラス美術館→富山城の夕暮れ→寿司→金沢へ
  early / late はコース切り替えの仕組みの名前を借りているだけ（どちらも金沢9:17発）。運航期間かどうかで最初に開くコースが変わる（scripts/sync_toyama.py）
- 起点は金沢駅のまわりのホテル（担当への指示 2026-11-29）
- 写真はオーナーの写真（写真アプリから。2024-12-04・2025-03-03・2025-05-24・2025-06-19・2026-06-09）。金沢駅は images/gokayama と同じ写真
- 文章は金沢のページ（kanazawa/js/data.js の g-toyama・toyama-glass・iwase・toyama-sushi）を元にしている。
  オーナーの決まり（2026-11-30）：体験の話（「行きました」「食べました」）は書かない。おすすめは中立の言い方で
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 電車の時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ（違うところは書いてある）。北陸新幹線・あいの風とやま鉄道は2027年3月ごろダイヤ改正があるはず
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "toyama"
IMG = f"{R}/images/{ID}"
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


own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    kanazawa=own("kanazawa", 2),
    eki=own("eki", 3),
    glass=own("glass", 5),
    castle=own("castle", 2),
    iwase=own("iwase", 4),
    baba=own("baba", 6),
    saseki=own("saseki", 3),
    kansui=own("kansui", 7),
    sushi=own("sushi", 1),
    kaeri=own("kaeri", 1),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
KK = "https://www.toyamashi-kankoukyoukai.jp"
U = dict(
    glass="https://toyama-glass-art-museum.jp/", glass_visit="https://toyama-glass-art-museum.jp/visitor/",
    tad="https://tad-toyama.jp/visit",
    kansui="https://www.kansui-park.jp/", kansui_map="https://www.kansui-park.jp/how-to-enjoy-the-park/map/",
    kansui_access="https://www.kansui-park.jp/access/", kansui_faq="https://www.kansui-park.jp/inquiry/faq/",
    starbucks="https://store.starbucks.co.jp/detail-897/",
    fugan="https://fugan-suijo-line.jp/", fugan_time="https://fugan-suijo-line.jp/?tid=100024",
    fugan_fare="https://fugan-suijo-line.jp/?tid=100025", fugan_card="https://fugan-suijo-line.jp/?tid=100388",
    tram_fare="https://www.chitetsu.co.jp/?page_id=656", tram_ride="https://www.chitetsu.co.jp/?page_id=25278",
    tram_free="https://www.chitetsu.co.jp/?p=84777",
    castle_kk=f"{KK}/spot/toyamajou/", castle_park=f"{KK}/spot/toyamajjyoushikouen/",
    museum="https://www.city.toyama.toyama.jp/etc/muse/",
    iwase_kk=f"{KK}/spot/iwasenomachimami/", baba_kk=f"{KK}/spot/babake/",
    kobo_kk=f"{KK}/gourmet/kobo-brew-pub/", saseki_kk=f"{KK}/gourmet/%e6%b2%99%e7%9f%b3/",
    masuizumi="https://www.masuizumi.co.jp/",
    tenbodai="https://www.pref.toyama.jp/documents/6137/01379811.pdf",
    sushi_gnavi="https://r.gnavi.co.jp/4ydvy17e0000/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s1712.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s1706.html",
    kanazawa="../kanazawa/",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("金沢→富山 9時ごろ（平日）", q("金沢", "富山", D1, "08:50"), "はくたか558号 金沢9:17→富山9:39（自由席2,860円＝乗車券990円＋特急1,870円）。かがやき506号9:07→9:25（全席指定3,190円）。在来線 8:50→9:50（直通、1,290円）"),
    ("金沢→富山 9時ごろ（土曜）", q("金沢", "富山", D2, "08:50"), "9:17→9:39（はくたか、2,860円）。かがやき9:07・9:14は土曜は3,390円"),
    ("富山駅→西町（市内電車）", q("富山駅", "南富山駅前", D1, "09:45"), "富山駅9:56（2系統 南富山駅前行き）→西町10:05、240円"),
    ("国際会議場前→東岩瀬（平日・土曜）", q("国際会議場前", "東岩瀬", D1, "11:35"), "11:37→12:21、12:07→12:51、12:37→13:21（乗り換えなし、240円）。土曜も同じ"),
    ("富山→東岩瀬（富山港線）", q("富山", "東岩瀬", D1, "11:00"), "富山駅11:16→東岩瀬11:36、11:31→11:51（15分おき、21分、240円）。土曜も同じ"),
    ("東岩瀬→富山（平日・土曜）", q("東岩瀬", "富山", D1, "15:00"), "東岩瀬15:06→富山駅15:31（歩きを入れて富山15:35）、15:18→15:53。土曜も同じ"),
    ("東岩瀬→西町（平日・土曜）", q("東岩瀬", "西町", D1, "14:25"), "東岩瀬14:33→富山駅15:01→西町15:20（乗り換えなし）。14:48→富山駅15:13、2系統15:19→西町15:28。土曜も同じ"),
    ("東岩瀬→西町 14時ごろ（平日・土曜）", q("東岩瀬", "西町", D1, "13:40"), "東岩瀬14:06→西町14:50（乗り換えなし）、14:18→14:57。土曜も同じ"),
    ("富山→金沢 17時台（平日・土曜）", q("富山", "金沢", D1, "17:10"), "17:31→17:53、17:57→18:20（新幹線）。在来線17:16→18:16。土曜も同じ"),
    ("富山→金沢 夕方〜夜（平日）", q("富山", "金沢", D1, "18:50"), "19:13→19:35（はくたか）、19:39→20:01、20:25→20:48、20:54→21:17、21:07→21:30、21:53→22:16、22:10→22:32、22:53→23:15。在来線19:54→20:50、20:55→21:55（1,290円）"),
    ("富山→金沢 夕方〜夜（土曜）", q("富山", "金沢", D2, "18:50"), "19:13→19:35、19:39→20:01、20:54→21:17、21:53→22:16、22:10→22:32。在来線20:55→21:55"),
    ("富山→金沢 最終", q("富山", "金沢", D1, "23:59", "l"), "新幹線23:33→23:56（2,860円）、在来線23:34→0:31。土曜も同じ"),
    ("市内電車の運賃（富山地方鉄道）", U["tram_fare"], "均一制。大人240円（現金・全国交通系ICカード）、えこまいか220円。市内電車で全国交通系ICカードが使える"),
    ("市内電車1日フリーきっぷ（富山地方鉄道、2026年10月1日から）", U["tram_free"], "大人650円・小人330円。市内電車全線と鉄道線の電鉄富山〜南富山が1日乗り放題。市内電車の車内でも販売。スクラッチ式"),
    ("富山市ガラス美術館（利用案内）", U["glass_visit"], "常設展 9:30〜18:00、休館日は第1・3水曜日と年末年始。入場は閉館30分前まで。常設展 一般・大学生200円、高校生以下無料。富山駅から市内電車南富山駅前行きで約12分「西町」徒歩約1分、環状線「グランドプラザ前」徒歩約2分"),
    ("富山市ガラス美術館（トップ）", U["glass"], "9:30〜18:00（入場は17:30まで）。12月29日〜1月3日は閉場。企画展は別料金（企画展の券で常設展も見られる）"),
    ("富山市郷土博物館（富山城、富山市観光協会）", U["castle_kk"], "9:00〜17:00（入館16:30まで）、大人210円、高校生以下無料。休み 年末年始（12月28日〜1月4日）、臨時休館あり"),
    ("富山城址公園（富山市観光協会）", U["castle_park"], "終日開放、入場無料。富山駅（南口）から環状線で約7分「国際会議場前」徒歩約2分、富山駅南口から徒歩約10分"),
    ("富山市郷土博物館（富山市）", U["museum"] + "outline/main.html", "昭和29年の富山産業大博覧会の記念建築物、3重4階の城郭を模した建物。平成16年に国の登録有形文化財"),
    ("岩瀬のまちなみ（富山市観光協会）", U["iwase_kk"], "散策の起点は岩瀬カナル会館（まち歩きマップ・レンタサイクル）。富山駅北口から富山港線「岩瀬浜行き」約23分「東岩瀬」徒歩約10分"),
    ("馬場家（富山市観光協会）", U["baba_kk"], "北前船主・岩瀬五大家の筆頭。30mのトオリニワ、33畳のオイ。平成28年に国の登録有形文化財。9:00〜17:00（入館16:30まで）、大人100円、高校生以下無料。休み 年末年始・臨時休館。森家は当面の間休館（耐震工事中）。米蔵を改装したKOBO Brew Pub"),
    ("Kobo Brew Pub（富山市観光協会）", U["kobo_kk"], "旧馬場家住宅の米蔵を改装した醸造所つきのパブ。チェコ出身の醸造家。常時10タップほど、4種の飲み比べ「テイスティングセット」、オリジナルのソーセージ。11:00〜18:00（フードLO17:00、ドリンクLO17:30）、休み 年末年始。キャッシュレス決済可"),
    ("沙石（富山市観光協会）", U["saseki_kk"], "満寿泉の桝田酒造店の直営の唎酒店。約100種類、立ち飲み・セルフ。10:00〜18:00（最終受付17:15）、火曜休み（祝日は営業）。A：木枡250円＋1杯200〜600円、B：15分1,500円（8杯程度まで）、C：30分3,000円（15杯程度まで）。キャッシュレス決済可。岩瀬大町93"),
    ("桝田酒造店（公式）", U["masuizumi"], "明治38年から岩瀬で酒造り。「満寿泉」は昭和のはじめに名づけた酒。東岩瀬町269"),
    ("富山港展望台（富山県富山港事務所）", U["tenbodai"], "入場無料、年中無休、利用時間9時〜16時30分。展望室の高さ20m。北前船のころの常夜燈がモデル"),
    ("富岩運河環水公園 アクセス", U["kansui_access"], "富山駅より徒歩9分。終日開放、天門橋展望塔は9:00〜21:30"),
    ("富岩運河環水公園 公園案内", U["kansui_map"], "天門橋の展望塔から晴れた日は立山連峰。泉と滝の広場と天門橋は日没から22時までライトアップ、毎時0分・20分・40分から5分間の光の演出。中島閘門は国の重要文化財（水のエレベーター）"),
    ("スターバックス 富山環水公園店（公式）", U["starbucks"], "8:00〜22:30、不定休"),
    ("富山県美術館（利用案内）", U["tad"], "9:30〜18:00（入館17:30まで）、水曜（祝日を除く）・祝日の翌日・年末年始休館。コレクション展350円。屋上「オノマトペの屋上」8:00〜22:00、12月1日〜3月15日は休み"),
    ("富岩水上ライン 時刻表（2026年）", U["fugan_time"], "運航期間 2026年3月20日〜11月23日（4〜11月に月1回ほど点検の運休日）。Aコース（環水公園→岩瀬カナル会館）10:10→11:10、13:20→14:20（平日・土日祝とも）"),
    ("富岩水上ライン 料金表", U["fugan_fare"], "Aコース 環水公園→岩瀬カナル会館 片道2,500円（路面電車片道乗車券付）、小学生半額。チケットは当日乗船場で"),
    ("富岩水上ライン お知らせ（2026年10月29日）", U["fugan_card"], "クレジットカード決済を中止中、現金のみ"),
    ("とやま鮨 富山駅前店（ぐるなび）", U["sushi_gnavi"], "富山市桜町1-4-9、富山駅から徒歩2分。ランチ10:30〜14:30、ディナー17:00〜22:00、不定休（ぐるなびの掲載。ほかのサイトでは11:00〜22:00とあり食い違う。公式サイトは見つからず）"),
    ("日の出・日の入り（富山）12月", U["sun_dec"], "日の入り 12/1 16:35"),
    ("日の出・日の入り（富山）6月", U["sun_jun"], "日の入り 6/1 19:04"),
]]

JR = link("timetable", "乗換案内（電車の時刻）", "Route planner (train times, Japanese)", "https://transit.yahoo.co.jp/")
TRAM = link("info", "市内電車の運賃（富山地方鉄道）", "Tram fares (Toyama Chiho Railway, Japanese)", U["tram_fare"])

N_NEWYEAR = notice(
    "年末年始の休み", "New Year closures",
    "ガラス美術館は12月29日〜1月3日、郷土博物館（富山城）は12月28日〜1月4日、馬場家とKOBO Brew Pubは年末年始が休みです（日付は各施設で）。",
    "The Glass Art Museum closes 29 December–3 January and the castle museum 28 December–4 January; the Baba house and KOBO Brew Pub close over New Year (check exact dates).",
    U["glass"], start="2026-12-15", to="2027-01-04")
N_BOAT_OFF = notice(
    "今は運河の船が運休の期間です", "The canal boats are not running now",
    "富岩水上ラインの2026年の運航は11月23日で終わりました（2026年は3月20日〜11月23日）。2027年の運航期間と時刻は、発表されたら公式サイトで。この期間は「路面電車で岩瀬へ」のコースで回れます。",
    "The Fugan canal cruises ended for 2026 on 23 November (the 2026 season was 20 March–23 November). Check the official site for the 2027 season and times. Until then, use the “tram to Iwase” course.",
    U["fugan_time"], start="2026-11-24", to="2027-03-19")
N_BOAT_CHECK = notice(
    "船は運航日と時刻を確かめて", "Check the sailing days",
    "2026年は3月20日〜11月23日の運航で、4〜11月に月1回ほど点検で運休する日がありました。2027年の時刻が出たら、公式サイトの時刻表で。乗船券は当日、乗船場で（2026年10月から現金のみ）。",
    "In 2026 the boats ran 20 March–23 November, with about one maintenance day a month from April. Check the 2027 timetable on the official site. Tickets are sold on the day at the pier (cash only since October 2026).",
    U["fugan_time"], start="2027-03-01", to="2027-11-30")
N_TAD_ROOF = notice(
    "富山県美術館の屋上は冬は休み", "The art museum roof is closed in winter",
    "公園のとなりの富山県美術館の屋上「オノマトペの屋上」は、12月1日〜3月15日は休みです（ふだんは8:00〜22:00、無料）。",
    "The “Onomatopoeia Rooftop” of the Toyama Prefectural Museum of Art and Design, next to the park, is closed 1 December–15 March (otherwise 8:00–22:00, free).",
    U["tad"], start="2026-11-30", to="2027-03-15")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    kanazawa=dict(
        name=T("金沢駅（出発）", "Kanazawa Station (start)"), kind=T("駅（北陸新幹線・在来線）", "Station (Hokuriku Shinkansen or local line)"),
        blurb=T("新幹線で富山まで22分。在来線でも乗り換えなしの1時間で行けます。",
                "22 minutes to Toyama by Shinkansen, or an hour on the local line with no change."),
        lat=36.578070, lng=136.647904,
        body=T("・北陸新幹線のはくたか・つるぎは自由席で2,860円（乗車券990円＋特急券1,870円）。かがやきは全席指定です。きっぷは券売機で。\n"
               "・急がないなら在来線（IRいしかわ鉄道・あいの風とやま鉄道）の直通で1時間、1,290円。交通系ICカードで乗れます（乗換案内のIC運賃）。\n"
               "・帰りは富山から23時台まで新幹線があります。\n"
               "・写真は金沢駅の鼓門（つづみもん）。2024年9月と2026年3月。",
               "• The Hakutaka and Tsurugi Shinkansen are ¥2,860 in a non-reserved seat (¥990 fare + ¥1,870 express). The Kagayaki is all-reserved. Buy tickets at the machines.\n"
               "• Not in a hurry? Through trains on the local line (IR Ishikawa / Ainokaze Toyama) take an hour for ¥1,290, and IC cards work (IC fare shown by the route planner).\n"
               "• Coming back, Shinkansen leave Toyama until after 23:00.\n"
               "• Photos: the Tsuzumi-mon gate of Kanazawa Station, September 2024 and March 2026."),
        gmaps=[gm("金沢駅", "Kanazawa Station", 36.578070, 136.647904, "金沢駅")],
        links=[JR],
        rows=[row("train", "金沢9:17→富山9:39（はくたか558号、平日・土日とも）", "Kanazawa 9:17 → Toyama 9:39 (Hakutaka 558, every day)"),
              row("fee", "新幹線 自由席2,860円／在来線1,290円", "Shinkansen ¥2,860 non-reserved / local line ¥1,290")],
        tip=T("時刻と運賃は乗換案内で、2026年12月3日（木）と5日（土）のダイヤを確かめました。北陸新幹線は2027年3月ごろダイヤ改正があるはずです。",
              "Times and fares from a route planner for 3 and 5 December 2026. The Hokuriku Shinkansen timetable usually changes around March.")),

    eki=dict(
        name=T("富山駅（路面電車のりば）", "Toyama Station (tram stops)"), kind=T("駅・市内電車", "Station and trams"),
        blurb=T("富山の路面電車は、駅の1階の真ん中から出ます。1回240円、1日フリーきっぷは650円。",
                "Toyama’s trams leave from the middle of the station’s ground floor. ¥240 a ride; a one-day pass is ¥650."),
        lat=36.701922, lng=137.213066,
        body=T("・市内電車は運賃が均一で、大人240円。交通系ICカード（ICOCA・Suica など）で乗れます。\n"
               "・この日のように4回以上乗るなら「市内電車1日フリーきっぷ」（650円、2026年10月から）が得です。市内電車の車内でも買えます。年・月・日を削って使うスクラッチ式。\n"
               "・岩瀬へ行く富山港線（岩瀬浜行き）は15分おきで、東岩瀬まで21分。ガラス美術館のある西町へは南富山駅前行きで9分です。\n"
               "・写真は2025年3月と2026年6月。",
               "• Trams have a flat fare of ¥240, and IC cards (ICOCA, Suica and others) work.\n"
               "• With four or more rides, as on this day, the Tram One-Day Pass (¥650, from October 2026) pays off. You can buy it on board. Scratch off the year, month and day to use it.\n"
               "• The Toyamako Line to Iwase (for Iwasehama) runs every 15 minutes and takes 21 minutes to Higashi-Iwase. For the Glass Art Museum, take a tram for Minami-Toyama-ekimae to Nishicho (9 minutes).\n"
               "• Photos from March 2025 and June 2026."),
        gmaps=[gm("富山駅（市内電車のりば）", "Toyama Station (tram stops)", 36.701922, 137.213066, "富山駅 電停")],
        links=[TRAM, link("info", "市内電車1日フリーきっぷ", "Tram One-Day Pass (Japanese)", U["tram_free"])],
        rows=[row("fee", "市内電車1回240円（ICカード可）、1日フリーきっぷ650円", "Tram ¥240 a ride (IC cards OK); one-day pass ¥650")],
        tip=T("運賃とフリーきっぷは富山地方鉄道の公式サイト、時刻は乗換案内（2026年12月3日・5日）で確かめました。",
              "Fares and the pass from Toyama Chiho Railway; times from a route planner (3 and 5 Dec 2026).")),

    glass=dict(
        name=T("富山市ガラス美術館（TOYAMAキラリ）", "Toyama Glass Art Museum (TOYAMA Kirari)"), kind=T("美術館（常設展200円）", "Museum (permanent collection ¥200)"),
        caution=T("第1・第3水曜は休み。入場17:30まで", "Closed 1st and 3rd Wednesdays. Last entry 17:30"),
        blurb=T("細い木の板が斜めに重なり合う吹き抜け。2階から見渡しても、上の階から見下ろしても絵になります。",
                "An atrium criss-crossed with slanting timber slats: striking whether you look across from the 2nd floor or down from the top."),
        lat=36.688583, lng=137.21475,
        body=T("・常設展は9:30〜18:00（入場は17:30まで）、一般・大学生200円、高校生以下は無料。企画展は別料金で、企画展の券で常設展も見られます。\n"
               "・休みは第1・第3水曜日と年末年始（12月29日〜1月3日）。\n"
               "・建物の中には市立図書館もあり、吹き抜けを見上げるだけなら無料です。\n"
               "・電停「西町」から歩いて1分、「グランドプラザ前」から2分。\n"
               "・写真は館内の吹き抜け（2025年3月・6月）と外観（2025年6月）。展示室の作品の写真は載せていません。",
               "• The permanent collection is open 9:30–18:00 (last entry 17:30): ¥200, free for high-school students and younger. Special exhibitions cost extra, and their tickets include the permanent collection.\n"
               "• Closed on the 1st and 3rd Wednesdays and over New Year (29 December–3 January).\n"
               "• The city library is in the same building, so looking up at the atrium is free.\n"
               "• One minute from the Nishicho tram stop, two from Grand Plaza-mae.\n"
               "• Photos: the atrium (March and June 2025) and the outside (June 2025). No photos of the works in the galleries."),
        gmaps=[gm("富山市ガラス美術館", "Toyama Glass Art Museum", 36.688583, 137.21475, "富山市ガラス美術館")],
        links=[link("official", "富山市ガラス美術館（利用案内）", "Toyama Glass Art Museum (visitor info, Japanese)", U["glass_visit"])],
        rows=[row("hours", "9:30〜18:00（入場17:30まで）", "9:30–18:00 (last entry 17:30)"),
              row("fee", "常設展 200円（高校生以下無料）", "Permanent collection ¥200 (free under 19)"),
              row("closed", "第1・第3水曜日、12月29日〜1月3日", "1st and 3rd Wednesdays; 29 Dec–3 Jan")],
        tip=T("時間・料金・休みは富山市ガラス美術館の公式サイトで確かめました。",
              "Hours, fees and closing days from the museum’s website.")),

    castle=dict(
        name=T("富山城址公園と富山城（郷土博物館）", "Toyama Castle Park and castle museum"), kind=T("公園（無料）・博物館（210円）", "Park (free) and museum (¥210)"),
        blurb=T("石垣とお堀に囲まれた公園の中に、白い天守の形の建物。街なかの真ん中です。",
                "A white castle-style keep inside a park of stone walls and a moat, right in the city centre."),
        lat=36.692753, lng=137.211466,
        body=T("・公園は終日開いていて無料。天守の形の建物は、昭和29年（1954年）の博覧会の記念に建てられた3重4階の建物で、国の登録有形文化財。中は富山城の歴史を紹介する郷土博物館です。\n"
               "・郷土博物館は9:00〜17:00（入館は16:30まで）、大人210円、高校生以下無料。年末年始（12月28日〜1月4日）は休み。\n"
               "・ガラス美術館から歩いて5分ほど。富山駅（南口）へは歩いて10分ほどです。\n"
               "・写真は2024年12月の夜（1枚目は天守のまわりを切り抜き）。",
               "• The park is open all day and free. The castle-style keep was built for an exhibition in 1954; it is a registered tangible cultural property and houses a museum on the history of Toyama Castle.\n"
               "• The museum is open 9:00–17:00 (last entry 16:30): ¥210, free for high-school students and younger. Closed 28 December–4 January.\n"
               "• About 5 minutes’ walk from the Glass Art Museum, and about 10 minutes from Toyama Station (south exit).\n"
               "• Photos from December 2024, at night (photo 1 cropped around the keep)."),
        gmaps=[gm("富山城（富山市郷土博物館）", "Toyama Castle (museum)", 36.692753, 137.211466, "富山市郷土博物館")],
        links=[link("info", "富山市郷土博物館（富山市観光協会）", "Toyama castle museum (Toyama City tourism, Japanese)", U["castle_kk"]),
               link("info", "富山城址公園（富山市観光協会）", "Toyama Castle Park (Japanese)", U["castle_park"])],
        rows=[row("hours", "公園は終日。博物館9:00〜17:00（入館16:30まで）", "Park any time; museum 9:00–17:00 (last entry 16:30)"),
              row("fee", "公園は無料。博物館210円", "Park free; museum ¥210"),
              row("closed", "博物館は12月28日〜1月4日", "Museum: 28 Dec–4 Jan")],
        tip=T("時間・料金は富山市観光協会、建物の歴史は富山市郷土博物館のサイトで確かめました。",
              "Hours and fees from the Toyama City Tourism Association; history from the museum’s website.")),

    iwase=dict(
        name=T("岩瀬（いわせ）の町並みと富山港展望台", "Old Iwase streets and the Toyama Port lookout"), kind=T("町歩き・展望台（無料）", "Old streets and a free lookout"),
        caution=T("展望台は16:30まで", "Lookout open until 16:30"),
        blurb=T("北前船の港町として栄えた岩瀬。格子の町家が続く通りの先に、灯台の形の展望台があります。",
                "Iwase grew rich as a port for the Kitamaebune trading ships. Past the latticed merchant houses stands a lookout tower shaped like an old lighthouse."),
        lat=36.758094, lng=137.227551,
        body=T("・富山港展望台は入場無料、年中無休、9:00〜16:30。高さ20mの展望室から、港と岩瀬の屋根、晴れた日は立山連峰。北前船のころの常夜燈がモデルです。\n"
               "・まち歩きの地図とレンタサイクルは、運河沿いの岩瀬カナル会館で（富山市観光協会）。\n"
               "・北前船の廻船問屋だった森家は、耐震工事のため当面休館しています。開いている馬場家を見学します。\n"
               "・電停「東岩瀬」から町並みまで歩いて10分ほど。帰りの電車も15分おきです。\n"
               "・写真は2024年12月。",
               "• The Toyama Port lookout is free and open every day, 9:00–16:30. From the 20 m observation room: the harbour, the roofs of Iwase and, on clear days, the Tateyama range. It is modelled on an old harbour lantern from the Kitamaebune era.\n"
               "• Pick up a walking map or rent a bicycle at the Iwase Canal Hall by the canal (Toyama City Tourism Association).\n"
               "• The Mori house, another old shipping merchant’s house, is closed for earthquake-proofing for now; the Baba house is open.\n"
               "• About 10 minutes’ walk from Higashi-Iwase tram stop. Trams back run every 15 minutes.\n"
               "• Photos from December 2024."),
        gmaps=[gm("富山港展望台", "Toyama Port lookout", 36.758094, 137.227551, "富山港展望台"),
               gm("東岩瀬（電停）", "Higashi-Iwase tram stop", 36.752447, 137.230710, "東岩瀬駅 富山"),
               gm("岩瀬カナル会館", "Iwase Canal Hall", 36.760139, 137.233596, "岩瀬カナル会館")],
        links=[link("info", "岩瀬のまちなみ（富山市観光協会）", "Iwase old town (Toyama City tourism, Japanese)", U["iwase_kk"]),
               link("info", "富山港展望台（富山県、PDF）", "Toyama Port lookout (Toyama Prefecture, PDF, Japanese)", U["tenbodai"])],
        rows=[row("hours", "展望台 9:00〜16:30（無料・年中無休）", "Lookout 9:00–16:30 (free, open every day)")],
        tip=T("展望台は富山県富山港事務所の案内、町並みと森家の休館は富山市観光協会のページで確かめました。",
              "Lookout details from Toyama Prefecture’s port office; the old town and the Mori house closure from the Toyama City Tourism Association.")),

    baba=dict(
        name=T("馬場家（ばばけ）とKOBO Brew Pub（お昼）", "Baba house and KOBO Brew Pub (lunch)"), kind=T("北前船主の家（100円）・ビールの店", "Shipping merchant’s house (¥100) and brewpub"),
        caution=T("KOBO Brew Pubのフードは17:00まで", "KOBO food until 17:00"),
        blurb=T("岩瀬いちばんの北前船主の家。その米蔵を改装したビールの醸造所で、お昼ごはん。",
                "The house of Iwase’s leading Kitamaebune ship owner, and in its old rice storehouse, a brewery pub for lunch."),
        lat=36.75714, lng=137.22893,
        body=T("・馬場家は岩瀬五大家の筆頭だった北前船主の家。明治6年の大火のあとに建て直された主屋に、30mのトオリニワ（土間）や33畳の広間、蔵が残ります。国の登録有形文化財。9:00〜17:00（入館は16:30まで）、大人100円、高校生以下無料（富山市観光協会）。\n"
               "・KOBO Brew Pubは、馬場家の米蔵を改装した醸造所つきのパブ。チェコ出身の醸造家のビールが常時10種類ほど、4種を少しずつ飲める「テイスティングセット」も。ソーセージなどの食事があり、ソフトドリンクもあります。11:00〜18:00（フードのラストオーダー17:00、ドリンク17:30）、年末年始休み。キャッシュレス決済可（富山市観光協会）。\n"
               "・写真は2024年12月。",
               "• The Baba family were the leading Kitamaebune ship owners among Iwase’s five great houses. The main house, rebuilt after the great fire of 1873, keeps a 30 m earthen passage, a 33-tatami hall and storehouses. A registered tangible cultural property. 9:00–17:00 (last entry 16:30), ¥100, free for high-school students and younger (Toyama City Tourism Association).\n"
               "• KOBO Brew Pub is a brewery pub in the Baba family’s old rice storehouse. About ten beers on tap from a Czech-born brewer, with a four-beer tasting set, sausages and other food, and soft drinks too. 11:00–18:00 (food last order 17:00, drinks 17:30), closed over New Year. Cards and cashless payments accepted (Toyama City Tourism Association).\n"
               "• Photos from December 2024."),
        gmaps=[gm("馬場家（旧馬場家住宅）", "Baba house", 36.75714, 137.22893, "旧馬場家住宅 富山"),
               gm("KOBO Brew Pub", "KOBO Brew Pub", 36.75717, 137.22818, "KOBO Brew Pub 富山")],
        links=[link("info", "馬場家（富山市観光協会）", "Baba house (Toyama City tourism, Japanese)", U["baba_kk"]),
               link("info", "KOBO Brew Pub（富山市観光協会）", "KOBO Brew Pub (Toyama City tourism, Japanese)", U["kobo_kk"])],
        rows=[row("hours", "馬場家 9:00〜17:00（入館16:30まで）。KOBO 11:00〜18:00", "Baba house 9:00–17:00 (last entry 16:30); KOBO 11:00–18:00"),
              row("fee", "馬場家 100円", "Baba house ¥100"),
              row("closed", "どちらも年末年始", "Both closed over New Year")],
        tip=T("時間・料金・休みは富山市観光協会のページで確かめました。", "Hours, fees and closing days from the Toyama City Tourism Association.")),

    saseki=dict(
        name=T("満寿泉（ますいずみ）の唎酒店「沙石（させき）」", "Saseki, the Masuizumi sake-tasting bar"), kind=T("日本酒の唎酒（立ち飲み）", "Sake tasting (standing bar)"),
        caution=T("火曜は休み（祝日は営業）。最終受付17:15", "Closed Tuesdays (open on holidays). Last entry 17:15"),
        blurb=T("岩瀬の酒蔵・桝田酒造店の直営の店。約100種類の日本酒を、自分で注いで少しずつ。",
                "Run by Iwase’s own brewery, Masuda Shuzo. Around 100 sakes, poured yourself, a little at a time."),
        lat=36.75837, lng=137.22856,
        body=T("・桝田酒造店は明治38年から岩瀬で酒を造っている蔵で、代表の銘柄が「満寿泉」（公式サイト）。\n"
               "・沙石はその直営の唎酒（ききざけ）の店。市場にほとんど出ない酒や、ここだけの限定酒もあります。立ち飲みで、セルフで注ぎます。\n"
               "・飲み方は3つ：木枡を250円で買って1杯200〜600円ずつ／15分1,500円（8杯ほどまで）／30分3,000円（15杯ほどまで）。10:00〜18:00（最終受付17:15）、火曜休み（祝日は営業）。キャッシュレス決済可（富山市観光協会）。\n"
               "・写真は2024年12月。",
               "• Masuda Shuzo has brewed sake in Iwase since 1905; its main label is Masuizumi (brewery website).\n"
               "• Saseki is its own tasting bar, with sakes that rarely reach the market and some sold only here. It’s a standing bar and you pour your own.\n"
               "• Three ways to drink: buy a wooden masu cup for ¥250 and pay ¥200–600 a glass; 15 minutes for ¥1,500 (about 8 glasses); or 30 minutes for ¥3,000 (about 15). 10:00–18:00 (last entry 17:15), closed Tuesdays except holidays. Cards and cashless payments accepted (Toyama City Tourism Association).\n"
               "• Photos from December 2024."),
        gmaps=[gm("沙石（岩瀬大町）", "Saseki (Iwase Omachi)", 36.75837, 137.22856, "沙石 岩瀬")],
        links=[link("info", "沙石（富山市観光協会）", "Saseki (Toyama City tourism, Japanese)", U["saseki_kk"]),
               link("official", "満寿泉（桝田酒造店）", "Masuizumi (Masuda Shuzo)", U["masuizumi"])],
        rows=[row("hours", "10:00〜18:00（最終受付17:15）", "10:00–18:00 (last entry 17:15)"),
              row("fee", "木枡250円＋1杯200〜600円／15分1,500円／30分3,000円", "Masu cup ¥250 + ¥200–600 a glass / 15 min ¥1,500 / 30 min ¥3,000"),
              row("closed", "火曜（祝日は営業）", "Tuesdays (open on holidays)")],
        tip=T("時間・料金は富山市観光協会のページ、蔵の歴史は桝田酒造店の公式サイトで確かめました。",
              "Hours and prices from the Toyama City Tourism Association; brewery history from its website.")),

    kansui=dict(
        name=T("富岩運河環水公園（ふがんうんが かんすいこうえん）", "Fugan Canal Kansui Park"), kind=T("公園（無料）", "Park (free)"),
        blurb=T("運河の水辺の公園。二つの塔の橋「天門橋」と、ガラス張りのスターバックス。晴れた日は立山連峰。",
                "A canal-side park: Tenmon Bridge with its twin towers, and a glass-walled Starbucks. On clear days, the Tateyama range."),
        lat=36.709202, lng=137.212155,
        body=T("・富山駅（北口）から歩いて9分。公園は一日中開いていて無料。天門橋の展望塔（エレベーターあり）は9:00〜21:30。\n"
               "・天門橋と泉と滝の広場は、日没から22時まで明かりがつきます。毎時0分・20分・40分から5分間は光の演出。12月の日の入りは16時35分ごろ（6月は19時ごろ。国立天文台）。\n"
               "・スターバックス 富山環水公園店は8:00〜22:30（不定休）。運河と天門橋が見える窓ぎわの席から埋まります。\n"
               "・となりの富山県美術館は9:30〜18:00、水曜休み（祝日を除く）。屋上の「オノマトペの屋上」は12月1日〜3月15日は休みです。\n"
               "・3月下旬〜11月下旬は、ここから運河の船「富岩水上ライン」で岩瀬まで行けます（「運河の船で岩瀬へ」のコース）。\n"
               "・写真は2025年3月と2026年6月。",
               "• Nine minutes’ walk from Toyama Station (north exit). The park is open all day and free; the Tenmon Bridge towers (with lifts) are open 9:00–21:30.\n"
               "• Tenmon Bridge and the fountain square are lit from sunset to 22:00, with a 5-minute light show at 0, 20 and 40 past each hour. December sunset is about 16:35 (about 19:00 in June; National Astronomical Observatory).\n"
               "• Starbucks Toyama Kansui Park is open 8:00–22:30 (closes on irregular days). Window seats facing the canal and the bridge go first.\n"
               "• Next door, the Toyama Prefectural Museum of Art and Design is open 9:30–18:00 and closed Wednesdays (except holidays); its “Onomatopoeia Rooftop” is closed 1 December–15 March.\n"
               "• From late March to late November, the Fugan canal boats go from here to Iwase (see the “canal boat” course).\n"
               "• Photos from March 2025 and June 2026."),
        gmaps=[gm("富岩運河環水公園（天門橋）", "Kansui Park (Tenmon Bridge)", 36.709202, 137.212155, "富岩運河環水公園 天門橋"),
               gm("スターバックス 富山環水公園店", "Starbucks Toyama Kansui Park", 36.7107, 137.2166, "スターバックス 富山環水公園店")],
        links=[link("official", "富岩運河環水公園", "Fugan Canal Kansui Park (Japanese)", U["kansui"], "https://www.kansui-park.jp/en/"),
               link("info", "スターバックス 富山環水公園店", "Starbucks Toyama Kansui Park (Japanese)", U["starbucks"])],
        rows=[row("hours", "公園は終日。天門橋の展望塔9:00〜21:30。ライトアップは日没〜22:00", "Park any time; bridge towers 9:00–21:30; lit from sunset to 22:00"),
              row("fee", "無料", "Free")],
        tip=T("時間は富岩運河環水公園の公式サイト、スターバックスは公式の店舗ページ、日の入りは国立天文台の暦で確かめました。",
              "Hours from the park’s website, Starbucks from its official store page, sunset times from the National Astronomical Observatory.")),

    sushi=dict(
        name=T("富山駅のまわりで寿司（晩ごはん）", "Sushi near Toyama Station (dinner)"), kind=T("寿司", "Sushi"),
        blurb=T("富山は寿司で知られる町。駅のまわりだけでも、富山湾の魚を握る店がたくさんあります。",
                "Toyama is known for its sushi. Around the station alone there are plenty of places serving fish from Toyama Bay."),
        lat=36.69985, lng=137.21413,
        body=T("・冬はブリ（寒ぶり）、紅ずわいがに。富山湾の白えびやホタルイカ（春）も富山らしいネタです。\n"
               "・駅の南口から歩いて2分の回転寿司「廻転 とやま鮨 富山駅前店」（桜町1-4-9）は、富山湾の魚の握りが中心の店。営業時間は掲載サイトによって違い（ぐるなびでは10:30〜14:30・17:00〜22:00、不定休）、公式サイトが見つからないので要確認です。\n"
               "・黒いしょうゆ味のラーメン「富山ブラック」の店も、駅のまわりにあります。\n"
               "・写真は2024年12月（とやま鮨）。",
               "• In winter: yellowtail (kan-buri) and red snow crab. Toyama Bay’s white shrimp and firefly squid (spring) are local specialities too.\n"
               "• Two minutes from the south exit, the conveyor-belt shop Kaiten Toyama-zushi (Sakuramachi 1-4-9) focuses on Toyama Bay fish. Opening hours differ between listing sites (Gurunavi: 10:30–14:30 and 17:00–22:00, irregular closing days) and no official site was found, so please check.\n"
               "• Shops serving Toyama Black, a ramen in a dark soy broth, are around the station too.\n"
               "• Photo: December 2024 (Toyama-zushi)."),
        gmaps=[gm("廻転 とやま鮨 富山駅前店", "Kaiten Toyama-zushi (station)", 36.69985, 137.21413, "廻転とやま鮨 富山駅前店")],
        links=[link("info", "とやま鮨 富山駅前店（ぐるなび）", "Toyama-zushi (Gurunavi, Japanese)", U["sushi_gnavi"])],
        rows=[row("hours", "要確認（ぐるなびでは10:30〜14:30、17:00〜22:00）", "Please check (Gurunavi: 10:30–14:30, 17:00–22:00)")],
        verified=False,
        tip=T("お店の時間は公式サイトで確かめられませんでした（ぐるなびの掲載）。", "Shop hours could not be confirmed on an official site (Gurunavi listing).")),

    kaeri=dict(
        name=T("富山駅から金沢へ", "Back to Kanazawa from Toyama"), kind=T("駅", "Station"),
        blurb=T("新幹線で22分。23時台まであるので、晩ごはんのあともう一度、夜の環水公園へ寄る手も。",
                "22 minutes by Shinkansen, running until after 23:00, so you could even walk back to Kansui Park after dinner."),
        lat=36.701922, lng=137.213066,
        body=T("・富山→金沢の新幹線（自由席2,860円）：19:13→19:35、19:39→20:01、20:54→21:17、21:53→22:16、22:10→22:32（平日も土日も）。平日はほかに20:25→20:48、21:07→21:30、22:53→23:15も。\n"
               "・最終は新幹線23:33発（金沢23:56着）、在来線23:34発（0:31着、1,290円）。\n"
               "・写真は2024年12月、夜の富山駅南口。",
               "• Shinkansen Toyama → Kanazawa (¥2,860 non-reserved): 19:13→19:35, 19:39→20:01, 20:54→21:17, 21:53→22:16, 22:10→22:32 every day; on weekdays also 20:25→20:48, 21:07→21:30 and 22:53→23:15.\n"
               "• Last Shinkansen 23:33 (Kanazawa 23:56); last local train 23:34 (0:31, ¥1,290).\n"
               "• Photo: Toyama Station south exit at night, December 2024."),
        gmaps=[gm("富山駅", "Toyama Station", 36.701922, 137.213066, "富山駅")],
        links=[JR],
        rows=[row("train", "19:13→金沢19:35、19:39→20:01ほか。最終23:33（新幹線）", "19:13→Kanazawa 19:35, 19:39→20:01 and more. Last 23:33 (Shinkansen)")],
        tip=T("時刻は乗換案内で、2026年12月3日（木）と5日（土）のダイヤを確かめました。", "Times from a route planner for 3 and 5 December 2026.")),
)

S["glass"]["notices"] = [N_NEWYEAR]
S["castle"]["notices"] = [N_NEWYEAR]
S["baba"]["notices"] = [N_NEWYEAR]
S["kansui"]["notices"] = [N_TAD_ROOF]

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
LATE = dict(
    file="toyama.json", course="late",
    order=["kanazawa", "eki", "glass", "castle", "baba", "saseki", "iwase", "kansui", "sushi", "kaeri"],
    auto=["kanazawa", "eki", "kaeri"],
    default=["glass", "castle", "baba", "saseki", "iwase", "kansui", "sushi"],
    spots=dict(
        kanazawa=dict(
            pre=T("一年中使えるコースです。9時すぎの新幹線で富山へ。午前は街なかのガラス美術館と富山城、昼から路面電車で港町の岩瀬へ行って、ビールと日本酒。夕方は環水公園、晩ごはんは駅のまわりで寿司。",
                  "A year-round course. Take a Shinkansen after 9:00 to Toyama: the Glass Art Museum and the castle in the morning, then the tram to the old port of Iwase for beer and sake, Kansui Park at dusk and sushi by the station."),
            time=(DEP, "金沢9:17（はくたか558号）→富山9:39", "Kanazawa 9:17 (Hakutaka 558) → Toyama 9:39")),
        eki=dict(
            pre=T("新幹線の改札を出て、1階の真ん中の市内電車のりばへ。9:56の南富山駅前行き（2系統）で西町まで9分。1日フリーきっぷは車内で買えます。",
                  "From the Shinkansen gates, go to the tram stops in the middle of the ground floor. The 9:56 for Minami-Toyama-ekimae (Route 2) reaches Nishicho in 9 minutes. Buy the one-day pass on board."),
            time=(MOV, "富山駅9:56 → 西町10:05", "Toyama Station 9:56 → Nishicho 10:05")),
        glass=dict(
            pre=T("開館（9:30）して少したった、まだ静かな時間に。常設展（4階・6階）を見てから、吹き抜けをエスカレーターで下りてきます。",
                  "Arrive soon after the 9:30 opening while it’s still quiet. See the permanent collection (4th and 6th floors), then ride the escalators down through the atrium."),
            time=(VIS, "10:10〜11:10", "10:10–11:10")),
        castle=dict(
            pre=T("ガラス美術館から歩いて5分。お堀のまわりを歩いて、電停「国際会議場前」から11:37の岩瀬浜行きに乗れば、乗り換えなしで東岩瀬12:21着（次は12:07発）。",
                  "Five minutes’ walk from the museum. Stroll round the moat, then take the 11:37 tram for Iwasehama from Kokusai-Kaigijo-mae: no change, Higashi-Iwase 12:21 (next 12:07)."),
            time=(VIS, "11:15〜11:35", "11:15–11:35")),
        baba=dict(
            pre=T("東岩瀬から歩いて10分。まずKOBO Brew Pubでお昼。そのあと、同じ敷地の馬場家の中を見学します。",
                  "Ten minutes’ walk from Higashi-Iwase. Lunch first at KOBO Brew Pub, then look round the Baba house on the same grounds."),
            time=(VIS, "12:35〜13:55", "12:35–13:55")),
        saseki=dict(
            pre=T("馬場家から通りを歩いてすぐ。15分（1,500円）か、木枡で1杯ずつ。火曜は休みなので、その日は町並みと展望台をゆっくり。",
                  "A short walk along the street from the Baba house. Take the 15-minute option (¥1,500) or a glass at a time. It’s closed on Tuesdays: spend longer on the streets and the lookout instead."),
            time=(VIS, "14:00〜14:30", "14:00–14:30")),
        iwase=dict(
            pre=T("格子の町家が続く大町・新川町の通りを歩いて、富山港展望台へ（16:30まで）。帰りは東岩瀬15:06の電車で富山駅15:31着。",
                  "Walk the latticed streets of Omachi and Shinkawacho to the Toyama Port lookout (open until 16:30). Back from Higashi-Iwase on the 15:06 tram, Toyama Station 15:31."),
            time=(VIS, "14:30〜15:00", "14:30–15:00")),
        kansui=dict(
            pre=T("富山駅の北口から歩いて9分。冬は16時半すぎに日が沈み、天門橋と広場に明かりがつきます。スターバックスでひと休みしてから晩ごはんへ。",
                  "Nine minutes’ walk from the station’s north exit. In winter the sun sets soon after 16:30 and the bridge and square light up. Rest at Starbucks before dinner."),
            time=(VIS, "15:45〜17:00", "15:45–17:00")),
        sushi=dict(
            pre=T("環水公園から駅の南側まで歩いて15分ほど。",
                  "About 15 minutes’ walk from the park to the south side of the station."),
            time=(VIS, "17:20〜18:50", "17:20–18:50")),
        kaeri=dict(
            pre=T("19:13か19:39の新幹線なら、金沢に20時前後に着きます。",
                  "The 19:13 or 19:39 Shinkansen gets you to Kanazawa around 20:00."),
            time=(DEP, "富山19:13 → 金沢19:35（ほか23:33まで）", "Toyama 19:13 → Kanazawa 19:35 (until 23:33)")),
    ),
)

EARLY = dict(
    file="toyama-early.json", course="early",
    order=["kanazawa", "eki", "kansui", "iwase", "baba", "saseki", "glass", "castle", "sushi", "kaeri"],
    auto=["kanazawa", "eki", "kansui", "iwase", "kaeri"],
    default=["baba", "saseki", "glass", "castle", "sushi"],
    spots=dict(
        kanazawa=dict(
            pre=T("運河の船「富岩水上ライン」が動いている季節（2026年は3月20日〜11月23日）のコースです。環水公園から船で運河を下り、閘門の「水のエレベーター」を通って港町の岩瀬へ。帰りは路面電車で街なかのガラス美術館と富山城へ。",
                  "For the season when the Fugan canal boats run (20 March–23 November in 2026). Sail down the canal from Kansui Park, through a lock that lifts and lowers the boat, to the old port of Iwase. Come back by tram for the Glass Art Museum and the castle."),
            time=(DEP, "金沢9:17（はくたか558号）→富山9:39", "Kanazawa 9:17 (Hakutaka 558) → Toyama 9:39")),
        eki=dict(
            pre=T("新幹線の改札を出たら北口へ。環水公園まで歩いて9分です。",
                  "From the Shinkansen gates, head for the north exit. Kansui Park is 9 minutes on foot."),
            time=(MOV, "富山駅9:40 → 環水公園9:50（歩き）", "Toyama Station 9:40 → Kansui Park 9:50 (walk)")),
        kansui=dict(
            pre=T("2026年の時刻では、岩瀬行き（Aコース）は10:10発と13:20発、岩瀬カナル会館まで1時間、片道2,500円（帰りの路面電車の片道券つき）。乗船券は当日、乗船場で（現金のみ）。船の前に天門橋に上がって、晴れていれば立山連峰を。",
                  "In the 2026 timetable, boats for Iwase (Course A) leave at 10:10 and 13:20 and take an hour to the Iwase Canal Hall: ¥2,500 one way, including a one-way tram ticket back. Buy tickets on the day at the pier (cash only). Before boarding, go up Tenmon Bridge for the Tateyama range if it’s clear."),
            notices=[N_BOAT_OFF, N_BOAT_CHECK],
            rows=[row("fee", "富岩水上ライン 環水公園→岩瀬 2,500円（路面電車の片道券つき、現金のみ）", "Fugan canal boat to Iwase ¥2,500 (with a one-way tram ticket; cash only)")],
            links=[link("official", "富岩水上ライン（時刻表）", "Fugan Suijo Line (timetable, Japanese)", U["fugan_time"]),
                   link("info", "富岩水上ライン（料金表）", "Fugan Suijo Line (fares, Japanese)", U["fugan_fare"]),
                   link("official", "富岩運河環水公園", "Fugan Canal Kansui Park (Japanese)", U["kansui"], "https://www.kansui-park.jp/en/")],
            time=(VIS, "9:50〜10:10（船は10:10→岩瀬11:10）", "9:50–10:10 (boat 10:10 → Iwase 11:10)")),
        iwase=dict(
            pre=T("岩瀬カナル会館で船を降りたら、運河沿いから町並みへ。展望台に上がってから通りを西へ。",
                  "Get off at the Iwase Canal Hall and walk from the canal into the old streets. Climb the lookout, then head west along the street."),
            time=(VIS, "11:10〜11:50", "11:10–11:50")),
        baba=dict(
            pre=T("KOBO Brew Pubでお昼（11:00から）。そのあと馬場家の中を見学。",
                  "Lunch at KOBO Brew Pub (from 11:00), then look round the Baba house."),
            time=(VIS, "11:55〜13:15", "11:55–13:15")),
        saseki=dict(
            pre=T("火曜は休み。帰りは東岩瀬14:33の電車に乗れば、乗り換えなしで西町15:20着（船の券についている片道券で）。",
                  "Closed Tuesdays. Then take the 14:33 tram from Higashi-Iwase, which runs through to Nishicho without a change (15:20), using the tram ticket from the boat."),
            time=(VIS, "13:20〜14:05", "13:20–14:05")),
        glass=dict(
            pre=T("西町から歩いて1分。入場は17:30まで。第1・第3水曜は休み。",
                  "One minute from Nishicho. Last entry 17:30. Closed on the 1st and 3rd Wednesdays."),
            time=(VIS, "15:25〜16:30", "15:25–16:30")),
        castle=dict(
            pre=T("ガラス美術館から歩いて5分。冬はもう日が沈むころです。博物館に入るなら16:30まで。",
                  "Five minutes’ walk from the museum; in winter the sun is setting. The museum takes its last visitors at 16:30."),
            time=(VIS, "16:35〜17:05", "16:35–17:05")),
        sushi=dict(
            pre=T("富山城から駅の南口まで歩いて10分ほど。",
                  "About 10 minutes’ walk from the castle to the station’s south exit."),
            time=(VIS, "17:20〜18:50", "17:20–18:50")),
        kaeri=dict(
            pre=T("19:13か19:39の新幹線なら、金沢に20時前後に着きます。夏は日が長いので、晩ごはんのあとに夜の環水公園（22時まで明かり）へ寄る手も。",
                  "The 19:13 or 19:39 Shinkansen reaches Kanazawa around 20:00. In summer, with long evenings, you could visit Kansui Park after dinner (lit until 22:00)."),
            time=(DEP, "富山19:13 → 金沢19:35（ほか23:33まで）", "Toyama 19:13 → Kanazawa 19:35 (until 23:33)")),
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
    info = {"rows": o.get("rows", []) + b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED}
    if b.get("verified") is False:
        info["verified"] = False
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [JR])),
               notices=o.get("notices", []) + b.get("notices", []), info=info, photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


for C in (LATE, EARLY):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in C["order"] if k not in C["auto"]]
    auto = {str(N[k]): {"always": True} for k in C["auto"]}
    if C is LATE:
        sections = [
            {"first": 1, "last": 2, "area": T("金沢 → 富山", "Kanazawa → Toyama"), "title": T("新幹線で22分、駅から路面電車", "22 minutes by Shinkansen, then the tram")},
            {"first": N["glass"], "last": N["castle"], "area": T("富山の街なか", "Central Toyama"), "title": T("ガラスの美術館と、お堀の富山城", "The glass museum and the moated castle")},
            {"first": N["baba"], "last": N["iwase"], "area": T("岩瀬", "Iwase"), "title": T("北前船の港町で、ビールと日本酒", "Beer and sake in an old Kitamaebune port")},
            {"first": N["kansui"], "last": N["kaeri"], "area": T("夕方〜夜", "Evening"), "title": T("運河の夕暮れと、駅のまわりの寿司", "Dusk by the canal, sushi by the station")},
        ]
        hints = [
            h("iwase", {"none": ns("saseki")},
              "沙石に寄らない日（火曜など）は、町並みと展望台をゆっくり。帰りは東岩瀬14:48か15:06の電車で。",
              "Skipping Saseki (e.g. on a Tuesday)? Take your time on the streets and the lookout, then the 14:48 or 15:06 tram back."),
            h("kaeri", {"none": ns("sushi")},
              "晩ごはんを金沢で食べるなら、環水公園から駅へ戻って17:31か17:57の新幹線で（金沢17:53・18:20着）。",
              "Eating dinner in Kanazawa? Walk back from the park for the 17:31 or 17:57 Shinkansen (Kanazawa 17:53 / 18:20)."),
        ]
        note = "「路面電車で岩瀬へ」（一年中）。金沢9:17→富山9:39→9:56の市内電車→ガラス美術館→富山城→国際会議場前11:37→東岩瀬12:21→KOBO Brew Pub・馬場家→沙石→展望台→東岩瀬15:06→環水公園→寿司→富山19:13。"
    else:
        sections = [
            {"first": 1, "last": 2, "area": T("金沢 → 富山", "Kanazawa → Toyama"), "title": T("新幹線で22分、駅の北口へ", "22 minutes by Shinkansen, out the north exit")},
            {"first": N["kansui"], "last": N["kansui"], "area": T("富岩運河", "Fugan Canal"), "title": T("運河の船で、水のエレベーターを通って", "By canal boat, through the water lift")},
            {"first": N["iwase"], "last": N["saseki"], "area": T("岩瀬", "Iwase"), "title": T("北前船の港町で、ビールと日本酒", "Beer and sake in an old Kitamaebune port")},
            {"first": N["glass"], "last": N["kaeri"], "area": T("富山の街なか", "Central Toyama"), "title": T("ガラスの美術館、夕方の富山城、寿司", "The glass museum, the castle at dusk, sushi")},
        ]
        hints = [
            h("glass", {"none": ns("saseki")},
              "沙石に寄らない日（火曜など）は、東岩瀬14:06の電車（乗り換えなしで西町14:50着）か14:18の電車で早めに街なかへ。",
              "Skipping Saseki (e.g. on a Tuesday)? Take the 14:06 tram (through to Nishicho, 14:50) or the 14:18 back into town earlier."),
        ]
        note = "「運河の船で岩瀬へ」（富岩水上ラインの運航期間。2026年は3/20〜11/23）。金沢9:17→富山9:39→歩いて環水公園→船10:10→岩瀬カナル会館11:10→展望台・町並み→KOBO Brew Pub・馬場家→沙石→東岩瀬14:33→西町15:20→ガラス美術館→富山城→寿司→富山19:13。"
    data = {
        "id": ID, "course": C["course"],
        "_note": "富山（金沢から日帰り。toyama/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（2024-12〜2026-06。金沢駅は images/gokayama と同じ写真）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_toyama_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 2, "last": N["kaeri"]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。金沢駅・富山駅・帰りの電車" + ("・環水公園（船の乗り場）・岩瀬（船の着く場所）" if C is EARLY else "") + "は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": ns(*C["default"]), "auto": auto, "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]])
