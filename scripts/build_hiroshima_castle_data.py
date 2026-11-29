#!/usr/bin/env python3
"""広島 広島城と縮景園（広島駅から歩く）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_hiroshima_castle_data.py   （そのあと python3 scripts/sync_hiroshima_castle.py）
- data/routes/hiroshima-castle.json … 9時ごろに広島駅を出て、歩いて縮景園→広島県立美術館→広島城（天守の外観・二の丸・護国神社、お昼は三の丸）→
                                       ひろしま美術館→紙屋町・本通・八丁堀→お好み村で晩ごはん→路面電車で広島駅へ
- 平和記念公園と原爆ドームは別のマップ（hiroshima-peace）。広島市内を、エリアごとに別の1日にする（オーナーの決まり 2026-11-29）
- 早朝のコースは作っていない（縮景園・美術館・広島城は、開く時間に合わせて空く場所というほどの混み方の情報がないため）
- 月曜は県立美術館・ひろしま美術館とも休み（祝日は開館）。マップの入口と各スポットに書いてある
- 起点は広島駅〜八丁堀のあたりのホテル（各地の1日ルートの指示 2026-11-29）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 写真：広島駅と紙屋町・本通はオーナーの写真（広島のページ hiroshima/img から。2023-08・2026-02）。
  縮景園・県立美術館・広島城・ひろしま美術館・お好み村は Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/hiroshima_castle_web_photos.json）
- 広島城の天守は2026年3月22日で閉館（広島市）。外観と二の丸は見られる。天守の資料は2027年6月1日に開く「広島城三の丸歴史館」へ
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/hiroshima-castle"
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


WEB = json.load(open(f"{R}/scripts/hiroshima_castle_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    start=own("start", 3),
    shukkeien=W("shukkeien"),
    hpam=W("hpam"),
    castle=W("castle"),
    hma=W("hma"),
    town=own("town", 3),
    okomura=W("okomura"),
)

D1 = "2026-12-03"
U = dict(
    shukkeien="https://shukkeien.jp/", shukkeien_guide="https://shukkeien.jp/guide/",
    hpam="https://www.hpam.jp/museum/", hpam_use="https://www.hpam.jp/museum/utilization/index.html", hpam_access="https://www.hpam.jp/museum/access/index.html",
    castle_city="https://www.city.hiroshima.lg.jp/tourism-culture/history/1026883/1026891/1044406.html",
    rijo="https://www.rijo-castle.jp/",
    sannomaru="https://dive-hiroshima.com/explore/4455/",
    hma="https://www.hiroshima-museum.jp/", hma_guide="https://www.hiroshima-museum.jp/guide/index.html",
    okomura="http://okonomimura.jp/", hiroba="https://ekimae-hiroba.jp/",
    hiroden="https://www.hiroden.co.jp/", hiroden_ic="https://www.hiroden.co.jp/topics/2026/pdf/0604-mobirydays/20260701-use.pdf",
    peace="../hiroshima-peace/",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("広島駅→縮景園前（路面電車）平日 9時", q("広島駅〔広島電鉄〕", "縮景園前", D1, "09:00"), "9:02・9:04発→9:17着（八丁堀で白島線に乗り換え）、240円"),
    ("広島駅→原爆ドーム前（路面電車）", q("広島駅〔広島電鉄〕", "原爆ドーム前", D1, "09:00"), "広島駅9:02→八丁堀9:09（7分）"),
    ("広島電鉄 交通系ICカードの使い方（2026年7月1日から）", U["hiroden_ic"], "乗るときと降りるときに MOBIRY DAYS の読み取り機にタッチ。乗換制度は交通系ICカードでも使える（乗換指定電停で乗り換えると通しの運賃）"),
    ("縮景園 開園時間・入園料", U["shukkeien_guide"], "3/16〜9/15 9:00〜18:00（入園17:30まで）、9/16〜3/15 9:00〜17:00（入園16:30まで）。休み12/29〜12/31。一般350円、大学生150円、高校生以下・65歳以上無料"),
    ("縮景園 トップ", U["shukkeien"], "広島藩主浅野長晟が元和6年から別邸の庭園として築成、作庭は家老の上田宗箇。入口の左に泉水亭（土産・軽食）"),
    ("広島県立美術館 開館時間・観覧料", U["hpam_use"], "9:00〜17:00（入場16:30まで）、2026年9月24日〜2027年3月31日の金曜は19:00まで。休み：月曜（祝日・振替休日・一部の特別展の期間は開館）、年末年始12/25〜1/1、展示替期間。所蔵作品展 一般510円・大学生310円・高校生以下と65歳以上無料。縮景園との共通券 一般660円・大学生350円"),
    ("広島県立美術館 トップ", U["hpam"], "ダリの「ヴィーナスの夢」など1920〜30年代の美術、広島ゆかりの作品、約5,200点。ロビーや休憩室から縮景園が見える"),
    ("広島城天守の閉城（広島市）", U["castle_city"], "2026年9月30日更新。天守は令和8年3月22日で閉城。外観は鑑賞でき、解体の予定はない。広島城三の丸歴史館は令和9年6月1日に1階、10月1日に2階が開館予定"),
    ("広島城 公式", U["rijo"], "二の丸復元建物は4〜9月9:00〜17:30、10〜3月9:00〜16:30（入館は閉館30分前まで）、入館無料。休館12月8日（火）、12月29日〜31日。二の丸・三の丸エリアは引き続き利用できる"),
    ("広島城三の丸（Dive! Hiroshima）", U["sannomaru"], "2025年3月29日開業。飲食・体験・土産の5店舗。営業時間は店舗によって異なる、不定休"),
    ("ひろしま美術館 ご利用案内", U["hma_guide"], "9:00〜17:00（入館16:30まで）。休み：月曜（祝日は翌平日、特別展会期中は開館）、年末年始（2026年12月29日〜2027年1月2日）、展示替え期間。特別展「“カフェ”に集う芸術家」（〜2027年1月11日）一般2,200円・高大生1,000円・小中学生500円、コレクション展示も見られる"),
    ("ひろしま美術館 お知らせ", U["hma"], "2027年1月30日〜3月28日は特別展「マリメッコ展」"),
    ("お好み村", U["okomura"], "2階〜4階にお好み焼きの店（2階8軒・3階8軒・4階9軒）。時間は店ごと"),
    ("駅前ひろば", U["hiroba"], "広島駅前、朝10時〜夜23時、年中無休"),
]]

TRAM = link("official", "広島電鉄", "Hiroden (Hiroshima Electric Railway)", U["hiroden"], "https://www.hiroden.co.jp/en/")

N_MONDAY = notice(
    "月曜は美術館が2つとも休み", "Both art museums close on Mondays",
    "広島県立美術館とひろしま美術館は、月曜が休みです（祝日は開館。ひろしま美術館は翌平日が休み）。月曜は縮景園と広島城だけにして、午後は平和記念公園のマップへ。",
    "The Prefectural Art Museum and the Hiroshima Museum of Art both close on Mondays (open on public holidays; the Hiroshima Museum of Art then closes the next weekday). On Mondays do Shukkeien and the castle, then switch to the Peace Park map for the afternoon.")
N_YEAREND = notice(
    "年末年始の休み", "New Year closures",
    "縮景園は12月29〜31日、県立美術館は12月25日〜1月1日、ひろしま美術館は12月29日〜1月2日、広島城の二の丸は12月29〜31日が休みです。",
    "Shukkeien closes 29–31 December, the Prefectural Art Museum 25 December – 1 January, the Hiroshima Museum of Art 29 December – 2 January, and the castle’s Ninomaru 29–31 December.",
    start="2026-12-15", to="2027-01-02")
N_NINOMARU = notice(
    "12月8日は二の丸が休館", "Ninomaru closed on 8 December",
    "広島城の二の丸の復元建物は、2026年12月8日（火）は休館です（公式サイト）。お堀と天守の外観は見られます。",
    "The castle’s restored Ninomaru buildings are closed on Tuesday 8 December 2026 (official website). You can still see the moat and the keep from outside.",
    U["rijo"], start="2026-11-30", to="2026-12-08")

S = dict(
    start=dict(
        name=T("広島駅（歩いて縮景園へ）", "Hiroshima Station (walk to Shukkeien)"), kind=T("駅（縮景園まで歩いて20分）", "Station (20 min walk to Shukkeien)"),
        blurb=T("駅から京橋川を渡って、縮景園まで歩いて20分ほど。路面電車なら八丁堀で乗り換えて15分ほど、240円。",
                "From the station, cross the Kyobashi River and walk about 20 minutes to Shukkeien, or take the streetcar with one change at Hatchobori (about 15 minutes, ¥240)."),
        lat=34.39783, lng=132.47558,
        body=T("・縮景園までは1.2kmほど、歩いて20分。\n"
               "・路面電車なら、駅ビル2階の電停から2号線か6号線で八丁堀へ（7分）、白島線に乗り換えて「縮景園前」まで。乗り換えても運賃は1回分の240円です（乗換の制度。交通系ICカードでも使えます）。\n"
               "・ICカードは、乗るときと降りるときの2回、読み取り機にタッチします。路面電車は広島電鉄なので、JRのきっぷやジャパンレールパスでは乗れません。\n"
               "・八丁堀のあたりのホテルからなら、縮景園まで歩いて10分ほどです。",
               "• Shukkeien is about 1.2 km away, a 20-minute walk.\n"
               "• By streetcar, take line 2 or 6 from the 2F stop to Hatchobori (7 minutes) and change to the Hakushima line for Shukkeien-mae. You pay one ¥240 fare even with the change (transfer rule; works with IC cards).\n"
               "• Tap your IC card on the reader both when you get on and when you get off. The streetcars are Hiroden, not JR, so JR tickets and the Japan Rail Pass are not valid.\n"
               "• From a hotel around Hatchobori, Shukkeien is about 10 minutes on foot."),
        gmaps=[gm("広島駅（南口）", "Hiroshima Station (south exit)", 34.39783, 132.47558, "広島駅 南口")],
        links=[TRAM],
        rows=[row("train", "路面電車 広島駅→縮景園前 約15分（八丁堀で乗り換え）240円", "Streetcar Hiroshima Sta. → Shukkeien-mae about 15 min (change at Hatchobori), ¥240")],
        tip=T("時刻は乗換案内で2026年12月3日のダイヤ、乗換の制度は広島電鉄のお知らせで確かめました。写真は2023年8月と2026年2月。",
              "Times from a route planner for 3 December 2026; the transfer rule from Hiroden’s notice. Photos from August 2023 and February 2026.")),

    shukkeien=dict(
        name=T("縮景園（しゅっけいえん）", "Shukkeien Garden"), kind=T("大名庭園（一般350円）", "Feudal lord’s garden (¥350)"),
        blurb=T("1620年から、広島藩主・浅野長晟（ながあきら）の別邸の庭として作られた庭園。池にかかる石の太鼓橋・跨虹橋（ここうきょう）のまわりを、ぐるりと歩きます。",
                "Laid out from 1620 as the villa garden of Asano Nagaakira, lord of Hiroshima. Stroll right round the pond and its arched stone bridge, the Kokokyo."),
        lat=34.40034, lng=132.46745,
        body=T("・作庭は、茶人としても知られた家老の上田宗箇（そうこ）。池（濯纓池 たくえいち）のまわりの道を一周して、40分〜1時間ほど。\n"
               "・9:00〜17:00（9月16日〜3月15日、入園16:30まで）、9:00〜18:00（3月16日〜9月15日、入園17:30まで）。休み：12月29〜31日。\n"
               "・一般350円、大学生150円、高校生以下と65歳以上は無料。隣の県立美術館の所蔵作品展との共通券は660円（WEBチケットもあります）。\n"
               "・入口の左の泉水亭（せんすいてい）は、おみやげと軽食の休憩所です。",
               "• Designed by the senior retainer Ueda Soko, also known as a tea master. A loop of the pond (Takuei-chi) takes 40 minutes to an hour.\n"
               "• 9:00–17:00 from 16 September to 15 March (last entry 16:30); 9:00–18:00 from 16 March to 15 September (last entry 17:30). Closed 29–31 December.\n"
               "• ¥350 adults, ¥150 university students; free for high school and under and for 65 and over. A combined ticket with the Prefectural Art Museum’s collection galleries is ¥660 (also sold online).\n"
               "• Sensuitei, on the left inside the gate, sells souvenirs and light snacks."),
        gmaps=[gm("縮景園", "Shukkeien", 34.40034, 132.46745, "縮景園")],
        links=[link("official", "縮景園 開園時間・入園料", "Shukkeien hours and admission (Japanese)", U["shukkeien_guide"])],
        rows=[row("hours", "9:00〜17:00（9/16〜3/15）、9:00〜18:00（3/16〜9/15）", "9:00–17:00 (16 Sep–15 Mar), 9:00–18:00 (16 Mar–15 Sep)"),
              row("fee", "一般350円（県立美術館との共通券660円）", "¥350 (¥660 with the Prefectural Art Museum)"),
              row("closed", "12月29〜31日", "29–31 December")],
        tip=T("時間・料金は縮景園の公式サイトで確かめました。写真は Wikimedia Commons（4枚目は11月の紅葉）。",
              "Hours and fees from the garden’s website. Photos from Wikimedia Commons (the fourth in November colour).")),

    hpam=dict(
        name=T("広島県立美術館", "Hiroshima Prefectural Art Museum"), kind=T("美術館（所蔵作品展 一般510円）", "Art museum (collection ¥510)"),
        caution=T("月曜休み（祝日は開館）", "Closed Mondays (open on public holidays)"),
        blurb=T("縮景園の隣。ダリの「ヴィーナスの夢」をはじめ、1920〜30年代の美術や広島ゆかりの作品。ロビーから縮景園の緑が見えます。",
                "Next to Shukkeien. Dalí’s “Dream of Venus”, art of the 1920s and 30s and works connected with Hiroshima; the lobby looks out on the garden."),
        lat=34.39997, lng=132.46612,
        body=T("・所蔵作品展（2階）は一般510円、大学生310円、高校生以下と65歳以上は無料。縮景園との共通券は660円。特別展は展覧会ごとに料金が違い、特別展の券で所蔵作品展も見られます。\n"
               "・9:00〜17:00（入場16:30まで）。2026年9月24日〜2027年3月31日の金曜は19:00まで。\n"
               "・休み：月曜（祝日・振替休日、一部の特別展の期間は開館）、年末年始（12月25日〜1月1日）、展示替えの期間。",
               "• The collection galleries (2F) cost ¥510 for adults, ¥310 for university students, free for high school and under and for 65 and over; ¥660 combined with Shukkeien. Special exhibitions are priced separately and include the collection.\n"
               "• 9:00–17:00 (last entry 16:30); until 19:00 on Fridays from 24 September 2026 to 31 March 2027.\n"
               "• Closed Mondays (open on public holidays and during some special exhibitions), 25 December – 1 January and between exhibitions."),
        gmaps=[gm("広島県立美術館", "Hiroshima Prefectural Art Museum", 34.39997, 132.46612, "広島県立美術館")],
        links=[link("official", "広島県立美術館 開館時間・観覧料", "Prefectural Art Museum hours and fees (Japanese)", U["hpam_use"])],
        rows=[row("hours", "9:00〜17:00（入場16:30まで）", "9:00–17:00 (last entry 16:30)"),
              row("fee", "所蔵作品展 一般510円", "Collection ¥510"),
              row("closed", "月曜（祝日は開館）、12月25日〜1月1日", "Mondays (open on holidays), 25 Dec – 1 Jan")],
        tip=T("時間・料金・休みは美術館の公式サイトで確かめました。写真は Wikimedia Commons。",
              "Hours, fees and closing days from the museum’s website. Photos from Wikimedia Commons.")),

    castle=dict(
        name=T("広島城（天守の外観・二の丸・護国神社）", "Hiroshima Castle (keep, Ninomaru, Gokoku Shrine)"), kind=T("城跡（二の丸は無料）", "Castle site (Ninomaru free)"),
        caution=T("天守の中は2026年3月22日で閉館。外から見る", "The keep’s interior closed on 22 March 2026; view it from outside"),
        blurb=T("毛利輝元が築き、原爆で倒れ、1958年に再建された天守。中は2026年3月に閉館しましたが、お堀に映る天守と、復元された二の丸の門と櫓は今も見られます。",
                "Built by Mori Terumoto, felled by the atomic bomb and rebuilt in 1958. The keep closed inside in March 2026, but you can still see it over the moat, along with the rebuilt Ninomaru gate and turrets."),
        lat=34.40100, lng=132.45940,
        body=T("・天守の中は2026年3月22日で閉館しました（広島市）。外観は見られ、解体の予定はありません。天守の資料は、2027年6月1日に開く「広島城三の丸歴史館」へ引き継がれます（2階の展示は10月1日から）。\n"
               "・お堀に面した二の丸の復元建物（表御門と櫓）は入館無料。9:00〜16:30（10〜3月）、9:00〜17:30（4〜9月）、入館は閉館30分前まで。休み：12月29〜31日（2026年は12月8日も）。\n"
               "・本丸に広島護国神社があり、その奥に天守が立っています。\n"
               "・お昼は、お堀の南の「広島城三の丸」で。2025年3月にできた飲食やおみやげの店が並びます（店ごとに時間が違い、不定休）。",
               "• The keep closed inside on 22 March 2026 (Hiroshima City). You can still see it, and there are no plans to demolish it. Its collection moves to the Hiroshima Castle Sannomaru History Museum, opening on 1 June 2027 (upper-floor galleries from 1 October).\n"
               "• The rebuilt Ninomaru gate and turrets on the moat are free: 9:00–16:30 (October–March), 9:00–17:30 (April–September), last entry 30 minutes before. Closed 29–31 December (and on 8 December in 2026).\n"
               "• Hiroshima Gokoku Shrine stands in the inner bailey, with the keep beyond it.\n"
               "• For lunch, try Hiroshima Castle Sannomaru, south of the moat: restaurants and souvenir shops that opened in March 2025 (hours vary by shop; irregular closing days)."),
        gmaps=[gm("広島城 二の丸（表御門）", "Hiroshima Castle Ninomaru (main gate)", 34.40010, 132.45940, "広島城 表御門"),
               gm("広島城 天守", "Hiroshima Castle keep", 34.40215, 132.45954, "広島城 天守閣"),
               gm("広島城三の丸", "Hiroshima Castle Sannomaru", 34.39924, 132.46013, "広島城三の丸")],
        links=[link("official", "広島城（公式）", "Hiroshima Castle (official)", U["rijo"]),
               link("info", "天守の閉城について（広島市）", "About the keep’s closure (Hiroshima City)", U["castle_city"]),
               link("info", "広島城三の丸（Dive! Hiroshima）", "Hiroshima Castle Sannomaru (Dive! Hiroshima)", U["sannomaru"])],
        rows=[row("hours", "二の丸 9:00〜16:30（10〜3月）、9:00〜17:30（4〜9月）", "Ninomaru 9:00–16:30 (Oct–Mar), 9:00–17:30 (Apr–Sep)"),
              row("fee", "二の丸 無料（天守の中は閉館）", "Ninomaru free (keep interior closed)"),
              row("closed", "二の丸 12月29〜31日", "Ninomaru 29–31 December")],
        tip=T("天守の閉城は広島市、二の丸の時間は広島城の公式サイト、三の丸は広島県の観光公式サイトで確かめました。写真は Wikimedia Commons。",
              "The keep’s closure from Hiroshima City, Ninomaru hours from the castle’s website, Sannomaru from the prefecture’s tourism site. Photos from Wikimedia Commons.")),

    hma=dict(
        name=T("ひろしま美術館", "Hiroshima Museum of Art"), kind=T("美術館（料金は展覧会で変わる）", "Art museum (price varies by exhibition)"),
        caution=T("月曜休み（祝日なら翌平日。特別展の会期中は開館）", "Closed Mondays (next weekday after a holiday; open during special exhibitions)"),
        blurb=T("中央公園の木々に囲まれた、丸い屋根の美術館。フランス近代の絵画のコレクションで知られています。",
                "A round, domed museum among the trees of Central Park, known for its collection of modern French painting."),
        lat=34.39862, lng=132.45811,
        body=T("・9:00〜17:00（入館16:30まで）。休み：月曜（祝日なら翌平日、特別展の会期中は開館）、年末年始（2026年12月29日〜2027年1月2日）、展示替えの期間。\n"
               "・入館料は展覧会で変わります。2027年1月11日までは特別展「“カフェ”に集う芸術家 印象派からゴッホ、ロートレック、ピカソまで」で一般2,200円（コレクション展示も見られます）。1月30日〜3月28日は「マリメッコ展」。\n"
               "・広島城の三の丸から歩いて4分ほど。",
               "• 9:00–17:00 (last entry 16:30). Closed Mondays (the next weekday after a holiday; open during special exhibitions), 29 December 2026 – 2 January 2027 and between exhibitions.\n"
               "• Admission depends on the exhibition. Until 11 January 2027 the special exhibition “Artists Gathered at the Café: from the Impressionists to Van Gogh, Lautrec and Picasso” costs ¥2,200 for adults and includes the collection. From 30 January to 28 March 2027 there is a Marimekko exhibition.\n"
               "• About 4 minutes’ walk from the castle’s Sannomaru."),
        gmaps=[gm("ひろしま美術館", "Hiroshima Museum of Art", 34.39862, 132.45811, "ひろしま美術館")],
        links=[link("official", "ひろしま美術館 ご利用案内", "Hiroshima Museum of Art: visiting (Japanese)", U["hma_guide"])],
        rows=[row("hours", "9:00〜17:00（入館16:30まで）", "9:00–17:00 (last entry 16:30)"),
              row("fee", "一般2,200円（特別展、〜2027年1月11日）", "¥2,200 (special exhibition until 11 Jan 2027)", until="2027-01-11"),
              row("fee", "展覧会ごとに違う（公式サイトで）", "Varies by exhibition (see website)", start="2027-01-12"),
              row("closed", "月曜（祝日なら翌平日）", "Mondays (next weekday after a holiday)")],
        tip=T("時間・料金・休みは美術館の公式サイトで確かめました。写真は Wikimedia Commons。",
              "Hours, fees and closing days from the museum’s website. Photos from Wikimedia Commons.")),

    town=dict(
        name=T("紙屋町・本通・八丁堀", "Kamiyacho, Hondori and Hatchobori"), kind=T("街の中心（買い物）", "City centre (shopping)"),
        blurb=T("路面電車が行き交う紙屋町から、屋根つきの本通を抜けて八丁堀へ。おみやげ、カープのグッズ、デパート。",
                "From Kamiyacho, where the streetcars cross, through the covered Hondori arcade to Hatchobori: souvenirs, Carp baseball goods and department stores."),
        lat=34.39350, lng=132.46150,
        body=T("・ひろしま美術館から南へ歩くと紙屋町。そこから東へ本通を抜けて八丁堀まで、ゆっくり歩いて1時間ほど。\n"
               "・本通は屋根つきで、雨の日でも歩けます。もみじ饅頭などのおみやげの店とカフェ。\n"
               "・原爆ドームは、紙屋町から西へ歩いて5分ほど。平和記念公園は別のマップにあります。",
               "• Walk south from the Hiroshima Museum of Art to Kamiyacho, then east through Hondori to Hatchobori: about an hour at an easy pace.\n"
               "• Hondori is covered, so it works in the rain, with souvenir shops (momiji-manju and more) and cafés.\n"
               "• The Atomic Bomb Dome is about 5 minutes west of Kamiyacho; the Peace Park has its own map."),
        gmaps=[gm("本通商店街", "Hondori shopping arcade", 34.39284, 132.45866, "広島本通商店街"),
               gm("八丁堀 電停", "Hatchobori streetcar stop", 34.39430, 132.46370, "八丁堀 電停 広島")],
        links=[link("info", "広島 平和記念公園と原爆ドーム（別のマップ）", "Hiroshima Peace Park map", U["peace"])],
        rows=[row("hours", "店ごとに違う", "Varies by shop")],
        tip=T("写真は2023年8月と2026年2月。", "Photos from August 2023 and February 2026.")),

    okomura=dict(
        name=T("晩ごはん：お好み村", "Dinner: Okonomimura"), kind=T("お好み焼きの店が集まるビル", "A building full of okonomiyaki stalls"),
        caution=T("時間・休みは店ごとに違う", "Hours and closing days vary by stall"),
        blurb=T("八丁堀の近く、2〜4階にお好み焼きの店が20軒あまり並ぶビル。空いている鉄板の前に座って、焼くところを見ながら。",
                "Near Hatchobori, a building with more than twenty okonomiyaki stalls on its 2nd to 4th floors. Take a seat at whichever griddle is free and watch them cook."),
        lat=34.39130, lng=132.46188,
        body=T("・八丁堀の電停から歩いて7分ほど。2階に8軒、3階に8軒、4階に9軒。\n"
               "・時間と休みは店ごとに違うので、お好み村のサイトの各店のページで確かめてください。\n"
               "・駅に戻ってから食べるなら、広島駅前の「駅前ひろば」（10時〜23時、年中無休）。\n"
               "・帰りは八丁堀から路面電車で広島駅まで7分ほど、240円。",
               "• About 7 minutes’ walk from Hatchobori stop: 8 stalls on 2F, 8 on 3F and 9 on 4F.\n"
               "• Each stall keeps its own hours and closing days; check the stall pages on the Okonomimura website.\n"
               "• To eat back at the station instead, Ekimae Hiroba by Hiroshima Station is open 10:00–23:00 every day.\n"
               "• Back to the station: streetcar from Hatchobori, about 7 minutes, ¥240."),
        gmaps=[gm("お好み村", "Okonomimura", 34.39130, 132.46188, "お好み村 広島")],
        links=[link("official", "お好み村（フロアと各店）", "Okonomimura (floors and stalls)", U["okomura"]), TRAM],
        rows=[row("hours", "店ごとに違う", "Varies by stall")],
        tip=T("店の数はお好み村の公式サイトのフロアマップで確かめました。写真は Wikimedia Commons。",
              "Stall numbers from Okonomimura’s floor map. Photos from Wikimedia Commons.")),
)
S["hpam"]["notices"] = [N_MONDAY]
S["hma"]["notices"] = [N_MONDAY]
S["castle"]["notices"] = [N_NINOMARU]
S["shukkeien"]["notices"] = [N_YEAREND]

ORDER = ["start", "shukkeien", "hpam", "castle", "hma", "town", "okomura"]
PLAN = dict(
    start=dict(pre=T("9時ごろに広島駅を出て、歩いて縮景園へ（20分）。開園は9:00。月曜は美術館が2つとも休みなので、縮景園と広島城だけにして、午後は平和記念公園のマップへ。",
                     "Leave Hiroshima Station around 9 and walk to Shukkeien (20 minutes); it opens at 9:00. Both art museums close on Mondays, so on a Monday do just the garden and the castle, then the Peace Park map in the afternoon."),
               time=(DEP, "9:00ごろ", "Around 9:00")),
    shukkeien=dict(pre=T("朝の庭は人が少なめ。池をひと回り。", "The garden is quiet in the morning; walk round the pond."),
                   time=(VIS, "9:20〜10:30", "9:20–10:30")),
    hpam=dict(pre=T("縮景園の出口から、そのまま隣へ。共通券なら660円。", "Straight next door from the garden; ¥660 with the combined ticket."),
              time=(VIS, "10:30〜11:30", "10:30–11:30")),
    castle=dict(pre=T("美術館から西へ歩いて12分ほど。表御門から二の丸、本丸の護国神社と天守へ。お昼は三の丸で。",
                      "About 12 minutes’ walk west. Through the main gate into Ninomaru, then the shrine and the keep in the inner bailey. Lunch at Sannomaru."),
                time=(VIS, "11:45〜13:45（お昼を含む）", "11:45–13:45 (including lunch)")),
    hma=dict(pre=T("三の丸から歩いて4分。", "Four minutes’ walk from Sannomaru."), time=(VIS, "14:00〜15:15", "14:00–15:15")),
    town=dict(pre=T("紙屋町から本通を東へ。カフェでひと休みしながら八丁堀まで。", "From Kamiyacho east along Hondori, with a café stop, to Hatchobori."),
              time=(VIS, "15:30〜17:30", "15:30–17:30")),
    okomura=dict(pre=T("八丁堀から歩いて7分。帰りは八丁堀から路面電車で広島駅へ（7分）。", "Seven minutes from Hatchobori. Afterwards, the streetcar from Hatchobori to Hiroshima Station takes 7 minutes."),
                 time=(VIS, "17:30〜19:00", "17:30–19:00")),
)


def spot(no, sid):
    b, o = S[sid], PLAN[sid]
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for l in ("ja", "en"):
        parts = [b["name"][l]] + ([pre[l]] if pre else []) + [b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": b["name"], "kind": b["kind"], "blurb": b["blurb"]}
    if b.get("caution"):
        out["caution"] = b["caution"]
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b.get("links", [TRAM]),
               notices=b.get("notices", []),
               info={"rows": b["rows"], "cash": False, "tip": b["tip"], "checked": CHECKED},
               photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


N = {k: i for i, k in enumerate(ORDER, 1)}
data = {
    "id": "hiroshima-castle", "course": "late",
    "_note": "広島 広島城と縮景園（hiroshima-castle/ のページ専用。形は eizan-line.json と同じ。コースは1つ）。広島駅9:00→縮景園→県立美術館→広島城と三の丸→ひろしま美術館→紙屋町・本通・八丁堀→お好み村。"
             + "写真は広島駅と本通がオーナーの写真、ほかは Wikimedia Commons（一覧は scripts/hiroshima_castle_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
             + "このファイルは scripts/build_hiroshima_castle_data.py で作る（直接直さない）。",
    "sections": [
        {"first": 1, "last": N["hpam"], "area": T("縮景園", "Shukkeien"), "title": T("駅から歩いて、朝の庭と美術館", "Walk from the station to the morning garden and the museum")},
        {"first": N["castle"], "last": N["hma"], "area": T("広島城", "The castle"), "title": T("お堀の天守と、丸い屋根の美術館", "The keep over the moat and the domed museum")},
        {"first": N["town"], "last": N["okomura"], "area": T("八丁堀", "Hatchobori"), "title": T("本通を歩いて、お好み焼きの晩ごはん", "Hondori, then okonomiyaki for dinner")},
    ],
    "focus": {"first": 2, "last": N["okomura"]},
    "photoBase": "../images/hiroshima-castle/", "sources": SOURCES,
    "spots": [spot(i, k) for i, k in enumerate(ORDER, 1)],
}
with open(f"{R}/data/routes/hiroshima-castle.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote hiroshima-castle.json", [(s["no"], s["id"]) for s in data["spots"]])
