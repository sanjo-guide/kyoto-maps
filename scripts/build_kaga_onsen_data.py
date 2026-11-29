#!/usr/bin/env python3
"""加賀温泉郷（山中温泉・山代温泉、那谷寺）の1日（金沢駅のまわりのホテルから）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_kaga_onsen_data.py   （そのあと python3 scripts/sync_kaga_onsen.py）
- data/routes/kaga-onsen.json           … yamanaka＝9:30の電車。加賀温泉駅10:30の北鉄バスでこおろぎ橋→鶴仙渓→ゆげ街道でお昼→菊の湯→バスで山代温泉（古総湯・湯の曲輪）→17:25のバスで駅へ
- data/routes/kaga-onsen-natadera.json  … natadera＝8:36の電車。9:50のバスで山中温泉→鶴仙渓→お昼→12:43のバスで山代温泉→キャン・バス14:11で那谷寺→16:17のキャン・バスで駅へ
  「選んで回る」はなし（どちらも全部回る）
- 起点は金沢駅のまわりのホテル。地域の1日ルートの決まり（2026-11-29 regions_brief）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 電車の時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ。JRは2027年3月ごろダイヤ改正があるはず
- 北鉄バス（温泉山中線）の時刻は北鉄加賀バスの時刻表（2026年3月15日改正のPDF）、キャン・バスは公式の時刻表（2026年10月25日から）
- 写真：images/kaga-onsen/<スポットのid>-<番号>.jpg。すべてオーナーの写真（写真アプリから。山中 2023-02-03・2026-11-13、山代 2023-02-03・2024-12-05・2025-05-22、
  那谷寺・加賀温泉駅 2026-11-13 など）。いづみや精肉店の焼豚の写真（yuge-3）は金沢のページの写真（kanazawa/img/p2-yamanaka-9.jpg）を写したもの。
  金沢駅（kanazawa-*）と魚がし食堂（uogashi-*）は kanazawa-city と同じ写真
- 文章は金沢のページ（kanazawa/js/data.js）の加賀温泉郷の段のオーナーの一人称を生かしている
- お風呂のタトゥーの決まりは、菊の湯・総湯・古総湯とも公式サイトに書かれていない（要確認）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/kaga-onsen"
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


own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    kanazawa=own("kanazawa", 3), kagaeki=own("kagaeki", 3), kakusenkei=own("kakusenkei", 10), yuge=own("yuge", 3),
    kikunoyu=own("kikunoyu", 2), yamashiro=own("yamashiro", 7), natadera=own("natadera", 10), kaeri=own("uogashi", 9),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
U = dict(
    canbus="http://kaga-canbus.jp/", canbus_tt="http://kaga-canbus.jp/pdf/timetable_2610.pdf",
    kagabus="https://www.hokutetsu.co.jp/_wp/wp-content/uploads/2026/03/timetable_kaga_20260315.pdf",
    touch="https://www.hokutetsu.co.jp/touch/", ic="https://www.hokutetsu.co.jp/tourism-bus/kyotsu/",
    ir_icoca="https://www.ishikawa-railway.jp/ticket/icoca/index.html",
    yamanaka="https://www.yamanaka-spa.or.jp/", ym_land="https://www.yamanaka-spa.or.jp/highlights/landmark/",
    yamashiro="https://yamashiro-spa.or.jp/", ys_spa="https://yamashiro-spa.or.jp/spa/",
    iroha="http://iroha.kagashi-ss.com/", kamaato="http://www.kutani-kamaato.com/",
    natadera="https://natadera.com/", natadera_h="https://natadera.com/hiakan/",
    uogashi="http://tentoten.co.jp/home.html",
    nao_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s1812.html",
    kanazawa_city="../kanazawa-city/",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("金沢→加賀温泉 平日 9時台", q("金沢", "加賀温泉", D1, "09:15"), "IRいしかわ鉄道 9:30→10:16（880円）。新幹線つるぎ17号 10:05→10:23（自由席2,640円）"),
    ("金沢→加賀温泉 土曜 9時台", q("金沢", "加賀温泉", D2, "09:15"), "平日と同じ（IR 9:30→10:16、つるぎ 10:05→10:23）"),
    ("金沢→加賀温泉 8時台", q("金沢", "加賀温泉", D1, "08:00"), "IR 8:36→9:22（880円）、つるぎ9号 8:02→8:20。土曜も同じ"),
    ("加賀温泉→金沢 夕方 平日", q("加賀温泉", "金沢", D1, "16:56"), "IR 17:07→17:55、つるぎ30号 17:18→17:36、つるぎ34号 18:17→18:35"),
    ("加賀温泉→金沢 夕方 土曜", q("加賀温泉", "金沢", D2, "16:56"), "つるぎ30号 17:18→17:36、IR 17:54→18:40、つるぎ34号 18:17→18:35（IR 17:07はなし）"),
    ("加賀温泉→金沢 18時前後", q("加賀温泉", "金沢", D1, "17:40"), "IR 17:54→18:40、18:41→19:34、つるぎ 18:17→18:35（土曜も同じ）"),
    ("加賀温泉→金沢 19時台", q("加賀温泉", "金沢", D1, "19:05"), "つるぎ38号 19:17→19:36、IR 19:46→20:32、つるぎ42号 20:17→20:36（土曜も同じ）"),
    ("IRいしかわ鉄道 ICOCA", U["ir_icoca"], "ICOCAと、Suicaなど相互利用のICカードが使える（ハピラインふくいとの境まで）"),
    ("北鉄加賀バス 温泉山中線（2026/3/15改正）", U["kagabus"],
     "加賀温泉駅発 9:05（山代温泉9:18、山中温泉9:37、菊の湯前9:39、こおろぎ橋9:40）、9:50（山代10:03、山中温泉10:23）、10:30（山代10:43、山中温泉11:02、菊の湯前11:04、こおろぎ橋11:05）など。"
     "山中→駅：菊の湯前12:43・山中温泉12:48→山代温泉13:05、山中温泉13:10→山代13:24、13:30→13:44、14:00→山代14:17→駅14:33、15:50→16:04、菊の湯前17:03→山代17:25→駅17:41、山中温泉17:35→山代17:49、18:35→山代18:49→駅19:06。※の便は土日祝と12/29〜1/3運休"),
    ("加賀温泉→山中温泉（乗換案内）", q("加賀温泉", "山中温泉", D1, "10:20"), "10:30の温泉山中線、山中温泉まで470円。土曜も同じ時刻"),
    ("山中温泉→山代温泉（乗換案内）", q("山中温泉", "山代温泉", D1, "13:00"), "13:10→山代温泉、330円"),
    ("山代温泉→加賀温泉（乗換案内）", q("山代温泉", "加賀温泉", D1, "16:00"), "17:25（山代温泉）→加賀温泉駅、290円。16時台は16:04のあと17:25"),
    ("キャン・バス（公式）", U["canbus"], "1回乗車 大人500円（前乗り、乗るときに運賃箱へ）。1日デジタルチケット1,300円（車内では販売なし）。山まわり線。総湯（山代）500円・古総湯700円、菊の湯500円 第2・第4火曜休み、いろは草庵560円 水曜休み、九谷焼窯跡展示館350円 火曜休み、那谷寺1,000円。加賀百撰街（駅）にロッカー"),
    ("キャン・バス時刻表（2026/10/25〜）", U["canbus_tt"], "山まわり線 M4：加賀温泉駅13:55→山代温泉 総湯・古総湯14:11→九谷焼窯跡展示館14:13→那谷寺14:24→加賀温泉駅15:03。M5：駅15:25→山中温泉 菊の湯・山中座15:51→山代 総湯16:04→那谷寺16:17→駅16:56。満員の場合は乗れない"),
    ("タッチ決済（北陸鉄道）", U["touch"], "路線バス（小松・加賀地区）でクレジットカード等のタッチ決済が使える"),
    ("全国共通交通系ICカード（北陸鉄道）", U["ic"], "Suicaなどが使えるのは金沢の周遊バスとライトアップバスだけ"),
    ("山中温泉の見どころ（山中温泉観光協会）", U["ym_land"], "鶴仙渓はこおろぎ橋から黒谷橋まで1.3kmの遊歩道。鶴仙渓川床は4〜11月。あやとりはしは毎夜ライトアップ。総湯 菊の湯 大人500円、7:00〜22:00、第2第4火曜休み（男湯・女湯は別の建物）。山中座 8:30〜22:00（冬は20:00まで）、コインロッカーあり、土日祝に山中節四季の舞。ゆげ街道は約600m、店で手荷物預かりとトイレ"),
    ("総湯と古総湯（山代温泉観光協会）", U["ys_spa"], "総湯 6:00〜22:00、大人500円、アメニティなし（タオル販売）。古総湯 6:00〜22:00（12〜2月7:00〜21:00）、大人700円、カラン・シャワーなし（石鹸・シャンプー不可）。共通券1,000円。どちらも毎月第4水曜は6:00〜12:00休み"),
    ("魯山人寓居跡 いろは草庵（公式）", U["iroha"], "9:00〜17:00、水曜休み（祝日は開館）"),
    ("九谷焼窯跡展示館（公式）", U["kamaato"], "9:00〜17:00（入館16:30まで）、火曜休み（祝日は開館）、一般350円"),
    ("那谷寺 拝観案内（公式）", U["natadera_h"], "9:15〜16:00（夏も冬も同じ）、年中無休、大人1,000円。冬の雪の時期は特別拝観休止"),
    ("魚がし食堂（天とてん 店舗情報）", U["uogashi"], "Rinto店 平日16:30〜21:00（LO20:30）、土日祝10:45〜21:00"),
    ("日の出・日の入り（金沢）12月", U["nao_dec"], "12/1 日の入り16:38"),
]]

BUS_LINK = link("timetable", "北鉄加賀バス 温泉山中線の時刻表（PDF）", "Hokutetsu Kaga bus timetable (PDF, Japanese)", U["kagabus"])
CANBUS_LINK = link("official", "キャン・バス（公式）", "CANBUS (official)", U["canbus"], "http://kaga-canbus.jp/english.php")

N_TUE = notice("第2・第4火曜は菊の湯が休み", "Kiku-no-yu closes 2nd and 4th Tuesdays",
               "その日は、山代温泉の総湯・古総湯で入ります（第4水曜の午前中だけは山代の2つが休み）。",
               "On those days, bathe at Yamashiro’s Soyu or Ko-soyu instead (those two close only on the 4th Wednesday morning).", U["ym_land"])

S = dict(
    kanazawa=dict(
        name=T("金沢駅（出発）", "Kanazawa Station (start)"), kind=T("駅（IRいしかわ鉄道・新幹線）", "Station (IR Ishikawa Railway or Shinkansen)"),
        blurb=T("加賀温泉駅まで、在来線のIRいしかわ鉄道で46分（880円）、新幹線なら18分。", "To Kaga-Onsen: 46 minutes on the IR Ishikawa Railway (¥880), or 18 by Shinkansen."),
        lat=36.57779, lng=136.6491,
        body=T("・IRいしかわ鉄道は、ICOCAやSuicaなどの交通系ICカードでそのまま乗れます（IRいしかわ鉄道の公式サイト）。\n"
               "・新幹線（つるぎ）は自由席で2,640円。きっぷを買って乗ります。急がないなら在来線で十分です。\n"
               "・時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ（平日と土曜で同じ）。写真は2024年9月と2025年11月。",
               "• The IR Ishikawa Railway takes ICOCA, Suica and other transport IC cards (IR Ishikawa Railway).\n"
               "• The Tsurugi Shinkansen is ¥2,640 in a non-reserved seat; buy a ticket. If you’re not in a hurry, the local line is fine.\n"
               "• Times from a route planner for Thursday 3 and Saturday 5 December 2026 (the same on both). Photos from September 2024 and November 2025."),
        gmaps=[gm("金沢駅", "Kanazawa Station", 36.57779, 136.6491, "金沢駅")],
        links=[link("info", "IRいしかわ鉄道 ICOCAの取扱い", "IR Ishikawa Railway: ICOCA (Japanese)", U["ir_icoca"])],
        rows=[row("train", "金沢→加賀温泉 IR 880円（46分）、新幹線 自由席2,640円（18分）", "Kanazawa → Kaga-Onsen: IR ¥880 (46 min); Shinkansen ¥2,640 non-reserved (18 min)")],
        tip=T("時刻と運賃は乗換案内（2026年12月3日・5日）、ICカードはIRいしかわ鉄道の公式サイトで確かめました。JRは2027年3月ごろにダイヤ改正があるはずです。",
              "Times and fares from a route planner (3 and 5 Dec 2026); IC cards from IR Ishikawa Railway. JR usually revises its timetable around March.")),

    kagaeki=dict(
        name=T("加賀温泉駅（バス乗り場）", "Kaga-Onsen Station (buses)"), kind=T("駅・バス乗り場", "Station and bus stops"),
        caution=T("路線バスはSuica不可。現金かクレジットカードのタッチ決済で", "Route buses don’t take Suica: cash or a contactless credit card"),
        blurb=T("山代温泉・山中温泉へは、北鉄バスの温泉山中線が30〜60分ごと。周遊バス「キャン・バス」もここから。",
                "Hokutetsu’s Onsen-Yamanaka line runs to Yamashiro and Yamanaka every 30–60 minutes; the CANBUS loop bus starts here too."),
        lat=36.32039, lng=136.3505,
        body=T("・北鉄バス 温泉山中線は2番のりば。山代温泉まで15分、山中温泉まで30分ほど。運賃は山中温泉まで470円（乗換案内）。後ろから乗って、降りるときに払います。\n"
               "・払い方：現金、北鉄のICa、クレジットカードのタッチ決済（北陸鉄道）。Suicaなどの交通系ICカードは使えません。\n"
               "・キャン・バスは1回500円、前から乗って運賃箱へ。1日乗り放題は1,300円のデジタルチケットで、バスの中では買えません。山まわり線は一方向にしか回らないので、時刻表を先に見ておきます（公式サイト）。\n"
               "・駅の加賀百撰街にはロッカーがあります（キャン・バスの公式サイト）。\n"
               "・写真は2026年11月（3枚目は山中温泉のバス乗り場の北鉄バス）。",
               "• The Hokutetsu Onsen-Yamanaka line leaves from stop 2: about 15 minutes to Yamashiro and 30 to Yamanaka, ¥470 to Yamanaka Onsen (route planner). Board at the back and pay when you get off.\n"
               "• Payment: cash, Hokutetsu’s ICa card, or a contactless credit card (Hokutetsu). Suica and other transport IC cards don’t work.\n"
               "• CANBUS is ¥500 a ride: board at the front and pay into the fare box. The ¥1,300 day pass is a digital ticket, not sold on board. The Yama-mawari line only runs one way round, so check the timetable first (official site).\n"
               "• Kaga Hyakusen-gai in the station has lockers (CANBUS website).\n"
               "• Photos from November 2026 (photo 3: a Hokutetsu bus at the Yamanaka terminal)."),
        gmaps=[gm("加賀温泉駅", "Kaga-Onsen Station", 36.32039, 136.3505, "加賀温泉駅")],
        links=[BUS_LINK, CANBUS_LINK, link("timetable", "キャン・バス時刻表（PDF）", "CANBUS timetable (PDF, Japanese)", U["canbus_tt"]),
               link("info", "北鉄バスのタッチ決済", "Contactless payment on Hokutetsu buses", U["touch"])],
        rows=[row("bus", "北鉄バス 山中温泉まで470円、山代温泉→駅290円", "Hokutetsu bus to Yamanaka ¥470; Yamashiro → station ¥290"),
              row("bus", "キャン・バス 1回500円（1日デジタルチケット1,300円）", "CANBUS ¥500 a ride (digital day pass ¥1,300)")],
        tip=T("北鉄バスの時刻は北鉄加賀バスの時刻表（2026年3月15日改正）、運賃は乗換案内、キャン・バスは公式サイトと時刻表（2026年10月25日から）で確かめました。",
              "Hokutetsu times from its Kaga timetable (revised 15 Mar 2026), fares from a route planner, CANBUS from its website and timetable (from 25 Oct 2026).")),

    kakusenkei=dict(
        name=T("鶴仙渓（かくせんけい）：こおろぎ橋からあやとりはしへ", "Kakusenkei Gorge: Korogi Bridge to Ayatori Bridge"), kind=T("渓谷の遊歩道（無料）", "Riverside path in the gorge (free)"),
        blurb=T("川のすぐそばを歩く1.3kmの遊歩道。ひのきのこおろぎ橋、紫色のS字のあやとりはし。",
                "A 1.3 km path right beside the river, from the cypress Korogi Bridge to the purple S-shaped Ayatori Bridge."),
        lat=36.24099, lng=136.37167,
        body=T("鶴仙渓の川沿いの遊歩道がとても気持ちよく、30分歩くだけでも大満足です。\n\n"
               "・こおろぎ橋から黒谷橋まで1.3km（山中温泉観光協会）。こおろぎ橋から下流へ歩くと、あやとりはしを過ぎて、黒谷橋の近くに芭蕉堂があります。\n"
               "・あやとりはしのたもとでは、4〜11月に「鶴仙渓川床」が開き、道場六三郎さんのレシピのスイーツが食べられます。あやとりはしは毎晩ライトアップ。\n"
               "・雨や雪のあとは道がすべりやすいので、すべりにくい靴で。冬は12月の日の入りが16時40分ごろなので、遊歩道は明るいうちに。\n"
               "・写真は2026年11月13日の紅葉（9・10枚目は2023年2月の雪）。",
               "The Kakusenkei Gorge riverside walking path is really pleasant, and even just a 30-minute walk there feels very satisfying.\n\n"
               "• From Korogi Bridge to Kurotani Bridge is 1.3 km (Yamanaka Onsen Tourism Association). Walking downstream from Korogi Bridge you pass Ayatori Bridge; Basho-do hall is near Kurotani Bridge.\n"
               "• At the foot of Ayatori Bridge, the Kakusenkei Kawadoko riverside terrace opens from April to November with sweets from chef Michiba Rokusaburo’s recipes. Ayatori Bridge is lit every night.\n"
               "• After rain or snow the path is slippery: wear shoes with grip. In December the sun sets around 16:40, so walk the gorge while it’s light.\n"
               "• Photos: autumn leaves on 13 November 2026 (photos 9 and 10: snow, February 2023)."),
        gmaps=[gm("こおろぎ橋", "Korogi Bridge", 36.24099, 136.37167, "こおろぎ橋 山中温泉"),
               gm("あやとりはし", "Ayatori Bridge", 36.2455, 136.3760, "あやとりはし 山中温泉"),
               gm("黒谷橋", "Kurotani Bridge", 36.25009, 136.37573, "黒谷橋 山中温泉")],
        links=[link("official", "山中温泉の見どころ（山中温泉観光協会）", "Yamanaka sights (tourism association, Japanese)", U["ym_land"])],
        rows=[row("fee", "無料（遊歩道）", "Free (path)"),
              row("hours", "鶴仙渓川床は4〜11月", "Kawadoko terrace: April–November")],
        tip=T("遊歩道と川床・ライトアップは山中温泉観光協会、日の入りは国立天文台（金沢）で確かめました。",
              "Path, terrace and lighting from the Yamanaka Onsen Tourism Association; sunset from the National Astronomical Observatory (Kanazawa).")),

    yuge=dict(
        name=T("ゆげ街道といづみや精肉店（お昼）", "Yuge Kaido street and Izumiya butcher (lunch)"), kind=T("温泉街の通り・食べ歩き", "Hot-spring street, snacks"),
        caution=T("いづみや精肉店の時間・休みは要確認", "Izumiya’s hours and closing days unconfirmed"),
        blurb=T("菊の湯からこおろぎ橋まで約600mの通り。山中漆器や九谷焼の店、カフェ、肉屋のコロッケ。",
                "About 600 m from Kiku-no-yu to Korogi Bridge: Yamanaka lacquerware and Kutani shops, cafés, and a butcher’s croquettes."),
        lat=36.24364, lng=136.37221,
        body=T("総湯の近くにある、いづみや精肉店のコロッケとメンチカツもぜひ食べてみてください。\n\n"
               "・ゆげ街道は電柱がなく、歩道が広い通り。通りの店では、手荷物を預かってもらえたり、トイレを借りられたりします（山中温泉観光協会）。\n"
               "・菊の湯と山中座の前には、芭蕉ゆかりの飲泉場と足湯の「芦湯（ろゆ）」があります。\n"
               "・山中座（8:30〜22:00、冬は20:00まで）にはコインロッカーがあり、土日祝は芸妓さんの「山中節四季の舞」が見られます。\n"
               "・いづみや精肉店の時間と休みは、公式の情報が見つかりませんでした（要確認）。\n"
               "・写真は2026年11月（通り）と2023年2月（コロッケ）。3枚目は店の手作り焼豚。",
               "I also highly recommend trying the croquettes and minced meat cutlets at Izumiya Seinikuten, near the public bathhouse.\n\n"
               "• Yuge Kaido has no overhead wires and wide pavements. Shops along it will look after your bags or let you use the toilet (Yamanaka Onsen Tourism Association).\n"
               "• In front of Kiku-no-yu and Yamanaka-za are a hot-spring drinking fountain linked to the poet Basho and the Royu foot bath.\n"
               "• Yamanaka-za (8:30–22:00, 20:00 in winter) has coin lockers, and geisha perform the Yamanaka-bushi dance on weekends and holidays.\n"
               "• No official information on Izumiya’s hours or closing days could be found (please check).\n"
               "• Photos from November 2026 (the street) and February 2023 (the croquette). Photo 3: the shop’s home-made roast pork."),
        gmaps=[gm("ゆげ街道", "Yuge Kaido", 36.24364, 136.37221, "ゆげ街道 山中温泉"),
               gm("いづみや精肉店", "Izumiya Seinikuten", 36.2455, 136.3735, "いづみや精肉店 山中温泉")],
        links=[link("official", "山中温泉の見どころ（ゆげ街道・山中座・芦湯）", "Yamanaka sights (Japanese)", U["ym_land"])],
        rows=[row("hours", "山中座 8:30〜22:00（冬は20:00まで）", "Yamanaka-za 8:30–22:00 (20:00 in winter)")],
        verified=False,
        tip=T("ゆげ街道・山中座・芦湯は山中温泉観光協会で確かめました。いづみや精肉店の時間は確かめられていません。",
              "Yuge Kaido, Yamanaka-za and the foot bath from the tourism association. Izumiya’s hours could not be confirmed.")),

    kikunoyu=dict(
        name=T("総湯 菊の湯（きくのゆ）", "Kiku-no-yu public bath"), kind=T("共同浴場（500円）", "Public bath (¥500)"),
        caution=T("第2・第4火曜休み。タトゥーの決まりは要確認", "Closed 2nd and 4th Tuesdays. Tattoo rules unconfirmed"),
        blurb=T("男湯と女湯が別々の建物という、めずらしい総湯。男湯は腰まである深い湯船です。",
                "An unusual public bath with separate buildings for men and women. The men’s tub is waist-deep."),
        lat=36.24694, lng=136.37328,
        body=T("・大人500円、7:00〜22:00、第2・第4火曜休み（メンテナンスの休みもあり。山中温泉観光協会）。\n"
               "・おとこ湯は天平風の重厚な建物で、腰まである深い湯船。おんな湯は浅いところと深いところがあり、隣が山中座です。\n"
               "・タトゥーについて、公式サイトには書かれていません（要確認）。タオルの販売・貸し出しも公式には書かれていないので、持っていくと安心です。\n"
               "・写真は2023年2月（雪の日）。",
               "• ¥500, 7:00–22:00, closed on the 2nd and 4th Tuesdays (and for occasional maintenance; Yamanaka Onsen Tourism Association).\n"
               "• The men’s bath is a solid Tenpyo-style building with a waist-deep tub; the women’s has shallow and deep parts and stands next to Yamanaka-za.\n"
               "• Nothing about tattoos on the official site (please check). Towel sale or rental isn’t mentioned either, so bring your own.\n"
               "• Photos from February 2023 (a snowy day)."),
        gmaps=[gm("総湯 菊の湯（男湯）", "Kiku-no-yu (men)", 36.24694, 136.37328, "山中温泉 菊の湯 男湯"),
               gm("総湯 菊の湯（女湯）・山中座", "Kiku-no-yu (women) and Yamanaka-za", 36.24702, 136.37278, "山中温泉 菊の湯 女湯")],
        links=[link("official", "総湯 菊の湯（山中温泉観光協会）", "Kiku-no-yu (tourism association, Japanese)", U["ym_land"])],
        rows=[row("hours", "7:00〜22:00", "7:00–22:00"), row("fee", "大人500円", "¥500"),
              row("closed", "第2・第4火曜（祝日なら翌日）", "2nd and 4th Tuesdays (next day if a holiday)")],
        notices=[N_TUE],
        tip=T("料金・時間・休みは山中温泉観光協会とキャン・バスの公式サイトで確かめました。タトゥーの決まりは公式に書かれていません。",
              "Fee, hours and closing days from the tourism association and the CANBUS website. Tattoo rules are not published.")),

    yamashiro=dict(
        name=T("山代温泉：古総湯（こそうゆ）と湯の曲輪（ゆのがわ）", "Yamashiro Onsen: Ko-soyu and the Yunogawa square"), kind=T("温泉街・共同浴場", "Hot-spring town and public baths"),
        caution=T("古総湯は体を洗う場所なし。第4水曜の午前は休み。タトゥーは要確認", "Ko-soyu has no washing area. Closed 4th Wednesday mornings. Tattoo rules unconfirmed"),
        blurb=T("明治の総湯を復元した古総湯を真ん中に、旅館と店がぐるりと囲む「湯の曲輪」。夕方、ちょうちんに明かりが入ります。",
                "The Ko-soyu, a rebuilt Meiji-era bathhouse, stands at the centre of the Yunogawa square, ringed by inns and shops. Lanterns come on in the evening."),
        lat=36.28859, lng=136.36135,
        body=T("昔ながらの温泉街の雰囲気を味わいたいなら、こちらがおすすめです。\n\n"
               "・古総湯：明治時代の総湯を、九谷焼のタイルやステンドグラスまで復元。お湯につかるだけの昔の「湯あみ」で、カラン・シャワーはなく、石けん・シャンプーも使えません。6:00〜22:00（12〜2月は7:00〜21:00）、大人700円。2階は休憩所。\n"
               "・総湯：となりの新しい共同浴場。100％源泉。6:00〜22:00、大人500円。アメニティはなく、タオルは売っています。体を洗いたいならこちら。共通券は1,000円。\n"
               "・どちらも毎月第4水曜は6:00〜12:00が休み（山代温泉観光協会）。タトゥーについては公式サイトに書かれていません（要確認）。\n"
               "・近くに、魯山人寓居跡 いろは草庵（9:00〜17:00、水曜休み、560円）と九谷焼窯跡展示館（9:00〜17:00・入館16:30まで、火曜休み、350円）。服部神社と薬王院温泉寺は総湯のすぐ裏です。\n"
               "・写真は2023年2月・2024年12月・2025年5月。",
               "If you want more of a classic hot-spring-town atmosphere, this is the better choice.\n\n"
               "• Ko-soyu: the Meiji-era public bath rebuilt down to its Kutani tiles and stained glass. It recreates the old way of simply soaking: no taps or showers, and no soap or shampoo. 6:00–22:00 (7:00–21:00 Dec–Feb), ¥700. Rest room upstairs.\n"
               "• Soyu: the new public bath next door, 100% spring water. 6:00–22:00, ¥500. No toiletries; towels for sale. Come here if you want to wash. A ticket for both is ¥1,000.\n"
               "• Both close on the 4th Wednesday of each month from 6:00 to 12:00 (Yamashiro Onsen Tourism Association). Nothing about tattoos on the official site (please check).\n"
               "• Nearby: the house where Rosanjin lived, Iroha Soan (9:00–17:00, closed Wednesdays, ¥560), and the Kutani Kiln Museum (9:00–17:00, last entry 16:30, closed Tuesdays, ¥350). Hattori Shrine and Yakuo-in Onsen-ji are just behind the Soyu.\n"
               "• Photos from February 2023, December 2024 and May 2025."),
        gmaps=[gm("山代温泉 古総湯・総湯", "Yamashiro Ko-soyu and Soyu", 36.28859, 136.36135, "山代温泉 古総湯"),
               gm("魯山人寓居跡 いろは草庵", "Rosanjin’s Iroha Soan", 36.2880, 136.3598, "魯山人寓居跡 いろは草庵"),
               gm("九谷焼窯跡展示館", "Kutani Kiln Museum", 36.29395, 136.36624, "九谷焼窯跡展示館")],
        links=[link("official", "総湯と古総湯（山代温泉観光協会）", "Soyu and Ko-soyu (Yamashiro tourism association, Japanese)", U["ys_spa"]),
               link("official", "魯山人寓居跡 いろは草庵", "Rosanjin’s Iroha Soan (Japanese)", U["iroha"]),
               link("official", "九谷焼窯跡展示館", "Kutani Kiln Museum (Japanese)", U["kamaato"])],
        rows=[row("hours", "古総湯 6:00〜22:00（12〜2月 7:00〜21:00）、総湯 6:00〜22:00", "Ko-soyu 6:00–22:00 (7:00–21:00 Dec–Feb); Soyu 6:00–22:00"),
              row("fee", "古総湯700円、総湯500円、共通券1,000円", "Ko-soyu ¥700, Soyu ¥500, both ¥1,000"),
              row("closed", "毎月第4水曜 6:00〜12:00", "4th Wednesday of each month, 6:00–12:00")],
        tip=T("お風呂は山代温泉観光協会、いろは草庵と九谷焼窯跡展示館はそれぞれの公式サイトで確かめました。タトゥーの決まりは公式に書かれていません。",
              "Baths from the Yamashiro Onsen Tourism Association; Iroha Soan and the kiln museum from their websites. Tattoo rules are not published.")),

    natadera=dict(
        name=T("那谷寺（なたでら）", "Natadera Temple"), kind=T("寺（1,000円）", "Temple (¥1,000)"),
        caution=T("16:00まで。キャン・バスは満員だと乗れないことがあります", "Open until 16:00. CANBUS can be too full to board"),
        blurb=T("白い岩山の奇岩遊仙境（きがんゆうせんきょう）と、岩の上の本殿。秋は境内がもみじで赤くなります。",
                "Pale crags rising over a garden, a hall built against the rock, and in autumn, maples everywhere."),
        lat=36.3120, lng=136.4208,
        body=T("・9:15〜16:00（季節で変わらない）、年中無休。大人1,000円。雪の季節は特別拝観が休み（那谷寺の公式サイト）。\n"
               "・キャン・バスの「那谷寺」で降りてすぐ。行きは山代温泉の総湯・古総湯から14:11発（14:24着）、帰りは16:17発で加賀温泉駅16:56着（2026年10月25日からの時刻表）。どちらも1回500円。\n"
               "・キャン・バスは満員だと乗れないことがあります（公式の時刻表）。乗れなかったときはタクシーで。\n"
               "・写真は2026年11月13日。",
               "• 9:15–16:00 all year, open every day. ¥1,000. Special viewing closes in the snowy season (Natadera website).\n"
               "• The CANBUS Natadera stop is right at the gate. Going: 14:11 from Yamashiro’s Soyu/Ko-soyu stop (arrives 14:24); back: 16:17, arriving at Kaga-Onsen Station 16:56 (timetable from 25 Oct 2026). ¥500 each ride.\n"
               "• CANBUS can be too full to board (official timetable). If that happens, take a taxi.\n"
               "• Photos from 13 November 2026."),
        gmaps=[gm("那谷寺", "Natadera", 36.3120, 136.4208, "那谷寺 小松市")],
        links=[link("official", "那谷寺 拝観案内", "Natadera visitor info (Japanese)", U["natadera_h"]), CANBUS_LINK],
        rows=[row("hours", "9:15〜16:00", "9:15–16:00"), row("fee", "大人1,000円", "¥1,000")],
        tip=T("時間・料金は那谷寺の公式サイト、バスはキャン・バスの時刻表（2026年10月25日から）で確かめました。",
              "Hours and fee from Natadera’s website; buses from the CANBUS timetable (from 25 Oct 2026).")),

    kaeri=dict(
        name=T("加賀温泉駅から金沢へ（晩ごはんは魚がし食堂）", "Back to Kanazawa (dinner at Uogashi Shokudo)"), kind=T("駅・海鮮の食堂", "Station and seafood restaurant"),
        blurb=T("温泉で温まったら、金沢駅に戻って海鮮。駅の中の魚がし食堂は21:00まで。",
                "Warmed up from the baths, head back to Kanazawa Station for seafood. Uogashi Shokudo in the station is open until 21:00."),
        lat=36.57827, lng=136.64776,
        body=T("金沢に来たら、海鮮はぜひ食べてほしいです。このお店は手頃で量が多く、満足度がとても高いです。\n\n"
               "・加賀温泉→金沢：IRいしかわ鉄道 平日17:07（金沢17:55）、17:54（18:40）、18:41（19:34）、19:46（20:32）。新幹線つるぎ 17:18（17:36）、18:17（18:35）、19:17（19:36）。土日祝は17:07のIRがありません。\n"
               "・魚がし食堂 Rinto店（金沢駅）：平日の夜は16:30〜21:00、土日祝は10:45〜21:00（ラストオーダー20:30）。待つことが多い店です。日本の電話番号があれば、受付で「離れて待つ」を選ぶと、順番が近づいたら電話がかかってきます。\n"
               "・写真は2024年9月〜2026年6月。",
               "If you come to Kanazawa, seafood is definitely something you should try. This restaurant is affordable, the portions are generous, and the overall satisfaction level is really high.\n\n"
               "• Kaga-Onsen → Kanazawa: IR Ishikawa Railway on weekdays 17:07 (Kanazawa 17:55), 17:54 (18:40), 18:41 (19:34), 19:46 (20:32). Tsurugi Shinkansen 17:18 (17:36), 18:17 (18:35), 19:17 (19:36). No 17:07 IR train at weekends and on holidays.\n"
               "• Uogashi Shokudo, Rinto branch (Kanazawa Station): weekday evenings 16:30–21:00, weekends and holidays 10:45–21:00 (last order 20:30). There is often a wait; with a Japanese phone number you can choose to wait elsewhere and get a call when your turn is near.\n"
               "• Photos from September 2024 to June 2026."),
        gmaps=[gm("加賀温泉駅", "Kaga-Onsen Station", 36.32039, 136.3505, "加賀温泉駅"),
               gm("魚がし食堂 Rinto店（金沢駅）", "Uogashi Shokudo Rinto (Kanazawa Station)", 36.57827, 136.64776, "魚がし食堂 Rinto店 金沢")],
        links=[link("official", "魚がし食堂（天とてん 店舗情報）", "Uogashi Shokudo (operator’s shop list, Japanese)", U["uogashi"]),
               link("info", "金沢 ひがし茶屋街と兼六園のマップ", "Kanazawa: teahouses & Kenrokuen map", U["kanazawa_city"])],
        rows=[row("train", "加賀温泉→金沢 IR 880円、新幹線 自由席2,640円", "Kaga-Onsen → Kanazawa: IR ¥880; Shinkansen ¥2,640 non-reserved"),
              row("hours", "魚がし食堂 Rinto店 平日16:30〜21:00、土日祝10:45〜21:00", "Uogashi Rinto: weekdays 16:30–21:00; weekends/holidays 10:45–21:00")],
        tip=T("電車は乗換案内（2026年12月3日・5日）、魚がし食堂は運営の天とてんの公式サイトで確かめました。",
              "Trains from a route planner (3 and 5 Dec 2026); Uogashi from the operator Tentoten’s website.")),
)

YAMANAKA = dict(
    file="kaga-onsen.json", course="yamanaka",
    order=["kanazawa", "kagaeki", "kakusenkei", "yuge", "kikunoyu", "yamashiro", "kaeri"],
    sections=[("kanazawa", "kagaeki", T("金沢 → 加賀温泉", "Kanazawa → Kaga-Onsen"), T("在来線で46分、バスに乗り換え", "46 minutes by local train, then the bus")),
              ("kakusenkei", "kikunoyu", T("山中温泉", "Yamanaka Onsen"), T("渓谷を歩いて、総湯へ", "A gorge walk, then the public bath")),
              ("yamashiro", "yamashiro", T("山代温泉", "Yamashiro Onsen"), T("明治の総湯と、夕暮れの湯の曲輪", "The Meiji bathhouse and the square at dusk")),
              ("kaeri", "kaeri", T("金沢へ", "Back to Kanazawa"), T("晩ごはんは金沢駅で海鮮", "Seafood dinner at Kanazawa Station"))],
    spots=dict(
        kanazawa=dict(pre=T("9時半の在来線で。IRいしかわ鉄道 金沢9:30発（福井行き）で加賀温泉10:16着、880円。新幹線なら10:05発で10:23着（2,640円）でも、10:30のバスに間に合います。平日も土日も同じ時刻です。",
                            "Take the 9:30 local train: IR Ishikawa Railway from Kanazawa (for Fukui) arrives at Kaga-Onsen at 10:16, ¥880. The 10:05 Shinkansen (arr. 10:23, ¥2,640) also makes the 10:30 bus. Same times on weekdays and at weekends."),
                      time=(DEP, "9:30（IRいしかわ鉄道）", "9:30 (IR Ishikawa Railway)")),
        kagaeki=dict(pre=T("2番のりばから10:30の北鉄バス（温泉山中線）で、終点近くの「こおろぎ橋」まで35分（11:05着）。山代温泉を通っていきます。",
                           "From stop 2, the 10:30 Hokutetsu bus (Onsen-Yamanaka line) to Korogi-bashi, 35 minutes (arr. 11:05), passing through Yamashiro."),
                     time=(MOV, "10:30 → こおろぎ橋 11:05", "10:30 → Korogi-bashi 11:05")),
        kakusenkei=dict(pre=T("こおろぎ橋から遊歩道を下流へ。あやとりはしを渡って、黒谷橋まで歩いたら、温泉街へ上がります。",
                              "From Korogi Bridge walk downstream, cross Ayatori Bridge and carry on to Kurotani Bridge, then climb up into the town."),
                        time=(VIS, "11:05〜12:15", "11:05–12:15")),
        yuge=dict(pre=T("ゆげ街道でお昼。いづみや精肉店のコロッケとメンチカツも。",
                        "Lunch on Yuge Kaido, plus Izumiya’s croquettes and menchi-katsu."),
                  time=(VIS, "12:15〜13:15", "12:15–13:15")),
        kikunoyu=dict(pre=T("お風呂のあとは、山中温泉のバス乗り場から14:00の北鉄バスで山代温泉へ（14:17着、330円）。乗り場は菊の湯から歩いて5分ほど。",
                            "After your bath, take the 14:00 Hokutetsu bus from the Yamanaka Onsen terminal to Yamashiro (arr. 14:17, ¥330). The terminal is about 5 minutes’ walk from Kiku-no-yu."),
                      time=(VIS, "13:15〜13:55", "13:15–13:55")),
        yamashiro=dict(pre=T("古総湯で昔の湯あみ。いろは草庵と九谷焼窯跡展示館は17:00まで（窯跡は入館16:30まで）。日が暮れて湯の曲輪のちょうちんに明かりが入ったら、17:25のバス（山代温泉→加賀温泉駅17:41、290円）で駅へ。",
                             "Soak the old way at Ko-soyu. Iroha Soan and the kiln museum close at 17:00 (kiln museum last entry 16:30). When the lanterns of the Yunogawa square come on, take the 17:25 bus (Yamashiro Onsen → Kaga-Onsen Station 17:41, ¥290)."),
                       time=(VIS, "14:20〜17:20", "14:20–17:20")),
        kaeri=dict(pre=T("17:54のIRで金沢18:40着（新幹線なら18:17発・18:35着）。もっといたいときは、山代温泉の最終バス18:49（駅19:06着）から19:17の新幹線か19:46のIRで。",
                         "The 17:54 IR train reaches Kanazawa at 18:40 (or the 18:17 Shinkansen, arr. 18:35). To stay longer, the last bus leaves Yamashiro at 18:49 (station 19:06) for the 19:17 Shinkansen or the 19:46 IR train."),
                   time=(DEP, "17:54（金沢18:40着）", "17:54 (Kanazawa 18:40)")),
    ),
)

NATADERA = dict(
    file="kaga-onsen-natadera.json", course="natadera",
    order=["kanazawa", "kagaeki", "kakusenkei", "yuge", "yamashiro", "natadera", "kaeri"],
    sections=[("kanazawa", "kagaeki", T("金沢 → 加賀温泉", "Kanazawa → Kaga-Onsen"), T("8時半の在来線で", "The 8:36 local train")),
              ("kakusenkei", "yuge", T("山中温泉", "Yamanaka Onsen"), T("朝の渓谷と、温泉街でお昼", "The gorge in the morning, lunch in town")),
              ("yamashiro", "natadera", T("山代温泉 → 那谷寺", "Yamashiro → Natadera"), T("古総湯で温まって、キャン・バスで那谷寺へ", "A soak at Ko-soyu, then CANBUS to Natadera")),
              ("kaeri", "kaeri", T("金沢へ", "Back to Kanazawa"), T("晩ごはんは金沢駅で海鮮", "Seafood dinner at Kanazawa Station"))],
    spots=dict(
        kanazawa=dict(pre=T("IRいしかわ鉄道 金沢8:36発（福井行き）で加賀温泉9:22着、880円。平日も土日も同じ時刻です。",
                            "IR Ishikawa Railway from Kanazawa at 8:36 (for Fukui), arriving Kaga-Onsen 9:22, ¥880. Same times every day."),
                      time=(DEP, "8:36（IRいしかわ鉄道）", "8:36 (IR Ishikawa Railway)")),
        kagaeki=dict(pre=T("2番のりばから9:50の北鉄バスで山中温泉へ（10:23着、470円）。バスを降りたら、ゆげ街道を通ってこおろぎ橋まで歩いて15分ほど。",
                           "From stop 2, the 9:50 Hokutetsu bus to Yamanaka Onsen (arr. 10:23, ¥470). From the bus stop, walk along Yuge Kaido to Korogi Bridge, about 15 minutes."),
                     time=(MOV, "9:50 → 山中温泉 10:23", "9:50 → Yamanaka Onsen 10:23")),
        kakusenkei=dict(pre=T("人の少ない朝の渓谷を、こおろぎ橋からあやとりはし、黒谷橋へ。",
                              "The gorge is quiet in the morning: Korogi Bridge to Ayatori Bridge and on to Kurotani Bridge."),
                        time=(VIS, "10:40〜11:45", "10:40–11:45")),
        yuge=dict(pre=T("お昼のあとは「菊の湯前」から12:43の北鉄バスで山代温泉へ（13:05着、330円）。",
                        "After lunch, the 12:43 Hokutetsu bus from Kiku-no-yu-mae to Yamashiro Onsen (arr. 13:05, ¥330)."),
                  time=(VIS, "11:45〜12:40", "11:45–12:40")),
        yamashiro=dict(pre=T("古総湯でひと風呂。キャン・バス山まわり線は「山代温泉 総湯・古総湯」から14:11発。前から乗って500円。",
                             "A quick soak at Ko-soyu. The CANBUS Yama-mawari line leaves the Yamashiro Onsen Soyu/Ko-soyu stop at 14:11: board at the front, ¥500."),
                       time=(VIS, "13:05〜14:10", "13:05–14:10")),
        natadera=dict(pre=T("14:24着。16:00に閉まるので、奇岩遊仙境と本殿から先に。帰りは16:17のキャン・バスで加賀温泉駅16:56着。",
                            "Arrive 14:24. It closes at 16:00, so start with the crags and the main hall. Back on the 16:17 CANBUS, reaching Kaga-Onsen Station at 16:56."),
                      time=(VIS, "14:25〜16:00", "14:25–16:00")),
        kaeri=dict(pre=T("平日は17:07のIRで金沢17:55着。土日祝は17:18の新幹線（17:36着）か17:54のIR（18:40着）。",
                         "On weekdays the 17:07 IR train reaches Kanazawa at 17:55. At weekends and on holidays, take the 17:18 Shinkansen (arr. 17:36) or the 17:54 IR train (arr. 18:40)."),
                   time=(DEP, "平日17:07・土日祝17:18", "17:07 weekdays, 17:18 weekends")),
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
    info = {"rows": o.get("rows", []) + b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED}
    if b.get("verified") is False:
        info["verified"] = False
    out.update(lat=o.get("lat", b["lat"]), lng=o.get("lng", b["lng"]), text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [BUS_LINK])),
               notices=o.get("notices", []) + b.get("notices", []), info=info, photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


NOTES = dict(
    yamanaka="「山中温泉と山代温泉」。金沢9:30（IR）→加賀温泉10:16→北鉄バス10:30→こおろぎ橋11:05→鶴仙渓→ゆげ街道でお昼→菊の湯→山中温泉14:00→山代温泉14:17→古総湯・湯の曲輪→17:25→駅17:41→IR17:54→金沢18:40。",
    natadera="「那谷寺まで」。金沢8:36（IR）→加賀温泉9:22→北鉄バス9:50→山中温泉10:23→鶴仙渓→お昼→菊の湯前12:43→山代温泉13:05→古総湯→キャン・バス14:11→那谷寺14:24〜16:00→16:17→駅16:56→金沢（平日IR17:07、土日祝 新幹線17:18）。",
)

for C in (YAMANAKA, NATADERA):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    sections = [{"first": N[a], "last": N[b], "area": area, "title": title} for a, b, area, title in C["sections"]]
    data = {
        "id": "kaga-onsen", "course": C["course"],
        "_note": "加賀温泉郷の1日（金沢駅のまわりのホテルから。kaga-onsen/ のページ専用。形は eizan-line.json と同じ）。" + NOTES[C["course"]]
                 + "写真はすべてオーナーの写真。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_kaga_onsen_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 2, "last": N["kaeri"] - 1},
        "photoBase": "../images/kaga-onsen/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]])
