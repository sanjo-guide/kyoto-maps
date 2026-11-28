#!/usr/bin/env python3
"""熊本（福岡から日帰り）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_kumamoto_data.py   （そのあと python3 scripts/sync_kumamoto.py）
- data/routes/kumamoto.json … 博多9:06の新幹線→熊本駅→市電→熊本城→城彩苑でお昼→市電で水前寺成趣園→上通・下通・くまモンスクエア→
  市役所14階の展望ロビー→熊本ラーメン→熊本19:56か20:35の新幹線で博多へ（8か所）
- コースを1つにした理由：熊本城は9:00に開き、開門に合わせて行くと空いている、というほどの混み方の差は公式の情報からは言えない。
  早く出るコースを作るより、9時台に出て夕方の展望ロビーと晩ごはんまでつなぐ1日のほうが、ゲストにとって分かりやすい
- 起点は福岡のホテル（博多駅〜天神のあたり）
- 写真はオーナーの写真（2025年3月17・18日、images/kumamoto/<スポットのid>-<番号>.jpg。博多駅だけ福岡のページの写真）と、
  Wikimedia Commons（<スポットのid>-w<番号>.jpg、一覧は scripts/kumamoto_web_photos.json）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 新幹線と市電の時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ。JR九州のダイヤ改正（春）のあとは確かめ直す
- 2026年7月の地震（令和8年熊本地震）のあと、わくわく座は休館していて2026年12月1日に再開。城の順路が変わったら公式サイトで確かめて直す
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/kumamoto"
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


def q(f, t, day, hm, kind="d", shin=1):
    """確かめた乗換案内（Yahoo!路線情報）の検索結果のURL。day は '2026-12-03' の形"""
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": {"d": 1, "l": 2, "a": 4}[kind],
         "ticket": "ic", "expkind": 1, "shin": shin, "ex": 1, "lb": 0, "al": 0, "hb": 0, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/kumamoto_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
# オーナーの写真（2025年3月17・18日）。博多駅の2枚は福岡のページ（fukuoka/img の hakata-sta-2・hakata-sta-6）を写したもの
PHOTOS = dict(hakata=own("hakata", 2), eki=own("eki", 2), jo=own("jo", 9), josaien=own("josaien", 1) + W("josaien"),
              suizenji=own("suizenji", 8), machi=W("machi"), ramen=own("ramen", 2), kaeri=own("kaeri", 1))

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜と土曜
CK = "https://castle.kumamoto-guide.jp"
U = dict(
    castle=CK + "/info/", castle_top=CK + "/", castle_en=CK + "/en/",
    castle_free=CK + "/news/detail/1495", castle_ticket=CK + "/news/detail/1493", castle_kato=CK + "/news/detail/1491",
    city_free="https://www.city.kumamoto.jp/kiji00373712/index.html",
    johsaien="https://sakuranobaba-johsaien.jp/about", waku="https://sakuranobaba-johsaien.jp/about_wakuwakuza",
    waku_open="https://sakuranobaba-johsaien.jp/%e3%80%90%e9%87%8d%e8%a6%81%e3%80%91%e7%86%8a%e6%9c%ac%e5%9f%8e%e3%83%9f%e3%83%a5%e3%83%bc%e3%82%b8%e3%82%a2%e3%83%a0-%e3%82%8f%e3%81%8f%e3%82%8f%e3%81%8f%e5%ba%a7%e3%81%ae%e9%96%8b%e9%a4%a8%e3%81%ab/",
    suizenji="https://www.suizenji.or.jp/guide/", suizenji_top="https://www.suizenji.or.jp/",
    lux="https://www.suizenji.or.jp/event/luxnight-kumamoto-2026/",
    tram="https://www.kotsu-kumamoto.jp/", tram_pay="https://www.kotsu-kumamoto.jp/one_html3/pub/Default.aspx?c_id=62",
    tram_pass="https://www.kotsu-kumamoto.jp/kihon/pub/detail.aspx?c_id=66&id=1433&pg=1",
    kumamon="https://kumamon-land.jp/squares/",
    keika="https://keika-raumen.co.jp/shop_kmkt.html",
    sugoca="https://www.jrkyushu.co.jp/sugoca/area/each/index.html",
    railpass="https://www.jrkyushu.co.jp/english/railpass/railpass.html",
    jr="https://www.jrkyushu.co.jp/",
    fukuoka="../fukuoka/",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=d) for a, b, c, d in [
    ("博多→熊本 平日", q("博多", "熊本", D1, "08:50"), "8:51 つばめ315号→9:40、9:06 さくら741号→9:44。5,310円（乗車券2,420円＋自由席特急料金2,890円）", CHECKED),
    ("博多→熊本 土曜", q("博多", "熊本", D2, "08:50"), "平日と同じ（9:06→9:44）", CHECKED),
    ("熊本→博多 夜 平日・土曜", q("熊本", "博多", D1, "19:50"), "19:56 つばめ334号→20:44、20:35 みずほ614号→21:07、20:38 つばめ336号→21:27。5,310円（土曜も同じ）", CHECKED),
    ("熊本→博多 最終", q("熊本", "博多", D1, "23:59", "l"), "23:16 さくら410号→博多23:54（土曜も同じ）", CHECKED),
    ("天神→博多（地下鉄）", q("天神", "博多", D1, "08:40", shin=0), "空港線で5分、210円", CHECKED),
    ("熊本駅前→熊本城・市役所前（市電）平日", q("熊本駅前", "熊本城・市役所前", D1, "09:50", shin=0), "9:52→10:10、9:59→10:16、10:07→10:25（A系統）、200円", CHECKED),
    ("熊本駅前→熊本城・市役所前（市電）土曜", q("熊本駅前", "熊本城・市役所前", D2, "09:50", shin=0), "9:50→10:05、9:57→10:15、10:05→10:20", CHECKED),
    ("熊本城・市役所前→水前寺公園（市電）", q("熊本城・市役所前", "水前寺公園", D1, "13:40", shin=0), "平日 13:45→14:04、13:52→14:11。土曜 13:40→13:59、13:45→14:04。200円", CHECKED),
    ("水前寺公園→通町筋（市電）", q("水前寺公園", "通町筋", D1, "15:30", shin=0), "平日 15:35→15:51、15:42→16:00。土曜 15:30→15:46、15:35→15:51", CHECKED),
    ("花畑町→熊本駅前（市電）", q("花畑町", "熊本駅前", D1, "19:10", shin=0), "平日 19:19→19:36。土曜 19:16→19:33、19:21→19:38", CHECKED),
    ("熊本市交通局 運賃", U["tram"], "均一運賃 大人200円", CHECKED),
    ("熊本市交通局 お支払方法", U["tram_pay"], "現金、交通系ICカード（Kitaca・PASMO・Suica・manaca・TOICA・PiTaPa・ICOCA・はやかけん・nimoca・SUGOCA ほか）、タッチ決済（Visa・JCB・Amex・Diners・Discover・銀聯・Mastercard。降りるときに降車口の読み取り部へ）、QRコード決済", CHECKED),
    ("熊本市電1日乗車券", U["tram_pass"], "モバイル（QUICK TRIP はブラウザで購入、アプリ不要）大人500円、紙の券 大人700円。バスには使えない", CHECKED),
    ("JR九州 SUGOCA のエリア", U["sugoca"], "SUGOCA のチャージ残額では、九州新幹線および西九州新幹線には乗車できない", CHECKED),
    ("JR九州レールパス", U["railpass"], "北部九州 3日間15,000円・5日間17,000円。九州新幹線（博多〜熊本）に乗れる", CHECKED),
    ("熊本城 観覧案内", U["castle"], "9〜翌6月 9:00〜17:00（最終入園16:00、天守閣の最終登閣16:30）、7〜8月は19:00まで。休園12月29日。平日は南口からの入出場のみ、土日祝は北口・南口。高校生以上800円。2館共通券（熊本城・わくわく座）850円。有料区域内に大型荷物のロッカーなし（二の丸お休み処前か城彩苑の観光案内所前）。天守閣にキャスター付きの荷物は持ち込めない。WEBで電子チケットの事前購入可。熊本市役所14階展望ロビー：平日8:00〜22:00、土日祝9:00〜22:00、年末年始は休み", CHECKED),
    ("熊本城 2館・3館共通券の販売再開（2026-11-24）", U["castle_ticket"], "わくわく座が12月1日から再開するのに合わせ、同日から2館・3館共通券の販売を再開", CHECKED),
    ("熊本城の無料開放（2026-11-27）", U["castle_free"], "2026年12月19日（土）・20日（日）は「令和8年熊本地震 心の復興事業」で熊本城を無料開放", CHECKED),
    ("熊本市 心の復興事業の無料開放", U["city_free"], "12月19日・20日、熊本城や動植物園など市内14施設を無料開放（居住地を問わず）", CHECKED),
    ("加藤神社周辺の交通規制の解除（2026-11-18）", U["castle_kato"], "令和8年熊本地震の影響で行っていた加藤神社周辺の片側通行規制を、11月18日15時に解除", CHECKED),
    ("桜の馬場 城彩苑", U["johsaien"], "桜の小路：お土産処9:00〜18:00、お食事処11:00〜18:00（店ごとに異なる）、定休日なし。総合観光案内所9:00〜17:30、12月30〜31日休み", CHECKED),
    ("わくわく座", U["waku"], "9:00〜17:30（入館17:00まで）、大人300円。12月29日休館、12月30・31日は臨時開館", CHECKED),
    ("わくわく座の開館（2026-11-17）", U["waku_open"], "令和8年熊本地震の影響で臨時休館していたが、2026年12月1日（火）から開館", CHECKED),
    ("水前寺成趣園 ご利用案内", U["suizenji"], "年中無休、8:30〜17:00（最終入園16:30）、大人（16歳以上）500円。園内案内ガイド（月・火・木・金、1名1,000円）", CHECKED),
    ("Lux Night KUMAMOTO 2026（水前寺成趣園）", U["lux"], "2026年11月6日〜12月6日、18:00〜21:00（最終入園20:30）、一般2,000円（WEB1,800円）、当日券は現金・クレジットカード", CHECKED),
    ("くまモンスクエア", U["kumamon"], "手取本町8-2 テトリアくまもとビル1階、10時〜19時。くまモンのステージはほぼ毎日（時間はカレンダーで）", CHECKED),
    ("日の入り（熊本）12月", "https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s4412.html", "12月1日 17:11（国立天文台 暦計算室）", CHECKED),
    ("熊本→博多 21時台", q("熊本", "博多", D1, "21:00"), "21:11→博多21:50、21:56→22:45", CHECKED),
    ("桂花ラーメン 熊本の店舗", U["keika"], "本店（花畑町11-9）月〜木11:00〜24:00（LO23:50）、金・土11:00〜25:00（LO24:50）、日・祝日11:00〜16:30（LO16:20）。新幹線口（FC店、春日3-15-1）11:00〜22:00（LO21:30）。サクラマチクマモト（FC店）11:00〜21:00", CHECKED),
]]

JR = link("timetable", "JR九州", "JR Kyushu", U["jr"])
TRAM = link("timetable", "熊本市電（運賃・時刻）", "Kumamoto City Tram (Japanese)", U["tram"])

N_FREE = notice(
    "12月19日・20日は熊本城が無料", "Kumamoto Castle is free on 19–20 December",
    "2026年7月の地震（令和8年熊本地震）からの「心の復興」事業で、2026年12月19日（土）・20日（日）は熊本城が無料です（だれでも）。市の動植物園など、ほかの13施設も無料になります。",
    "As part of the recovery programme after the July 2026 earthquake, Kumamoto Castle is free for everyone on Saturday 19 and Sunday 20 December 2026, along with 13 other city facilities.",
    U["castle_free"], to="2026-12-20")
N_WAKU = notice(
    "わくわく座は12月1日から", "Wakuwakuza reopens on 1 December",
    "城彩苑の熊本城ミュージアム わくわく座は、2026年7月の地震のあと休館していて、12月1日（火）に開きます。熊本城との2館共通券（850円）も同じ日から売られます。",
    "The Wakuwakuza museum at Johsaien closed after the July 2026 earthquake and reopens on Tuesday 1 December. The combined ticket with the castle (¥850) goes back on sale the same day.",
    U["waku_open"], to="2026-11-30")
N_YEAREND = notice(
    "年末年始", "New Year",
    "熊本城とわくわく座は12月29日が休み（わくわく座は30・31日は開館）。城彩苑の観光案内所は12月30・31日が休み、市役所14階の展望ロビーは年末年始が休みです。水前寺成趣園は年中無休です。",
    "Kumamoto Castle and Wakuwakuza close on 29 December (Wakuwakuza opens on the 30th and 31st). The Johsaien tourist information centre closes 30–31 December, and the City Hall observation lobby over New Year. Suizenji Garden is open every day.",
    U["castle"], start="2026-12-15", to="2027-01-04")
N_LUX = notice(
    "12月6日までは夜のライトアップ", "Evening light show until 6 December",
    "水前寺成趣園で「Lux Night KUMAMOTO 2026」（2026年11月6日〜12月6日、18:00〜21:00、最終入園20:30、一般2,000円・WEB1,800円）。見て帰るなら、熊本21:11発（博多21:50着）か、その次の新幹線で。",
    "‘Lux Night KUMAMOTO 2026’ lights up Suizenji Garden from 6 November to 6 December 2026 (18:00–21:00, last entry 20:30, ¥2,000 or ¥1,800 online). If you stay for it, take the 21:11 Shinkansen (Hakata 21:50) or a later one.",
    U["lux"], to="2026-12-06")

S = dict(
    hakata=dict(
        name=T("博多駅（スタート）", "Hakata Station (start)"), kind=T("駅", "Station"),
        blurb=T("九州新幹線で熊本まで38分。「さくら」なら乗り換えなしで熊本に着きます。",
                "38 minutes to Kumamoto on the Kyushu Shinkansen; the Sakura goes straight there."),
        lat=33.58975, lng=130.42063,
        body=T("・9:06発のさくら741号で、熊本9:44着（平日も土曜も同じ）。その前は8:51発のつばめ315号（9:40着）。\n"
               "・運賃と料金は、自由席で5,310円（乗車券2,420円＋自由席特急券2,890円）。\n"
               "・九州新幹線は、SUGOCA などの交通系ICカードのチャージでは乗れません。券売機か窓口できっぷを買います。JR九州レールパス（北部九州、3日間15,000円）なら乗れます。\n"
               "・天神からは地下鉄空港線で博多まで5分（210円）。",
               "• The 9:06 Sakura 741 reaches Kumamoto at 9:44 (same on weekdays and Saturdays). An earlier option is the 8:51 Tsubame 315 (9:40).\n"
               "• Unreserved seat: ¥5,310 (fare ¥2,420 + unreserved express ticket ¥2,890).\n"
               "• You cannot ride the Kyushu Shinkansen on IC card credit such as SUGOCA; buy a ticket from a machine or the ticket office. The JR Kyushu Rail Pass (Northern Kyushu, 3 days ¥15,000) covers it.\n"
               "• From Tenjin, the Kuko subway line takes 5 minutes to Hakata (¥210)."),
        gmaps=[gm("JR博多駅", "JR Hakata Station", 33.58975, 130.42063, "JR博多駅")],
        links=[JR, link("official", "JR九州レールパス", "JR Kyushu Rail Pass", U["railpass"])],
        rows=[row("train", "博多9:06（さくら741号）→熊本9:44", "Hakata 9:06 (Sakura 741) → Kumamoto 9:44"),
              row("fee", "自由席5,310円（交通系ICカードでは乗れません）", "Unreserved ¥5,310 (IC cards not accepted)")],
        tip=T("新幹線の時刻と運賃は乗換案内で2026年12月3日（木）・5日（土）のダイヤを、ICカードとレールパスはJR九州の公式サイトで確認しました。JR九州は春にダイヤ改正があります。",
              "Shinkansen times and fares from a route planner for 3 and 5 December 2026; IC cards and the rail pass from JR Kyushu. JR Kyushu revises its timetable in spring.")),

    eki=dict(
        name=T("熊本駅と市電", "Kumamoto Station and the tram"), kind=T("駅・市電", "Station and tram"),
        blurb=T("駅前から市電に乗れば、熊本城の近くまで17分。1日に4回乗るなら、1日乗車券が得です。",
                "From the station square the tram reaches the castle in 17 minutes. Riding four times today, a day pass pays off."),
        lat=32.78980, lng=130.68860,
        body=T("・市電の「熊本駅前」電停は、白川口（東口）を出た駅前広場にあります。A系統（健軍町・交通局前行き）で「熊本城・市役所前」まで17分ほど。\n"
               "・運賃は1回200円。交通系ICカード（Suica・SUGOCA など）、クレジットカードのタッチ決済（降りるときに降車口の読み取り機へ）、QRコード決済、現金で払えます。\n"
               "・この日は4回乗るので、1日乗車券が得です。ブラウザで買える「QUICK TRIP」のモバイル券なら500円（アプリ不要）、紙の券は700円。\n"
               "・電車は数分おきに来ます。",
               "• The Kumamoto-ekimae tram stop is on the square outside the Shirakawa (east) exit. Take line A (for Kengun-machi or Kotsukyoku-mae) about 17 minutes to Kumamotojo/Shiyakusho-mae.\n"
               "• Each ride is ¥200. Pay with a transit IC card (Suica, SUGOCA and so on), a contactless credit card (tap the reader at the exit door when you get off), a QR code app or cash.\n"
               "• You ride four times today, so a day pass pays off: the QUICK TRIP mobile pass, bought in your browser with no app, is ¥500; the paper pass is ¥700.\n"
               "• Trams come every few minutes."),
        gmaps=[gm("熊本駅前電停", "Kumamoto-ekimae tram stop", 32.78960, 130.69020, "熊本駅前 電停")],
        links=[TRAM, link("official", "市電の払い方（ICカード・タッチ決済）", "Paying on the tram (Japanese)", U["tram_pay"]),
               link("official", "市電1日乗車券", "Tram day pass (Japanese)", U["tram_pass"])],
        rows=[row("train", "市電 熊本駅前9:59→熊本城・市役所前10:16（土曜9:57→10:15）", "Tram: Kumamoto-ekimae 9:59 → Kumamotojo/Shiyakusho-mae 10:16 (Sat 9:57 → 10:15)"),
              row("fee", "市電 1回200円、1日乗車券 モバイル500円・紙700円", "Tram ¥200 a ride; day pass ¥500 (mobile) or ¥700 (paper)")],
        tip=T("運賃・払い方・1日乗車券は熊本市交通局の公式サイト、時刻は乗換案内（2026年12月3日・5日）で確認しました。",
              "Fares, payment and the day pass from the Kumamoto City Transportation Bureau; times from a route planner (3 and 5 Dec 2026).")),

    jo=dict(
        name=T("熊本城（くまもとじょう）", "Kumamoto Castle"), kind=T("城", "Castle"),
        caution=T("平日の出入りは南口だけ。最終入園16:00", "Weekdays: South Gate only. Last entry 16:00"),
        blurb=T("加藤清正（かとうきよまさ）が築いた、黒い板壁と反りの強い石垣の城。地震からの復旧の途中を、見学通路から見られます。",
                "Kato Kiyomasa’s castle of black walls and steeply curving stone ramparts. Visitor walkways let you see the earthquake repairs in progress."),
        lat=32.80630, lng=130.70580,
        body=T("・電停「熊本城・市役所前」から南口まで歩いて10分ほど。平日は南口からしか出入りできません（土日祝は北口も。工事で北口が使えない日もあります）。\n"
               "・天守閣の中は博物館で、最上階からは熊本の街が見渡せます。最終入園は16:00、天守閣に上がれるのは16:30まで。\n"
               "・地震で崩れた石垣や建物の復旧が、今も続いています。崩れた石垣を、そのままの姿で見られる場所もあります。\n"
               "・入園料800円。12月1日からは、城彩苑のわくわく座との2館共通券（850円）が使えます。WEBで日時を決めて電子チケットを買っておくこともできます。\n"
               "・有料区域の中にはコインロッカーがなく、天守閣にはキャスター付きの荷物を持ち込めません。大きな荷物は、二の丸お休み処の前か城彩苑の観光案内所の前のロッカーへ。\n"
               "・土日祝に北口から出ると、すぐ北の加藤神社から天守閣を見られます。",
               "• About 10 minutes on foot from the Kumamotojo/Shiyakusho-mae tram stop to the South Gate. On weekdays you can only enter and leave by the South Gate (the North Gate also opens on weekends and holidays, unless works close it).\n"
               "• Inside the keep is a museum; the top floor looks out over the city. Last entry 16:00; the keep until 16:30.\n"
               "• Repairs to walls and buildings damaged by earthquakes are still going on. In places you can still see collapsed ramparts as they fell.\n"
               "• Entry ¥800. From 1 December, a ¥850 combined ticket also covers the Wakuwakuza museum at Johsaien. You can buy a timed e-ticket online in advance.\n"
               "• There are no lockers inside the paid area, and wheeled luggage is not allowed in the keep. Use the lockers outside the Ninomaru rest house or the Johsaien tourist information centre.\n"
               "• On weekends and holidays, leave by the North Gate and look back at the keep from Kato Shrine just to the north."),
        gmaps=[gm("熊本城 天守閣", "Kumamoto Castle keep", 32.80630, 130.70580, "熊本城 天守閣"),
               gm("熊本城 南口", "Kumamoto Castle South Gate", 32.80390, 130.70570, "熊本城 南口券売所")],
        links=[link("official", "熊本城 観覧案内（時間・料金）", "Kumamoto Castle: hours and fees", U["castle"], U["castle_en"])],
        notices=[N_FREE, N_WAKU, N_YEAREND],
        rows=[row("hours", "9:00〜17:00（最終入園16:00、天守閣は16:30まで）。7・8月は19:00まで", "9:00–17:00 (last entry 16:00; keep until 16:30). Until 19:00 in July and August"),
              row("closed", "12月29日", "29 December"),
              row("fee", "800円（わくわく座との共通券850円）", "¥800 (¥850 with Wakuwakuza)")],
        tip=T("時間・料金・入口・ロッカーは熊本城の公式サイトで確認しました。",
              "Hours, fees, gates and lockers from the castle’s official website.")),

    josaien=dict(
        name=T("桜の馬場 城彩苑（じょうさいえん）", "Sakuranobaba Johsaien"), kind=T("お昼・みやげ", "Lunch and shops"),
        blurb=T("城の南のふもとに、江戸の城下町をまねた通りと、食事やみやげの店が23軒。熊本城のことが分かるわくわく座もここにあります。",
                "At the south foot of the castle, a street built like an Edo-period castle town with 23 places to eat and shop, plus the Wakuwakuza castle museum."),
        lat=32.80356, lng=130.70356,
        body=T("・お食事処は11:00〜18:00、お土産処は9:00〜18:00（店によって違います）。定休日はありません。\n"
               "・熊本城ミュージアム わくわく座（9:00〜17:30、入館17:00まで、300円）は、2026年7月の地震のあと休館していて、12月1日に開きます。\n"
               "・総合観光案内所（9:00〜17:30）とコインロッカーがあります。",
               "• Restaurants 11:00–18:00, shops 9:00–18:00 (it varies by shop). No closing days.\n"
               "• The Wakuwakuza museum (9:00–17:30, last entry 17:00, ¥300) closed after the July 2026 earthquake and reopens on 1 December.\n"
               "• There is a tourist information centre (9:00–17:30) with coin lockers."),
        gmaps=[gm("桜の馬場 城彩苑", "Sakuranobaba Johsaien", 32.80356, 130.70356, "桜の馬場 城彩苑")],
        links=[link("official", "城彩苑（店と時間）", "Johsaien (Japanese)", U["johsaien"]),
               link("official", "わくわく座", "Wakuwakuza (Japanese)", U["waku"])],
        notices=[N_WAKU],
        rows=[row("hours", "お食事処11:00〜18:00、お土産処9:00〜18:00", "Restaurants 11:00–18:00, shops 9:00–18:00"),
              row("fee", "わくわく座300円（熊本城との共通券850円）", "Wakuwakuza ¥300 (¥850 with the castle)")],
        tip=T("時間と料金は城彩苑の公式サイトで確認しました。",
              "Hours and fees from the Johsaien website.")),

    suizenji=dict(
        name=T("水前寺成趣園（すいぜんじじょうじゅえん）", "Suizenji Jojuen Garden"), kind=T("庭園", "Garden"),
        blurb=T("阿蘇の伏流水がわく池のまわりに、築山が続く大名庭園。富士山の形の小山がいちばんの見どころです。",
                "A daimyo garden of rolling mounds around a pond fed by spring water from Aso. The little Mt. Fuji is the highlight."),
        lat=32.79074, lng=130.73490,
        body=T("・電停「水前寺公園」から、みやげ物屋の並ぶ参道を歩いて5分ほど。\n"
               "・築山は東海道五十三次を表したといわれます。池の飛び石や、茶屋の古今伝授の間（こきんでんじゅのま）からの眺めも。\n"
               "・園内の出水神社（いずみじんじゃ）には、細川家の殿さまがまつられています。\n"
               "・8:30〜17:00（最終入園16:30）、年中無休、大人500円。月・火・木・金曜は園内案内のガイド（1人1,000円）もあります。",
               "• About 5 minutes on foot from the Suizenji-koen tram stop, along a street of souvenir shops.\n"
               "• The mounds are said to depict the 53 stations of the old Tokaido road. The stepping stones across the pond and the view from the Kokin-denju-no-ma teahouse are lovely too.\n"
               "• Izumi Shrine in the garden enshrines the Hosokawa lords.\n"
               "• 8:30–17:00 (last entry 16:30), open every day, adults ¥500. Garden guides are available on Monday, Tuesday, Thursday and Friday (¥1,000 per person)."),
        gmaps=[gm("水前寺成趣園", "Suizenji Jojuen", 32.79074, 130.73490, "水前寺成趣園")],
        links=[link("official", "水前寺成趣園 ご利用案内", "Suizenji Jojuen: visiting", U["suizenji"])],
        notices=[N_LUX],
        rows=[row("hours", "8:30〜17:00（最終入園16:30）、年中無休", "8:30–17:00 (last entry 16:30), open daily"),
              row("fee", "大人500円", "Adults ¥500")],
        tip=T("時間と料金は水前寺成趣園の公式サイトで確認しました。写真は2025年3月です。",
              "Hours and fees from the garden’s website. Photos from March 2025.")),

    machi=dict(
        name=T("上通・下通とくまモンスクエア", "Kamitori and Shimotori arcades, Kumamon Square"), kind=T("商店街・夕方の眺め", "Arcades and an evening view"),
        blurb=T("屋根のある商店街が通町筋の北と南に続きます。夕方は市役所の14階から、城を見下ろしてから晩ごはんへ。",
                "Covered shopping streets run north and south of Torichosuji. Towards evening, look down on the castle from the 14th floor of City Hall before dinner."),
        lat=32.80270, lng=130.70960,
        body=T("・電停「通町筋」の北が上通（かみとおり）、南が下通（しもとおり）。雨の日も歩けます。\n"
               "・くまモンスクエア（10:00〜19:00）は、通町筋の東のテトリアくまもとビル1階。くまモンのステージはほとんど毎日あり、時間は公式サイトのカレンダーで分かります。\n"
               "・熊本市役所の14階は展望ロビーで、だれでも無料で入れます（平日8:00〜22:00、土日祝9:00〜22:00、年末年始は休み）。天守閣と本丸御殿を上から見られるので、日の入りのころに（熊本の日の入りは12月1日が17:11。夏は19時すぎ）。土日祝と、平日の18時以降は南側の玄関から入ります。",
               "• North of the Torichosuji tram stop is Kamitori, south is Shimotori. Both are covered, so they work in the rain.\n"
               "• Kumamon Square (10:00–19:00) is on the ground floor of the Tetoria Kumamoto building, east of Torichosuji. Kumamon appears on stage almost every day; times are on the website’s calendar.\n"
               "• The 14th floor of Kumamoto City Hall is a free observation lobby (weekdays 8:00–22:00, weekends and holidays 9:00–22:00, closed over New Year). It looks down on the keep and the palace, so go around sunset (17:11 on 1 December in Kumamoto; after 19:00 in summer). On weekends, holidays and weekdays after 18:00, use the south entrance."),
        gmaps=[gm("下通", "Shimotori", 32.80098, 130.70877, "下通 熊本"),
               gm("くまモンスクエア", "Kumamon Square", 32.80185, 130.71244, "くまモンスクエア"),
               gm("熊本市役所（14階 展望ロビー）", "Kumamoto City Hall (14F lobby)", 32.80330, 130.70803, "熊本市役所")],
        links=[link("official", "くまモンスクエア", "Kumamon Square (Japanese)", U["kumamon"]),
               link("official", "市役所14階展望ロビー（熊本城の公式サイト）", "City Hall observation lobby (castle website, Japanese)", U["castle"])],
        rows=[row("hours", "くまモンスクエア10:00〜19:00、市役所展望ロビー22:00まで", "Kumamon Square 10:00–19:00; City Hall lobby until 22:00")],
        tip=T("くまモンスクエアは公式サイト、市役所の展望ロビーは熊本城の公式サイトで確認しました。",
              "Kumamon Square from its website; the City Hall lobby from the castle’s website.")),

    ramen=dict(
        name=T("熊本ラーメンと晩ごはん", "Kumamoto ramen for dinner"), kind=T("晩ごはん", "Dinner"),
        caution=T("桂花の本店は日曜・祝日は16:30まで", "Keika’s main shop closes at 16:30 on Sundays and holidays"),
        blurb=T("焦がしにんにくの油（マー油）を浮かべた豚骨スープが熊本ラーメン。桂花は昭和30年からの店です。",
                "Kumamoto ramen: pork-bone broth with a slick of burnt-garlic oil, mayu. Keika has been serving it since 1955."),
        lat=32.80185, lng=130.70749,
        body=T("・桂花ラーメン 本店（花畑町、市役所と下通のあいだ）：月〜木11:00〜24:00、金・土11:00〜25:00、日・祝日は11:00〜16:30。電停「花畑町」まで歩いて3分ほどです。\n"
               "・日曜・祝日や、新幹線の時間が近いときは、熊本駅の新幹線口の店（11:00〜22:00、注文21:30まで）へ。\n"
               "・馬刺しも熊本の名物です。出す店は多いので、休みと時間を店ごとに確かめてから。",
               "• Keika Ramen main shop (Hanabatacho, between City Hall and Shimotori): Mon–Thu 11:00–24:00, Fri–Sat 11:00–25:00, Sundays and holidays 11:00–16:30. The Hanabatacho tram stop is about 3 minutes away.\n"
               "• On Sundays and holidays, or if your train is close, go to the Keika at Kumamoto Station’s Shinkansen exit (11:00–22:00, last order 21:30).\n"
               "• Basashi (horse-meat sashimi) is the other Kumamoto speciality. Many places serve it; check each one’s hours and closing days first."),
        gmaps=[gm("桂花ラーメン 本店", "Keika Ramen main shop", 32.80185, 130.70749, "桂花ラーメン 本店 熊本"),
               gm("桂花ラーメン 熊本駅新幹線口店", "Keika Ramen, Kumamoto Station Shinkansen exit", 32.78985, 130.68798, "桂花ラーメン 熊本駅新幹線口店")],
        links=[link("official", "桂花ラーメン 熊本の店（時間）", "Keika Ramen Kumamoto shops (Japanese)", U["keika"]),
               link("info", "福岡のおすすめ（このサイト）", "Fukuoka guide (this site)", U["fukuoka"])],
        rows=[row("hours", "本店 月〜木24:00まで・金土25:00まで・日祝16:30まで。新幹線口の店 11:00〜22:00", "Main shop: until 24:00 Mon–Thu, 25:00 Fri–Sat, 16:30 Sun/holidays. Station shop 11:00–22:00")],
        tip=T("時間は桂花ラーメンの公式サイトの店舗一覧で確認しました。写真は熊本駅の店です（2025年3月）。",
              "Hours from Keika Ramen’s shop list. Photos: the station shop, March 2025.")),

    kaeri=dict(
        name=T("熊本駅から新幹線で博多へ", "Back to Hakata by Shinkansen"), kind=T("帰り", "Return"),
        blurb=T("市電で熊本駅前へ戻って、新幹線で博多まで32〜49分。最終は23:16発です。",
                "The tram back to the station, then 32–49 minutes to Hakata by Shinkansen. The last one leaves at 23:16."),
        lat=32.78980, lng=130.68860,
        body=T("・市電「花畑町」から「熊本駅前」まで17分ほど（平日19:19発→19:36、土曜19:16発→19:33など）。\n"
               "・新幹線：19:56つばめ334号→博多20:44、20:35みずほ614号→21:07、20:38つばめ336号→21:27。最終は23:16さくら410号→23:54。\n"
               "・帰りも自由席で5,310円。駅の券売機か窓口できっぷを買ってから改札へ。",
               "• From the Hanabatacho tram stop to Kumamoto-ekimae takes about 17 minutes (weekdays 19:19 → 19:36, Saturdays 19:16 → 19:33 and so on).\n"
               "• Shinkansen: 19:56 Tsubame 334 → Hakata 20:44, 20:35 Mizuho 614 → 21:07, 20:38 Tsubame 336 → 21:27. The last is the 23:16 Sakura 410 → 23:54.\n"
               "• ¥5,310 unreserved again. Buy the ticket from a machine or the office before the gates."),
        gmaps=[gm("JR熊本駅", "JR Kumamoto Station", 32.78980, 130.68860, "JR熊本駅")],
        links=[JR, TRAM],
        rows=[row("train", "熊本19:56→博多20:44、20:35→21:07。最終23:16→23:54", "Kumamoto 19:56 → Hakata 20:44, 20:35 → 21:07. Last 23:16 → 23:54")],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確認しました（土曜も同じ時刻）。",
              "Times from a route planner for 3 and 5 December 2026 (the same on Saturdays).")),
)

ORDER = ["hakata", "eki", "jo", "josaien", "suizenji", "machi", "ramen", "kaeri"]
PRE = dict(
    hakata=(T("9:06の新幹線で熊本へ。市電で熊本城に上がり、城彩苑でお昼。午後は水前寺成趣園の庭を歩き、上通・下通をぶらぶらして、日の入りのころに市役所14階から城を見下ろします。熊本ラーメンを食べて、20時ごろの新幹線で博多へ戻ります。",
              "Take the 9:06 Shinkansen to Kumamoto. Ride the tram up to the castle and have lunch at Johsaien. In the afternoon, walk Suizenji Garden, wander the Kamitori and Shimotori arcades, and look down on the castle from the 14th floor of City Hall around sunset. Then Kumamoto ramen and a Shinkansen back to Hakata around 20:00."),
            (DEP, "9:06（博多駅に8:50ごろ）", "9:06 (be at Hakata Station by about 8:50)")),
    eki=(T("9:44着。白川口（東口）を出て、熊本駅前9:59発の市電に（土曜は9:57発）。",
           "Arrive 9:44. Leave by the Shirakawa (east) exit and take the 9:59 tram from Kumamoto-ekimae (Saturdays 9:57)."),
         (MOV, "9:44着、市電で10:16に熊本城・市役所前", "arrive 9:44; tram to Kumamotojo/Shiyakusho-mae by 10:16")),
    jo=(T("10:16に電停を降りて、南口から入ります。天守閣の上まで上がって、12:15ごろに南口を出ます。",
          "Off the tram at 10:16 and in through the South Gate. Climb to the top of the keep and leave by the South Gate around 12:15."),
        (VIS, "10:30〜12:15", "10:30–12:15")),
    josaien=(T("南口から坂を下りて城彩苑へ。お昼のあと、12月からはわくわく座へ。13:40ごろ電停へ戻ります。",
               "Walk down from the South Gate to Johsaien. After lunch, Wakuwakuza (from December). Head back to the tram stop around 13:40."),
             (VIS, "12:20〜13:40", "12:20–13:40")),
    suizenji=(T("熊本城・市役所前13:45発の市電で水前寺公園14:04着（土曜は13:40発→13:59も）。15:30ごろまで。",
                "The 13:45 tram from Kumamotojo/Shiyakusho-mae reaches Suizenji-koen at 14:04 (on Saturdays also 13:40 → 13:59). Stay until about 15:30."),
              (VIS, "14:10〜15:30", "14:10–15:30")),
    machi=(T("水前寺公園15:35発の市電で通町筋15:51着。上通・下通とくまモンスクエアを歩き、17時ごろ市役所の14階へ（12月の日の入りは17:11ごろ）。",
             "The 15:35 tram from Suizenji-koen reaches Torichosuji at 15:51. Walk the arcades and Kumamon Square, then go up to the 14th floor of City Hall around 17:00 (in December the sun sets around 17:11)."),
           (VIS, "16:00〜17:40", "16:00–17:40")),
    ramen=(T("市役所から本店まで歩いて5分ほど。19時すぎに店を出て、花畑町の電停へ。",
             "About five minutes on foot from City Hall to the main shop. Leave soon after 19:00 for the Hanabatacho tram stop."),
           (VIS, "17:45〜19:10", "17:45–19:10")),
    kaeri=(T("花畑町19:19発（土曜19:16発）の市電で熊本駅前へ。19:56のつばめか、20:35のみずほで博多へ。",
             "The 19:19 tram from Hanabatacho (Saturdays 19:16) to Kumamoto-ekimae, then the 19:56 Tsubame or the 20:35 Mizuho to Hakata."),
           (DEP, "19:56（博多20:44着）か20:35（21:07着）", "19:56 (Hakata 20:44) or 20:35 (21:07)")),
)


def spot(no, sid):
    b = S[sid]
    pre, (label, tja, ten) = PRE[sid]
    text = {}
    for l in ("ja", "en"):
        parts = [b["name"][l], pre[l], b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": b["name"], "kind": b["kind"], "blurb": b["blurb"]}
    if b.get("caution"):
        out["caution"] = b["caution"]
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b.get("links", [JR]),
               notices=b.get("notices", []),
               info={"rows": b["rows"], "cash": False, "tip": b["tip"], "checked": CHECKED},
               photos=PHOTOS[sid])
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


N = {k: i for i, k in enumerate(ORDER, 1)}
ns = lambda *ks: [N[k] for k in ks]
h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
picks = ns("jo", "josaien", "suizenji", "machi", "ramen")
auto = {str(N["hakata"]): {"always": True}, str(N["eki"]): {"always": True}, str(N["kaeri"]): {"always": True}}
hints = [
    h("jo", {"any": ns("jo"), "none": ns("suizenji")},
      "水前寺成趣園に行かない日は、熊本城をゆっくり。土日祝なら北口から出て加藤神社へ。午後は城彩苑から歩いて上通・下通へ（10分ほど）。",
      "Skipping Suizenji Garden? Take your time at the castle; on weekends and holidays leave by the North Gate for Kato Shrine. In the afternoon walk from Johsaien to the arcades (about 10 minutes)."),
    h("suizenji", {"any": ns("suizenji"), "none": ns("jo")},
      "熊本城に行かない日は、熊本駅前から水前寺公園まで市電で直接（40分ほど）。8:30から開いているので、午前中にゆっくり回れます。",
      "Not going to the castle? Ride the tram straight from Kumamoto-ekimae to Suizenji-koen (about 40 minutes). The garden opens at 8:30, so you can take the morning there."),
    h("kaeri", {"any": ns("suizenji"), "none": ns("ramen")},
      "晩ごはんを熊本で食べない日は、水前寺公園から熊本駅前まで市電で35分ほど。17時台の新幹線で博多へ戻れます。",
      "Not eating dinner in Kumamoto? The tram from Suizenji-koen to the station takes about 35 minutes, and you can be on a Shinkansen back to Hakata in the 17:00 hour."),
]
data = {
    "id": "kumamoto",
    "_note": "熊本（福岡から日帰り。kumamoto/ のページ専用。形は eizan-line.json と同じ）。博多9:06→熊本9:44→市電→熊本城→城彩苑→市電→水前寺成趣園→市電→上通・下通・市役所14階→桂花ラーメン→熊本19:56か20:35→博多。"
             "写真はオーナーの写真（2025年3月）と、上通・下通と城彩苑の一部が Wikimedia Commons（scripts/kumamoto_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
             "このファイルは scripts/build_kumamoto_data.py で作る（直接直さない）。",
    "sections": [{"first": 1, "last": 2, "area": T("博多→熊本", "Hakata → Kumamoto"), "title": T("9:06の新幹線と市電で", "The 9:06 Shinkansen and the tram")},
                 {"first": N["jo"], "last": N["josaien"], "area": T("熊本城", "Kumamoto Castle"), "title": T("天守閣と、城下でお昼", "The keep, then lunch below it")},
                 {"first": N["suizenji"], "last": N["suizenji"], "area": T("水前寺", "Suizenji"), "title": T("市電で庭園へ", "By tram to the garden")},
                 {"first": N["machi"], "last": N["kaeri"], "area": T("街なか", "Downtown"), "title": T("商店街、夕方の城、熊本ラーメン", "Arcades, the castle at dusk, Kumamoto ramen")}],
    "focus": {"first": 2, "last": N["kaeri"]},
    "plan": {"_note": "博多駅・熊本駅・帰りはいつも入る。最初は全部選んである。",
             "defaultMode": "pick", "picks": picks, "defaultPicks": picks, "auto": auto, "hints": hints},
    "photoBase": "../images/kumamoto/", "sources": SOURCES,
    "spots": [spot(i, k) for i, k in enumerate(ORDER, 1)],
}
with open(f"{R}/data/routes/kumamoto.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote kumamoto.json", [(s["no"], s["id"], len(s["photos"])) for s in data["spots"]])
