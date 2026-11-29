#!/usr/bin/env python3
"""松江の城下町と宍道湖の夕日（matsue-city）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_matsue_city_data.py   （そのあと python3 scripts/sync_matsue_city.py）
- data/routes/matsue-city.json        … winter＝10〜2月（日の入り16:55〜18:00）。レイクライン9:00→松江城→興雲閣→堀川めぐり→塩見縄手でお昼→明々庵→京店→宍道湖の夕日
- data/routes/matsue-city-summer.json … summer＝3〜9月（日の入り18:00〜19:30）。午後に時間があるので、堀川めぐりを夕方に回し、ホテルでひと休みしてから夕日へ
  （どちらも「選んで回る」で開く。喫茶きはる（松江歴史館）は選んだときだけ）
- 起点は松江駅のまわりのホテル。9〜10時に出る。コースの名前は日の入りの時刻で分けている（堀川めぐり・県立美術館・レイクラインの夕日便も同じ月で切り替わる）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 写真：オーナーの写真は images/matsue-city/<スポットのid>-<番号>.jpg（写真アプリから。2024-09-09。matsue/img の写真をそのまま使ったものと、新しく書き出したもの）。
  堀川めぐりの船・小泉八雲旧居・明々庵・喫茶きはる・宍道湖の夕日は Wikimedia Commons も（<id>-w<番号>.jpg。一覧は scripts/matsue_city_web_photos.json）
- 体験の話（行った・食べた）は書かず、おすすめとして中立に書く（2026-11-30 オーナーの決まり）。お店の名前は公式で時間を確かめられたものだけ
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "matsue-city"
IMG = f"{R}/images/{ID}"
CHECKED = "2026-11-30"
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


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/matsue_city_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, *ns: [f"{sid}-{n}.jpg" for n in ns]
PHOTOS = dict(
    eki=own("eki", 1),
    castle=own("castle", 1, 2, 3, 4, 5, 6, 7),
    kounkaku=own("kounkaku", 1, 2, 3, 4, 5),
    horikawa=W("horikawa")[:1] + own("horikawa", 1) + W("horikawa")[1:2] + own("horikawa", 2) + W("horikawa")[2:] + own("horikawa", 3),
    shiomi=own("shiomi", 1, 2, 3) + W("shiomi") + own("shiomi", 4, 5),
    meimeian=W("meimeian"),
    kiharu=W("kiharu"),
    kyomise=own("kyomise", 1, 2, 3, 4),
    shinjiko=W("shinjiko")[:1] + own("shinjiko", 1, 2) + W("shinjiko")[1:2] + own("shinjiko", 5, 6) + W("shinjiko")[2:] + own("shinjiko", 3, 4),
)

U = dict(
    castle="https://www.matsue-castle.jp/userguide/index",
    city_fee="https://www.city.matsue.lg.jp/kanko_bunka_sports/rekishi_bunkazai/21766.html",
    repair="https://www.city.matsue.lg.jp/material/files/group/34/20260530_kifunogonegai.pdf",
    kounkaku="https://www.matsue-castle.jp/kounkaku/",
    hori_price="https://www.matsue-horikawameguri.jp/price/",
    hori_course="https://www.matsue-horikawameguri.jp/course/",
    hori_faq="https://www.matsue-horikawameguri.jp/faq/",
    hori_about="https://www.matsue-horikawameguri.jp/about/",
    buke="https://www.matsue-bukeyashiki.jp/price/",
    hearn="https://www.hearn-museum-matsue.jp/userguide.html",
    meimeian="https://www.meimeian.jp/",
    kiharu="https://matsu-reki.jp/kiharu/",
    reki="https://www.matsu-reki.jp/",
    art="https://www.shimane-art-museum.jp/visit/",
    lake="https://matsue-bus.jp/lakeline",
    lake_reg="https://matsue-bus.jp/wp-content/uploads/2026/11/Lakeline-Regular-English.pdf",
    lake_yome="https://matsue-bus.jp/wp-content/uploads/2024/11/Lakeline1001-yome-english.pdf",
    lake_pass="https://matsue-bus.jp/otoku",
    sunset_km="https://www.kankou-matsue.jp/omoshiro/sunset/266",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s3312.html",
    sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s3306.html",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("松江城 ご利用案内（公式）", U["castle"], "天守 4/1〜9/30 8:30〜18:00（受付17:30）、10/1〜3/31 8:30〜17:00（受付16:30）。本丸 4〜9月 8:00〜18:30、10〜3月 8:00〜17:30。大人1,200円・小中学生無料、年中無休。3館共通Webチケット 大人1,760円（10日間有効）"),
    ("松江城などの料金改定（松江市、2026年6月30日更新）", U["city_fee"], "令和8年7月1日から料金改定、小・中学生は無料"),
    ("松江城の令和の大修理（松江市の寄附のお願い、2026年5月）", U["repair"], "令和9年6月から大修理に着手する予定"),
    ("興雲閣（公式）", U["kounkaku"], "4/1〜9/30 8:30〜18:00（最終入館17:45）、10/1〜3/31 8:30〜17:00（同16:45）、年中無休、無料。カフェあり（電話0852-61-5001）。2階大広間は貸切で見られない場合あり"),
    ("堀川めぐり 料金・時刻表（公式）", U["hori_price"], "3〜9月 9:00〜17:00、10〜2月 9:00〜16:00。ふれあい広場20〜30分間隔、大手前広場15〜20分間隔、カラコロ広場は定期便なし。遊覧約50分。一日乗船券 大人2,000円・中高生1,600円・小学生1,000円。受付は終了10分前まで、出航5分前に待合室へ。現金ほかキャッシュレス可"),
    ("堀川めぐり コース（公式）", U["hori_course"], "全長約3.7km・約50分。屋根が下がる橋は4つ（うべや橋・甲部橋・新米子橋・普門院橋）"),
    ("堀川めぐり よくある質問（公式）", U["hori_faq"], "予約は10名以上。飲食物の持ち込みは原則禁止（ふたつきの飲み物は可）。外国人割引なし"),
    ("堀川めぐり とは（公式）", U["hori_about"], "靴を脱いで乗る。17の橋。冬はこたつ船"),
    ("武家屋敷 開館時間・料金（公式）", U["buke"], "4/1〜9/30 9:00〜18:00（受付17:30）、10/1〜3/31 9:00〜17:00（受付16:30）、年中無休。大人400円"),
    ("小泉八雲記念館 ご利用案内（公式）", U["hearn"], "4〜9月 9:00〜18:00（受付17:30）、10〜3月 9:00〜17:00（受付16:30）、年中無休（年数回休館）。大人600円、旧居との2館共通券800円"),
    ("明々庵（公式）", U["meimeian"], "4〜9月 9:00〜18:00（呈茶9:50〜16:30）、10〜3月 9:00〜17:00（呈茶9:50〜16:00）。大人600円。抹茶（不昧公好みの干菓子2種付き）600円。2026/12/1〜2027/2/10 庭園内の腰掛待合が工事（営業は通常どおり）"),
    ("喫茶きはる（松江歴史館）", U["kiharu"], "入場無料のエリア。2026年4月1日から 平日10:00〜17:00（LO16:30）、土日祝9:30〜17:00（LO16:30）。月曜休み（祝日なら翌平日）。きはる特製わらび餅・かのこ（数量限定）"),
    ("松江歴史館（公式）", U["reki"], "休館日 月曜（祝日なら翌平日）、12/29〜1/1。年末年始休館 2026/12/28〜2027/1/1"),
    ("島根県立美術館 来館案内（公式）", U["art"], "10〜2月 10:00〜18:30、3〜9月 10:00〜日没後30分。火曜・12/28〜1/1休み"),
    ("ぐるっと松江レイクライン（松江市交通局）", U["lake"], "1回250円、1日乗車券700円（令和8年4月1日改定）。現金・ICOCAなど交通系IC可。1日乗車券は車内で売らない（JR松江駅のおみやげ楽市シャミネ松江店・松江しんじ湖温泉駅売店、デジタルはtabiwa by WESTER）"),
    ("レイクライン 通常ルート時刻表（2024年10月1日改正）", U["lake_reg"], "JR松江駅7番のりば 9:00〜15:30の毎時0・30分発、16:00・16:30は3〜9月、17:00は5〜8月。松江城（大手前）+10分、大手前堀川遊覧船乗場+13分、小泉八雲記念館前+16分、堀川遊覧船乗場+17分、松江しんじ湖温泉駅+25分、カラコロ工房+32分、県立美術館+40分、松江駅着+48分"),
    ("レイクライン 嫁ヶ島ルート（夕日の便、2024年10月1日改正）", U["lake_yome"], "10月 16:00・16:30・17:10、11〜1月 16:00・16:30、2月 16:00・16:30・17:10、3・4・9月 17:00・17:30・18:10、5〜8月 17:30・18:00・18:40 にJR松江駅発。冬の16:00発は県立美術館16:35・嫁ヶ島夕日公園16:44・松江駅16:58、16:30発は県立美術館17:06・嫁ヶ島17:16・松江駅17:30"),
    ("日の入り 松江 2026年12月（国立天文台）", U["sun_dec"], "12/1 16:55、12/15 16:56、12/31 17:05"),
    ("日の入り 松江 2027年（国立天文台、各月）", U["sun_jun"], "1/1 17:05、2/1 17:35、3/1 18:03、4/1 18:29、5/1 18:54、6/1 19:17、6/15 19:25、7/1 19:27、8/1 19:12、9/1 18:36、10/1 17:53、11/1 17:14"),
]]

LAKE = link("timetable", "レイクライン（時刻・運賃）", "Lake Line bus (times and fares)", U["lake"])
SUN_W = ("日の入り（松江、国立天文台）：10月1日17:53・10月15日17:34・11月1日17:14・11月15日17:02・12月1日16:55・12月15日16:56・1月1日17:05・1月15日17:18・2月1日17:35・2月15日17:49",
         "Sunset in Matsue (National Astronomical Observatory): 1 Oct 17:53, 15 Oct 17:34, 1 Nov 17:14, 15 Nov 17:02, 1 Dec 16:55, 15 Dec 16:56, 1 Jan 17:05, 15 Jan 17:18, 1 Feb 17:35, 15 Feb 17:49")
SUN_S = ("日の入り（松江、国立天文台）：3月1日18:03・3月15日18:15・4月1日18:29・4月15日18:40・5月1日18:54・5月15日19:05・6月1日19:17・6月15日19:25・7月1日19:27・7月15日19:24・8月1日19:12・8月15日18:58・9月1日18:36・9月15日18:16",
         "Sunset in Matsue (National Astronomical Observatory): 1 Mar 18:03, 15 Mar 18:15, 1 Apr 18:29, 15 Apr 18:40, 1 May 18:54, 15 May 19:05, 1 Jun 19:17, 15 Jun 19:25, 1 Jul 19:27, 15 Jul 19:24, 1 Aug 19:12, 15 Aug 18:58, 1 Sep 18:36, 15 Sep 18:16")

N_REPAIR = notice(
    "2027年6月から天守の大修理", "Major keep repairs from June 2027",
    "松江市の資料では、2027年6月から天守の「令和の大修理」を始める予定です。工事のあいだ天守に上れるかどうかは、行く前に公式サイトで確かめてください（要確認）。",
    "According to Matsue City, the major “Reiwa” repairs of the keep are due to start in June 2027. Check the official website before you go to see whether you can climb the keep during the work.",
    U["castle"], start="2027-04-01", to="2031-03-31")
N_REKI_NY = notice(
    "年末年始は休み", "Closed over New Year",
    "松江歴史館（喫茶きはるも）は2026年12月28日〜2027年1月1日が休みです。",
    "The Matsue History Museum, including Kiharu, is closed from 28 December 2026 to 1 January 2027.",
    U["reki"], start="2026-12-01", to="2027-01-01")
N_ART_NY = notice(
    "美術館は12月28日〜1月1日が休み", "Art museum closed 28 Dec – 1 Jan",
    "湖岸の芝生にはいつでも出られますが、県立美術館の建物（ガラス越しに見られるロビー）は12月28日〜1月1日と毎週火曜が休みです。",
    "The lakeside lawn is always open, but the museum building (with its glass lobby) is closed 28 December – 1 January and every Tuesday.",
    U["art"], start="2026-12-15", to="2027-01-01")
N_MEIMEI = notice(
    "庭の一部が工事中", "Part of the garden under works",
    "2026年12月1日〜2027年2月10日（予定）は、庭の中の腰掛待合が工事中です。お茶はふだんどおりいただけます（公式サイト）。",
    "From 1 December 2026 to 10 February 2027 (planned), the waiting bench in the garden is under repair. Tea is served as usual (official site).",
    U["meimeian"], start="2026-11-30", to="2027-02-10")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    eki=dict(
        name=T("JR松江駅（出発）とレイクライン", "JR Matsue Station (start) and the Lake Line bus"),
        kind=T("駅・観光の循環バス", "Station and sightseeing loop bus"),
        blurb=T("お城の町へは、レトロな見た目の循環バス「ぐるっと松江レイクライン」で10分。駅から歩いても30分ほどです。",
                "The retro-looking Lake Line loop bus takes 10 minutes to the castle. On foot it is about 30 minutes from the station."),
        lat=35.46420, lng=133.06290,
        body=T("・レイクラインは駅前の7番のりばから。9:00〜15:30は毎時0分と30分に出ます（3〜9月は16:00・16:30発、5〜8月は17:00発も）。松江城（大手前）まで10分、小泉八雲記念館前まで16分、堀川遊覧船乗場（ふれあい広場）まで17分。1周約50分で駅に戻ります。\n"
               "・運賃は1回250円、レイクライン1日乗車券700円（2026年4月からの運賃）。現金のほか、ICOCA など交通系ICカードが使えます。1日乗車券は車内では売っていないので、駅の「おみやげ楽市 シャミネ松江店」か松江しんじ湖温泉駅の売店で先に買います。スマホのデジタル券（tabiwa by WESTER）もあります。\n"
               "・夕方は、日の入りの時刻に合わせて宍道湖のほとりを回る「嫁ヶ島ルート」の便が出ます（月ごとに時刻が違います。宍道湖の夕日のスポットに書いてあります）。\n"
               "・歩くなら、駅から北へ、大橋川にかかる松江大橋を渡ってお城まで約2km。京店の古い町並みを通ります。",
               "• Lake Line buses leave from stop 7 outside the station at 0 and 30 past the hour from 9:00 to 15:30 (also 16:00 and 16:30 from March to September, and 17:00 from May to August). Matsue Castle (Otemae) is 10 minutes, the Lafcadio Hearn Memorial Museum 16 minutes, and the Horikawa boat pier (Fureai Hiroba) 17 minutes. A full loop back to the station takes about 50 minutes.\n"
               "• ¥250 a ride, or ¥700 for a Lake Line one-day ticket (fares from April 2026). Cash and IC cards such as ICOCA are accepted. The one-day ticket is not sold on board: buy it at the Omiyage Rakuichi Shamine Matsue shop in the station or the kiosk at Matsue Shinjiko Onsen Station, or as a digital ticket on tabiwa by WESTER.\n"
               "• In the evening, “Yomegashima route” buses run along Lake Shinji, timed to the sunset (times change by month; see the Lake Shinji sunset spot).\n"
               "• On foot, head north over Matsue Ohashi Bridge across the Ohashi River: about 2 km to the castle, through the old Kyomise streets."),
        gmaps=[gm("JR松江駅（レイクライン 7番のりば）", "JR Matsue Station (Lake Line, stop 7)", 35.46420, 133.06290, "JR松江駅")],
        links=[LAKE, link("info", "お得な乗車券（松江市交通局）", "Passes (Matsue City Transportation)", U["lake_pass"]),
               link("timetable", "レイクライン時刻表（英語、PDF）", "Lake Line timetable (PDF, English)", U["lake_reg"])],
        rows=[row("bus", "7番のりば 9:00〜15:30の毎時0分・30分発 → 松江城（大手前）10分", "Stop 7, every 30 min 9:00–15:30 → Matsue Castle (Otemae) 10 min"),
              row("fee", "1回250円、1日乗車券700円（交通系ICカード可）", "¥250 a ride; one-day ticket ¥700 (IC cards OK)")],
        tip=T("運賃と1日乗車券は松江市交通局のサイト（2026年4月1日改定）、時刻は公式の時刻表（2024年10月1日改正）で確かめました。",
              "Fares and the one-day ticket from Matsue City Transportation (revised 1 April 2026); times from the official timetable (revised 1 October 2024).")),

    castle=dict(
        name=T("松江城（まつえじょう）", "Matsue Castle"), kind=T("城（天守は国宝）", "Castle (the keep is a National Treasure)"),
        blurb=T("江戸時代の天守が残る全国12のお城のひとつで、天守は国宝。黒い板張りの天守のいちばん上から、松江の町と宍道湖が見渡せます。",
                "One of the twelve castles in Japan whose original Edo-period keep survives, and the keep is a National Treasure. From the top of the black-boarded keep you look out over Matsue and Lake Shinji."),
        lat=35.47522, lng=133.05080,
        body=T("黒い板張りの外観から「千鳥城（ちどりじょう）」とも呼ばれます。中は太い木の柱と急な階段が続き、いちばん上の階からは、松江の町と宍道湖がぐるりと見えます。天守では靴をぬいで上がるので、脱ぎはきしやすい靴で。\n\n"
               "・天守は大人1,200円、小中学生は無料（2026年7月から）。4〜9月 8:30〜18:00（受付は17:30まで）、10〜3月 8:30〜17:00（受付は16:30まで）、年中無休。\n"
               "・お城のまわりの本丸の広場は無料で、4〜9月 8:00〜18:30、10〜3月 8:00〜17:30。\n"
               "・天守・武家屋敷・小泉八雲記念館の3館共通Webチケット（大人1,760円、10日間有効）もあります。\n"
               "・写真は2024年9月。",
               "Its black boarding gives it the nickname “Plover Castle”. Inside are thick wooden pillars and steep stairs, and from the top floor you see all around Matsue and Lake Shinji. Shoes come off inside the keep, so wear shoes that are easy to slip off.\n\n"
               "• Keep: ¥1,200 for adults, free for elementary and junior-high pupils (from July 2026). April–September 8:30–18:00 (last entry 17:30), October–March 8:30–17:00 (last entry 16:30), open every day.\n"
               "• The grounds around the keep are free: April–September 8:00–18:30, October–March 8:00–17:30.\n"
               "• A three-site web ticket for the keep, the Samurai Residence and the Lafcadio Hearn Memorial Museum costs ¥1,760 for adults (valid 10 days).\n"
               "• Photos from September 2024."),
        gmaps=[gm("松江城 天守", "Matsue Castle keep", 35.47522, 133.05080, "松江城")],
        links=[link("official", "松江城 ご利用案内", "Matsue Castle visitor guide (Japanese)", U["castle"])],
        rows=[row("hours", "天守 4〜9月 8:30〜18:00（受付17:30）、10〜3月 8:30〜17:00（受付16:30）", "Keep: Apr–Sep 8:30–18:00 (last entry 17:30), Oct–Mar 8:30–17:00 (last entry 16:30)"),
              row("fee", "大人1,200円、小中学生無料", "Adults ¥1,200; elementary/junior-high free"),
              row("closed", "なし（年中無休）", "None (open every day)")],
        notices=[N_REPAIR],
        tip=T("時間・料金は松江城の公式サイトと松江市のサイト（料金改定 2026年7月1日）、大修理は松江市の資料（2026年5月）で確かめました。",
              "Hours and fees from the castle website and Matsue City (fees revised 1 July 2026); the repair plan from a Matsue City document (May 2026).")),

    kounkaku=dict(
        name=T("興雲閣（こううんかく）", "Kounkaku"), kind=T("明治の洋館（入館無料）", "Meiji-era Western-style building (free)"),
        blurb=T("お城の敷地の中に建つ、1903年（明治36年）の白い木造の洋館。赤いじゅうたんの階段と、窓の大きな広間。",
                "A white wooden Western-style building from 1903, inside the castle grounds, with a red-carpeted staircase and bright halls with tall windows."),
        lat=35.47358, lng=133.05048,
        body=T("・入館無料。4〜9月 8:30〜18:00（最終入館17:45）、10〜3月 8:30〜17:00（同16:45）、年中無休。\n"
               "・2階の大広間は貸し切りで使われることがあり、その間は見られません。\n"
               "・中にカフェがあります（公式サイト。時間は載っていないので要確認）。\n"
               "・天守から南へ歩いて3分ほど。写真は2024年9月。",
               "• Free. April–September 8:30–18:00 (last entry 17:45), October–March 8:30–17:00 (last entry 16:45), open every day.\n"
               "• The upstairs hall is sometimes hired out, and then you can’t see it.\n"
               "• There is a café inside (per the official site; its hours aren’t listed there, so please check).\n"
               "• About 3 minutes’ walk south of the keep. Photos from September 2024."),
        gmaps=[gm("興雲閣", "Kounkaku", 35.47358, 133.05048, "興雲閣 松江")],
        links=[link("official", "興雲閣", "Kounkaku (Japanese)", U["kounkaku"])],
        rows=[row("hours", "4〜9月 8:30〜18:00、10〜3月 8:30〜17:00", "Apr–Sep 8:30–18:00, Oct–Mar 8:30–17:00"),
              row("fee", "無料", "Free")],
        tip=T("時間・料金は興雲閣の公式サイトで確かめました。", "Hours and fees from the Kounkaku website.")),

    horikawa=dict(
        name=T("堀川めぐり（ほりかわめぐり）", "Horikawa moat boat tour"), kind=T("お堀の遊覧船（約50分）", "Moat boat tour (about 50 min)"),
        caution=T("最終の受付は10〜2月 15:50、3〜9月 16:50ごろ（終わりの10分前）", "Last boarding: about 15:50 Oct–Feb, 16:50 Mar–Sep (10 min before closing)"),
        blurb=T("お城を囲むお堀を、屋根のついた小さな船で約50分。橋の下が低いところでは、船の屋根がぐっと下がります。",
                "A 50-minute ride round the castle moats in a small covered boat. Under the lowest bridges the boat’s roof is lowered right down."),
        lat=35.47210, lng=133.05250,
        body=T("・乗り場は3か所。お城の南の「大手前広場」からは15〜20分ごと、塩見縄手に近い「ふれあい広場」からは20〜30分ごとに出ます（「カラコロ広場」は定期便がなく、空きがあれば途中から乗れます）。1周約3.7km、約50分で元の乗り場に戻ります。\n"
               "・一日乗船券は大人2,000円（中学・高校生1,600円、小学生1,000円）。その日は何度でも乗り降りできます。現金のほか、キャッシュレス決済が使えます（使えないものもあります）。\n"
               "・3〜9月 9:00〜17:00、10〜2月 9:00〜16:00。受付は終わりの10分前まで。券を買ったら、出航の5分前には乗り場の待合室へ。\n"
               "・くぐる橋は17。そのうち4つは低いので、屋根を下げて通ります。船の中では靴をぬいで座ります。冬は豆炭のこたつを入れた「こたつ船」になります。\n"
               "・食べ物の持ち込みはできません（ふたつきの飲み物は大丈夫）。予約は10人以上だけで、少人数なら当日、乗り場で券を買います。",
               "• There are three piers. Boats leave every 15–20 minutes from Otemae Hiroba south of the castle and every 20–30 minutes from Fureai Hiroba near Shiomi Nawate (Karakoro Hiroba has no scheduled departures; you can board there if a passing boat has room). A loop is about 3.7 km and 50 minutes, back to where you started.\n"
               "• A one-day ticket is ¥2,000 for adults (¥1,600 high-school and junior-high, ¥1,000 elementary) and lets you get on and off as often as you like that day. Cash and most cashless payments are accepted.\n"
               "• March–September 9:00–17:00, October–February 9:00–16:00; ticket sales stop 10 minutes before closing. Be in the waiting room 5 minutes before your boat leaves.\n"
               "• You pass under 17 bridges, and at four low ones the roof comes down. You sit on the floor with your shoes off. In winter the boats carry kotatsu, low tables heated with charcoal briquettes.\n"
               "• No food on board (drinks with a lid are fine). Bookings are only for groups of 10 or more; otherwise buy at the pier on the day."),
        gmaps=[gm("堀川めぐり 大手前広場乗船場", "Horikawa boats, Otemae Hiroba pier", 35.47210, 133.05250, "堀川遊覧船 大手前広場乗船場"),
               gm("堀川めぐり ふれあい広場乗船場", "Horikawa boats, Fureai Hiroba pier", 35.47830, 133.04620, "堀川遊覧船 ふれあい広場乗船場")],
        links=[link("official", "ぐるっと松江 堀川めぐり（料金・時刻表）", "Horikawa boats (fares and times, Japanese)", U["hori_price"]),
               link("info", "コースと乗り場", "Course and piers (Japanese)", U["hori_course"])],
        rows=[row("hours", "3〜9月 9:00〜17:00、10〜2月 9:00〜16:00（約50分）", "Mar–Sep 9:00–17:00, Oct–Feb 9:00–16:00 (about 50 min)"),
              row("fee", "一日乗船券 大人2,000円（乗り降り自由）", "One-day ticket ¥2,000 for adults (hop on, hop off)")],
        tip=T("料金・時間・乗り場は堀川めぐりの公式サイトで確かめました。写真は1・3・5・6枚目が Wikimedia Commons、2・4・7枚目は2024年9月。",
              "Fares, times and piers from the Horikawa boat website. Photos 1, 3, 5 and 6 from Wikimedia Commons; 2, 4 and 7 from September 2024.")),

    shiomi=dict(
        name=T("塩見縄手（しおみなわて）と小泉八雲", "Shiomi Nawate and Lafcadio Hearn"), kind=T("武家屋敷の通り・記念館", "Samurai street and memorial museum"),
        blurb=T("お堀に沿って、黒い板塀と松が続く武士の屋敷町。小泉八雲（ラフカディオ・ハーン）が暮らした家と記念館もこの通りにあります。",
                "A samurai street of black board fences and pines along the moat. Lafcadio Hearn’s former home and the memorial museum are here too."),
        lat=35.47870, lng=133.04930,
        body=T("・武家屋敷：大人400円。4〜9月 9:00〜18:00（受付17:30まで）、10〜3月 9:00〜17:00（受付16:30まで）、年中無休。\n"
               "・小泉八雲記念館：大人600円、隣の小泉八雲旧居との2館共通券は800円。4〜9月 9:00〜18:00（受付17:30まで）、10〜3月 9:00〜17:00（受付16:30まで）。年中無休ですが、年に数回の休館日があります。\n"
               "・お昼はこのあたりで出雲そばを。丸い器を重ねた「割子（わりご）そば」に、つゆを上からかけて食べます。\n"
               "・写真は1〜3・7・8枚目が2024年9月、4〜6枚目（小泉八雲旧居）が Wikimedia Commons。",
               "• Samurai Residence: ¥400 for adults. April–September 9:00–18:00 (last entry 17:30), October–March 9:00–17:00 (last entry 16:30), open every day.\n"
               "• Lafcadio Hearn Memorial Museum: ¥600 for adults, or ¥800 with Hearn’s Former Residence next door. April–September 9:00–18:00 (last entry 17:30), October–March 9:00–17:00 (last entry 16:30). Open all year apart from a few maintenance days.\n"
               "• Have lunch around here: Izumo soba, served as warigo soba in stacked round dishes with the dipping sauce poured over the top.\n"
               "• Photos 1–3, 7 and 8 from September 2024; 4–6 (Hearn’s Former Residence) from Wikimedia Commons."),
        gmaps=[gm("武家屋敷", "Samurai Residence", 35.47826, 133.04955, "武家屋敷 松江"),
               gm("小泉八雲記念館", "Lafcadio Hearn Memorial Museum", 35.47930, 133.04912, "小泉八雲記念館")],
        links=[link("official", "武家屋敷（開館時間・料金）", "Samurai Residence (Japanese)", U["buke"]),
               link("official", "小泉八雲記念館（ご利用案内）", "Lafcadio Hearn Memorial Museum (Japanese)", U["hearn"])],
        rows=[row("hours", "4〜9月 9:00〜18:00、10〜3月 9:00〜17:00（どちらも受付は30分前まで）", "Apr–Sep 9:00–18:00, Oct–Mar 9:00–17:00 (last entry 30 min before)"),
              row("fee", "武家屋敷400円、小泉八雲記念館600円（旧居との共通券800円）", "Samurai Residence ¥400; Hearn museum ¥600 (¥800 with the Former Residence)")],
        tip=T("時間・料金は武家屋敷と小泉八雲記念館の公式サイトで確かめました。そば屋は公式サイトで時間を確かめられなかったので、店名を書いていません。",
              "Hours and fees from the Samurai Residence and Hearn museum websites. Soba shops are not named, as their hours could not be confirmed on official sites.")),

    meimeian=dict(
        name=T("明々庵（めいめいあん）でお抹茶", "Matcha at Meimei-an"), kind=T("茶室（入館600円・抹茶600円）", "Tea house (entry ¥600, matcha ¥600)"),
        blurb=T("塩見縄手の上の小高いところにある、かやぶき屋根の茶室。天守を望みながら、干菓子つきのお抹茶をいただけます。",
                "A thatched tea house on the rise above Shiomi Nawate. Sip matcha with dry sweets while looking across to the castle keep."),
        lat=35.47870, lng=133.05200,
        body=T("・入館は大人600円。お抹茶は、松江藩主・松平不昧（ふまい）好みの干菓子2種がついて600円。\n"
               "・4〜9月 9:00〜18:00（お茶は9:50〜16:30）、10〜3月 9:00〜17:00（お茶は9:50〜16:00）。休みの日は公式サイトに書かれていません（要確認）。\n"
               "・塩見縄手から坂と石段を上って5分ほど。\n"
               "・写真はすべて Wikimedia Commons（2枚目は雪の日の天守の眺め）。",
               "• Entry ¥600 for adults. Matcha is ¥600 with two dry sweets of the kind favoured by Matsudaira Fumai, a lord of Matsue.\n"
               "• April–September 9:00–18:00 (tea 9:50–16:30), October–March 9:00–17:00 (tea 9:50–16:00). Closing days are not listed on the official site (please check).\n"
               "• About 5 minutes up a slope and steps from Shiomi Nawate.\n"
               "• All photos from Wikimedia Commons (the second shows the keep on a snowy day)."),
        gmaps=[gm("明々庵", "Meimei-an", 35.47870, 133.05200, "明々庵 松江")],
        links=[link("official", "明々庵", "Meimei-an (Japanese)", U["meimeian"])],
        rows=[row("hours", "4〜9月 9:00〜18:00（お茶16:30まで）、10〜3月 9:00〜17:00（お茶16:00まで）", "Apr–Sep 9:00–18:00 (tea until 16:30), Oct–Mar 9:00–17:00 (tea until 16:00)"),
              row("fee", "入館600円、抹茶600円", "Entry ¥600, matcha ¥600")],
        notices=[N_MEIMEI],
        tip=T("時間・料金は明々庵の公式サイトで確かめました。", "Hours and fees from the Meimei-an website.")),

    kiharu=dict(
        name=T("喫茶きはる（松江歴史館）", "Kiharu tea room (Matsue History Museum)"), kind=T("和菓子とお茶（入場無料のエリア）", "Wagashi and tea (no museum ticket needed)"),
        caution=T("月曜休み（祝日なら翌日）。ラストオーダー16:30", "Closed Mondays (next weekday after a holiday). Last order 16:30"),
        blurb=T("日本庭園の向こうにお城の森。歴史館の中ですが、喫茶は入場無料のエリアにあります。",
                "A Japanese garden with the castle woods beyond. It is inside the history museum, but the tea room is in the free area."),
        lat=35.47516, lng=133.05350,
        body=T("・平日 10:00〜17:00、土日祝 9:30〜17:00（ラストオーダーは16:30）。月曜休み（祝日なら次の平日）。\n"
               "・きはる特製のわらび餅や、大粒の大納言のかのこ（どちらも数量限定）など、和菓子とお茶がいただけます。値段は公式サイトに載っていません。\n"
               "・明々庵とどちらか、または甘いものだけで一服したい人に。堀川めぐりの大手前広場の乗り場のすぐそばです。\n"
               "・写真はすべて Wikimedia Commons。",
               "• Weekdays 10:00–17:00, weekends and holidays 9:30–17:00 (last order 16:30). Closed Mondays (the next weekday after a public holiday).\n"
               "• Wagashi and tea, such as the house warabi-mochi and kanoko with large azuki beans (both limited each day). Prices aren’t listed on the website.\n"
               "• Choose this or Meimei-an, or come here just for something sweet. It is right next to the Otemae Hiroba boat pier.\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("松江歴史館（喫茶きはる）", "Matsue History Museum (Kiharu)", 35.47516, 133.05350, "松江歴史館")],
        links=[link("official", "喫茶きはる", "Kiharu (Japanese)", U["kiharu"]),
               link("official", "松江歴史館", "Matsue History Museum (Japanese)", U["reki"])],
        rows=[row("hours", "平日 10:00〜17:00、土日祝 9:30〜17:00（LO16:30）", "Weekdays 10:00–17:00, weekends 9:30–17:00 (LO 16:30)"),
              row("closed", "月曜（祝日なら翌平日）、年末年始", "Mondays (next weekday after a holiday); New Year")],
        notices=[N_REKI_NY],
        tip=T("時間・休みは喫茶きはると松江歴史館の公式サイトで確かめました。", "Hours and closing days from the Kiharu and Matsue History Museum websites.")),

    kyomise=dict(
        name=T("京店（きょうみせ）と大橋川", "Kyomise and the Ohashi River"), kind=T("古い商店街・川沿い", "Old shopping streets and riverside"),
        blurb=T("お城と宍道湖のあいだ、石畳の古い商店街。大橋川にかかる松江大橋からは、川沿いの旅館と宍道湖のほうまで見通せます。",
                "Old flagstone shopping streets between the castle and the lake. From Matsue Ohashi Bridge you can see riverside inns and down towards Lake Shinji."),
        lat=35.46880, lng=133.05470,
        body=T("・京橋川と大橋川にはさまれたあたりが京店。カラコロ工房（古い銀行の建物）や、和菓子・お茶の店が並びます。店ごとに休みと時間が違います。\n"
               "・松江大橋を渡って南へ行くと、宍道湖のほとりの県立美術館まで歩いて15分ほど。夕日の前に通るのにちょうどいい道です。\n"
               "・写真は2024年9月。",
               "• Kyomise lies between the Kyobashi and Ohashi rivers, with Karakoro Kobo (an old bank building) and shops for wagashi and tea. Each shop keeps its own hours and closing days.\n"
               "• Cross Matsue Ohashi Bridge and walk south about 15 minutes to the Shimane Art Museum on the lakeshore: a good way to reach the sunset.\n"
               "• Photos from September 2024."),
        gmaps=[gm("京店商店街", "Kyomise shopping street", 35.46880, 133.05470, "京店商店街 松江"),
               gm("松江大橋", "Matsue Ohashi Bridge", 35.46560, 133.05600, "松江大橋")],
        links=[LAKE],
        rows=[],
        tip=T("店の時間はそれぞれ違うので、ここには書いていません。", "Shop hours vary and are not listed here.")),

    shinjiko=dict(
        name=T("宍道湖（しんじこ）の夕日", "Sunset over Lake Shinji"), kind=T("湖岸の夕日（島根県立美術館の前）", "Lakeside sunset (by the Shimane Art Museum)"),
        blurb=T("湖に浮かぶ小さな嫁ヶ島（よめがしま）の向こうに日が沈みます。日の入りの30〜40分前に湖岸へ。",
                "The sun goes down beyond tiny Yomegashima island. Get to the shore 30–40 minutes before sunset."),
        lat=35.45950, lng=133.05160,
        body=T("・島根県立美術館の横の湖岸の芝生には、12羽のうさぎの像「宍道湖うさぎ」が湖に向かって並んでいます。南へ600mほどの「宍道湖夕日スポット（とるぱ）」は、嫁ヶ島が夕日の手前に入る場所で、腰かけられるテラスがあります。\n"
               "・美術館は1階のロビーまで無料で入れるので、風の強い日や寒い日はガラス越しに眺められます。10〜2月は10:00〜18:30、3〜9月は10:00〜日の入りの30分後まで。火曜と12月28日〜1月1日は休み。\n"
               "・レイクラインの「嫁ヶ島ルート」は、日の入りに合わせてJR松江駅を出て、県立美術館・夕日公園・嫁ヶ島夕日公園を回ります。JR松江駅発：10月 16:00・16:30・17:10、11〜1月 16:00・16:30、2月 16:00・16:30・17:10、3・4・9月 17:00・17:30・18:10、5〜8月 17:30・18:00・18:40。県立美術館までは35〜36分です。駅から歩いても15分ほど。\n"
               "・日が沈んだあとも、空が赤く残る時間がきれいです。帰りは駅まで歩いて15分。\n"
               "・晩ごはんは駅のまわりで。宍道湖のしじみ汁など、湖の幸を出す店もあります（店ごとに時間・休みを確かめてください）。\n"
               "・写真は1・4・7枚目が Wikimedia Commons、ほかは2024年9月（17時20分ごろ）。",
               "• On the lawn beside the Shimane Art Museum, twelve bronze rabbits, the “Shinjiko Usagi”, face the lake. About 600 m south is the Lake Shinji Sunset Spot (Torupa), where Yomegashima sits in front of the setting sun and there are terraces to sit on.\n"
               "• The museum’s ground-floor lobby is free, so on a windy or cold day you can watch through the glass. October–February 10:00–18:30; March–September 10:00 until 30 minutes after sunset. Closed Tuesdays and 28 December – 1 January.\n"
               "• The Lake Line’s “Yomegashima route” leaves JR Matsue Station in time for the sunset and calls at the art museum, Sunset Park and Yomegashima Sunset Park. From JR Matsue: October 16:00, 16:30, 17:10; November–January 16:00, 16:30; February 16:00, 16:30, 17:10; March, April and September 17:00, 17:30, 18:10; May–August 17:30, 18:00, 18:40. The art museum is 35–36 minutes on. Walking from the station takes about 15 minutes.\n"
               "• The sky often stays red for a while after the sun has gone. It is about 15 minutes’ walk back to the station.\n"
               "• Have dinner near the station; some places serve food from the lake, such as shijimi clam soup (check each place’s hours and closing days).\n"
               "• Photos 1, 4 and 7 from Wikimedia Commons; the rest from September 2024 (around 17:20)."),
        gmaps=[gm("島根県立美術館前の湖岸", "Lakeshore by the Shimane Art Museum", 35.45950, 133.05160, "島根県立美術館"),
               gm("宍道湖夕日スポット（とるぱ）", "Lake Shinji Sunset Spot (Torupa)", 35.45520, 133.05280, "宍道湖夕日スポット とるぱ")],
        links=[link("info", "今日の日の入りの時刻（松江観光協会）", "Today’s sunset time (Matsue Tourism Association, Japanese)", U["sunset_km"]),
               link("timetable", "嫁ヶ島ルートの時刻表（英語、PDF）", "Yomegashima route timetable (PDF, English)", U["lake_yome"]),
               link("official", "島根県立美術館", "Shimane Art Museum", U["art"])],
        rows=[row("hours", "美術館 10〜2月 10:00〜18:30、3〜9月 10:00〜日の入りの30分後（湖岸はいつでも）", "Museum: Oct–Feb 10:00–18:30, Mar–Sep 10:00 to 30 min after sunset (the lakeshore is always open)"),
              row("closed", "美術館：火曜、12月28日〜1月1日", "Museum: Tuesdays, 28 Dec – 1 Jan")],
        notices=[N_ART_NY],
        tip=T("日の入りは国立天文台の暦計算室（松江）、美術館は公式サイト、夕日の便はレイクラインの公式の時刻表（2024年10月1日改正）で確かめました。",
              "Sunset times from the National Astronomical Observatory (Matsue); the museum from its website; sunset buses from the official Lake Line timetable (revised 1 October 2024).")),
)

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
WINTER = dict(
    file=f"{ID}.json", course="winter",
    order=["eki", "castle", "kounkaku", "horikawa", "shiomi", "meimeian", "kiharu", "kyomise", "shinjiko"],
    default=["castle", "kounkaku", "horikawa", "shiomi", "meimeian", "kyomise", "shinjiko"],
    spots=dict(
        eki=dict(pre=T("10〜2月は日の入りが早い（12月は16時台）ので、9時に動き始めます。レイクライン9:00発で、松江城（大手前）に9:10着。",
                       "From October to February the sun sets early (before 17:00 in December), so start at 9:00. The 9:00 Lake Line bus reaches Matsue Castle (Otemae) at 9:10."),
                 time=(DEP, "9:00（レイクライン）", "9:00 (Lake Line)")),
        castle=dict(pre=T("天守は8:30から開いています。朝のうちに上って、町と湖を見ておきます。", "The keep opens at 8:30. Climb it in the morning for the view over the town and lake."),
                    time=(VIS, "9:10〜10:30", "9:10–10:30")),
        kounkaku=dict(pre=T("天守から南へ歩いて3分。", "Three minutes’ walk south of the keep."), time=(VIS, "10:30〜10:50", "10:30–10:50")),
        horikawa=dict(pre=T("興雲閣から大手前広場の乗り場まで歩いて5分。15〜20分ごとに出ます。冬はこたつ船。最終の受付は15:50ごろ。",
                            "Five minutes’ walk to the Otemae Hiroba pier; boats every 15–20 minutes, with kotatsu in winter. Last boarding about 15:50."),
                      time=(VIS, "11:00〜11:55", "11:00–11:55")),
        shiomi=dict(pre=T("大手前広場から北へ歩いて10分。まず出雲そばでお昼、そのあと武家屋敷と小泉八雲記念館・旧居へ（受付は16:30まで）。",
                          "Ten minutes’ walk north from the pier. Lunch on Izumo soba first, then the Samurai Residence and the Hearn museum and former home (last entry 16:30)."),
                    time=(VIS, "12:00〜13:50", "12:00–13:50")),
        meimeian=dict(pre=T("お茶は16:00まで。塩見縄手から坂を上って5分。", "Tea until 16:00; 5 minutes up the slope from Shiomi Nawate."),
                      time=(VIS, "14:00〜14:40", "14:00–14:40")),
        kiharu=dict(pre=T("明々庵の代わりに選ぶなら。塩見縄手から南へ歩いて10分、ラストオーダー16:30。月曜休み。",
                          "An alternative to Meimei-an: 10 minutes’ walk south of Shiomi Nawate, last order 16:30, closed Mondays."),
                    time=(VIS, "14:00〜14:40（選んだとき）", "14:00–14:40 (if chosen)")),
        kyomise=dict(pre=T("明々庵から京橋を渡って京店まで歩いて20分ほど。", "About 20 minutes’ walk from Meimei-an over Kyobashi to Kyomise."),
                     time=(VIS, "15:00〜15:55", "15:00–15:55")),
        shinjiko=dict(pre=T("京店から松江大橋を渡って、県立美術館まで15分。12月の日の入りは16:55ごろ（10月は17:15〜17:50、1月は17:05〜17:35、2月は17:35〜18:00）。日の入りの30〜40分前に着いて、沈んだあとの赤い空まで見ていきます。帰りは駅まで歩いて15分、12〜1月ならレイクラインの16:30発の便が県立美術館に17:19に戻ってきて、松江駅に17:30に着きます。",
                            "From Kyomise, cross Matsue Ohashi Bridge to the art museum (15 minutes). In December the sun sets about 16:55 (October 17:15–17:50, January 17:05–17:35, February 17:35–18:00). Arrive 30–40 minutes before and stay for the red sky afterwards. Walk back to the station in 15 minutes, or in December and January catch the 16:30 Lake Line loop when it returns to the art museum at 17:19 (Matsue Station 17:30)."),
                      rows=[row("hours", SUN_W[0], SUN_W[1])],
                      time=(VIS, "16:15〜17:15（12月）", "16:15–17:15 (December)")),
    ),
)

SUMMER = dict(
    file=f"{ID}-summer.json", course="summer",
    order=["eki", "castle", "kounkaku", "shiomi", "meimeian", "kiharu", "horikawa", "kyomise", "shinjiko"],
    default=["castle", "kounkaku", "shiomi", "meimeian", "horikawa", "kyomise", "shinjiko"],
    spots=dict(
        eki=dict(pre=T("3〜9月は日の入りが18〜19時台。朝はゆっくり出ても大丈夫です。レイクライン9:30発で、松江城（大手前）に9:40着。",
                       "From March to September the sun sets between 18:00 and 19:30, so there’s no rush in the morning. The 9:30 Lake Line bus reaches Matsue Castle (Otemae) at 9:40."),
                 time=(DEP, "9:30（レイクライン）", "9:30 (Lake Line)")),
        castle=dict(pre=T("4〜9月の天守は18:00まで（3月は17:00まで）。", "The keep is open until 18:00 from April to September (17:00 in March)."),
                    time=(VIS, "9:40〜11:00", "9:40–11:00")),
        kounkaku=dict(pre=T("天守から南へ歩いて3分。", "Three minutes’ walk south of the keep."), time=(VIS, "11:00〜11:20", "11:00–11:20")),
        shiomi=dict(pre=T("興雲閣から北へ歩いて10分。混む前の早めの時間に出雲そばでお昼、そのあと武家屋敷と小泉八雲記念館・旧居へ。",
                          "Ten minutes’ walk north. Have an early lunch of Izumo soba before the rush, then the Samurai Residence and the Hearn museum and former home."),
                    time=(VIS, "11:30〜13:30", "11:30–13:30")),
        meimeian=dict(pre=T("塩見縄手から坂を上って5分。お茶は16:30まで（3月は16:00まで）。", "Five minutes up the slope; tea until 16:30 (16:00 in March)."),
                      time=(VIS, "13:40〜14:20", "13:40–14:20")),
        kiharu=dict(pre=T("甘いものでもう一服したい人は。明々庵から南へ歩いて12分、ラストオーダー16:30。月曜休み。", "For one more sweet break: 12 minutes’ walk south of Meimei-an, last order 16:30, closed Mondays."),
                    time=(VIS, "14:30〜15:00（選んだとき）", "14:30–15:00 (if chosen)")),
        horikawa=dict(pre=T("午後の大手前広場から。3〜9月は17:00まで出ています（最終の受付は16:50ごろ）。",
                            "Board at Otemae Hiroba in the afternoon. From March to September boats run until 17:00 (last boarding about 16:50)."),
                      time=(VIS, "15:00〜15:55", "15:00–15:55")),
        kyomise=dict(pre=T("大手前広場から京橋を渡ってすぐ。そのあと駅のほうへ歩いて、ホテルで少し休んでから夕日へ。", "Just over Kyobashi from the pier. Then walk towards the station and rest at your hotel before the sunset."),
                     time=(VIS, "16:10〜17:00", "16:10–17:00")),
        shinjiko=dict(pre=T("駅から歩いて15分か、レイクラインの夕日の便で。6〜7月の日の入りは19:15〜19:30ごろ（3月18:00〜18:25、4月18:30〜18:50、5月18:55〜19:15、8月19:10〜18:35、9月18:35〜17:55）。3〜9月は美術館が日の入りの30分後まで開いています。夕日のあとは駅のまわりで晩ごはん。",
                            "Walk 15 minutes from the station or take a sunset Lake Line bus. In June and July the sun sets about 19:15–19:30 (March 18:00–18:25, April 18:30–18:50, May 18:55–19:15, August 19:10–18:35, September 18:35–17:55). From March to September the museum stays open until 30 minutes after sunset. Afterwards, dinner near the station."),
                      rows=[row("hours", SUN_S[0], SUN_S[1])],
                      time=(VIS, "18:40〜19:40（6〜7月）", "18:40–19:40 (June–July)")),
    ),
)


def spot(C, no, sid):
    b, o = S[sid], C["spots"][sid]
    name = o.get("name", b["name"])
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for l in ("ja", "en"):
        parts = [name[l]] + ([pre[l]] if pre else []) + [b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": name, "kind": o.get("kind", b["kind"]), "blurb": o.get("blurb", b["blurb"])}
    caution = o.get("caution", b.get("caution"))
    if caution:
        out["caution"] = caution
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b.get("links", []),
               notices=o.get("notices", []) + b.get("notices", []),
               info={"rows": o.get("rows", []) + b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED},
               photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


for C in (WINTER, SUMMER):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in C["order"] if k != "eki"]
    auto = {str(N["eki"]): {"always": True}}
    win = C is WINTER
    if win:
        sections = [
            {"first": 1, "last": N["kounkaku"], "area": T("朝", "Morning"), "title": T("天守に上って、町と湖を見渡す", "Up the keep for the view")},
            {"first": N["horikawa"], "last": N["kiharu"], "area": T("昼", "Midday"), "title": T("お堀を船で、武家屋敷の通りでお昼", "The moat by boat, lunch on the samurai street")},
            {"first": N["kyomise"], "last": N["shinjiko"], "area": T("夕方", "Evening"), "title": T("古い町を抜けて、宍道湖の夕日へ", "Through the old streets to the sunset")},
        ]
    else:
        sections = [
            {"first": 1, "last": N["kounkaku"], "area": T("朝", "Morning"), "title": T("天守に上って、町と湖を見渡す", "Up the keep for the view")},
            {"first": N["shiomi"], "last": N["kiharu"], "area": T("昼", "Midday"), "title": T("武家屋敷の通りでお昼、茶室でお抹茶", "Lunch on the samurai street, matcha in a tea house")},
            {"first": N["horikawa"], "last": N["shinjiko"], "area": T("午後〜夜", "Afternoon to evening"), "title": T("お堀を船で回って、ひと休みしてから夕日へ", "Round the moat, a rest, then the sunset")},
        ]
    hints = [
        h("kiharu", {"any": ns("kiharu"), "andAny": ns("meimeian")},
          "明々庵ときはるの両方を選ぶと、お茶が続きます。時間が足りなければ、どちらかに。",
          "With both Meimei-an and Kiharu you have two tea stops in a row; if time is short, pick one."),
        h("horikawa", {"none": ns("horikawa")}, "堀川めぐりを外すと、30分〜1時間ほど早く進みます。", "Without the boat ride you gain 30 minutes to an hour."),
    ]
    data = {
        "id": ID, "course": C["course"],
        "_note": f"松江の城下町と宍道湖の夕日（{ID}/ のページ専用。形は eizan-line.json と同じ）。"
                 + ("winter＝10〜2月（12月の日の入り16:55で組んだ時間割）。" if win else "summer＝3〜9月（6〜7月の日の入り19:20ごろで組んだ時間割）。")
                 + f"写真はオーナーの写真（2024-09-09）と Wikimedia Commons（一覧は scripts/matsue_city_web_photos.json）。このファイルは scripts/build_matsue_city_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 1, "last": N["shinjiko"]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。JR松江駅は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": ns(*C["default"]), "auto": auto, "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]])
