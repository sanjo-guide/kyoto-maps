#!/usr/bin/env python3
"""福岡 天神と大濠公園の1日（fukuoka-tenjin）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_fukuoka_tenjin_data.py   （そのあと python3 scripts/sync_fukuoka_tenjin.py）
- data/routes/fukuoka-tenjin.json … 天神9:30→警固神社→赤煉瓦文化館→旧福岡県公会堂貴賓館→ステップガーデンとひらお（お昼）→地下鉄→福岡城跡→大濠公園と日本庭園→福岡市美術館→西公園（夕方の博多湾）→天神の屋台（9か所）
- 2026-11-30 に福岡市内の1日（fukuoka-city）から分けたマップ。共通の部品（T・gm・row・build など）は scripts/build_fukuoka_city_data.py にある
- 早朝のコースは作っていない（朝早く着いたほうがよい、ひどく混む場所がないため。ひらおの行列は11時台に着く時間割で避ける）
- 文章は中立に（オーナーの体験の話は書かない）。文章・料金・時刻・出典はこのファイルの中（データを直接直さない）
- 写真：hirao・akanoren はオーナーの写真（fukuoka/img/ と同じ）、<id>-w<番号>.jpg は Wikimedia Commons（scripts/fukuoka_tenjin_web_photos.json）
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_fukuoka_city_data import T, gm, link, row, notice, q, web_photos, own, sources, build, SUN, SUN_SOURCES, SUBWAY_SOURCES, YATAI_ROWS, YATAI_SOURCES, DEP, VIS, D1, D2

MID = "fukuoka-tenjin"
W, w = web_photos(MID)
PHOTOS = {
    "kego": W("kego"),
    "akarenga": W("akarenga"),
    "kihinkan": W("kihinkan"),
    "hirao": own("hirao", 1, 2, 3, 4, 5) + [w("acros", 1), w("acros", 3), w("acros", 4), w("acros", 2)],
    "castle": W("castle"),
    "ohori": W("ohori"),
    "artmus": W("artmus"),
    "nishikoen": [w("nishikoen", 2), w("nishikoen", 3), w("nishikoen", 1), w("nishikoen", 4), w("nishikoen", 5)],
    "yatai": [w("tenjinyatai", 2), w("tenjinyatai", 1), w("tenjinyatai", 3), w("tenjinyatai", 4)] + own("akanoren", 1, 2, 3, 4),
}

U = dict(
    kego="https://kegojinja.or.jp/",
    akarenga="https://www.crossroadfukuoka.jp/spot/12521",
    kihinkan="https://www.fukuokaken-kihinkan.jp/index.html",
    step="https://www.acros.or.jp/r_facilities/stepgarden.html",
    hirao_hours="https://www.hirao-foods.net/open-hour/open-hour-783/", hirao_shop="https://www.hirao-foods.net/shop/",
    castle="https://fukuokajyo.com/", castle_tenshu="https://fukuokajyo.com/24704/", castle_kourokan="https://fukuokajyo.com/24803/",
    castle_shiomi="https://fukuokajyo.com/restored-shiomiyagura", castle_sannomaru="https://fukuokajyo.com/facility/sannomaru-square/",
    castle_tanbou="https://fukuokajyo.com/facility/mukashi-tanboukan/", castle_cr="https://www.crossroadfukuoka.jp/spot/12579",
    ohori="https://www.ohorikouen.jp/about/", teien="https://www.ohoriteien.jp/",
    artmus="https://www.fukuoka-art-museum.jp/guide/", artmus_col="https://www.fukuoka-art-museum.jp/collection/",
    nishikoen="https://www.crossroadfukuoka.jp/spot/12498",
)
SOURCES = sources([
    ("博多→天神（地下鉄）", q("博多", "天神", D1, "09:15"), "空港線 3駅 210円"),
    ("警固神社 公式", U["kego"], "開門 6:00〜18:00。御朱印 9:00〜16:30。「商都福岡の中心「天神」に鎮座し、四〇〇有余年の歴史」"),
    ("福岡市赤煉瓦文化館（クロスロードふくおか）", U["akarenga"], "旧日本生命保険九州支店。開館時間・休館日は資料によって違う（福岡市の規則は9:00〜22:00・毎月最終月曜休み、観光サイトは9:00〜21:00・月曜休み）→要確認"),
    ("旧福岡県公会堂貴賓館 公式", U["kihinkan"], "明治時代に来賓接待所として建てられた。国指定重要文化財。9:00〜18:00（最終入館17:50）、月曜休（休日なら翌日）、12/29〜1/3休。大人200円"),
    ("アクロス福岡 ステップガーデン", U["step"], "3〜10月 9:00〜18:00、11〜2月 9:00〜17:00、無料。屋上展望台は土日祝（10:00〜16:00）のみ。12/31〜1/2・雨天は利用不可"),
    ("天麩羅処ひらお 営業時間", U["hirao_hours"], "2025-03-24。天神アクロス店 10:30〜20:00（オーダーストップ20:00、20:30閉店）"),
    ("天麩羅処ひらお 店舗一覧", U["hirao_shop"], "天神アクロス店：アクロス福岡地下2F。全店舗予約不可"),
    ("天神→大濠公園（地下鉄）", q("天神", "大濠公園", D1, "12:35"), "12:38→大濠公園12:42、210円（12月5日も同じ）"),
    ("福岡城天守台 入場制限（2026-05-19）", U["castle_tenshu"], "発掘調査のため2026年5月26日から12月末（予定）まで立ち入り不可"),
    ("鴻臚館跡展示館 休館（2026-09-18）", U["castle_kourokan"], "展示リニューアルのため令和8年10月1日〜令和9年3月下旬（予定）休館"),
    ("潮見櫓 復元・公開", U["castle_shiomi"], "令和7年5月13日から通常公開、10時〜16時、月曜休館（祝日なら翌平日）、公開は1階。無料ガイドツアー10:00〜・13:00〜（休みの場合あり）"),
    ("三の丸スクエア", U["castle_sannomaru"], "9:00〜17:00（入館16:30まで）、年末年始12/29〜1/3休館、入館無料"),
    ("福岡城むかし探訪館", U["castle_tanbou"], "9:00〜17:00、年末年始12/29〜1/3休館、入館無料"),
    ("福岡城跡（クロスロードふくおか）", U["castle_cr"], "黒田長政が1601年から7年かけて築城。現存する多聞櫓（重要文化財）。入場無料"),
    ("大濠公園 概要", U["ohori"], "福岡城の外濠として利用。池の周辺約2kmの周遊道、浮見堂、日本庭園"),
    ("大濠公園日本庭園", U["teien"], "10〜4月 9:00〜17:00（入園16:45まで）、5〜9月 9:00〜18:00（17:45まで）。月曜休み（休日なら翌日）、12/29〜1/3休み。一般250円"),
    ("福岡市美術館 利用案内", U["artmus"], "9:30〜17:30（7〜10月の金・土は20:00まで、入館は閉館30分前まで）。月曜休（祝日・振替休日ならその後の最初の平日）、12/28〜1/4休。コレクション展・企画展 一般200円。カード・交通系IC・QR決済可"),
    ("福岡市美術館 コレクション展", U["artmus_col"], "コレクション展（古美術、近現代美術）および企画展 一般200円"),
    ("西公園（クロスロードふくおか）", U["nishikoen"], "古くは荒津山。約17万㎡の丘陵地で福岡市内・博多湾・志賀島を一望。明治14年（1881）整備。さくら名所100選、約1,300本。秋はモミジ・イチョウ。大濠公園駅から徒歩約15分"),
    ("大濠公園→天神（地下鉄）", q("大濠公園", "天神", D1, "17:40"), "17:42→天神17:46、210円（12月5日は17:41→17:45）"),
] + YATAI_SOURCES + SUBWAY_SOURCES + SUN_SOURCES)

N_TENSHU = notice(
    "天守台は2026年12月末まで入れません", "Castle keep platform closed until end of December 2026",
    "発掘調査のため、2026年5月26日から12月末（予定）まで天守台には立ち入りできません。石垣のまわりと潮見櫓、三の丸スクエアは見られます。2027年からの再開は公式サイトのお知らせで確かめてください。",
    "Because of an excavation, the keep platform is closed from 26 May to the end of December 2026 (planned). You can still walk around the walls and visit the Shiomi Turret and Sannomaru Square. Check the official site for the reopening.",
    U["castle_tenshu"], to="2027-01-15")
N_KOUROKAN = notice(
    "鴻臚館跡展示館は2027年3月下旬まで休館", "Korokan exhibition hall closed until late March 2027",
    "展示のリニューアルのため、2026年10月1日から2027年3月下旬（予定）まで休館です。",
    "Closed for renewal from 1 October 2026 until late March 2027 (planned).",
    U["castle_kourokan"], to="2027-03-31")
N_YEAREND = notice(
    "年末年始は休む場所があります", "Some places close over New Year",
    "貴賓館・大濠公園日本庭園・三の丸スクエア・福岡城むかし探訪館は12月29日〜1月3日、福岡市美術館は12月28日〜1月4日が休みです。ステップガーデンは12月31日〜1月2日に入れません。屋台やお店の年末年始は店ごとに違います。",
    "The Kihinkan, the Ohori Japanese Garden, Sannomaru Square and the castle history hall close 29 Dec–3 Jan, and the Art Museum 28 Dec–4 Jan. The ACROS Step Garden is closed 31 Dec–2 Jan. Yatai and shops set their own New Year days.",
    U["teien"], start="2026-12-15", to="2027-01-04")

S = dict(
    kego=dict(
        name=T("警固神社（けごじんじゃ）", "Kego Shrine"), kind=T("神社・天神のまん中", "Shrine in the heart of Tenjin"),
        blurb=T("デパートとビルに囲まれた、400年あまり続く天神の神社。", "A shrine of over 400 years, surrounded by Tenjin’s department stores and offices."),
        lat=33.58761, lng=130.39961,
        body=T("天神の繁華街のまん中、ビルの谷間に鎮座して400年あまり（神社の公式サイト）。厄除けと「強運」の神社として知られています。朝の境内は人が少なく、まわりのビルを見上げながら静かにお参りできます。\n\n"
               "開門 6:00〜18:00。御朱印は9:00〜16:30。",
               "Kego Shrine has stood in the middle of Tenjin’s shopping district for over 400 years (shrine website), and is known for warding off bad luck and bringing “strong luck”. In the morning it is quiet, a pocket of calm under the office towers.\n\n"
               "Gates open 6:00–18:00; goshuin stamps 9:00–16:30."),
        gmaps=[gm("警固神社", "Kego Shrine", 33.58761, 130.39961, "警固神社 福岡")],
        links=[link("official", "警固神社（公式）", "Kego Shrine (official, Japanese)", U["kego"])],
        rows=[row("hours", "開門 6:00〜18:00（御朱印 9:00〜16:30）", "Gates 6:00–18:00 (goshuin 9:00–16:30)"), row("fee", "無料", "Free")],
        tip=T("時間は警固神社の公式サイトで確認しました。", "Hours from the shrine’s official website.")),

    akarenga=dict(
        name=T("福岡市赤煉瓦文化館（あかれんがぶんかかん）", "Fukuoka City Akarenga Cultural Center"), kind=T("明治の洋館・重要文化財", "Meiji-era building"),
        blurb=T("赤煉瓦に白い石の帯、緑のドーム。旧日本生命保険九州支店の建物。", "Red brick with white stone bands and green domes: the former Kyushu branch of Nippon Life."),
        lat=33.59311, lng=130.4019, verified=False,
        body=T("明治の終わりに建てられた、旧日本生命保険九州支店の建物です。赤煉瓦に白い石の帯、角の塔と緑のドーム屋根。天神のビルの中で、ここだけ時代が違って見えます。中の階段や窓まわりも当時の意匠です（写真3・4枚目）。\n\n"
               "外から見るだけでも寄る価値があります。中の公開時間・休館日・入館料は、資料によって書いてあることが違ったので要確認です。",
               "Built at the end of the Meiji era as the Kyushu branch of Nippon Life Insurance: red brick banded with white stone, a corner tower and green domes. Among Tenjin’s towers it looks like another century. The staircase and windows inside keep the original design (photos 3–4).\n\n"
               "It is worth a stop just for the outside. Opening hours, closing days and admission for the inside differ between sources, so please check."),
        gmaps=[gm("福岡市赤煉瓦文化館", "Akarenga Cultural Center", 33.59311, 130.4019, "福岡市赤煉瓦文化館")],
        links=[link("info", "赤煉瓦文化館（福岡県の観光サイト）", "Akarenga Cultural Center (Fukuoka tourism site)", U["akarenga"], "https://www.crossroadfukuoka.jp/en/spot/12521")],
        rows=[row("hours", "中の公開時間・休館日は要確認", "Opening hours and closing days: please check")],
        tip=T("建物のことは福岡県の公式観光サイトで確認しました。開館時間は福岡市の規則と観光サイトで食い違っていたため、要確認としています。",
              "Building details from the prefecture’s tourism site. The opening hours differ between the city’s rules and the tourism site, so they are marked as unconfirmed.")),

    kihinkan=dict(
        name=T("旧福岡県公会堂貴賓館（きひんかん）", "Former Fukuoka Prefectural Public Hall Guest House (Kihinkan)"), kind=T("明治の洋館・重要文化財", "Meiji-era guest house"),
        caution=T("月曜休み（休日なら翌日）", "Closed Mondays (next day if a holiday)"),
        blurb=T("明治に来賓をもてなすために建てられた洋館。国の重要文化財で、中を歩いて見られます。", "A Meiji-era guest house built to receive VIPs. An Important Cultural Property you can walk through."),
        lat=33.59161, lng=130.40442,
        body=T("天神中央公園の一角、那珂川のほとりに建つ洋館で、明治時代に来賓をもてなす接待所として建てられました。国の重要文化財です。木造の部屋や階段、暖炉のある部屋を見て回れます。館内にはカフェと、レトロな衣装を着られる体験もあります（内容と時間は公式サイトで）。\n\n"
               "9:00〜18:00（最終入館17:50）、大人200円。月曜休み（休日なら翌日）、12月29日〜1月3日休み。",
               "This Western-style house on the edge of Tenjin Central Park, by the Naka River, was built in the Meiji era to receive important guests. It is an Important Cultural Property, and you can walk through its wooden rooms and staircases. There is a café and a retro-costume experience inside (see the official site for details).\n\n"
               "9:00–18:00 (last entry 17:50), adults ¥200. Closed Mondays (next day if a holiday) and 29 Dec–3 Jan."),
        gmaps=[gm("旧福岡県公会堂貴賓館", "Kihinkan", 33.59161, 130.40442, "旧福岡県公会堂貴賓館")],
        links=[link("official", "旧福岡県公会堂貴賓館（公式）", "Kihinkan (official)", U["kihinkan"])],
        rows=[row("hours", "9:00〜18:00（最終入館17:50）、月曜休み（休日なら翌日）、12/29〜1/3休み", "9:00–18:00 (last entry 17:50); closed Mondays (next day if a holiday) and 29 Dec–3 Jan"),
              row("fee", "大人200円、15歳未満100円（6歳未満・65歳以上は無料）", "Adults ¥200, under 15 ¥100 (free under 6 and 65+)")],
        tip=T("時間・料金・休みは貴賓館の公式サイトで確認しました。", "Hours, prices and closing days from the Kihinkan’s official website.")),

    hirao=dict(
        name=T("アクロス福岡のステップガーデンと天麩羅処ひらお", "ACROS Step Garden and Tempura Hirao"), kind=T("お昼：天ぷら定食", "Lunch: tempura set"),
        caution=T("ひらおは予約不可。昼どきは行列ができることも", "Hirao takes no reservations; expect a queue at lunchtime"),
        blurb=T("階段状の緑の屋上庭園を上ってから、揚げたての天ぷらを1品ずつ。", "Climb the terraced green roof, then tempura served one piece at a time from the fryer."),
        lat=33.59144, lng=130.40234,
        body=T("アクロス福岡は、天神中央公園側の壁一面が階段状の緑になったビルです。その段を上っていけるのが「ステップガーデン」（無料、11〜2月は9:00〜17:00、3〜10月は18:00まで）。いちばん上の屋上展望台は土日祝の10:00〜16:00だけ。雨の日は入れません。\n\n"
               "同じビルの地下2階の「天麩羅処ひらお」は、揚げたての天ぷらを目の前のお皿に1品ずつ出してくれる天ぷら定食の店です。入口の券売機で食券を買って、カウンターへ。カウンターに置いてある「いかの塩辛」が白ごはんによく合います。おすすめです。\n\n"
               "人気店で予約はできません（公式サイト）。昼の12時をまわると店の前に並ぶことがあるので、11時台に入るのがおすすめです。",
               "ACROS Fukuoka is the building whose park-side face is a staircase of greenery. You can climb those terraces: the Step Garden (free; 9:00–17:00 from November to February, until 18:00 from March to October). The rooftop lookout at the very top opens only on weekends and holidays, 10:00–16:00. Closed in the rain.\n\n"
               "Two floors below ground, Tempura Hirao serves a tempura set meal, each piece going straight from the fryer onto the plate in front of you. Buy a ticket at the machine by the door and sit at the counter. The squid shiokara on the counter goes very well with rice. Recommended.\n\n"
               "It is popular and takes no reservations (official site). After noon a queue can form, so going in before 12 is a good idea."),
        gmaps=[gm("アクロス福岡 ステップガーデン", "ACROS Step Garden", 33.59148, 130.40244, "アクロス福岡 ステップガーデン"),
               gm("ひらお 天神アクロス店", "Hirao Tenjin ACROS", 33.59144, 130.40234, "天麩羅処ひらお 天神アクロス店")],
        links=[link("official", "天麩羅処ひらお 営業時間", "Tempura Hirao hours (Japanese)", U["hirao_hours"]),
               link("official", "アクロス福岡 ステップガーデン", "ACROS Step Garden (Japanese)", U["step"])],
        rows=[row("hours", "ひらお 10:30〜20:00（オーダーストップ20:00、20:30閉店）", "Hirao 10:30–20:00 (last order 20:00, closes 20:30)"),
              row("hours", "ステップガーデン 9:00〜17:00（3〜10月は18:00まで）、無料。雨の日と12/31〜1/2は入れません", "Step Garden 9:00–17:00 (until 18:00 Mar–Oct), free; closed in rain and 31 Dec–2 Jan")],
        tip=T("営業時間はひらおの公式サイト（2025年3月24日のお知らせ）、ステップガーデンはアクロス福岡の公式サイトで確認しました。",
              "Hours from Hirao’s official site (notice of 24 March 2025); the Step Garden from ACROS Fukuoka’s site.")),

    castle=dict(
        name=T("福岡城跡（ふくおかじょうあと）", "Fukuoka Castle ruins"), kind=T("城跡", "Castle ruins"),
        caution=T("天守台は2026年12月末（予定）まで立ち入りできません", "Keep platform closed until end of Dec 2026 (planned)"),
        blurb=T("高い石垣と櫓が残る城跡。入場は無料。2025年から公開の潮見櫓（しおみやぐら）の中にも入れます。",
                "High stone walls and turrets, free to enter. The restored Shiomi Turret has been open inside since 2025."),
        lat=33.58654, lng=130.38048,
        body=T("関ケ原の戦いのあと、黒田長政が1601年から7年かけて築いた城の跡です。建物の多くは明治のあとに失われましたが、石垣と縄張りはほぼ当時のまま残り、多聞櫓（たもんやぐら）は国の重要文化財です。\n\n"
               "・潮見櫓：大濠公園側の櫓で、2025年5月13日から1階を公開しています（10:00〜16:00、月曜休み）。10:00と13:00には無料のガイドツアーがあります（休みの日もあります）。\n"
               "・三の丸スクエア（9:00〜17:00、無料）：福岡城と鴻臚館の歴史の展示と休憩所。着物のレンタルもあります。\n"
               "・福岡城むかし探訪館（9:00〜17:00、無料）：古地図や再現模型で城の姿がわかります。\n"
               "・天守台は、2026年12月末（予定）まで発掘調査で入れません。鴻臚館跡展示館も2027年3月下旬（予定）まで休館です。\n\n"
               "春は桜の名所です（写真4枚目は4月）。",
               "Kuroda Nagamasa built this castle over seven years from 1601, after the Battle of Sekigahara. Most buildings were lost after the Meiji era, but the walls and layout survive almost unchanged, and the Tamon Turret is an Important Cultural Property.\n\n"
               "• Shiomi Turret: on the Ohori Park side, its ground floor has been open since 13 May 2025 (10:00–16:00, closed Mondays). Free guided tours start at 10:00 and 13:00 (sometimes cancelled).\n"
               "• Sannomaru Square (9:00–17:00, free): exhibits on the castle and the ancient Korokan guesthouse, a rest area and kimono rental.\n"
               "• Fukuoka Castle Mukashi Tanbokan (9:00–17:00, free): old maps and a model of the castle.\n"
               "• The keep platform is closed for excavation until the end of December 2026 (planned), and the Korokan exhibition hall until late March 2027 (planned).\n\n"
               "In spring the grounds are full of cherry blossoms (photo 4, April)."),
        gmaps=[gm("三の丸スクエア", "Sannomaru Square", 33.58654, 130.38048, "三の丸スクエア 福岡城"),
               gm("潮見櫓", "Shiomi Turret", 33.5889, 130.3795, "福岡城 潮見櫓"),
               gm("福岡城むかし探訪館", "Mukashi Tanbokan", 33.58734, 130.38476, "福岡城むかし探訪館")],
        links=[link("official", "福岡城・鴻臚館（公式）", "Fukuoka Castle & Korokan (official, Japanese)", U["castle"]),
               link("official", "潮見櫓の公開", "Shiomi Turret opening (Japanese)", U["castle_shiomi"])],
        rows=[row("hours", "潮見櫓 10:00〜16:00（月曜休み、祝日なら翌平日）。三の丸スクエア・むかし探訪館 9:00〜17:00", "Shiomi Turret 10:00–16:00 (closed Mondays, or the next weekday after a holiday). Sannomaru Square and Mukashi Tanbokan 9:00–17:00"),
              row("fee", "無料", "Free")],
        tip=T("福岡城・鴻臚館の公式サイト（天守台のお知らせは2026年5月19日、鴻臚館跡展示館は9月18日）と、福岡県の公式観光サイトで確認しました。",
              "From the official Fukuoka Castle & Korokan site (notices of 19 May and 18 September 2026) and the prefecture’s tourism site.")),

    ohori=dict(
        name=T("大濠公園（おおほりこうえん）と日本庭園", "Ohori Park and its Japanese garden"), kind=T("公園", "Park"),
        blurb=T("城の外濠だった大きな池を、約2kmの道でぐるり。南の端に日本庭園（250円）。",
                "A big pond that was once the castle’s outer moat, with a 2 km path around it. A Japanese garden (¥250) at the south end."),
        lat=33.58612, lng=130.37636,
        body=T("福岡城を築くときに、博多湾の入江を外濠として使ったのが始まりの公園です。池のまわりに約2kmの周遊道があり、地元の人が散歩やジョギングをしています。池の中ほどの浮見堂（うきみどう）へは橋を渡って行けます。\n\n"
               "城跡から近い南の端の日本庭園は、池と滝、石を組んだ静かな庭（一般250円、月曜休み、10〜4月は入園16:45まで）。となりが福岡市美術館です。",
               "The park began when the castle builders used an inlet of Hakata Bay as the outer moat. A path of about 2 km circles the pond, busy with locals walking and jogging. Bridges lead to Ukimido, a pavilion in the middle of the pond.\n\n"
               "At the south end, close to the castle, the Japanese garden is a quiet garden of ponds, a waterfall and set stones (¥250, closed Mondays, last entry 16:45 from October to April). The Fukuoka Art Museum is next door."),
        gmaps=[gm("大濠公園日本庭園", "Ohori Park Japanese Garden", 33.58279, 130.37875, "大濠公園日本庭園"),
               gm("浮見堂", "Ukimido", 33.58777, 130.37559, "大濠公園 浮見堂")],
        links=[link("official", "大濠公園日本庭園", "Ohori Park Japanese Garden (official)", U["teien"], "https://www.ohoriteien.jp/en/"),
               link("official", "大濠公園", "Ohori Park (Japanese)", U["ohori"])],
        rows=[row("hours", "日本庭園 9:00〜17:00（入園16:45まで）、5〜9月は18:00まで。月曜休み（休日なら翌日）", "Japanese garden 9:00–17:00 (last entry 16:45), until 18:00 May–Sep. Closed Mondays (or the next day after a holiday)"),
              row("fee", "公園は無料。日本庭園 一般250円", "Park free. Japanese garden ¥250")],
        tip=T("大濠公園と日本庭園の公式サイトで確認しました。", "Checked on the official sites of Ohori Park and its Japanese garden.")),

    artmus=dict(
        name=T("福岡市美術館", "Fukuoka Art Museum"), kind=T("美術館", "Art museum"),
        caution=T("月曜休館", "Closed Mondays"),
        blurb=T("大濠公園の池のほとりの市立美術館。古美術から近現代美術までのコレクション展は200円。", "The city art museum on the shore of Ohori Park. Collection galleries, old and modern, for ¥200."),
        lat=33.58394, lng=130.37973,
        body=T("大濠公園の南東の岸に建つ市立の美術館です。コレクション展（古美術と近現代美術）と企画展は一般200円。特別展は別料金です。大きな窓のロビーから池の緑が見え、歩き疲れたら休むのにもいい場所です。\n\n"
               "9:30〜17:30（入館17:00まで。7〜10月の金・土は20:00まで）。月曜休み（祝日・振替休日ならその後の最初の平日）、12月28日〜1月4日休み。カード・交通系IC・QRコード決済が使えます。",
               "The city’s art museum stands on the south-east shore of Ohori Park. The collection galleries (old and modern art) and the smaller exhibitions are ¥200; special exhibitions cost extra. The lobby’s big windows look out on the park, a good place to rest your feet.\n\n"
               "9:30–17:30 (last entry 17:00; until 20:00 on Fridays and Saturdays from July to October). Closed Mondays (or the first weekday after a holiday) and 28 Dec–4 Jan. Cards, IC cards and QR payment accepted."),
        gmaps=[gm("福岡市美術館", "Fukuoka Art Museum", 33.58394, 130.37973, "福岡市美術館")],
        links=[link("official", "福岡市美術館 利用案内", "Fukuoka Art Museum: visitor info", U["artmus"])],
        rows=[row("hours", "9:30〜17:30（入館17:00まで）、月曜休み", "9:30–17:30 (last entry 17:00), closed Mondays"),
              row("fee", "コレクション展・企画展 一般200円（特別展は別料金）", "Collection and small exhibitions ¥200 (special exhibitions extra)")],
        tip=T("時間・休み・料金は福岡市美術館の公式サイトで確認しました。", "Hours, closing days and prices from the museum’s official website.")),

    nishikoen=dict(
        name=T("西公園（にしこうえん）", "Nishi Park"), kind=T("丘の上の公園・夕方の博多湾", "Hilltop park / Hakata Bay at dusk"),
        blurb=T("博多湾と街、志賀島まで見渡せる丘。春は約1,300本の桜。", "A hill looking over Hakata Bay, the city and as far as Shikanoshima. About 1,300 cherry trees in spring."),
        lat=33.59765, lng=130.37549,
        body=T("古くは「荒津山（あらつやま）」と呼ばれた丘の公園で、明治14年（1881年）に公園になりました。展望広場からは福岡の街と博多湾、志賀島まで見渡せます（福岡県の観光サイト）。春は「さくら名所100選」に選ばれた約1,300本の桜、秋はモミジとイチョウ。\n\n"
               "大濠公園の北の端から歩いて15分ほど、最後は上り坂です。冬は17時を過ぎると暗くなるので、帰りは足もとに気をつけて。",
               "Once called Aratsu-yama, this hill became a park in 1881. From its lookouts you see the city, Hakata Bay and as far as Shikanoshima (prefecture tourism site). About 1,300 cherry trees, one of Japan’s top 100 cherry spots, bloom in spring; maples and ginkgo colour in autumn.\n\n"
               "About 15 minutes’ walk from the north end of Ohori Park, uphill at the end. In winter it gets dark after 17:00, so watch your step on the way down."),
        gmaps=[gm("西公園 中央展望広場", "Nishi Park lookout", 33.59765, 130.37549, "西公園 中央展望広場 福岡"),
               gm("地下鉄 大濠公園駅", "Ohori-koen Station", 33.5901, 130.37876, "大濠公園駅")],
        links=[link("info", "西公園（福岡県の観光サイト）", "Nishi Park (Fukuoka tourism site)", U["nishikoen"], "https://www.crossroadfukuoka.jp/en/spot/12498")],
        rows=[row("fee", "無料", "Free"), SUN],
        tip=T("公園のことは福岡県の公式観光サイト、日の入りは国立天文台で確認しました。", "Park details from the prefecture’s tourism site; sunsets from the National Astronomical Observatory.")),

    yatai=dict(
        name=T("天神の屋台と赤のれん", "Tenjin yatai and Akanoren ramen"), kind=T("晩ごはん：屋台・ラーメン", "Dinner: yatai / ramen"),
        caution=T("雨の日や定休日は休む屋台も。座る前に料金と注文のしかたを確認", "Some stalls close in rain or on their day off. Check prices and how ordering works before you sit"),
        blurb=T("夜の天神の歩道に並ぶ屋台。ラーメンなら昭和21年創業の「赤のれん」も。", "Yatai stalls on Tenjin’s pavements at night, or ramen at Akanoren, founded in 1946."),
        lat=33.58833, lng=130.40108,
        body=T("天神でも、夕方になると渡辺通りなどの歩道に屋台が並びます。中洲の川沿いより会社帰りの人が多く、天神の駅からすぐです。屋台は1軒で長居せず、軽く食べて次へ行くのが楽しみ方。\n\n"
               "・福岡市の条例で、屋台は料金を見やすい場所に表示することになっています（「時価」は不可）。「お通し」や注文のしかたは店ごとなので、座る前に確かめると安心です。支払い方法も店ごとなので、現金も持っておくと困りません。\n"
               "・ラーメンなら、大名（だいみょう）の「元祖 赤のれん 節ちゃんラーメン」（写真5枚目から）。昭和21年創業の老舗で、平たい細麺の昔ながらの博多ラーメンです。赤いのれんとちょうちんが目印。営業時間は公式では確かめられませんでした（要確認）。\n\n"
               "帰りは天神駅から地下鉄で。博多行きの最終は0時半すぎです。",
               "In Tenjin too, yatai set up on the pavements of Watanabe-dori and nearby in the evening, right by the station and busy with office workers. Eat a little at one stall and move on.\n\n"
               "• By city rules, every stall must show its prices (no “market price”). Table charges and ordering differ, so check before you sit. Payment methods vary too, so carry some cash.\n"
               "• For ramen, try Ganso Akanoren Setchan Ramen in Daimyo (from photo 5): a shop founded in 1946, serving old-style Hakata ramen with flat thin noodles. Look for the red curtain and lanterns. Its hours could not be confirmed on an official site (please check).\n\n"
               "Back by subway from Tenjin; the last train to Hakata leaves just after 0:30."),
        gmaps=[gm("天神の屋台（渡辺通り）", "Tenjin yatai (Watanabe-dori)", 33.58833, 130.40108, "天神 屋台 渡辺通り"),
               gm("元祖 赤のれん 節ちゃんラーメン", "Ganso Akanoren Setchan Ramen", 33.58911, 130.39582, "元祖赤のれん 節ちゃんラーメン 天神本店")],
        links=[link("info", "屋台の利用について（福岡市）", "Using the yatai (Fukuoka City, Japanese)", YATAI_ROWS["qa"]),
               link("info", "屋台の紹介（よかなび）", "Yatai guide (Yokanavi)", YATAI_ROWS["yoka"])],
        rows=[row("hours", "屋台の多くは18:00ごろから深夜まで（店ごとに違う）。赤のれんの時間は要確認", "Most stalls from about 18:00 until late (varies). Akanoren’s hours: please check")],
        tip=T("屋台のルールは福岡市の屋台Q&A、時間はよかなび（福岡市の観光サイト）で確認しました。赤のれんは公式サイトが見つかりませんでした。",
              "Rules from Fukuoka City’s yatai Q&A; hours from Yokanavi (the city’s tourism site). No official site was found for Akanoren.")),
)

C = dict(
    file="fukuoka-tenjin.json", course="late",
    order=["kego", "akarenga", "kihinkan", "hirao", "castle", "ohori", "artmus", "nishikoen", "yatai"],
    spots=dict(
        kego=dict(
            pre=T("ビルの谷間の神社と明治の洋館2つ、緑の階段の屋上庭園、揚げたての天ぷら。午後は城の石垣と大きな池、池のほとりの美術館。夕方は丘の上から博多湾を見て、夜は天神の屋台へ。天神から歩きと地下鉄2駅で回る1日です。\n\n"
                  "9:30、地下鉄天神駅から歩いて5分ほど。博多駅のホテルからは地下鉄空港線で天神へ（3駅、210円）。",
                  "A shrine between office towers, two Meiji-era Western buildings, a terraced green roof and tempura straight from the fryer; in the afternoon, castle walls, a great pond and the art museum on its shore; at dusk, Hakata Bay from a hilltop park; at night, the yatai of Tenjin. A day on foot plus two subway stops.\n\n"
                  "9:30, about five minutes’ walk from Tenjin subway station. From a Hakata hotel, take the Kuko line to Tenjin (three stops, ¥210)."),
            caution=T("月曜は貴賓館・潮見櫓・日本庭園・美術館が休み", "Kihinkan, Shiomi Turret, Japanese garden and art museum closed Mondays"),
            notices=[N_YEAREND],
            time=(DEP, "9:30", "9:30")),
        akarenga=dict(pre=T("警固神社から北へ、渡辺通りを歩いて10分ほど。", "About ten minutes’ walk north along Watanabe-dori."), time=(VIS, "10:05〜10:20", "10:05–10:20")),
        kihinkan=dict(pre=T("赤煉瓦文化館から歩いて5分ほど。天神中央公園の東の端です。", "About five minutes’ walk, at the east end of Tenjin Central Park."), time=(VIS, "10:25〜11:00", "10:25–11:00")),
        hirao=dict(pre=T("公園を横切ってアクロス福岡へ。先にステップガーデンを上って、11時半ごろにひらおへ。",
                         "Across the park to ACROS Fukuoka. Climb the Step Garden first, then go down to Hirao around 11:30."),
                   time=(VIS, "11:05〜12:15（ステップガーデンを含む）", "11:05–12:15 (including the Step Garden)")),
        castle=dict(pre=T("天神駅から地下鉄で大濠公園駅へ（2駅・4分・210円）。5番出口から歩いて10分ほどで三の丸スクエア。",
                          "From Tenjin, the subway to Ohori-koen (two stops, 4 minutes, ¥210). Exit 5, then about ten minutes’ walk to Sannomaru Square."),
                    notices=[N_TENSHU, N_KOUROKAN], time=(VIS, "12:40〜13:45", "12:40–13:45")),
        ohori=dict(pre=T("城跡から南へ歩いて日本庭園へ（10分ほど）。", "Walk south from the castle to the Japanese garden (about 10 minutes)."), time=(VIS, "13:50〜14:40", "13:50–14:40")),
        artmus=dict(pre=T("日本庭園のとなり。", "Right next to the Japanese garden."), time=(VIS, "14:40〜16:00", "14:40–16:00")),
        nishikoen=dict(pre=T("池の西側を歩いて浮見堂へ、北の端から西公園へ（歩いて30分ほど）。12月は17:10ごろが日の入りです。",
                             "Walk up the west side of the pond via Ukimido and on from the north end to Nishi Park (about 30 minutes). In December the sun sets around 17:10."),
                       time=(VIS, "16:30〜17:20", "16:30–17:20")),
        yatai=dict(pre=T("西公園から大濠公園駅へ歩いて15分ほど、地下鉄で天神へ（2駅・4分）。",
                         "About 15 minutes’ walk back to Ohori-koen Station, then the subway to Tenjin (two stops, 4 minutes)."),
                   time=(VIS, "18:00〜21:00", "18:00–21:00")),
    ),
)


def sections(N):
    return [{"first": 1, "last": N["hirao"], "area": T("天神", "Tenjin"), "title": T("ビルの谷間の神社と明治の洋館、天ぷらでお昼", "A shrine, Meiji buildings and tempura for lunch")},
            {"first": N["castle"], "last": N["artmus"], "area": T("城内・大濠", "Castle and Ohori"), "title": T("福岡城跡と大濠公園、池のほとりの美術館", "The castle ruins, Ohori Park and the art museum")},
            {"first": N["nishikoen"], "last": N["yatai"], "area": T("西公園・天神", "Nishi Park / Tenjin"), "title": T("丘の上の夕方と、天神の屋台", "Dusk on the hill, yatai in Tenjin")}]


def hints(N, h, ns):
    return [
        h("hirao", {"none": ns("kihinkan")},
          "貴賓館に寄らない日（月曜など）は、天神中央公園と那珂川沿いを歩いてからアクロス福岡へ。ひらおは10:30から開いています。",
          "Skipping the Kihinkan (closed Mondays)? Stroll Tenjin Central Park and the riverside, then go to ACROS. Hirao opens at 10:30."),
        h("nishikoen", {"none": ns("artmus")},
          "美術館に寄らない日（月曜など）は、池を一周（約2km）してから西公園へ。",
          "Not going to the art museum (closed Mondays)? Walk the full loop of the pond (about 2 km) before heading to Nishi Park."),
        h("ohori", {"none": ns("castle")},
          "福岡城跡を外すなら、大濠公園駅から池の西側を回って南の日本庭園へ。",
          "Skipping the castle? From Ohori-koen Station walk round the west side of the pond to the Japanese garden at the south end."),
    ]


build(MID, "build_fukuoka_tenjin_data.py", C, S, PHOTOS, SOURCES, sections, hints, fixed=("kego", "yatai"),
      note="福岡 天神と大濠公園の1日（fukuoka-tenjin/ のページ専用。形は eizan-line.json と同じ）。天神9:30→警固神社→赤煉瓦文化館→貴賓館→ステップガーデンとひらお→地下鉄→福岡城跡→大濠公園→福岡市美術館→西公園→天神の屋台。",
      photo_note="写真は images/fukuoka-tenjin/（hirao・akanoren はオーナーの写真＝fukuoka/img/ と同じ、<id>-w<n>.jpg は Wikimedia Commons、一覧は scripts/fukuoka_tenjin_web_photos.json）。")
