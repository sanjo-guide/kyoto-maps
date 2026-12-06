#!/usr/bin/env python3
"""さっぽろ雪まつり（季節限定）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_yukimatsuri_data.py   （そのあと python3 scripts/sync_yukimatsuri.py）
- data/routes/yukimatsuri.json        … day   ＝朝から（9時すぎにホテルを出る）。昼の大通会場→つどーむ→テレビ塔で日の入り→夜の大通→すすきの（最初に開く）
- data/routes/yukimatsuri-night.json  … night ＝夕方から（16時ごろ出る）。テレビ塔で日の入り→夜の大通会場を1丁目から11丁目へ→すすきの
- 起点は札幌駅〜大通〜すすきののホテル（北海道のマップの決まり）。会場はどれも歩いて行ける（つどーむだけ地下鉄とシャトルバス）
- 2027年（第77回）の会期は3会場とも 2027-02-04〜02-11（公式サイト、2026-12-05に確認）。
  雪像・催し・プロジェクションマッピング・シャトルバスの時刻は2026年（第76回）の実績。2027年の内容は2026年12月中旬から公式サイトで発表される
  → 発表されたら、このファイルの「2026年」と書いたところを確かめ直して直す
- 期間の表示（notices の from / to、rows の until）:
  ・2027-02-03 まで … 「開催は2027年2月4日から」（N_BEFORE）
  ・2027-02-11 まで … 「雪像と時刻は2026年の例」（N_2026）、会期と時刻の行
  ・2027-02-12 から … 「2027年の雪まつりは終わりました／次回は公式サイトで」（N_ENDED）。会期の行は消える
  次の年の会期が出たら、START・END と文中の日付を直す
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → コースごとの時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- 写真は images/yukimatsuri/<スポットのid>-w<番号>.jpg（Wikimedia Commons。一覧は scripts/yukimatsuri_web_photos.json）。
  yuhan-w*.jpg は札幌市内のマップ（images/sapporo/susukino-w*.jpg）と同じ写真。
  オーナーの写真を入れるときは <スポットのid>-<番号>.jpg にして、PHOTOS の先頭にファイル名を足す。
  夕方からのコースの 1〜8丁目は、夜の写真を先に並べる（NIGHT の photos。紹介ページの写真の番号もこの並び）
- だれかが行った・食べたことは書かない。店名は、その時間に開いていることを公式サイトで確かめた所だけ
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/yukimatsuri"
CHECKED = "2026-12-05"
START, END = "2027-02-04", "2027-02-11"     # 2027年の会期（3会場とも）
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


def q(f, t, day, hm):
    """確かめた乗換案内（Yahoo!路線情報）の検索結果のURL。day は '2026-12-08' の形"""
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": 1,
         "ticket": "ic", "expkind": 1, "shin": 1, "ex": 1, "lb": 1, "al": 1, "hb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/yukimatsuri_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
# オーナーの写真が入ったら、ここで W(...) の前にファイル名を足す（例: "susukino": ["susukino-1.jpg"] + W("susukino")）
PHOTOS = {k: W(k) for k in ("odori1", "odori4", "odori7", "odori9", "tsudome", "tvtower", "odorinight", "susukino", "yuhan")}
# すすきのの晩ごはん：1枚目は夜のすすきの（Commons）、2〜4枚目は瑠玖＆魚平（Toshi、2026-12-01）
PHOTOS["yuhan"] = PHOTOS["yuhan"][:1] + ["yuhan-1.jpg", "yuhan-2.jpg", "yuhan-3.jpg"] + PHOTOS["yuhan"][1:]

D1, D2 = "2026-12-08", "2026-12-12"     # 乗換案内で確かめた日：火曜と土曜（地下鉄のダイヤは2月も同じ前提。行く前に確かめる）
U = dict(
    snowfes="https://www.snowfes.com/", snowfes_en="https://www.snowfes.com/en/",
    odori="https://www.snowfes.com/sites/odori/", susukino="https://www.snowfes.com/sites/susukino/",
    tsudome="https://www.snowfes.com/sites/tsudome/",
    schedule="https://www.snowfes.com/news/923.html", shuttle="https://www.snowfes.com/news/842.html",
    faq="https://www.snowfes.com/faq/", rental="https://www.snowfes.com/rental-items/", walk="https://www.snowfes.com/how-to-walk/",
    map_odori="https://www.snowfes.com/uploads/sapporo-snow-festival_2026_map-odori.pdf",
    tv="https://www.tv-tower.co.jp/", tv_price="https://www.tv-tower.co.jp/pricetime.html", tv_faq="https://www.tv-tower.co.jp/faq.html",
    luggage="https://www.sapporo.travel/?p=115168",
    chikaho="https://www.sapporo.travel/find/shops/chikaho/", chikagai="https://www.sapporo-chikagai.jp/",
    cocono="https://cocono-susukino.jp/facility/detail/2",
    ruku="https://r.gnavi.co.jp/ha12200/", ruku_hp="https://www.hotpepper.jp/strJ000028091/",
    subway="https://www.city.sapporo.jp/st/josyaken/ryokin/ryoukin.html",
    donichika="https://www.city.sapporo.jp/st/s109/23591.html", fare_en="https://www.city.sapporo.jp/st/s107/77494.html",
    sun2="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s0002.html",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("居酒屋 瑠玖＆魚平（ぐるなび・店の掲載ページ）", U["ruku"], "札幌市中央区南2条西6丁目（狸小路6丁目西角）、011-261-5188。土日祝11:30〜22:30、平日ランチ11:30〜14:30・ディナー16:00〜22:30（L.O.21:45）。12/31〜1/3休み。平均2,500円、チャージ350円。VISA・JCB・PayPay ほか。英語・中国語メニュー"),
    ("居酒屋 瑠玖＆魚平（ホットペッパー・店の掲載ページ）", U["ruku_hp"], "同じ時間。お酒を頼むとお通し350円。活つぶ貝焼き850円。店頭のメニュー（Toshi の写真 2026-12-01）：刺身3点1,680円、生ほっけフライ950円"),
    ("さっぽろ雪まつり 公式サイト トップ（開催期間）", U["snowfes"],
     "開催期間 大通会場［大通公園］・つどーむ会場・すすきの会場 いずれも2027年2月4日（木）〜2月11日（木・祝）。「2027さっぽろ雪まつりの情報は、順次更新予定です」"),
    ("公式 大通会場", U["odori"],
     "開催期間 2027年2月4日（木）〜2月11日（木・祝）、ライトアップは22:00まで。「下記の情報は2026年開催内容となります。2027年開催内容は2026年12月中旬より更新予定です」。"
     "2026年：大雪像 4丁目STV広場・5丁目道新 雪の広場・7丁目HBC広場・8丁目雪のHTB広場・10丁目UHBファミリーランド。1丁目 雪板アクティビティ・アロマの足湯。"
     "市民雪像は2丁目・9丁目で80基（「2026さっぽろ雪まつり（第76回）市民雪像人気投票」）。3丁目 スマイルリンクさっぽろ（1/28〜2/11 10:00〜21:00、当日 大人3,000円）、3丁目東側に暖房のある無料休憩所。"
     "11丁目 国際広場 2026国際雪像コンクール（第50回）10チーム、2/3制作開始（6日まで、4〜6日は制作の様子を見られる）、2/7 11:00 表彰式"),
    ("公式 【大通会場】2026年イベントスケジュール一覧", U["schedule"],
     "プロジェクションマッピング（毎日開催）：5丁目 17:30〜21:45、8丁目 大雪像プロジェクションマッピング 17:30〜20:30。10丁目 大雪像ライトアップショー 2/4〜2/11 18:00〜21:00（来場者がボタンを押すと始まる）。"
     "11丁目 SNOW MIKU 2026 スペシャルライトアップ 18:00〜22:00。1丁目 雪板アクティビティ・アロマの足湯 11:00〜20:00。8丁目 会津の宝ブース 毎日10:00〜21:00（最終日は20:00まで）"),
    ("公式 2026 大通会場マップ（PDF）", U["map_odori"],
     "「大通会場の歩行者通路は、北側通路が東から西へ、南側通路が西から東へ向かう一方通行となります」。「大通会場の照明は22:00に消灯」。「会場内は大変すべりやすい」。"
     "飲食ブースは1・3・4・5・7・8・10丁目。6丁目に運営本部・臨時観光案内所・迷子センター・救急センター・福祉ボランティアハウス。手荷物一時預かり所（地下1階東西線西改札口付近）"),
    ("公式 すすきの会場", U["susukino"],
     "2027年2月4日（木）〜2月11日（木・祝）。2026年は「すすきのアイスワールド2026」、会場は南4条通から南6条通までの西3・4丁目線（札幌駅前通）、氷像60基、魚入り氷像、氷彫刻コンクール。"
     "歩行者天国 2月4日〜6日・9日・10日 15:00〜23:00、7日〜8日 10:00〜23:00、11日 10:00〜22:00"),
    ("公式 つどーむ会場", U["tsudome"],
     "2027年2月4日（木）〜2月11日（木・祝）10:00〜16:00（混雑状況で一部アトラクションの受付を早めに終了する場合あり）。地下鉄東豊線「栄町駅」から徒歩15分、シャトルバス運行。"
     "アトラクションには帽子・手袋が必要。土日祝はチューブスライダーの整理券（2026年は1回目10時から1,500枚、2回目12時から500枚、先着300名は待機列）。一般用駐車場なし。会場内全面禁煙。"
     "2026年：チキンラーメンチューブスライダー（4歳以上・1人乗り）、ファミリーチューブスライダー、そりゲレンデ、雪遊び広場、雪の迷路、屋内会場の巨大すべり台と飲食ブース"),
    ("公式 つどーむ会場 シャトルバスのご案内（2026年）", U["shuttle"],
     "栄町駅⇔つどーむ会場。のりば 2/4〜6・9・10は栄町駅2番出口前、2/7・8・11は1番出口前。栄町駅発 9:40〜14:30、つどーむ会場発 12:00〜16:20、概ね5〜10分間隔。"
     "大人片道200円（現金のみ）、小学生以下・65歳以上（証明が必要）は無料。地下鉄との乗り継ぎ不可、ICカード利用不可"),
    ("公式 よくあるご質問", U["faq"],
     "2月の平均気温は-2.3℃。路面は凍結、滑り止めは1つ1,000円くらいでオフィシャルショップなどで販売。全会場無料。大通会場は夜10時までライトアップ、すすきの会場はライトアップ23時まで（最終日は22時まで）、つどーむ10:00〜16:00。"
     "大通会場は西1丁目から西11丁目、約1.1km。大通・つどーむは会期前に入れない、すすきのは会期前3日頃から氷像制作を見られる。雪像は1月7日の雪輸送開始式から約1か月で制作、大雪像は陸上自衛隊のさっぽろ雪まつり協力団とさっぽろ雪まつり大雪像制作委員会。"
     "すすきのの氷像は司厨士協会や北海道氷彫刻会の調理師など約200人が丸3日間、夜間に制作。会期終了後翌朝には雪氷像を壊す。手荷物一時預かり所を開設"),
    ("公式 貸出物品", U["rental"],
     "大通会場のオフィシャルショップ（1、3〜6、8〜11丁目）と福祉ボランティアハウスで転倒防止用の杖（ストック）を無料で貸し出し。オフィシャルショップでは靴の裏に付ける滑り止めを販売"),
    ("さっぽろテレビ塔 展望台入場料金・営業時間", U["tv_price"],
     "9:00〜22:00（展望最終入場21:50）、イベントにより変更の場合あり。休業日 2027年1月1日。大人（高校生以上）1,200円、小学生・中学生600円。"
     "昼・夜チケット 大人1,700円（通常2,400円）・小中学生800円、3階展望台入場券売場で販売、有効期間 購入日より3日間"),
    ("さっぽろテレビ塔 よくあるご質問", U["tv_faq"],
     "キャリーケースほか荷物の預かりはしていない。展望台への再入場は原則不可。「雪まつり等の繁忙期につきましてはお待ち時間が発生する場合がございます」"),
    ("札幌の日の出・日の入り（国立天文台 暦計算室。札幌 北緯43.0667° 東経141.35°）2027年2月", U["sun2"],
     "日の入り 2月4日16:50、5日16:52、8日16:56、11日17:00"),
    ("手荷物一時預かりサービス（札幌市の観光サイト ようこそさっぽろ）", U["luggage"],
     "2026年：札幌駅 JR札幌駅西コンコース 北海道さっぽろ観光案内所内 1月20日〜2月28日 9:00〜19:30。大通駅 地下鉄大通駅構内 地下1階東西線西改札口付近 2月3日〜2月12日 9:00〜19:30。手荷物1個につき1,000円"),
    ("札幌駅前通地下歩行空間（チ・カ・ホ）（ようこそさっぽろ）", U["chikaho"], "地下鉄南北線さっぽろ〜大通、営業時間 5時45分〜24時30分"),
    ("さっぽろ地下街 公式サイト", U["chikagai"], "営業時間 10:00〜20:00、年中無休（1/1・設備点検日を除く）、一部営業時間が異なる店舗あり"),
    ("ココノ ススキノ 営業時間のご案内（公式）", U["cocono"],
     "南4条西4丁目。スーパーマーケット（B2F）・食料品（B1F）10:00〜21:00、フード＆アミューズメント（3F）11:00〜23:00、ダイニング＆バー（4F）11:00〜24:00。一部営業時間が異なる店舗あり"),
    ("札幌市交通局 ドニチカキップ", U["donichika"],
     "土曜・日曜・祝日と年末年始のいずれか1日、地下鉄全線。大人520円・こども260円。支払いは現金のみ（ICカードやクレジットカードでは買えない）"),
    ("西11丁目→栄町 平日", q("西11丁目", "栄町(北海道)", D1, "12:45"), "12:51発（東西線）→大通で東豊線に乗り換え 13:01発→栄町13:15着、290円（ICカード）"),
    ("西11丁目→栄町 土曜", q("西11丁目", "栄町(北海道)", D2, "12:45"), "12:50発→大通 13:02発→栄町13:15着、290円"),
    ("大通→栄町 平日", q("大通", "栄町(北海道)", D1, "12:30"), "東豊線 12:31→12:45、12:39→12:52、12:46→13:00（13〜14分）、290円"),
    ("栄町→大通 平日", q("栄町(北海道)", "大通", D1, "15:30"), "15:35発（福住行・当駅始発）→大通15:48着、次は15:42発→15:56着、290円"),
    ("栄町→大通 土曜", q("栄町(北海道)", "大通", D2, "15:30"), "15:35発→15:49着、15:43発→15:56着、290円"),
    ("すすきの→さっぽろ 平日", q("すすきの", "さっぽろ", D1, "21:30"), "南北線 21:36→21:40、21:44→21:48（4分）、210円"),
    ("すすきの→さっぽろ 終電", q("すすきの", "さっぽろ", D1, "23:30"), "最終 0:14発→0:18着（その前は0:05発・23:56発）"),
    ("すすきの→大通 平日", q("すすきの", "大通", D1, "21:00"), "南北線 21:04→21:06（2分）、210円"),
]]

ODORI_URL = link("official", "さっぽろ雪まつり 大通会場（公式）", "Snow Festival, Odori site (official)", U["odori"], U["snowfes_en"])
SCHEDULE = link("info", "大通会場のイベントスケジュール（2026年）", "Odori site event schedule (2026, Japanese)", U["schedule"])
MAP_PDF = link("info", "大通会場マップ（2026年・PDF）", "Odori site map (2026, PDF)", U["map_odori"])
L_SUBWAY = link("info", "札幌市交通局 乗車料金", "Sapporo subway fares (city website)", U["subway"], U["fare_en"])
L_DONICHIKA = link("info", "ドニチカキップ（土日祝の地下鉄1日乗車券）", "Donichika day pass for weekends and holidays (Japanese)", U["donichika"])
L_SAPPORO = link("info", "札幌市内のマップ（時計台・赤れんが庁舎・二条市場）", "Central Sapporo map (Clock Tower, Red Brick Office, Nijo Market)", "../sapporo/#list")

# ---------------------------------------------------------------------------
# お知らせ（notices）
# ---------------------------------------------------------------------------
N_BEFORE = notice(
    "開催は2027年2月4日（木）から", "The festival opens on Thursday 4 February 2027",
    "2027年のさっぽろ雪まつりは、大通・すすきの・つどーむの3会場とも2月4日（木）〜11日（木・祝）。どこも無料です。"
    "雪像は1月7日から約1か月かけて作られ、大通とつどーむの会場には会期前は入れません。すすきのでは、会期前の3日ほど、氷像を作っているところを見られます（公式サイトのよくある質問）。",
    "The 2027 Sapporo Snow Festival runs from Thursday 4 to Thursday 11 February (a public holiday) at all three sites: Odori, Susukino and Tsudome. All are free. "
    "The snow sculptures take about a month to build from 7 January, and the Odori and Tsudome sites are closed until opening day. In Susukino you can watch the ice sculptures being carved for about three days beforehand (official FAQ).",
    U["snowfes"], to="2027-02-03")
N_2026 = notice(
    "雪像の中身と時刻は2026年の例です", "Sculptures and times shown are from 2026",
    "雪像・催し・プロジェクションマッピングの時刻・シャトルバスの時刻は、2026年（第76回）の実績です。2027年の内容は、2026年12月中旬から公式サイトで順に発表されます。行く前に公式サイトで確かめてください。",
    "The sculptures, events, projection-mapping times and shuttle-bus times on this map are from the 2026 festival. The 2027 programme is published on the official site from mid-December 2026, so please check there before you go.",
    U["odori"], to=END)
N_ENDED = notice(
    "2027年の雪まつりは終わりました", "The 2027 Snow Festival is over",
    "2027年のさっぽろ雪まつりは2月11日で終わりました。雪像と氷像は、終わった次の朝から壊されます（公式サイトのよくある質問）。"
    "次の会期は公式サイトで発表されます（2024年から2027年までは、どれも2月4日〜11日でした）。雪まつりのない時期の大通公園・テレビ塔・すすきのは、札幌市内のマップで案内しています。",
    "The 2027 Sapporo Snow Festival ended on 11 February. The sculptures are knocked down from the following morning (official FAQ). "
    "The next dates will be on the official site (from 2024 to 2027 it ran from 4 to 11 February every year). For Odori Park, the TV Tower and Susukino outside the festival, see the Central Sapporo map.",
    U["snowfes"], start="2027-02-12")
N_COLD = notice(
    "寒さと、凍った足もと", "The cold, and ice underfoot",
    "2月の札幌の平均気温は-2.3℃（公式サイト）。外を長く歩くので、厚手のコートに帽子・手袋・耳当てを。会場の中はとても滑ります。底に溝のある冬用の靴か、靴に付ける滑り止めを。"
    "大通会場のオフィシャルショップ（2026年は1・3〜6・8〜11丁目）では、転ばないための杖（ストック）を無料で貸し出していて、滑り止め（1つ1,000円くらい）も売っています。\n\n"
    "冷えたら地下へ。札幌駅〜大通は地下のチ・カ・ホ（5:45〜24:30）、大通〜すすきのは地下街（店は10:00〜20:00）でつながっています。",
    "February in Sapporo averages −2.3 °C (official site). You will be outside for hours, so wear a proper winter coat, hat, gloves and ear muffs. The festival grounds are very slippery: wear winter boots with a deep tread, or clip-on grips. "
    "The official shops at the Odori site (blocks 1, 3–6 and 8–11 in 2026) lend walking poles for free and sell grips (about ¥1,000 each).\n\n"
    "When you get cold, go underground. The Chi-Ka-Ho walkway (5:45–24:30) links Sapporo Station and Odori, and the underground mall (shops 10:00–20:00) links Odori and Susukino.",
    U["walk"])
N_BAG = notice(
    "大きな荷物は預けてから", "Leave big bags first",
    "2026年は、会期中に地下鉄大通駅の地下1階（東西線の西改札口の近く）に手荷物の一時預かり所があり（2月3日〜12日、9:00〜19:30）、JR札幌駅の西コンコースの観光案内所でも預かっていました（1月20日〜2月28日、9:00〜19:30）。どちらも1個1,000円。テレビ塔では荷物を預かってもらえません。",
    "In 2026 there was a temporary bag drop on the basement level of Odori subway station, near the Tozai line’s west gates (3–12 February, 9:00–19:30), and another at the tourist information centre in JR Sapporo Station’s west concourse (20 January – 28 February, 9:00–19:30), both ¥1,000 per bag. The TV Tower does not keep bags.",
    U["luggage"], to=END)
N_SUBWAY = notice(
    "地下鉄はICカードで。土日祝は1日券", "IC cards on the subway; a day pass at weekends",
    "札幌の地下鉄は、Kitaca・Suica などの交通系ICカードで乗れます。2027年の会期では、2月6日（土）・7日（日）・11日（木・祝）に「ドニチカキップ」（地下鉄が1日乗り放題、大人520円・現金のみ）が使えます。"
    "このマップの朝からのコースで地下鉄に3回乗るなら、こちらが安くなります。つどーむのシャトルバスは別料金で、ICカードは使えません。",
    "The Sapporo subway takes Kitaca, Suica and the other IC cards. During the 2027 festival, Saturday 6, Sunday 7 and Thursday 11 February (a holiday) are Donichika days: unlimited subway rides for ¥520, cash only. "
    "If you ride the subway three times on the all-day course, that is cheaper. The Tsudome shuttle bus is separate and does not take IC cards.",
    U["donichika"], to=END)
N_TSUDOME_WEEKEND = notice(
    "土日祝のチューブスライダーは整理券", "Tube slider: numbered tickets at weekends",
    "2026年は土日祝、チューブスライダーの整理券が10時から1,500枚、12時から500枚配られました（先着300人は列に並ぶ）。午後に着くと、整理券がなくなっていることがあります。"
    "土日祝に滑りたい人は、朝いちばん（栄町駅9:40の最初のシャトルバス）につどーむへ行き、大通会場は「夕方から」のコースで回るのがおすすめです。",
    "In 2026, numbered tickets for the tube slider were handed out at weekends and on the holiday: 1,500 from 10:00 and 500 from 12:00 (the first 300 people queue instead). Arrive in the afternoon and they may be gone. "
    "If you want to ride at a weekend, go to Tsudome first thing (the first shuttle leaves Sakaemachi at 9:40) and see the Odori site later with the “From late afternoon” course.",
    U["tsudome"], to=END)

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
SEASON_ROW = row("season", "2027年2月4日（木）〜11日（木・祝）。入場無料", "4–11 February 2027. Free", until=END)

S = dict(
    odori1=dict(
        name=T("大通会場 1〜3丁目（テレビ塔の下）", "Odori site, blocks 1–3 (below the TV Tower)"),
        kind=T("雪像・市民雪像", "Snow sculptures"),
        blurb=T("テレビ塔の足もとから西へ。2丁目には、市民のグループが作った雪像がずらり。",
                "From the foot of the TV Tower westwards. Block 2 is lined with sculptures made by local groups."),
        lat=43.06058, lng=141.35446,
        body=T("大通公園（おおどおりこうえん）の西1丁目から西11丁目まで、約1.1kmが大通会場です。入場は無料で、公園なので昼も夜も歩けます。雪像を照らす明かりは22時まで。\n\n"
               "2026年は、1丁目に雪板（ゆきいた）の体験と足湯（11:00〜20:00）、2丁目に市民雪像（9丁目と合わせて80基）、3丁目に有料のスケートリンクと、暖房の入った無料の休憩所がありました。"
               "雪像と催しは毎年変わります。\n\n"
               "会場の中の通路は、北側が東から西へ、南側が西から東への一方通行でした（2026年）。1丁目から11丁目へは北側を歩き、戻るときは南側を歩きます。\n\n"
               "地下鉄「大通」駅のすぐ上です。札幌駅のあたりのホテルからは地下のチ・カ・ホを歩いて10分ほど、すすきのからは地下街を通って10分ほど。",
               "The Odori site runs for about 1.1 km along Odori Park (おおどおりこうえん), from block Nishi 1 to Nishi 11. It is free and, being a park, open day and night. The sculptures are lit until 22:00.\n\n"
               "In 2026, block 1 had snow-surfing boards to try and a foot bath (11:00–20:00), block 2 had sculptures made by local groups (80 in blocks 2 and 9), and block 3 had a paid skating rink and a free heated rest area. "
               "The sculptures and events change every year.\n\n"
               "The paths through the site were one-way in 2026: the north path runs east to west and the south path west to east. Walk out to block 11 on the north side and come back on the south side.\n\n"
               "Odori subway station is right underneath. From hotels near Sapporo Station, walk the Chi-Ka-Ho underground walkway (about 10 minutes); from Susukino, the underground mall (about 10 minutes)."),
        gmaps=[gm("大通公園 西2丁目", "Odori Park, Nishi 2-chome", 43.06058, 141.35446, "大通公園 西2丁目")],
        links=[ODORI_URL, MAP_PDF],
        rows=[SEASON_ROW,
              row("hours", "いつでも見られます（公園）。雪像のライトアップは22:00まで", "Open any time (it is a park). Sculptures lit until 22:00", until=END),
              row("walk", "札幌駅からチ・カ・ホ（5:45〜24:30）を歩いて約10分。地下鉄「大通」駅のすぐ上", "About 10 minutes from Sapporo Station through the Chi-Ka-Ho walkway (5:45–24:30). Right above Odori subway station")],
        tip=T("会期・ライトアップ・2026年の会場の中身は、さっぽろ雪まつりの公式サイトと公式の会場マップ（2026年）で確認しました。",
              "Dates, lighting hours and the 2026 layout are from the official Snow Festival site and its 2026 site map.")),

    odori4=dict(
        name=T("大通会場 4〜6丁目（大雪像）", "Odori site, blocks 4–6 (the giant sculptures)"),
        kind=T("大雪像", "Giant snow sculptures"),
        blurb=T("駅前通を渡ると、見上げるほどの大雪像。陸上自衛隊と市民が約1か月かけて作ります。",
                "Cross Ekimae-dori and the giant sculptures begin, built over about a month by the Self-Defense Forces and volunteers."),
        lat=43.05992, lng=141.34984,
        body=T("札幌駅から南へ延びる駅前通（えきまえどおり）を渡った4丁目からが、大雪像の並ぶ区間です。2026年は4丁目と5丁目に大雪像があり、5丁目の大雪像には夜にプロジェクションマッピング（17:30〜21:45）が映されました。\n\n"
               "大雪像は、陸上自衛隊のさっぽろ雪まつり協力団と、さっぽろ雪まつり大雪像制作委員会が作ります。1月7日に雪を運びはじめ、積み上げて、寝かせて、削り出して、約1か月で仕上げます（公式サイトのよくある質問）。\n\n"
               "6丁目には、運営本部・臨時観光案内所・迷子センター・救急センターがまとまっていました（2026年）。困ったときはここへ。4丁目と5丁目には飲食のブースもありました。",
               "The giant sculptures start at block 4, just across Ekimae-dori, the avenue that runs south from Sapporo Station. In 2026 there were giant sculptures in blocks 4 and 5, and the one in block 5 had projection mapping at night (17:30–21:45).\n\n"
               "The giant sculptures are built by the Self-Defense Forces’ festival unit and the festival’s sculpture committee. Snow starts arriving on 7 January, and it takes about a month of piling, settling and carving (official FAQ).\n\n"
               "Block 6 had the site office, a tourist information desk, the lost-child centre and first aid in 2026: head there if anything goes wrong. Blocks 4 and 5 also had food stalls."),
        gmaps=[gm("大通公園 西5丁目", "Odori Park, Nishi 5-chome", 43.05992, 141.34984, "大通公園 西5丁目")],
        links=[ODORI_URL, SCHEDULE],
        rows=[SEASON_ROW,
              row("hours", "5丁目のプロジェクションマッピング 17:30〜21:45（2026年・毎日）", "Projection mapping in block 5: 17:30–21:45 (2026, daily)", until=END)],
        tip=T("2026年の大雪像の場所とプロジェクションマッピングの時刻は、公式サイトの大通会場のページとイベントスケジュールで確認しました。",
              "The 2026 locations and projection-mapping times are from the official Odori site page and event schedule.")),

    odori7=dict(
        name=T("大通会場 7〜8丁目（大雪像と屋台）", "Odori site, blocks 7–8 (giant sculptures and food stalls)"),
        kind=T("大雪像・飲食ブース", "Giant sculptures & food stalls"),
        blurb=T("大雪像が2つ並ぶ区間。2026年は8丁目に屋台がいちばん多く集まっていました。",
                "Two more giant sculptures. In 2026, block 8 had the biggest cluster of food stalls."),
        lat=43.05937, lng=141.34600,
        body=T("2026年は7丁目と8丁目に大雪像があり、8丁目の大雪像には夜にプロジェクションマッピング（17:30〜20:30）が映されました。7丁目には、滑り台つきの中雪像もありました。\n\n"
               "お昼は、会場の飲食ブースで。2026年は8丁目に屋台がいちばん多く、7丁目と10丁目にもありました。8丁目の「会津の宝ブース」は毎日10:00〜21:00（最終日は20:00まで）。外で食べるので、手袋を外しても冷えないように、カイロがあると楽です。\n\n"
               "7丁目には、大通公園インフォメーションセンターとオフィシャルショップがありました（2026年）。",
               "In 2026 blocks 7 and 8 each had a giant sculpture, and block 8’s had projection mapping at night (17:30–20:30). Block 7 also had mid-sized sculptures with slides built in.\n\n"
               "Have lunch at the food stalls. In 2026 block 8 had the most, with more in blocks 7 and 10; the Aizu stall in block 8 was open daily 10:00–21:00 (20:00 on the last day). You eat outdoors, so a pocket warmer helps once your gloves come off.\n\n"
               "Block 7 had the Odori Park information centre and an official shop (2026)."),
        gmaps=[gm("大通公園 西8丁目", "Odori Park, Nishi 8-chome", 43.05926, 141.34523, "大通公園 西8丁目")],
        links=[ODORI_URL, SCHEDULE, MAP_PDF],
        rows=[SEASON_ROW,
              row("hours", "8丁目のプロジェクションマッピング 17:30〜20:30、会津の宝ブース 10:00〜21:00（どちらも2026年）", "Projection mapping in block 8: 17:30–20:30; Aizu stall 10:00–21:00 (both 2026)", until=END),
              row("pay", "屋台の支払いは店ごとに違います。現金を持っていくと安心です", "Payment varies by stall; bring some cash")],
        tip=T("2026年の大雪像・屋台の場所と時刻は、公式サイトのイベントスケジュールと会場マップ（2026年）で確認しました。",
              "The 2026 sculptures, stalls and times are from the official event schedule and the 2026 site map.")),

    odori9=dict(
        name=T("大通会場 9〜11丁目（市民雪像・国際雪像コンクール）", "Odori site, blocks 9–11 (local and international sculptures)"),
        kind=T("国際雪像コンクール・大雪像", "International contest & giant sculpture"),
        blurb=T("11丁目は世界のチームが雪像を競う国際広場。10丁目には大雪像。",
                "Block 11 is the international square, where teams from around the world compete. Block 10 has another giant sculpture."),
        lat=43.05883, lng=141.34216,
        body=T("9丁目は市民雪像、10丁目は大雪像。2026年は10丁目の大雪像で、来た人が会場のボタンを押すと始まる光と音のショー（18:00〜21:00）がありました。\n\n"
               "西の端の11丁目は「国際広場」。世界の国と地域のチームが雪像を作って競う国際雪像コンクールの会場で、2026年は10チームが出ました。2026年の制作は2月3日〜6日で、4日〜6日は作っているところを見られ、7日に表彰。"
               "同じ11丁目の雪ミク（初音ミク）の雪像は2010年から毎年デザインが変わり、2026年は18:00〜22:00に音楽にあわせたライトアップがありました。\n\n"
               "11丁目のすぐ横が地下鉄東西線の「西11丁目」駅です。",
               "Block 9 has more local sculptures and block 10 a giant one. In 2026 block 10’s giant sculpture had a light-and-sound show that visitors start by pressing a button (18:00–21:00).\n\n"
               "Block 11, at the west end, is the international square: the International Snow Sculpture Contest, with teams from countries and regions around the world (10 in 2026). In 2026 the teams carved from 3 to 6 February, you could watch from the 4th to the 6th, and prizes were given on the 7th. "
               "The Snow Miku (Hatsune Miku) sculpture in the same block has a new design every year since 2010; in 2026 it was lit to music from 18:00 to 22:00.\n\n"
               "Nishi-11-chome station on the Tozai subway line is right beside block 11."),
        gmaps=[gm("大通公園 西11丁目", "Odori Park, Nishi 11-chome", 43.05883, 141.34216, "大通公園 西11丁目"),
               gm("地下鉄 西11丁目駅", "Nishi-11-chome Station", 43.05872, 141.34139, "西11丁目駅")],
        links=[ODORI_URL, SCHEDULE],
        rows=[SEASON_ROW,
              row("hours", "10丁目の光と音のショー 18:00〜21:00、11丁目の雪ミクのライトアップ 18:00〜22:00（どちらも2026年）", "Block 10 light-and-sound show 18:00–21:00; block 11 Snow Miku lighting 18:00–22:00 (both 2026)", until=END)],
        tip=T("国際雪像コンクールの日程とライトアップの時刻は、公式サイトの大通会場のページとイベントスケジュール（2026年）で確認しました。",
              "The contest dates and lighting times are from the official Odori site page and the 2026 event schedule.")),

    tsudome=dict(
        name=T("つどーむ会場（雪の滑り台）", "Tsudome site (snow slides)"),
        kind=T("雪遊び・屋内会場", "Snow play & indoor hall"),
        blurb=T("チューブに乗って長い雪の坂を滑り降りる。屋内には大きな滑り台と温かい食べもの。",
                "Ride an inner tube down a long snow slope. Indoors, a giant slide and hot food."),
        caution=T("シャトルバスは現金のみ", "Shuttle bus: cash only"),
        lat=43.11576, lng=141.37519,
        body=T("札幌の北東、東区（ひがしく）のスポーツ施設「つどーむ」の外と中が会場です。10:00〜16:00。"
               "2026年は、チューブに乗って滑るチューブスライダー（4歳以上・1人乗り）と2人乗りのファミリーチューブスライダー、そりで遊ぶ斜面（そりの貸し出しあり）、雪の迷路、屋内の大きな滑り台と飲食のブースなどがありました。"
               "アトラクションには帽子と手袋が要ります。混んでいると、受付が早く終わるアトラクションがあります。\n\n"
               "行き方：地下鉄東豊線（とうほうせん）の終点「栄町（さかえまち）」駅から、シャトルバスか、歩いて15分。シャトルバスは2026年、栄町駅発が9:40〜14:30、つどーむ発が12:00〜16:20で、5〜10分おき。"
               "片道200円・現金のみ（小学生以下は無料）で、ICカードは使えません。のりばは平日が栄町駅の2番出口前、土日祝が1番出口前でした。駐車場はありません。会場の中に喫煙所はありません。",
               "The site is in and around Tsudome, a sports dome in Higashi ward, north-east Sapporo. Open 10:00–16:00. "
               "In 2026 there were tube sliders (age 4 and up, one rider) and two-person family tube sliders, a sledging slope (sledges to borrow), a snow maze, and a giant slide and food stalls indoors. "
               "You need a hat and gloves for the rides. When it is busy, some rides stop taking people early.\n\n"
               "Getting there: from Sakaemachi, the last station on the Toho subway line, take the shuttle bus or walk 15 minutes. In 2026 shuttles left Sakaemachi from 9:40 to 14:30 and Tsudome from 12:00 to 16:20, every 5–10 minutes. "
               "¥200 one way, cash only (free for primary-school children and younger); IC cards are not accepted. The stop was outside exit 2 on weekdays and exit 1 at weekends and on the holiday. There is no car park, and no smoking area on site."),
        gmaps=[gm("つどーむ", "Tsudome", 43.11576, 141.37519, "つどーむ 札幌市東区栄町885-1"),
               gm("地下鉄 栄町駅", "Sakaemachi Station", 43.11300, 141.36713, "栄町駅 札幌")],
        links=[link("official", "さっぽろ雪まつり つどーむ会場（公式）", "Snow Festival, Tsudome site (official)", U["tsudome"], U["snowfes_en"]),
               link("timetable", "つどーむ会場のシャトルバス（2026年）", "Tsudome shuttle bus (2026, Japanese)", U["shuttle"]), L_SUBWAY],
        rows=[SEASON_ROW,
              row("hours", "10:00〜16:00", "10:00–16:00", until=END),
              row("bus", "シャトルバス 栄町駅発9:40〜14:30、つどーむ発12:00〜16:20、5〜10分おき。片道200円・現金のみ（2026年）",
                  "Shuttle: from Sakaemachi 9:40–14:30, from Tsudome 12:00–16:20, every 5–10 min. ¥200 one way, cash only (2026)", until=END),
              row("train", "地下鉄 大通→栄町 13〜14分・290円（東豊線）", "Subway Odori → Sakaemachi, 13–14 min, ¥290 (Toho line)")],
        tip=T("会場とシャトルバスは公式サイト（つどーむ会場・シャトルバスのご案内。どちらも2026年の内容）、地下鉄は乗換案内（2026年12月8日・12日のダイヤ）で確認しました。",
              "Site and shuttle details are from the official site (2026 information); subway times from a route planner for 8 and 12 December 2026.")),

    tvtower=dict(
        name=T("さっぽろテレビ塔（展望台）", "Sapporo TV Tower (observation deck)"),
        kind=T("展望台", "Observation deck"),
        blurb=T("地上90mから、会場を端から端まで。日の入りの前に上がると、雪像に明かりがつくところまで見られます。",
                "The whole site end to end from 90 m up. Go up before sunset and watch the sculptures light up."),
        lat=43.06111, lng=141.35645,
        body=T("大通公園の東の端に立つテレビ塔の展望台（地上90m）からは、西へまっすぐ延びる会場を奥まで見渡せます。9:00〜22:00（最終入場21:50）、大人1,200円・小中学生600円。\n\n"
               "2月の日の入りは16:50（4日）〜17:00（11日）。その少し前に上がると、空の色が変わって雪像が照らされていくところを、暖かいガラスの内側から見られます。\n\n"
               "昼にも上がるなら、昼と夜に1回ずつ上がれる「昼・夜チケット」（大人1,700円、買った日から3日間有効）が得です。"
               "雪まつりの間は、上がるのに待つことがあります（テレビ塔のよくある質問）。荷物は預かってもらえません。",
               "The TV Tower stands at the east end of Odori Park. From its observation deck, 90 m up, you can see the whole site stretching west. Open 9:00–22:00 (last entry 21:50); adults ¥1,200, school children ¥600.\n\n"
               "Sunset in February is 16:50 (on the 4th) to 17:00 (on the 11th). Go up a little before that and watch the sky change and the sculptures light up, from the warm side of the glass.\n\n"
               "If you also want to go up by day, the day-and-night ticket (adults ¥1,700, valid for three days from purchase) lets you go up once each. "
               "There can be a wait to go up during the festival (TV Tower FAQ), and the tower does not keep bags."),
        gmaps=[gm("さっぽろテレビ塔", "Sapporo TV Tower", 43.06111, 141.35645, "さっぽろテレビ塔")],
        links=[link("official", "さっぽろテレビ塔（料金・営業時間）", "Sapporo TV Tower (hours and prices)", U["tv_price"], U["tv"] + "en/")],
        rows=[row("hours", "9:00〜22:00（展望最終入場21:50）", "9:00–22:00 (last entry 21:50)"),
              row("fee", "大人（高校生以上）1,200円、小中学生600円。昼・夜チケット 大人1,700円・小中学生800円（3日間有効）",
                  "Adults (high school and up) ¥1,200, school children ¥600. Day-and-night ticket ¥1,700 / ¥800 (valid three days)"),
              row("walk", "地下鉄「大通」駅から地上へ出てすぐ", "Right above Odori subway station")],
        tip=T("時間・料金・待ち時間・荷物のことはテレビ塔の公式サイト、日の入りは国立天文台（札幌、2027年2月）で確認しました。",
              "Hours, prices, waits and bags are from the TV Tower’s website; sunset times from the National Astronomical Observatory of Japan (Sapporo, February 2027).")),

    odorinight=dict(
        name=T("夜の大通会場（プロジェクションマッピング）", "Odori site by night (projection mapping)"),
        kind=T("ライトアップ・映像", "Lighting & projection mapping"),
        blurb=T("暗くなると、大雪像が光と映像のスクリーンに。昼に見た雪像が、まるで別のものに見えます。",
                "After dark the giant sculptures become screens for light and moving images, and look nothing like they did by day."),
        lat=43.05970, lng=141.34831,
        body=T("2026年は、5丁目の大雪像のプロジェクションマッピングが17:30〜21:45、8丁目が17:30〜20:30（どちらも毎日）。"
               "10丁目の大雪像では18:00〜21:00に来た人がボタンを押すと始まる光と音のショー、11丁目の雪ミクの雪像では18:00〜22:00に音楽にあわせたライトアップがありました。"
               "時刻と中身は毎年変わるので、公式サイトのイベントスケジュールで確かめてください。\n\n"
               "夜は人が多く、雪像の前は立ち止まって見る人で詰まります。北側の通路を西へ歩いて（2026年は一方通行）、5丁目と8丁目で1回ずつ見て、南側の通路で駅前通まで戻るのが無理のない回り方です。足もとは昼より凍っています。\n\n"
               "冷えたら、会場の休憩所か、大通駅の地下で温まって。",
               "In 2026, projection mapping on the giant sculpture in block 5 ran 17:30–21:45 and in block 8 17:30–20:30, every day. "
               "Block 10’s giant sculpture had a light-and-sound show you start with a button (18:00–21:00), and the Snow Miku sculpture in block 11 was lit to music (18:00–22:00). "
               "Times and content change every year, so check the official event schedule.\n\n"
               "Evenings are crowded, and people stop in front of each sculpture to watch. An easy way round: walk west on the north path (one-way in 2026), watch one show each in blocks 5 and 8, then come back along the south path to Ekimae-dori. The ground is icier than by day.\n\n"
               "When you get cold, warm up in one of the site’s rest areas or the underground mall beneath Odori Station."),
        gmaps=[gm("大通公園 西5丁目", "Odori Park, Nishi 5-chome", 43.05992, 141.34984, "大通公園 西5丁目"),
               gm("大通公園 西8丁目", "Odori Park, Nishi 8-chome", 43.05926, 141.34523, "大通公園 西8丁目")],
        links=[SCHEDULE, ODORI_URL],
        rows=[row("hours", "プロジェクションマッピング 5丁目17:30〜21:45、8丁目17:30〜20:30。会場のライトアップは22:00まで（2026年）",
                  "Projection mapping: block 5 17:30–21:45, block 8 17:30–20:30. Site lit until 22:00 (2026)", until=END)],
        tip=T("時刻は公式サイトのイベントスケジュール（2026年）、一方通行と22時の消灯は公式の会場マップ（2026年）で確認しました。",
              "Times are from the official 2026 event schedule; the one-way paths and 22:00 lights-out from the official 2026 site map.")),

    susukino=dict(
        name=T("すすきの会場（氷像）", "Susukino site (ice sculptures)"),
        kind=T("氷像", "Ice sculptures"),
        blurb=T("繁華街のネオンの下に、透きとおった氷の彫刻。魚を閉じこめた氷も。",
                "Clear ice carvings under the neon of the nightlife district, including blocks of ice with fish frozen inside."),
        lat=43.05440, lng=141.35300,
        body=T("すすきのの駅前通、南4条から南6条までが会場です。2026年は「すすきのアイスワールド」として氷像が60基。中に魚を閉じこめた氷や、氷彫刻コンクールの作品が並びました。ライトアップは23:00まで（最終日は22:00まで）。\n\n"
               "2026年は、車道が歩行者天国になる時間（平日15:00〜23:00、土日10:00〜23:00、最終日10:00〜22:00）に、氷像のすぐそばまで行けました。それ以外の時間は歩道から見ます。\n\n"
               "氷像は、司厨士協会や北海道氷彫刻会に入っている調理師など約200人が、会期前の丸3日間、夜に作ります（公式サイトのよくある質問）。会期前に札幌に着く人は、作っているところを見られます。\n\n"
               "大通会場からは、駅前通を南へ歩いて10分ほど。地下鉄南北線「すすきの」駅の上です。",
               "The site runs along Ekimae-dori in Susukino, from Minami 4-jo to Minami 6-jo. In 2026 the “Susukino Ice World” had 60 ice sculptures, including blocks with fish frozen inside and pieces from the ice-carving contest. Lit until 23:00 (22:00 on the last day).\n\n"
               "In 2026 the road was closed to traffic at set times (weekdays 15:00–23:00, weekends 10:00–23:00, last day 10:00–22:00), so you could walk right up to the ice. At other times you see them from the pavement.\n\n"
               "The ice sculptures are carved at night over the three full days before opening by about 200 chefs and members of Hokkaido’s ice-carving society (official FAQ). Arrive before the festival and you can watch.\n\n"
               "From the Odori site, walk south along Ekimae-dori for about 10 minutes. Susukino station on the Namboku subway line is underneath."),
        gmaps=[gm("すすきの会場（駅前通 南4〜6条）", "Susukino site (Ekimae-dori, Minami 4–6)", 43.05440, 141.35300, "すすきの交差点")],
        links=[link("official", "さっぽろ雪まつり すすきの会場（公式）", "Snow Festival, Susukino site (official)", U["susukino"], U["snowfes_en"])],
        rows=[SEASON_ROW,
              row("hours", "ライトアップ 23:00まで（最終日は22:00まで）", "Lit until 23:00 (22:00 on the last day)", until=END),
              row("walk", "歩行者天国（2026年）平日15:00〜23:00、土日10:00〜23:00、最終日10:00〜22:00", "Road closed to traffic (2026): weekdays 15:00–23:00, weekends 10:00–23:00, last day 10:00–22:00", until=END)],
        tip=T("会場・氷像の数・歩行者天国は公式サイトのすすきの会場のページ（2026年の内容）、ライトアップと制作のことは公式サイトのよくある質問で確認しました。",
              "Site, number of sculptures and road-closure times are from the official Susukino site page (2026 information); lighting and carving from the official FAQ.")),

    yuhan=dict(
        name=T("すすきので晩ごはん", "Dinner in Susukino"),
        kind=T("晩ごはん", "Dinner"),
        blurb=T("おすすめは狸小路6丁目の海鮮居酒屋「瑠玖＆魚平」。雪まつりの夜は混むので予約を。",
                "Our pick: the seafood izakaya Ruku & Uohei on Tanukikoji. Festival nights get busy, so book ahead."),
        caution=T("現金だけの店があります", "Some places take cash only"),
        lat=43.05513, lng=141.35262,
        body=T("氷像を見たら、そのまますすきので晩ごはん。雪まつりの夜は混みやすいので、行きたい店があるなら予約を。\n\n"
               "おすすめは、狸小路（たぬきこうじ）6丁目の西の角にある海鮮居酒屋「瑠玖＆魚平（るっくアンドうおへい）」。札幌にしかない店で、市場から入れる刺身を大きめに切って出します。その日の刺身から3点を選ぶ盛り合わせ（1,680円）に、生ほっけのフライ（950円）や活つぶ貝焼き（850円）など北海道の魚を足して、ひとり2,500円前後。英語と中国語のメニューがあり、カード・PayPayが使えます。お酒を頼むとお通し350円。料理と飲み物のラストオーダーは21:45。雪まつりの週は混むので、ネット予約（ぐるなび・ホットペッパー）か電話（011-261-5188）で席を取っておきましょう。すすきの会場から北西へ歩いて8分ほどです。\n\n"
               "会場の北の端、南4条西4丁目の「ココノ ススキノ」は、3階（フード＆アミューズメント）が11:00〜23:00、4階（ダイニング＆バー）が11:00〜24:00。地下の食料品とスーパーは21:00まで。\n\n"
               "味噌ラーメンなら、南5条西3丁目の「元祖さっぽろラーメン横丁」。細い路地に小さな店が並びます。店ごとの時間は店で確かめてください。ジンギスカン（羊肉の焼き肉）やスープカレーの店も、この一帯にそろいます。\n\n"
               "帰りは、地下鉄南北線「すすきの」駅から「大通」駅まで2分、札幌駅のある「さっぽろ」駅まで4分（どちらも210円）。さっぽろ行きの最終は0:14発です。",
               "After the ice, stay in Susukino for dinner. Festival nights get busy, so book if you have somewhere in mind.\n\n"
               "We recommend Ruku & Uohei, a seafood izakaya on the west corner of Tanukikoji 6-chome. It is a Sapporo-only place that cuts its market-fresh sashimi in generous slices. Pick three kinds from the day’s sashimi (¥1,680), add Hokkaido fish such as fried fresh hokke (¥950) or grilled whelk (¥850), and expect around ¥2,500 a head. There are English and Chinese menus, and cards and PayPay are accepted. If you order alcohol there is a ¥350 table charge (otoshi). Last orders for food and drinks are at 21:45. Festival week is busy, so book online (Gurunavi or Hot Pepper) or by phone (011-261-5188). It is about eight minutes’ walk north-west of the Susukino site.\n\n"
               "At the north end of the site, at Minami 4-jo Nishi 4-chome, the Cocono Susukino building has restaurants on the 3rd floor (food and amusement, 11:00–23:00) and 4th floor (dining and bars, 11:00–24:00). The basement food floor and supermarket close at 21:00.\n\n"
               "For miso ramen, try Ganso Sapporo Ramen Yokocho at Minami 5-jo Nishi 3-chome, a narrow alley of small shops; hours vary by shop. Jingisukan (grilled lamb) and soup curry are all around these blocks too.\n\n"
               "To get back, Susukino station on the Namboku line is 2 minutes from Odori and 4 from Sapporo (both ¥210). The last train to Sapporo leaves at 0:14."),
        gmaps=[gm("居酒屋 瑠玖＆魚平", "Ruku & Uohei (izakaya)", 43.05685, 141.34835, "居酒屋 瑠玖＆魚平 札幌"),
               gm("ココノ ススキノ", "Cocono Susukino", 43.05513, 141.35262, "ココノ ススキノ"),
               gm("元祖さっぽろラーメン横丁", "Ganso Sapporo Ramen Yokocho", 43.05463, 141.35433, "元祖さっぽろラーメン横丁")],
        links=[link("info", "瑠玖＆魚平（店のページ・予約）", "Ruku & Uohei (shop page, booking; Japanese)", U["ruku"]),
               link("official", "ココノ ススキノ（営業時間）", "Cocono Susukino (hours, Japanese)", U["cocono"]), L_SUBWAY],
        rows=[row("hours", "瑠玖＆魚平：平日16:00〜22:30、土日祝11:30〜22:30（L.O.21:45）", "Ruku & Uohei: weekdays 16:00–22:30, weekends and holidays 11:30–22:30 (last orders 21:45)"),
              row("hours", "ココノ ススキノ 3階11:00〜23:00、4階11:00〜24:00（店によって違います）", "Cocono Susukino: 3F 11:00–23:00, 4F 11:00–24:00 (varies by shop)"),
              row("train", "すすきの→さっぽろ 4分・210円（地下鉄南北線）。最終0:14発", "Susukino → Sapporo, 4 min, ¥210 (Namboku line). Last train 0:14"),
              row("pay", "瑠玖＆魚平はカード・PayPay可（お酒を頼むとお通し350円）。横丁の小さな店は現金だけのことがあります", "Ruku & Uohei takes cards and PayPay (¥350 table charge with alcohol). Small shops in the ramen alley may take cash only")],
        tip=T("瑠玖＆魚平の時間・支払い・値段は店が載せているぐるなび・ホットペッパーのページと店頭のメニュー（2026年12月）、ココノ ススキノの時間は公式サイト、地下鉄は乗換案内（2026年12月8日のダイヤ）で確認しました。ラーメン横丁の店の時間は、店で確かめてください。",
              "Ruku & Uohei’s hours, payment and prices are from the shop’s own Gurunavi and Hot Pepper pages and its menu (December 2026); Cocono Susukino hours are from its website; subway times from a route planner for 8 December 2026. Check the ramen shops’ hours at the door.")),
)

# ---------------------------------------------------------------------------
# コースごとの時間割
#   pre: 名前のすぐ下に出る段落、time: いちばん下の行、notices・rows は共通部分の前に足す
# ---------------------------------------------------------------------------
DAY = dict(
    file="yukimatsuri.json", course="day",
    order=["odori1", "odori4", "odori7", "odori9", "tsudome", "tvtower", "odorinight", "susukino", "yuhan"],
    spots=dict(
        odori1=dict(
            pre=T("9時すぎにホテルを出て、テレビ塔の下の1丁目から。昼のうちに雪像を1丁目から11丁目まで見て、午後はつどーむの雪の滑り台、日の入りにテレビ塔、夜はプロジェクションマッピングとすすきのの氷像。21時ごろホテルに戻ります。",
                  "Leave your hotel a little after 9:00 and start in block 1, under the TV Tower. See the sculptures from block 1 to block 11 by daylight, the snow slides at Tsudome in the afternoon, sunset from the TV Tower, then projection mapping and the Susukino ice at night. Back at your hotel around 21:00."),
            notices=[N_BEFORE, N_2026, N_ENDED, N_COLD, N_BAG, N_SUBWAY],
            time=(VIS, "9:30〜10:00", "9:30–10:00")),
        odori4=dict(time=(VIS, "10:00〜10:50", "10:00–10:50")),
        odori7=dict(
            pre=T("12時前の早めのお昼を、8丁目の屋台で。", "An early lunch at the block 8 stalls, before noon."),
            time=(VIS, "10:50〜11:50（お昼を含む）", "10:50–11:50 (including lunch)")),
        odori9=dict(
            pre=T("12:45ごろ、西11丁目駅から地下鉄でつどーむへ。", "Around 12:45, take the subway from Nishi-11-chome to Tsudome."),
            time=(VIS, "11:50〜12:45", "11:50–12:45")),
        tsudome=dict(
            pre=T("西11丁目12:51発の東西線で大通へ行き、東豊線に乗り換えて栄町13:15着（土曜は12:50発、同じ13:15着）。栄町駅からシャトルバスで会場へ。帰りは15:20ごろのシャトルバスで栄町へ戻り、15:35発の地下鉄で大通15:48着。",
                  "Take the 12:51 Tozai line from Nishi-11-chome to Odori and change to the Toho line, reaching Sakaemachi at 13:15 (12:50 on Saturdays, same arrival). Shuttle bus to the site. Come back on a shuttle around 15:20 and the 15:35 subway, reaching Odori at 15:48."),
            notices=[N_TSUDOME_WEEKEND],
            rows=[row("train", "行き 西11丁目12:51→（大通で乗り換え）→栄町13:15、290円。帰り 栄町15:35→大通15:48、290円",
                      "Out: Nishi-11-chome 12:51 → (change at Odori) → Sakaemachi 13:15, ¥290. Back: Sakaemachi 15:35 → Odori 15:48, ¥290")],
            time=(VIS, "13:30〜15:20", "13:30–15:20")),
        tvtower=dict(
            pre=T("大通駅から地上に出て、テレビ塔へ。日の入りの少し前に展望台へ上がります。", "Up from Odori Station to the TV Tower, and onto the deck a little before sunset."),
            time=(VIS, "16:00〜16:55（日の入り16:50〜17:00）", "16:00–16:55 (sunset 16:50–17:00)")),
        odorinight=dict(
            pre=T("17:30の5丁目のプロジェクションマッピング（2026年の時刻）に合わせて、北側の通路を西へ。8丁目でも1回見て、南側の通路で駅前通まで戻ります。",
                  "Walk west along the north path for the 17:30 projection mapping in block 5 (2026 time). Watch block 8 too, then come back along the south path to Ekimae-dori."),
            time=(VIS, "17:00〜18:30", "17:00–18:30")),
        susukino=dict(
            pre=T("駅前通を南へ10分。", "Ten minutes south along Ekimae-dori."),
            time=(VIS, "18:45〜19:30", "18:45–19:30")),
        yuhan=dict(time=(VIS, "19:30〜21:00", "19:30–21:00")),
    ),
)

NIGHT = dict(
    file="yukimatsuri-night.json", course="night",
    order=["tvtower", "odori1", "odori4", "odori7", "odori9", "susukino", "yuhan"],
    spots=dict(
        tvtower=dict(
            pre=T("昼は小樽や温泉など、ほかの場所で過ごした日に。16時ごろテレビ塔へ行き、日の入りの前に会場を上から見ます。明かりがついたら下りて、照らされた雪像を1丁目から11丁目へ。すすきのの氷像を見て晩ごはん、22時ごろホテルに戻ります。",
                  "For a day spent elsewhere, such as Otaru or a hot spring. Reach the TV Tower around 16:00 and look over the site before sunset. Once the lights come on, walk the lit sculptures from block 1 to block 11, then the Susukino ice and dinner. Back at your hotel around 22:00."),
            notices=[N_BEFORE, N_2026, N_ENDED, N_COLD, N_BAG],
            time=(VIS, "16:00〜16:50（日の入り16:50〜17:00）", "16:00–16:50 (sunset 16:50–17:00)")),
        odori1=dict(photos=PHOTOS["odori1"][3:] + PHOTOS["odori1"][:3],     # 夜の写真を先に
                    time=(VIS, "16:50〜17:15", "16:50–17:15")),
        odori4=dict(
            pre=T("5丁目のプロジェクションマッピングは17:30から（2026年）。1回見てから西へ。", "Projection mapping in block 5 starts at 17:30 (2026). Watch one show, then carry on west."),
            photos=PHOTOS["odorinight"][1:3] + PHOTOS["odori4"],     # 夜のコースは夜の大雪像の写真を先に
            time=(VIS, "17:15〜17:50", "17:15–17:50")),
        odori7=dict(
            pre=T("8丁目の屋台で軽く食べて、8丁目のプロジェクションマッピング（2026年は17:30〜20:30）も。",
                  "A snack at the block 8 stalls, and block 8’s projection mapping too (17:30–20:30 in 2026)."),
            photos=PHOTOS["odorinight"][0:1] + PHOTOS["odorinight"][3:4] + PHOTOS["odori7"],
            time=(VIS, "17:50〜18:40（軽い食事を含む）", "17:50–18:40 (including a snack)")),
        odori9=dict(
            pre=T("10丁目の光と音のショーと11丁目のライトアップは18:00から（2026年）。見たら南側の通路で駅前通まで戻ります（15分ほど）。",
                  "Block 10’s show and block 11’s lighting start at 18:00 (2026). Then walk back along the south path to Ekimae-dori (about 15 minutes)."),
            time=(VIS, "18:40〜19:15", "18:40–19:15")),
        susukino=dict(
            pre=T("駅前通を南へ10分。", "Ten minutes south along Ekimae-dori."),
            time=(VIS, "19:30〜20:15", "19:30–20:15")),
        yuhan=dict(time=(VIS, "20:15〜21:45", "20:15–21:45")),
    ),
)


def spot(C, no, sid):
    b, o = S[sid], C["spots"][sid]
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for l in ("ja", "en"):
        parts = [b["name"][l]] + ([pre[l]] if pre else []) + [b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": b["name"], "kind": b["kind"], "blurb": b["blurb"]}
    if b.get("caution"):
        out["caution"] = b["caution"]
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b["links"],
               notices=o.get("notices", []),
               info={"rows": o.get("rows", []) + b["rows"], "cash": sid == "tsudome", "tip": b["tip"], "checked": CHECKED},
               photos=o.get("photos", PHOTOS[sid]))
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


for C in (DAY, NIGHT):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in C["order"]]
    if C is DAY:
        sections = [{"first": N["odori1"], "last": N["odori9"], "area": T("大通会場・昼", "Odori site · daytime"), "title": T("昼の雪像を、1丁目から11丁目へ", "The sculptures by day, from block 1 to block 11")},
                    {"first": N["tsudome"], "last": N["tsudome"], "area": T("つどーむ会場", "Tsudome site"), "title": T("地下鉄とシャトルバスで、雪の滑り台へ", "Subway and shuttle bus to the snow slides")},
                    {"first": N["tvtower"], "last": N["odorinight"], "area": T("大通会場・夜", "Odori site · evening"), "title": T("テレビ塔で日の入り、プロジェクションマッピング", "Sunset from the TV Tower, then projection mapping")},
                    {"first": N["susukino"], "last": N["yuhan"], "area": T("すすきの", "Susukino"), "title": T("氷像と晩ごはん", "Ice sculptures and dinner")}]
        hints = [
            h("tvtower", {"none": ns("tsudome")},
              "つどーむに行かない日は、13時から16時を、札幌市内のマップの時計台・赤れんが庁舎・二条市場か、ホテルでひと休みに。16時ごろテレビ塔に来れば、日の入りに間に合います。",
              "Skipping Tsudome? Spend 13:00–16:00 at the Clock Tower, the Red Brick Office or Nijo Market (Central Sapporo map), or rest at your hotel. Be at the TV Tower around 16:00 for sunset."),
            h("odorinight", {"none": ns("tvtower")},
              "テレビ塔に上がらない日は、16:30ごろに1丁目から歩きはじめると、明かりがつくところを会場の中で見られます。",
              "Not going up the TV Tower? Start walking from block 1 around 16:30 and watch the lights come on from inside the site."),
        ]
        note = "「朝から」。9時すぎにホテルを出る。大通会場1〜11丁目（昼）→8丁目の屋台でお昼→西11丁目12:51の地下鉄でつどーむ→15:35の地下鉄で大通→テレビ塔で日の入り→夜の大通会場（プロジェクションマッピング）→すすきの会場→晩ごはん。"
        focus = {"first": 1, "last": N["yuhan"], "skip": ns("tsudome")}
    else:
        sections = [{"first": N["tvtower"], "last": N["tvtower"], "area": T("テレビ塔", "TV Tower"), "title": T("日の入りの前に、会場を上から", "The whole site from above, before sunset")},
                    {"first": N["odori1"], "last": N["odori9"], "area": T("大通会場・夜", "Odori site · evening"), "title": T("照らされた雪像を、1丁目から11丁目へ", "The lit sculptures, from block 1 to block 11")},
                    {"first": N["susukino"], "last": N["yuhan"], "area": T("すすきの", "Susukino"), "title": T("氷像と晩ごはん", "Ice sculptures and dinner")}]
        hints = []
        note = "「夕方から」。16時ごろテレビ塔→夜の大通会場1〜11丁目（プロジェクションマッピング・屋台）→すすきの会場→晩ごはん→22時ごろホテルへ。"
        focus = None
    data = {
        "id": "yukimatsuri", "course": C["course"],
        "_note": "さっぽろ雪まつり（季節限定。yukimatsuri/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "2027年の会期は2月4日〜11日。雪像・催し・時刻は2026年の実績。写真はすべて Wikimedia Commons（一覧は scripts/yukimatsuri_web_photos.json）。"
                 + "info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。このファイルは scripts/build_yukimatsuri_data.py で作る（直接直さない）。",
        "sections": sections,
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ（全部）。", "defaultMode": "pick",
                 "picks": picks, "defaultPicks": picks, "auto": {}, "hints": hints},
        "photoBase": "../images/yukimatsuri/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    if focus:
        data["focus"] = focus
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"], len(s["photos"])) for s in data["spots"]])
