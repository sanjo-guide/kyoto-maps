#!/usr/bin/env python3
"""支笏湖と千歳（札幌から日帰り／飛行機の日）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_shikotsu_data.py   （そのあと python3 scripts/sync_shikotsu.py）
- data/routes/shikotsu.json          … late   ＝札幌から日帰り（9時台に出る）。千歳水族館→11:48のバスで支笏湖→お昼・ビジターセンター・山線鉄橋・湖畔の温泉→15:45のバス（7か所）
- data/routes/shikotsu-airport.json  … airport＝飛行機の日。札幌のホテルを出て新千歳空港に荷物を預け、11:35のバスで支笏湖→15:45か17:45のバスで空港へ戻る（6か所）
- data/routes/shikotsu-hyoto.json    … hyoto  ＝千歳・支笏湖氷濤まつりの日（2027年1月30日〜2月23日）。水族館→支笏湖→温泉→まつりの昼と夜→18:30の氷濤BLUE LINER（8か所）
  どれで開くかは日付で決める（1月30日〜2月23日は hyoto、ほかは late。scripts/sync_shikotsu.py の HYOTO_FROM / HYOTO_TO）
- 起点は札幌駅〜大通〜すすきののホテル（北海道のマップの決まり）。「札幌から温泉」（sapporo-onsen）では支笏湖を日帰りに入れなかったが、
  冬ダイヤでも千歳駅前・新千歳空港から1日4往復あり（千歳駅前 8:38・11:48・14:43・16:45発、支笏湖 9:35・12:50・15:45・17:45発）、
  千歳までは快速エアポートで30分なので、バスの時刻に合わせれば札幌から無理なく1日になると判断した（2026-12-06）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 時刻：JR は乗換案内の2026年12月8日（火）・12日（土）のダイヤ（JR北海道は2027年3月にダイヤ改正があるので、そのあと確かめ直す）。
  中央バスは2026年12月11日改正の冬ダイヤ（停留所ごとの公式の時刻表 PDF。支笏湖・新千歳空港28番・千歳駅前）。4月1日からは夏ダイヤになる
- 写真：札幌駅（快速エアポート、2026-12-01。駅前の夜の2枚は札幌市内のマップと同じ 2026-12-03）と新千歳空港はオーナーの写真（2026-12-01 撮影。<スポットのid>-<番号>.jpg）。
  ほかは Wikimedia Commons（images/shikotsu/<スポットのid>-w<番号>.jpg、一覧は scripts/shikotsu_web_photos.json）。
  休暇村支笏湖の写真は Commons になく、温泉のスポットは冬の湖畔の写真を使っている（本文にそう書いた）
- 文章は中立に（だれかが行った・食べたとは書かない）。店名は、支笏湖の運営協議会（支笏湖観光情報サイト）と新千歳空港の公式サイトで時間を確かめた店だけ。
  2026-12-06 に、支笏湖ならではの料理（ヒメマス＝チップ）・評判（食べログの点数と口コミの傾向）・値段で選び直した（点数はページに書かない）。
  レイクサイドキッチン トントンは公式サイトのドメインが売りに出ていて、食べログも「休業中」なので入れていない
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/shikotsu"
CHECKED = "2026-12-06"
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
    """確かめた乗換案内（Yahoo!路線情報）の検索結果のURL。day は '2026-12-08' の形"""
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": {"d": 1, "l": 2, "a": 4}[kind],
         "ticket": "ic", "expkind": 1, "shin": 1, "ex": 1, "lb": 1, "al": 1, "hb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


def ls(n):
    """支笏湖観光情報サイト（一般社団法人 国立公園支笏湖運営協議会）の観光情報のページ"""
    return f"https://lake-shikotsu.jp/archives/info/{n}.html"


WEB = json.load(open(f"{R}/scripts/shikotsu_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
# オーナーの写真（2026-12-01 撮影）を先に。Commons の写真は W(...) の後ろ
PHOTOS = {
    "sapporo": ["sapporo-2.jpg", "sapporo-1.jpg", "sapporo-3.jpg"],
    "airport": ["airport-1.jpg", "airport-2.jpg", "airport-4.jpg", "airport-5.jpg"] + W("airport"),
}
for k in ("aquarium", "chitose", "onsengai", "vc", "tekkyo", "onsen", "hyoto"):
    PHOTOS[k] = W(k)

D1, D2 = "2026-12-08", "2026-12-12"     # 乗換案内で確かめた日：火曜と土曜
BUS = "支笏湖〔中央バス〕"
TT = "https://www.chuo-bus.co.jp/city_route/timetable/pdf_download.pdf?"


def tt(name, pdf):
    return TT + urllib.parse.urlencode({"teiname": name, "displist": pdf, "hdnki": "20261211"})


U = dict(
    bus_shikotsu=tt("支笏湖", "20261211_3_P238820_支笏湖.pdf"),
    bus_ap28=tt("新千歳空港", "20261211_3_P250020_新千歳空港28番.pdf"),
    bus_chitose=tt("千歳駅前", "20261211_3_千歳駅前.pdf"),
    bus_index="https://www.chuo-bus.co.jp/city_route/timetable/index.20261211.php",
    bus_summer="https://www.chuo-bus.co.jp/city_route/pdf/chitose.pdf",
    bus_chitose_page="https://www.chuo-bus.co.jp/city_route/course/chitose/",
    aq="https://chitose-aq.jp/", aq_ticket="https://chitose-aq.jp/info/ticket.html", aq_access="https://chitose-aq.jp/info/access.html",
    aq_service="https://chitose-aq.jp/info/service.html", aq_wheel="https://chitose-aq.jp/map/outside.html", aq_about="https://chitose-aq.jp/info/about.html",
    vc="https://shikotsukovc.sakura.ne.jp/", vc_map="https://shikotsukovc.sakura.ne.jp/img/shikotsuko_map2026.pdf",
    vc_ls=ls(167), yamasen=ls(177), kohan_eki=ls(162),
    shikotsuso=ls(249), showa=ls(220), memere=ls(272), logbear=ls(211), kotobuki=ls(279), boat=ls(607),
    chip="https://lake-shikotsu.jp/enjoy04.html",
    ls_top="https://lake-shikotsu.jp/",
    qk="https://www.qkamura.or.jp/shikotsu/oneday/", qk_faq="https://www.qkamura.or.jp/shikotsu/faq/",
    qk_en="https://hotel.qkamura.or.jp/en/shikotsuko/",
    mu="https://www.mizunouta.com/daytrip/", mu_faq="https://www.mizunouta.com/faq/",
    ship="https://shikotsu-ship.co.jp/",
    hyoto="https://hyoutou-special.asia/", hyoto_price="https://hyoutou-special.asia/2026/07/02/news-price",
    blueliner="https://www.sakkan.com/lp/hyoutou-bus/", hyoto_vh="https://www.visit-hokkaido.jp/event/detail_11029.html",
    locker="https://www.hokkaido-airports.com/ja/new-chitose/service/baggage/locker/",
    checkroom="https://www.hokkaido-airports.com/ja/new-chitose/service/baggage/baggage-checkroom/",
    ramen="https://www.hokkaido-airports.com/ja/new-chitose/special/airport-noodle/",
    ramen_shop="https://www.hokkaido-airports.com/ja/new-chitose/spend/shop/146/",
    ap_bus="https://www.hokkaido-airports.com/ja/new-chitose/access/bus/",
    railpass="https://www.jrhokkaido.co.jp/global/english/ticket/railpass/index.html",
    jr_info="https://www3.jrhokkaido.co.jp/webunkou/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s0012.html", sun_jan="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s0001.html",
    sun_feb="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s0002.html",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("札幌→千歳 平日（火）", q("札幌", "千歳", D1, "09:05"), "快速エアポート44号 札幌9:18→千歳9:49、1,040円（IC）。11:00→11:29（快速エアポート64号）"),
    ("札幌→千歳 土曜", q("札幌", "千歳", D2, "09:05"), "平日と同じ（9:18→9:49、11:00→11:29）"),
    ("札幌→新千歳空港 平日（火）", q("札幌", "新千歳空港", D1, "09:45"), "快速エアポート50号 札幌9:49→（千歳10:20・南千歳10:24）→新千歳空港駅、乗車38分、空港の建物まで歩いて10:36着。1,230円（IC）。次は10:00発"),
    ("札幌→新千歳空港 土曜", q("札幌", "新千歳空港", D2, "09:45"), "平日と同じ（9:49発、乗車38分、10:36着）"),
    ("千歳→札幌 夕方", q("千歳", "札幌", D1, "16:30"), "16:37→17:08（快速エアポート131号）、16:49→17:21、1,040円（12日（土）も同じ）"),
    ("千歳→札幌 18時台", q("千歳", "札幌", D1, "18:28"), "18:37→19:09（快速エアポート151号）、18:49→19:20、19:01→19:33（12日（土）も同じ）"),
    ("千歳→札幌 19時台", q("千歳", "札幌", D1, "19:20"), "19:25→19:55（快速エアポート159号）、19:37→20:08（12日（土）も同じ）"),
    ("千歳→札幌 20時台", q("千歳", "札幌", D1, "20:20"), "20:27→20:58（快速エアポート169号）、20:39→21:12"),
    ("千歳→札幌 最終", q("千歳", "札幌", D1, "23:59", "l"), "23:00→23:32（快速エアポート193号）、最終23:09→23:51（千歳線 普通）"),
    ("新千歳空港→札幌 夕方", q("新千歳空港", "札幌", D1, "16:40"), "空港の建物16:45発（新千歳空港駅まで歩く）→札幌17:33、1,230円"),
    ("新千歳空港→札幌 夜", q("新千歳空港", "札幌", D1, "19:30"), "空港の建物19:33発→新千歳空港駅19:42発 快速エアポート163号→札幌20:20。次は特別快速で札幌20:24着（12日（土）も同じ）"),
    ("新千歳空港→札幌 最終", q("新千歳空港", "札幌", D1, "23:59", "l"), "特別快速エアポート195号で札幌23:54着が最後"),
    ("千歳→支笏湖 バス（乗換案内）", q("千歳", BUS, D2, "11:30"), "千歳駅前11:48発 空4 支笏湖線→支笏湖12:32、1,140円"),
    ("千歳→支笏湖 朝のバス（乗換案内）", q("千歳", BUS, D1, "08:30"), "千歳駅前8:38発→支笏湖9:22、1,140円"),
    ("新千歳空港→支笏湖 バス（乗換案内）", q("新千歳空港", BUS, D1, "11:20"), "新千歳空港28番11:35発→千歳駅前11:48→支笏湖12:32、1,260円（12日（土）も同じ）"),
    ("支笏湖→千歳・新千歳空港 バス（乗換案内）", q(BUS, "新千歳空港", D2, "15:40"), "支笏湖15:45発→千歳駅前16:23→新千歳空港28番16:34。17:45発→千歳駅前18:23→空港18:34。支笏湖→空港1,260円"),
    ("中央バス 支笏湖 停留所時刻表（2026年12月11日改正）", U["bus_shikotsu"], "空4 新千歳空港ゆき（千歳駅前経由）：平日も土日祝も 9:35・12:50・15:45・17:45（17:45は1/1運休）"),
    ("中央バス 新千歳空港28番 停留所時刻表（2026年12月11日改正）", U["bus_ap28"], "空4 支笏湖ゆき：平日 8:25・11:35・14:30・16:30、土日祝も同じ（8:25は1/1運休）。12/29〜1/3は日曜・祝日ダイヤ"),
    ("中央バス 千歳駅前 停留所時刻表（2026年12月11日改正、4ページ目）", U["bus_chitose"], "空4 支笏湖ゆき：8:38・11:48・14:43・16:45（平日・土日祝とも）"),
    ("中央バス 千歳路線 時刻表（2026夏ダイヤ・2026年4月1日改正）", U["bus_summer"], "支笏湖線 運賃（大人片道）：新千歳空港→支笏湖1,260円、支笏湖→千歳駅前1,140円。夏ダイヤは土日祝に空港9:35・12:35発の支笏湖ゆきが加わる。千歳駅前のりば：西口④が支笏湖ゆき、⑤が新千歳空港ゆき。千円札は乗務員に申し出て紙幣の入口へ"),
    ("中央バス 冬ダイヤの停留所時刻表の案内", U["bus_index"], "【2026年12月11日改正時刻表】一部時刻が変更"),
    ("新千歳空港 バスのりば（支笏湖観光船のサイトのアクセス案内）", U["ship"], "路線バス：新千歳空港バスターミナル28番（国内線）、66番（国際線）、千歳駅前→支笏湖。冬でも凍らない最北の不凍湖"),
    ("サケのふるさと 千歳水族館 営業・料金", U["aq_ticket"], "通常9:00〜17:00（2026年3月1日〜11月30日）。冬季時短10:00〜16:00（2026/12/1〜12/28、2027/1/2〜1/11、2/1〜2/28）。休館：2026/12/29〜2027/1/1、メンテナンス休館 2027/1/12〜1/31。大人800円、高校生500円、小中学生300円"),
    ("千歳水族館 アクセス", U["aq_access"], "JR千歳駅から徒歩15分（約900m）。道の駅サーモンパーク千歳内、千歳市花園2丁目312"),
    ("千歳水族館 サービスガイド", U["aq_service"], "コインロッカー1階入口付近（100円返金式、入館者のみ）。入らない荷物は受付で相談。館内6か所でQRコードの多言語案内（日英韓繁簡タイ）。当日は再入館可"),
    ("千歳水族館 インディアン水車", U["aq_wheel"], "水車の設置は例年7月中旬、捕獲開始は8月20日ごろ、終了は12月上旬（2024年は7/21設置、12/6撤去）。大雨のあとはサケが多い"),
    ("千歳水族館について", U["aq_about"], "北海道最大の淡水水槽。千歳川の水中を直接見る日本初の「水中観察ゾーン」"),
    ("支笏湖ビジターセンター（公式）", U["vc"], "開館 9:00〜17:30（4〜11月）、9:30〜16:30（12〜3月）。休館 12〜3月は火曜（祝日なら翌日）、年末年始"),
    ("支笏湖ビジターセンター（支笏湖観光情報サイト）", U["vc_ls"], "12〜3月の火曜休館は氷濤まつり期間中は休みなし。入館無料"),
    ("支笏湖温泉散策マップ・商店街MAP（ビジターセンター、2026年7月）", U["vc_map"], "ゆっくり散策コース 周回約1時間（ビジターセンター→山線鉄橋→親水広場→休暇村広場→湖畔橋→山線鉄橋）。山線鉄橋は北海道現役最古の鉄橋。日帰り入浴：休暇村支笏湖・水の謌・丸駒温泉旅館。千歳観光連盟 支笏湖支所（案内所）10:00〜18:00（年末年始休業）、手荷物預かりあり"),
    ("山線鉄橋（支笏湖観光情報サイト）", U["yamasen"], "明治32年に空知川の「第一空知川橋梁」として架けられ、大正12年に王子製紙の軽便鉄道用に移設された英国製ダブルワーレントラス橋。軽便鉄道は明治41年〜昭和26年"),
    ("王子軽便鉄道ミュージアム 山線湖畔驛", U["kohan_eki"], "9:00〜17:00（4〜11月）、9:30〜16:00（12〜3月）。12〜3月は火曜休み（祝日なら翌日）、12/29〜1/3休み。無料"),
    ("民宿・食事 支笏荘", U["shikotsuso"], "先代から受け継ぐ自家製の味噌を使った味噌ラーメン。11:00〜15:00（LO14:30）、不定休、0123-25-2718"),
    ("支笏湖チップを楽しむ（支笏湖観光情報サイト）", U["chip"], "チップ（ヒメマス）料理の店：お食事処 支笏荘＝創業60年以上の老舗、チップ定食（姿焼きと刺身）、半身のチップをフライで食べるひめますランチ。御食事処 寿＝チップ寿司、1日10食限定の姫ます焼きセット（姿焼き・寿司4貫・マリネ・チップとそばの磯部巻きなど6品）。ポロピナイ食堂・レイクサイドキッチントントンも掲載"),
    ("昭和物産", U["showa"], "ヒメマス魚醤を使用した昔ながらのラーメン。11:00〜、不定休、080-6074-7873"),
    ("memere", U["memere"], "レストランとテイクアウトショップに分かれた店。10:00〜17:30（LO17:00）、テイクアウト9:00〜17:30、不定休、0123-25-2731"),
    ("LOG BEAR", U["logbear"], "丸太小屋の自家焙煎珈琲館（2階は宿の客室）。9:00〜22:00（LO21:30）、不定休"),
    ("お食事処 寿", U["kotobuki"], "口に入れた瞬間にとけるチップ寿司。チップの刺身・塩焼き・丼もの・そばも。10:30〜17:00。定休 12月〜4月中旬（氷濤祭り期間中は営業）、0123-25-2642"),
    ("水中観光船（支笏湖観光情報サイト）", U["boat"], "4月中旬〜11月上旬、9:00〜17:00（30分間隔、季節で変動）、大人2,000円・小学生1,000円"),
    ("支笏湖観光船（公式）", U["ship"], "2026年度は営業終了。2026年10月16日〜11月3日は9:00〜最終15:30発。水中観光船は約30分"),
    ("休暇村支笏湖 日帰り入浴", U["qk"], "受付11:00〜14:30（15:00まで）、毎週火曜・水曜休業。大人800円、小学生400円。シャンプー・ボディソープ・コンディショナーあり、タオルは持参。日帰りのレストラン・喫茶はなし。入浴着の貸し出しあり（傷あとなどのある人向け）。タトゥーの記載なし"),
    ("休暇村支笏湖 よくある質問", U["qk_faq"], "日帰りのレストラン・喫茶の営業はなし。バス停からの送迎は宿泊客のみ"),
    ("しこつ湖鶴雅リゾートスパ 水の謌 日帰り", U["mu"], "ランチビュッフェは土日祝のみ（2026/4/1〜2027/3/31）、1部11:30〜12:40・2部13:00〜14:10。ランチ＋日帰り入浴 大人4,500円。日帰り入浴11:30〜15:00、入浴だけは不可、タオル付き"),
    ("水の謌 よくある質問", U["mu_faq"], "入れ墨・タトゥー（シール類含む）は大浴場の利用不可。日帰り入浴は昼食とのセット"),
    ("2027 千歳・支笏湖氷濤まつり（公式）", U["hyoto"], "2027年1月30日（土）〜2月23日（火・祝）、10:00〜20:00、ライトアップ16:30〜20:00。入場料 平日 中学生以上1,000円、土日祝 中学生以上3,000円（小学生以下無料）。支払い 現金・各種クレジット・PayPay"),
    ("氷濤まつり 入場料金改定のお知らせ", U["hyoto_price"], "次回から 平日1,000円（据え置き）、土日祝1,000円→3,000円"),
    ("氷濤BLUE LINER（札幌観光バス）", U["blueliner"], "2027/1/30〜2/23。片道2,000円、事前予約制（前日20:30まで、当日不可、便の変更不可）。往路 新千歳空港国内線1F 9:00・10:30・11:00・13:00・14:00・14:30・15:00・16:30・17:10 → JR千歳駅東口（7番）20分後 → 支笏湖温泉。復路 支笏湖温泉 11:30・12:30・13:30・15:00・16:00・16:30・17:00・18:15・18:30・19:30・20:30 → JR千歳駅45分後 → 空港（20:30発は千歳駅まで）"),
    ("氷濤まつり（北海道観光振興機構）", U["hyoto_vh"], "2027/1/30-2/23、10:00-20:00（ライトアップ16:30-20:00）、期間中無休"),
    ("新千歳空港 コインロッカー・バゲッジポート", U["locker"], "コインロッカー 使用期限3日、12時間ごとに300・400・500・800・900円。バゲッジポート（大型荷物）1時間200円、以降30分ごとに100円、交通系ICカードやQRコード決済のみ"),
    ("新千歳空港 手荷物一時預かり", U["checkroom"], "国内線ターミナルビル1F、7時〜20時。小（〜120cm）400円/日、中（120〜200cm）600円/日、大（200cm〜）1,000円/日"),
    ("新千歳空港 北海道ラーメン道場（えびそば一幻）", U["ramen_shop"], "国内線ターミナルビル3F、9時〜21時（ラストオーダー20時30分）。道場のほかの店も多くが9時〜21時"),
    ("新千歳空港 ラーメン特集", U["ramen"], "北海道ラーメン道場の店：雪あかり、けやき、白樺山荘、札幌飛燕、一幻、梅光軒、空、弟子屈ラーメン など"),
    ("日の入り（札幌）12月", U["sun_dec"], "12/1 16:01、12/10 16:00、12/31 16:09"),
    ("日の入り（札幌）1月", U["sun_jan"], "1/1 16:10、1/30 16:44"),
    ("日の入り（札幌）2月", U["sun_feb"], "2/1 16:46、2/10 16:58、2/23 17:15"),
    ("JR北海道 レールパス", U["railpass"], "Hokkaido Rail Pass：JR北海道の全線（バスは含まない）"),
]]

JR = link("timetable", "JR北海道 運行情報", "JR Hokkaido service status", U["jr_info"])
BUSL = link("timetable", "中央バス 支笏湖の時刻表（冬ダイヤ・PDF）", "Chuo Bus timetable at Shikotsuko (winter, PDF, Japanese)", U["bus_shikotsu"])

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_WINTER = notice(
    "冬の支笏湖へ行くとき", "Visiting Lake Shikotsu in winter",
    "湖は冬も凍りませんが、湖畔の道は雪と氷です。底に溝の深い、滑りにくい靴と手袋・帽子を。12月は16時ごろに日が沈み、湖畔はすぐ暗くなります。雪の日はバスも電車も遅れるので、帰りは乗るバスを先に決めておきます。",
    "The lake does not freeze, but the lakeside paths are snow and ice. Wear boots with deep-tread soles, gloves and a hat. In December the sun sets around 16:00 and the shore gets dark quickly. Buses and trains run late on snowy days, so settle on your bus back early.",
    start="2026-11-25", to="2027-03-31")
N_TUEWED = notice(
    "火曜・水曜は温泉が休み", "No hot spring on Tuesdays and Wednesdays",
    "休暇村支笏湖の日帰り入浴は毎週火曜・水曜が休みです。12〜3月の火曜は支笏湖ビジターセンターと山線湖畔驛も休み（氷濤まつりの期間中、ビジターセンターは開館）。冬は、火曜・水曜を避けると1日が組みやすくなります。",
    "Kyukamura Shikotsuko’s day-use bath is closed every Tuesday and Wednesday. From December to March, the visitor centre and the small railway museum also close on Tuesdays (the visitor centre stays open during the ice festival). In winter, avoid Tuesdays and Wednesdays if you can.",
    U["qk"])
N_HYOTO_SOON = notice(
    "1月30日〜2月23日は氷濤まつり", "Ice festival: 30 January – 23 February",
    "2027年の千歳・支笏湖氷濤まつりは1月30日〜2月23日。夜のライトアップまでいるなら、一覧の上のボタンで「氷濤まつりの日」を選んでください（帰りは予約制のシャトルバス）。",
    "The 2027 Lake Shikotsu Ice Festival runs from 30 January to 23 February. To stay for the evening lights, choose “Ice festival day” with the buttons above the list (the bus back is a booked shuttle).",
    U["hyoto"], start="2027-01-05", to="2027-02-22")
N_HYOTO_OVER = notice(
    "2027年の氷濤まつりは終わりました", "The 2027 ice festival is over",
    "2027年は2月23日で終わりました。次の開催日は、発表されたら公式サイトに出ます（例年1月下旬〜2月）。それまでは「札幌から日帰り」か「飛行機の日」のコースを使ってください。",
    "The 2027 festival ended on 23 February. Dates for the next one will appear on the official site (usually late January to February). Until then, use the Sapporo day-trip or flight-day course.",
    U["hyoto"], start="2027-02-24")
N_HYOTO_BEFORE = notice(
    "まつりは1月30日から", "The festival starts on 30 January",
    "2027年の氷濤まつりは1月30日（土）〜2月23日（火・祝）。それより前に来るなら、一覧の上のボタンで「札幌から日帰り」を選んでください。",
    "The 2027 festival runs from Saturday 30 January to Tuesday 23 February (a holiday). Before that, choose the Sapporo day trip with the buttons above the list.",
    U["hyoto"], to="2027-01-29")
N_AQ_CLOSED = notice(
    "水族館の休館日", "Aquarium closing days",
    "千歳水族館は2026年12月29日〜2027年1月1日が年末年始休館、2027年1月12日〜1月31日がメンテナンス休館です。この日は水族館を外して、札幌11:00発の快速エアポート（千歳11:29着）で11:48のバスに乗れます。",
    "Chitose Aquarium closes 29 December 2026 – 1 January 2027 for New Year, and 12–31 January 2027 for maintenance. On those days skip it and take the 11:00 rapid train from Sapporo (Chitose 11:29) for the 11:48 bus.",
    U["aq_ticket"], start="2026-12-20", to="2027-01-31")
N_YEAREND = notice(
    "年末年始", "New Year",
    "中央バスは12月29日〜1月3日が日曜・祝日ダイヤ（支笏湖線の時刻は同じ）、1月1日は空港8:25発と支笏湖17:45発が運休です。ビジターセンターと千歳観光連盟の支笏湖案内所は年末年始休み（日付は要確認）、山線湖畔驛は12月29日〜1月3日休み。",
    "Chuo Bus runs its Sunday timetable from 29 December to 3 January (the Shikotsu line times stay the same); on 1 January the 8:25 from the airport and the 17:45 from Shikotsuko do not run. The visitor centre and the tourist information office close over New Year (exact dates not published), and the railway museum closes 29 December – 3 January.",
    U["bus_shikotsu"], start="2026-12-15", to="2027-01-03")
N_SUMMER_BUS = notice(
    "4月1日から中央バスは夏ダイヤ", "Summer bus timetable from 1 April",
    "支笏湖線は4月1日に時刻が変わります。2026年の夏ダイヤでは、土日祝に空港9:35発・12:35発（支笏湖10:32・13:32着）が増えていました。2027年の時刻は中央バスの時刻表で確かめてください。",
    "The Shikotsu line changes its timetable on 1 April. In summer 2026, two extra runs on weekends and holidays left the airport at 9:35 and 12:35 (Shikotsuko 10:32 and 13:32). Check Chuo Bus for the 2027 times.",
    U["bus_summer"], start="2027-03-15", to="2027-04-30")
N_BUS_CASH = notice(
    "バスの運賃は小銭と千円札で", "Have coins and ¥1,000 notes for the bus",
    "中央バスの支笏湖線で交通系ICカードが使えるかは、公式サイトで確かめられませんでした（要確認）。現金で払えるように小銭を用意します。千円札は、運転士に声をかけてから運賃箱の紙幣の入口へ。運賃は降りるときに払います。JR北海道レールパスでは乗れません。",
    "We could not confirm on Chuo Bus’s website whether IC cards work on the Shikotsu line. Have coins ready to pay in cash. For a ¥1,000 note, tell the driver and feed it into the note slot of the fare box. You pay when you get off. Rail passes do not cover the bus.",
    U["bus_summer"])

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    sapporo=dict(
        name=T("札幌駅（快速エアポート）", "Sapporo Station (Rapid Airport)"), kind=T("駅", "Station"),
        blurb=T("新千歳空港ゆきの快速エアポートで、千歳まで30分。指定席の「uシート」車両もあります。",
                "The Rapid Airport train reaches Chitose in about 30 minutes. One car has reserved “u-seat” seats."),
        lat=43.06866, lng=141.35079,
        body=T("・快速エアポートは札幌駅の5・6番線あたりから、新千歳空港ゆき。千歳まで1,040円、新千歳空港まで1,230円（交通系ICカード可）。JR北海道レールパスで乗れます。\n\n"
               "・すすきの・大通からは地下鉄南北線でさっぽろ駅へ。乗り換えも入れて15分ほどみておきます。\n\n"
               "・支笏湖へは、千歳駅前か新千歳空港から中央バスの支笏湖線（1日4往復）だけです。電車は、バスの時刻に合わせて選びます。",
               "• Rapid Airport trains for New Chitose Airport leave from around platforms 5–6. ¥1,040 to Chitose, ¥1,230 to the airport (IC cards accepted). Covered by the Hokkaido Rail Pass.\n\n"
               "• From Susukino or Odori, take the Namboku subway line to Sapporo; allow about 15 minutes including the walk.\n\n"
               "• The only public transport to Lake Shikotsu is Chuo Bus’s Shikotsu line from Chitose Station or the airport (four round trips a day), so pick your train to fit the bus."),
        gmaps=[gm("JR札幌駅", "JR Sapporo Station", 43.06866, 141.35079, "JR札幌駅")],
        links=[JR, link("info", "JR北海道レールパス", "Hokkaido Rail Pass", U["railpass"])],
        rows=[row("fee", "札幌→千歳 1,040円、札幌→新千歳空港 1,230円", "Sapporo → Chitose ¥1,040; Sapporo → New Chitose Airport ¥1,230")],
        tip=T("電車の時刻と運賃は乗換案内（2026年12月8日（火）・12日（土）のダイヤ）で確認しました。写真は札幌駅の快速エアポートです。",
              "Train times and fares from a route planner for 8 and 12 December 2026. The photo shows the Rapid Airport train at Sapporo.")),

    airport=dict(
        name=T("新千歳空港（荷物を預けて、帰りに晩ごはん）", "New Chitose Airport (bags, bus and dinner)"), kind=T("空港・バスのりば", "Airport and bus stop"),
        blurb=T("スーツケースは空港に置いて、身軽に湖へ。帰りは同じバスで空港に戻り、3階のラーメン道場で晩ごはん。",
                "Leave your suitcase at the airport and travel light to the lake. The same bus brings you back for ramen on the 3rd floor."),
        lat=42.78760, lng=141.68080,
        body=T("・荷物：国内線ターミナル1階の手荷物一時預かり（7:00〜20:00、1日 小400円・中600円・大1,000円、3辺の合計で決まる）。コインロッカーは12時間ごとに300〜900円（3日まで）。大きなスーツケースは「バゲッジポート」（1時間200円、そのあと30分100円、交通系ICカードかQRコード決済だけ）にも入ります。\n\n"
               "・支笏湖ゆきのバスは国内線ターミナルの28番のりば（中央バス 空4 支笏湖線）。空港発は8:25・11:35・14:30・16:30、支笏湖まで約1時間で1,260円です。\n\n"
               "・帰り：支笏湖15:45発→空港16:34着、17:45発→18:34着。乗る便の時刻から逆算して、余裕のあるバスを選びます（雪の日はバスが遅れます）。\n\n"
               "・晩ごはん：国内線ターミナル3階の「北海道ラーメン道場」。えびそば一幻・札幌味噌拉麺専門店けやき・白樺山荘など、道内の店が並びます（多くは9:00〜21:00、ラストオーダー20:30）。\n\n"
               "・着いた日に寄るなら：午前に着いて荷物を預け、11:35のバスへ。帰りは17:45のバスで千歳駅前18:23着、18:37の快速エアポートで札幌19:09着です。",
               "• Bags: the baggage counter on the 1st floor of the domestic terminal (7:00–20:00; ¥400 / ¥600 / ¥1,000 a day for small / medium / large, by the sum of the three sides). Coin lockers cost ¥300–900 per 12 hours (up to three days). Big suitcases also fit the “Baggage Port” lockers (¥200 for the first hour, then ¥100 per 30 minutes; IC card or QR payment only).\n\n"
               "• The bus to the lake leaves from stop 28 at the domestic terminal (Chuo Bus route Kū 4). Departures 8:25, 11:35, 14:30 and 16:30; about an hour to Shikotsuko, ¥1,260.\n\n"
               "• Back: 15:45 from the lake (airport 16:34) or 17:45 (airport 18:34). Work back from your flight time and leave plenty of margin; snow can delay the bus.\n\n"
               "• Dinner: Hokkaido Ramen Dojo on the 3rd floor of the domestic terminal, with ramen shops from around Hokkaido such as Ebisoba Ichigen, Keyaki and Shirakabasanso (most 9:00–21:00, last order 20:30).\n\n"
               "• On the day you arrive: land in the morning, leave your bags and catch the 11:35. Come back on the 17:45 to Chitose Station (18:23) and take the 18:37 rapid train to Sapporo (19:09)."),
        gmaps=[gm("新千歳空港 国内線ターミナル", "New Chitose Airport domestic terminal", 42.78760, 141.68080, "新千歳空港 国内線ターミナルビル"),
               gm("北海道ラーメン道場", "Hokkaido Ramen Dojo", 42.78760, 141.68080, "北海道ラーメン道場 新千歳空港")],
        links=[link("official", "手荷物一時預かり（新千歳空港）", "Baggage storage (New Chitose Airport, Japanese)", U["checkroom"]),
               link("official", "コインロッカー・バゲッジポート", "Coin lockers and Baggage Port (Japanese)", U["locker"]),
               link("official", "空港のラーメン特集", "Airport ramen guide (Japanese)", U["ramen"]),
               link("timetable", "中央バス 新千歳空港28番の時刻表（PDF）", "Chuo Bus timetable at airport stop 28 (PDF, Japanese)", U["bus_ap28"])],
        rows=[row("bus", "空港28番→支笏湖：8:25・11:35・14:30・16:30（1,260円）", "Airport stop 28 → Shikotsuko: 8:25, 11:35, 14:30, 16:30 (¥1,260)"),
              row("bus", "支笏湖→空港：9:35・12:50・15:45・17:45発（空港16:34・18:34着は15:45・17:45発）", "Shikotsuko → airport: 9:35, 12:50, 15:45, 17:45 (the 15:45 and 17:45 arrive 16:34 and 18:34)"),
              row("hours", "手荷物一時預かり 7:00〜20:00（国内線1階）、ラーメン道場 多くの店が9:00〜21:00（LO20:30）", "Baggage counter 7:00–20:00 (domestic 1F); Ramen Dojo shops mostly 9:00–21:00 (LO 20:30)"),
              row("fee", "手荷物一時預かり 1日400〜1,000円、コインロッカー12時間300〜900円", "Baggage counter ¥400–1,000 a day; lockers ¥300–900 per 12 hours")],
        tip=T("荷物預かりとラーメン道場は新千歳空港の公式サイト、バスは中央バスの2026年12月11日改正の時刻表で確認しました。写真は2026年12月1日の新千歳空港（最後の1枚は Wikimedia Commons）。",
              "Bag storage and Ramen Dojo from the airport’s website; buses from Chuo Bus’s timetable revised 11 December 2026. Photos taken at the airport on 1 December 2026 (the last one from Wikimedia Commons).")),

    aquarium=dict(
        name=T("サケのふるさと 千歳水族館", "Chitose Salmon Aquarium"), kind=T("水族館", "Aquarium"),
        blurb=T("地下の窓から、千歳川の中をそのまま見る水族館。秋は川を上るサケの群れが窓の前を通ります。",
                "Windows below the riverbank look straight into the Chitose River. In autumn, salmon swim upstream right past the glass."),
        lat=42.83292, lng=141.65917,
        body=T("・千歳駅から歩いて15分（約900m）。道の駅サーモンパーク千歳の中にあります。\n\n"
               "・見どころは地下の「水中観察ゾーン」。千歳川の水中を直接のぞく日本で初めての施設で、季節ごとに川の魚が見られます。館内には北海道でいちばん大きな淡水の水槽もあります。\n\n"
               "・すぐ外の千歳川では、例年7月中旬〜12月上旬に「インディアン水車」（サケを捕る水車）が回ります。冬は撤去されています。\n\n"
               "・1階入口付近に100円が戻るコインロッカー（入館者のみ）。入らない荷物は受付で相談できます。館内6か所のQRコードで、英語・韓国語・中国語（繁体・簡体）・タイ語の展示案内が読めます。\n\n"
               "・大人800円。当日は再入館できます。",
               "• Fifteen minutes’ walk (about 900 m) from Chitose Station, inside the Salmon Park Chitose roadside station.\n\n"
               "• The highlight is the underwater observation zone downstairs, Japan’s first place to look directly into a river. What you see changes with the season. The aquarium also has Hokkaido’s largest freshwater tank.\n\n"
               "• Just outside, the “Indian water wheel” that scoops up salmon turns from about mid-July to early December. It is removed in winter.\n\n"
               "• Coin-return lockers (¥100) by the 1st-floor entrance for visitors; ask at reception for bigger bags. QR codes at six points give exhibit notes in English, Korean, Chinese and Thai.\n\n"
               "• Adults ¥800; same-day re-entry allowed."),
        gmaps=[gm("サケのふるさと 千歳水族館", "Chitose Salmon Aquarium", 42.83292, 141.65917, "サケのふるさと 千歳水族館")],
        links=[link("official", "千歳水族館（営業・料金）", "Chitose Aquarium (hours and fees, Japanese)", U["aq_ticket"]),
               link("official", "インディアン水車", "The salmon wheel (Japanese)", U["aq_wheel"])],
        rows=[row("hours", "冬は10:00〜16:00（12月1日〜28日、1月2日〜11日、2月）", "Winter 10:00–16:00 (1–28 Dec, 2–11 Jan, February)", until="2027-02-28"),
              row("hours", "9:00〜17:00（3月〜11月）", "9:00–17:00 (March–November)", start="2027-03-01"),
              row("closed", "2026年12月29日〜2027年1月1日、2027年1月12日〜31日（メンテナンス）", "29 Dec 2026 – 1 Jan 2027; 12–31 Jan 2027 (maintenance)", until="2027-01-31"),
              row("fee", "大人800円、高校生500円、小中学生300円", "Adults ¥800, high school ¥500, children ¥300"),
              row("season", "インディアン水車は例年7月中旬〜12月上旬", "Salmon wheel: about mid-July to early December")],
        tip=T("時間・料金・休館日・設備は千歳水族館の公式サイトで確認しました。",
              "Hours, fees, closing days and facilities from the aquarium’s website.")),

    chitose=dict(
        name=T("千歳駅（西口の4番のりば）", "Chitose Station (west exit, bus stop 4)"), kind=T("駅・バスのりば", "Station and bus stop"),
        blurb=T("支笏湖ゆきのバスは、駅の西口広場の4番のりばから。湖まで約45分です。",
                "Buses to Lake Shikotsu leave from stop 4 on the plaza outside the west exit. About 45 minutes to the lake."),
        lat=42.82800, lng=141.65150,
        body=T("・中央バスの支笏湖線（空4、支笏湖ゆき）は、千歳駅前を8:38・11:48・14:43・16:45に出ます（冬ダイヤ、平日も土日祝も同じ）。支笏湖まで1,140円、運賃は降りるときに払います。\n\n"
               "・新千歳空港を出たバスが寄るので、雪の日は数分遅れて来ることがあります。\n\n"
               "・帰りは支笏湖15:45発が千歳駅前16:23着、17:45発が18:23着。札幌へは16:37・18:37の快速エアポート（札幌17:08・19:09着）。",
               "• Chuo Bus’s Shikotsu line (route Kū 4, for Shikotsuko) leaves Chitose Station at 8:38, 11:48, 14:43 and 16:45 (winter timetable; same every day). ¥1,140 to the lake, paid when you get off.\n\n"
               "• The bus starts at the airport, so on snowy days it may arrive a few minutes late.\n\n"
               "• Coming back, the 15:45 from the lake reaches Chitose at 16:23 and the 17:45 at 18:23. Rapid trains to Sapporo at 16:37 and 18:37 (Sapporo 17:08 and 19:09)."),
        gmaps=[gm("千歳駅前（西口バスのりば）", "Chitose Station west bus plaza", 42.82800, 141.65150, "千歳駅 西口 バスのりば")],
        links=[link("timetable", "中央バス 千歳駅前の時刻表（PDF、4ページ目が支笏湖ゆき）", "Chuo Bus timetable at Chitose Station (PDF, p.4, Japanese)", U["bus_chitose"]), JR],
        rows=[row("bus", "千歳駅前→支笏湖：8:38・11:48・14:43・16:45（1,140円）", "Chitose Station → Shikotsuko: 8:38, 11:48, 14:43, 16:45 (¥1,140)"),
              row("train", "千歳→札幌：16:37（17:08着）、18:37（19:09着）、最終23:09", "Chitose → Sapporo: 16:37 (17:08), 18:37 (19:09), last 23:09")],
        tip=T("バスは中央バスの停留所時刻表（2026年12月11日改正）と千歳路線の時刻表、電車は乗換案内で確認しました。",
              "Buses from Chuo Bus’s stop timetables (revised 11 Dec 2026); trains from a route planner.")),

    onsengai=dict(
        name=T("支笏湖温泉の商店街（お昼）", "Shikotsuko Onsen village (lunch)"), kind=T("温泉街・食事", "Lakeside village, lunch"),
        blurb=T("バスを降りると、湖の手前に小さな商店街。お昼は支笏湖のヒメマス「チップ」の定食か、チップの魚醤で味をつけたラーメンを。",
                "The bus stops beside a small row of shops near the shore. For lunch, have the lake’s own kokanee salmon (“chippu”) as a set meal, or ramen seasoned with its fish sauce."),
        lat=42.77250, lng=141.40500,
        body=T("・支笏湖の名物は、ヒメマス（北海道では「チップ」）。海へ下らず一生を湖で過ごすベニザケで、冷たい湖で育つので身が締まり、臭みがありません。\n"
               "・民宿・食事 支笏荘：創業60年以上の老舗。チップの姿焼きと刺身がつく「チップ定食」か、半身のチップをフライにした「ひめますランチ」を。先代から受け継ぐ自家製の味噌で作る味噌ラーメンも名物です。11:00〜15:00（ラストオーダー14:30）、不定休、0123-25-2718。\n"
               "・お食事処 寿（ことぶき）：チップ料理の店。口の中でとけるようなチップ寿司と、姿焼きや寿司など6品の「姫ます焼きセット」（1日10食）。12月〜4月中旬は休み（氷濤まつりの期間は営業）、10:30〜17:00、0123-25-2642。水曜休みとする案内もあるので、行く前に電話で。\n"
               "・昭和物産：ヒメマスの魚醤で味をつけた、昔ながらのラーメン。11:00〜、不定休。\n"
               "・memere：洋食のレストランとテイクアウトの店。スープカレーや鹿肉のハンバーグ、持ち帰りのソフトクリーム。10:00〜17:30（ラストオーダー17:00）、不定休。\n"
               "・どの店も不定休で、冬は休む日もあります。確実に食べたい日は電話で。支払い方法はどの店も公式に書かれていない（要確認）ので、現金を用意しておくと安心です。\n"
               "・商店街の中に千歳観光連盟の支笏湖案内所（10:00〜18:00、年末年始休み）があり、手荷物を預けられます（料金は要確認）。\n"
               "・コーヒーは、丸太小屋の自家焙煎の珈琲館 LOG BEAR（9:00〜22:00、ラストオーダー21:30）で。帰りのバスを待つ間にも。",
               "• The lake’s speciality is kokanee salmon, called “chippu” in Hokkaido: a sockeye that never goes to sea and spends its whole life in the lake. The cold water gives it firm flesh with no muddy taste.\n"
               "• Shikotsuso: a family-run restaurant (and inn) going for more than 60 years. Order the chippu set (whole grilled fish plus sashimi) or the kokanee lunch (half a fish, fried). The miso ramen, made with miso brewed in-house to the previous owner’s recipe, is the other favourite. 11:00–15:00 (last order 14:30), irregular closures, tel. 0123-25-2718.\n"
               "• Kotobuki: a kokanee specialist. Try the chippu sushi, which melts in the mouth, or the six-dish grilled-kokanee set (10 a day). Closed from December to mid-April except during the ice festival; 10:30–17:00, tel. 0123-25-2642. Some listings say it closes on Wednesdays, so phone first.\n"
               "• Showa Bussan: old-style ramen seasoned with kokanee fish sauce. From 11:00, irregular closures.\n"
               "• memere: a Western-style restaurant with a takeaway counter: soup curry, venison hamburg steak, and soft-serve to go. 10:00–17:30 (last order 17:00), irregular closures.\n"
               "• All of them close on irregular days, and some days in winter; phone ahead if it matters. None lists payment methods, so bring cash.\n"
               "• The tourist information office in the row of shops (10:00–18:00, closed over New Year) can hold your luggage (fee not published).\n"
               "• For coffee, LOG BEAR roasts its own beans in a log cabin (9:00–22:00, last order 21:30), also a warm place to wait for the bus."),
        gmaps=[gm("支笏湖（バス停）", "Shikotsuko bus stop", 42.77250, 141.40500, "支笏湖 バス停 中央バス"),
               gm("支笏荘", "Shikotsuso", 42.77250, 141.40500, "支笏荘 支笏湖温泉"),
               gm("お食事処 寿", "Kotobuki", 42.77250, 141.40500, "お食事処 寿 支笏湖"),
               gm("LOG BEAR", "LOG BEAR", 42.77250, 141.40500, "LOG BEAR 支笏湖")],
        links=[link("info", "支笏荘（支笏湖観光情報サイト）", "Shikotsuso (Lake Shikotsu tourism site, Japanese)", U["shikotsuso"]),
               link("info", "支笏湖チップを楽しむ（チップ料理の店）", "Kokanee dishes and where to eat them (Japanese)", U["chip"]),
               link("info", "お食事処 寿", "Kotobuki (Japanese)", U["kotobuki"]),
               link("info", "昭和物産", "Showa Bussan (Japanese)", U["showa"]),
               link("info", "memere", "memere (Japanese)", U["memere"]),
               link("info", "LOG BEAR", "LOG BEAR (Japanese)", U["logbear"]),
               link("info", "散策マップ・商店街MAP（PDF）", "Village and walking map (PDF, Japanese)", U["vc_map"])],
        rows=[row("hours", "支笏荘 11:00〜15:00（LO14:30）、memere 10:00〜17:30（LO17:00）、LOG BEAR 9:00〜22:00（LO21:30）", "Shikotsuso 11:00–15:00 (LO 14:30); memere 10:00–17:30 (LO 17:00); LOG BEAR 9:00–22:00 (LO 21:30)"),
              row("closed", "どの店も不定休。寿は12月〜4月中旬休み（氷濤まつりの期間は営業）", "All close on irregular days. Kotobuki closed December to mid-April (open during the ice festival)"),
              row("pay", "公式に記載なし（現金を用意）", "Not stated (bring cash)")],
        tip=T("店の時間・休み・名物は支笏湖観光情報サイト（国立公園支笏湖運営協議会）の店のページと「支笏湖チップを楽しむ」で2026年12月6日に、案内所はビジターセンターの商店街MAP（2026年7月）で確認しました。",
              "Shop hours, closing days and dishes from the Lake Shikotsu tourism site run by the national park council (shop pages and its kokanee page), checked on 6 December 2026; the information office from the visitor centre’s village map (July 2026).")),

    vc=dict(
        name=T("支笏湖ビジターセンター", "Shikotsuko Visitor Center"), kind=T("ビジターセンター（無料）", "Visitor centre (free)"),
        blurb=T("支笏湖が深さ日本2位のカルデラ湖になった成り立ちと、湖の生き物を展示。冬は暖かい休憩場所にも。",
                "Displays on how the caldera lake formed (Japan’s second deepest) and what lives in it. A warm place to rest in winter."),
        lat=42.77274, lng=141.40407,
        body=T("・入館無料。湖のでき方、水中の様子、周りの山や動物の展示があります。散策マップ（日本語）もここで。\n\n"
               "・すぐ隣に「王子軽便鉄道ミュージアム 山線湖畔驛」（無料）。かつて苫小牧から湖まで走った軽便鉄道の歴史を、ジオラマと鉄道模型で見せる小さな展示です（冬は9:30〜16:00、12〜3月は火曜休み、12月29日〜1月3日休み）。\n\n"
               "・支笏湖は約3万2千年前の火山活動でできたカルデラ湖で、深さは田沢湖に次いで日本2位。冬も凍らない湖としても知られています。",
               "• Free. Exhibits on how the lake formed, life under the water and the surrounding mountains and animals. Pick up the walking map (Japanese) here.\n\n"
               "• Next door, the free Yamasen Kohan-eki railway museum tells the story of the light railway that once ran from Tomakomai to the lake, with a diorama and models (winter 9:30–16:00; closed Tuesdays December–March and 29 December – 3 January).\n\n"
               "• Lake Shikotsu is a caldera lake formed by eruptions about 32,000 years ago, the second deepest in Japan after Lake Tazawa, and known for not freezing in winter."),
        gmaps=[gm("支笏湖ビジターセンター", "Shikotsuko Visitor Center", 42.77274, 141.40407, "支笏湖ビジターセンター")],
        links=[link("official", "支笏湖ビジターセンター", "Shikotsuko Visitor Center (Japanese)", U["vc"]),
               link("info", "山線湖畔驛（支笏湖観光情報サイト）", "Yamasen Kohan-eki museum (Japanese)", U["kohan_eki"])],
        rows=[row("hours", "9:30〜16:30（12〜3月）", "9:30–16:30 (December–March)", until="2027-03-31"),
              row("hours", "9:00〜17:30（4〜11月）", "9:00–17:30 (April–November)", start="2027-04-01"),
              row("closed", "12〜3月は火曜（祝日なら翌日。氷濤まつりの期間は開館）、年末年始", "Tuesdays December–March (next day after a holiday; open during the ice festival); New Year"),
              row("fee", "無料", "Free")],
        tip=T("時間と休館日はビジターセンターの公式サイトと支笏湖観光情報サイト、湖の深さは氷濤まつりの公式サイトの案内で確認しました。",
              "Hours and closing days from the visitor centre’s website and the Lake Shikotsu tourism site; the lake’s depth from the ice festival’s official site.")),

    tekkyo=dict(
        name=T("山線鉄橋と湖畔の散歩道", "Yamasen Railway Bridge and the lakeside path"), kind=T("鉄橋・散歩", "Old railway bridge, walk"),
        blurb=T("湖から千歳川が流れ出す口にかかる、赤い鉄橋。橋の上から、底まで透ける「支笏湖ブルー」の水が見えます。",
                "A red iron bridge over the spot where the Chitose River leaves the lake. From the deck, the clear “Shikotsu blue” water shows the bottom."),
        lat=42.77115, lng=141.40352,
        body=T("・明治32年（1899年）に空知川の鉄道橋として架けられ、大正12年（1923年）に王子製紙の軽便鉄道「山線」の橋としてここへ移された、英国製のトラス橋。北海道でいちばん古い現役の鉄橋で、今は歩いて渡る橋です。\n\n"
               "・ビジターセンターから歩いて3分ほど。橋を渡って湖沿いに進むと、水ぎわまで下りられる階段のある「親水広場」、その先が休暇村支笏湖。湖畔橋を回って戻る散策コースは1周約1時間（ビジターセンターの散策マップ）。\n\n"
               "・冬は道に雪と氷。階段は避けて、湖沿いの平らな道を歩きます。氷濤まつりの期間は、夜に鉄橋もライトアップされます。\n\n"
               "・4月中旬〜11月上旬は、橋の近くの乗り場から水中観光船（約30分、大人2,000円）。船底の窓から湖の中が見えます。冬は運航していません。",
               "• Built in 1899 as a railway bridge over the Sorachi River and moved here in 1923 for Oji Paper’s light railway, the “Yamasen”, this British-made truss bridge is the oldest railway bridge in Hokkaido still in use. Today you walk across it.\n\n"
               "• About 3 minutes’ walk from the visitor centre. Cross it and follow the shore to the Shinsui Plaza, where steps lead down to the water, and on to Kyukamura Shikotsuko. The loop back via the Kohan Bridge takes about an hour (visitor centre walking map).\n\n"
               "• In winter the paths are snow and ice; skip the stairs and keep to the flat lakeside path. During the ice festival the bridge is lit at night.\n\n"
               "• From mid-April to early November, the underwater sightseeing boat (about 30 minutes, ¥2,000) leaves near the bridge; you look into the lake through windows below the waterline. No boats in winter."),
        gmaps=[gm("山線鉄橋", "Yamasen Railway Bridge", 42.77115, 141.40352, "山線鉄橋 支笏湖")],
        links=[link("info", "山線鉄橋（支笏湖観光情報サイト）", "Yamasen Railway Bridge (Japanese)", U["yamasen"]),
               link("info", "散策マップ（PDF）", "Walking map (PDF, Japanese)", U["vc_map"]),
               link("official", "支笏湖観光船", "Lake Shikotsu sightseeing boats (Japanese)", U["ship"])],
        rows=[row("walk", "湖畔の散策コース 1周約1時間（冬は平らな道だけで）", "Lakeside loop about 1 hour (in winter keep to the flat path)"),
              row("season", "水中観光船は4月中旬〜11月上旬（大人2,000円）", "Underwater boat mid-April to early November (¥2,000)")],
        tip=T("鉄橋の歴史は支笏湖観光情報サイトとビジターセンターの散策マップ、観光船は支笏湖観光情報サイトと支笏湖観光船の公式サイトで確認しました。",
              "Bridge history from the Lake Shikotsu tourism site and the visitor centre map; the boat from the tourism site and the boat company’s website.")),

    onsen=dict(
        name=T("休暇村支笏湖の日帰り温泉（こもれびの湯）", "Kyukamura Shikotsuko day-use bath"), kind=T("日帰り温泉", "Day-use hot spring"),
        caution=T("日帰り入浴は火曜・水曜休み。受付は14:30まで。タトゥーの決まりは公式に書かれていません（要確認）",
                  "Closed Tuesdays and Wednesdays; last entry 14:30. Tattoo policy not published: please check"),
        blurb=T("湖畔の森の中の宿の温泉に、昼だけ日帰りで入れます。とろりとした湯で、湯上がりがしっとりする湯と紹介されています。",
                "A lakeside lodge in the woods opens its hot spring to day visitors at midday. The water is described as soft and silky on the skin."),
        lat=42.76884, lng=141.40473,
        body=T("・受付11:00〜14:30（入浴は15:00まで）。毎週火曜・水曜は休み。点検で休むこともあるので、公式サイトのブログか電話（0123-25-2201）で確かめます。人数を制限していて、受付を早く切り上げる日もあります。\n\n"
               "・大人800円。シャンプー・コンディショナー・ボディソープはあり、タオルは持っていきます。日帰りの人はレストランと喫茶は使えません。\n\n"
               "・タトゥー：公式サイトに決まりが書かれていません（要確認）。入る前に電話で聞いてください。傷あとのある人向けの入浴着は借りられます。\n\n"
               "・初めての人へ：洗い場で体を洗ってから湯船へ。タオルは湯船に入れません。\n\n"
               "・山線鉄橋から湖沿いに歩いて10分ほど。バス停からの送迎は泊まる人だけです。\n\n"
               "・ほかの日帰り：しこつ湖鶴雅リゾートスパ 水の謌は、土日祝だけ昼のビュッフェとセット（大人4,500円、入浴だけは不可）で、タトゥー（シールも）は大浴場に入れません。\n\n"
               "・写真は冬の支笏湖です（温泉の写真はまだありません）。",
               "• Entry 11:00–14:30 (bathing until 15:00). Closed every Tuesday and Wednesday, and sometimes for maintenance: check the lodge’s blog or call 0123-25-2201. Numbers are limited, and entry may close early.\n\n"
               "• ¥800. Shampoo, conditioner and body soap provided; bring a towel. Day visitors cannot use the restaurant or café.\n\n"
               "• Tattoos: no policy is published (please check). Phone before you go. Bathing covers for people with scars can be borrowed.\n\n"
               "• First time? Wash at the showers before getting in, and keep your towel out of the water.\n\n"
               "• About 10 minutes’ walk along the shore from the Yamasen Bridge. The shuttle from the bus stop is for overnight guests only.\n\n"
               "• Another option: the Tsuruga resort “Mizu no Uta” offers its bath only with a weekend and holiday lunch buffet (¥4,500, no bath-only entry) and does not admit tattoos (including stickers) to its baths.\n\n"
               "• The photos show the lake in winter (no photos of the bath yet)."),
        gmaps=[gm("休暇村支笏湖", "Kyukamura Shikotsuko", 42.76884, 141.40473, "休暇村支笏湖")],
        links=[link("official", "休暇村支笏湖 日帰り入浴", "Kyukamura Shikotsuko day-use bath (Japanese)", U["qk"], U["qk_en"]),
               link("official", "水の謌 日帰りプラン", "Mizu no Uta lunch and bath (Japanese)", U["mu"])],
        rows=[row("hours", "受付11:00〜14:30（入浴は15:00まで）", "Entry 11:00–14:30 (bathe until 15:00)"),
              row("closed", "毎週火曜・水曜", "Every Tuesday and Wednesday"),
              row("fee", "大人800円（タオルは持参）", "¥800 (bring a towel)"),
              row("tattoo", "公式サイトに記載なし（要確認、0123-25-2201）", "Not stated on the website (please check: 0123-25-2201)")],
        tip=T("時間・料金・休み・設備は休暇村支笏湖の公式サイト、水の謌は公式サイトの日帰りプランとよくある質問で確認しました。休暇村のタトゥーの決まりは書かれていませんでした。",
              "Hours, fees, closing days and facilities from Kyukamura Shikotsuko’s website; Mizu no Uta from its day-plan page and FAQ. Kyukamura does not publish a tattoo policy.")),

    hyoto=dict(
        name=T("千歳・支笏湖氷濤まつり", "Chitose–Lake Shikotsu Ice Festival"), kind=T("冬のまつり（1月30日〜2月23日）", "Winter festival (30 Jan – 23 Feb)"),
        caution=T("2027年は1月30日〜2月23日。入場料は土日祝3,000円・平日1,000円", "30 Jan – 23 Feb 2027. Entry ¥3,000 weekends and holidays, ¥1,000 weekdays"),
        blurb=T("湖の水を吹きつけて凍らせた氷の塔や洞窟。昼は湖の水の色そのままの青、夕方からは色とりどりの光に変わります。",
                "Towers and caves of ice made by spraying lake water until it freezes: lake-blue by day, glowing in colour after dark."),
        lat=42.77147, lng=141.40429,
        body=T("・2027年1月30日（土）〜2月23日（火・祝）、10:00〜20:00。ライトアップは16:30〜20:00。期間中は毎日開いています。\n\n"
               "・入場料（中学生以上）：平日1,000円、土日祝3,000円。小学生以下は無料。支払いは現金・クレジットカード・PayPay。\n\n"
               "・おすすめは、明るいうちに入って氷の青を見てから、16:30の点灯まで残ること。2月の札幌の日の入りは16:46（1日）〜17:15（23日）で、空が暗くなるにつれて光が映えます。\n\n"
               "・足元は踏み固められた雪。滑りにくい靴と、手袋・帽子・カイロを。日が沈むと急に冷えます。\n\n"
               "・帰りは、予約制のシャトルバス「氷濤BLUE LINER」（片道2,000円、前日20:30まで予約、当日予約は不可）が支笏湖温泉18:15・18:30・19:30・20:30発。JR千歳駅まで45分。予約がない日は、中央バスの最終17:45発（千歳駅前18:23着）に乗ります。",
               "• 30 January (Sat) to 23 February (Tue, holiday) 2027, 10:00–20:00; lights 16:30–20:00. Open every day of the festival.\n\n"
               "• Entry (junior high and up): ¥1,000 on weekdays, ¥3,000 on weekends and holidays; free for younger children. Cash, credit cards or PayPay.\n\n"
               "• Go in while it is light to see the blue of the ice, then stay for the lights at 16:30. In February the sun sets in Sapporo between 16:46 (1st) and 17:15 (23rd), and the colours get stronger as the sky darkens.\n\n"
               "• The ground is packed snow. Wear non-slip boots, gloves and a hat, and bring heat packs; it gets cold fast after sunset.\n\n"
               "• To get back, the booked shuttle “Hyoto Blue Liner” (¥2,000 one way; book by 20:30 the day before, no same-day booking) leaves Shikotsuko Onsen at 18:15, 18:30, 19:30 and 20:30, reaching JR Chitose Station in 45 minutes. Without a booking, take the last Chuo Bus at 17:45 (Chitose Station 18:23)."),
        gmaps=[gm("千歳・支笏湖氷濤まつり 会場", "Ice Festival site", 42.77147, 141.40429, "千歳・支笏湖氷濤まつり")],
        links=[link("official", "千歳・支笏湖氷濤まつり（公式）", "Ice Festival (official, Japanese)", U["hyoto"]),
               link("official", "氷濤BLUE LINER の予約", "Hyoto Blue Liner booking (Japanese)", U["blueliner"]),
               link("info", "北海道の観光公式サイト", "Hokkaido tourism site", U["hyoto_vh"])],
        rows=[row("hours", "10:00〜20:00（ライトアップ16:30〜20:00）", "10:00–20:00 (lights 16:30–20:00)"),
              row("fee", "中学生以上 平日1,000円・土日祝3,000円", "Junior high and up: ¥1,000 weekdays, ¥3,000 weekends and holidays"),
              row("pay", "現金・クレジットカード・PayPay", "Cash, credit cards, PayPay"),
              row("bus", "氷濤BLUE LINER 支笏湖温泉→JR千歳駅：18:15・18:30・19:30・20:30発（予約制、2,000円）", "Hyoto Blue Liner to JR Chitose: 18:15, 18:30, 19:30, 20:30 (booking, ¥2,000)")],
        tip=T("期間・時間・入場料・支払いは氷濤まつりの公式サイト、シャトルバスは札幌観光バスの予約ページ、日の入りは国立天文台のこよみ（札幌）で確認しました。",
              "Dates, hours, fees and payment from the festival’s website; the shuttle from Sapporo Kanko Bus’s booking page; sunset times from the National Astronomical Observatory (Sapporo).")),
)

# ---------------------------------------------------------------------------
# コースごとの時間割
# ---------------------------------------------------------------------------
LATE = dict(
    file="shikotsu.json", course="late",
    order=["sapporo", "aquarium", "chitose", "onsengai", "vc", "tekkyo", "onsen"],
    spots=dict(
        sapporo=dict(
            pre=T("札幌9:18の快速エアポートで千歳9:49着。午前は千歳水族館で川の中のサケを見て、11:48のバスで支笏湖へ（12:32着）。お昼、ビジターセンター、山線鉄橋、湖畔の温泉のあと、15:45のバスで千歳へ戻り、札幌17:08着です。\n\n支笏湖へのバスは1日4往復だけ。乗り遅れると次は3時間後なので、時刻だけは守ります。",
                  "The 9:18 rapid train reaches Chitose at 9:49. See salmon in the river from the aquarium, then take the 11:48 bus to the lake (12:32). Lunch, the visitor centre, the Yamasen Bridge and a lakeside hot spring, then the 15:45 bus back to Chitose and Sapporo by 17:08.\n\nOnly four buses a day run to the lake; miss one and the next is three hours later, so stick to the bus times."),
            notices=[N_HYOTO_SOON, N_TUEWED, N_WINTER, N_AQ_CLOSED, N_YEAREND, N_SUMMER_BUS],
            time=(DEP, "9:18（札幌駅に9:05ごろ）", "9:18 (be at Sapporo Station by about 9:05)")),
        aquarium=dict(
            pre=T("千歳駅から歩いて15分。冬は10:00に開きます（3〜11月は9:00）。11:20に出て、西口のバスのりばへ。",
                  "Fifteen minutes’ walk from Chitose Station. Opens at 10:00 in winter (9:00 March–November). Leave at 11:20 for the bus stop on the west side."),
            notices=[N_AQ_CLOSED],
            time=(VIS, "10:05〜11:20", "10:05–11:20")),
        chitose=dict(
            pre=T("水族館から歩いて15分。11:48の支笏湖ゆき（4番のりば）に乗ります。", "Fifteen minutes’ walk from the aquarium. Take the 11:48 for Shikotsuko from stop 4."),
            notices=[N_BUS_CASH],
            time=(MOV, "11:48発→支笏湖12:32着", "11:48 → Shikotsuko 12:32")),
        onsengai=dict(
            pre=T("バスを降りてすぐ。12:35からお昼にします。", "Right by the bus stop. Lunch from 12:35."),
            time=(VIS, "12:35〜13:15", "12:35–13:15")),
        vc=dict(
            pre=T("商店街のとなり。12〜3月の火曜は休みです。", "Next to the shops. Closed Tuesdays December–March."),
            time=(VIS, "13:15〜13:40", "13:15–13:40")),
        tekkyo=dict(
            pre=T("ビジターセンターから歩いて3分。橋を渡って湖沿いに休暇村へ（10分ほど）。",
                  "Three minutes from the visitor centre. Cross the bridge and follow the shore to Kyukamura (about 10 minutes)."),
            time=(VIS, "13:40〜14:05", "13:40–14:05")),
        onsen=dict(
            pre=T("受付は14:30まで。14:50に出て、親水広場を通って湖沿いにバス停へ（20分ほど、雪の日は長めに）。15:45のバスで千歳駅前16:23着、16:37の快速エアポートで札幌17:08着。\n\n"
                  "ゆっくりするなら、LOG BEAR でコーヒーを飲んで最終17:45のバス（千歳駅前18:23着、札幌19:09着）。17:45のバスは新千歳空港にも18:34に着きます。",
                  "Entry closes at 14:30. Leave at 14:50 and walk back along the shore past the Shinsui Plaza to the bus stop (about 20 minutes; longer in snow). The 15:45 bus reaches Chitose at 16:23; the 16:37 rapid train gets you to Sapporo at 17:08.\n\n"
                  "For a slower afternoon, have coffee at LOG BEAR and take the last bus at 17:45 (Chitose 18:23, Sapporo 19:09). It also reaches New Chitose Airport at 18:34."),
            notices=[N_TUEWED],
            time=(VIS, "14:05〜14:50（帰りは15:45のバス）", "14:05–14:50 (bus back at 15:45)")),
    ),
)

AIRPORT = dict(
    file="shikotsu-airport.json", course="airport",
    order=["sapporo", "airport", "onsengai", "vc", "tekkyo", "onsen"],
    spots=dict(
        sapporo=dict(
            pre=T("飛行機に乗る日に、新千歳空港の手前で半日。ホテルを出て札幌9:49の快速エアポートで空港へ、荷物を預けて11:35のバスで支笏湖へ（12:32着）。お昼、ビジターセンター、山線鉄橋、湖畔の温泉のあと、15:45のバスで空港16:34着。夜の便なら17:45のバス（空港18:34着）で、3階のラーメン道場で晩ごはんにもできます。\n\n北海道に着いた日にも、同じ順番で回れます（帰りは千歳駅前から札幌へ）。",
                  "Half a day by the lake on the day you fly out of New Chitose. Leave your hotel for the 9:49 rapid train to the airport, leave your bags, and take the 11:35 bus to the lake (12:32). Lunch, the visitor centre, the Yamasen Bridge and a lakeside hot spring, then the 15:45 bus back to the airport (16:34). For an evening flight, take the 17:45 (airport 18:34) and have ramen on the 3rd floor.\n\nIt works on the day you arrive, too (head back to Sapporo from Chitose Station)."),
            notices=[N_TUEWED, N_WINTER, N_HYOTO_SOON, N_YEAREND, N_SUMMER_BUS],
            time=(DEP, "9:49（札幌駅に9:35ごろ）", "9:49 (be at Sapporo Station by about 9:35)")),
        airport=dict(
            pre=T("札幌9:49発、空港の駅10:27着。国内線ターミナル1階で荷物を預け、28番のりばから11:35の支笏湖ゆきへ。",
                  "Leave Sapporo 9:49 and reach the airport station at 10:27. Leave your bags on the 1st floor of the domestic terminal and catch the 11:35 for Shikotsuko from stop 28."),
            notices=[N_BUS_CASH],
            time=(VIS, "10:35〜11:35（荷物を預けてバスへ）", "10:35–11:35 (bags, then the bus)")),
        onsengai=dict(
            pre=T("バスを降りてすぐ。12:35からお昼にします。", "Right by the bus stop. Lunch from 12:35."),
            time=(VIS, "12:35〜13:15", "12:35–13:15")),
        vc=dict(
            pre=T("商店街のとなり。12〜3月の火曜は休みです。", "Next to the shops. Closed Tuesdays December–March."),
            time=(VIS, "13:15〜13:40", "13:15–13:40")),
        tekkyo=dict(
            pre=T("ビジターセンターから歩いて3分。橋を渡って湖沿いに休暇村へ（10分ほど）。",
                  "Three minutes from the visitor centre. Cross the bridge and follow the shore to Kyukamura (about 10 minutes)."),
            time=(VIS, "13:40〜14:05", "13:40–14:05")),
        onsen=dict(
            pre=T("受付は14:30まで。14:50に出て、湖沿いにバス停へ（20分ほど）。15:45のバスで新千歳空港16:34着。\n\n"
                  "夜の便なら、LOG BEAR でコーヒーを飲んで17:45のバス（空港18:34着）。空港の3階、北海道ラーメン道場で晩ごはん（多くの店が21:00まで）。",
                  "Entry closes at 14:30. Leave at 14:50 and walk back along the shore to the bus stop (about 20 minutes). The 15:45 bus reaches the airport at 16:34.\n\n"
                  "For a later flight, have coffee at LOG BEAR and take the 17:45 (airport 18:34), then dinner at Hokkaido Ramen Dojo on the 3rd floor (most shops open until 21:00)."),
            notices=[N_TUEWED],
            time=(DEP, "15:45のバス（空港16:34着）", "15:45 bus (airport 16:34)")),
    ),
)

HYOTO = dict(
    file="shikotsu-hyoto.json", course="hyoto",
    order=["sapporo", "aquarium", "chitose", "onsengai", "onsen", "tekkyo", "vc", "hyoto"],
    spots=dict(
        sapporo=dict(
            pre=T("氷濤まつりの日（2027年1月30日〜2月23日）。札幌9:18の快速エアポートで千歳へ、水族館のあと11:48のバスで支笏湖へ。お昼と温泉のあと、明るいうちにまつりの青い氷を見て、16:30からのライトアップまで。帰りは予約制のシャトルバスで18:30に出て、札幌19:55着です。\n\n帰りのシャトルバス（氷濤BLUE LINER）は前日20:30までに予約します。",
                  "Ice festival day (30 January – 23 February 2027). The 9:18 rapid train to Chitose, the aquarium, then the 11:48 bus to the lake. Lunch and a hot spring, the blue ice in daylight, and the lights from 16:30. Back on the booked shuttle at 18:30, in Sapporo by 19:55.\n\nBook the return shuttle (Hyoto Blue Liner) by 20:30 the day before."),
            notices=[N_HYOTO_BEFORE, N_HYOTO_OVER, N_TUEWED, N_WINTER, N_AQ_CLOSED],
            time=(DEP, "9:18（札幌駅に9:05ごろ）", "9:18 (be at Sapporo Station by about 9:05)")),
        aquarium=dict(
            pre=T("千歳駅から歩いて15分。2月は10:00〜16:00（1月31日まではメンテナンスで休館）。11:20に出て、西口のバスのりばへ。",
                  "Fifteen minutes’ walk from Chitose Station. February hours 10:00–16:00 (closed for maintenance until 31 January). Leave at 11:20 for the bus stop on the west side."),
            notices=[N_AQ_CLOSED],
            time=(VIS, "10:05〜11:20", "10:05–11:20")),
        chitose=dict(
            pre=T("水族館から歩いて15分。11:48の支笏湖ゆき（4番のりば）へ。まつりの期間は混むので早めにのりばへ。",
                  "Fifteen minutes’ walk from the aquarium. Take the 11:48 for Shikotsuko from stop 4; it gets busy during the festival, so be early."),
            notices=[N_BUS_CASH],
            time=(MOV, "11:48発→支笏湖12:32着", "11:48 → Shikotsuko 12:32")),
        onsengai=dict(
            pre=T("バスを降りてすぐ。まつりの期間は、ふだん冬休みのお食事処 寿も開きます。",
                  "Right by the bus stop. During the festival, Kotobuki (normally closed in winter) is open too."),
            time=(VIS, "12:35〜13:15", "12:35–13:15")),
        onsen=dict(
            pre=T("商店街から歩いて15分ほど（雪の日は長めに）。受付は14:30まで。火曜・水曜は休みなので、その日はまつりとビジターセンターをゆっくり。",
                  "About 15 minutes’ walk from the shops (longer in snow). Entry closes at 14:30. Closed Tuesdays and Wednesdays; on those days spend longer at the festival and visitor centre."),
            notices=[N_TUEWED],
            time=(VIS, "13:30〜14:25", "13:30–14:25")),
        tekkyo=dict(
            pre=T("休暇村から湖沿いに戻る途中。夜はこの鉄橋もライトアップされます。", "On the way back from Kyukamura along the shore. The bridge is lit at night too."),
            time=(VIS, "14:35〜14:50", "14:35–14:50")),
        vc=dict(
            pre=T("まつりの期間は火曜も開館。冷えたらここで温まります。", "Open on Tuesdays during the festival. A good place to warm up."),
            time=(VIS, "14:50〜15:15", "14:50–15:15")),
        hyoto=dict(
            pre=T("15:15に入って、明るいうちに青い氷を。16:00ごろ一度 LOG BEAR で温まり、16:30の点灯からもう一度。18:15に会場を出て、18:30の氷濤BLUE LINER（予約制）でJR千歳駅19:15着、19:25の快速エアポートで札幌19:55着。\n\n"
                  "予約がとれなかった日は、中央バスの最終17:45発（千歳駅前18:23着、札幌19:09着）。点灯から1時間ほど見られます。",
                  "Go in at 15:15 to see the blue ice in daylight. Warm up at LOG BEAR around 16:00, then go back for the lights at 16:30. Leave at 18:15 for the 18:30 Hyoto Blue Liner (booked) to JR Chitose (19:15) and the 19:25 rapid train to Sapporo (19:55).\n\n"
                  "Without a shuttle booking, take the last Chuo Bus at 17:45 (Chitose 18:23, Sapporo 19:09); you still get about an hour of the lights."),
            notices=[N_HYOTO_BEFORE, N_HYOTO_OVER],
            time=(VIS, "15:15〜18:15（点灯は16:30から）", "15:15–18:15 (lights from 16:30)")),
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
    photos = PHOTOS[sid]
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [JR])),
               notices=o.get("notices", []),
               info={"rows": o.get("rows", []) + b["rows"], "cash": False, "tip": b["tip"], "checked": CHECKED},
               photos=photos)
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


AUTO = ("sapporo", "chitose", "airport")
for C in (LATE, AIRPORT, HYOTO):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in C["order"] if k not in AUTO]
    auto = {str(N[k]): {"always": True} for k in C["order"] if k in AUTO}
    hints = []
    if "aquarium" in N:
        hints.append(h("chitose", {"none": ns("aquarium")},
                       "水族館に行かない日は、札幌11:00発の快速エアポート（千歳11:29着）で11:48のバスに間に合います。",
                       "Skipping the aquarium? The 11:00 rapid train from Sapporo (Chitose 11:29) still makes the 11:48 bus."))
    if C is HYOTO:
        hints.append(h("hyoto", {"none": ns("onsen")},
                       "温泉に入らない日（火曜・水曜は休み）は、14:43発のバスで来ても間に合います（支笏湖15:27着）。",
                       "Not bathing (closed Tuesdays and Wednesdays)? You can come later on the 14:43 bus (Shikotsuko 15:27)."))
    else:
        hints.append(h("tekkyo", {"none": ns("onsen")},
                       "温泉に入らない日（火曜・水曜は休み）は、鉄橋から親水広場・休暇村広場を回る湖畔の散策コース（1周約1時間）をゆっくり歩いて、15:45のバスへ。",
                       "Not bathing (closed Tuesdays and Wednesdays)? Walk the lakeside loop from the bridge past the Shinsui and Kyukamura plazas (about an hour) and catch the 15:45."))
    SEC = {
        "late": lambda: [{"first": 1, "last": N["chitose"], "area": T("札幌・千歳", "Sapporo · Chitose"), "title": T("9:18の快速エアポートで千歳へ、川の中のサケ", "The 9:18 train and salmon in the river")},
                 {"first": N["onsengai"], "last": N["onsen"], "area": T("支笏湖温泉", "Shikotsuko Onsen"), "title": T("支笏湖ブルーと赤い鉄橋、湖畔の温泉", "Shikotsu blue, the red bridge and a lakeside bath")}],
        "airport": lambda: [{"first": 1, "last": N["airport"], "area": T("札幌・新千歳空港", "Sapporo · New Chitose Airport"), "title": T("荷物を空港に預けて、11:35のバスへ", "Bags at the airport, then the 11:35 bus")},
                    {"first": N["onsengai"], "last": N["onsen"], "area": T("支笏湖温泉", "Shikotsuko Onsen"), "title": T("支笏湖ブルーと赤い鉄橋、湖畔の温泉", "Shikotsu blue, the red bridge and a lakeside bath")}],
        "hyoto": lambda: [{"first": 1, "last": N["chitose"], "area": T("札幌・千歳", "Sapporo · Chitose"), "title": T("9:18の快速エアポートで千歳へ、川の中のサケ", "The 9:18 train and salmon in the river")},
                  {"first": N["onsengai"], "last": N["vc"], "area": T("支笏湖温泉", "Shikotsuko Onsen"), "title": T("お昼と湖畔の温泉、赤い鉄橋", "Lunch, a lakeside bath and the red bridge")},
                  {"first": N["hyoto"], "last": N["hyoto"], "area": T("氷濤まつり", "Ice festival"), "title": T("昼の青い氷と、16:30からの光", "Blue ice by day, lights from 16:30")}],
    }
    sec = SEC[C["course"]]()
    note = {
        "late": "「札幌から日帰り」。札幌9:18→千歳9:49→千歳水族館→千歳駅前11:48のバス→支笏湖12:32→お昼→ビジターセンター→山線鉄橋→休暇村の日帰り温泉→支笏湖15:45のバス→千歳16:23→札幌17:08。",
        "airport": "「飛行機の日」。札幌9:49→新千歳空港（荷物を預ける）→28番11:35のバス→支笏湖12:32→お昼→ビジターセンター→山線鉄橋→休暇村の日帰り温泉→15:45のバス→空港16:34（夜の便なら17:45→18:34）。",
        "hyoto": "「氷濤まつりの日」（2027/1/30〜2/23）。札幌9:18→千歳→水族館→11:48のバス→支笏湖→お昼→休暇村の温泉→山線鉄橋→ビジターセンター→まつり（点灯16:30）→18:30の氷濤BLUE LINER（予約制）→千歳19:15→札幌19:55。",
    }[C["course"]]
    data = {
        "id": "shikotsu", "course": C["course"],
        "_note": "支笏湖と千歳（shikotsu/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真：札幌駅と新千歳空港はオーナーの写真、ほかは Wikimedia Commons（一覧は scripts/shikotsu_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_shikotsu_data.py で作る（直接直さない）。",
        "sections": sec, "focus": {"first": 2, "last": len(C["order"])},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。札幌駅・千歳駅・新千歳空港は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": picks, "auto": auto, "hints": hints},
        "photoBase": "../images/shikotsu/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]])
