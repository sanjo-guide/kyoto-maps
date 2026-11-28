#!/usr/bin/env python3
"""門司港と下関（福岡から日帰り）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_mojiko_data.py   （そのあと python3 scripts/sync_mojiko.py）
- data/routes/mojiko.json          … late ＝金・土・日・祝。博多9:15の新幹線→門司港→船で唐戸→唐戸市場の「活きいき馬関街」→赤間神宮→船で門司港→
                                       門司港レトロ→九州鉄道記念館→潮風号→和布刈神社の夕方→焼きカレー→展望室の夜景→門司港19:48
- data/routes/mojiko-weekday.json  … early＝月〜木。馬関街と潮風号がないので、門司港レトロ→焼きカレーのお昼→船で唐戸→唐戸市場→赤間神宮→
                                       関門トンネル人道で海の下を歩いて九州へ→和布刈神社→展望室の夕暮れ→晩ごはん→門司港19:48
  （late / early はコース切り替えの仕組みの名前を借りているだけ。どちらで開くかは曜日で決める＝scripts/sync_mojiko.py）
- 起点は福岡のホテル（博多駅〜天神のあたり）。九州のマップの決まり（2026-11-29）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 電車の時刻は乗換案内の2026年12月3日（木）・5日（土）・6日（日）のダイヤ。JR九州・JR西日本のダイヤ改正（2027年3月ごろ）のあとは確かめ直す
- 門司港レトロの施設の時間・料金は「門司港レトロガイドマップ」（門司港レトロ総合インフォメーション、2026年6月現在）
- 写真：オーナーの写真は images/mojiko/<スポットのid>-<番号>.jpg（写真アプリから。2024-12-22）。
  赤間神宮・門司港レトロの建物・九州鉄道記念館・焼きカレーは Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/mojiko_web_photos.json）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/mojiko"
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


def q(f, t, day, hm, kind="d", noexp=False):
    """確かめた乗換案内（Yahoo!路線情報）の検索結果のURL。day は '2026-12-03' の形。noexp=True は新幹線・特急を使わない検索"""
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": {"d": 1, "l": 2, "a": 4}[kind],
         "ticket": "ic", "expkind": 1, "shin": 0 if noexp else 1, "ex": 0 if noexp else 1, "hb": 1, "al": 1, "lb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/mojiko_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    eki=own("eki", 3),
    ferry=own("ferry", 3),
    karato=own("karato", 6),
    akama=W("akama"),
    retro=W("retro")[:2] + own("retro", 2) + W("retro")[2:],
    kyutetsu=W("kyutetsu"),
    shiokaze=own("shiokaze", 2),
    mekari=own("mekari", 5),
    jindo=own("jindo", 3),
    curry=W("curry"),
    tenbo=own("tenbo", 2),
    kaeri=own("kaeri", 4),
)

D1, D2, D3 = "2026-12-03", "2026-12-05", "2026-12-06"     # 乗換案内で確かめた日：木曜・土曜・日曜
U = dict(
    karato="https://www.karatoichiba.com/", karato_faq="https://www.karatoichiba.com/faq/", karato_cal="https://www.karatoichiba.com/calendars/",
    bakangai="https://www.karatoichiba.com/bakangai/",
    kisen="https://www.kanmon-kisen.co.jp/route/kanmon.html", kisen_faq="https://www.kanmon-kisen.co.jp/faq/",
    kisen_en="https://www.kanmon-kisen.co.jp/en/",
    akama="https://yamaguchi-tourism.jp/spot/detail_10467.html", nisshin="https://yamaguchi-tourism.jp/spot/detail_10485.html",
    kaikyokan="https://www.kaikyokan.com/",
    mojiko="https://www.mojiko.info/", mojiko_map="https://www.mojiko.info/images/spot/guidemap.pdf",
    mojiko_en="https://www.mojiko.info/images/spot/en.pdf",
    retroline="https://www.retro-line.net/jikoku/", retroline_fare="https://www.retro-line.net/goriyou/",
    mekari="https://www.city.kitakyushu.lg.jp/moji/file_0075.html",
    sugoca="https://www.jrkyushu.co.jp/sugoca/area/pdf/area_202606.pdf",
    jr_info="https://www.jrkyushu.co.jp/trains/info/",
    nishitetsu="https://www.nishitetsu.jp/bus/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s4112.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s4106.html",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("博多→門司港 新幹線 平日", q("博多", "門司港", D1, "09:10"), "博多9:15 のぞみ16号（自由席）→小倉9:30、9:45発→門司港9:59。乗車券1,440円＋特別料金990円＝2,430円。9:00 のぞみ128号→門司港9:40もある（平日・土曜）"),
    ("博多→門司港 新幹線 土曜・日曜", q("博多", "門司港", D3, "09:10"), "日曜も9:15→9:59（のぞみ128号は日曜の結果に出ない）"),
    ("博多→門司港 在来線のみ", q("博多", "門司港", D1, "09:00", noexp=True), "博多9:02 普通 門司港行き→10:56（1,730円）、9:28 区間快速→11:13"),
    ("門司港→博多 夕方", q("門司港", "博多", D1, "19:40"), "門司港19:48 快速→小倉→のぞみ45号→博多20:30（2,430円）。土曜・日曜も同じ。20:19→20:59、21:20→21:59"),
    ("門司港→博多 在来線のみ", q("門司港", "博多", D1, "19:40", noexp=True), "門司港19:48 快速 荒木行き→博多21:12（乗り換えなし、1,730円）。土曜も同じ"),
    ("門司港→博多 最終", q("門司港", "博多", D1, "23:59", "l"), "新幹線経由 門司港23:04→博多23:51。在来線のみは22:24→0:15（平日・土曜）"),
    ("関門トンネル人道口→門司港駅前（西鉄バス）平日", q("関門トンネル人道口〔西鉄バス〕", "門司港駅前〔西鉄バス〕", D1, "15:00"), "15:58→16:11、16:58→17:11、17:58→18:11、19:03→19:15。280円。和布刈神社前にも止まる"),
    ("関門トンネル人道口→門司港駅前（西鉄バス）土曜・日曜", q("関門トンネル人道口〔西鉄バス〕", "門司港駅前〔西鉄バス〕", D2, "15:00"), "16:02→16:16、17:02→17:16、18:14→18:27（日曜も同じ。この日の最終）"),
    ("和布刈神社→門司港 徒歩", q("和布刈神社", "門司港", D1, "13:00"), "徒歩28分、2.2km"),
    ("唐戸→御裳川（サンデン交通）", q("唐戸", "御裳川", D1, "13:00"), "唐戸から御裳川まで4〜5分、230円。いくつもの系統が通り、本数が多い（赤間神宮前にも止まる）"),
    ("関門連絡船（関門汽船）", U["kisen"], "下関（唐戸）⇔門司港 5分。唐戸発は7〜18時台の毎時00・20・40分、門司港発は毎時10・30・50分（6時台・19〜21時台は本数が減る）。大人片道400円・小人200円"),
    ("関門汽船 よくあるご質問", U["kisen_faq"], "乗船の際は、あらかじめ券売所の券売機で乗船券を買う"),
    ("唐戸市場 よくあるご質問", U["karato_faq"], "卸売市場は月〜土 午前4時〜。活きいき馬関街（海鮮屋台など）は金・土・日・祝のみ。金・土 8:00〜15:00、日・祝 7:00〜15:00"),
    ("唐戸市場 営業カレンダー（トップページ）", U["karato"], "休場日：2026年12月2・9・16・23日（いずれも水曜）。馬関街は月〜木の開催なし。なくなり次第終了"),
    ("活きいき馬関街", U["bakangai"], "毎週金・土・日曜・祝日。2階休憩スペースあり。下関駅⇔唐戸のバス 大人220円"),
    ("赤間神宮（山口県観光サイト）", U["akama"], "安徳天皇をまつる。竜宮城をイメージした水天門。耳なし芳一の芳一堂。宝物殿 9:00〜16:30・100円、無休。JR下関駅からバス9分「赤間神宮前」"),
    ("日清講和記念館（山口県観光サイト）", U["nisshin"], "無料、9:00〜17:00、無休"),
    ("海響館（公式）", U["kaikyokan"], "営業時間 9:30〜17:30"),
    ("門司港レトロガイドマップ（2026年6月現在）", U["mojiko_map"], "門司港駅：1914年開業、木造駅舎として初の国の重要文化財、2019年に復原。旧門司三井倶楽部 9:00〜17:00・無休・2階 大人150円。旧大阪商船 9:00〜17:00・わたせせいぞうギャラリー 大人150円。旧門司税関 9:00〜17:00・無休・無料。九州鉄道記念館 9:00〜17:00（最終入館16:30）・不定休（年10回程）・大人500円 小中250円。門司港レトロ展望室 10:00〜22:00・年4回不定休・大人600円 小中300円。ブルーウィングもじ 1日6回（10・11・13・14・15・16時00〜20分）開閉。関門トンネル人道 6:00〜22:00・歩行者無料、約780m。伽哩本舗 門司港レトロ店（港町9-2 阿波屋ビル2階）11:00〜20:00（OS19:30）、夏季21:00（OS20:30）。海人（港町3-3）11:30〜15:00・17:00〜21:00、水曜定休"),
    ("潮風号 運行日・時刻表（2026年度）", U["retroline"], "土・日・祝日運行（1/1〜3は運休）。九州鉄道記念館駅発 10:00〜16:40の40分ごと、関門海峡めかり駅発 10:20〜17:00の40分ごと、所要10分"),
    ("潮風号 運賃", U["retroline_fare"], "大人片道500円・小児250円"),
    ("和布刈神社（北九州市）", U["mekari"], "旧暦元日の未明に和布刈神事"),
    ("SUGOCA 利用エリア（2026年6月）", U["sugoca"], "門司港・小倉・下関はエリア内（新幹線は別）"),
    ("日の入り（福岡）12月", U["sun_dec"], "12/1 17:10、12/15 17:12"),
    ("日の入り（福岡）6月", U["sun_jun"], "6/1 19:23、6/15 19:30"),
]]

JR = link("timetable", "JR九州 運行情報", "JR Kyushu service status", U["jr_info"])
MAP = link("info", "門司港レトロガイドマップ（PDF）", "Mojiko Retro guide map (PDF, Japanese)", U["mojiko_map"], U["mojiko_en"])

N_KARATO_WED = notice(
    "水曜は唐戸市場の休場日があります", "Karato Market closes on some Wednesdays",
    "2026年12月は2・9・16・23日（どれも水曜）が休場日です。年末年始の営業は、市場の公式サイトのカレンダーで確かめてください。",
    "In December 2026 it closes on the 2nd, 9th, 16th and 23rd (all Wednesdays). Check the market’s calendar for New Year opening.",
    U["karato"], start="2026-11-29", to="2026-12-31")
N_SHIOKAZE_NY = notice(
    "潮風号は1月1〜3日運休", "No Shiokaze trolley 1–3 January",
    "この3日間は九州鉄道記念館から和布刈まで、海沿いを歩くか（30分ほど）、西鉄バスで。",
    "On those days walk along the shore from the railway museum to Mekari (about 30 minutes) or take a Nishitetsu bus.",
    U["retroline"], start="2026-12-20", to="2027-01-03")

S = dict(
    eki=dict(
        name=T("門司港駅（博多から新幹線と在来線で）", "Mojiko Station (from Hakata)"), kind=T("駅（国の重要文化財）", "Station (Important Cultural Property)"),
        blurb=T("1914年に開業した木造の駅舎。2019年に、開業したころの姿に戻されました。",
                "The wooden station building opened in 1914 and was restored to its original look in 2019."),
        lat=33.945112, lng=130.961481,
        body=T("大正時代に建てられた木造の門司港駅をはじめ、明治・大正の洋館が残るレトロな港町です。駅舎の中も昔の雰囲気のまま残されています。\n\n"
               "・博多から門司港へは、新幹線で小倉へ行き、在来線に乗り換えるのが早道です。博多9:15発ののぞみ16号（自由席）で小倉9:30、9:45発の門司港行きで門司港9:59着（平日・土日とも）。運賃は乗車券1,440円＋自由席の特急料金990円で2,430円。駅の券売機で「門司港まで」の乗車券と「小倉まで」の自由席特急券を買います。\n"
               "・在来線だけなら、博多から乗り換えなしの普通・快速で1時間半〜2時間、1,730円（交通系ICカード可。SUGOCAのエリアは門司港まで）。\n"
               "・駅の中は、木の窓口や大きな時計が残る大正時代の造り。写真は2024年12月。",
               "A retro port town with Western-style buildings from the Meiji and Taisho eras, starting with the wooden Mojiko Station built in the Taisho era. Inside, the station keeps its old-time atmosphere.\n\n"
               "• The quickest way from Hakata is the shinkansen to Kokura and a local train on. The 9:15 Nozomi 16 (unreserved seats) reaches Kokura at 9:30; the 9:45 for Mojiko arrives 9:59 (weekdays and weekends). Fare ¥1,440 plus a ¥990 unreserved express ticket: ¥2,430. At the machine, buy a ticket to Mojiko and an unreserved express ticket to Kokura.\n"
               "• Local trains only: 1.5–2 hours with no change, ¥1,730 (IC cards OK; the SUGOCA area runs to Mojiko).\n"
               "• Inside the station: Taisho-era wooden ticket windows and fittings. Photos from December 2024."),
        gmaps=[gm("JR門司港駅", "JR Mojiko Station", 33.945112, 130.961481, "JR門司港駅")],
        links=[JR, MAP],
        rows=[row("train", "博多9:15（のぞみ16号）→小倉9:30／9:45→門司港9:59", "Hakata 9:15 (Nozomi 16) → Kokura 9:30 / 9:45 → Mojiko 9:59"),
              row("fee", "新幹線経由2,430円（自由席）。在来線のみ1,730円", "Via shinkansen ¥2,430 (unreserved). Local trains only ¥1,730")],
        tip=T("時刻と運賃は乗換案内で2026年12月3日（木）・5日（土）・6日（日）のダイヤを確かめました。駅舎の説明は門司港レトロガイドマップ（2026年6月現在）。",
              "Times and fares from a route planner for 3, 5 and 6 December 2026; station history from the Mojiko Retro guide map (June 2026).")),

    ferry=dict(
        name=T("関門連絡船（門司港→唐戸）", "Kanmon ferry (Mojiko → Karato)"), kind=T("船（5分）", "Ferry (5 min)"),
        blurb=T("九州の門司港と本州の下関・唐戸（からと）を5分で結ぶ船。東に関門橋、西に巌流島。",
                "A 5-minute boat between Mojiko in Kyushu and Karato in Shimonoseki, Honshu: Kanmon Bridge to the east, Ganryujima to the west."),
        lat=33.946019, lng=130.960764,
        body=T("・門司港側の乗り場はマリンゲートもじ（門司港駅から歩いて3分）。門司港発は7〜18時台の毎時10・30・50分、唐戸発は毎時00・20・40分（19時以降は本数が減ります）。\n"
               "・大人片道400円、子ども200円。乗る前に券売機で乗船券を買います（交通系ICカードが使えるかは要確認）。\n"
               "・天気などで時刻が変わることがあります。唐戸側の桟橋から唐戸市場までは歩いて5分ほど。\n"
               "・写真は2024年12月。",
               "• On the Mojiko side, boats leave from Marine Gate Moji (3 minutes’ walk from the station) at 10, 30 and 50 past the hour from 7:00 to 18:00; from Karato at :00, :20 and :40 (fewer after 19:00).\n"
               "• ¥400 one way, children ¥200. Buy a ticket from the machine before boarding (IC cards: please check).\n"
               "• Times can change with the weather. From the Karato pier it is about 5 minutes’ walk to the market.\n"
               "• Photos from December 2024."),
        gmaps=[gm("マリンゲートもじ（関門連絡船）", "Marine Gate Moji (Kanmon ferry)", 33.946019, 130.960764, "マリンゲートもじ"),
               gm("唐戸桟橋", "Karato pier", 33.955822, 130.94232, "関門汽船 唐戸")],
        links=[link("timetable", "関門汽船 関門連絡船（時刻・運賃）", "Kanmon Kisen ferry (times and fares)", U["kisen"], U["kisen_en"])],
        rows=[row("hours", "門司港発 毎時10・30・50分、唐戸発 毎時00・20・40分（7〜18時台）", "From Mojiko :10, :30, :50; from Karato :00, :20, :40 (7:00–18:59)"),
              row("fee", "大人400円、子ども200円", "¥400; children ¥200")],
        tip=T("時刻・運賃は関門汽船の公式サイトで確かめました。", "Times and fares from Kanmon Kisen’s website.")),

    karato=dict(
        name=T("唐戸市場（からといちば）", "Karato Market"), kind=T("魚市場（金・土・日・祝は海鮮屋台）", "Fish market (seafood stalls Fri–Sun & holidays)"),
        caution=T("寿司の屋台「馬関街」は金・土・日・祝だけ。水曜に休場日あり", "Sushi stalls Fri–Sun and holidays only. Closed some Wednesdays"),
        blurb=T("関門海峡をはさんだ下関側、門司港から船で数分の魚市場です。ふく（ふぐ）の刺身など、新鮮な海の幸をその場で買って、海を見ながら食べられます。",
                "Shimonoseki’s fish market, just across the strait from Mojiko by ferry. Buy fresh seafood such as fugu (pufferfish) sashimi and eat it right there by the sea."),
        lat=33.956624, lng=130.945817,
        body=T("・金・土・日・祝日は「活きいき馬関街（ばかんがい）」として、お寿司や海鮮の屋台が市場の中にずらりと並びます。金・土 8:00〜15:00、日・祝 7:00〜15:00。なくなり次第終わります（唐戸市場の公式サイト）。月〜木はありません。\n"
               "・買ったものは、2階の休憩スペースや、海沿いのデッキで食べられます。\n"
               "・月〜木は寿司の屋台はなく、鮮魚店や加工品の店が中心です。店ごとに時間が違い、昼すぎに閉まる店も多いので、平日は早めの時間に。\n"
               "・休場日は主に水曜（2026年12月は2・9・16・23日）。公式サイトのカレンダーで確かめてください。\n"
               "・隣は水族館の海響館（9:30〜17:30）。ふくの仲間の展示で知られています。\n"
               "・写真は2024年12月（日曜）。",
               "• On Fridays, weekends and holidays the Bakangai food event fills the market floor with sushi and seafood stalls: Fri & Sat 8:00–15:00, Sun & holidays 7:00–15:00, ending early when food sells out (market website). None Monday to Thursday.\n"
               "• Eat what you buy in the 2nd-floor rest area or on the seaside deck.\n"
               "• Monday to Thursday there are no sushi stalls, just fishmongers and food shops. Each keeps its own hours and many close in the early afternoon, so go early on weekdays.\n"
               "• Closing days are mostly Wednesdays (2, 9, 16 and 23 December 2026). Check the calendar on the market’s website.\n"
               "• Next door is the Kaikyokan aquarium (9:30–17:30), known for its pufferfish.\n"
               "• Photos from December 2024 (a Sunday)."),
        gmaps=[gm("唐戸市場", "Karato Market", 33.956624, 130.945817, "唐戸市場"),
               gm("海響館", "Kaikyokan aquarium", 33.954431, 130.942432, "しものせき水族館 海響館")],
        links=[link("official", "唐戸市場（営業カレンダー）", "Karato Market (calendar, Japanese)", U["karato"]),
               link("info", "活きいき馬関街", "Bakangai food event (Japanese)", U["bakangai"]),
               link("official", "海響館", "Kaikyokan aquarium", U["kaikyokan"])],
        rows=[row("hours", "馬関街：金・土 8:00〜15:00、日・祝 7:00〜15:00（なくなり次第終了）", "Bakangai: Fri–Sat 8:00–15:00, Sun & holidays 7:00–15:00 (until sold out)"),
              row("closed", "休場日あり（主に水曜）", "Some closing days (mostly Wednesdays)")],
        tip=T("時間と休場日は唐戸市場の公式サイト（よくあるご質問・営業カレンダー）、海響館の時間は公式サイトで確かめました。",
              "Hours and closing days from the market’s website (FAQ and calendar); the aquarium’s hours from its website.")),

    akama=dict(
        name=T("赤間神宮（あかまじんぐう）", "Akama Shrine"), kind=T("神社", "Shrine"),
        blurb=T("壇ノ浦の戦いで、8歳で海に沈んだ安徳天皇をまつる神社。竜宮城をイメージした白と朱の水天門。",
                "The shrine of Emperor Antoku, who drowned at eight in the Battle of Dan-no-ura. Its white-and-vermilion gate is modelled on the Dragon Palace under the sea."),
        lat=33.959702, lng=130.948692,
        body=T("・水天門をくぐると、安徳天皇の御陵や宝物殿があります。前身のお寺・阿弥陀寺は、小泉八雲の怪談「耳なし芳一」の舞台で、境内の芳一堂には琵琶を弾く芳一の像があります（山口県の観光サイト）。\n"
               "・宝物殿は9:00〜16:30、100円。境内に入る時間は要確認。\n"
               "・隣の日清講和記念館（1895年の講和会議の資料、無料、9:00〜17:00）にも寄れます。\n"
               "・唐戸市場から歩いて7分ほど。写真は Wikimedia Commons。",
               "• Through the Suiten-mon gate are the emperor’s tomb and a treasure hall. The temple that stood here before, Amida-ji, is the setting of Lafcadio Hearn’s ghost story “Hoichi the Earless”, and a small hall holds a statue of Hoichi playing his biwa (Yamaguchi tourism site).\n"
               "• Treasure hall 9:00–16:30, ¥100. Opening hours of the grounds: please check.\n"
               "• Next door, the Sino-Japanese Peace Memorial Hall (1895 peace talks; free, 9:00–17:00).\n"
               "• About 7 minutes’ walk from Karato Market. Photos from Wikimedia Commons."),
        gmaps=[gm("赤間神宮", "Akama Shrine", 33.959702, 130.948692, "赤間神宮"),
               gm("日清講和記念館", "Sino-Japanese Peace Memorial Hall", 33.95904, 130.948352, "日清講和記念館")],
        links=[link("info", "赤間神宮（山口県の観光サイト）", "Akama Shrine (Yamaguchi tourism)", U["akama"]),
               link("info", "日清講和記念館（山口県の観光サイト）", "Peace Memorial Hall (Yamaguchi tourism)", U["nisshin"])],
        rows=[row("hours", "宝物殿 9:00〜16:30（境内は要確認）", "Treasure hall 9:00–16:30 (grounds: please check)"),
              row("fee", "宝物殿 100円", "Treasure hall ¥100")],
        tip=T("宝物殿の時間・料金と日清講和記念館は、山口県の観光サイト「おいでませ山口へ」で確かめました。",
              "Treasure hall and memorial hall details from Yamaguchi Prefecture’s tourism site.")),

    retro=dict(
        name=T("門司港レトロの町並み", "Mojiko Retro streets"), kind=T("明治・大正の建物（多くは無料）", "Meiji and Taisho buildings (mostly free)"),
        blurb=T("赤レンガの旧門司税関、アインシュタインが泊まった旧門司三井倶楽部、八角形の塔の旧大阪商船。港を囲んで歩けます。",
                "The red-brick old customs house, the Mitsui Club where Einstein stayed, and the octagonal-towered Osaka Shosen building, all around the harbour."),
        lat=33.947729, lng=130.963586,
        body=T("・旧門司税関（1912年、無料、9:00〜17:00、無休）：赤レンガの庁舎。1階に税関のコーナー。\n"
               "・ブルーウィングもじ：日本最大級の歩行者専用のはね橋。1日6回（10・11・13・14・15・16時ちょうどから20分）上がります。\n"
               "・旧門司三井倶楽部（1921年、国の重要文化財、9:00〜17:00）：2階のアインシュタインの部屋と林芙美子の資料室は大人150円。\n"
               "・旧大阪商船（1917年）：オレンジ色の外壁と八角形の塔。わたせせいぞうギャラリーは大人150円。\n"
               "・夕方からは建物がライトアップされます。以上、門司港レトロガイドマップ（2026年6月現在）。\n"
               "・3・4枚目（旧日本郵船の建物と、夕方の港）は2024年12月。ほかは Wikimedia Commons。",
               "• Former Moji Customs (1912; free, 9:00–17:00, open daily): a red-brick building with a customs corner on the ground floor.\n"
               "• Blue Wing Moji: a large pedestrian drawbridge that rises six times a day, for 20 minutes from 10:00, 11:00, 13:00, 14:00, 15:00 and 16:00.\n"
               "• Former Moji Mitsui Club (1921, Important Cultural Property, 9:00–17:00): the Einstein room and the Hayashi Fumiko room upstairs are ¥150.\n"
               "• Former Osaka Shosen (1917): orange walls and an octagonal tower; the Seizo Watase gallery is ¥150.\n"
               "• The buildings are lit up from dusk. All from the Mojiko Retro guide map (June 2026).\n"
               "• Photos 3–4 (the old NYK building and the harbour at dusk) are from December 2024; the rest from Wikimedia Commons."),
        gmaps=[gm("旧門司税関", "Former Moji Customs", 33.947729, 130.963586, "旧門司税関"),
               gm("旧門司三井倶楽部", "Former Moji Mitsui Club", 33.945723, 130.962575, "旧門司三井倶楽部"),
               gm("ブルーウィングもじ", "Blue Wing Moji", 33.947815, 130.962742, "ブルーウィングもじ")],
        links=[link("official", "門司港レトロ総合インフォメーション", "Mojiko Retro information", U["mojiko"]), MAP],
        rows=[row("hours", "旧門司税関・旧門司三井倶楽部・旧大阪商船 9:00〜17:00", "Customs house, Mitsui Club, Osaka Shosen 9:00–17:00"),
              row("fee", "旧門司税関は無料。三井倶楽部2階・大阪商船のギャラリー 各150円", "Customs house free; Mitsui Club upstairs and Osaka Shosen gallery ¥150 each")],
        tip=T("時間・料金・はね橋の時刻は門司港レトロガイドマップ（門司港レトロ総合インフォメーション、2026年6月現在）で確かめました。",
              "Hours, fees and drawbridge times from the Mojiko Retro guide map (June 2026).")),

    kyutetsu=dict(
        name=T("九州鉄道記念館", "Kyushu Railway History Museum"), kind=T("鉄道の博物館", "Railway museum"),
        caution=T("最終入館16:30。不定休（年10回ほど）", "Last entry 16:30. Irregular closing days (about 10 a year)"),
        blurb=T("1891年の九州鉄道の本社の赤レンガの建物に、本物の車両がずらり。運転のシミュレーターやミニ鉄道も。",
                "Real trains lined up beside the 1891 red-brick head office of the Kyushu Railway, with a driving simulator and a mini railway."),
        lat=33.943266, lng=130.961775,
        body=T("・9:00〜17:00（最終入館16:30）、大人500円・小中学生250円。休みは不定休（年10回ほどメンテナンスで休み。ホームページか電話で確認）。以上、門司港レトロガイドマップ（2026年6月現在）。\n"
               "・門司港駅から歩いて6分。潮風号の始発の九州鉄道記念館駅はすぐ隣です。\n"
               "・写真は Wikimedia Commons。",
               "• 9:00–17:00 (last entry 16:30), ¥500, children ¥250. Closed on irregular days (about 10 a year for maintenance; check the website or phone). From the Mojiko Retro guide map (June 2026).\n"
               "• Six minutes’ walk from Mojiko Station. The Shiokaze trolley starts from the stop right next door.\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("九州鉄道記念館", "Kyushu Railway History Museum", 33.943266, 130.961775, "九州鉄道記念館")],
        links=[MAP],
        rows=[row("hours", "9:00〜17:00（最終入館16:30）", "9:00–17:00 (last entry 16:30)"),
              row("fee", "大人500円、小中学生250円", "¥500; children ¥250"),
              row("closed", "不定休（年10回ほど）", "Irregular (about 10 days a year)")],
        tip=T("門司港レトロガイドマップ（2026年6月現在）で確かめました。", "From the Mojiko Retro guide map (June 2026).")),

    shiokaze=dict(
        name=T("トロッコ列車「潮風号」", "Shiokaze trolley train"), kind=T("観光列車（土・日・祝だけ、10分）", "Trolley train (weekends & holidays, 10 min)"),
        caution=T("土・日・祝だけ運行（1月1〜3日は運休）", "Weekends and holidays only (not 1–3 Jan)"),
        blurb=T("門司港から、窓の大きなトロッコ列車「潮風号」に乗って関門橋のふもとへ。",
                "From Mojiko, ride the Shiokaze trolley train with its big open windows to the foot of Kanmon Bridge."),
        lat=33.944534, lng=130.962587,
        body=T("・九州鉄道記念館駅から関門海峡めかり駅まで10分。九州鉄道記念館駅発は10:00〜16:40の40分ごと、めかり駅発は10:20〜17:00の40分ごと。大人片道500円、子ども250円（公式サイト、2026年度）。\n"
               "・平日は走っていません。平日は海沿いを歩くか（和布刈神社まで30分ほど）、西鉄バスで。\n"
               "・関門海峡めかり駅の前には、古い客車を使ったパン屋さんのカフェと電気機関車があります。\n"
               "・写真は2024年12月。",
               "• Ten minutes from Kyushu Railway History Museum station to Kanmon-Kaikyo-Mekari. From the museum every 40 minutes, 10:00–16:40; from Mekari every 40 minutes, 10:20–17:00. ¥500 one way, children ¥250 (official site, 2026–27 season).\n"
               "• No trains on weekdays: walk along the shore (about 30 minutes to Mekari Shrine) or take a Nishitetsu bus.\n"
               "• At Mekari station there is a bakery café in an old railway carriage, and an old electric locomotive.\n"
               "• Photos from December 2024."),
        gmaps=[gm("九州鉄道記念館駅（潮風号）", "Kyushu Railway History Museum station (Shiokaze)", 33.944534, 130.962587, "九州鉄道記念館駅 潮風号"),
               gm("関門海峡めかり駅", "Kanmon-Kaikyo-Mekari station", 33.960699, 130.967911, "関門海峡めかり駅")],
        links=[link("timetable", "潮風号 運行日・時刻表", "Shiokaze timetable (Japanese)", U["retroline"]),
               link("info", "潮風号 運賃・ご利用案内", "Shiokaze fares (Japanese)", U["retroline_fare"])],
        rows=[row("hours", "九州鉄道記念館駅発 10:00〜16:40、めかり駅発 10:20〜17:00（40分ごと）", "From the museum 10:00–16:40, from Mekari 10:20–17:00 (every 40 min)"),
              row("fee", "大人片道500円、子ども250円", "¥500 one way; children ¥250"),
              row("closed", "月〜金（祝日は運行）、1月1〜3日", "Mon–Fri (runs on holidays); 1–3 Jan")],
        tip=T("運行日・時刻・運賃は潮風号の公式サイト（2026年度の運行カレンダーと時刻表）で確かめました。",
              "Days, times and fares from the Shiokaze website (2026–27 calendar and timetable).")),

    mekari=dict(
        name=T("関門海峡と和布刈（めかり）神社", "The Kanmon Strait and Mekari Shrine"), kind=T("神社・海峡の眺め", "Shrine and strait view"),
        blurb=T("関門橋の真下、海に面した古い神社。12月に行ったときは、海の中に立つ鳥居と関門橋のあいだに夕日が沈みました。",
                "An old shrine right under Kanmon Bridge, facing the strait. When I went in December, the sun set between the torii by the sea and the bridge."),
        lat=33.960659, lng=130.962289,
        body=T("・海峡がいちばん狭い早鞆（はやとも）の瀬戸に面していて、目の前を大きな船が行き来します。旧暦の元日の未明には、神職が海に入ってワカメを刈る和布刈神事があります（北九州市）。\n"
               "・福岡の日の入りは12月なら17時10分ごろ、6月なら19時半ごろ（国立天文台）。\n"
               "・門司港へは、海沿いを歩いて30分ほど（約2.2km）か、西鉄バス（関門トンネル人道口・和布刈神社前から門司港駅前まで13分、280円）。バスは平日16:58・17:58・19:03、土日17:02・18:14（土日はこれが最終）。\n"
               "・写真は2024年12月（夕日は12月22日）。",
               "• It faces the Hayatomo narrows, the tightest point of the strait, where big ships pass close by. Before dawn on the lunar New Year, priests wade into the sea to cut wakame seaweed in the Mekari ritual (City of Kitakyushu).\n"
               "• Sunset in Fukuoka is about 17:10 in December and about 19:30 in June (National Astronomical Observatory).\n"
               "• Back to Mojiko: about 30 minutes on foot along the shore (2.2 km), or a Nishitetsu bus from Kanmon-Tunnel-Jindo-guchi / Mekari-jinja-mae to Mojiko-ekimae (13 minutes, ¥280): weekdays 16:58, 17:58, 19:03; weekends 17:02, 18:14 (the last).\n"
               "• Photos from December 2024 (the sunset on 22 December)."),
        gmaps=[gm("和布刈神社", "Mekari Shrine", 33.960659, 130.962289, "和布刈神社")],
        links=[link("info", "和布刈神社（北九州市）", "Mekari Shrine (City of Kitakyushu, Japanese)", U["mekari"]),
               link("timetable", "西鉄バス", "Nishitetsu bus", U["nishitetsu"])],
        rows=[row("bus", "関門トンネル人道口→門司港駅前：平日16:58・17:58・19:03、土日祝17:02・18:14", "Jindo-guchi → Mojiko: weekdays 16:58, 17:58, 19:03; weekends 17:02, 18:14")],
        tip=T("バスと歩く時間は乗換案内（2026年12月3日・5日・6日）、日の入りは国立天文台の暦で確かめました。",
              "Bus and walking times from a route planner (3, 5 and 6 Dec 2026); sunset from the National Astronomical Observatory.")),

    jindo=dict(
        name=T("関門トンネル人道（海の下を歩いて本州と九州へ）", "Kanmon Tunnel footpath (walk under the sea)"), kind=T("海底の歩行者トンネル（無料）", "Undersea footpath (free)"),
        blurb=T("海の下、約780mを歩いて下関から門司へ。まん中には山口県と福岡県の県境の線。",
                "Walk about 780 m under the sea between Shimonoseki and Moji, with the prefectural border painted halfway."),
        lat=33.965531, lng=130.955801,
        body=T("・6:00〜22:00、歩く人は無料（門司港レトロガイドマップ）。両側の入口からエレベーターで下ります。歩いて15分ほど。\n"
               "・下関側の入口は、壇ノ浦の古戦場跡のみもすそ川公園の前。唐戸から歩いて20分ほど、またはサンデン交通のバスで「御裳川（みもすそがわ）」まで4〜5分（230円、本数が多い）。\n"
               "・門司側の入口から和布刈神社までは歩いてすぐです。\n"
               "・写真は2024年12月。",
               "• 6:00–22:00, free on foot (Mojiko Retro guide map). Lifts take you down at each end; the walk takes about 15 minutes.\n"
               "• The Shimonoseki entrance faces Mimosusogawa Park, the site of the Battle of Dan-no-ura: about 20 minutes’ walk from Karato, or 4–5 minutes by Sanden bus to Mimosusogawa (¥230, frequent).\n"
               "• On the Moji side, Mekari Shrine is just a short walk from the exit.\n"
               "• Photos from December 2024."),
        gmaps=[gm("関門トンネル人道（下関側）", "Kanmon Tunnel footpath (Shimonoseki side)", 33.965531, 130.955801, "関門トンネル人道 下関"),
               gm("関門トンネル人道（門司側）", "Kanmon Tunnel footpath (Moji side)", 33.961286, 130.963047, "関門トンネル人道 門司")],
        links=[MAP],
        rows=[row("hours", "6:00〜22:00（歩く人は無料）", "6:00–22:00 (free on foot)")],
        tip=T("時間と料金は門司港レトロガイドマップ（2026年6月現在）、バスは乗換案内で確かめました。",
              "Hours and fees from the Mojiko Retro guide map (June 2026); buses from a route planner.")),

    curry=dict(
        name=T("門司港の焼きカレー（伽哩本舗 門司港レトロ店）", "Mojiko yaki-curry (Curry Honpo)"), kind=T("焼きカレーの店", "Baked-curry restaurant"),
        blurb=T("ごはんにカレーとチーズをのせてオーブンで焼く、門司港の名物。焼きカレーの専門店です。",
                "Mojiko’s local dish: curry and cheese on rice, baked in the oven. This is a yaki-curry specialist."),
        lat=33.945924, lng=130.961531,
        body=T("・伽哩本舗（かりーほんぽ）門司港レトロ店：港町9-2 阿波屋ビル2階。11:00〜20:00（ラストオーダー19:30、夏は21:00まで）。常に10種類以上の焼きカレーがあり、トッピングも足せます（門司港レトロガイドマップ、2026年6月現在）。休みの日は要確認。\n"
               "・門司港駅から歩いてすぐ。\n"
               "・写真は Wikimedia Commons（伽哩本舗の焼きカレー、2007年）。",
               "• Curry Honpo Mojiko Retro: 2nd floor, Awaya Building, Minatomachi 9-2. 11:00–20:00 (last order 19:30; until 21:00 in summer). Always more than ten kinds of yaki-curry, plus toppings (Mojiko Retro guide map, June 2026). Closing days: please check.\n"
               "• A short walk from Mojiko Station.\n"
               "• Photo from Wikimedia Commons (Curry Honpo’s yaki-curry, 2007)."),
        gmaps=[gm("伽哩本舗 門司港レトロ店", "Curry Honpo Mojiko Retro", 33.945924, 130.961531, "伽哩本舗 門司港レトロ店")],
        links=[MAP],
        rows=[row("hours", "11:00〜20:00（LO19:30）", "11:00–20:00 (last order 19:30)")],
        tip=T("時間は門司港レトロガイドマップ（2026年6月現在）で確かめました。", "Hours from the Mojiko Retro guide map (June 2026).")),

    tenbo=dict(
        name=T("門司港レトロ展望室", "Mojiko Retro Observation Room"), kind=T("展望室（31階、22時まで）", "Observation deck (31st floor, until 22:00)"),
        caution=T("年4回不定休", "Closed four irregular days a year"),
        blurb=T("黒川紀章が設計した高層マンションの31階。関門海峡と門司港の町を見下ろします。",
                "The 31st floor of a tower designed by Kurokawa Kisho, looking down over the strait and the town."),
        lat=33.948431, lng=130.964143,
        body=T("港を見下ろす「門司港レトロ展望室」からの夕景もすてき。夕方になると駅舎がライトアップされます。\n\n"
               "・10:00〜22:00、大人600円・小中学生300円、年4回の不定休（門司港レトロガイドマップ、2026年6月現在）。\n"
               "・夕暮れと夜景のどちらもおすすめ。中にはカフェがあります。\n"
               "・旧門司税関のすぐ隣。写真は2024年12月の夕方。",
               "The sunset from the Mojiko Retro Observation Room above the harbour is lovely, and the station is lit up in the evening.\n\n"
               "• 10:00–22:00, ¥600, children ¥300; closed four irregular days a year (Mojiko Retro guide map, June 2026).\n"
               "• Good at dusk and after dark. There is a café inside.\n"
               "• Right next to the old customs house. Photos from a December 2024 evening."),
        gmaps=[gm("門司港レトロ展望室", "Mojiko Retro Observation Room", 33.948431, 130.964143, "門司港レトロ展望室")],
        links=[MAP],
        rows=[row("hours", "10:00〜22:00", "10:00–22:00"),
              row("fee", "大人600円、小中学生300円", "¥600; children ¥300")],
        tip=T("門司港レトロガイドマップ（2026年6月現在）で確かめました。", "From the Mojiko Retro guide map (June 2026).")),

    kaeri=dict(
        name=T("夜の門司港駅から博多へ", "Back to Hakata from Mojiko at night"), kind=T("駅", "Station"),
        blurb=T("ライトアップされた駅舎を見てから、19:48の電車へ。小倉で新幹線に乗り換えると博多20:30着。",
                "See the station lit up, then take the 19:48. Changing to the shinkansen at Kokura gets you to Hakata at 20:30."),
        lat=33.945112, lng=130.961481,
        body=T("・門司港19:48発の快速で小倉へ、のぞみ45号に乗り換えて博多20:30着（2,430円、自由席）。乗り換えずにそのまま快速で博多21:12着（1,730円）。平日・土日とも同じ時刻です。\n"
               "・もっと遅くなら、門司港20:19発（博多20:59着）、21:20発（21:59着）。新幹線に乗り換える最終は門司港23:04発（博多23:51着）、在来線だけなら22:24発（0:15着）。\n"
               "・晩ごはんは焼きカレーのほか、仲卸の店が営むすし・ふく料理の海人（あまんちゅ。港町3-3、17:00〜21:00、水曜休み。門司港レトロガイドマップ）など。\n"
               "・写真は2024年12月。",
               "• The 19:48 rapid to Kokura, then Nozomi 45 to Hakata (20:30; ¥2,430, unreserved). Or stay on the rapid all the way to Hakata (21:12; ¥1,730). Same times on weekdays and weekends.\n"
               "• Later: 20:19 (Hakata 20:59) or 21:20 (21:59). The last connection to the shinkansen leaves Mojiko at 23:04 (Hakata 23:51); by local trains only, 22:24 (0:15).\n"
               "• For dinner besides yaki-curry, Amanchu at Minatomachi 3-3 serves sushi and pufferfish from a fish wholesaler (17:00–21:00, closed Wednesdays; Mojiko Retro guide map).\n"
               "• Photos from December 2024."),
        gmaps=[gm("JR門司港駅", "JR Mojiko Station", 33.945112, 130.961481, "JR門司港駅")],
        links=[JR, MAP],
        rows=[row("train", "門司港19:48→小倉→のぞみ45号→博多20:30。快速のままなら博多21:12", "Mojiko 19:48 → Kokura → Nozomi 45 → Hakata 20:30; on the rapid only, Hakata 21:12"),
              row("fee", "新幹線経由2,430円、在来線のみ1,730円", "Via shinkansen ¥2,430; local only ¥1,730")],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）・6日（日）のダイヤを確かめました。", "Times from a route planner for 3, 5 and 6 December 2026.")),
)

LATE = dict(
    file="mojiko.json", course="late",
    order=["eki", "ferry", "karato", "akama", "retro", "kyutetsu", "shiokaze", "mekari", "jindo", "curry", "tenbo", "kaeri"],
    default=["karato", "akama", "retro", "kyutetsu", "shiokaze", "mekari", "curry", "tenbo"],
    spots=dict(
        eki=dict(
            pre=T("金・土・日・祝のコース。朝は船で下関へ渡って市場の寿司、午後は門司港の町とトロッコ列車、夕方は関門橋の下の神社。博多9:15発ののぞみ16号で小倉へ、乗り換えて門司港9:59着。",
                  "The Friday-to-Sunday and holiday course: sushi at the market across the water in the morning, Mojiko’s streets and the trolley train in the afternoon, and the shrine under Kanmon Bridge at dusk. Take the 9:15 Nozomi 16 to Kokura and change for Mojiko (9:59)."),
            time=(DEP, "博多9:15（門司港9:59着）", "Hakata 9:15 (Mojiko 9:59)")),
        ferry=dict(
            pre=T("駅から歩いて3分のマリンゲートもじへ。10:10の船で唐戸10:15着。", "Walk 3 minutes to Marine Gate Moji for the 10:10 boat (Karato 10:15)."),
            time=(MOV, "門司港10:10 → 唐戸10:15", "Mojiko 10:10 → Karato 10:15")),
        karato=dict(
            pre=T("馬関街は金・土は8:00から、日・祝は7:00から。昼に近づくほど混み、売り切れも出るので、着いたらすぐに。",
                  "Bakangai starts at 8:00 on Fridays and Saturdays, 7:00 on Sundays and holidays. It gets busier and sells out towards midday, so go straight in."),
            time=(VIS, "10:20〜11:30", "10:20–11:30")),
        akama=dict(
            pre=T("市場から歩いて7分。お参りのあとは唐戸の桟橋へ戻ります（15分ほど）。", "Seven minutes’ walk from the market; afterwards walk back to the Karato pier (about 15 minutes)."),
            time=(VIS, "11:40〜12:20", "11:40–12:20")),
        retro=dict(
            pre=T("唐戸12:40発の船で門司港12:45着。はね橋は13:00と14:00に上がります。", "The 12:40 boat from Karato reaches Mojiko at 12:45. The drawbridge rises at 13:00 and 14:00."),
            time=(VIS, "12:50〜14:20", "12:50–14:20")),
        kyutetsu=dict(
            pre=T("門司港駅の裏手、歩いて6分。", "Six minutes’ walk, behind Mojiko Station."),
            time=(VIS, "14:30〜15:50", "14:30–15:50")),
        shiokaze=dict(
            pre=T("16:00発に乗って、関門海峡めかり駅16:10着。金曜は走っていないので、九州鉄道記念館から海沿いを歩いて30分ほど（15:40ごろに出ます）。",
                  "Take the 16:00 to Kanmon-Kaikyo-Mekari (16:10). It doesn’t run on Fridays: walk along the shore from the railway museum instead (about 30 minutes; leave around 15:40)."),
            notices=[N_SHIOKAZE_NY],
            time=(MOV, "16:00 → めかり16:10", "16:00 → Mekari 16:10")),
        mekari=dict(
            pre=T("めかり駅から歩いて5分ほど。12月は17時10分ごろが日の入り。帰りは17:02のバス（門司港駅前17:16着）か、日の入りまで見て海沿いを歩いて30分。",
                  "About 5 minutes’ walk from Mekari station. In December the sun sets around 17:10. Back by the 17:02 bus (Mojiko 17:16), or stay for sunset and walk along the shore (30 minutes)."),
            time=(VIS, "16:15〜17:10", "16:15–17:10")),
        jindo=dict(
            pre=T("入れるなら、和布刈神社のあと門司側の入口から下関側まで歩いて往復（30分ほど）。そのときは帰りのバスが18:14になります。",
                  "If you add it, walk from the Moji entrance by the shrine to Shimonoseki and back (about 30 minutes). The bus back is then the 18:14."),
            time=(VIS, "17:10〜17:45（選んだとき）", "17:10–17:45 (if chosen)")),
        curry=dict(
            pre=T("門司港に戻って晩ごはん。ラストオーダー19:30。", "Back in Mojiko for dinner; last order 19:30."),
            time=(VIS, "17:30〜18:30", "17:30–18:30")),
        tenbo=dict(
            pre=T("晩ごはんのあと、31階から夜の海峡を。", "After dinner, the strait at night from the 31st floor."),
            time=(VIS, "18:40〜19:30", "18:40–19:30")),
        kaeri=dict(
            time=(DEP, "19:48（博多20:30着）", "19:48 (Hakata 20:30)")),
    ),
)

EARLY = dict(
    file="mojiko-weekday.json", course="early",
    order=["eki", "kyutetsu", "retro", "curry", "ferry", "karato", "akama", "jindo", "mekari", "tenbo", "kaeri"],
    default=["kyutetsu", "retro", "curry", "karato", "akama", "jindo", "mekari", "tenbo"],
    spots=dict(
        eki=dict(
            pre=T("月〜木のコース（寿司の屋台とトロッコ列車がない日）。朝は門司港の町、お昼に焼きカレー、午後は船で下関へ渡り、海の下のトンネルを歩いて九州へ戻ります。博多9:15発ののぞみ16号で小倉へ、乗り換えて門司港9:59着。",
                  "The Monday-to-Thursday course, for days without the sushi stalls or the trolley: Mojiko’s streets in the morning, yaki-curry for lunch, then the ferry to Shimonoseki and back to Kyushu on foot under the sea. Take the 9:15 Nozomi 16 to Kokura and change for Mojiko (9:59)."),
            time=(DEP, "博多9:15（門司港9:59着）", "Hakata 9:15 (Mojiko 9:59)")),
        kyutetsu=dict(
            pre=T("駅の裏手、歩いて6分。9:00から開いています。", "Six minutes’ walk behind the station; open from 9:00."),
            time=(VIS, "10:05〜10:50", "10:05–10:50")),
        retro=dict(
            pre=T("はね橋は11:00に上がります。", "The drawbridge rises at 11:00."),
            time=(VIS, "10:55〜11:45", "10:55–11:45")),
        curry=dict(
            pre=T("お昼に。昼どきを少し外すと入りやすいです。", "For lunch; it’s easier just before or after the noon rush."),
            time=(VIS, "11:50〜12:40", "11:50–12:40")),
        ferry=dict(
            pre=T("マリンゲートもじから12:50の船で唐戸12:55着。", "The 12:50 boat from Marine Gate Moji reaches Karato at 12:55."),
            time=(MOV, "門司港12:50 → 唐戸12:55", "Mojiko 12:50 → Karato 12:55")),
        karato=dict(
            pre=T("平日は寿司の屋台はなく、魚屋さんを見て回る時間。水曜は休場日のことがあります。", "On weekdays there are no sushi stalls: look round the fishmongers. Some Wednesdays it is closed."),
            notices=[N_KARATO_WED],
            time=(VIS, "13:00〜13:35", "13:00–13:35")),
        akama=dict(
            pre=T("市場から歩いて7分。", "Seven minutes’ walk from the market."),
            time=(VIS, "13:45〜14:15", "13:45–14:15")),
        jindo=dict(
            pre=T("赤間神宮前からサンデン交通のバスで御裳川（みもすそがわ）へ（2〜3分）か、海沿いを歩いて15分ほど。エレベーターで下りて、海の下を九州へ。",
                  "From Akama-jingu-mae, a Sanden bus to Mimosusogawa (2–3 minutes), or about 15 minutes on foot along the shore. Take the lift down and walk under the sea to Kyushu."),
            time=(VIS, "14:30〜15:00", "14:30–15:00")),
        mekari=dict(
            pre=T("門司側の出口から歩いてすぐ。帰りは15:58のバス（門司港駅前16:11着）か、海沿いを歩いて30分。",
                  "A short walk from the Moji exit. Back by the 15:58 bus (Mojiko 16:11) or 30 minutes on foot along the shore."),
            time=(VIS, "15:05〜15:55", "15:05–15:55")),
        tenbo=dict(
            pre=T("12月なら、ちょうど夕暮れの時間（日の入りは17時10分ごろ）。", "In December you arrive in time for dusk (sunset about 17:10)."),
            time=(VIS, "16:20〜17:20", "16:20–17:20")),
        kaeri=dict(
            pre=T("晩ごはんを食べてから、19:48の電車で。", "Dinner first, then the 19:48."),
            time=(DEP, "19:48（博多20:30着）", "19:48 (Hakata 20:30)")),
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
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [JR])),
               notices=o.get("notices", []) + b.get("notices", []),
               info={"rows": o.get("rows", []) + b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED},
               photos=PHOTOS[sid])
    if b.get("verified") is False:
        out["info"]["verified"] = False
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


for C in (LATE, EARLY):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks if k in N]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in C["order"] if k not in ("eki", "ferry", "kaeri")]
    auto = {str(N["eki"]): {"always": True}, str(N["ferry"]): {"always": True}, str(N["kaeri"]): {"always": True}}
    default = ns(*C["default"])
    if C is LATE:
        sections = [
            {"first": 1, "last": N["ferry"], "area": T("博多 → 門司港 → 唐戸", "Hakata → Mojiko → Karato"), "title": T("新幹線と船で、朝の下関へ", "Shinkansen and ferry to Shimonoseki")},
            {"first": N["karato"], "last": N["akama"], "area": T("下関・唐戸", "Shimonoseki · Karato"), "title": T("市場の寿司と赤間神宮", "Market sushi and Akama Shrine")},
            {"first": N["retro"], "last": N["shiokaze"], "area": T("門司港", "Mojiko"), "title": T("レトロな港町とトロッコ列車", "Retro harbour streets and the trolley")},
            {"first": N["mekari"], "last": N["jindo"], "area": T("和布刈", "Mekari"), "title": T("関門橋の下で夕方を", "Dusk under Kanmon Bridge")},
            {"first": N["curry"], "last": N["kaeri"], "area": T("門司港の夜", "Mojiko at night"), "title": T("焼きカレーと夜景、19:48の電車で", "Yaki-curry, the night view and the 19:48")},
        ]
        hints = [
            h("karato", {"none": ns("akama")},
              "赤間神宮に行かない日は、隣の海響館（9:30〜17:30）か、唐戸の海沿いをゆっくり。12:20か12:40の船で門司港へ。",
              "Not going to Akama Shrine? Try the Kaikyokan aquarium next door (9:30–17:30) or a slow walk along the Karato waterfront, then the 12:20 or 12:40 boat."),
            h("mekari", {"none": ns("shiokaze")},
              "潮風号に乗らない日（1月1〜3日など）は、九州鉄道記念館から海沿いを歩いて30分ほど。15:40ごろに出ます。",
              "Without the trolley (e.g. 1–3 January), walk along the shore from the railway museum (about 30 minutes), leaving about 15:40."),
        ]
        note = "「金・土・日・祝」。博多9:15→門司港9:59→船10:10→唐戸市場（馬関街）→赤間神宮→船12:40→門司港レトロ→九州鉄道記念館→潮風号16:00→和布刈神社の夕方→焼きカレー→展望室→門司港19:48（博多20:30）。"
    else:
        sections = [
            {"first": 1, "last": N["curry"], "area": T("門司港", "Mojiko"), "title": T("朝の門司港レトロと、焼きカレーのお昼", "Morning in Mojiko Retro and yaki-curry lunch")},
            {"first": N["ferry"], "last": N["akama"], "area": T("下関・唐戸", "Shimonoseki · Karato"), "title": T("船で下関へ、市場と赤間神宮", "Ferry to Shimonoseki: market and shrine")},
            {"first": N["jindo"], "last": N["mekari"], "area": T("壇ノ浦 → 和布刈", "Dan-no-ura → Mekari"), "title": T("海の下を歩いて九州へ", "On foot under the sea back to Kyushu")},
            {"first": N["tenbo"], "last": N["kaeri"], "area": T("門司港の夜", "Mojiko at night"), "title": T("31階の夕暮れと晩ごはん、19:48の電車で", "Dusk from the 31st floor, dinner and the 19:48")},
        ]
        hints = [
            h("mekari", {"none": ns("jindo")},
              "人道を歩かない日は、唐戸から船で門司港へ戻り、海沿いを歩いて和布刈神社へ（30分ほど）。",
              "Skipping the footpath? Take the boat back to Mojiko and walk along the shore to Mekari Shrine (about 30 minutes)."),
        ]
        note = "「月〜木」。博多9:15→門司港9:59→九州鉄道記念館→門司港レトロ→焼きカレー→船12:50→唐戸市場→赤間神宮→関門トンネル人道→和布刈神社→展望室の夕暮れ→晩ごはん→門司港19:48（博多20:30）。"
    data = {
        "id": "mojiko", "course": C["course"],
        "_note": "門司港と下関（福岡から日帰り。mojiko/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（2024-12-22）と Wikimedia Commons（一覧は scripts/mojiko_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_mojiko_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 1, "last": N["kaeri"]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。門司港駅・関門連絡船・帰りは自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": "../images/mojiko/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
