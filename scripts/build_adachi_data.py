#!/usr/bin/env python3
"""足立美術館（adachi。松江から1日）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_adachi_data.py   （そのあと python3 scripts/sync_adachi.py）
- data/routes/adachi.json        … late＝9時台に出て安来でゆっくり。JR松江9:37→安来10:04→シャトル10:15→足立美術館（館内の喫茶室でお昼）
                                   →さぎの湯荘の日帰り入浴（平日）か安来節演芸館（土日祝）→シャトル14:30→松江に戻って宍道湖の夕日
- data/routes/adachi-early.json  … early＝朝の足立美術館と、午後は松江。JR松江8:34→シャトル9:20→足立美術館→シャトル12:00→JR12:27→松江12:58
                                   →レイクラインで松江城→堀川めぐり→塩見縄手→宍道湖の夕日（松江だけで1日あれば matsue-city のマップ）
  （どちらも「選んで回る」で開く。安来節演芸館は土日祝だけなので、最初は選んでいない）
- 起点は松江駅のまわりのホテル。足立美術館の無料シャトルバスは2026年3月14日〜2027年3月（JRのダイヤ改正まで）の時刻表
- JRの時刻は乗換案内（2026年12月3日（木）・5日（土））。JRは2027年3月ごろダイヤ改正があるはずなので、そのあと確かめ直す
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 写真：足立美術館・安来駅・さぎの湯荘はオーナーの写真（2025-01-25）、松江城・塩見縄手・宍道湖はオーナーの写真（2024-09-09）。
  安来節演芸館・堀川めぐりの船・宍道湖の夕日の一部は Wikimedia Commons（<spot>-w<番号>.jpg、一覧は scripts/adachi_web_photos.json）
- 体験の話（行った・食べた）は書かず、おすすめとして中立に書く（2026-11-30 オーナーの決まり）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "adachi"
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


def q(f, t, day, hm, kind="d"):
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": {"d": 1, "l": 2, "a": 4}[kind],
         "ticket": "ic", "expkind": 1, "shin": 1, "ex": 1, "hb": 1, "al": 1, "lb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/adachi_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, *ns: [f"{sid}-{n}.jpg" for n in ns]
PHOTOS = dict(
    yasugi=own("yasugi", 1, 2, 3),
    adachi=own("adachi", 1, 2, 3, 4, 5, 6, 7, 8, 9, 10),
    engeikan=W("engeikan"),
    sagino=own("sagino", 1, 2, 3, 4),
    castle=own("castle", 1, 2, 3, 4),
    horikawa=W("horikawa")[:1] + own("horikawa", 1) + W("horikawa")[1:] + own("horikawa", 2),
    shiomi=own("shiomi", 1, 2, 3),
    shinjiko=W("shinjiko")[:1] + own("shinjiko", 1, 2) + W("shinjiko")[1:2] + own("shinjiko", 3) + W("shinjiko")[2:],
)

D1, D2 = "2026-12-03", "2026-12-05"
AM = "https://www.adachi-museum.or.jp"
U = dict(
    shuttle=f"{AM}/shuttle-bus/", shuttle_pdf=f"{AM}/admin/wp-content/uploads/2026/02/7b131204c455791bbc12556d99e34841.pdf",
    hours=f"{AM}/hours-admission", faq=f"{AM}/faq", cafes=f"{AM}/cafes", tea=f"{AM}/tea_house", gardens=f"{AM}/gardens", en=f"{AM}/en/",
    engei="https://www.engei-ap.net/%E5%96%B6%E6%A5%AD%E6%99%82%E9%96%93-%E5%AE%89%E6%9D%A5%E7%AF%80%E5%85%AC%E6%BC%94%E9%91%91%E8%B3%9E%E6%96%99%E9%87%91/",
    engei_cal="https://www.engei-ap.net/%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%82%AB%E3%83%AC%E3%83%B3%E3%83%80%E3%83%BC/",
    yk_engei="https://yasugi-kankou.com/spot/yasugibushi-performance-hall/",
    sagino="https://www.saginoyusou.com/onsen/index.html", yk_sagino="https://yasugi-kankou.com/spot/saginoyu-onsen/",
    castle="https://www.matsue-castle.jp/userguide/index", hori="https://www.matsue-horikawameguri.jp/price/",
    buke="https://www.matsue-bukeyashiki.jp/price/", hearn="https://www.hearn-museum-matsue.jp/userguide.html",
    lake="https://matsue-bus.jp/lakeline", lake_reg="https://matsue-bus.jp/wp-content/uploads/2026/11/Lakeline-Regular-English.pdf",
    lake_yome="https://matsue-bus.jp/wp-content/uploads/2024/11/Lakeline1001-yome-english.pdf",
    art="https://www.shimane-art-museum.jp/visit/", sunset_km="https://www.kankou-matsue.jp/omoshiro/sunset/266",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s3312.html",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("JR松江→安来 平日 朝", q("松江", "安来", D1, "07:50"), "普通 8:01→8:27（420円）。特急7:57→8:16（特急料金が別）"),
    ("JR松江→安来 土曜 朝", q("松江", "安来", D2, "07:50"), "普通 8:34→8:59（420円）。8:01の普通は平日だけ"),
    ("JR松江→安来 9時台（平日・土曜）", q("松江", "安来", D1, "09:35"), "普通 9:37→10:04（420円）。土曜（12/5）も同じ"),
    ("JR安来→松江 昼（平日・土曜）", q("安来", "松江", D1, "12:15"), "普通 12:27→12:58（420円）。特急12:34→12:49。土曜も同じ"),
    ("JR安来→松江 午後（平日・土曜）", q("安来", "松江", D1, "14:50"), "特急15:05→15:19（乗車券420円＋特急料金760円）、普通15:45→16:09。土曜も同じ"),
    ("JR松江駅→国宝松江城県庁前（市営バス）", q("松江", "国宝松江城県庁前〔松江市営バス〕", D1, "13:00"), "13:10 北循環線外回り（1番のりば）→13:16ごろ、250円。土曜（12/5）も同じ"),
    ("足立美術館 無料シャトルバス（2026年3月14日〜2027年3月のJRダイヤ改正まで）", U["shuttle_pdf"],
     "安来駅発 8:50・9:20・9:50・10:15・10:45・11:05・11:30・11:55・12:30・13:00・13:30・14:00・14:30・15:05・15:30・15:55・16:25（約20分）。美術館発 9:15・9:50・10:15・10:35・11:05・11:30・12:00・12:30・12:55・13:30・14:00・14:30・15:00・15:30・15:55・16:30・17:10。定員25名、先着順・予約不可。帰りは美術館入口で整理券"),
    ("足立美術館 開館時間・入館料（公式）", U["hours"], "4〜9月 9:00〜17:30、10〜3月 9:00〜17:00、年中無休（新館のみ展示替え休館）。大人2,500円、大学生2,000円、高校生1,000円、小中学生500円。クレジットカード・iD可。音声ガイド（日本語・英語）600円。受付横に無料コインロッカー（100円返却式）"),
    ("足立美術館 よくある質問（公式）", U["faq"], "2時間以上がおすすめ、最終入場時刻なし、再入館不可。庭園は館内から見る鑑賞式。庭園は撮影可、美術品は撮影禁止。三脚・ドローン不可。さぎの湯温泉は美術館前すぐ"),
    ("足立美術館 喫茶室（公式）", U["cafes"], "喫茶室大観：お食事11:00〜15:00（ラストオーダー）、しまね和牛ビーフカレー1,800円など。喫茶室翠：枯山水庭を一望、飲み物1,000円〜。どちらも9:00〜閉館、予約不可、喫茶室のみの利用不可、クレジットカード可"),
    ("足立美術館 茶室 寿楽庵（公式）", U["tea"], "見学料・抹茶料1,500円。椅子席。壁をくり抜いた「生の掛軸」"),
    ("足立美術館 日本庭園（公式）", U["gardens"], "庭園日本一23年連続、ミシュラン・グリーンガイド三つ星。枯山水庭・苔庭・白砂青松庭・池庭・亀鶴の滝（15m）・生の額絵・生の掛軸"),
    ("安来節演芸館 営業時間・公演料金（公式）", U["engei"], "10:00〜17:00、火曜休み（祝日なら次の平日）、12/29〜1/3休み。安来節公演は土日祝 11:20〜12:00・13:20〜14:00。平日はバーチャルシアター。大人1,000円、小中学生500円"),
    ("安来節演芸館（安来市観光協会）", U["yk_engei"], "どじょうすくい踊りの体験コーナー（各回5名）"),
    ("さぎの湯荘 温泉（公式）", U["sagino"], "日帰り入浴 12:30〜15:00（受付14:00まで）、18:00〜20:30（受付19:30まで）、15:00〜18:00は利用不可。大人1,000円・子供300円。タオル販売200円、バスタオル貸出200円。貸切風呂（白露・岩露）50分、入浴料1,000円＋貸切料1,000円、受付12:30〜14:00"),
    ("さぎの湯温泉（安来市観光協会）", U["yk_sagino"], "神亀年間（724〜729年）に湧き出したと伝わる。足立美術館のすぐ近く"),
    ("松江城 ご利用案内（公式）", U["castle"], "天守10〜3月 8:30〜17:00（受付16:30）、4〜9月 8:30〜18:00（受付17:30）。大人1,200円"),
    ("堀川めぐり 料金・時刻表（公式）", U["hori"], "10〜2月 9:00〜16:00、3〜9月 9:00〜17:00。大手前広場15〜20分間隔。一日乗船券 大人2,000円"),
    ("武家屋敷・小泉八雲記念館（公式）", U["hearn"], "10〜3月 9:00〜17:00（受付16:30）。武家屋敷400円、記念館600円"),
    ("レイクライン（松江市交通局）", U["lake"], "1回250円、1日乗車券700円（2026年4月から）。通常ルートはJR松江駅9:00〜15:30の毎時0・30分発、松江城（大手前）まで10分"),
    ("レイクライン 嫁ヶ島ルート（2024年10月1日改正）", U["lake_yome"], "10〜2月 JR松江駅16:00発→小泉八雲記念館前16:16→県立美術館16:35→嫁ヶ島夕日公園16:44"),
    ("島根県立美術館 来館案内（公式）", U["art"], "10〜2月 10:00〜18:30、3〜9月 10:00〜日没後30分。火曜・12/28〜1/1休み"),
    ("日の入り 松江 2026年12月（国立天文台）", U["sun_dec"], "12/1 16:55、12/15 16:56、12/31 17:05"),
]]

N_ENGEI_NY = notice("年末年始は休み", "Closed over New Year", "安来節演芸館は12月29日〜1月3日が休みです。",
                    "The Yasugi-bushi theatre is closed 29 December – 3 January.", U["engei"], start="2026-12-15", to="2027-01-03")
N_ART_NY = notice("美術館は12月28日〜1月1日が休み", "Art museum closed 28 Dec – 1 Jan",
                  "湖岸の芝生にはいつでも出られますが、県立美術館の建物は12月28日〜1月1日と毎週火曜が休みです。",
                  "The lakeside lawn is always open, but the museum building is closed 28 December – 1 January and every Tuesday.",
                  U["art"], start="2026-12-15", to="2027-01-01")
SHUTTLE_ROWS = [
    row("bus", "安来駅発 8:50・9:20・9:50・10:15・10:45・11:05・11:30・11:55・12:30・13:00・13:30・14:00・14:30・15:05・15:30・15:55・16:25（約20分）",
        "From Yasugi 8:50, 9:20, 9:50, 10:15, 10:45, 11:05, 11:30, 11:55, 12:30, 13:00, 13:30, 14:00, 14:30, 15:05, 15:30, 15:55, 16:25 (about 20 min)"),
    row("bus", "美術館発 9:15・9:50・10:15・10:35・11:05・11:30・12:00・12:30・12:55・13:30・14:00・14:30・15:00・15:30・15:55・16:30・17:10",
        "From the museum 9:15, 9:50, 10:15, 10:35, 11:05, 11:30, 12:00, 12:30, 12:55, 13:30, 14:00, 14:30, 15:00, 15:30, 15:55, 16:30, 17:10"),
    row("fee", "シャトルバス無料、JR松江→安来420円", "Shuttle free; JR Matsue → Yasugi ¥420")]

S = dict(
    yasugi=dict(
        name=T("JR松江駅から安来駅へ、無料シャトルバス", "JR Matsue to Yasugi, then the free shuttle"), kind=T("駅・美術館のシャトルバス", "Station and museum shuttle"),
        caution=T("シャトルは定員25人・予約なし。帰りは美術館の入口で整理券", "Shuttle: 25 seats, no booking. For the return, take a numbered ticket at the museum entrance"),
        blurb=T("松江から山陰本線の普通電車で約25分の安来（やすぎ）へ。駅前から足立美術館の無料シャトルバスで20分。",
                "About 25 minutes on a local San’in Line train from Matsue to Yasugi, then 20 minutes on the Adachi Museum’s free shuttle bus."),
        lat=35.42806, lng=133.25925,
        body=T("・JR松江→安来は普通電車で25〜27分、420円。特急なら15分ほどですが、特急料金が別にかかります。\n"
               "・シャトルバスは毎日17往復、無料。安来駅の駅舎を出て右へ15mの、駅前バスターミナル2番のりばから出ます。定員25人で、満席だと乗れません（予約なし、先着順）。\n"
               "・帰りの便は、美術館の入口のカウンターで、乗る便の整理券を人数分もらいます。\n"
               "・混んでいるときは、大きなスーツケースを車内に持ち込めないことがあります（トランクなし）。大きな荷物は安来駅のコインロッカーか有料の手荷物預かりへ。\n"
               "・写真は2025年1月。",
               "• JR Matsue → Yasugi takes 25–27 minutes by local train, ¥420. A limited express takes about 15 minutes but costs extra.\n"
               "• The free shuttle runs 17 times a day each way. It leaves from stop 2 in the station bus terminal, 15 m to the right as you leave the station building. It seats 25 and you can’t board when it’s full (no bookings, first come first served).\n"
               "• For the return, collect numbered tickets for your bus at the counter by the museum entrance.\n"
               "• When busy, large suitcases may not be allowed on board (there’s no luggage hold). Use the coin lockers or the paid luggage service at Yasugi Station.\n"
               "• Photos from January 2025."),
        gmaps=[gm("JR安来駅（シャトルバス 2番のりば）", "JR Yasugi Station (shuttle, stop 2)", 35.42806, 133.25925, "安来駅"),
               gm("JR松江駅", "JR Matsue Station", 35.46420, 133.06290, "JR松江駅")],
        links=[link("official", "無料シャトルバスの時刻表（PDF）", "Free shuttle timetable (PDF, Japanese)", U["shuttle_pdf"]),
               link("official", "シャトルバスのご案内", "Shuttle bus information (Japanese)", U["shuttle"])],
        rows=SHUTTLE_ROWS,
        tip=T("シャトルバスは足立美術館の公式の時刻表（2026年3月14日〜2027年3月のJRダイヤ改正まで）、JRの時刻と運賃は乗換案内（2026年12月3日・5日）で確かめました。",
              "Shuttle times from the museum’s official timetable (14 March 2026 until the JR timetable change in March 2027); JR times and fares from a route planner (3 and 5 December 2026).")),

    adachi=dict(
        name=T("足立美術館（あだちびじゅつかん）", "Adachi Museum of Art"), kind=T("美術館と日本庭園（大人2,500円）", "Museum and Japanese garden (¥2,500)"),
        caution=T("再入館できません。庭は館内から眺めるだけで、中には入れません", "No re-entry. The garden is viewed from inside; you can’t walk in it"),
        blurb=T("白い砂と松の向こうに、本物の山が庭の一部のように重なります。窓の枠を額に見立てて、建物の中から眺める庭です。",
                "Beyond the white sand and pines, real mountains seem part of the garden. You look at it from inside, through windows that frame it like paintings."),
        lat=35.38084, lng=133.19547,
        body=T("アメリカの日本庭園の専門誌のランキングで、23年続けて日本一に選ばれている庭です（公式サイト）。枯山水の庭、苔の庭、横山大観の絵をもとにした白砂青松の庭、池の庭、山の上から落ちる高さ15mの亀鶴の滝。窓の枠が額縁になる「生の額絵」、壁の穴が掛け軸になる「生の掛軸」もあります。横山大観などの日本画や、北大路魯山人の器も見られます。\n\n"
               "・大人2,500円（大学生2,000円、高校生1,000円、小中学生500円）。クレジットカード・iDが使えます。\n"
               "・4〜9月 9:00〜17:30、10〜3月 9:00〜17:00、年中無休（新館だけ展示替えの休みあり）。最終入場の時刻はなく、閉館の時刻に全館が閉まります。ゆっくり見るなら2時間以上。\n"
               "・一度出ると、もう一度は入れません。お昼は館内で。喫茶室「大観」は池の庭に面していて、お食事は11:00から（ラストオーダー15:00）。しまね和牛のビーフカレー（1,800円）などの軽い食事があります。喫茶室「翠」は枯山水の庭を見ながら飲み物とデザート、茶室「寿楽庵」は椅子席でお抹茶（見学料・抹茶料1,500円）。どれも予約はできず、喫茶だけの利用もできません。\n"
               "・庭は撮影できますが、美術品は撮影禁止。三脚は使えません。大きな荷物は受付横の無料コインロッカー（100円が戻るもの）へ。\n"
               "・音声ガイドは日本語と英語（600円）。\n"
               "・写真は2025年1月25日。冬でも松の緑がきれいです。",
               "Its garden has been ranked Japan’s best for 23 years running by an American journal of Japanese gardens (museum website). There is a dry landscape garden, a moss garden, a white-sand-and-pine garden based on a painting by Yokoyama Taikan, a pond garden, and the 15-metre Kikaku Falls on the hill beyond. Windows frame the view as “living paintings” and a hole in a wall becomes a “living hanging scroll”. Inside are Japanese paintings by Yokoyama Taikan and others, and ceramics by Kitaoji Rosanjin.\n\n"
               "• Adults ¥2,500 (university ¥2,000, high school ¥1,000, elementary and junior high ¥500). Credit cards and iD accepted.\n"
               "• April–September 9:00–17:30, October–March 9:00–17:00, open every day (only the new wing closes for exhibition changes). There’s no last-entry time; the whole museum closes at closing time. Allow at least two hours.\n"
               "• Once you leave you can’t go back in, so eat inside. The Taikan café overlooks the pond garden and serves light meals such as Shimane wagyu beef curry (¥1,800) from 11:00, last order 15:00. The Midori café has drinks and desserts facing the dry garden, and the Juraku-an tea room serves matcha at tables (¥1,500 including the visit). No bookings, and they’re for museum visitors only.\n"
               "• You may photograph the garden but not the artworks. No tripods. Leave big bags in the free coin lockers by the reception (the ¥100 coin comes back).\n"
               "• Audio guide in Japanese or English, ¥600.\n"
               "• Photos from 25 January 2025: the pines stay green even in winter."),
        gmaps=[gm("足立美術館", "Adachi Museum of Art", 35.38084, 133.19547, "足立美術館")],
        links=[link("official", "開館時間・入館料", "Hours and admission", U["hours"], f"{AM}/en/hours-admission"),
               link("official", "喫茶室（大観・翠）", "Cafés (Japanese)", U["cafes"]),
               link("official", "よくある質問", "FAQ (Japanese)", U["faq"])],
        rows=[row("hours", "4〜9月 9:00〜17:30、10〜3月 9:00〜17:00（最終入場の時刻なし）", "Apr–Sep 9:00–17:30, Oct–Mar 9:00–17:00 (no last-entry time)"),
              row("fee", "大人2,500円（カード・iD可）", "Adults ¥2,500 (cards and iD accepted)"),
              row("closed", "なし（新館だけ展示替えの休みあり）", "None (the new wing closes for exhibition changes)")],
        tip=T("時間・料金・喫茶室・撮影のきまりは足立美術館の公式サイト（開館時間・入館料、よくある質問、喫茶室、茶室、日本庭園）で確かめました。",
              "Hours, fees, cafés and photo rules from the museum’s website (hours and admission, FAQ, cafés, tea room, gardens).")),

    engeikan=dict(
        name=T("安来節演芸館（やすぎぶしえんげいかん）", "Yasugi-bushi theatre"), kind=T("郷土の唄と踊り（公演は土日祝）", "Local song and dance (shows at weekends and on holidays)"),
        caution=T("公演は土日祝だけ（11:20・13:20）。火曜休み", "Shows only at weekends and on holidays (11:20, 13:20). Closed Tuesdays"),
        blurb=T("「あらえっさっさ〜」のかけ声で知られる、安来節の唄と銭太鼓、どじょうすくい踊り。美術館から歩いて5分ほど。",
                "Yasugi-bushi folk song, coin drums and the comic loach-scooping dance, known for its cry of “Ara essassa!”. About 5 minutes’ walk from the museum."),
        lat=35.38108, lng=133.19733,
        body=T("・土日祝に1日2回の公演：11:20〜12:00と13:20〜14:00。平日は公演がなく、映像の「バーチャルシアター」を上映しています。予定が変わることがあるので、公式のイベントカレンダーで確かめてください。\n"
               "・大人1,000円、小中学生500円。10:00〜17:00、火曜休み（祝日なら次の平日）、12月29日〜1月3日休み。\n"
               "・舞台の上で、どじょうすくい踊りを一緒に踊る体験もあります（各回5人。安来市観光協会）。\n"
               "・写真は Wikimedia Commons（館の前の大きなどじょうの像）。",
               "• Two shows a day at weekends and on holidays: 11:20–12:00 and 13:20–14:00. On weekdays there are no live shows, only a video “virtual theatre”. Plans can change, so check the official event calendar.\n"
               "• ¥1,000 for adults, ¥500 for elementary and junior-high pupils. Open 10:00–17:00, closed Tuesdays (the next weekday after a holiday) and 29 December – 3 January.\n"
               "• You can join the loach-scooping dance on stage (five people per show; Yasugi Tourism Association).\n"
               "• Photo from Wikimedia Commons (the big loach figure outside)."),
        gmaps=[gm("安来節演芸館", "Yasugi-bushi theatre", 35.38108, 133.19733, "安来節演芸館")],
        links=[link("official", "営業時間・公演料金", "Hours and show prices (Japanese)", U["engei"]),
               link("timetable", "イベント・公演カレンダー", "Event calendar (Japanese)", U["engei_cal"])],
        rows=[row("hours", "公演 土日祝 11:20〜12:00・13:20〜14:00（館は10:00〜17:00）", "Shows weekends/holidays 11:20–12:00, 13:20–14:00 (open 10:00–17:00)"),
              row("fee", "大人1,000円、小中学生500円", "Adults ¥1,000; elementary/junior high ¥500"),
              row("closed", "火曜（祝日なら次の平日）、12月29日〜1月3日", "Tuesdays (next weekday after a holiday); 29 Dec – 3 Jan")],
        notices=[N_ENGEI_NY],
        tip=T("時間・料金・休みは安来節演芸館の公式サイト、体験は安来市観光協会の案内で確かめました。",
              "Hours, prices and closing days from the theatre’s website; the dance experience from the Yasugi Tourism Association.")),

    sagino=dict(
        name=T("さぎの湯荘の日帰り入浴（さぎの湯温泉）", "Day bath at Saginoyu-so (Saginoyu Onsen)"), kind=T("温泉（日帰り入浴1,000円）", "Hot spring (day bath ¥1,000)"),
        caution=T("日帰り入浴の受付は14:00まで（15:00〜18:00は入れません）。タトゥーの決まりは要確認",
                  "Day-bath entry until 14:00 (no bathing 15:00–18:00). Tattoo policy: please check"),
        blurb=T("足立美術館の目の前の温泉旅館。奈良時代に湧いたと伝わる、さぎの湯温泉のお湯につかってから松江に戻れます。",
                "An onsen inn right opposite the Adachi Museum. Soak in Saginoyu’s waters, said to have sprung up in the 8th century, before heading back to Matsue."),
        lat=35.38038, lng=133.19613,
        body=T("・日帰り入浴：12:30〜15:00（受付は14:00まで）と18:00〜20:30（受付は19:30まで）。15:00〜18:00は入れません。大人1,000円、子ども300円。タオルは販売200円、バスタオルは貸し出し200円（持っていれば持参）。\n"
               "・貸切風呂（内湯「白露」と露天「岩露」）もあり、50分で入浴料1,000円＋貸切料1,000円、受付は12:30〜14:00（公式サイト）。\n"
               "・タトゥーについての決まりは公式サイトに書かれていません（要確認）。\n"
               "・さぎの湯温泉は、神亀年間（724〜729年）に湧き出したと伝わる温泉です（安来市観光協会）。\n"
               "・写真は2025年1月。",
               "• Day bathing: 12:30–15:00 (entry until 14:00) and 18:00–20:30 (entry until 19:30); not available 15:00–18:00. ¥1,000 for adults, ¥300 for children. Towels ¥200 to buy, bath towels ¥200 to borrow (bring your own if you have one).\n"
               "• Private baths (the indoor “Shiratsuyu” and the open-air “Iwatsuyu”) are available for 50 minutes: ¥1,000 bathing fee plus ¥1,000 for the room, booked 12:30–14:00 (official site).\n"
               "• The official site doesn’t give a tattoo policy (please check).\n"
               "• Saginoyu Onsen is said to have sprung up between 724 and 729 (Yasugi Tourism Association).\n"
               "• Photos from January 2025."),
        gmaps=[gm("さぎの湯荘", "Saginoyu-so", 35.38038, 133.19613, "さぎの湯荘")],
        links=[link("official", "さぎの湯荘（温泉・日帰り入浴）", "Saginoyu-so baths (Japanese)", U["sagino"])],
        rows=[row("hours", "日帰り入浴 12:30〜15:00（受付14:00まで）、18:00〜20:30（受付19:30まで）", "Day bath 12:30–15:00 (entry until 14:00), 18:00–20:30 (entry until 19:30)"),
              row("fee", "大人1,000円（貸切風呂は＋1,000円）", "Adults ¥1,000 (private bath +¥1,000)")],
        tip=T("時間・料金・貸切風呂はさぎの湯荘の公式サイトで確かめました。タトゥーの決まりは書かれていませんでした。",
              "Hours, fees and private baths from the Saginoyu-so website, which gives no tattoo policy.")),

    castle=dict(
        name=T("松江城（まつえじょう）", "Matsue Castle"), kind=T("城（天守は国宝）", "Castle (the keep is a National Treasure)"),
        blurb=T("江戸時代の天守が残る12のお城のひとつ。黒い板張りの天守のいちばん上から、松江の町と宍道湖を見渡します。",
                "One of the twelve castles whose original Edo-period keep survives. Look out over Matsue and Lake Shinji from the top of the black keep."),
        lat=35.47522, lng=133.05080,
        body=T("・天守は大人1,200円、小中学生無料。10〜3月 8:30〜17:00（受付16:30まで）、4〜9月 8:30〜18:00（受付17:30まで）、年中無休。天守では靴をぬぎます。\n"
               "・JR松江駅からレイクラインで10分（1回250円、交通系ICカード可）。\n"
               "・松江だけでまる1日あるなら、「松江 城下町と宍道湖の夕日」のマップに詳しく書いてあります。\n"
               "・写真は2024年9月。",
               "• Keep: ¥1,200 for adults, free for elementary and junior-high pupils. October–March 8:30–17:00 (last entry 16:30), April–September 8:30–18:00 (last entry 17:30), open every day. Shoes off inside.\n"
               "• 10 minutes from JR Matsue Station on the Lake Line bus (¥250, IC cards OK).\n"
               "• With a whole day in Matsue, see the “Matsue: castle town & Lake Shinji sunset” map.\n"
               "• Photos from September 2024."),
        gmaps=[gm("松江城 天守", "Matsue Castle keep", 35.47522, 133.05080, "松江城")],
        links=[link("official", "松江城 ご利用案内", "Matsue Castle visitor guide (Japanese)", U["castle"]),
               link("info", "松江 城下町と宍道湖の夕日（このサイトのマップ）", "Matsue: castle town & Lake Shinji sunset (map on this site)", "../matsue-city/")],
        rows=[row("hours", "天守 10〜3月 8:30〜17:00（受付16:30）、4〜9月 8:30〜18:00", "Keep: Oct–Mar 8:30–17:00 (last entry 16:30), Apr–Sep 8:30–18:00"),
              row("fee", "大人1,200円", "Adults ¥1,200")],
        tip=T("時間・料金は松江城の公式サイト、バスは松江市交通局で確かめました。", "Hours and fees from the castle website; buses from Matsue City Transportation.")),

    horikawa=dict(
        name=T("堀川めぐり（ほりかわめぐり）", "Horikawa moat boat tour"), kind=T("お堀の遊覧船（約50分）", "Moat boat tour (about 50 min)"),
        caution=T("最終の受付は10〜2月 15:50、3〜9月 16:50ごろ", "Last boarding about 15:50 Oct–Feb, 16:50 Mar–Sep"),
        blurb=T("お城を囲むお堀を、屋根のついた小さな船で約50分。冬はこたつ船になります。",
                "A 50-minute ride round the castle moats in a small covered boat, with kotatsu heaters in winter."),
        lat=35.47210, lng=133.05250,
        body=T("・一日乗船券 大人2,000円（その日は乗り降り自由）。10〜2月 9:00〜16:00、3〜9月 9:00〜17:00。大手前広場からは15〜20分ごと。\n"
               "・低い橋の下では屋根を下げて通ります。船の中では靴をぬいで座ります。\n"
               "・写真は1・3枚目が Wikimedia Commons、2・4枚目は2024年9月。",
               "• One-day ticket ¥2,000 for adults (get on and off all day). October–February 9:00–16:00, March–September 9:00–17:00; every 15–20 minutes from Otemae Hiroba.\n"
               "• The roof comes down under low bridges. You sit on the floor with your shoes off.\n"
               "• Photos 1 and 3 from Wikimedia Commons; 2 and 4 from September 2024."),
        gmaps=[gm("堀川めぐり 大手前広場乗船場", "Horikawa boats, Otemae Hiroba pier", 35.47210, 133.05250, "堀川遊覧船 大手前広場乗船場")],
        links=[link("official", "堀川めぐり（料金・時刻表）", "Horikawa boats (Japanese)", U["hori"])],
        rows=[row("hours", "10〜2月 9:00〜16:00、3〜9月 9:00〜17:00", "Oct–Feb 9:00–16:00, Mar–Sep 9:00–17:00"),
              row("fee", "一日乗船券 大人2,000円", "One-day ticket ¥2,000")],
        tip=T("料金・時間は堀川めぐりの公式サイトで確かめました。", "Fares and times from the Horikawa boat website.")),

    shiomi=dict(
        name=T("塩見縄手（しおみなわて）", "Shiomi Nawate"), kind=T("武家屋敷の通り", "Samurai street"),
        blurb=T("お堀に沿って、黒い板塀と松が続く武士の屋敷町。小泉八雲（ラフカディオ・ハーン）の旧居と記念館もこの通りに。",
                "A samurai street of black board fences and pines along the moat, with Lafcadio Hearn’s former home and memorial museum."),
        lat=35.47870, lng=133.04930,
        body=T("・武家屋敷は大人400円、小泉八雲記念館は大人600円（旧居との共通券800円）。10〜3月はどちらも9:00〜17:00（受付16:30まで）。\n"
               "・通りを歩くだけでも。小泉八雲記念館前のバス停から、レイクラインの夕日の便に乗れます。\n"
               "・写真は2024年9月。",
               "• Samurai Residence ¥400; Lafcadio Hearn Memorial Museum ¥600 (¥800 with his former home). From October to March both are open 9:00–17:00 (last entry 16:30).\n"
               "• Even just walking the street is worthwhile. The sunset Lake Line bus stops at Koizumi Yakumo Kinenkan-mae.\n"
               "• Photos from September 2024."),
        gmaps=[gm("塩見縄手", "Shiomi Nawate", 35.47870, 133.04930, "塩見縄手")],
        links=[link("official", "小泉八雲記念館", "Lafcadio Hearn Memorial Museum (Japanese)", U["hearn"]),
               link("official", "武家屋敷", "Samurai Residence (Japanese)", U["buke"])],
        rows=[row("hours", "10〜3月 9:00〜17:00（受付16:30）、4〜9月 9:00〜18:00", "Oct–Mar 9:00–17:00 (last entry 16:30), Apr–Sep 9:00–18:00"),
              row("fee", "武家屋敷400円、小泉八雲記念館600円", "Samurai Residence ¥400; Hearn museum ¥600")],
        tip=T("時間・料金は武家屋敷と小泉八雲記念館の公式サイトで確かめました。", "Hours and fees from the Samurai Residence and Hearn museum websites.")),

    shinjiko=dict(
        name=T("宍道湖（しんじこ）の夕日", "Sunset over Lake Shinji"), kind=T("湖岸の夕日（島根県立美術館の前）", "Lakeside sunset (by the Shimane Art Museum)"),
        blurb=T("湖に浮かぶ小さな嫁ヶ島の向こうに日が沈みます。日の入りの30〜40分前に湖岸へ。",
                "The sun goes down beyond tiny Yomegashima island. Be on the shore 30–40 minutes before sunset."),
        lat=35.45950, lng=133.05160,
        body=T("・JR松江駅から歩いて15分ほど。島根県立美術館の横の芝生には、湖に向かってうさぎの像が並んでいます。美術館の1階ロビーは無料で、寒い日はガラス越しに眺められます（10〜2月は18:30まで、3〜9月は日の入りの30分後まで。火曜休み）。\n"
               "・日の入り（松江）：12月は16:55〜17:05、1月17:05〜17:35、2月17:35〜18:00、3月18:00〜18:25、6〜7月は19:15〜19:30ごろ、10月17:50〜17:15。\n"
               "・レイクラインの夕日の便（嫁ヶ島ルート）は、10〜2月ならJR松江駅16:00・16:30発で県立美術館16:35・17:06着。\n"
               "・夕日のあとは、駅のまわりで晩ごはん。\n"
               "・写真は1・4・6枚目が Wikimedia Commons、ほかは2024年9月。",
               "• About 15 minutes’ walk from JR Matsue Station. On the lawn beside the Shimane Art Museum, bronze rabbits face the lake. The museum’s ground-floor lobby is free, so on a cold day you can watch through the glass (until 18:30 October–February, until 30 minutes after sunset March–September; closed Tuesdays).\n"
               "• Sunset in Matsue: December 16:55–17:05, January 17:05–17:35, February 17:35–18:00, March 18:00–18:25, June–July about 19:15–19:30, October 17:50–17:15.\n"
               "• From October to February the Lake Line sunset buses (Yomegashima route) leave JR Matsue at 16:00 and 16:30, reaching the art museum at 16:35 and 17:06.\n"
               "• Afterwards, dinner near the station.\n"
               "• Photos 1, 4 and 6 from Wikimedia Commons; the rest from September 2024."),
        gmaps=[gm("島根県立美術館前の湖岸", "Lakeshore by the Shimane Art Museum", 35.45950, 133.05160, "島根県立美術館")],
        links=[link("info", "今日の日の入りの時刻（松江観光協会）", "Today’s sunset time (Japanese)", U["sunset_km"]),
               link("timetable", "嫁ヶ島ルートの時刻表（英語、PDF）", "Yomegashima route timetable (PDF, English)", U["lake_yome"])],
        rows=[row("closed", "美術館：火曜、12月28日〜1月1日（湖岸はいつでも）", "Museum: Tuesdays, 28 Dec – 1 Jan (the lakeshore is always open)")],
        notices=[N_ART_NY],
        tip=T("日の入りは国立天文台の暦計算室（松江）、美術館は公式サイト、夕日の便はレイクラインの公式の時刻表で確かめました。",
              "Sunset times from the National Astronomical Observatory (Matsue); the museum from its website; sunset buses from the Lake Line timetable.")),
)

LATE = dict(
    file=f"{ID}.json", course="late",
    order=["yasugi", "adachi", "engeikan", "sagino", "shinjiko"],
    default=["adachi", "sagino", "shinjiko"],
    spots=dict(
        yasugi=dict(pre=T("JR松江9:37発の普通電車で安来10:04着（平日も土日祝も同じ）。10:15のシャトルバスで美術館に10:35着。",
                          "The 9:37 local train from JR Matsue reaches Yasugi at 10:04 (every day). The 10:15 shuttle gets you to the museum at 10:35."),
                    time=(DEP, "JR松江 9:37", "JR Matsue 9:37")),
        adachi=dict(pre=T("庭と日本画をゆっくり。12時ごろ、館内の喫茶室「大観」でお昼にします（お食事は11:00〜15:00）。",
                          "Take your time with the garden and the paintings, and have lunch around 12:00 at the Taikan café inside (meals 11:00–15:00)."),
                    time=(VIS, "10:35〜13:00", "10:35–13:00")),
        engeikan=dict(pre=T("土日祝なら、美術館から歩いて5分の安来節演芸館で13:20の公演を。終わったら14:30のシャトルバスへ。",
                            "At weekends and on holidays, walk 5 minutes to the theatre for the 13:20 show, then catch the 14:30 shuttle."),
                      time=(VIS, "13:15〜14:05（土日祝）", "13:15–14:05 (weekends/holidays)")),
        sagino=dict(pre=T("美術館の向かいの温泉で、ひと風呂。日帰り入浴の受付は14:00まで。上がったら14:30のシャトルバスで安来駅へ。",
                          "Cross the road for a soak. Day-bath entry closes at 14:00. Then the 14:30 shuttle back to Yasugi."),
                    time=(VIS, "13:05〜14:15", "13:05–14:15")),
        shinjiko=dict(pre=T("安来駅14:50着。15:05の特急（14分、乗車券に特急料金760円が追加）か、15:45の普通（16:09着）で松江へ。12月の日の入りは16:55ごろなので、駅から湖岸へ歩いて15分。3〜9月は日の入りまで時間があるので、ホテルでひと休みしてから。",
                            "Back at Yasugi at 14:50. Take the 15:05 limited express (14 minutes, ¥760 express fee on top) or the 15:45 local (16:09) to Matsue. In December the sun sets about 16:55, so walk 15 minutes from the station to the lake. From March to September there is time to rest at your hotel first."),
                      time=(VIS, "16:25〜17:15（12月）", "16:25–17:15 (December)")),
    ),
)

EARLY = dict(
    file=f"{ID}-early.json", course="early",
    order=["yasugi", "adachi", "castle", "horikawa", "shiomi", "shinjiko"],
    default=["adachi", "castle", "horikawa", "shiomi", "shinjiko"],
    spots=dict(
        yasugi=dict(pre=T("JR松江8:34発の普通電車で安来8:59着（平日も土日祝も同じ）。9:20のシャトルバスで美術館に9:40着。平日は8:01発（8:27着）に乗れば、8:50のシャトルで開館の9:00すぎに着きます。",
                          "The 8:34 local train from JR Matsue reaches Yasugi at 8:59 (every day); the 9:20 shuttle gets you to the museum at 9:40. On weekdays, the 8:01 train (8:27) connects with the 8:50 shuttle, arriving just after the 9:00 opening."),
                    time=(DEP, "JR松江 8:34", "JR Matsue 8:34")),
        adachi=dict(pre=T("朝のうちに庭をひと回り。お昼は11:00から、館内の喫茶室「大観」で早めに。12:00のシャトルバスに乗るので、11:50ごろ出口へ。",
                          "Go round the garden in the morning and have an early lunch at the Taikan café from 11:00. You’ll take the 12:00 shuttle, so head for the exit around 11:50."),
                    time=(VIS, "9:40〜11:50", "9:40–11:50")),
        castle=dict(pre=T("12:00のシャトルで安来駅12:20着、12:27の普通で松江12:58着。駅前1番のりば13:10発の市営バス（北循環線外回り）で「国宝松江城県庁前」まで6分、250円（13:00のレイクラインに乗れればそれでも）。",
                          "The 12:00 shuttle reaches Yasugi at 12:20; the 12:27 local gets to Matsue at 12:58. From stop 1 outside the station, the 13:10 city bus (North Loop, outer circle) reaches Kokuho Matsuejo Kencho-mae in 6 minutes, ¥250 (or the 13:00 Lake Line bus if you can make it)."),
                    time=(VIS, "13:20〜14:30", "13:20–14:30")),
        horikawa=dict(pre=T("天守から大手前広場の乗り場へ歩いて8分。冬はこたつ船。", "Eight minutes’ walk from the keep to the Otemae Hiroba pier; kotatsu boats in winter."),
                      time=(VIS, "14:40〜15:35", "14:40–15:35")),
        shiomi=dict(pre=T("大手前広場から歩いて10分。通りを歩いて、10〜2月は小泉八雲記念館前16:16発のレイクライン（夕日の便）で県立美術館16:35着。乗れなければ、湖岸まで歩いて30分ほど（約2.3km）。",
                          "Ten minutes’ walk from the pier. Stroll the street, then from October to February catch the 16:16 sunset Lake Line bus from Koizumi Yakumo Kinenkan-mae to the art museum (16:35). If you miss it, the lakeshore is about 30 minutes’ walk (2.3 km)."),
                    time=(VIS, "15:45〜16:15", "15:45–16:15")),
        shinjiko=dict(pre=T("12月の日の入りは16:55ごろ。3〜9月は日の入りが遅いので、塩見縄手のあとに喫茶やホテルでひと休みしてから湖へ。",
                            "In December the sun sets about 16:55. From March to September it sets later, so rest at a café or your hotel after Shiomi Nawate before heading to the lake."),
                      time=(VIS, "16:35〜17:15（12月）", "16:35–17:15 (December)")),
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


for C in (LATE, EARLY):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    late = C is LATE
    picks = [N[k] for k in C["order"] if k != "yasugi"]
    auto = {str(N["yasugi"]): {"always": True}}
    if late:
        sections = [
            {"first": 1, "last": N["adachi"], "area": T("安来", "Yasugi"), "title": T("日本一の庭を、窓の額縁ごしに", "Japan’s top garden, framed by the windows")},
            {"first": N["engeikan"], "last": N["sagino"], "area": T("さぎの湯温泉", "Saginoyu Onsen"), "title": T("美術館の前で、温泉か安来節", "A soak or a folk show by the museum")},
            {"first": N["shinjiko"], "last": N["shinjiko"], "area": T("松江", "Matsue"), "title": T("松江に戻って、宍道湖の夕日", "Back to Matsue for the sunset")},
        ]
        hints = [
            h("engeikan", {"any": ns("engeikan"), "andAny": ns("sagino")}, "安来節（13:20〜14:00）とさぎの湯の日帰り入浴（受付14:00まで）は同じ時間です。土日祝は安来節、平日はさぎの湯がおすすめです。",
              "The Yasugi-bushi show (13:20–14:00) and the day bath (entry until 14:00) clash. Choose the show at weekends and on holidays, the bath on weekdays."),
            h("shinjiko", {"none": ns("engeikan", "sagino")}, "温泉も安来節も入れない日は、美術館を13:30か14:00のシャトルで出て、松江で少し早めに夕日の前の時間を過ごせます。",
              "Without the bath or the show, leave the museum on the 13:30 or 14:00 shuttle and have a little more time in Matsue before the sunset."),
        ]
    else:
        sections = [
            {"first": 1, "last": N["adachi"], "area": T("安来（午前）", "Yasugi (morning)"), "title": T("朝のうちに日本一の庭へ", "Japan’s top garden in the morning")},
            {"first": N["castle"], "last": N["shinjiko"], "area": T("松江（午後）", "Matsue (afternoon)"), "title": T("天守とお堀、宍道湖の夕日", "The keep, the moat and the sunset")},
        ]
        hints = [
            h("horikawa", {"any": ns("horikawa")}, "10〜2月は堀川めぐりの最終の受付が15:50ごろです。天守で時間を使いすぎないように。",
              "From October to February the last boat boarding is about 15:50, so don’t linger too long at the keep."),
        ]
    data = {
        "id": ID, "course": C["course"],
        "_note": "足立美術館（松江から1日。adachi/ のページ専用。形は eizan-line.json と同じ）。"
                 + ("late＝9時台に出て安来でゆっくり（温泉か安来節）、松江に戻って夕日。" if late else "early＝朝の足立美術館と、午後は松江（松江城・堀川めぐり・塩見縄手・夕日）。")
                 + "写真はオーナーの写真（2024-09-09・2025-01-25）と Wikimedia Commons（一覧は scripts/adachi_web_photos.json）。このファイルは scripts/build_adachi_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 1, "last": N["adachi"]} if late else {"first": 1, "last": N["shinjiko"]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。安来駅（松江からの電車とシャトルバス）は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": ns(*C["default"]), "auto": auto, "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]])
