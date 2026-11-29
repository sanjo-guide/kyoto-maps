#!/usr/bin/env python3
"""松山・道後の1日（matsuyama）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_matsuyama_data.py   （そのあと python3 scripts/sync_matsuyama.py）
- data/routes/matsuyama.json        … late ＝9時ごろに出発。大街道9:00→ロープウェイ・リフト→松山城→丸水（宇和島鯛めし）→10 FACTORY→萬翠荘
                                       →路面電車で道後→伊佐爾波神社→石手寺→道後温泉本館（16時ごろ）→夜の道後（18:00の刻太鼓・晩ごはん）→飛鳥乃湯泉／椿の湯→最終の路面電車
- data/routes/matsuyama-early.json  … early＝朝6時の本館から。6:00の刻太鼓で開く本館→伊佐爾波神社→ホテルで朝ごはん→（土日祝は9:19の坊っちゃん列車）
                                       →松山城→丸水→10 FACTORY→萬翠荘→石手寺→飛鳥乃湯泉でひと休み→夜の道後
  （どちらも「選んで回る」で開く。大街道・道後温泉駅・夜の道後は自動で入る）
- 起点は松山のホテル（街なか＝JR松山駅〜松山市駅〜大街道、または道後）。2026-11-29 のオーナーの指示で「松山を拠点に高知・高松へ日帰り」はしない。
  高知・高松はそれぞれ別のマップ（別の担当が作る）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → コースごとの時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- 路面電車の時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ（平日と土曜は同じ時刻だった）。坊っちゃん列車は伊予鉄の公式サイト
- 写真：オーナーの写真は images/matsuyama/<スポットのid>-<番号>.jpg（写真アプリから。2025-09-10・11、2026-02-15）。
  萬翠荘・伊佐爾波神社・石手寺・飛鳥乃湯泉と椿の湯・坊っちゃん列車は Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/matsuyama_web_photos.json）。
  オーナーが行った場所（松山城・丸水・10 FACTORY・本館・道後温泉駅）の文章は四国のページ（shikoku/js/data.js）の一人称を生かしている（行った回数は書かない）
- タトゥー：道後温泉の3館（本館・飛鳥乃湯泉・椿の湯）の公式サイトには、入れ墨・タトゥーの決まりが書かれていない（2026-11-29 確認）。要確認と書き、
  ほかの人と湯船を分けられる飛鳥乃湯泉の2階特別浴室（家族風呂、要予約）を案内している
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "matsuyama"
IMG = f"{R}/images/{ID}"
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
    """確かめた乗換案内（Yahoo!路線情報）の検索結果のURL。day は '2026-12-03' の形。kind: d=出発 l=終電"""
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": {"d": 1, "l": 2, "a": 4}[kind],
         "ticket": "ic", "expkind": 1, "shin": 1, "ex": 1, "hb": 1, "al": 1, "lb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/{ID}_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    okaido=own("okaido", 4),
    ropeway=own("ropeway", 5),
    castle=own("castle", 9),
    gansui=own("gansui", 6),
    tenfactory=own("tenfactory", 4),
    bansuiso=W("bansuiso"),
    dogost=own("dogost", 2) + W("dogost")[:1] + ["dogost-5.jpg"] + W("dogost")[1:] + ["dogost-3.jpg", "dogost-4.jpg", "dogost-6.jpg"],
    isaniwa=W("isaniwa"),
    ishiteji=W("ishiteji"),
    honkan=own("honkan", 5),
    asuka=W("asuka"),
    haikara=own("haikara", 6),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
MS = "https://matsuyama-sightseeing.com/spot"
U = dict(
    castle_guide="https://www.matsuyamajo.jp/guide/", castle_qa="https://www.matsuyamajo.jp/guide/qa.html",
    castle_access="https://www.matsuyamajo.jp/guide/access.html", castle_walk="https://www.matsuyamajo.jp/guide/walking.html",
    castle_en="https://www.matsuyamajo.jp/en/",
    ms_ropeway=f"{MS}/119-2/", ms_bansuiso=f"{MS}/6-2/", ms_dogost=f"{MS}/16-2/", ms_isaniwa=f"{MS}/55-2/", ms_ishiteji=f"{MS}/31-2/",
    ms_honkan=f"{MS}/12-2/", ms_sora=f"{MS}/118-2/", ms_hojoen=f"{MS}/152-2/", ms_karakuri=f"{MS}/14-2/", ms_tsubaki=f"{MS}/15-2/",
    ms_yuzuki=f"{MS}/18-2/", ms_okaido=f"{MS}/8-2/", ms_ropewaygai=f"{MS}/4-2/", ms_en="https://matsuyama-sightseeing.com/en/",
    gansui="https://gansui.jp/",
    tenf="https://www.10-factory.com/view/company",
    bansuiso="https://www.bansuisou.org/", sakanoue="https://www.sakanouenokumomuseum.jp/guide/open/",
    dogo="https://dogo.jp/", dogo_en="https://dogo.jp/en", honkan="https://dogo.jp/onsen/honkan", asuka="https://dogo.jp/onsen/asuka",
    tsubaki="https://dogo.jp/onsen/tsubaki", dogo_faq="https://dogo.jp/faq", dogo_howto="https://dogo.jp/howto",
    dogo_manners="https://dogo.jp/manners", dogo_clean="https://dogo.jp/news/4470.html", dogo_yoyaku="https://dogo-yoyaku.rsvsys.jp",
    toki_pdf="https://www.city.matsuyama.ehime.jp/kanko/kankoguide/kankomeisho/dogoonsen/others/himitsu.files/01dogohonkan.pdf",
    botchan="https://www.iyotetsu.co.jp/botchan/", iyo_ticket="https://www.iyotetsu.co.jp/railbus/ticket/",
    iyo_1day="https://www.iyotetsu.co.jp/railbus/ticket/1day_lim.html", iyo_time="https://www.iyotetsu.co.jp/railbus/timetable/",
    iyo_en="https://www.iyotetsu.co.jp/en/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s3912.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s3906.html",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("大街道→道後温泉 始発（平日）", q("大街道", "道後温泉", D1, "05:30"), "大街道6:26（5系統）→道後温泉6:38、6:36→6:48、6:54→7:06。230円（IC）"),
    ("大街道→道後温泉 始発（土曜）", q("大街道", "道後温泉", D2, "05:30"), "平日と同じ 6:26→6:38"),
    ("松山市駅→道後温泉 始発（平日）", q("松山市駅", "道後温泉", D1, "05:30"), "松山市駅6:28（3系統）→大街道6:36→道後温泉6:48"),
    ("道後温泉→大街道 朝（平日・土曜）", q("道後温泉", "大街道", D1, "09:00"), "9:03→9:14、9:14→9:25（11分）。12/5（土）も同じ"),
    ("大街道→道後温泉 昼（平日・土曜）", q("大街道", "道後温泉", D1, "13:25"), "13:35→13:47、13:39→13:51、13:47→13:59、13:54→14:06（12分）。12/5（土）も同じ"),
    ("道後温泉→大街道 最終（平日）", q("道後温泉", "大街道", D1, "23:30", "l"), "最終 22:00（5系統 JR松山駅前行き）→大街道22:11。松山市駅行きの最終21:50（3系統）→大街道22:01"),
    ("道後温泉→大街道 最終（土曜）", q("道後温泉", "大街道", D2, "23:30", "l"), "平日と同じ 22:00、21:50"),
    ("道後温泉→JR松山駅前 最終（平日）", q("道後温泉", "JR松山駅前", D1, "23:30", "l"), "22:00→JR松山駅前22:24（乗り換えなし）"),
    ("道後温泉→石手寺前", q("道後温泉", "石手寺前", D1, "13:30"), "徒歩15分・1.2km。伊予鉄バス（松山空港線）道後温泉駅前13:39発もある（250円）"),
    ("伊予鉄 乗車券・割引", U["iyo_ticket"], "電車・バス全線で全国交通系ICカード可。ICカード・みきゃんアプリで払うと20円引き（市内電車 250円→230円）"),
    ("伊予鉄 市内電車・リムジンバス1Dayチケット", U["iyo_1day"], "デジタル乗車券のみ（紙なし）、大人2,300円。市内電車全線（坊っちゃん列車除く）と空港・観光港リムジンバス"),
    ("伊予鉄 坊っちゃん列車", U["botchan"], "土・日・祝日のみ運行、12/30〜1/3運休。1乗車 大人1,300円・小児650円。全国相互利用の交通系IC可。定員最大36名、予約なし。"
     "道後温泉発の当日便は道後チケットカウンターで8:30から整理券（9:19・10:48・13:19・14:59発）。道後温泉9:19→大街道9:30→松山市駅9:39、13:19・14:59も同じ。"
     "松山市駅10:04→大街道10:12→道後温泉10:24、14:04・15:44も同じ。道後温泉10:48→大街道11:00→JR松山駅前11:13→古町11:17、古町11:47→道後温泉12:21。南堀端・上一万は降車のみ"),
    ("松山城 観覧ガイド（営業時間・料金）", U["castle_guide"], "天守・二之丸 9:00〜17:00（8月17:30、12〜1月16:30、天守入場は30分前まで）、12月第3水曜休み。ロープウェイ8:30〜17:30（8月18:00、12〜1月17:00）、"
     "リフト8:30〜17:00（雨天運休）。天守520円・小学生160円。ロープウェイ・リフト往復520円・片道270円（共通券）、リフトは小学生から。長者ヶ平はキャッシュレス非対応。二之丸史跡庭園200円。"
     "東雲口駅舎から天守のきっぷ売り場まで約30分"),
    ("松山城 よくある質問", U["castle_qa"], "天守内にエレベーター・トイレなし（トイレは本丸広場売店横と長者ヶ平駅西側）。天守を見るなら通常16時（8月16:30、12・1月15:30）の便に。"
     "ロープウェイ往復で天守に入って一般的に1時間30分程度。登城太鼓は土日祝の朝、天守開門に合わせて。コインロッカーは東雲口駅舎、1回200円。駅舎1階に年中無休の観光案内所"),
    ("松山城 アクセス", U["castle_access"], "ロープウェイは10分毎、長者ヶ平から天守入口まで徒歩10分。県庁裏・黒門口登城道から本丸広場まで徒歩約25分。黒門口から二之丸史跡庭園は約10分"),
    ("松山城山ロープウェイ（松山市公式観光サイト）", U["ms_ropeway"], "東雲口から長者ヶ平まで約3分、10分間隔。リフトは約6分。大街道電停から徒歩約5分"),
    ("丸水（公式）", U["gansui"], "本店 大街道3-7-8、昼11:00〜15:00（L.O.14:30）、夜17:00〜20:30（L.O.20:00）、無休（不定休）。道後店 道後商店街アーケード内、昼11:00〜15:00、夜17:00〜21:00（L.O.20:30）、水曜休み。"
     "予約は受けない、来た順。鯛が完売したら閉店"),
    ("10 FACTORY（公式オンラインショップの会社概要）", U["tenf"], "松山本店 大街道3-2-25 9:30〜19:00（L.O.18:00）無休。道後店 道後湯之町12-34 9:00〜21:00（L.O.20:00）無休"),
    ("萬翠荘（公式）", U["bansuiso"], "9:00〜18:00、月曜休み（祝日は開館）、大人400円・小人200円。1階の展覧会・コンサートは別料金の場合あり。大街道電停から徒歩約5分"),
    ("萬翠荘（松山市公式観光サイト）", U["ms_bansuiso"], "1922年に久松定謨伯爵が別邸として建設したフランス・ルネサンス様式の洋館。国の重要文化財"),
    ("坂の上の雲ミュージアム（公式）", U["sakanoue"], "9:00〜18:30（入館18:00まで）、原則月曜休み、毎年2〜3月に展示替えの休館期間。展示室500円、2階フロアは無料"),
    ("道後温泉本館（公式）", U["honkan"], "神の湯階下 700円・6:00〜23:00（札止22:30）・60分。神の湯二階席1,300円・霊の湯二階席2,000円（6:00〜22:00、札止21:00）。霊の湯三階個室2,500円（札止20:30）。"
     "貸切室にお風呂はない。又新殿観覧500円（9:00〜17:00）。平成31年1月から令和6年12月20日まで保存修理。3館周湯チケット大人1,440円（販売日と翌日の2日間）。貸タオル110円・貸バスタオル320円。"
     "支払いはクレジットカード・交通系IC・QRコードなど"),
    ("道後温泉 よくある質問", U["dogo_faq"], "3館とも毎年12月に大掃除で1日臨時休館。入浴着は傷あとをおおう専用のものだけ可（水着・下着は不可）。持ち込みの飲食は不可。神の湯にタオルの備え付けなし。"
     "椿の湯はシャンプー等なし、ドライヤー3分10円。入れ墨・タトゥーについての記載はなし"),
    ("道後温泉 本館の大掃除（2026年）", U["dogo_clean"], "本館は年に1回休館して大掃除。見学会は2026年12月1日（火）10:00〜11:00"),
    ("道後温泉 ご利用の手引き", U["dogo_howto"], "待ち時間があるときは呼び出しシステムで整理券、電話の呼び出しから15分以内に来館（来ないと取り消し）"),
    ("道後温泉 入浴マナー", U["dogo_manners"], "脱衣室・浴室での撮影禁止、タオルを湯船に入れない、水着不可など。入れ墨・タトゥーの記載はなし"),
    ("飛鳥乃湯泉（公式）", U["asuka"], "1階浴室610円（6:00〜23:00、札止22:30）、2階大広間1,280円・2階個室1,690円（6:00〜22:00、札止21:00）、2階特別浴室 1組2,040円＋大人1,690円（札止20:30、要予約、2時間前まで）。"
     "利用時間90分。1階浴室にボディソープ・シャンプー・ドライヤー。靴箱に100円（返却式）"),
    ("椿の湯（公式）", U["tsubaki"], "大人500円・小人200円、6:30〜23:00（札止22:30）、1時間以内。シャンプー・リンス・ボディソープなし、ロッカー10円・ドライヤー3分10円。本館と同じ源泉かけ流し"),
    ("刻太鼓（松山市の資料）", U["toki_pdf"], "午前6時に6回、正午に12回、午後6時に6回。朝6時の刻太鼓を合図に本館が営業を始める。明治27年から続く"),
    ("道後温泉 空の散歩道（松山市公式観光サイト）", U["ms_sora"], "本館の南側の冠山。足湯6:00〜21:00、無料、12月に1日臨時休業"),
    ("道後放生園・坊っちゃんカラクリ時計（松山市公式観光サイト）", U["ms_hojoen"], "足湯6:00〜23:00、カラクリ時計は8:00〜22:00の1時間ごと（土日祝日等は30分ごと）、無料"),
    ("道後温泉駅（松山市公式観光サイト）", U["ms_dogost"], "1911年の旧駅舎を復元。坊っちゃん列車の終着駅で方向転換が見られる"),
    ("伊佐爾波神社（松山市公式観光サイト）", U["ms_isaniwa"], "1667年竣工の社殿、日本三大八幡造りの1つ、1967年国の重要文化財。朱印受付9:00〜17:00。道後温泉駅から徒歩約5分"),
    ("石手寺（松山市公式観光サイト）", U["ms_ishiteji"], "四国八十八箇所第51番札所。1318年建立の二王門は国宝、本堂・三重塔・鐘楼など重要文化財が6つ。衛門三郎ゆかり。門前で名物のおやき。時間・料金の記載なし"),
    ("日の入り（松山）12月", U["sun_dec"], "12/1 日の出6:55・日の入り17:00、12/15 7:06・17:02"),
    ("日の入り（松山）6月", U["sun_jun"], "6/1 19:14、6/15 19:21"),
]]

TRAM = link("timetable", "伊予鉄 時刻表", "Iyotetsu timetables", U["iyo_time"], U["iyo_en"])
DOGO = link("official", "道後温泉（公式・待ち時間）", "Dogo Onsen (official, live waiting times)", U["dogo"], U["dogo_en"])

TATTOO_JA = ("入れ墨・タトゥー：道後温泉の公式サイト（よくある質問・入浴マナー）には、入れ墨やタトゥーについての決まりが書かれていません（2026年11月29日確認、要確認）。"
             "気になる人は行く前に電話で（本館 089-921-5141、日本語）。人と湯船を分けたいなら、飛鳥乃湯泉の2階特別浴室（家族風呂、要予約）があります。"
             "なお、入浴着は手術の傷あとをおおう専用のものだけ認められていて、水着やTシャツでは入れません。")
TATTOO_EN = ("Tattoos: the official Dogo Onsen website (FAQ and bathing rules) says nothing about tattoos either way (checked 29 Nov 2026; please check). "
             "If it matters to you, phone before you go (Honkan 089-921-5141, Japanese). For a bath away from other people, Asuka-no-Yu has private family baths upstairs (booking needed). "
             "Bathing wear is allowed only in the form of special covers for surgical scars; swimsuits and T-shirts are not.")

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_CASTLE_2026 = notice(
    "12月16日（水）は天守が休み", "Castle keep closed Wed 16 December",
    "松山城の天守と二之丸史跡庭園は、毎年12月の第3水曜日が大掃除で休みです（2026年は12月16日）。ロープウェイ・リフトと本丸広場は動いています。",
    "Matsuyama Castle’s keep and the Ninomaru garden close on the third Wednesday of December for cleaning (16 December in 2026). The ropeway, chairlift and the castle grounds stay open.",
    U["castle_guide"], start="2026-12-01", to="2026-12-16")
N_CASTLE_2027 = notice(
    "12月15日（水）は天守が休み", "Castle keep closed Wed 15 December",
    "松山城の天守と二之丸史跡庭園は、毎年12月の第3水曜日が大掃除で休みです（2027年は12月15日）。",
    "Matsuyama Castle’s keep and the Ninomaru garden close on the third Wednesday of December for cleaning (15 December in 2027).",
    U["castle_guide"], start="2027-12-01", to="2027-12-15")
N_CLEAN = notice(
    "12月に1日、大掃除で休館", "Closed one day in December for cleaning",
    "道後温泉の3館（本館・飛鳥乃湯泉・椿の湯）は、毎年12月に大掃除で1日休館します。2026年の本館の大掃除は12月1日（火）。飛鳥乃湯泉・椿の湯の日は公式サイトで確かめてください。",
    "The three Dogo Onsen bathhouses (Honkan, Asuka-no-Yu and Tsubaki-no-Yu) each close for one day in December for cleaning. In 2026 the Honkan’s cleaning day is Tuesday 1 December; check the official site for the other two.",
    U["dogo_clean"], start="2026-11-29", to="2026-12-31")
N_BOTCHAN_NY = notice(
    "坊っちゃん列車は12月30日〜1月3日運休", "No Botchan train 30 Dec–3 Jan",
    "坊っちゃん列車は土日祝だけの運転で、年末年始（12月30日〜1月3日）は土日祝でも走りません。ふつうの路面電車は動いています。",
    "The Botchan steam-style train runs only at weekends and on holidays, and not at all from 30 December to 3 January. Ordinary streetcars keep running.",
    U["botchan"], start="2026-12-20", to="2027-01-03")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    okaido=dict(
        name=T("大街道（おおかいどう）", "Okaido"), kind=T("路面電車の電停・アーケード", "Streetcar stop and shopping arcade"),
        blurb=T("松山いちばんのアーケード街の入口。電停の北に延びるロープウェイ街を5分歩くと、松山城のロープウェイ乗り場です。",
                "The mouth of Matsuyama’s main covered shopping street. Walk 5 minutes up Ropeway-gai, the street running north from the stop, to the castle ropeway."),
        lat=33.84121, lng=132.77047,
        body=T("・伊予鉄の路面電車（市内電車）は1回230円（交通系ICカード）、現金だと250円。Suica・ICOCAなど全国の交通系ICカードがそのまま使えます。\n"
               "・大街道から道後温泉まで12分、10分おきくらいに出ています。JR松山駅前からは13分、松山市駅（伊予鉄）からは8分。\n"
               "・1日乗り放題は、市内電車と空港リムジンバスがセットのデジタル乗車券（2,300円）だけです。この地図のように市内を回るだけなら、ICカードで1回ずつ払うほうが安くすみます。\n"
               "・松山へは、京都から新幹線で岡山へ、特急しおかぜに乗りかえて約4時間。",
               "• Iyotetsu streetcars cost ¥230 a ride with an IC card (¥250 in cash). Suica, ICOCA and other Japanese transit IC cards all work.\n"
               "• Okaido to Dogo Onsen takes 12 minutes, with a tram about every 10 minutes. JR Matsuyama Station is 13 minutes away and Matsuyama-shi Station (Iyotetsu) 8.\n"
               "• The only all-day pass is a digital ticket bundled with the airport limousine bus (¥2,300). For a day like this one, paying each ride by IC card is cheaper.\n"
               "• From Kyoto, Matsuyama is about 4 hours: shinkansen to Okayama, then the Shiokaze limited express."),
        gmaps=[gm("大街道電停", "Okaido streetcar stop", 33.84121, 132.77047, "大街道 電停 松山")],
        links=[TRAM, link("official", "伊予鉄 乗車券・ICカード", "Iyotetsu fares and IC cards", U["iyo_ticket"], U["iyo_en"])],
        rows=[row("fee", "市内電車 1回230円（ICカード）・現金250円", "Streetcar ¥230 a ride by IC card, ¥250 cash"),
              row("train", "大街道→道後温泉 12分（10分おきくらい）", "Okaido → Dogo Onsen 12 min, about every 10 min")],
        tip=T("路面電車の時刻は、乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました（平日と土曜は同じ時刻）。運賃とICカードは伊予鉄の公式サイト。",
              "Streetcar times checked in a route planner for 3 and 5 December 2026 (weekday and Saturday were the same). Fares and IC cards from Iyotetsu’s website.")),

    ropeway=dict(
        name=T("ロープウェイとリフト（東雲口駅）", "Ropeway and chairlift (Shinonomeguchi)"), kind=T("ロープウェイ・1人乗りリフト", "Ropeway and single chairlift"),
        blurb=T("ロープウェイと、屋根のない1人乗りのリフトが並んで山を上ります。同じきっぷでどちらにも乗れて、リフトは約6分の空中散歩。",
                "A ropeway and an open single-seat chairlift climb the hill side by side. One ticket covers both; the chairlift is a 6-minute ride over the trees."),
        lat=33.84453, lng=132.77211,
        body=T("・きっぷは駅舎1階の自動券売機で。往復520円、片道270円で、ロープウェイとリフトのどちらにも乗れます（リフトは小学生から）。帰りに歩いて下りるなら片道券を。\n"
               "・ロープウェイは約3分、10分おき。8:30〜17:30（8月は18:00、12〜1月は17:00まで）。リフトは8:30〜17:00で、雨の日は止まります。\n"
               "・リフトは木々の間を足をぶらぶらさせて上り、帰りは松山の街を見下ろしながら下ります。荷物が多い日と雨の日はロープウェイで。\n"
               "・駅舎1階に観光案内所（年中無休）と、コインロッカー（1回200円）。キャスター付きのかばんは天守に持ち込めないので、ここに預けます。\n"
               "・山の上の駅（長者ヶ平、ちょうじゃがなる）から天守の入口まで歩いて10分。山の上できっぷを買うときは現金だけです。",
               "• Buy tickets from the machines on the ground floor: ¥520 return or ¥270 one way, valid on either the ropeway or the chairlift (chairlift from age 6). Buy one way if you plan to walk down.\n"
               "• The ropeway takes about 3 minutes and runs every 10 minutes, 8:30–17:30 (until 18:00 in August, 17:00 in December–January). The chairlift runs 8:30–17:00 and stops in rain.\n"
               "• On the chairlift your feet dangle over the trees on the way up, and the city opens out below you on the way down. On rainy days or with bags, take the ropeway.\n"
               "• There is a tourist information desk (open every day) and coin lockers (¥200) on the ground floor. Wheeled cases are not allowed in the keep, so leave them here.\n"
               "• From the top station (Chojagnaru) it is 10 minutes’ walk to the keep. Tickets bought at the top are cash only."),
        gmaps=[gm("松山城ロープウェイ 東雲口駅舎", "Matsuyama Castle Ropeway (Shinonomeguchi)", 33.84453, 132.77211, "松山城ロープウェイ 東雲口駅舎")],
        links=[link("official", "松山城 営業時間・料金", "Matsuyama Castle hours and fees", U["castle_guide"], U["castle_en"])],
        rows=[row("hours", "ロープウェイ 8:30〜17:30（8月は18:00、12〜1月は17:00まで）、リフト 8:30〜17:00（雨の日は運休）",
                  "Ropeway 8:30–17:30 (Aug to 18:00, Dec–Jan to 17:00); chairlift 8:30–17:00 (not in rain)"),
              row("fee", "往復520円・片道270円（ロープウェイ・リフト共通）", "¥520 return, ¥270 one way (ropeway or chairlift)")],
        tip=T("2026年11月29日に松山城の公式サイト（営業時間・料金、よくある質問）と松山市の公式観光サイトで確認しました。",
              "Checked on Matsuyama Castle’s official site (hours, fees, FAQ) and the Matsuyama city tourism site on 29 Nov 2026.")),

    castle=dict(
        name=T("松山城（まつやまじょう）", "Matsuyama Castle"), kind=T("城（天守は国の重要文化財）", "Castle (the keep is an Important Cultural Property)"),
        blurb=T("街の真ん中の山の上、高い石垣の上に江戸時代から残る天守。最上階から松山の街と瀬戸内海が見渡せます。",
                "An Edo-period keep on towering stone walls, on a hill right in the middle of town. From the top floor you look across the city to the Seto Inland Sea."),
        lat=33.845651, lng=132.765746,
        body=T("・勝山（かつやま、標高132m）の上に本丸があります。天守は、江戸時代までに建てられて今も残る全国12の天守のひとつです。\n"
               "・長者ヶ平から石垣の間の坂を上り、門をいくつもくぐると、白壁と黒い板の天守と櫓が重なって見えてきます。いちばんの写真は、本丸広場から天守を見上げる角度。\n"
               "・天守の中は急な木の階段で、エレベーターとトイレはありません（トイレは本丸広場の売店の横と、長者ヶ平の駅の西側）。\n"
               "・ロープウェイの往復を入れて1時間30分ほど、と公式サイトにあります。土日祝の朝は、9:00の開門に合わせて登城太鼓が鳴ります。\n"
               "・2月ごろは天守の前で梅が咲きます（写真の梅は2026年2月）。\n"
               "・帰りを歩くなら、登り石垣が見られる県庁裏登城道で萬翠荘のほうへ（本丸から25分ほど）。二之丸史跡庭園（200円）へは黒門口登城道で。",
               "• The main enclosure sits on top of Mt Katsuyama (132 m). The keep is one of only 12 in Japan that were built by the end of the Edo period and still stand.\n"
               "• From the top station you climb between stone walls and through gate after gate until the white-and-black keep and turrets stack up in front of you. The classic shot is looking up at the keep from the main courtyard.\n"
               "• Inside the keep the wooden stairs are steep, and there is no lift and no toilet (toilets are by the shop in the courtyard and west of the top station).\n"
               "• The castle suggests about 1½ hours including the ropeway. On weekend and holiday mornings a drum is beaten when the keep opens at 9:00.\n"
               "• Around February plum trees flower in front of the keep (the plum photo is from February 2026).\n"
               "• To walk down, the Kenchō-ura path passes the climbing stone walls and comes out near Bansuiso (about 25 minutes). The Kuromon-guchi path leads to the Ninomaru garden (¥200)."),
        gmaps=[gm("松山城 天守", "Matsuyama Castle keep", 33.845651, 132.765746, "松山城 天守")],
        links=[link("official", "松山城 観覧ガイド", "Matsuyama Castle visitor guide", U["castle_guide"], U["castle_en"]),
               link("info", "登城道とウォーキングコース", "Walking paths up and down", U["castle_walk"])],
        rows=[row("hours", "天守 9:00〜17:00（8月は17:30、12〜1月は16:30まで。入場は30分前まで）", "Keep 9:00–17:00 (Aug to 17:30, Dec–Jan to 16:30; last entry 30 min before)"),
              row("closed", "天守と二之丸史跡庭園は12月の第3水曜日が休み", "Keep and Ninomaru garden closed the third Wednesday of December"),
              row("fee", "天守 大人520円・小学生160円（本丸広場は無料）", "Keep ¥520 adults, ¥160 children (castle grounds free)")],
        tip=T("2026年11月29日に松山城の公式サイト（観覧ガイド・よくある質問・アクセス・ウォーキングコース）で確認しました。",
              "Checked on Matsuyama Castle’s official site (visitor guide, FAQ, access, walking paths) on 29 Nov 2026.")),

    gansui=dict(
        name=T("丸水 本店（宇和島鯛めし）", "Gansui main shop (Uwajima tai-meshi)"), kind=T("宇和島鯛めしの店", "Sea bream rice restaurant"),
        blurb=T("ロープウェイ乗り場のすぐ前。鯛のお刺身を卵入りのたれにからめて、ごはんにのせて食べる愛媛の郷土料理です。",
                "Right by the ropeway station. Uwajima-style tai-meshi, a local Ehime dish: sea bream sashimi dipped in an egg sauce and eaten over rice."),
        caution=T("予約はできず、来た順。鯛がなくなると閉店します", "No bookings, first come first served. Closes when the sea bream runs out"),
        lat=33.84413, lng=132.77185,
        body=T("・2025年9月のお昼に行きました。鯛がたっぷりで、さっぱりとおいしかったです。\n"
               "・昼11:00〜15:00（ラストオーダー14:30）、夜17:00〜20:30（ラストオーダー20:00）。休みは不定休。\n"
               "・道後商店街の中に道後店もあります（昼11:00〜15:00、夜17:00〜21:00・ラストオーダー20:30、水曜休み）。",
               "• I went for lunch in September 2025. Plenty of sea bream, fresh and clean-tasting.\n"
               "• Lunch 11:00–15:00 (last order 14:30), dinner 17:00–20:30 (last order 20:00). Closes on irregular days.\n"
               "• There is also a Dogo branch in the Dogo shopping arcade (11:00–15:00 and 17:00–21:00, last order 20:30; closed Wednesdays)."),
        gmaps=[gm("丸水 本店", "Gansui main shop", 33.84413, 132.77185, "宇和島鯛めし 丸水 本店 松山")],
        links=[link("official", "丸水 公式サイト", "Gansui (official, Japanese)", U["gansui"])],
        rows=[row("hours", "昼11:00〜15:00（L.O.14:30）、夜17:00〜20:30（L.O.20:00）", "11:00–15:00 (LO 14:30), 17:00–20:30 (LO 20:00)"),
              row("closed", "不定休", "Irregular closing days")],
        tip=T("営業時間は2026年11月29日に丸水の公式サイトで確認しました。支払い方法は公式サイトに書かれていません（要確認）。",
              "Hours checked on Gansui’s official site on 29 Nov 2026. Payment methods are not listed there (please check).")),

    tenfactory=dict(
        name=T("10 FACTORY 松山本店（みかんジュース）", "10 FACTORY Matsuyama (mandarin juice)"), kind=T("みかんの専門店", "Mandarin specialist"),
        blurb=T("愛媛のみかんの専門店。品種のちがうみかんジュースを3種類、飲み比べることができます。",
                "A shop devoted to Ehime mandarins, where you can try three kinds of mandarin juice side by side."),
        lat=33.84250, lng=132.77040,
        body=T("・同じみかんでも、甘さや香りがこんなにちがうのかと驚きます。\n"
               "・9:30〜19:00（ラストオーダー18:00）、休みなし。道後店（9:00〜21:00、ラストオーダー20:00）もあるので、夜の道後で寄ってもいいです。",
               "• It’s surprising how different the sweetness and aroma of each variety are.\n"
               "• Open 9:30–19:00 (last order 18:00), every day. The Dogo shop (9:00–21:00, last order 20:00) is another chance in the evening."),
        gmaps=[gm("10 FACTORY 松山本店", "10 FACTORY Matsuyama", 33.84250, 132.77040, "10 FACTORY 松山本店")],
        links=[link("official", "10 FACTORY 店舗一覧", "10 FACTORY shops (Japanese)", U["tenf"])],
        rows=[row("hours", "9:30〜19:00（L.O.18:00）、休みなし", "9:30–19:00 (LO 18:00), open daily")],
        tip=T("営業時間は2026年11月29日に10 FACTORY 公式オンラインショップの会社概要（店舗一覧）で確認しました。",
              "Hours checked on the shop list of 10 FACTORY’s official online store on 29 Nov 2026.")),

    bansuiso=dict(
        name=T("萬翠荘（ばんすいそう）", "Bansuiso"), kind=T("洋館（国の重要文化財）", "Western-style villa (Important Cultural Property)"),
        blurb=T("城山の南の木立の中に立つ、1922年のフランス風の洋館。旧松山藩主の子孫・久松定謨（ひさまつ さだこと）伯爵の別邸でした。",
                "A French-style villa from 1922 among the trees south of the castle hill, built as the second home of Count Hisamatsu Sadakoto, a descendant of the lords of Matsuyama."),
        lat=33.84247, lng=132.76820,
        body=T("・中に入ると、ステンドグラスの窓がある階段と、シャンデリアの下がる広間。建物そのものが見どころです。\n"
               "・1階は展覧会やコンサートの会場になっていて、別に料金がかかることがあります。\n"
               "・すぐ下に坂の上の雲ミュージアム（9:00〜18:30、入館18:00まで、月曜休み、展示室500円。2階のフロアは無料）。\n"
               "・松山城から県庁裏登城道を歩いて下りると、このあたりに出ます。",
               "• Inside are a staircase with a stained-glass window and a hall hung with chandeliers. The building itself is the reason to come.\n"
               "• The ground floor is used for exhibitions and concerts, which can cost extra.\n"
               "• Just below is the Saka no Ue no Kumo Museum (9:00–18:30, last entry 18:00, closed Mondays; exhibition rooms ¥500, the 2nd floor is free).\n"
               "• The Kenchō-ura path down from the castle comes out near here."),
        gmaps=[gm("萬翠荘", "Bansuiso", 33.84247, 132.76820, "萬翠荘")],
        links=[link("official", "萬翠荘 公式サイト", "Bansuiso (official, Japanese)", U["bansuiso"]),
               link("official", "坂の上の雲ミュージアム", "Saka no Ue no Kumo Museum", U["sakanoue"])],
        rows=[row("hours", "9:00〜18:00（イベントで変わることあり）", "9:00–18:00 (can change for events)"),
              row("closed", "月曜（祝日は開館）", "Mondays (open on holidays)"),
              row("fee", "大人400円・小人200円", "¥400 adults, ¥200 children")],
        tip=T("2026年11月29日に萬翠荘・坂の上の雲ミュージアムの公式サイトと松山市の公式観光サイトで確認しました。",
              "Checked on the official sites of Bansuiso and the Saka no Ue no Kumo Museum and the Matsuyama city tourism site on 29 Nov 2026.")),

    dogost=dict(
        name=T("道後温泉駅と坊っちゃん列車", "Dogo Onsen Station and the Botchan train"), kind=T("路面電車の終点・からくり時計", "Streetcar terminus and clock tower"),
        blurb=T("1911年の駅舎を再現した、路面電車の終点。土日祝は蒸気機関車の形をした坊っちゃん列車が出入りし、駅の奥で向きを変えるところが見られます。",
                "The end of the streetcar line, in a copy of the 1911 station building. At weekends the steam-style Botchan train comes and goes, and you can watch it being turned round at the back of the station."),
        lat=33.85043, lng=132.78508,
        body=T("・道後温泉本館まで、屋根つきの道後商店街（道後ハイカラ通り）を歩いて3〜5分。\n"
               "・駅前の放生園に、坊っちゃんカラクリ時計（8:00〜22:00の1時間ごと、土日祝などは30分ごと）と無料の足湯（6:00〜23:00）。\n"
               "・坊っちゃん列車は土日祝だけ。1回1,300円（子ども650円）で、交通系ICカードも使えます。道後温泉発は9:19・13:19・14:59（大街道まで11分、松山市駅行き）と10:48（JR松山駅前・古町行き）。"
               "松山市駅発10:04・14:04・15:44（大街道8分後）が道後温泉行き。\n"
               "・道後温泉から乗る便は、駅前の道後チケットカウンターで8:30から整理券が出ます。予約はなく、定員は最大36人。路面電車の1日券では乗れません。\n"
               "・明治の蒸気機関車を復元したもので、今はディーゼルで走り、煙に見えるのは蒸気です。",
               "• It’s a 3–5 minute walk to Dogo Onsen Honkan through the covered Dogo shopping street (Dogo Haikara-dori).\n"
               "• In the square in front are the Botchan Karakuri Clock (every hour 8:00–22:00, every 30 minutes at weekends and on holidays) and a free footbath (6:00–23:00).\n"
               "• The Botchan train runs only at weekends and on holidays: ¥1,300 a ride (¥650 children), IC cards accepted. From Dogo Onsen it leaves at 9:19, 13:19 and 14:59 (for Matsuyama-shi; 11 minutes to Okaido) and 10:48 (for JR Matsuyama Station and Komachi). "
               "To Dogo Onsen it leaves Matsuyama-shi at 10:04, 14:04 and 15:44 (Okaido 8 minutes later).\n"
               "• For departures from Dogo Onsen, numbered tickets are handed out from 8:30 at the Dogo ticket counter in front of the station. No bookings; up to 36 passengers. Streetcar day passes are not valid.\n"
               "• It’s a reproduction of a Meiji-era steam locomotive; it runs on diesel, and the “smoke” is steam."),
        gmaps=[gm("道後温泉駅", "Dogo Onsen Station", 33.85043, 132.78508, "道後温泉駅 伊予鉄")],
        links=[link("official", "伊予鉄 坊っちゃん列車", "Iyotetsu: Botchan train", U["botchan"], U["iyo_en"]), TRAM],
        rows=[row("fee", "坊っちゃん列車 1,300円（土日祝のみ）／路面電車 230円（IC）", "Botchan train ¥1,300 (weekends and holidays) / streetcar ¥230 (IC)"),
              row("train", "道後温泉→大街道 11分、大街道→道後温泉 12分（10分おきくらい）", "Dogo Onsen → Okaido 11 min, Okaido → Dogo Onsen 12 min (about every 10 min)")],
        notices=[N_BOTCHAN_NY],
        tip=T("坊っちゃん列車は2026年11月29日に伊予鉄の公式サイトで、カラクリ時計と足湯は松山市の公式観光サイトで、路面電車の時刻は乗換案内（2026年12月3日・5日）で確かめました。",
              "Botchan train checked on Iyotetsu’s site, the clock and footbath on the Matsuyama city tourism site, and streetcar times in a route planner (3 and 5 Dec 2026), all on 29 Nov 2026.")),

    isaniwa=dict(
        name=T("伊佐爾波神社（いさにわじんじゃ）", "Isaniwa Shrine"), kind=T("神社（社殿は国の重要文化財）", "Shrine (Important Cultural Property)"),
        blurb=T("本館の東、急な石段の上に立つ朱塗りの神社。回廊に囲まれた社殿は、京都の石清水八幡宮・大分の宇佐神宮と並ぶ「日本三大八幡造り」のひとつです。",
                "A vermilion shrine at the top of a steep flight of steps east of the Honkan. Ringed by a cloister, it is counted with Iwashimizu Hachimangu in Kyoto and Usa Jingu in Oita as one of Japan’s three great Hachiman-style shrines."),
        lat=33.85075, lng=132.78896,
        body=T("・今の社殿は1667年、松山藩の3代藩主・松平定長が、江戸城での流鏑馬（やぶさめ）が成功したお礼に建て替えたもの。1967年に国の重要文化財になりました。\n"
               "・道後温泉駅から歩いて5分。石段は急なので、湯上がりより先に上るのが楽です。上の楼門から振り返ると、道後の町と松山の街が見えます。\n"
               "・朱印の受付は9:00〜17:00（松山市の公式観光サイト）。",
               "• The present buildings date from 1667, rebuilt by Matsudaira Sadanaga, third lord of Matsuyama, in thanks for a successful display of mounted archery at Edo Castle. They became an Important Cultural Property in 1967.\n"
               "• It’s 5 minutes’ walk from Dogo Onsen Station. The steps are steep, so climb them before your bath rather than after. Turn round at the gate at the top for a view over Dogo and Matsuyama.\n"
               "• Goshuin stamps 9:00–17:00 (Matsuyama city tourism site)."),
        gmaps=[gm("伊佐爾波神社", "Isaniwa Shrine", 33.85075, 132.78896, "伊佐爾波神社")],
        links=[link("info", "伊佐爾波神社（松山市の観光サイト）", "Isaniwa Shrine (Matsuyama tourism)", U["ms_isaniwa"], U["ms_en"])],
        rows=[row("hours", "朱印 9:00〜17:00", "Goshuin stamps 9:00–17:00")],
        tip=T("2026年11月29日に松山市の公式観光サイトで確認しました。拝観の時間と料金は書かれていません（要確認）。",
              "Checked on the Matsuyama city tourism site on 29 Nov 2026. It gives no opening hours or fee for the grounds (please check).")),

    ishiteji=dict(
        name=T("石手寺（いしてじ）", "Ishite-ji"), kind=T("寺（四国八十八か所 第51番）", "Temple (No. 51 of the 88-temple pilgrimage)"),
        blurb=T("四国遍路の第51番札所。1318年に建てられた国宝の二王門をくぐると、三重塔や本堂など古い建物が並びます。",
                "Temple 51 of the Shikoku pilgrimage. Through the 1318 Niō gate, a National Treasure, stand a three-storey pagoda, the main hall and other old buildings."),
        lat=33.84677, lng=132.79639,
        body=T("・本堂・三重塔・鐘楼など、国の重要文化財が6つ。遍路の元祖といわれる衛門三郎（えもんさぶろう）ゆかりのお寺です。\n"
               "・白い装束のお遍路さんが本堂と大師堂でお参りする姿が見られます。お参りの人の前を横切らないように。\n"
               "・境内の奥には、小さな仏像が並ぶ暗いトンネルもあります。\n"
               "・門前の店では、名物の焼きもち「おやき」。\n"
               "・道後温泉駅から歩いて15〜20分（1.2km）。道後温泉駅前から伊予鉄バス（松山空港線）でも行けます。",
               "• Six of its buildings, including the main hall, the pagoda and the bell tower, are Important Cultural Properties. It is linked with Emon Saburō, said to be the first pilgrim.\n"
               "• You will see pilgrims in white praying at the main hall and the Daishi hall. Don’t walk across in front of them.\n"
               "• Further in, a dark tunnel is lined with small Buddhist statues.\n"
               "• Shops by the gate sell oyaki, the temple’s grilled rice cakes.\n"
               "• It’s a 15–20 minute walk (1.2 km) from Dogo Onsen Station. You can also take the Iyotetsu bus (Matsuyama Airport line) from Dogo Onsen Ekimae."),
        gmaps=[gm("石手寺", "Ishite-ji", 33.84677, 132.79639, "石手寺 松山")],
        links=[link("info", "石手寺（松山市の観光サイト）", "Ishite-ji (Matsuyama tourism)", U["ms_ishiteji"], U["ms_en"])],
        rows=[],
        tip=T("2026年11月29日に松山市の公式観光サイトで確認しました。境内の時間と料金は書かれていません（要確認）。歩く時間は乗換案内（道後温泉→石手寺前 1.2km・15分）。",
              "Checked on the Matsuyama city tourism site on 29 Nov 2026; it gives no hours or fee for the grounds (please check). Walking time from a route planner (1.2 km, 15 min).")),

    honkan=dict(
        name=T("道後温泉本館", "Dogo Onsen Honkan"), kind=T("共同浴場（国の重要文化財）", "Public bathhouse (Important Cultural Property)"),
        blurb=T("明治27年（1894年）に建てられた木造3階建ての共同浴場。屋根の上の振鷺閣（しんろかく）で、朝6時・正午・夕方6時に刻太鼓が鳴ります。",
                "A three-storey wooden public bathhouse built in 1894. From the little tower on the roof, the Shinrokaku, a drum is beaten at 6:00, noon and 18:00."),
        caution=T("神の湯は1回60分。タオルは持参か売店で。タトゥーの決まりは公式サイトに記載なし（要確認）",
                  "60 minutes per visit. Bring a towel or rent one. Tattoo policy not stated on the official site (please check)"),
        lat=33.85206, lng=132.7864,
        body=T("・平成6年（1994年）に、公衆浴場として初めて国の重要文化財に。2019年1月から保存修理が行われ、2024年7月に全館での営業を再開（工事は2024年12月に完了）。\n"
               "・いちばん気軽なのは「神の湯階下」（入浴だけ、700円、60分）。2階の大広間で浴衣を着てお茶とお菓子をいただく「神の湯二階席」（1,300円）もあります。\n"
               "・神の湯にはシャンプーとボディソープがあり、タオルはありません（売店で貸タオル110円）。入浴料はクレジットカード・交通系ICカード・QRコードでも払えます。\n"
               "・待ち時間は、公式サイトのトップの「待ち時間」で見られます。長いときは呼び出しシステムで整理券を取り、電話で呼ばれたら15分以内に戻ります。\n"
               "・本館・椿の湯・飛鳥乃湯泉に1回ずつ入れる「周湯チケット」は1,440円（買った日と次の日の2日間）。\n"
               "・本館の南の高台「空の散歩道」に、本館の屋根を見下ろす無料の足湯（6:00〜21:00）。\n"
               "・脱衣所と浴室は撮影禁止です。\n"
               "・" + TATTOO_JA,
               "• In 1994 it became the first public bathhouse to be listed as an Important Cultural Property. Restoration began in January 2019; the whole building reopened in July 2024 and the work was finished that December.\n"
               "• The simplest option is Kami-no-Yu downstairs (bath only, ¥700, 60 minutes). For ¥1,300 (Kami-no-Yu 2nd floor) you also get a yukata, tea and a sweet in the big upstairs room.\n"
               "• Kami-no-Yu has shampoo and body soap but no towels (rent one at the shop for ¥110). You can pay by credit card, transit IC card or QR code.\n"
               "• Waiting times are shown live on the official site. When the wait is long, register with the call-back system, and come back within 15 minutes of your phone call.\n"
               "• A “three-bath ticket” for one visit each to the Honkan, Tsubaki-no-Yu and Asuka-no-Yu costs ¥1,440 and is valid on the day of purchase and the next day.\n"
               "• On the hill just south, Sora no Sanpomichi has a free footbath (6:00–21:00) looking down on the Honkan’s roofs.\n"
               "• No photos in the changing rooms or baths.\n"
               "• " + TATTOO_EN),
        gmaps=[gm("道後温泉本館", "Dogo Onsen Honkan", 33.85206, 132.7864, "道後温泉本館")],
        links=[DOGO, link("official", "本館 料金・営業時間", "Honkan fees and hours (Japanese)", U["honkan"]),
               link("info", "入浴マナー", "Bathing manners (Japanese)", U["dogo_manners"])],
        rows=[row("hours", "神の湯階下 6:00〜23:00（札止め22:30）、二階席 6:00〜22:00（札止め21:00）", "Kami-no-Yu downstairs 6:00–23:00 (last tickets 22:30); 2nd-floor rooms 6:00–22:00 (last tickets 21:00)"),
              row("fee", "神の湯階下 700円（2〜11歳350円）、神の湯二階席 1,300円、周湯チケット 1,440円", "Kami-no-Yu downstairs ¥700 (ages 2–11 ¥350); Kami-no-Yu 2nd floor ¥1,300; three-bath ticket ¥1,440"),
              row("closed", "12月に1日、大掃除で休館", "Closed one day in December for cleaning")],
        notices=[N_CLEAN],
        tip=T("2026年11月29日に道後温泉の公式サイト（本館・よくある質問・ご利用の手引き・入浴マナー）、刻太鼓は松山市の資料、空の散歩道は松山市の公式観光サイトで確認しました。",
              "Checked on 29 Nov 2026 on the official Dogo Onsen site (Honkan, FAQ, how-to, manners); the drum times from a Matsuyama city leaflet, the footbath on the city tourism site.")),

    haikara=dict(
        name=T("夜の道後（道後ハイカラ通り）", "Dogo at night (Dogo Haikara-dori)"), kind=T("商店街・晩ごはん・帰りの電車", "Shopping street, dinner and the last tram"),
        blurb=T("駅から本館まで続く屋根つきの商店街は、夜遅くまで明るく、浴衣姿の人が歩いています。夕方6時には本館の刻太鼓。",
                "The covered street from the station to the Honkan stays bright until late, with people strolling in yukata. At 18:00 the drum sounds from the Honkan’s roof."),
        lat=33.85150, lng=132.78560,
        body=T("・夕方6時、本館の振鷺閣で刻太鼓が6回鳴ります。12月の日の入りは17:00ごろ、6月は19:20ごろ。明かりのついた本館は、正面の広場から。\n"
               "・晩ごはんの例：丸水 道後店（宇和島鯛めし、17:00〜21:00・ラストオーダー20:30、水曜休み）。商店街と本館のまわりには、ほかにも食堂や居酒屋があります。\n"
               "・10 FACTORY 道後店は21:00まで（ラストオーダー20:00）。\n"
               "・街なかへの最後の路面電車は、道後温泉22:00発（大街道22:11、JR松山駅前22:24）。松山市駅行きの最終は21:50発。平日も土曜も同じです。",
               "• At 18:00 the drum on the Honkan’s roof tower is beaten six times. Sunset is around 17:00 in December and 19:20 in June. See the lit-up Honkan from the square in front.\n"
               "• For dinner, for example: Gansui’s Dogo branch (tai-meshi, 17:00–21:00, last order 20:30, closed Wednesdays). There are other restaurants and izakaya along the arcade and around the Honkan.\n"
               "• 10 FACTORY’s Dogo shop is open until 21:00 (last order 20:00).\n"
               "• The last streetcar back to town leaves Dogo Onsen at 22:00 (Okaido 22:11, JR Matsuyama Station 22:24). The last one to Matsuyama-shi Station leaves at 21:50. Same on weekdays and Saturdays."),
        gmaps=[gm("道後ハイカラ通り", "Dogo Haikara-dori", 33.85150, 132.78560, "道後ハイカラ通り")],
        links=[TRAM, link("official", "丸水 道後店", "Gansui Dogo branch (Japanese)", U["gansui"])],
        rows=[row("train", "最終 道後温泉22:00発（大街道・JR松山駅前行き）、21:50発（松山市駅行き）", "Last trams: Dogo Onsen 22:00 (to Okaido and JR Matsuyama Sta.), 21:50 (to Matsuyama-shi Sta.)")],
        tip=T("最終の路面電車は乗換案内で2026年12月3日（木）・5日（土）を、お店の時間は各店の公式サイトを、日の入りは国立天文台の暦計算室で確かめました（2026年11月29日）。",
              "Last trams checked in a route planner for 3 and 5 Dec 2026; shop hours on the shops’ official sites; sunset from the National Astronomical Observatory (29 Nov 2026).")),

    asuka=dict(
        name=T("飛鳥乃湯泉（あすかのゆ）と椿の湯", "Asuka-no-Yu and Tsubaki-no-Yu"), kind=T("道後温泉の別館・共同浴場", "Dogo Onsen’s annex and community bath"),
        blurb=T("飛鳥時代の建築様式を取り入れた2017年の別館と、地元の人が通う椿の湯。椿の湯は本館と同じ源泉かけ流しのお湯です。",
                "An annex opened in 2017 in the architectural style of Japan’s 7th-century Asuka period, and Tsubaki-no-Yu, the locals’ bath, which runs the same unheated, undiluted spring water as the Honkan."),
        caution=T("タトゥーの決まりは公式サイトに記載なし（要確認）。椿の湯はせっけん・シャンプーなし",
                  "Tattoo policy not stated on the official site (please check). No soap or shampoo at Tsubaki-no-Yu"),
        lat=33.85215, lng=132.78530,
        body=T("・飛鳥乃湯泉：1階のお風呂だけなら610円（90分）。2階の大広間で浴衣を着てお茶とお菓子をいただくと1,280円。1階のお風呂にボディソープ・シャンプー・ドライヤーがあります。靴箱に100円玉が要ります（あとで戻ります）。\n"
               "・2階特別浴室（家族風呂）：1組2,040円＋大人1,690円、90分。予約サイトか電話（089-932-1126）で、2時間前までに予約。ほかの人と同じ湯船に入らずにすみます。\n"
               "・椿の湯：500円、6:30〜23:00（札止め22:30）、1時間以内。シャンプー・せっけんはなく（持ち込みは可）、ロッカーは10円、ドライヤーは3分10円なので小銭を。\n"
               "・本館とあわせて周湯チケット（1,440円、2日間）で入れます。\n"
               "・" + TATTOO_JA,
               "• Asuka-no-Yu: ¥610 for the downstairs bath only (90 minutes), or ¥1,280 to add the big upstairs room with yukata, tea and a sweet. The downstairs bath has body soap, shampoo and hairdryers. The shoe lockers need a ¥100 coin (returned).\n"
               "• Private family bath upstairs: ¥2,040 per group plus ¥1,690 per adult, 90 minutes. Book online or by phone (089-932-1126) at least 2 hours ahead. You won’t share the water with anyone else.\n"
               "• Tsubaki-no-Yu: ¥500, 6:30–23:00 (last tickets 22:30), up to one hour. No soap or shampoo (bring your own); lockers cost ¥10 and hairdryers ¥10 for 3 minutes, so carry coins.\n"
               "• Both are covered by the three-bath ticket (¥1,440, two days) together with the Honkan.\n"
               "• " + TATTOO_EN),
        gmaps=[gm("道後温泉別館 飛鳥乃湯泉", "Asuka-no-Yu", 33.85215, 132.78530, "道後温泉別館 飛鳥乃湯泉"),
               gm("道後温泉 椿の湯", "Tsubaki-no-Yu", 33.85230, 132.78499, "道後温泉 椿の湯")],
        links=[link("official", "飛鳥乃湯泉 料金・予約", "Asuka-no-Yu fees and booking (Japanese)", U["asuka"]),
               link("official", "椿の湯", "Tsubaki-no-Yu (Japanese)", U["tsubaki"]), DOGO],
        rows=[row("hours", "飛鳥乃湯泉 6:00〜23:00（札止め22:30）／椿の湯 6:30〜23:00（札止め22:30）", "Asuka-no-Yu 6:00–23:00 (last tickets 22:30) / Tsubaki-no-Yu 6:30–23:00 (last tickets 22:30)"),
              row("fee", "飛鳥乃湯泉 610円（2階大広間つき1,280円）／椿の湯 500円", "Asuka-no-Yu ¥610 (¥1,280 with the upstairs room) / Tsubaki-no-Yu ¥500"),
              row("closed", "12月に1日、大掃除で休館", "Closed one day in December for cleaning")],
        notices=[N_CLEAN],
        tip=T("2026年11月29日に道後温泉の公式サイト（飛鳥乃湯泉・椿の湯・よくある質問）で確認しました。",
              "Checked on the official Dogo Onsen site (Asuka-no-Yu, Tsubaki-no-Yu, FAQ) on 29 Nov 2026.")),
)
S["castle"]["notices"] = [N_CASTLE_2026, N_CASTLE_2027]

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
LATE = dict(
    file="matsuyama.json", course="late",
    order=["okaido", "ropeway", "castle", "gansui", "tenfactory", "bansuiso", "dogost", "isaniwa", "ishiteji", "honkan", "haikara", "asuka"],
    auto=["okaido", "dogost", "haikara"],
    default=["ropeway", "castle", "gansui", "tenfactory", "bansuiso", "isaniwa", "ishiteji", "honkan", "asuka"],
    spots=dict(
        okaido=dict(
            pre=T("9時ごろにホテルを出て、大街道へ。街なかのホテルなら歩くか路面電車で。道後に泊まっている人は道後温泉8:40ごろの電車で（11分）。土日祝なら道後温泉9:19発の坊っちゃん列車で大街道9:30着（その日はあとの時間を25分ずつずらします）。",
                  "Leave your hotel around 9 and head to Okaido, on foot or by streetcar if you are staying in town. From a hotel in Dogo, take a streetcar from Dogo Onsen around 8:40 (11 minutes). At weekends you could ride the 9:19 Botchan train from Dogo Onsen (Okaido 9:30) and shift the rest of the day by 25 minutes."),
            time=(DEP, "9:00ごろ", "around 9:00")),
        ropeway=dict(
            pre=T("ロープウェイ街を5分歩いて東雲口駅へ。上りはリフトがおすすめ（雨の日はロープウェイ）。歩いて下りるつもりなら片道券（270円）で。",
                  "Walk 5 minutes up Ropeway-gai to Shinonomeguchi Station. Take the chairlift up (the ropeway if it rains). Buy one way (¥270) if you plan to walk down."),
            time=(MOV, "9:10ごろ上る（長者ヶ平から本丸まで歩いて10分）", "up around 9:10 (10 minutes’ walk from the top station)")),
        castle=dict(
            pre=T("朝のうちなら天守の中もゆっくり。本丸広場からの天守と、最上階からの瀬戸内海の眺めを。11時ごろにロープウェイかリフトで下ります。",
                  "In the morning the keep is still quiet. See the keep from the courtyard and the Inland Sea from the top floor, then ride down around 11."),
            time=(VIS, "9:25〜11:00", "9:25–11:00")),
        gansui=dict(
            pre=T("ロープウェイ乗り場のすぐ前。昼どきの前、11時台に入ります。",
                  "Right by the ropeway station. Go in before the noon rush, around 11:15."),
            time=(VIS, "11:15〜12:15", "11:15–12:15")),
        tenfactory=dict(
            pre=T("ロープウェイ街を大街道のほうへ歩いて3分。食後にみかんジュースの飲み比べ。",
                  "Three minutes down Ropeway-gai towards Okaido. Mandarin juice tasting after lunch."),
            time=(VIS, "12:20〜12:45", "12:20–12:45")),
        bansuiso=dict(
            pre=T("10 FACTORYから歩いて7分ほど、城山のふもとの木立の中。月曜は休み（祝日は開館）。",
                  "About 7 minutes’ walk from 10 FACTORY, among the trees at the foot of the castle hill. Closed Mondays (open on holidays)."),
            time=(VIS, "12:55〜13:30", "12:55–13:30")),
        dogost=dict(
            pre=T("大街道から路面電車で道後温泉へ。13:35・13:39・13:47発（12分）など、10分おきくらい。土日祝で坊っちゃん列車に乗りたいなら、大街道14:12発（道後温泉14:24着）。その日は萬翠荘のあと坂の上の雲ミュージアムに寄って時間を合わせ、石手寺は外すか短めに。",
                  "Take a streetcar from Okaido to Dogo Onsen: 13:35, 13:39, 13:47 and so on, about every 10 minutes (12 minutes). To ride the Botchan train at weekends, catch the 14:12 from Okaido (Dogo Onsen 14:24): fill the gap with the Saka no Ue no Kumo Museum after Bansuiso, and drop or shorten Ishite-ji."),
            time=(MOV, "大街道13:35 → 道後温泉13:47", "Okaido 13:35 → Dogo Onsen 13:47")),
        isaniwa=dict(
            pre=T("駅から歩いて5分。急な石段は、お風呂の前に。",
                  "Five minutes’ walk from the station. Climb the steep steps before your bath, not after."),
            time=(VIS, "14:00〜14:35", "14:00–14:35")),
        ishiteji=dict(
            pre=T("伊佐爾波神社から住宅街を歩いて20分ほど。帰りも歩いて本館へ（20分）。",
                  "About 20 minutes on foot through quiet streets from Isaniwa Shrine, and about 20 back to the Honkan."),
            time=(VIS, "14:55〜15:40", "14:55–15:40")),
        honkan=dict(
            pre=T("出かける前に公式サイトの「待ち時間」を見ておきます。12月は17時ごろに日が沈むので、お風呂から出るころに本館の明かりがつきます。湯上がりは空の散歩道の足湯へ。",
                  "Check the live waiting time on the official site first. In December the sun sets around 17:00, so the Honkan’s lights come on as you finish your bath. Afterwards, soak your feet at the Sora no Sanpomichi footbath."),
            time=(VIS, "16:00〜17:00（神の湯は60分）", "16:00–17:00 (60 minutes at Kami-no-Yu)")),
        haikara=dict(
            pre=T("18:00の刻太鼓は本館の前で。そのあと晩ごはん。飛鳥乃湯泉に入るなら、19時半ごろには食べ終えておきます。",
                  "Be outside the Honkan for the 18:00 drum, then have dinner. If you are going on to Asuka-no-Yu, finish eating by about 19:30."),
            time=(VIS, "17:30〜19:30", "17:30–19:30")),
        asuka=dict(
            pre=T("晩ごはんのあとに2回目のお湯。周湯チケットなら追加はなし。飛鳥乃湯泉の1階は90分、椿の湯は1時間。街なかに泊まる人は、最後の路面電車（道後温泉22:00発、松山市駅行きは21:50発）に間に合うように。",
                  "A second bath after dinner, already covered if you bought the three-bath ticket: 90 minutes at Asuka-no-Yu, an hour at Tsubaki-no-Yu. If you are staying in town, leave time for the last streetcar (22:00 from Dogo Onsen; 21:50 for Matsuyama-shi Station)."),
            time=(VIS, "19:45〜21:15（選んだとき）", "19:45–21:15 (if chosen)")),
    ),
)

EARLY = dict(
    file="matsuyama-early.json", course="early",
    order=["honkan", "isaniwa", "dogost", "okaido", "ropeway", "castle", "gansui", "tenfactory", "bansuiso", "ishiteji", "asuka", "haikara"],
    auto=["dogost", "okaido", "haikara"],
    default=["honkan", "isaniwa", "ropeway", "castle", "gansui", "tenfactory", "bansuiso", "ishiteji", "asuka"],
    spots=dict(
        honkan=dict(
            pre=T("朝6時、振鷺閣の刻太鼓が6回鳴って本館が開きます。道後に泊まっているなら5:50ごろに本館の前へ。街なかからは、始発の路面電車（大街道6:26発→道後温泉6:38着、平日も土日も同じ）だと太鼓には間に合わないので、歩くかタクシーで（大街道から2.2km、歩いて35分ほど）。冬は7時ごろまで暗いです。",
                  "At 6:00 the drum in the roof tower is beaten six times and the Honkan opens. If you are staying in Dogo, be outside by about 5:50. From town the first streetcar (Okaido 6:26 → Dogo Onsen 6:38, every day) arrives too late for the drum, so walk or take a taxi (2.2 km from Okaido, about 35 minutes on foot). In winter it is dark until about 7."),
            time=(VIS, "6:00〜7:00（神の湯は60分）", "6:00–7:00 (60 minutes at Kami-no-Yu)")),
        isaniwa=dict(
            pre=T("湯上がりに、本館の南の空の散歩道の足湯（6:00から）に寄ってから、伊佐爾波神社へ。朝の境内は人が少なく、石段の上から道後の町が見えます。",
                  "After your bath, stop at the Sora no Sanpomichi footbath (from 6:00) just south of the Honkan, then walk to Isaniwa Shrine. The grounds are quiet in the morning, with a view over Dogo from the top of the steps."),
            time=(VIS, "7:15〜7:50", "7:15–7:50")),
        dogost=dict(
            pre=T("ホテルに戻って朝ごはんとひと休み。土日祝は8:30に道後チケットカウンターで坊っちゃん列車の整理券をもらい、9:19発で大街道へ（9:30着）。平日は路面電車で（道後温泉9:03・9:14発、大街道まで11分）。9:00にはカラクリ時計が動きます。",
                  "Back to your hotel for breakfast and a rest. At weekends, collect a numbered ticket for the Botchan train at the Dogo ticket counter at 8:30 and ride the 9:19 to Okaido (9:30). On weekdays take a streetcar (Dogo Onsen 9:03 or 9:14, 11 minutes to Okaido). The karakuri clock performs at 9:00."),
            time=(DEP, "平日9:14・土日祝9:19（坊っちゃん列車）", "Weekdays 9:14, weekends 9:19 (Botchan train)")),
        okaido=dict(
            pre=T("大街道で降りて、ロープウェイ街を5分歩いて乗り場へ。",
                  "Get off at Okaido and walk 5 minutes up Ropeway-gai to the ropeway."),
            time=(MOV, "9:25〜9:35", "9:25–9:35")),
        ropeway=dict(
            pre=T("上りはリフトがおすすめ（雨の日はロープウェイ）。",
                  "Take the chairlift up (the ropeway if it rains)."),
            time=(MOV, "9:35ごろ上る", "up around 9:35")),
        castle=dict(
            pre=T("天守と本丸広場をゆっくり。11時すぎにロープウェイかリフトで下ります。",
                  "Take your time in the keep and the courtyard, and ride down a little after 11."),
            time=(VIS, "9:50〜11:15", "9:50–11:15")),
        gansui=dict(
            pre=T("ロープウェイ乗り場のすぐ前。昼どきの前に入ります。",
                  "Right by the ropeway station; go in before the noon rush."),
            time=(VIS, "11:25〜12:25", "11:25–12:25")),
        tenfactory=dict(
            pre=T("ロープウェイ街を大街道のほうへ歩いて3分。",
                  "Three minutes down Ropeway-gai towards Okaido."),
            time=(VIS, "12:30〜12:55", "12:30–12:55")),
        bansuiso=dict(
            pre=T("歩いて7分ほど。月曜は休み（祝日は開館）。見たら大街道の電停へ（5分）。",
                  "About 7 minutes’ walk. Closed Mondays (open on holidays). Then walk 5 minutes to the Okaido stop."),
            time=(VIS, "13:05〜13:40", "13:05–13:40")),
        ishiteji=dict(
            pre=T("大街道13:47発の路面電車で道後温泉へ（13:59着）。駅から歩いて15〜20分。",
                  "Streetcar from Okaido at 13:47 to Dogo Onsen (13:59), then 15–20 minutes on foot."),
            time=(VIS, "14:20〜15:00", "14:20–15:00")),
        asuka=dict(
            pre=T("朝が早かったので、ここでひと休み。飛鳥乃湯泉の2階大広間（1,280円、浴衣とお茶つき、90分）か、ホテルで昼寝を。周湯チケットを朝に買っておけば、ここは追加なしで入れます。",
                  "After the early start, have a rest: the big upstairs room at Asuka-no-Yu (¥1,280 with yukata and tea, 90 minutes), or a nap at your hotel. If you bought the three-bath ticket in the morning, the bath here is already paid for."),
            time=(VIS, "15:30〜17:00", "15:30–17:00")),
        haikara=dict(
            pre=T("日が暮れたら、明かりのついた本館を正面から。18:00の刻太鼓のあと晩ごはん。街なかに泊まる人は、最後の路面電車（道後温泉22:00発、松山市駅行きは21:50発）で。",
                  "After dark, see the lit-up Honkan from the front. Dinner after the 18:00 drum. If you are staying in town, the last streetcar leaves Dogo Onsen at 22:00 (21:50 for Matsuyama-shi Station)."),
            time=(VIS, "17:00〜21:50", "17:00–21:50")),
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
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [TRAM])),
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
    picks = [N[k] for k in C["order"] if k not in C["auto"]]
    auto = {str(N[k]): {"always": True} for k in C["auto"]}
    default = ns(*C["default"])
    if C is LATE:
        sections = [
            {"first": N["okaido"], "last": N["bansuiso"], "area": T("松山城のまわり", "Around the castle"),
             "title": T("朝はお城へ、昼は鯛めし", "The castle in the morning, sea bream for lunch")},
            {"first": N["dogost"], "last": N["honkan"], "area": T("道後", "Dogo"),
             "title": T("午後は道後の神社とお寺、夕方に本館", "Shrine and temple in the afternoon, the Honkan at dusk")},
            {"first": N["haikara"], "last": N["asuka"], "area": T("道後の夜", "Dogo at night"),
             "title": T("刻太鼓と晩ごはん、2回目のお湯", "The evening drum, dinner and a second bath")},
        ]
        hints = [
            h("honkan", {"none": ns("ishiteji")},
              "石手寺を外した日は、伊佐爾波神社のあと15時ごろに本館へ。明るいうちに入って、夕方は空の散歩道から本館の明かりがつくのを見るのもいいです。",
              "Without Ishite-ji, go to the Honkan around 15:00 after the shrine, then watch its lights come on from the Sora no Sanpomichi footbath."),
            h("haikara", {"none": ns("honkan")},
              "本館に入らない日も、18:00の刻太鼓と夜の本館は外から見られます。お湯は飛鳥乃湯泉か椿の湯で。",
              "Even without a bath at the Honkan, you can hear the 18:00 drum and see it lit up from outside. Bathe at Asuka-no-Yu or Tsubaki-no-Yu instead."),
            h("dogost", {"none": ns("bansuiso")},
              "萬翠荘を外した日（月曜など）は、10 FACTORYのあと大街道13時ごろの路面電車で道後へ。",
              "Skipping Bansuiso (e.g. on a Monday)? Take a streetcar from Okaido around 13:00 after 10 FACTORY."),
        ]
        note = "「9時ごろに出発」。大街道9:00→ロープウェイ・リフト→松山城9:25〜11:00→丸水11:15→10 FACTORY→萬翠荘→大街道13:35→道後温泉13:47→伊佐爾波神社→石手寺→本館16:00→18:00刻太鼓・晩ごはん→飛鳥乃湯泉／椿の湯→最終の路面電車22:00。"
    else:
        sections = [
            {"first": N["honkan"], "last": N["dogost"], "area": T("道後の朝", "Dogo in the morning"),
             "title": T("6時の刻太鼓で本館へ", "Into the Honkan at the 6 o’clock drum")},
            {"first": N["okaido"], "last": N["bansuiso"], "area": T("松山城のまわり", "Around the castle"),
             "title": T("午前はお城、昼は鯛めし", "The castle in the morning, sea bream for lunch")},
            {"first": N["ishiteji"], "last": N["haikara"], "area": T("道後の午後と夜", "Dogo, afternoon and evening"),
             "title": T("石手寺、別館でひと休み、夜の本館", "Ishite-ji, a rest at the annex, the Honkan by night")},
        ]
        hints = [
            h("dogost", {"none": ns("honkan")},
              "本館に入らない日は、ゆっくり朝ごはんを食べてから。本館は夜に飛鳥乃湯泉のかわりに入ってもいいです。",
              "Not bathing at dawn? Have a slow breakfast first; you can take the Honkan in the evening instead of Asuka-no-Yu."),
            h("ishiteji", {"none": ns("bansuiso")},
              "萬翠荘を外した日（月曜など）は、大街道13時ごろの路面電車で道後へ。",
              "Skipping Bansuiso (e.g. on a Monday)? Take a streetcar from Okaido around 13:00."),
        ]
        note = "「朝6時の本館から」。本館6:00（刻太鼓）→空の散歩道の足湯→伊佐爾波神社→ホテルで朝ごはん→平日は道後温泉9:14の路面電車・土日祝は9:19の坊っちゃん列車→大街道→松山城9:50〜11:15→丸水→10 FACTORY→萬翠荘→大街道13:47→道後温泉→石手寺→飛鳥乃湯泉でひと休み→夜の道後→最終の路面電車22:00。"
    data = {
        "id": ID, "course": C["course"],
        "_note": "松山・道後の1日（matsuyama/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（2025-09-10・11、2026-02-15）と、萬翠荘・伊佐爾波神社・石手寺・飛鳥乃湯泉と椿の湯・坊っちゃん列車は Wikimedia Commons（一覧は scripts/matsuyama_web_photos.json）。"
                 + "info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。このファイルは scripts/build_matsuyama_data.py で作る（直接直さない）。",
        "sections": sections,
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。大街道・道後温泉駅・夜の道後は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
