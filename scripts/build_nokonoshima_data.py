#!/usr/bin/env python3
"""福岡 能古島の1日（nokonoshima）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_nokonoshima_data.py   （そのあと python3 scripts/sync_nokonoshima.py）
- data/routes/nokonoshima.json … 地下鉄で室見→愛宕神社（街と博多湾の眺め）→バスで姪浜渡船場→小戸公園→12:15のフェリー→能古島の港（能古博物館）→島のバス→のこのしまアイランドパーク→17:00の船で姪浜（冬は船の上で日の入り）（5か所）
- 2026-11-30 に福岡市内の1日（fukuoka-city）の「能古島へ渡る」コース（fukuoka-city-noko.json）を、別のマップに分けたもの。
  共通の部品（T・gm・row・build など）は scripts/build_fukuoka_city_data.py にある。前の fukuoka-city/?course=early のリンクは、sync_fukuoka_city.py がここへ転送する
- 早朝のコースは作っていない（ひどく混む場所がなく、島のバスとフェリーの時刻に合わせる1日のため）
- 文章は中立に（オーナーの体験の話は書かない）。文章・料金・時刻・出典はこのファイルの中（データを直接直さない）
- 写真：すべて Wikimedia Commons（<id>-w<番号>.jpg、scripts/nokonoshima_web_photos.json）。オーナーの写真はまだない
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_fukuoka_city_data import T, gm, link, row, notice, q, web_photos, sources, build, SUN, SUN_SOURCES, SUBWAY_SOURCES, DEP, VIS, D1, D2

MID = "nokonoshima"
W, w = web_photos(MID)
PHOTOS = {
    "atago": [w("atago", 1), w("atago", 4), w("atago", 3), w("atago", 2), w("atago", 5)],
    "odo": [w("odo", 1), w("odo", 4), w("odo", 3), w("odo", 5), w("odo", 2)],
    "meino": W("meino"),
    "nokoport": [w("nokoport", 1), w("nokoport", 3), w("nokoport", 4), w("nokoport", 2), w("nokoport", 5)],
    "noko": [w("noko", 2), w("noko", 1), w("noko", 3), w("noko", 4), w("noko", 5), w("noko", 6)],
}

U = dict(
    atago="https://atagojinja.com/", atago_acc="https://atagojinja.com/access/", atago_cr="https://www.crossroadfukuoka.jp/spot/12516",
    odo="http://www.kankyo-k.co.jp/odopark/access.htm",
    ferry="https://www.city.fukuoka.lg.jp/kowan/kyakusen/hakata-port/hyo.html",
    nokomus="https://bunkazai.city.fukuoka.lg.jp/cultural_properties/detail/31",
    noko_access="https://nokonoshima.com/access", noko_info="https://nokonoshima.com/info", noko_poster="https://nokonoshima.com/access_poster",
    noko_sakimori="https://nokonoshima.com/restaurant_and_cafe/sakimori", noko_udon="https://nokonoshima.com/restaurant_and_cafe/kochan_udon",
    noko_flowers="https://nokonoshima.com/flowers", noko_en="https://nokonoshima.com/en",
)
SOURCES = sources([
    ("天神→室見（地下鉄） 平日", q("天神", "室見", D1, "09:30"), "9:31→9:42、9:34→9:45、260円"),
    ("天神→室見（地下鉄） 土曜", q("天神", "室見", D2, "09:30"), "9:33→9:44、9:38→9:49、260円"),
    ("博多→室見（地下鉄） 平日", q("博多", "室見", D1, "09:20"), "9:22→9:39、9:25→9:42、300円"),
    ("鷲尾愛宕神社 公式", U["atago"], "「日本三大愛宕 鷲尾愛宕神社」"),
    ("鷲尾愛宕神社 アクセス", U["atago_acc"], "室見駅1番出口から室見橋を渡ると看板、看板から徒歩約15〜20分。3ルートとも急坂"),
    ("愛宕神社（クロスロードふくおか）", U["atago_cr"], "室見駅から徒歩約15〜25分、無料。福岡タワーなど街を見渡す"),
    ("愛宕下→能古渡船場 平日", q("愛宕下/西鉄バス", "能古渡船場/西鉄バス", D1, "10:45"), "西鉄バス9番 10:49→11:02、210円"),
    ("愛宕下→能古渡船場 土曜", q("愛宕下/西鉄バス", "能古渡船場/西鉄バス", D2, "10:45"), "西鉄バス9番 10:47→10:59、210円"),
    ("小戸公園（指定管理者 環境開発）", U["odo"], "開園 4〜9月 9:00〜19:00、10〜3月 9:00〜17:00。休園 12/29〜1/3。地下鉄姪浜駅から徒歩25分"),
    ("福岡市営渡船 時刻表・運賃", U["ferry"], "2026年11月19日更新。能古〜姪浜は10分。姪浜発 9:15・10:15・11:15・12:15…（毎時15分）、17:15・17:45・18:15・18:45・19:45・20:30・21:00・22:00。能古発 13:00・14:00・15:00・16:00・17:00・17:30・18:00・18:30・19:30…。大人230円。運航状況は市営渡船のInstagramか姪浜旅客待合所 092-881-8709"),
    ("能古博物館（福岡市の文化財）", U["nokomus"], "2月下旬〜12月中旬の金・土・日曜日、祝日開館。10時〜17時（入館は16時30分まで）。有料。能古島の南端、渡船場の山手"),
    ("のこのしまアイランドパーク 行きかた", U["noko_access"], "渡船場前→アイランドパーク 7:57・8:45・9:39・10:35・11:32・13:00・13:46・14:39・15:39・16:39（13分）。アイランドパーク発 8:20・9:14・10:08・11:07・12:35・13:21・14:14・15:14・16:14・17:28。＊の18:05・18:35は日祝のみ（12/1からの冬季を除く）。2025年10月1日改正。券売機は現金とキャッシュレス、5か国語"),
    ("のこのしまアイランドパーク ポスター用ページ", U["noko_poster"], "島のバス 大人260円"),
    ("のこのしまアイランドパーク 利用案内", U["noko_info"], "平日（月〜土）9:00〜17:30、日祝9:00〜18:30（冬季は日祝も17:30まで）、年中無休。入園料 大人1,500円・小中学生800円・幼児500円"),
    ("レストラン防人", U["noko_sakimori"], "月〜土 11:00〜17:30（オーダーストップ16:30）、日祝（冬季を除く）11:00〜18:30（OS17:30）。現金・PayPay・クレジットカード"),
    ("耕ちゃんうどん", U["noko_udon"], "12月1日〜2月28日は休み。期間中はレストラン防人でうどんのメニュー（一部を除く）"),
    ("アイランドパーク 季節の花", U["noko_flowers"], "春：菜の花・サクラ・チューリップ・ポピーなど。夏：ひまわり・あじさいなど。秋：コスモス・紅葉など。冬：梅・日本水仙・椿・サザンカ・寒緋桜など"),
    ("能古渡船場→天神 平日", q("能古渡船場/西鉄バス", "天神", D1, "17:12"), "17:15（バス）→姪浜駅→地下鉄→天神17:46、510円。17:16の直通バス→天神17:56、430円"),
    ("能古渡船場→天神 土曜", q("能古渡船場/西鉄バス", "天神", D2, "17:12"), "17:13→天神17:45、510円。17:20→17:55、490円"),
] + SUBWAY_SOURCES + SUN_SOURCES)

N_FERRY = notice(
    "フェリーの運航状況", "Is the ferry running?",
    "天気の悪い日は、出る前に運航状況を確かめてください。福岡市のページでは、市営渡船のInstagramか姪浜旅客待合所（092-881-8709）で確かめるよう案内しています。",
    "On a stormy day, check before you go. Fukuoka City points to the city ferry’s Instagram, or call the Meinohama terminal (092-881-8709).",
    U["ferry"])
N_UDON = notice(
    "冬は「耕ちゃんうどん」がお休み", "The udon shop closes in winter",
    "島の名物、能古うどんの店「耕ちゃんうどん」は12月1日〜2月28日はお休み。そのあいだは丘の上のレストラン防人で、うどんのメニュー（一部をのぞく）を出しています。",
    "Kochan Udon, the park’s Noko-udon shop, closes from 1 December to 28 February. During that time Restaurant Sakimori serves most of its udon menu.",
    U["noko_udon"], start="2026-11-20", to="2027-02-28")
N_MUS = notice(
    "能古博物館は12月中旬から2月下旬まで休み", "Noko Museum closed mid-December to late February",
    "能古博物館が開くのは2月下旬〜12月中旬の金・土・日曜と祝日です（福岡市の文化財のページ）。",
    "The Noko Museum opens on Fridays, weekends and holidays from late February to mid-December (Fukuoka City cultural property page).",
    U["nokomus"], start="2026-12-10", to="2027-02-28")

S = dict(
    atago=dict(
        name=T("愛宕神社（あたごじんじゃ）", "Atago Shrine"), kind=T("丘の上の神社・街の眺め", "Hilltop shrine / city view"),
        caution=T("急な坂と石段。歩きやすい靴で", "Steep slopes and steps; wear good shoes"),
        blurb=T("福岡タワーと博多湾、これから渡る能古島まで見下ろす丘の上の神社。",
                "A hilltop shrine looking down on Fukuoka Tower, Hakata Bay and Nokonoshima, the island you are about to visit."),
        lat=33.58563, lng=130.33484,
        body=T("室見川の河口の丘の上にある神社で、正式な名前は「鷲尾愛宕神社（わしおあたごじんじゃ）」。日本三大愛宕のひとつとされています（神社の公式サイト）。境内の端から、福岡タワーとももちの街、博多湾と能古島が見渡せます。夜景の名所としても知られています（写真5枚目）。\n\n"
               "室見駅の1番出口を出て室見橋を渡ると案内の看板があり、そこから歩いて15〜20分。上りの道は3つありますが、どれも急な坂です（公式サイト）。",
               "Its full name is Washio Atago Shrine, on a hill at the mouth of the Muromi River, counted as one of Japan’s three great Atago shrines (shrine website). From the edge of the grounds you see Fukuoka Tower and Momochi, Hakata Bay and Nokonoshima. It is a well-known night-view spot too (photo 5).\n\n"
               "From Muromi Station exit 1, cross Muromi Bridge to the sign; from there it is a 15–20 minute walk. All three paths up are steep (official site)."),
        gmaps=[gm("鷲尾愛宕神社", "Atago Shrine", 33.58563, 130.33484, "鷲尾愛宕神社"),
               gm("地下鉄 室見駅", "Muromi Station", 33.58064, 130.34002, "室見駅")],
        links=[link("official", "鷲尾愛宕神社 アクセス", "Atago Shrine access (official, Japanese)", U["atago_acc"]),
               link("info", "愛宕神社（福岡県の観光サイト）", "Atago Shrine (Fukuoka tourism site)", U["atago_cr"], "https://www.crossroadfukuoka.jp/en/spot/12516")],
        rows=[row("fee", "無料", "Free"), row("train", "地下鉄 天神→室見 11分・260円", "Subway Tenjin → Muromi 11 min, ¥260")],
        tip=T("行き方は神社の公式サイト、眺めと料金は福岡県の観光サイト、地下鉄は乗換案内（2026年12月3日・5日）で確認しました。",
              "Access from the shrine’s website; view and fee from the prefecture’s tourism site; subway from a route planner for 3 and 5 December 2026.")),

    odo=dict(
        name=T("小戸公園（おどこうえん）", "Odo Park"), kind=T("海辺の公園", "Seaside park"),
        blurb=T("博多湾に面した芝生と砂浜の公園。正面に能古島、となりにヨットハーバー。", "Lawns and a sandy beach on Hakata Bay, with Nokonoshima straight ahead and a yacht harbour next door."),
        lat=33.59315, lng=130.31461,
        body=T("姪浜の渡船場から西へ歩いて20分ほど、博多湾に面した公園です。松林の岬と砂浜、広い芝生があり、正面の海に能古島が浮かびます。となりはヨットの並ぶヨットハーバー。フェリーに乗る前に、島を外から眺めておくのにちょうどいい場所です。\n\n"
               "開園は10〜3月 9:00〜17:00、4〜9月 9:00〜19:00。12月29日〜1月3日は休み。地下鉄の姪浜駅からは歩いて25分ほどです。",
               "About 20 minutes’ walk west of the Meinohama ferry terminal, a park on Hakata Bay with a pine-covered headland, a sandy beach and wide lawns, and Nokonoshima floating straight ahead. A yacht harbour lies next door. A good place to see the island from outside before you board.\n\n"
               "Open 9:00–17:00 from October to March, 9:00–19:00 from April to September; closed 29 Dec–3 Jan. About 25 minutes’ walk from Meinohama subway station."),
        gmaps=[gm("小戸公園", "Odo Park", 33.59315, 130.31461, "小戸公園 福岡")],
        links=[link("official", "小戸公園（公式）", "Odo Park (official, Japanese)", U["odo"])],
        rows=[row("hours", "10〜3月 9:00〜17:00、4〜9月 9:00〜19:00。12/29〜1/3休み", "Oct–Mar 9:00–17:00, Apr–Sep 9:00–19:00; closed 29 Dec–3 Jan"), row("fee", "無料", "Free")],
        tip=T("開園時間と休みは小戸公園の公式サイト（管理者：環境開発）で確認しました。", "Hours and closing days from the park’s official site.")),

    meino=dict(
        name=T("姪浜渡船場（めいのはまとせんば）", "Meinohama ferry terminal"), kind=T("フェリー乗り場", "Ferry terminal"),
        blurb=T("能古島（のこのしま）へのフェリーは毎時15分発、島まで10分、片道230円。",
                "Ferries to Nokonoshima leave at quarter past each hour: 10 minutes, ¥230 one way."),
        lat=33.59722, lng=130.32742,
        body=T("乗船券は、姪浜旅客待合所に入って右手奥の券売機で（現金とキャッシュレス、5か国語の表示）。改札は券売機のそばです。\n\n"
               "姪浜発は 9:15・10:15・11:15・12:15…と毎時15分、能古島からの帰りは 13:00・14:00・15:00・16:00・17:00…と毎時0分（17時台からは30分ごとの時間帯も）。片道大人230円。\n\n"
               "船からは、福岡タワーやドームの並ぶ街の海側が見えます。",
               "Buy your ticket from the machines at the back right of the Meinohama passenger terminal (cash and cashless, five languages). The gate is next to the machines.\n\n"
               "Ferries leave Meinohama at quarter past each hour (9:15, 10:15, 11:15, 12:15 …) and leave the island on the hour (13:00, 14:00, 15:00, 16:00, 17:00 …; some half-hourly in the evening). ¥230 one way.\n\n"
               "From the boat you see the city’s waterfront, with Fukuoka Tower and the dome."),
        gmaps=[gm("姪浜旅客待合所", "Meinohama ferry terminal", 33.59722, 130.32742, "姪浜旅客待合所")],
        links=[link("timetable", "福岡市営渡船 時刻表・運賃", "City ferry timetable and fares (Japanese)", U["ferry"]),
               link("official", "のこのしまアイランドパーク 行きかた", "Getting to Nokonoshima Island Park", U["noko_access"], U["noko_en"])],
        rows=[row("ferry", "姪浜発 毎時15分（9:15・10:15・11:15・12:15…）、能古発 毎時0分（13:00…16:00・17:00・17:30…）、10分", "From Meinohama at :15 past each hour; from Noko on the hour (and half-hourly in the evening); 10 minutes"),
              row("fee", "片道 大人230円", "¥230 one way")],
        tip=T("渡船は福岡市のページ（2026年11月19日更新）、券売機はアイランドパークの公式サイトで確認しました。",
              "Ferry times from Fukuoka City (updated 19 November 2026); ticket machines from the Island Park website.")),

    nokoport=dict(
        name=T("能古島の港と能古博物館", "Nokonoshima port and the Noko Museum"), kind=T("島の港・集落", "Island port / village"),
        blurb=T("船が着く島の南の港。山手には、島の歴史の博物館（金・土・日と祝日）。", "The island’s southern port; above it, a small museum of island history (Fridays, weekends and holidays)."),
        lat=33.61199, lng=130.3107,
        body=T("フェリーが着くのは島の南の港。漁船と古い家の並ぶ港の前から、海の向こうに福岡の街が見えます。島のバスが出るまでの時間に、港のまわりを歩いてみてください。\n\n"
               "港の山手の「能古博物館」は、2月下旬〜12月中旬の金・土・日曜と祝日だけ開く小さな博物館です（10:00〜17:00、入館16:30まで、有料。料金は公式では確かめられませんでした）。",
               "The ferry docks at the island’s southern port. From the harbour, with its fishing boats and old houses, the city of Fukuoka lies across the water. Walk around the port while you wait for the island bus.\n\n"
               "Above the port, the small Noko Museum opens only on Fridays, weekends and holidays from late February to mid-December (10:00–17:00, last entry 16:30; there is a fee, amount not confirmed officially)."),
        gmaps=[gm("能古渡船場（能古島側）", "Noko ferry pier (island side)", 33.61199, 130.3107, "能古渡船場 能古島"),
               gm("能古博物館", "Noko Museum", 33.61419, 130.30805, "能古博物館")],
        links=[link("official", "能古博物館（福岡市の文化財）", "Noko Museum (Fukuoka City, Japanese)", U["nokomus"])],
        rows=[row("hours", "能古博物館 2月下旬〜12月中旬の金・土・日・祝 10:00〜17:00（入館16:30まで）", "Noko Museum: Fri, weekends and holidays, late Feb–mid Dec, 10:00–17:00 (last entry 16:30)")],
        tip=T("能古博物館は福岡市の文化財のページで確認しました。", "Noko Museum details from Fukuoka City’s cultural property page.")),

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
              row("bus", "島のバス 渡船場前→アイランドパーク 11:32・13:00・13:46…／アイランドパーク発 14:14・15:14・16:14・17:28、大人260円", "Island bus port → park 11:32, 13:00, 13:46 … / park → port 14:14, 15:14, 16:14, 17:28; ¥260"),
              SUN],
        tip=T("時間・料金・バスはアイランドパークの公式サイト（バスは2025年10月1日改正の時刻）、フェリーは福岡市のページ、帰りのバスは乗換案内（2026年12月3日・5日）で確認しました。",
              "Hours, prices and buses from the Island Park’s official site (bus timetable revised 1 October 2025); ferries from Fukuoka City; buses back from a route planner for 3 and 5 December 2026.")),
)

C = dict(
    file="nokonoshima.json", course="late",
    order=["atago", "odo", "meino", "nokoport", "noko"],
    spots=dict(
        atago=dict(
            pre=T("丘の上の神社から、これから渡る島を見下ろして、海辺の公園から島を眺め、フェリーで10分。博多湾に浮かぶ能古島（のこのしま）の丘の上の花畑で、海を見ながらお昼。帰りは17:00の船で、冬なら船の上で日が沈みます。\n\n"
                  "天神から地下鉄空港線で室見へ（平日9:31→9:42、土曜9:33→9:44、260円）。博多駅からは平日9:22→9:39（300円）。1番出口から室見橋を渡り、坂を上って15〜20分。",
                  "Look down on the island from a hilltop shrine, see it again from a seaside park, then cross on a 10-minute ferry. Lunch with a sea view among the flower fields on the hill of Nokonoshima in Hakata Bay. Back on the 17:00 ferry; in winter the sun sets while you are on the water.\n\n"
                  "From Tenjin, the Kuko subway line to Muromi (weekdays 9:31 → 9:42, Saturdays 9:33 → 9:44, ¥260); from Hakata, weekdays 9:22 → 9:39 (¥300). From exit 1, cross Muromi Bridge and walk uphill for 15–20 minutes."),
            notices=[N_FERRY], time=(DEP, "9:31（天神）", "9:31 (Tenjin)")),
        odo=dict(pre=T("愛宕神社の下の「愛宕下」バス停から西鉄バス9番で「能古渡船場」へ（平日10:49→11:02、土曜10:47→10:59、210円）。渡船場から西へ歩いて20分ほど。",
                       "From the Atago-shita stop below the shrine, Nishitetsu bus 9 to Noko Tosenba (weekdays 10:49 → 11:02, Saturdays 10:47 → 10:59, ¥210). Then about 20 minutes’ walk west."),
                 time=(VIS, "11:25〜11:50", "11:25–11:50")),
        meino=dict(pre=T("公園から渡船場へ歩いて戻り（20分ほど）、12:15のフェリーで能古島へ（12:25着）。", "Walk back to the terminal (about 20 minutes) and take the 12:15 ferry to Nokonoshima (12:25)."),
                   notices=[N_FERRY], time=(DEP, "12:15", "12:15")),
        nokoport=dict(pre=T("13:00の島のバスまで、港のまわりを歩きます。", "Walk around the port until the 13:00 island bus."),
                      notices=[N_MUS], time=(VIS, "12:25〜13:00", "12:25–13:00")),
        noko=dict(pre=T("13:00のバスでアイランドパークへ（13:13着）。お昼にして、花畑と海を見て回ります。16:14のバスで港へ（16:27着）、17:00のフェリーで姪浜へ（17:10着）。12月は17:10ごろが日の入りで、ちょうど船の上です。\n\n"
                        "姪浜から天神へは、渡船場前のバス（平日17:15、土曜17:13）で姪浜駅へ出て地下鉄（天神17:46ごろ着、合わせて510円）、または天神行きの直通バス（平日17:16→17:56、430円）。晩ごはんは天神や中洲の屋台で。",
                        "Take the 13:00 bus to the park (13:13). Have lunch, then wander the flower fields and sea views. The 16:14 bus back to the port (16:27) and the 17:00 ferry to Meinohama (17:10). In December the sun sets around 17:10, just as you cross.\n\n"
                        "From Meinohama to Tenjin, take the bus from the terminal (weekdays 17:15, Saturdays 17:13) to Meinohama Station and the subway (Tenjin around 17:46, ¥510 in all), or the direct bus to Tenjin (weekdays 17:16 → 17:56, ¥430). Dinner at the yatai in Tenjin or Nakasu."),
                    notices=[N_UDON], time=(VIS, "13:15〜16:14（帰りの船は17:00）", "13:15–16:14 (ferry back at 17:00)")),
    ),
)


def sections(N):
    return [{"first": 1, "last": N["meino"], "area": T("室見・姪浜", "Muromi / Meinohama"), "title": T("丘の上と海辺から、島を眺める", "The island seen from a hill and a beach")},
            {"first": N["nokoport"], "last": N["noko"], "area": T("能古島", "Nokonoshima"), "title": T("フェリーで10分、島の港と丘の花畑", "Ten minutes by ferry: the port and the flower fields")}]


def hints(N, h, ns):
    return [
        h("meino", {"none": ns("odo")},
          "小戸公園に寄らない日は、バスを降りたらそのまま11:15のフェリーへ（11:25着）。島のバス11:32でアイランドパークへ行けます。",
          "Skipping Odo Park? Take the 11:15 ferry straight away (11:25) and the 11:32 island bus to the park."),
        h("noko", {"none": ns("nokoport")},
          "港を歩かない日は、渡船場前のバス停でそのまま13:00のバスを待ちます。",
          "Not walking around the port? Wait at the stop for the 13:00 bus."),
    ]


build(MID, "build_nokonoshima_data.py", C, S, PHOTOS, SOURCES, sections, hints, fixed=("atago", "meino", "noko"),
      note="福岡 能古島の1日（nokonoshima/ のページ専用。形は eizan-line.json と同じ）。天神9:31→室見→愛宕神社→バス9番→小戸公園→姪浜12:15のフェリー→能古島の港→島のバス13:00→アイランドパーク→16:14のバス→17:00のフェリー。",
      photo_note="写真は images/nokonoshima/（すべて Wikimedia Commons、一覧は scripts/nokonoshima_web_photos.json）。")
