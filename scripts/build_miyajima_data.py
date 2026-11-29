#!/usr/bin/env python3
"""宮島の1日（広島から）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_miyajima_data.py   （そのあと python3 scripts/sync_miyajima.py）
- data/routes/miyajima.json        … late ＝9時ごろに出発。広島9:08（土日祝9:15）→宮島口→JRフェリー9:55→表参道→厳島神社→大鳥居→五重塔・千畳閣→
                                     お昼（焼がきのはやし）→紅葉谷→ロープウエー→弥山→大聖院→町家通り→夕暮れとライトアップの大鳥居→18時台のフェリー→広島
- data/routes/miyajima-early.json  … early＝開門に合わせる。広島6:25→宮島口6:51→JRフェリー7:05→7:30の厳島神社（人が少ない）→大鳥居→千畳閣8:30→大聖院→
                                     ロープウエー→弥山→お昼→町家通り→14時台のフェリー→午後は広島へ（夕暮れの大鳥居は選んだときだけ）
  （どちらも「選んで回る」で開く。宮島口とフェリー・帰りのフェリーは自動で入る）
- 起点は広島駅〜八丁堀のあたりのホテル（各地の1日ルートの指示 2026-11-29）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → コースごとの時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- 電車の時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ。JR西日本のダイヤ改正（2027年3月ごろ）のあとは確かめ直す。フェリーは JR西日本宮島フェリーの公式の時刻表（通常ダイヤ）
- 写真：オーナーの写真は images/miyajima/<スポットのid>-<番号>.jpg（写真アプリと広島のページ hiroshima/img から。2023-08-21・2024-12-10・2026-02-16）。
  五重塔と千畳閣・お昼・紅葉谷・弥山・大聖院・町家通り・あなごめしは Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/miyajima_web_photos.json）。
  文章は広島のページ（hiroshima/js/data.js）をもとにしている。体験の話（行った・食べた）は書かず、おすすめとして中立に書く（2026-11-30 オーナーの決まり）
- 弥山の霊火堂は2026年5月の火事で焼失（大聖院の公式サイト）。広島のページの弥山の文章（霊火堂の火が燃え続けている）は古いので、オーナーに伝える
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/miyajima"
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


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/miyajima_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    guchi=own("guchi", 4),
    omotesando=own("omotesando", 5),
    shrine=own("shrine", 9),
    torii=own("torii", 7),
    senjo=W("senjo"),
    lunch=W("lunch"),
    momiji=W("momiji"),
    misen=W("misen"),
    daishoin=W("daishoin"),
    machiya=W("machiya"),
    yuugure=own("yuugure", 7),
    kaeri=own("kaeri", 1) + W("kaeri") + ["kaeri-2.jpg"],
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
U = dict(
    ferry="https://jr-miyajimaferry.co.jp/", ferry_tt="https://jr-miyajimaferry.co.jp/timetable", ferry_fare="https://jr-miyajimaferry.co.jp/fare",
    ferry_ic="https://jr-miyajimaferry.co.jp/ic_card", ferry_en="https://jr-miyajimaferry.co.jp/en/",
    matsudai="http://miyajima-matsudai.co.jp/",
    jrpass="https://japanrailpass.net/en/about_jrp/route/",
    shrine="https://www.itsukushimajinja.jp/jp/admission.html", shrine_en="https://www.itsukushimajinja.jp/en-sp/admission.html",
    tide="https://www.miyajima.or.jp/sio/sio01.html", tide_en="https://www.miyajima.or.jp/english/",
    faq="https://www.miyajima.or.jp/faq.html",
    ropeway="https://miyajima-ropeway.info/", ropeway_fare="https://miyajima-ropeway.info/fare", ropeway_access="https://miyajima-ropeway.info/access",
    ropeway_course="https://miyajima-ropeway.info/course",
    daisho="https://daisho-in.com/", daisho_access="https://daisho-in.com/access.html", daisho_news="https://daisho-in.com/news.html",
    daisho_climb="https://daisho-in.com/for_climbers.html",
    hayashi="https://www.yakigaki-no-hayashi.co.jp/", momijido="https://momijido.com/shop/",
    ueno="https://www.anagomeshi.com/",
    heritage="https://www.aqua-net-h.co.jp/heritage/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s3512.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s3506.html",
    jr_info="https://trafficinfo.westjr.co.jp/sanyo.html",
    peace="../hiroshima-peace/", hiroshima="../hiroshima/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("広島→宮島口 平日 朝", q("広島", "宮島口", D1, "06:00"), "6:25→6:51、6:40→7:07、6:58→7:26（JR山陽本線、乗り換えなし、IC 420円）"),
    ("広島→宮島口 土曜 朝", q("広島", "宮島口", D2, "06:00"), "平日と同じ 6:25→6:51、6:40→7:07"),
    ("広島→宮島口 平日 9時", q("広島", "宮島口", D1, "09:00"), "9:00→9:27、9:08→9:35、9:23→9:50、9:34→10:01"),
    ("広島→宮島口 土曜 9時", q("広島", "宮島口", D2, "09:00"), "9:00→9:26、9:15→9:42、9:24→9:46（快速シティライナー）"),
    ("宮島口→広島 平日・土曜 午後", q("宮島口", "広島", D1, "14:25"), "14:34→15:01、14:49→15:17（土曜14:47→15:15）、15:03→15:30"),
    ("宮島口→広島 平日 夕方", q("宮島口", "広島", D1, "17:30"), "17:33→18:02、17:49→18:19、18:03→18:32"),
    ("宮島口→広島 平日 夜", q("宮島口", "広島", D1, "18:30"), "18:32→19:01、18:47→19:15、19:03→19:33（土曜 18:31→19:01、18:46→19:14）"),
    ("宮島口→広島 最終のころ", q("宮島口", "広島", D1, "22:30"), "22:32→22:59、23:27→0:01"),
    ("JR西日本宮島フェリー 時刻表（通常ダイヤ）", U["ferry_tt"], "宮島口発 6:25、7:05、7:40、7:57、8:10〜17:55は15分ごと、18:10・18:25・18:45・19:15・19:45・20:27・21:10・22:00・22:42。宮島発 5:45、6:40、7:20、7:55、8:10〜18:40は15分ごと、19:00・19:30・20:00・20:42・21:25・22:14。約10分。宮島口発9:10〜16:10は大鳥居便"),
    ("JR西日本宮島フェリー 運賃", U["ferry_fare"], "大人片道200円・小児100円。入島時に宮島訪問税100円が別にかかる（未就学児は免除）"),
    ("JR西日本宮島フェリー ICカード", U["ferry_ic"], "全国の交通系ICカード10種類が使える。チャージは宮島口・宮島の桟橋の券売機"),
    ("Japan Rail Pass 利用範囲", U["jrpass"], "JR西日本宮島フェリーは対象（ほかの船は対象外）"),
    ("宮島松大汽船", U["matsudai"], "宮島口と宮島を結ぶ、約10分。広電宮島口駅から徒歩1分"),
    ("嚴島神社 拝観時間・料金", U["shrine"], "1/1 0:00〜18:30、1/2〜3 6:30〜18:30、1/4〜2月末 6:30〜17:30、3/1〜10/14 6:30〜18:00、10/15〜11/30 6:30〜17:30、12月 6:30〜17:00。昇殿 大人300円・高校生200円・小中学生100円。宝物館 8:00〜17:00。千畳閣（豊国神社）8:30〜16:30、大人100円"),
    ("嚴島神社（英語）", U["shrine_en"], "回廊の床板にはすき間があるので、ヒールの高い靴は避ける"),
    ("宮島観光協会 潮見表", U["tide"], "潮位100cmを下回ると大鳥居まで歩いて行ける、250cmを上回ると神社が海に浮かんで見える。表は広島港の潮位で、厳島港は少し早まる"),
    ("宮島観光協会 よくある質問", U["faq"], "ライトアップは毎日（年1〜2回中止あり）、大鳥居・社殿・五重塔・多宝塔、日没後30分〜23時。桜は例年4月はじめ、紅葉は11月20日ごろ"),
    ("宮島ロープウエー トップ", U["ropeway"], "上り9:00〜16:00、下り9:20〜16:30。紅葉谷線は約10分、獅子岩線は約4分。特定日はWEB予約が必要（11月の土日など）。2027年1月18日〜3月1日は定期点検で全線運休。無料送迎バスは9:50から約20分おき"),
    ("宮島ロープウエー 運賃", U["ropeway_fare"], "大人 往復2,000円・片道1,100円、小人 往復1,000円。観光を含めた往復は約1時間、山頂へはさらに往復約1時間。紅葉谷駅ではクレジットカード・交通系IC・PayPayが使える（獅子岩駅は不可）"),
    ("宮島ロープウエー アクセス", U["ropeway_access"], "無料送迎バスは紅葉谷駅行き12:10〜13:10、公園入口行き12:05〜13:05は運行しない"),
    ("大聖院 アクセス・開門時間", U["daisho_access"], "開門8:00〜17:00。宮島桟橋から徒歩約30分"),
    ("大聖院 お知らせ", U["daisho_news"], "弥山霊火堂は2026年5月に焼失、再建に向けて準備中。紅もみじライトアップ2026は11/17〜11/29（終了）"),
    ("大聖院 弥山登山をされる方へ", U["daisho_climb"], "片道長くて2時間。島内や山頂ではお弁当を売っていない。15時以降に登るなら日没とロープウエーの最終を確認"),
    ("焼がきのはやし", U["hayashi"], "10:30〜17:00（L.O.16:30）、水曜休み。宮島港から徒歩約8分。時期により時間が変わることがある"),
    ("紅葉堂 店舗のご案内", U["momijido"], "本店 9:00〜17:30頃（季節で変わる）、不定休。もみじ饅頭・揚げもみじ"),
    ("あなごめし うえの", U["ueno"], "弁当 9:00〜19:00（水曜18:00、売り切れで終了）、食堂 10:00〜19:00（水曜18:00）。1階の食堂は予約不可"),
    ("ひろしま世界遺産航路（アクアネット広島）", U["heritage"], "平和公園発 8:30〜17:10、宮島発 8:40〜17:30、所要45分。大人片道2,400円・往復4,400円、宮島口航路とセットの通しきっぷ2,500円。潮位で欠航・ルート変更あり。宮島行きは訪問税100円が別"),
    ("日の入り（広島）12月", U["sun_dec"], "12/1 17:00"),
    ("日の入り（広島）6月", U["sun_jun"], "6/1 19:17、6/21ごろ19:2x"),
]]

FERRY = link("timetable", "JR西日本宮島フェリー 時刻表", "JR Miyajima Ferry timetable", U["ferry_tt"], U["ferry_en"])
TIDE = link("info", "宮島観光協会 潮見表（今日の潮）", "Miyajima tide table (Japanese)", U["tide"])

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_ROPEWAY = notice(
    "1月18日〜3月1日はロープウエーが運休", "Ropeway closed 18 Jan – 1 Mar",
    "宮島ロープウエーは定期点検のため、2027年1月18日（月）〜3月1日（月）の43日間、全線運休です（公式サイト）。弥山へは登山道（大聖院コースなど、片道1時間半〜2時間）を歩くか、この日は弥山を外して、大聖院と町家通りをゆっくり。",
    "The Miyajima Ropeway is closed for inspection from Monday 18 January to Monday 1 March 2027 (43 days). Either hike up Mt. Misen (e.g. the Daisho-in trail, 1.5–2 hours each way) or skip it and take your time at Daisho-in and Machiya-dori.",
    U["ropeway"], start="2026-12-20", to="2027-03-01")
N_TIDE = notice(
    "潮の時間で、順番を入れ替える", "Swap the order to suit the tide",
    "鳥居の足もとまで歩けるのは潮位100cm以下、社殿が海に浮かんで見えるのは250cm以上（宮島観光協会）。前の日に潮見表で時間を見て、干潮が午後なら弥山を先に、鳥居をあとに回してください。",
    "You can walk to the foot of the torii when the tide is below 100 cm; the shrine looks as if it floats above 250 cm (Miyajima Tourist Association). Check the tide table the day before; if low tide is in the afternoon, go up Mt. Misen first and leave the torii for later.",
    U["tide"])
N_SHRINE_NY = notice(
    "年末年始は時間が変わる", "New Year hours",
    "厳島神社は1月1日は0:00〜18:30、1月2・3日は6:30〜18:30。初詣でとても混みます。",
    "Itsukushima Shrine is open 0:00–18:30 on 1 January and 6:30–18:30 on 2–3 January, and is very busy for New Year visits.",
    U["shrine"], start="2026-12-20", to="2027-01-03")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    guchi=dict(
        name=T("広島駅から宮島口、フェリーで宮島へ", "Hiroshima → Miyajimaguchi, then the ferry"), kind=T("駅・フェリー（JR 420円＋船200円）", "Train and ferry (JR ¥420 + boat ¥200)"),
        blurb=T("広島駅からJRで27分の宮島口へ。桟橋からフェリーで10分、船の上から大鳥居がだんだん近づいてきます。",
                "Take JR 27 minutes to Miyajimaguchi, then the 10-minute ferry. From the deck you watch the great torii come closer."),
        lat=34.31110, lng=132.30523,
        body=T("・広島駅からJR山陽本線の岩国・大野浦方面行きで宮島口まで26〜28分、420円。昼間は15分おきくらいに出ています。宮島口駅からフェリーの桟橋までは歩いて5分。\n"
               "・宮島口の旅客ターミナルから、JR西日本宮島フェリーと宮島松大汽船の2社が出ていて、どちらも約10分。JRは片道200円で、宮島口を9:10〜16:10に出る便は大鳥居の近くを通る「大鳥居便」です。\n"
               "・JRのフェリーは、交通系ICカード（ICOCA・Suica など10種類）でそのまま乗れます。ジャパンレールパスでも乗れます（JRのフェリーだけ）。\n"
               "・島に入るときに、宮島訪問税100円が運賃とは別にかかります（未就学児は免除）。\n"
               "・平和記念公園から宮島へ直接行く高速船（ひろしま世界遺産航路、45分・片道2,400円）もあります。平和記念公園のマップとつなげる日に。",
               "• JR Sanyo Line trains for Iwakuni or Onoura take 26–28 minutes from Hiroshima to Miyajimaguchi (¥420), about every 15 minutes in the daytime. The ferry pier is 5 minutes’ walk from the station.\n"
               "• Two companies, JR Miyajima Ferry and Miyajima Matsudai Kisen, sail from the Miyajimaguchi passenger terminal, both in about 10 minutes. The JR ferry is ¥200 one way, and its sailings from Miyajimaguchi between 9:10 and 16:10 pass close to the torii (“Otorii sailings”).\n"
               "• The JR ferry takes IC cards (ICOCA, Suica and eight others). The Japan Rail Pass also covers it (the JR ferry only).\n"
               "• A Miyajima visitor tax of ¥100 is charged on top of the fare when you go to the island (free for preschool children).\n"
               "• A fast boat also runs straight from the Peace Memorial Park (World Heritage Sea Route, 45 minutes, ¥2,400 one way), useful if you combine the day with the Peace Park map."),
        gmaps=[gm("JR宮島口駅", "JR Miyajimaguchi Station", 34.31231, 132.30294, "JR宮島口駅"),
               gm("宮島口桟橋（フェリー乗り場）", "Miyajimaguchi ferry pier", 34.31110, 132.30523, "宮島口 フェリーのりば 旅客ターミナル")],
        links=[FERRY, link("official", "宮島松大汽船", "Miyajima Matsudai Kisen (Japanese)", U["matsudai"]),
               link("info", "ひろしま世界遺産航路（平和公園から）", "World Heritage Sea Route from the Peace Park", U["heritage"])],
        rows=[row("train", "広島→宮島口 26〜28分 420円（ICカード可）", "Hiroshima → Miyajimaguchi 26–28 min, ¥420 (IC cards OK)"),
              row("ferry", "宮島口→宮島 約10分 200円＋宮島訪問税100円", "Miyajimaguchi → Miyajima about 10 min, ¥200 + ¥100 visitor tax")],
        tip=T("電車の時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤ、フェリーはJR西日本宮島フェリーの公式の時刻表（通常ダイヤ。多客・年末年始は別のダイヤ）で確かめました。JRは2027年3月ごろにダイヤ改正があるはずです。",
              "Train times from a route planner for 3 and 5 December 2026; ferry times from JR Miyajima Ferry’s regular timetable (there are separate busy-day and New Year timetables). JR usually revises its timetable around March.")),

    omotesando=dict(
        name=T("表参道商店街と鹿", "Omotesando shopping street and the deer"), kind=T("商店街", "Shopping street"),
        blurb=T("桟橋から神社までの屋根つきの商店街。もみじ饅頭、焼き牡蠣、しゃもじの店が並び、鹿がのんびり歩いています。",
                "The covered street from the pier to the shrine, lined with momiji-manju cakes, grilled oysters and rice-paddle shops, with deer strolling about."),
        lat=34.29950, lng=132.32210,
        body=T("・桟橋を出て右へ、海沿いを歩くと表参道商店街の入口。神社の手前まで続きます。\n"
               "・名物は、もみじの形のおまんじゅう「もみじ饅頭」と、それを揚げた「揚げもみじ」。紅葉堂の本店は9:00〜17:30ごろ（季節で変わる、不定休）。\n"
               "・鹿にえさをあげないよう呼びかけられています。紙やビニールを食べてしまうことがあるので、地図やきっぷ、袋は手に持ったままにしないで。\n"
               "・表参道と一本山側の「町家通り」は平行していて、帰りは町家通りを歩くと人が少なく静かです。",
               "• Turn right out of the pier and follow the shore to the start of Omotesando, which runs almost to the shrine.\n"
               "• Try momiji-manju, little maple-leaf cakes, and age-momiji, the deep-fried version. Momijido’s main shop opens 9:00–about 17:30 (varies by season; irregular closing days).\n"
               "• Visitors are asked not to feed the deer. They sometimes eat paper or plastic, so don’t dangle maps, tickets or bags.\n"
               "• Machiya-dori runs parallel one street inland. It is quieter, so walk back that way."),
        gmaps=[gm("宮島表参道商店街", "Miyajima Omotesando shopping street", 34.29950, 132.32210, "宮島表参道商店街"),
               gm("紅葉堂 本店（揚げもみじ）", "Momijido main shop (age-momiji)", 34.29852, 132.32167, "紅葉堂 本店 宮島")],
        links=[link("official", "紅葉堂（店舗の案内）", "Momijido shops (Japanese)", U["momijido"])],
        rows=[row("hours", "店ごとに違う（多くは9時台から夕方まで）", "Varies by shop (most from around 9 until early evening)")],
        tip=T("紅葉堂の時間は公式サイトで確かめました。ほかの店の時間は店ごとに違います。",
              "Momijido hours from its website; other shops keep their own hours.")),

    shrine=dict(
        name=T("厳島神社（いつくしまじんじゃ）", "Itsukushima Shrine"), kind=T("神社・世界遺産（昇殿 大人300円）", "Shrine, World Heritage Site (¥300)"),
        blurb=T("海の上に建つ朱色の回廊を歩いてお参りします。潮が満ちると、社殿が海に浮かんで見えます。",
                "You walk the vermilion corridors built over the sea. When the tide is in, the whole shrine seems to float."),
        lat=34.29600, lng=132.31990,
        body=T("・入口（東の回廊）から入って、客神社、本社、能舞台を見ながら回廊を一方通行で歩き、西の出口へ。ゆっくりで30〜45分。\n"
               "・回廊の途中で、正面の海に大鳥居が見える場所があります。\n"
               "・昇殿料は大人300円、高校生200円、小中学生100円。宝物館とのセット券は500円。\n"
               "・開門は毎朝6:30。閉門は12月が17:00、1月4日〜2月末と10月15日〜11月30日が17:30、3月1日〜10月14日が18:00。\n"
               "・回廊の床板には、高潮のときに海水の力を逃がすすき間があります。ヒールの高い靴は避けて（神社の案内）。\n"
               "・潮が引いていると、社殿の下の砂地が見えます。満ちているとき（潮位250cm以上）と、まったく違う景色です。",
               "• Enter by the east corridor and walk one way past the guest shrine, the main sanctuary and the Noh stage to the west exit; allow 30–45 minutes.\n"
               "• Part of the corridor looks straight out to the great torii in the sea.\n"
               "• Admission: ¥300 adults, ¥200 high school, ¥100 elementary and junior high; ¥500 with the Treasure Hall.\n"
               "• Opens 6:30 every day. Closes 17:00 in December, 17:30 from 4 January to the end of February and from 15 October to 30 November, and 18:00 from 1 March to 14 October.\n"
               "• The corridor floorboards have gaps to let the sea pressure escape at high tide, so avoid high heels (the shrine’s advice).\n"
               "• At low tide you see the sand under the buildings; at high tide (above 250 cm) it is a different picture."),
        gmaps=[gm("嚴島神社（入口）", "Itsukushima Shrine (entrance)", 34.29640, 132.32040, "嚴島神社")],
        links=[link("official", "嚴島神社 拝観時間・料金", "Itsukushima Shrine: hours and admission", U["shrine"], U["shrine_en"]), TIDE],
        rows=[row("hours", "6:30〜17:00（12月）、6:30〜17:30（1/4〜2月末）、6:30〜18:00（3/1〜10/14）、6:30〜17:30（10/15〜11/30）",
                  "6:30–17:00 (Dec), 6:30–17:30 (4 Jan–Feb), 6:30–18:00 (1 Mar–14 Oct), 6:30–17:30 (15 Oct–30 Nov)"),
              row("fee", "大人300円、高校生200円、小中学生100円", "¥300 adults, ¥200 high school, ¥100 elementary/junior high")],
        tip=T("時間と料金は嚴島神社の公式サイトで確かめました。写真は2023年8月・2024年12月・2026年2月。",
              "Hours and fees from the shrine’s official website. Photos from August 2023, December 2024 and February 2026.")),

    torii=dict(
        name=T("大鳥居（おおとりい）", "The Great Torii"), kind=T("海の中の鳥居（潮で見え方が変わる）", "Torii in the sea (changes with the tide)"),
        blurb=T("潮が引けば砂の上を歩いて足もとまで。満ちれば海に浮かぶ鳥居。どちらを見たいかで、来る時間が決まります。",
                "At low tide you can walk across the sand to its feet; at high tide it floats on the sea. Which one you want decides when you come."),
        lat=34.29597, lng=132.31977,
        body=T("・宮島観光協会の案内では、潮位が100cmを下回ると鳥居まで歩いて近づけ、250cmを上回ると神社が海に浮かんで見えます。「干潮なら歩ける」「満潮なら浮かぶ」とは限りません。\n"
               "・その日の時間は、宮島観光協会の潮見表で。日付を選ぶと「大鳥居散歩」「海上社殿」の時間が出ます。表は広島港の潮位で、宮島は少し早めです。\n"
               "・歩いて行くなら、神社の出口の先の浜から。砂がぬれているので、汚れてもいい靴で。\n"
               "・満ちているときは、神社の西の浜（出口の先）や、回廊の中から正面に見るのがおすすめです。\n"
               "・日が暮れて30分ほどすると、23時まで大鳥居と社殿、五重塔がライトアップされます（年1〜2回は行事で中止）。",
               "• According to the Miyajima Tourist Association, you can walk up to the torii when the tide is below 100 cm, and the shrine looks as if it floats when it is above 250 cm. Low tide does not always mean you can walk, and high tide does not always mean it floats.\n"
               "• Check the day on the association’s tide table: pick a date and it shows the times for walking to the torii and for the “floating shrine”. The table is for Hiroshima port, so Miyajima is a little earlier.\n"
               "• To walk out, start from the beach beyond the shrine exit. The sand is wet, so wear shoes you don’t mind getting dirty.\n"
               "• At high tide, look from the beach west of the shrine exit or from inside the corridors.\n"
               "• About 30 minutes after sunset the torii, the shrine and the pagoda are lit up until 23:00 (cancelled once or twice a year for events)."),
        gmaps=[gm("大鳥居が見える浜（神社の出口の先）", "Beach facing the torii (past the shrine exit)", 34.29560, 132.31890, "嚴島神社 大鳥居")],
        links=[TIDE, link("info", "宮島観光協会 よくある質問（ライトアップ）", "Miyajima FAQ: light-up (Japanese)", U["faq"])],
        rows=[row("hours", "いつでも。ライトアップは日没30分後〜23:00", "Any time. Lit from 30 min after sunset to 23:00"),
              row("fee", "無料", "Free")],
        tip=T("潮位の目安とライトアップの時間は宮島観光協会のサイトで確かめました。写真は2023年8月の夕方の干潮と、2024年12月・2026年2月。",
              "Tide guide and light-up hours from the Miyajima Tourist Association. Photos from an August 2023 evening low tide, December 2024 and February 2026.")),

    senjo=dict(
        name=T("五重塔と千畳閣（せんじょうかく）", "Five-storey pagoda and Senjokaku"), kind=T("神社の建物（千畳閣 100円）", "Shrine hall (Senjokaku ¥100)"),
        blurb=T("神社の裏の小高い丘に、朱色の五重塔と、豊臣秀吉が建てはじめた大きな板の間・千畳閣。開けはなしの床に座ると、町と海が見えます。",
                "On the low hill behind the shrine stand the vermilion pagoda and Senjokaku, a vast open wooden hall begun by Toyotomi Hideyoshi. Sit on the floor and look out over the town and sea."),
        lat=34.29730, lng=132.32027,
        body=T("・千畳閣は豊国神社（ほうこくじんじゃ）の本殿。名前のとおり畳を857枚敷けるほど広い板の間で、壁がなく、風が通ります。\n"
               "・8:30〜16:30、大人100円、小中学生50円（嚴島神社の案内）。\n"
               "・すぐ横の五重塔は外から見学。夜はライトアップされます。\n"
               "・神社の出口からは、表参道に戻ってから石段を上がって7〜8分。",
               "• Senjokaku is the main hall of Hokoku Shrine: a huge wooden floor said to fit 857 tatami mats, with no walls, so the breeze goes straight through.\n"
               "• 8:30–16:30, ¥100 adults, ¥50 elementary and junior high (Itsukushima Shrine’s information).\n"
               "• The pagoda next door is seen from outside and is lit up at night.\n"
               "• From the shrine exit, go back towards Omotesando and up the stone steps: 7–8 minutes."),
        gmaps=[gm("千畳閣（豊国神社）", "Senjokaku (Hokoku Shrine)", 34.29730, 132.32027, "千畳閣 宮島"),
               gm("五重塔", "Five-storey pagoda", 34.29719, 132.32074, "五重塔 宮島")],
        links=[link("official", "嚴島神社（千畳閣の時間・料金）", "Itsukushima Shrine (Senjokaku hours and fee)", U["shrine"], U["shrine_en"])],
        rows=[row("hours", "千畳閣 8:30〜16:30", "Senjokaku 8:30–16:30"), row("fee", "大人100円、小中学生50円", "¥100 adults, ¥50 children")],
        tip=T("時間と料金は嚴島神社の公式サイトで確かめました。「畳857枚」は昔からの言い伝えの広さです。",
              "Hours and fee from the shrine’s website. The 857-mat figure is the traditional measure of the hall.")),

    lunch=dict(
        name=T("お昼：焼がきのはやし（焼き牡蠣）", "Lunch: Yakigaki no Hayashi (grilled oysters)"), kind=T("焼き牡蠣・あなご（10:30〜17:00）", "Grilled oysters and anago (10:30–17:00)"),
        caution=T("水曜休み", "Closed Wednesdays"),
        blurb=T("宮島の名物は、まわりの海で育つ牡蠣。表参道の「焼がきのはやし」は、店頭で焼く焼き牡蠣で知られる1948年創業の店です。",
                "Miyajima’s speciality is oysters from the surrounding sea. Yakigaki no Hayashi on Omotesando, founded in 1948, is known for oysters grilled at the shop front."),
        lat=34.29839, lng=132.32159,
        body=T("・10:30〜17:00（ラストオーダー16:30）、水曜休み。時期によって時間が変わることがあります（公式サイト）。\n"
               "・焼き牡蠣のほか、あなごの料理もあります。全部テーブル席。\n"
               "・水曜や、満席で入れないときは、表参道で焼き牡蠣や揚げもみじを食べ歩きに。島の中では鹿に気をつけて。\n"
               "・あなごめしを食べるなら、帰りに宮島口の「うえの」（19:00まで、水曜18:00まで）でも。",
               "• 10:30–17:00 (last order 16:30), closed Wednesdays; hours can change by season (official website).\n"
               "• Besides grilled oysters there are anago (conger eel) dishes. All table seating.\n"
               "• On Wednesdays, or if it is full, graze along Omotesando on grilled oysters and age-momiji instead (watch out for the deer).\n"
               "• For anago-meshi, you can also eat at Ueno in Miyajimaguchi on the way home (until 19:00; 18:00 on Wednesdays)."),
        gmaps=[gm("焼がきのはやし", "Yakigaki no Hayashi", 34.29839, 132.32159, "焼がきのはやし 宮島")],
        links=[link("official", "焼がきのはやし（公式）", "Yakigaki no Hayashi (official)", U["hayashi"], U["hayashi"] + "english.html")],
        rows=[row("hours", "10:30〜17:00（L.O.16:30）", "10:30–17:00 (last order 16:30)"), row("closed", "水曜", "Wednesdays")],
        tip=T("時間と休みは店の公式サイトで確かめました。写真は宮島の焼き牡蠣と、宮島へ渡る船から見る牡蠣いかだ（どちらも Wikimedia Commons。この店の写真ではありません）。",
              "Hours from the shop’s website. Photos: grilled oysters on Miyajima and oyster rafts seen from the ferry (both Wikimedia Commons; not this shop).")),

    momiji=dict(
        name=T("紅葉谷公園から宮島ロープウエー", "Momijidani Park and the Miyajima Ropeway"), kind=T("ロープウエー（往復2,000円）", "Ropeway (¥2,000 return)"),
        blurb=T("もみじの谷を上って紅葉谷駅へ。小さなゴンドラと大きな箱のロープウエーを乗り継いで、標高約430mの獅子岩駅まで。",
                "Walk up through the maple valley to Momijidani Station, then ride a small gondola and a larger cable car to Shishiiwa Station, about 430 m up."),
        lat=34.29321, lng=132.32673,
        body=T("・紅葉谷駅までは、神社のあたりから紅葉谷公園を抜けて歩いて20〜25分（上り坂）。無料の送迎バスもありますが、9:50からで、12:10〜13:10ごろは走っていません。\n"
               "・上りは9:00〜16:00、下りは9:20〜16:30。紅葉谷線（約10分）と獅子岩線（約4分）を乗り継ぎます。\n"
               "・大人往復2,000円、片道1,100円、小学生往復1,000円。紅葉谷駅ではクレジットカード・交通系IC・PayPayが使えます。獅子岩駅は現金だけ。\n"
               "・11月の土日など混む日は、事前のWEB予約が必要な「特定日」があります（3か月前から予約、トップページに直近の特定日）。\n"
               "・紅葉は例年11月20日ごろ（宮島観光協会）。風が強い日は止まることがあります。",
               "• From the shrine area it is a 20–25 minute uphill walk through Momijidani Park to the station. A free shuttle runs from 9:50, but not from about 12:10 to 13:10.\n"
               "• Up 9:00–16:00, down 9:20–16:30. You change from the Momijidani line (about 10 min) to the Shishiiwa line (about 4 min).\n"
               "• ¥2,000 return / ¥1,100 one way for adults, ¥1,000 return for elementary-school children. Momijidani Station takes credit cards, IC cards and PayPay; Shishiiwa Station is cash only.\n"
               "• On busy days such as November weekends, online booking is required (“special days”, bookable three months ahead; listed on the website).\n"
               "• Autumn colour usually peaks around 20 November (Miyajima Tourist Association). It can stop in strong wind."),
        gmaps=[gm("宮島ロープウエー 紅葉谷駅", "Miyajima Ropeway Momijidani Station", 34.29321, 132.32673, "宮島ロープウエー 紅葉谷駅"),
               gm("紅葉谷公園", "Momijidani Park", 34.29381, 132.32504, "紅葉谷公園 宮島")],
        links=[link("official", "宮島ロープウエー（運行案内・WEB予約）", "Miyajima Ropeway (status and booking)", U["ropeway"], U["ropeway"]),
               link("info", "無料送迎バス", "Free shuttle bus (Japanese)", U["ropeway_access"])],
        rows=[row("hours", "上り9:00〜16:00、下り9:20〜16:30", "Up 9:00–16:00, down 9:20–16:30"),
              row("fee", "大人往復2,000円・片道1,100円", "¥2,000 return / ¥1,100 one way (adults)"),
              row("closed", "2027年1月18日〜3月1日（定期点検）", "18 Jan – 1 Mar 2027 (inspection)", until="2027-03-01")],
        tip=T("時間・運賃・運休は宮島ロープウエーの公式サイトで確かめました。写真は Wikimedia Commons。",
              "Times, fares and the closure from the Miyajima Ropeway website. Photos from Wikimedia Commons.")),

    misen=dict(
        name=T("弥山（みせん）の山頂", "Summit of Mt. Misen"), kind=T("山（標高535m）", "Mountain (535 m)"),
        blurb=T("宮島のまん中の山。山頂の大きな岩の上の展望台から、瀬戸内海の島々がぐるりと見渡せます。",
                "The mountain at the heart of Miyajima. From the lookout on its great boulders you see the islands of the Seto Inland Sea all around."),
        lat=34.27959, lng=132.31961,
        body=T("・獅子岩駅から山頂までは、坂道と石段を歩いて約30分。スニーカーで。ロープウエーの公式サイトの案内では、山頂へは往復約1時間。\n"
               "・島の中にも山頂にも、お弁当を売る店はありません（大聖院の案内）。水は持って行って。\n"
               "・途中の霊火堂（れいかどう）は、2026年5月の火事で焼けてしまい、再建の準備中です（大聖院の公式サイト）。\n"
               "・下りのロープウエーの最終は16:30。山頂を15時半には出ると安心です。夕方の山道はすぐ暗くなります。\n"
               "・ロープウエーを使わず、大聖院の横から歩いて登る道もあります（片道1時間半〜2時間）。",
               "• From Shishiiwa Station it is about 30 minutes to the summit on slopes and stone steps; wear trainers. The ropeway company gives about an hour for the round trip.\n"
               "• Nothing like a lunch box is sold on the island’s trails or at the top (Daisho-in’s advice). Bring water.\n"
               "• The Reikado hall on the way burned down in May 2026 and is awaiting rebuilding (Daisho-in’s website).\n"
               "• The last ropeway down is at 16:30. Leave the summit by about 15:30; the mountain paths get dark quickly in the evening.\n"
               "• You can also hike up without the ropeway from beside Daisho-in (1.5–2 hours each way)."),
        gmaps=[gm("弥山 山頂", "Mt. Misen summit", 34.27959, 132.31961, "弥山 山頂 展望台"),
               gm("獅子岩駅", "Shishiiwa Station", 34.27958, 132.32513, "宮島ロープウエー 獅子岩駅")],
        links=[link("info", "弥山の散策マップ（宮島ロープウエー）", "Mt. Misen walking map (Miyajima Ropeway)", U["ropeway_course"]),
               link("info", "弥山登山をされる方へ（大聖院）", "Advice for hikers (Daisho-in, Japanese)", U["daisho_climb"])],
        rows=[row("hours", "下りのロープウエーの最終16:30", "Last ropeway down 16:30")],
        tip=T("霊火堂のことは大聖院のお知らせ（2026年5月28日・10月1日）で確かめました。写真は Wikimedia Commons。",
              "The Reikado fire from Daisho-in’s notices (28 May and 1 Oct 2026). Photos from Wikimedia Commons.")),

    daishoin=dict(
        name=T("大聖院（だいしょういん）", "Daisho-in Temple"), kind=T("寺（8:00〜17:00）", "Temple (8:00–17:00)"),
        blurb=T("弥山のふもとの古い寺。石段の手すりの回る経文、小さな石仏、ろうそくの灯る地下のお堂。神社とはまた違う、静かな山の寺です。",
                "An old temple at the foot of Mt. Misen: prayer wheels on the stair rails, little stone Buddhas and an underground hall lit by lanterns. A quiet mountain temple, quite unlike the shrine."),
        lat=34.29173, lng=132.31858,
        body=T("・開門8:00〜17:00（大聖院の公式サイト）。宮島桟橋から歩いて約30分、神社の出口からなら10分ほど。\n"
               "・石段を上がりながら、手すりについた経文の輪を回していきます。\n"
               "・大師堂の下の遍照窟（へんじょうくつ）は、四国八十八か所のご本尊を祀った地下のお堂です。\n"
               "・弥山へ歩いて登る大聖院コースは、この横から始まります。",
               "• Open 8:00–17:00 (temple website); about 30 minutes’ walk from the pier, or 10 minutes from the shrine exit.\n"
               "• As you climb the steps, spin the sutra wheels set into the handrails.\n"
               "• Under the Daishi hall, the Henjokutsu cave enshrines the main images of the 88 temples of the Shikoku pilgrimage.\n"
               "• The Daisho-in trail up Mt. Misen starts beside the temple."),
        gmaps=[gm("大聖院", "Daisho-in", 34.29173, 132.31858, "大聖院 宮島")],
        links=[link("official", "大聖院（公式）", "Daisho-in (official, Japanese)", U["daisho"]),
               link("info", "大聖院 アクセス", "Daisho-in access (Japanese)", U["daisho_access"])],
        rows=[row("hours", "8:00〜17:00", "8:00–17:00")],
        tip=T("開門時間は大聖院の公式サイトで確かめました。拝観料は公式サイトに書かれていません（要確認）。写真は Wikimedia Commons（多くは紅葉のころ）。",
              "Hours from the temple website; it does not list an admission fee (please check). Photos from Wikimedia Commons, mostly in autumn.")),

    machiya=dict(
        name=T("町家通り（まちやどおり）", "Machiya-dori"), kind=T("古い町並み", "Old townhouse street"),
        blurb=T("表参道の一本山側、格子の町家が続く静かな通り。カフェや雑貨の店が点々とあり、夕方の帰り道に。",
                "One street inland from Omotesando, a quiet lane of latticed townhouses with the odd café and craft shop: the nice way back to the pier."),
        lat=34.29844, lng=132.32240,
        body=T("・五重塔の下から桟橋の近くまで、表参道と並んで続く通りです。昔からの町家が残り、人も車も少なめ。\n"
               "・店は夕方には閉まりはじめます。開いている時間は店ごとに違います。\n"
               "・五重塔のライトアップは日没30分後から。通りから見上げられます。",
               "• It runs parallel to Omotesando from below the pagoda almost to the pier. Old townhouses remain and there is little traffic.\n"
               "• Shops start closing in the late afternoon; hours vary by shop.\n"
               "• From 30 minutes after sunset the pagoda is lit up; you can see it from the street."),
        gmaps=[gm("町家通り", "Machiya-dori", 34.29844, 132.32240, "宮島 町家通り")],
        links=[link("info", "宮島観光協会", "Miyajima Tourist Association", "https://www.miyajima.or.jp/", U["tide_en"])],
        rows=[row("hours", "店ごとに違う", "Varies by shop")],
        tip=T("写真は Wikimedia Commons。", "Photos from Wikimedia Commons.")),

    yuugure=dict(
        name=T("夕暮れとライトアップの大鳥居", "The torii at dusk and lit up"), kind=T("夕方〜夜（日没30分後〜23:00に点灯）", "Evening (lit from 30 min after sunset to 23:00)"),
        blurb=T("昼の人が引いたあと、空が染まる時間の大鳥居。日が暮れて30分ほどで明かりが入ります。",
                "Once the day crowds have left, the torii at sunset. The lights come on about 30 minutes after the sun goes down."),
        lat=34.29620, lng=132.32110,
        body=T("・日の入りは、広島で12月はじめが17:00ごろ、6月は19:20ごろ（国立天文台）。ライトアップはその30分後から23:00まで。\n"
               "・社殿のまわりの浜や、海沿いの石灯籠の並ぶ道から。干潮なら、鳥居の近くまで歩いて行けます（潮位100cm以下）。\n"
               "・神社の門は夕方に閉まります（12月は17:00）。夜は外から見ます。\n"
               "・帰りのフェリーは夜も出ています（JRは宮島発 19:00・19:30・20:00・20:42・21:25・22:14 など）。",
               "• Sunset in Hiroshima is around 17:00 in early December and around 19:20 in June (National Astronomical Observatory). The lights come on about 30 minutes later and stay on until 23:00.\n"
               "• Watch from the beach around the shrine or the shore path lined with stone lanterns. At low tide (below 100 cm) you can walk out near the torii.\n"
               "• The shrine gate closes in the late afternoon (17:00 in December), so in the evening you look from outside.\n"
               "• Ferries keep running into the night (JR from Miyajima at 19:00, 19:30, 20:00, 20:42, 21:25, 22:14 and others)."),
        gmaps=[gm("御笠浜（大鳥居の正面の浜）", "Mikasa-no-hama beach (facing the torii)", 34.29620, 132.32110, "御笠浜 宮島")],
        links=[TIDE, FERRY],
        rows=[row("hours", "ライトアップ 日没30分後〜23:00", "Light-up 30 min after sunset – 23:00")],
        tip=T("ライトアップの時間は宮島観光協会、日の入りは国立天文台で確かめました。写真は2023年8月21日の夕方と、2024年12月。",
              "Light-up hours from the Miyajima Tourist Association; sunset from the National Astronomical Observatory. Photos from the evening of 21 August 2023 and December 2024.")),

    kaeri=dict(
        name=T("帰りのフェリーと宮島口（あなごめし うえの）", "Ferry back and Miyajimaguchi (Ueno anago-meshi)"), kind=T("フェリー・駅", "Ferry and station"),
        blurb=T("宮島口に戻ったら、駅前の「うえの」のあなごめし。お弁当を買って、広島の宿で食べるのもおすすめです。",
                "Back at Miyajimaguchi, try anago-meshi (conger eel on rice) at Ueno by the station, or buy a lunch box to eat at your hotel in Hiroshima."),
        lat=34.31160, lng=132.30310,
        body=T("・JRのフェリーは宮島発 8:10〜18:40に15分おき、そのあと19:00・19:30・20:00・20:42・21:25・22:14（通常ダイヤ）。約10分。\n"
               "・あなごめし うえの：食堂10:00〜19:00、弁当9:00〜19:00（どちらも水曜は18:00まで、弁当は売り切れで終了）。1階の食堂は予約できません。宮島口のフェリー乗り場から歩いて4分ほど。\n"
               "・宮島口から広島へのJRは昼間15分おき、27〜30分、420円。宮島口の最終は23:27発（広島0:01着、平日）。\n"
               "・広電宮島口駅からは路面電車（2号線）でも広島の街へ戻れます。",
               "• JR ferries leave Miyajima every 15 minutes from 8:10 to 18:40, then at 19:00, 19:30, 20:00, 20:42, 21:25 and 22:14 (regular timetable). About 10 minutes.\n"
               "• Anagomeshi Ueno: restaurant 10:00–19:00, lunch boxes 9:00–19:00 (both until 18:00 on Wednesdays; boxes end when sold out). No reservations for the ground-floor restaurant. About 4 minutes’ walk from the ferry terminal.\n"
               "• JR back to Hiroshima runs about every 15 minutes in the daytime: 27–30 minutes, ¥420. The last train from Miyajimaguchi is 23:27 (Hiroshima 0:01, weekdays).\n"
               "• From Hiroden-miyajima-guchi you can also take the streetcar (line 2) back into Hiroshima."),
        gmaps=[gm("あなごめし うえの", "Anagomeshi Ueno", 34.31160, 132.30310, "あなごめし うえの 宮島口"),
               gm("JR宮島口駅", "JR Miyajimaguchi Station", 34.31231, 132.30294, "JR宮島口駅")],
        links=[FERRY, link("official", "あなごめし うえの", "Anagomeshi Ueno (Japanese)", U["ueno"])],
        rows=[row("ferry", "宮島→宮島口 15分おき（18:40まで）、最終22:14", "Miyajima → Miyajimaguchi every 15 min (to 18:40), last 22:14"),
              row("train", "宮島口→広島 420円、最終23:27", "Miyajimaguchi → Hiroshima ¥420, last 23:27"),
              row("hours", "うえの 10:00〜19:00（水曜18:00）", "Ueno 10:00–19:00 (Wed 18:00)")],
        tip=T("フェリーはJR西日本宮島フェリーの時刻表、電車は乗換案内（2026年12月3日・5日）、うえのの時間は店の公式サイトで確かめました。あなごめしの写真は Wikimedia Commons。",
              "Ferry from JR Miyajima Ferry’s timetable, trains from a route planner (3 and 5 Dec 2026), Ueno’s hours from its website. Anago-meshi photos from Wikimedia Commons.")),
)
S["shrine"]["notices"] = [N_SHRINE_NY]
S["torii"]["notices"] = [N_TIDE]
S["momiji"]["notices"] = [N_ROPEWAY]
S["misen"]["notices"] = [N_ROPEWAY]

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
LATE = dict(
    file="miyajima.json", course="late",
    order=["guchi", "omotesando", "shrine", "torii", "senjo", "lunch", "momiji", "misen", "daishoin", "machiya", "yuugure", "kaeri"],
    default=["omotesando", "shrine", "torii", "senjo", "lunch", "momiji", "misen", "daishoin", "machiya", "yuugure"],
    spots=dict(
        guchi=dict(
            pre=T("9時ごろに出て、昼は神社と弥山、夕方はライトアップの大鳥居。平日は広島9:08発（宮島口9:35着）、土日祝は9:15発（9:42着）。宮島口からJRのフェリー9:55発（大鳥居便）で、宮島10:05着。",
                  "Leave around 9 for the shrine and Mt. Misen in the daytime and the lit-up torii in the evening. Weekdays: the 9:08 from Hiroshima (Miyajimaguchi 9:35). Weekends and holidays: the 9:15 (9:42). Take the 9:55 JR ferry (an “Otorii sailing”), arriving 10:05."),
            time=(DEP, "広島9:08（土日祝9:15）→フェリー9:55", "Hiroshima 9:08 (weekends 9:15) → ferry 9:55")),
        omotesando=dict(
            pre=T("桟橋から海沿いに表参道へ。神社まで、店を見ながら歩いて15分ほど。", "From the pier follow the shore to Omotesando; about 15 minutes to the shrine, browsing as you go."),
            time=(VIS, "10:05〜10:30", "10:05–10:30")),
        shrine=dict(
            pre=T("昼前後は人が多い時間です。回廊は一方通行なので、ゆっくり歩いて40分ほど。", "Late morning to early afternoon is busy. The corridors are one way; allow about 40 minutes."),
            time=(VIS, "10:30〜11:15", "10:30–11:15")),
        torii=dict(
            pre=T("神社の出口の先の浜から。潮が引いていれば鳥居まで歩けます。干潮が夕方なら、ここは軽く見て、夕方にまた来ます。",
                  "From the beach past the shrine exit. If the tide is out, walk to the torii; if low tide is in the evening, just look now and come back later."),
            time=(VIS, "11:15〜11:35", "11:15–11:35")),
        senjo=dict(
            pre=T("出口から表参道の方へ戻って、石段を上がります。千畳閣は16:30まで。", "Head back towards Omotesando and climb the steps. Senjokaku closes at 16:30."),
            time=(VIS, "11:45〜12:10", "11:45–12:10")),
        lunch=dict(
            pre=T("千畳閣から表参道へ下りて5分ほど。水曜は休みなので、表参道で食べ歩きに。", "Five minutes down to Omotesando. Closed Wednesdays, so graze along the street instead."),
            time=(VIS, "12:15〜13:00", "12:15–13:00")),
        momiji=dict(
            pre=T("紅葉谷公園を抜けて紅葉谷駅まで歩いて20〜25分。送迎バスは13:10ごろから再開。", "Walk 20–25 minutes up through Momijidani Park; the shuttle bus restarts around 13:10."),
            time=(VIS, "13:05〜13:50（ロープウエーで上へ）", "13:05–13:50 (ropeway up)")),
        misen=dict(
            pre=T("獅子岩駅から山頂まで30分。14:50ごろには山頂を出て、15:40ごろの下りに乗ります（最終16:30）。",
                  "Thirty minutes from Shishiiwa to the top. Leave the summit around 14:50 to ride down at about 15:40 (last car 16:30)."),
            time=(VIS, "13:50〜15:40", "13:50–15:40")),
        daishoin=dict(
            pre=T("紅葉谷駅から歩いて15〜20分。17:00に閉まるので、16時台のうちに。", "15–20 minutes’ walk from Momijidani Station. It closes at 17:00, so arrive before then."),
            time=(VIS, "16:00〜16:40", "16:00–16:40")),
        machiya=dict(
            pre=T("大聖院から下りて、五重塔の下から町家通りへ。", "Walk down from Daisho-in and into Machiya-dori below the pagoda."),
            time=(VIS, "16:45〜17:05", "16:45–17:05")),
        yuugure=dict(
            pre=T("12月は17:00ごろに日が沈み、17:30ごろから明かりが入ります。6月は日の入りが19:20ごろなので、そのころまで残るなら晩ごはんを島で。",
                  "In December the sun sets around 17:00 and the lights come on around 17:30. In June sunset is about 19:20, so if you stay for it, eat on the island."),
            time=(VIS, "17:05〜17:50（12月）", "17:05–17:50 (December)")),
        kaeri=dict(
            pre=T("18:10か18:25のフェリーで宮島口へ。うえのは19:00まで（水曜18:00）。宮島口18:32・18:47発のJRで広島19:01・19:15着（土日祝は18:31・18:46発）。",
                  "Take the 18:10 or 18:25 ferry to Miyajimaguchi. Ueno is open until 19:00 (Wed 18:00). JR from Miyajimaguchi at 18:32 or 18:47 reaches Hiroshima at 19:01 or 19:15 (weekends 18:31, 18:46)."),
            time=(DEP, "フェリー18:10 → JR 18:32（広島19:01）", "Ferry 18:10 → JR 18:32 (Hiroshima 19:01)")),
    ),
)

EARLY = dict(
    file="miyajima-early.json", course="early",
    order=["guchi", "omotesando", "shrine", "torii", "senjo", "daishoin", "momiji", "misen", "lunch", "machiya", "yuugure", "kaeri"],
    default=["omotesando", "shrine", "torii", "senjo", "daishoin", "momiji", "misen", "lunch", "machiya"],
    spots=dict(
        guchi=dict(
            pre=T("人の少ない朝の神社へ。広島6:25発のJR（平日も土日祝も同じ）で宮島口6:51着、7:05のフェリーで宮島7:15着。朝ごはんは広島駅で買って電車の中で。島では鹿が寄ってくるので、外で広げないほうが安心です。",
                  "Reach the shrine in the quiet of the morning. The 6:25 JR from Hiroshima (same every day) reaches Miyajimaguchi at 6:51; the 7:05 ferry lands at 7:15. Buy breakfast at Hiroshima Station and eat on the train; deer come up to you on the island, so don’t unpack food outdoors."),
            time=(DEP, "広島6:25 → フェリー7:05", "Hiroshima 6:25 → ferry 7:05")),
        omotesando=dict(
            pre=T("店はまだ閉まっていて、通りには鹿だけ。そのまま神社へ。", "The shops are still shut and the street belongs to the deer. Carry on to the shrine."),
            time=(VIS, "7:15〜7:25", "7:15–7:25")),
        shrine=dict(
            pre=T("6:30に開門。団体の人たちが来る前の、静かな回廊を歩けます。", "Open from 6:30. Walk the corridors before the tour groups arrive."),
            time=(VIS, "7:30〜8:10", "7:30–8:10")),
        torii=dict(
            pre=T("朝の光の大鳥居。潮が引いていれば鳥居まで。", "The torii in morning light; walk out if the tide is low."),
            time=(VIS, "8:10〜8:30", "8:10–8:30")),
        senjo=dict(
            pre=T("千畳閣は8:30に開きます。朝の板の間は人が少なく、風が通ります。", "Senjokaku opens at 8:30; in the morning the great floor is nearly empty."),
            time=(VIS, "8:30〜8:55", "8:30–8:55")),
        daishoin=dict(
            pre=T("千畳閣から歩いて10分ほど。8:00から開いています。", "About 10 minutes’ walk from Senjokaku; open from 8:00."),
            time=(VIS, "9:05〜9:45", "9:05–9:45")),
        momiji=dict(
            pre=T("大聖院から紅葉谷駅まで歩いて15〜20分。ロープウエーは9:00から。", "15–20 minutes’ walk from Daisho-in. The ropeway runs from 9:00."),
            time=(VIS, "10:05〜10:25（ロープウエーで上へ）", "10:05–10:25 (ropeway up)")),
        misen=dict(
            pre=T("山頂まで30分。昼前に下りれば、お昼に間に合います。", "Thirty minutes to the top. Come down before noon in time for lunch."),
            time=(VIS, "10:25〜12:15", "10:25–12:15")),
        lunch=dict(
            pre=T("紅葉谷駅から歩いて15分ほど。水曜は休みなので、表参道で食べ歩きに。", "About 15 minutes’ walk down from Momijidani Station. Closed Wednesdays; graze on Omotesando instead."),
            time=(VIS, "12:35〜13:20", "12:35–13:20")),
        machiya=dict(
            pre=T("お昼のあとは町家通りを桟橋の方へ。", "After lunch, stroll Machiya-dori towards the pier."),
            time=(VIS, "13:25〜13:55", "13:25–13:55")),
        yuugure=dict(
            pre=T("夕暮れまで残るなら。12月は17:00ごろ日の入り、17:30ごろから明かりが入ります。", "If you stay on: in December the sun sets around 17:00 and the lights come on around 17:30."),
            time=(VIS, "17:00〜17:45（選んだとき）", "17:00–17:45 (if chosen)")),
        kaeri=dict(
            pre=T("14:10ごろのフェリーで宮島口へ。うえので弁当を買って、14:34か14:49（土日祝は14:47）のJRで広島15:01・15:17着。午後は、平和記念公園のマップの資料館（12〜2月は16:30〜の予約制の時間が空いています）へ。",
                  "Take a ferry around 14:10. Buy a lunch box at Ueno and ride JR at 14:34 or 14:49 (weekends 14:47), reaching Hiroshima at 15:01 or 15:17. In the afternoon, the Peace Memorial Museum on the Peace Park map is quiet in its booked late slot (16:30 from December to February)."),
            time=(DEP, "フェリー14:10ごろ → JR 14:34（広島15:01）", "Ferry about 14:10 → JR 14:34 (Hiroshima 15:01)")),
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
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [FERRY])),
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
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in C["order"] if k not in ("guchi", "kaeri")]
    auto = {str(N["guchi"]): {"always": True}, str(N["kaeri"]): {"always": True}}
    default = ns(*C["default"])
    sections = [
        {"first": 1, "last": 1, "area": T("広島 → 宮島", "Hiroshima → Miyajima"), "title": T("電車とフェリーで、海の上の鳥居へ", "Train and ferry to the torii in the sea")},
        {"first": 2, "last": N["senjo"], "area": T("宮島の町", "Miyajima town"), "title": T("表参道から厳島神社、大鳥居、五重塔", "Omotesando, the shrine, the torii and the pagoda")},
    ]
    if C is LATE:
        sections += [
            {"first": N["lunch"], "last": N["daishoin"], "area": T("弥山", "Mt. Misen"), "title": T("お昼のあと、ロープウエーで山の上へ", "After lunch, up the mountain by ropeway")},
            {"first": N["machiya"], "last": N["kaeri"], "area": T("夕方の宮島", "Miyajima at dusk"), "title": T("町家通りと、ライトアップの大鳥居", "Machiya-dori and the lit-up torii")},
        ]
        note = "「9時ごろに出発」。広島9:08（土日祝9:15）→宮島口→フェリー9:55→表参道→厳島神社10:30→大鳥居→千畳閣→はやし12:15→紅葉谷→弥山→大聖院16:00→町家通り→夕暮れの大鳥居→フェリー18:10→広島19:01。"
    else:
        sections += [
            {"first": N["daishoin"], "last": N["misen"], "area": T("弥山", "Mt. Misen"), "title": T("大聖院から、朝のロープウエーで山の上へ", "Daisho-in, then the morning ropeway up")},
            {"first": N["lunch"], "last": N["kaeri"], "area": T("昼の宮島", "Miyajima at midday"), "title": T("焼き牡蠣のお昼と町家通り、午後は広島へ", "Oyster lunch, Machiya-dori, then back to Hiroshima")},
        ]
        note = "「開門に合わせる」。広島6:25→宮島口6:51→フェリー7:05→厳島神社7:30→大鳥居→千畳閣8:30→大聖院→ロープウエー10:05→弥山→はやし12:35→町家通り→フェリー14:10ごろ→広島15:01。夕暮れの大鳥居は選んだときだけ。"
    hints = [
        h("misen", {"any": ns("misen"), "none": ns("momiji")},
          "弥山へロープウエーで行くなら、紅葉谷駅も選んでください。歩いて登るなら、大聖院の横から片道1時間半〜2時間。",
          "To ride the ropeway up Mt. Misen, also choose Momijidani Station. To hike, start beside Daisho-in: 1.5–2 hours each way."),
        h("lunch", {"any": ns("lunch")},
          "はやしは水曜休み。水曜は表参道で焼き牡蠣や揚げもみじを食べ歩きに。",
          "Hayashi is closed on Wednesdays; on Wednesdays, graze along Omotesando instead."),
    ]
    if C is LATE:
        hints.append(h("kaeri", {"none": ns("yuugure")},
                       "夕暮れを待たないなら、16:40〜17:10ごろのフェリーで。宮島口17:33・17:49発のJRで広島18:02・18:19着。",
                       "Not waiting for dusk? Take a ferry between about 16:40 and 17:10, then JR from Miyajimaguchi at 17:33 or 17:49 (Hiroshima 18:02 or 18:19)."))
    else:
        hints.append(h("kaeri", {"any": ns("yuugure")},
                       "夕暮れまで残る日は、帰りは18:10か18:25のフェリー、宮島口18:32・18:47発のJRで広島19:01・19:15着。",
                       "If you stay for dusk, take the 18:10 or 18:25 ferry and JR from Miyajimaguchi at 18:32 or 18:47 (Hiroshima 19:01 or 19:15)."))
    data = {
        "id": "miyajima", "course": C["course"],
        "_note": "宮島の1日（広島から。miyajima/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（2023-08〜2026-02）と、五重塔・千畳閣・お昼・紅葉谷・弥山・大聖院・町家通り・あなごめしは Wikimedia Commons（一覧は scripts/miyajima_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_miyajima_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 2, "last": N["machiya"]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。宮島口とフェリー、帰りのフェリーは自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": "../images/miyajima/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
