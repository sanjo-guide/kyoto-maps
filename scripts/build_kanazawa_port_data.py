#!/usr/bin/env python3
"""金沢港と大野の醤油の町（金沢駅のまわりのホテルから）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_kanazawa_port_data.py   （そのあと python3 scripts/sync_kanazawa_port.py）
- data/routes/kanazawa-port.json … 金沢駅西口 9:26（土日祝 9:30）の北鉄バス → 金沢港クルーズターミナル → いきいき魚市（早めのお昼）→ 大野の醤油蔵の町 →
  大野からくり記念館 → ヤマト・糀パーク（14:00 の無料ツアー）→ 金沢港クルーズターミナルで夕暮れ → バスで西念西 → 魚がし食堂 中央市場店で晩ごはん
- 2026-11-29 オーナーの希望（金沢市内を京都のように何枚ものマップに）で作った。オーナーが2026-06-08に実際に回った順（糀パーク→いきいき魚市→中央市場店）に近い
- 水曜は、いきいき魚市・糀パーク・からくり記念館がそろって休み（紹介ページと各スポットに書いてある）
- いきいき魚市は公式サイトがないので、営業時間はオーナーが撮った店頭の案内（2026-03-03 の「開館9時 閉館16時 定休日水曜日」、2026-06-08 の店舗営業案内とイートインの案内）
- バスは乗換案内の2026年12月3日（木）・5日（土）・6日（日）のダイヤ（北陸鉄道 04笠舞駅西線など）
- 写真：オーナーの写真（いきいき魚市 2026-03-03・06-08、糀パークと大野 2026-06-08、中央市場店 2025-11-10・2026-06-08）は images/kanazawa-port/<id>-<n>.jpg。
  大野の町並みの一部・からくり記念館・金沢港は Wikimedia Commons（<id>-w<n>.jpg、一覧は scripts/kanazawa_port_web_photos.json）。金沢駅は kanazawa-city と同じ写真
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/kanazawa-port"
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


def q(f, t, day, hm):
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": 1,
         "ticket": "ic", "expkind": 1, "shin": 1, "ex": 1, "hb": 1, "al": 1, "lb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/kanazawa_port_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
OW = W("ono")
PHOTOS = dict(
    kanazawa=own("kanazawa", 3),
    ikiiki=own("ikiiki", 8),
    ono=[OW[0], "ono-2.jpg", OW[1], OW[2], "ono-3.jpg", "ono-4.jpg", "ono-5.jpg"],
    karakuri=W("karakuri"),
    kojipark=own("kojipark", 7),
    minato=W("minato"),
    uogashi=own("uogashi", 4),
)

D1, D2, D3 = "2026-12-03", "2026-12-05", "2026-12-06"
U = dict(
    vk_ono="https://visitkanazawa.jp/en/attractions/detail_51997.html",
    vk_karakuri="https://visitkanazawa.jp/en/attractions/detail_50017.html",
    vk_yamato="https://visitkanazawa.jp/en/restaurants/detail_10253.html",
    karakuri="https://www.ohno-karakuri.jp/", karakuri_en="https://ohno-karakuri.jp/eng",
    koji="https://www.yamato-soysauce-miso.co.jp/koujipark.html",
    cruise="https://www.gltjp.com/ja/directory/item/13620/",
    uogashi="http://tentoten.co.jp/home.html",
    touch="https://www.hokutetsu.co.jp/touch/", ic="https://www.hokutetsu.co.jp/tourism-bus/kyotsu/",
    nao_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s1812.html", nao_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s1806.html",
    city="../kanazawa-city/", west="../kanazawa-west/",
)
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("金沢駅→金沢港クルーズターミナル 平日", q("金沢", "金沢港クルーズターミナル/北陸鉄道バス", D1, "09:00"), "金沢駅西口6番 9:26（04笠舞駅西線 金沢港クルーズターミナル行）→9:59、310円。次は10:10→10:42"),
    ("金沢駅→金沢港クルーズターミナル 土曜・日曜", q("金沢", "金沢港クルーズターミナル/北陸鉄道バス", D2, "09:00"), "9:30→9:59、次は10:15→10:44（12/6日曜も同じ）"),
    ("金沢港クルーズターミナル→西念西 平日", q("金沢港クルーズターミナル/北陸鉄道バス", "西念西/北陸鉄道バス", D1, "15:00"), "15:10・15:40・16:07・17:05・17:40・18:10・19:30発、18〜22分、240円"),
    ("金沢港クルーズターミナル→西念西 土曜・日曜", q("金沢港クルーズターミナル/北陸鉄道バス", "西念西/北陸鉄道バス", D2, "15:00"), "15:20・16:40・18:30発（12/6日曜も同じ）、18分、240円"),
    ("金沢港クルーズターミナル→金沢駅", q("金沢港クルーズターミナル/北陸鉄道バス", "金沢", D1, "17:00"), "平日17:05→金沢駅西口17:39、310円"),
    ("西念西→金沢駅 夜", q("西念西/北陸鉄道バス", "金沢", D1, "19:30"), "平日19:52・20:09・20:24など。土曜19:34・20:24・21:14。250円"),
    ("いきいき魚市（店頭の案内、オーナーの写真 2026-03-03）", "", "金沢港 いきいき魚市 開館9時 閉館16時 定休日／水曜日。盲導犬同伴OK・施設内禁煙・酒類持込禁止"),
    ("いきいき魚市（施設内店舗営業案内、オーナーの写真 2026-06-08）", "", "上島商店 9〜16時（火・水休）、新田商店 9〜15時（水休）、マルヤ水産 9〜14時半（火・水休）、海道物産 9〜16時（水休）、じゅうふく水産 9〜16時（水休）、立喰い鮨 優勝 10〜15時（水休）。イートインの利用は15:30まで"),
    ("大野からくり記念館（公式）", U["karakuri"], "9:00〜17:00（入館16:30まで）、水曜休み（祝日なら翌日）、12/29〜1/3休み。大人800円、小中高校生500円"),
    ("大野からくり記念館（VISIT KANAZAWA）", U["vk_karakuri"], "江戸時代後期のからくり師 大野弁吉。からくり人形にさわって遊べる。所要40〜60分。バス停「大野」か「大野港」から歩いて10〜15分"),
    ("ヤマト・糀パーク（ヤマト醤油味噌の公式）", U["koji"], "ひしほ蔵 10:00〜17:00、こめトはな 10:00〜16:30（イートインLO16:00）、発酵食美人食堂 11:00〜14:30（会員制・事前予約）、カフェ14:30〜16:00。無料の糀パークツアー 平日11:00・14:00、土日祝11:00・13:00・14:00（1〜9名は予約不要、ひしほ蔵レジで受付）。定休日 毎週水曜・年末年始"),
    ("ヤマト醤油味噌（VISIT KANAZAWA）", U["vk_yamato"], "無料、10:00〜17:00、水曜・年末年始休み。バス停「大野」から5分、「大野港」から3分"),
    ("金石・大野（VISIT KANAZAWA）", U["vk_ono"], "北前船の港町。大野は醤油づくりで知られ、今も約40社。醤油蔵が並び、蔵を使ったギャラリーや茶房も"),
    ("金沢港クルーズターミナル（GOOD LUCK TRIP、掲載施設が確認した情報 2026-05-08更新）", U["cruise"], "9:00〜21:00、入館無料、休み12/29〜1/3。レストラン10:00〜21:00（LO20:30）、月曜休み"),
    ("魚がし食堂 中央市場店（天とてん）", U["uogashi"], "夜17:00〜21:00（LO20:30）、現金・PayPay、西念4-14-8"),
    ("交通系ICカード・タッチ決済（北陸鉄道）", U["ic"], "Suicaなどは周遊バスとライトアップバスだけ。路線バスは現金・ICa・クレジットカードのタッチ決済"),
    ("日の入り（金沢）12月・6月", U["nao_dec"], "12/1 16:38。6/1 19:06（2027年6月のページ）"),
]]

BUS = link("info", "北鉄バスのタッチ決済", "Contactless payment on Hokutetsu buses", U["touch"])

S = dict(
    kanazawa=dict(
        name=T("金沢駅 西口（出発）", "Kanazawa Station, West Exit (start)"), kind=T("駅・バス乗り場", "Station and bus stop"),
        blurb=T("港へのバスは、鼓門のある東口ではなく西口から出ます。", "Buses to the port leave from the West Exit, not the Tsuzumi-mon (East) side."),
        lat=36.57872, lng=136.64682,
        body=T("・西口6番のりばから、北鉄バス 04笠舞駅西線「金沢港クルーズターミナル」行き。終点まで30分ほど、310円（乗換案内）。\n"
               "・払い方：現金か、クレジットカードのタッチ決済（北鉄のICaも可）。Suicaなどの交通系ICカードは、ふつうの路線バスでは使えません（北陸鉄道）。\n"
               "・水曜は、いきいき魚市・糀パーク・からくり記念館がそろって休みです。水曜以外の日に。\n"
               "・写真は東口の鼓門。",
               "• From West Exit stop 6, take Hokutetsu bus line 04 (Kasamai-ekinishi line) for Kanazawa-ko Cruise Terminal: about 30 minutes to the end of the line, ¥310 (route planner).\n"
               "• Payment: cash or a contactless credit card (or Hokutetsu’s ICa). Suica and other transport IC cards don’t work on ordinary route buses (Hokutetsu).\n"
               "• On Wednesdays the fish market, Koji Park and the Karakuri museum are all closed: pick another day.\n"
               "• Photos: the Tsuzumi-mon gate on the East side."),
        gmaps=[gm("金沢駅 西口バスターミナル", "Kanazawa Station West Exit bus terminal", 36.57872, 136.64682, "金沢駅西口 バスターミナル")],
        links=[BUS, link("info", "金沢 ひがし茶屋街と兼六園のマップ", "Kanazawa: teahouses & Kenrokuen map", U["city"]),
               link("info", "金沢 長町と美術館のマップ", "Kanazawa: Nagamachi & museums map", U["west"])],
        rows=[row("bus", "金沢駅西口→金沢港クルーズターミナル 310円", "Kanazawa Station West → Cruise Terminal ¥310")],
        tip=T("バスの時刻と運賃は乗換案内（2026年12月3日・5日・6日）、払い方は北陸鉄道の公式サイトで確かめました。",
              "Bus times and fares from a route planner (3, 5 and 6 Dec 2026); payment from Hokutetsu.")),

    ikiiki=dict(
        name=T("金沢港いきいき魚市", "Kanazawa Port Ikiiki Fish Market"), kind=T("港の魚の市場（9〜16時）", "Harbour fish market (9:00–16:00)"),
        caution=T("水曜休み。イートインは15:30まで", "Closed Wednesdays. Eat-in seating until 15:30"),
        blurb=T("港のすぐそばの、小さな魚の市場。カニやマグロ、地物の魚。買った刺身をその場の席で食べられます。",
                "A small fish market right by the harbour: crab, tuna and local fish. Eat what you buy at the tables inside."),
        lat=36.61005, lng=136.61005,
        body=T("・建物は9:00〜16:00、水曜休み（店頭の案内）。中に6つの店：上島商店（9〜16時、火・水休み）、新田商店（9〜15時）、マルヤ水産（9〜14時半、火・水休み）、海道物産（9〜16時）、じゅうふく水産（9〜16時）、立喰い鮨 優勝（10〜15時）。どれも水曜は休み（店頭の案内）。\n"
               "・イートインの席は15:30まで。ゴミとトレーは買った店へ返し、お酒の持ち込みはできません（店頭の案内）。\n"
               "・公式サイトがないので、時間は店頭の案内（2026年6月時点）によります。変わることがあります。\n"
               "・金沢港クルーズターミナルのバス停から歩いて7分ほど。最後の写真は入口の案内です。",
               "• The building is open 9:00–16:00, closed Wednesdays (notice at the entrance). Six shops inside: Ueshima (9–16, closed Tue–Wed), Nitta (9–15), Maruya Suisan (9–14:30, closed Tue–Wed), Kaido Bussan (9–16), Jufuku Suisan (9–16) and the standing sushi bar Yusho (10–15). All close on Wednesdays (shop notice).\n"
               "• Eat-in seating until 15:30. Return rubbish and trays to the shop you bought from; no outside alcohol (notice).\n"
               "• There is no official website; hours are from the shop-front notices (as of June 2026) and may change.\n"
               "• About 7 minutes’ walk from the Cruise Terminal bus stop. The last photo shows the entrance notice."),
        gmaps=[gm("金沢港いきいき魚市", "Kanazawa Port Ikiiki Fish Market", 36.61005, 136.61005, "金沢港いきいき魚市")],
        links=[BUS],
        rows=[row("hours", "9:00〜16:00（店ごとに違う）。イートイン15:30まで", "9:00–16:00 (varies by shop); eat-in until 15:30"),
              row("closed", "水曜", "Wednesdays")],
        verified=False,
        tip=T("公式サイトがないため、時間と休みは店頭の案内（2026年6月時点）によります。", "No official website: hours and closing days are from the shop-front notices (as of June 2026).")),

    ono=dict(
        name=T("大野（おおの）の醤油蔵の町", "Ono, the soy-sauce brewing town"), kind=T("港町の町並み（自由に歩ける）", "Old port town streets (free)"),
        blurb=T("北前船で栄えた港町。黒い板塀の醤油蔵が並び、通りに醤油の香りがします。",
                "A port town that grew rich on the Kitamae trading ships. Black-boarded soy-sauce storehouses line the lanes."),
        lat=36.61200, lng=136.60379,
        body=T("・江戸時代から明治にかけて、北前船の港として栄えた町。船で運ばれた大豆と塩、地下水で醤油がつくられ、最盛期には60以上の蔵があり、今も約40社が醤油をつくっています。蔵を使ったギャラリーや茶房もあります（VISIT KANAZAWA）。\n"
               "・いきいき魚市から歩いて10分ほど。大野川の河口には漁船が並びます。\n"
               "・1・3・4枚目の写真は Wikimedia Commons。",
               "• From the Edo period to the Meiji era this was a busy port on the Kitamae trading route. Soybeans and salt came in by ship and, with the local groundwater, became soy sauce: there were over 60 breweries at the peak and about 40 still make it. Some storehouses are now galleries and tea rooms (VISIT KANAZAWA).\n"
               "• About 10 minutes’ walk from the fish market. Fishing boats line the mouth of the Ono River.\n"
               "• Photos 1, 3 and 4 are from Wikimedia Commons."),
        gmaps=[gm("大野町（醤油蔵の町並み）", "Ono soy-sauce district", 36.61200, 136.60379, "金沢 大野町 醤油蔵")],
        links=[link("info", "金石・大野（VISIT KANAZAWA）", "Kanaiwa and Ono (VISIT KANAZAWA)", U["vk_ono"])],
        rows=[row("fee", "無料（自由に歩ける）", "Free to walk around")],
        tip=T("町の説明はVISIT KANAZAWAで確かめました。", "Background from VISIT KANAZAWA.")),

    karakuri=dict(
        name=T("大野からくり記念館", "Ono Karakuri Memorial Museum"), kind=T("からくり人形の記念館（800円）", "Mechanical-doll museum (¥800)"),
        caution=T("水曜休み。入館16:30まで", "Closed Wednesdays. Last entry 16:30"),
        blurb=T("江戸時代の終わりに大野で暮らした、からくり師・大野弁吉の仕掛け人形。さわって動かせます。",
                "The mechanical dolls of Ono Benkichi, a late-Edo inventor who lived in Ono. You can touch them and make them move."),
        lat=36.61900, lng=136.60441,
        body=T("・9:00〜17:00（入館は16:30まで）。水曜休み（祝日なら翌日）、12月29日〜1月3日休み。大人800円、小中高校生500円（公式サイト）。\n"
               "・からくり人形を実際にさわって遊べる記念館。所要40〜60分（VISIT KANAZAWA）。\n"
               "・大野の町から北へ歩いて10分ほど、港の先にあります。写真は Wikimedia Commons。",
               "• 9:00–17:00 (last entry 16:30). Closed Wednesdays (the next day if a holiday) and 29 Dec–3 Jan. Adults ¥800, school students ¥500 (official site).\n"
               "• A hands-on museum where you can play with the mechanical dolls; allow 40–60 minutes (VISIT KANAZAWA).\n"
               "• About 10 minutes’ walk north from Ono, at the tip of the port. Photo from Wikimedia Commons."),
        gmaps=[gm("大野からくり記念館", "Ono Karakuri Memorial Museum", 36.61900, 136.60441, "大野からくり記念館")],
        links=[link("official", "大野からくり記念館", "Ono Karakuri Memorial Museum (official)", U["karakuri"], U["karakuri_en"]),
               link("info", "大野からくり記念館（VISIT KANAZAWA）", "Karakuri Museum (VISIT KANAZAWA)", U["vk_karakuri"])],
        rows=[row("hours", "9:00〜17:00（入館16:30まで）", "9:00–17:00 (last entry 16:30)"),
              row("fee", "大人800円、小中高校生500円", "Adults ¥800; school students ¥500"),
              row("closed", "水曜（祝日なら翌日）、12月29日〜1月3日", "Wednesdays (next day if a holiday); 29 Dec–3 Jan")],
        tip=T("時間・料金・休みは大野からくり記念館の公式サイトで確かめました。", "Hours, fees and closing days from the museum’s website.")),

    kojipark=dict(
        name=T("ヤマト・糀パーク（醤油と味噌の蔵）", "Yamato Koji Park (soy sauce and miso brewery)"), kind=T("醤油味噌の蔵・直売所・カフェ（無料）", "Brewery shop and café (free entry)"),
        caution=T("水曜休み。無料ツアーは平日11:00・14:00", "Closed Wednesdays. Free tours weekdays 11:00 and 14:00"),
        blurb=T("木桶で仕込む醤油と味噌の蔵。試飲・試食をして、蔵の中のカフェで糀のチーズケーキとソフトクリームを。",
                "A brewery making soy sauce and miso in wooden vats. Taste the products, then have koji cheesecake and soft-serve in the café."),
        lat=36.61392, lng=136.60812,
        body=T("・ひしほ蔵（醤油・味噌・甘酒の直売）10:00〜17:00。こめトはな（チーズケーキの店）10:00〜16:30、イートインのラストオーダー16:00。どちらも水曜と年末年始が休み（ヤマト醤油味噌の公式サイト）。\n"
               "・無料の「糀パークツアー」：平日は11:00・14:00、土日祝は11:00・13:00・14:00。1〜9人なら予約なしで、ひしほ蔵のレジで受け付けます。\n"
               "・蔵の発酵食美人食堂のランチ（11:00〜14:30）は会員制・事前予約です。\n"
               "・6枚目の写真は、こめトはなのコーヒーとチーズソフト。",
               "• Hishiho-gura shop (soy sauce, miso and amazake) 10:00–17:00. KOME to HANA cheesecake shop 10:00–16:30, eat-in last order 16:00. Both closed on Wednesdays and over New Year (Yamato Soy Sauce & Miso website).\n"
               "• Free Koji Park tour: weekdays 11:00 and 14:00; weekends and holidays 11:00, 13:00 and 14:00. Groups of 1–9 need no booking: sign up at the Hishiho-gura till.\n"
               "• Lunch at the brewery restaurant (11:00–14:30) is members only and must be booked.\n"
               "• Photo 6: coffee and cheese soft-serve at KOME to HANA."),
        gmaps=[gm("ヤマト・糀パーク", "Yamato Koji Park", 36.61392, 136.60812, "ヤマト・糀パーク")],
        links=[link("official", "ヤマト・糀パーク（ヤマト醤油味噌）", "Yamato Koji Park (official, Japanese)", U["koji"]),
               link("info", "ヤマト醤油味噌（VISIT KANAZAWA）", "Yamato Soy Sauce & Miso (VISIT KANAZAWA)", U["vk_yamato"])],
        rows=[row("hours", "ひしほ蔵 10:00〜17:00、こめトはな 10:00〜16:30", "Shop 10:00–17:00; KOME to HANA 10:00–16:30"),
              row("fee", "入場・ツアーは無料", "Entry and tours free"),
              row("closed", "水曜、年末年始", "Wednesdays; New Year")],
        tip=T("時間・ツアー・休みはヤマト醤油味噌の公式サイトで確かめました。", "Hours, tours and closing days from Yamato Soy Sauce & Miso’s website.")),

    minato=dict(
        name=T("金沢港クルーズターミナルで夕暮れ", "Dusk at Kanazawa Port Cruise Terminal"), kind=T("港のターミナル（無料）", "Port terminal (free)"),
        blurb=T("港の入口に建つガラスの建物。入館は無料。港を眺めて、1日を終えます。",
                "A glass building at the mouth of the port, free to enter. End the day looking out over the harbour."),
        lat=36.60791, lng=136.61449,
        body=T("・9:00〜21:00、入館無料、12月29日〜1月3日休み。レストランは10:00〜21:00（ラストオーダー20:30）、月曜休み（GOOD LUCK TRIP、施設が確認した情報、2026年5月更新）。\n"
               "・冬は日の入りが16時40分ごろ（金沢、12月）。夏は19時ごろです（6月）。\n"
               "・帰りのバス（04笠舞駅西線、西念西まで18〜22分、240円）：平日は15:10・15:40・16:07・17:05・17:40・18:10・19:30、土日祝は15:20・16:40・18:30発（乗換案内）。\n"
               "・写真は Wikimedia Commons（金沢市、2014年1月）。",
               "• 9:00–21:00, free, closed 29 Dec–3 Jan. Restaurant 10:00–21:00 (last order 20:30), closed Mondays (GOOD LUCK TRIP, information confirmed by the facility, updated May 2026).\n"
               "• Sunset is around 16:40 in December, around 19:00 in June (Kanazawa).\n"
               "• Buses back (line 04, 18–22 minutes to Sainen-nishi, ¥240): weekdays 15:10, 15:40, 16:07, 17:05, 17:40, 18:10, 19:30; weekends and holidays 15:20, 16:40, 18:30 (route planner).\n"
               "• Photos from Wikimedia Commons (City of Kanazawa, January 2014)."),
        gmaps=[gm("金沢港クルーズターミナル", "Kanazawa Port Cruise Terminal", 36.60791, 136.61449, "金沢港クルーズターミナル")],
        links=[link("info", "金沢港クルーズターミナル（GOOD LUCK TRIP）", "Kanazawa Port Cruise Terminal (Japanese)", U["cruise"])],
        rows=[row("hours", "9:00〜21:00（無料）", "9:00–21:00 (free)"),
              row("bus", "西念西・金沢駅行き：平日17:05・17:40・18:10、土日祝16:40・18:30", "To Sainen-nishi / the station: weekdays 17:05, 17:40, 18:10; weekends 16:40, 18:30")],
        tip=T("時間はGOOD LUCK TRIP（掲載施設が確認した情報）、バスは乗換案内（2026年12月3日・5日・6日）、日の入りは国立天文台で確かめました。",
              "Hours from GOOD LUCK TRIP (confirmed by the facility); buses from a route planner (3, 5 and 6 Dec 2026); sunset from the National Astronomical Observatory.")),

    uogashi=dict(
        name=T("魚がし食堂 中央市場店（晩ごはん）", "Uogashi Shokudo, Central Market branch (dinner)"), kind=T("海鮮の食堂", "Seafood restaurant"),
        caution=T("現金かPayPayのみ。夜は17:00から", "Cash or PayPay only. Dinner from 17:00"),
        blurb=T("港からの帰り道にある、海鮮丼と定食の店。待たずに入れることが多い店です。",
                "Seafood bowls and set meals on the way back from the port; you rarely have to wait."),
        lat=36.58645, lng=136.63345,
        body=T("駅から少し離れていてバスに乗る必要がありますが、こちらもとてもおすすめです。駅の中のRinto店より待たずに入れることが多く、少し手頃で量も多め。メニューも少し違います。\n\n"
               "・夜は17:00〜21:00（ラストオーダー20:30）。昼は平日11:00〜14:30、土日祝11:00〜15:00。支払いは現金かPayPay（運営の天とてんの公式サイト）。\n"
               "・港からのバスを「西念西」で降りて歩いて5分ほど。食べたあとは、金沢駅西口まで歩いて20分か、西念西からバスで6〜7分。",
               "It is a little farther from the station and needs a bus, but it is highly recommended. You can usually walk straight in, unlike the Rinto branch in the station; it is a little cheaper, the portions are a little larger and the menu is slightly different.\n\n"
               "• Dinner 17:00–21:00 (last order 20:30); lunch 11:00–14:30 weekdays, 11:00–15:00 weekends. Cash or PayPay only (operator Tentoten’s website).\n"
               "• Get off the port bus at Sainen-nishi and walk about 5 minutes. Afterwards, walk 20 minutes to Kanazawa Station’s West Exit or take a bus from Sainen-nishi (6–7 minutes)."),
        gmaps=[gm("魚がし食堂 中央市場店", "Uogashi Shokudo Central Market", 36.58645, 136.63345, "魚がし食堂 中央市場店 金沢")],
        links=[link("official", "魚がし食堂（天とてん 店舗情報）", "Uogashi Shokudo (operator’s shop list, Japanese)", U["uogashi"])],
        rows=[row("hours", "夜 17:00〜21:00（LO20:30）", "Dinner 17:00–21:00 (LO 20:30)")],
        cash=True,
        tip=T("時間と支払いは天とてんの公式サイト、帰りのバスは乗換案内で確かめました。", "Hours and payment from Tentoten’s website; buses from a route planner.")),
)

COURSE = dict(
    file="kanazawa-port.json", course="late",
    order=["kanazawa", "ikiiki", "ono", "karakuri", "kojipark", "minato", "uogashi"],
    sections=[("kanazawa", "kanazawa", T("金沢駅 → 金沢港", "Kanazawa Station → the port"), T("西口からバスで30分", "30 minutes by bus from the West Exit")),
              ("ikiiki", "kojipark", T("金沢港・大野", "Kanazawa Port and Ono"), T("魚の市場と醤油の町", "A fish market and a soy-sauce town")),
              ("minato", "uogashi", T("夕暮れの港から", "Dusk at the port"), T("港の夕暮れ、帰りに海鮮", "Harbour dusk, then seafood on the way back"))],
    spots=dict(
        kanazawa=dict(pre=T("平日は9:26、土日祝は9:30の04笠舞駅西線で、終点の金沢港クルーズターミナルへ（9:59着）。夕方にもう一度ここへ戻ってきます。",
                            "Take the 9:26 (weekends 9:30) line 04 bus to the end of the line, Kanazawa-ko Cruise Terminal (arr. 9:59). You’ll come back here at dusk."),
                      time=(DEP, "平日9:26・土日祝9:30", "9:26 weekdays, 9:30 weekends")),
        ikiiki=dict(pre=T("バスを降りて港沿いに歩いて7分。店が出そろっている午前中に回って、11時前後に早めのお昼を。立喰い鮨 優勝は10時から。",
                          "Walk 7 minutes along the harbour. Look round while the stalls are full, then have an early lunch around 11:00; the standing sushi bar Yusho opens at 10:00."),
                    time=(VIS, "10:05〜11:30", "10:05–11:30")),
        ono=dict(pre=T("市場から北西へ歩いて10分ほど。醤油蔵の路地を歩いて、大野川の河口へ。", "About 10 minutes’ walk north-west. Walk the brewery lanes down to the mouth of the Ono River."),
                 time=(VIS, "11:40〜12:20", "11:40–12:20")),
        karakuri=dict(pre=T("大野の町から北へ歩いて10分ほど。", "About 10 minutes’ walk north of the old town."),
                      time=(VIS, "12:30〜13:30", "12:30–13:30")),
        kojipark=dict(pre=T("記念館から南へ歩いて10分ほど。14:00の無料ツアーに参加して、そのあとこめトはなでひと休み（イートインは16:00まで）。",
                            "About 10 minutes’ walk south. Join the free 14:00 tour, then rest at KOME to HANA (eat-in until 16:00)."),
                      time=(VIS, "13:40〜15:30", "13:40–15:30")),
        minato=dict(pre=T("糀パークから港沿いに歩いて12分ほど。冬は日の入りを見てから、平日は17:05、土日祝は16:40のバスで。",
                          "About 12 minutes’ walk along the harbour. In winter watch the sunset, then take the 17:05 bus (16:40 at weekends)."),
                    time=(VIS, "15:45〜17:00", "15:45–17:00")),
        uogashi=dict(pre=T("平日は17:05のバスで西念西17:23着、土日祝は16:40のバスで16:58着。歩いて5分。",
                           "Weekdays: the 17:05 bus reaches Sainen-nishi at 17:23; weekends: the 16:40 arrives 16:58. Then 5 minutes on foot."),
                     time=(VIS, "17:30〜（土日祝17:05〜）", "From 17:30 (weekends from 17:05)")),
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
    if b.get("verified") is False:
        info["verified"] = False
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b.get("links", [BUS]), notices=[], info=info, photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


N = {k: i for i, k in enumerate(COURSE["order"], 1)}
data = {
    "id": "kanazawa-port", "course": "late",
    "_note": "金沢港と大野の醤油の町（金沢駅のまわりのホテルから。kanazawa-port/ のページ専用。形は eizan-line.json と同じ）。1コース。"
             "写真はオーナーの写真と Wikimedia Commons（一覧は scripts/kanazawa_port_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
             "このファイルは scripts/build_kanazawa_port_data.py で作る（直接直さない）。",
    "sections": [{"first": N[a], "last": N[b], "area": area, "title": title} for a, b, area, title in COURSE["sections"]],
    "focus": {"first": 2, "last": N["minato"]},
    "photoBase": "../images/kanazawa-port/", "sources": SOURCES,
    "spots": [spot(i, k) for i, k in enumerate(COURSE["order"], 1)],
}
with open(f"{R}/data/routes/kanazawa-port.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote kanazawa-port.json", [(s["no"], s["id"]) for s in data["spots"]])
