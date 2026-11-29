#!/usr/bin/env python3
"""福井（金沢から日帰り）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_fukui_data.py   （そのあと python3 scripts/sync_fukui.py）
- data/routes/fukui.json        … late ＝東尋坊と三国・あわら温泉。金沢9:05→芦原温泉9:31→バス9:40→雄島10:12→（バス）東尋坊11:17→（バス）三國湊13:25
                                    →（えちぜん鉄道）あわら湯のまち15:19→芦湯・セントピアあわら・晩ごはん→（バス）芦原温泉駅→金沢
- data/routes/fukui-early.json  … early＝丸岡城と永平寺・福井の夕方。金沢9:05→芦原温泉9:31→バス9:45→丸岡城10:03→バス10:43→永平寺11:24
                                    →門前でお昼→永平寺→永平寺ライナー14:30→福井駅14:59→養浩館庭園→福井で晩ごはん→金沢
  early / late はコース切り替えの仕組みの名前を借りているだけ（どちらも金沢9:05発）。
  東尋坊（海）と永平寺（山）は離れているので、1日に全部は入れない。越前大仏と恐竜博物館（勝山市）はどちらのコースにも入らない（文章で案内）
- 起点は金沢駅のまわりのホテル（担当への指示 2026-11-29）
- 写真：芦原温泉駅・あわら温泉・丸岡城・永平寺は2025年6月17日、福井駅は2024年12月5日、養浩館庭園の夜は2026年11月13日のオーナーの写真（写真アプリから）。
  東尋坊・雄島・旧森田銀行と養浩館庭園の昼は Wikimedia Commons（<スポットのid>-w<番号>.jpg、一覧は scripts/fukui_web_photos.json）。金沢駅は images/gokayama と同じ写真
- 文章は金沢のページ（kanazawa/js/data.js の g-fukui・tojinbo・awara・maruoka・eiheiji・daibutsu）を元にしている。
  オーナーの決まり（2026-11-30）：体験の話は書かない。おすすめは中立の言い方で
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 電車の時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ。京福バスは公式の時刻表（東尋坊線 2024年10月1日改正、芦原丸岡永平寺線 2026年4月1日改正、
  永平寺ライナー 2026年10月1日改正）。北陸新幹線は2027年3月ごろダイヤ改正があるはず
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "fukui"
IMG = f"{R}/images/{ID}"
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


WEB = json.load(open(f"{R}/scripts/fukui_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    kanazawa=own("kanazawa", 2),
    awarast=own("awarast", 2),
    oshima=W("oshima"),
    tojinbo=W("tojinbo"),
    mikuni=W("mikuni"),
    awara=own("awara", 4),
    akaeri=own("akaeri", 2),
    maruoka=own("maruoka", 5),
    eiheiji=own("eiheiji", 7),
    yokokan=W("yokokan")[:1] + own("yokokan", 1) + W("yokokan")[1:] + own("yokokan", 2)[1:],
    fukui=own("fukui", 2),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
KB = "https://bus.keifuku.co.jp"
FI = "https://fuku-iro.jp"
U = dict(
    kb_tojinbo=f"{KB}/rosen-list/rosen-time/85/", kb_tojinbo84=f"{KB}/rosen-list/rosen-time/84/",
    kb_87=f"{KB}/rosen-list/rosen-time/87/", kb_liner=f"{KB}/rosen-season/eiheiji-liner/",
    kb_fare85=f"{KB}/contents/wp-content/uploads/2024/09/" + urllib.parse.quote("●運賃表84・85・96・97東尋坊線　20241001　.pdf"),
    kb_fare87=f"{KB}/contents/wp-content/uploads/2023/09/" + urllib.parse.quote("〇20231001　運賃表芦原丸岡永平寺線、金津高校線.pdf"),
    kb_free_tojinbo=f"{KB}/rosen-deals-ticket/1189/", kb_free3=f"{KB}/rosen-deals-ticket/1191/", kb_ic=f"{KB}/rosen/iccard/",
    yuransen="http://www.toujinbou-yuransen.jp/",
    fi_tojinbo=f"{FI}/spot/detail_10144.html", fi_morita=f"{FI}/spot/detail_10038.html", fi_mikuni=f"{FI}/spot/detail_10043.html",
    fi_daibutsu=f"{FI}/spot/detail_10016.html", fi_europe=f"{FI}/gourmet/detail_10645.html", fi_tenzen=f"{FI}/gourmet/detail_10580.html",
    sakai_oshima="https://kanko-sakai.com/spot/k006/", sakai_ariso="https://kanko-sakai.com/spot/k008/",
    awara_bath="https://awara.info/cat_contents/awara-onsen-day-trip-bathing",
    awara_walk="https://awara.info/cat_course/awara-onsen-walking-spots",
    awara_crab="https://awara.info/cat_contents/echizen-gani-crab-awara-onsen",
    maruoka="https://maruoka-castle.jp/information/", maruoka_repair="https://www.city.fukui-sakai.lg.jp/bunka/schedyule_202612.html",
    eiheiji="https://daihonzan-eiheiji.com/sanpai.html", eiheiji_ny="https://daihonzan-eiheiji.com/news41.html",
    eiheiji_en="https://daihonzan-eiheiji.com/en/",
    yokokan="https://www.city.fukui.lg.jp/kankou/bunka/sisetu/yokokangarden.html",
    dino="https://www.dinosaur.pref.fukui.jp/guide/ticket.html",
    echitetsu_ic="https://trafficnews.jp/post/134833",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s1912.html",
    kanazawa="../kanazawa/",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("金沢→芦原温泉 9時ごろ（平日・土曜）", q("金沢", "芦原温泉", D1, "08:30"), "つるぎ13号 金沢9:05→芦原温泉9:31（自由席2,860円＝乗車券990円＋特急1,870円）。在来線8:36→9:40（1,260円）。土曜も同じ"),
    ("芦原温泉→金沢 夕方〜夜（平日・土曜）", q("芦原温泉", "金沢", D1, "18:00"), "新幹線18:08→18:35、19:09→19:36、20:09→20:36、21:13→21:40。在来線18:24→19:34、19:29→20:32、20:35→21:39（1,260円）。土曜も同じ"),
    ("福井→金沢 夕方〜夜（平日・土曜）", q("福井", "金沢", D1, "17:30"), "つるぎ（自由席3,210円）17:59→18:35、19:00→19:36、20:00→20:36、20:40→21:06、22:03→22:39、22:49→23:25（最終）。かがやき（全席指定）17:31・18:54・20:33。在来線の最終22:10→23:31。土曜も同じ"),
    ("あわら湯のまち→金沢（えちぜん鉄道経由）", q("あわら湯のまち", "金沢", D1, "19:30"), "あわら湯のまち19:49→福井→金沢21:40、20:49→22:39（えちぜん鉄道＋新幹線）"),
    ("三国→あわら湯のまち（えちぜん鉄道）", q("三国(福井県)", "あわら湯のまち", D1, "14:50"), "15:11→15:19、15:41→15:49（300円、30分おき）。土曜も同じ"),
    ("京福バス 東尋坊線 85・97系統（2024年10月1日改正）", U["kb_tojinbo"], "芦原温泉駅→雄島→東尋坊：平日9:40→10:12→10:17（97系統、あわら湯のまち9:48）、以後毎時40分発。土日祝は9:10・9:40から30分おき。東尋坊→三國湊北前通り→三国駅：平日は東尋坊の毎時17分発（13:17→13:25→13:27）、土日祝は17分・47分"),
    ("京福バス 東尋坊線 84・96系統（2024年10月1日改正）", U["kb_tojinbo84"], "龍翔博物館前→三国駅→東尋坊→雄島→セントピアあわら→芦原温泉駅：平日 東尋坊の毎時24分発（13:24→セントピアあわら13:51）。あわら湯のまち駅→芦原温泉駅：15:53→16:08、16:53→17:08、17:53→18:08、18:53→19:08（最終）。土日祝は16:23→16:38も"),
    ("京福バス 東尋坊線の運賃表（2024年10月1日）", U["kb_fare85"], "芦原温泉駅→雄島710円、雄島→東尋坊190円、東尋坊→三国駅280円、芦原温泉駅→あわら湯のまち駅300円、あわら湯のまち駅→東尋坊570円"),
    ("京福バス 芦原丸岡永平寺線（2026年4月1日改正）", U["kb_87"], "芦原温泉駅9:45→丸岡城10:03→永平寺10:44、10:25→10:43→11:24（毎日）。平日は10:55→11:13→11:54、11:55・12:55・14:55も。土日祝は11:25・12:30・13:25・14:25。永平寺→芦原温泉駅：11:15・12:15・13:15・14:15・15:15発（土日祝は16:15も、芦原温泉駅は1時間後）"),
    ("京福バス 芦原丸岡永平寺線の運賃表（2023年10月1日）", U["kb_fare87"], "芦原温泉駅→丸岡城570円、丸岡城→永平寺800円、芦原温泉駅→永平寺1,150円"),
    ("特急永平寺ライナー（京福バス、2026年10月1日改正）", U["kb_liner"], "福井駅東口→永平寺：9:50・10:50・11:50・12:50・13:50・14:50（土日祝は8:40も）、約28分。永平寺→福井駅東口：10:40・11:30・12:30・13:30・14:30・15:30・16:20、約29分。大人1,000円（2026年10月から）。座席定員制・予約なし。交通系ICカード・クレジットカードのタッチ決済可。永平寺からの乗車券は「一休」「井の上」で"),
    ("京福バス ICカード", U["kb_ic"], "路線バスで10種類の交通系ICカード（ICOCA、Suica、PASMO など）が使える。PiTaPa のポストペイは不可"),
    ("東尋坊2日フリーきっぷ（京福バス）", U["kb_free_tojinbo"], "大人1,500円。東尋坊線・金津本荘線が2日間乗り放題。販売：JR芦原温泉駅アフレア内の観光案内所、えちぜん鉄道あわら湯のまち駅、ケイカン交通"),
    ("永平寺・丸岡城・東尋坊2日フリーきっぷ（京福バス）", U["kb_free3"], "大人2,600円（2026年10月1日から）。販売：福井駅東口バスチケットセンター、JR芦原温泉駅アフレア内の観光案内所 ほか"),
    ("えちぜん鉄道のICOCA（2024年10月）", U["echitetsu_ic"], "2024年10月11日から、えちぜん鉄道の勝山永平寺線・三国芦原線でICOCAなど全国相互利用の交通系ICカード"),
    ("雄島（さかい旅ナビ・坂井市公式観光ガイド）", U["sakai_oshima"], "周囲2km・標高27m。224mの朱塗りの橋、78段の石段の先に大湊神社。島をひと回りする遊歩道は約1km。2月〜5月上旬に椿の花"),
    ("荒磯遊歩道（さかい旅ナビ）", U["sakai_ariso"], "米ケ脇から東尋坊を経て雄島近くまで約4km。文学碑が点在"),
    ("東尋坊（福いろ・福井市公式観光サイト）", U["fi_tojinbo"], "散策は24時間自由。東尋坊商店街 9:00〜17:00（冬は16時ごろまで。店により違う）。遊覧船 大人2,000円。三国駅から京福バスで約15分、芦原温泉駅から約45分"),
    ("東尋坊観光遊覧船（公式）", U["yuransen"], "1周30分。4/1〜10/31 9:00〜16:00、11/1〜3/31 9:00〜15:30（受付は5分前締切）。15〜20分の待ち時間で出航、平日の12時前後に30分休憩。12月29日〜1月31日は全便運休。毎週水曜定休。大人2,000円・小学生1,000円。天候で欠航・乗り場変更あり"),
    ("旧森田銀行本店（福いろ）", U["fi_morita"], "大正9年建設、県内最古の鉄筋コンクリート造り。9:00〜17:00、月曜（祝日は除く）と年末年始休み、無料。三国駅から徒歩7分"),
    ("三國湊レトロ（福いろ）", U["fi_mikuni"], "三国湊町家館 9:00〜17:00、水曜（祝日は開館）・12/29〜1/3休み、無料、休憩所とレンタサイクル。三国駅から徒歩7分"),
    ("あわら温泉 日帰り入浴（あわら市観光協会、2026年9月現在）", U["awara_bath"], "総湯セントピアあわら 大人600円、入浴10:00〜23:00（最終受付22:30）、食事11:00〜14:00・17:00〜20:00（LO19:30）、毎月第3火曜休み（祝日なら翌日）。旅館の日帰り入浴は各旅館に電話で"),
    ("あわら温泉 芦湯（あわら市観光協会）", U["awara_walk"], "あわら湯のまち広場の無料の足湯。7:00〜23:00。温度の違う5つの浴槽、タオルの自動販売機あり。あわら湯のまち駅から徒歩約2分"),
    ("越前がに（あわら市観光協会）", U["awara_crab"], "11月6日に漁が解禁"),
    ("丸岡城（公式）", U["maruoka"], "入城料 大人450円（一筆啓上日本一短い手紙の館も入れる）、8:30〜17:00（最終入場16:30）、年中無休。※いまは天守改修工事中"),
    ("丸岡城天守保存修理工事の予定（坂井市、2026年11月26日更新）", U["maruoka_repair"], "2026年12月1日〜11日は天守に入れない。12月12日〜2027年1月17日、2月6日〜（予定）は1階の一部制限、2・3階は見学できるが窓から外は見えない。1月18日〜2月5日は入れない。工事の進み方で変わることあり"),
    ("大本山永平寺 参拝（公式）", U["eiheiji"], "開門8:30、閉門16:30（16:00までに来寺）。拝観料 大人700円、小中学生300円。受付（総受処）8:30〜16:30。建物内は階段が多い"),
    ("大本山永平寺 年末年始の参拝（公式）", U["eiheiji_ny"], "12月31日は通常どおり。1月1日は8:30〜16:00で拝観料無料。1月2日から通常"),
    ("名勝 養浩館庭園（福井市）", U["yokokan"], "福井藩主松平家の別邸の庭園、昭和57年に国の名勝。3月1日〜11月5日 9:00〜19:00、11月6日〜2月末日 9:00〜17:00（入園は閉園30分前まで）。休園 12月28日〜1月4日。一般220円。福井駅から徒歩約15分。4〜10月は早朝無料開園"),
    ("ヨーロッパ軒 総本店（福いろ）", U["fi_europe"], "福井市順化1-7-4、11:00〜19:50、月曜（祝日は営業）・火曜休み、JR福井駅から徒歩10分"),
    ("熟成とんかつ 天膳 ハピリン店（福いろ）", U["fi_tenzen"], "JR福井駅を出てすぐのハピリン1階、10:30〜21:30"),
    ("越前大仏（福いろ）", U["fi_daibutsu"], "勝山市。通常期8:00〜17:00（最終入館16:30）、冬季9:00〜16:00（15:30）、大人500円、現金のみ。えちぜん鉄道勝山駅からコミュニティバス、越前大仏前から徒歩8分"),
    ("福井県立恐竜博物館（観覧券）", U["dino"], "観覧券は日時指定の事前購入（事前決済）が原則"),
    ("永平寺口→勝山（えちぜん鉄道）", q("永平寺口", "勝山", D1, "12:30"), "12:50→13:19、13:20→13:48（約29分、620円）"),
    ("日の出・日の入り（福井）12月", U["sun_dec"], "日の入り 12/1 16:41"),
]]

JR = link("timetable", "乗換案内（電車の時刻）", "Route planner (train times, Japanese)", "https://transit.yahoo.co.jp/")
BUS_T = link("timetable", "京福バス 東尋坊線の時刻表", "Keifuku Bus: Tojinbo Line timetable (Japanese)", U["kb_tojinbo"])
BUS_87 = link("timetable", "京福バス 芦原丸岡永平寺線の時刻表", "Keifuku Bus: Awara–Maruoka–Eiheiji timetable (Japanese)", U["kb_87"])

N_YURANSEN = notice(
    "遊覧船は12月29日〜1月31日は運休", "No sightseeing boats 29 Dec–31 Jan",
    "東尋坊観光遊覧船は、毎年12月29日〜1月31日は全便運休、ほかの時期も水曜が定休です。冬は波が高く欠航が多いので、当日の運航は公式サイト（9時までに掲載）で。",
    "The Tojinbo sightseeing boats do not run from 29 December to 31 January and are closed on Wednesdays all year. Winter seas often cancel sailings: check the official site on the day (posted by 9:00).",
    U["yuransen"], start="2026-12-15", to="2027-01-31")
N_MARUOKA_NOW = notice(
    "天守は保存修理の工事中（2027年11月ごろまでの予定）", "The keep is under repair (until about Nov 2027)",
    "坂井市の予定では、2026年12月1日〜11日と2027年1月18日〜2月5日は天守の中に入れません。それ以外の日も1階の一部に仮囲いがあり、2・3階は見られますが窓から外は見えません。外から見る天守も足場で覆われています。工事の進み方で変わるので、行く前に坂井市の予定表で。",
    "According to Sakai City, the keep is closed 1–11 December 2026 and 18 January–5 February 2027. On other days part of the 1st floor is boarded off; floors 2 and 3 are open but you can’t see out of the windows. From outside, the keep is covered in scaffolding. Dates can change: check the city’s schedule before you go.",
    U["maruoka_repair"], start="2026-11-30", to="2027-11-30")
N_EIHEIJI_NY = notice(
    "元日の永平寺", "Eiheiji on New Year’s Day",
    "1月1日は8:30〜16:00で拝観料は無料。12月31日と1月2日からはふだんどおりです（公式サイト）。",
    "On 1 January Eiheiji is open 8:30–16:00 and free; on 31 December and from 2 January, normal hours and fees (official site).",
    U["eiheiji_ny"], start="2026-12-20", to="2027-01-03")
N_NEWYEAR_A = notice(
    "年末年始の休み", "New Year closures",
    "旧森田銀行は年末年始、三国湊町家館は12月29日〜1月3日が休みです。東尋坊観光遊覧船は12月29日〜1月31日は運休します。",
    "The former Morita Bank closes over New Year and the Mikuni-minato Machiya-kan 29 December–3 January. The Tojinbo boats don’t run 29 December–31 January.",
    U["fi_mikuni"], start="2026-12-15", to="2027-01-04")
N_YOKOKAN_NY = notice(
    "養浩館庭園は12月28日〜1月4日休み", "Yokokan Garden closed 28 Dec–4 Jan",
    "年末年始は休園です（福井市）。", "Closed over New Year (City of Fukui).", U["yokokan"], start="2026-12-15", to="2027-01-04")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
DAIBUTSU = T("・越前大仏と恐竜博物館（勝山市）は、このマップのどちらのコースにも入りません。永平寺口駅からえちぜん鉄道で勝山まで約30分（620円）で、勝山駅からさらにバスで行くので、福井駅から1日かけて回る別の日に。恐竜博物館の観覧券は日時指定の事前購入が原則です（公式サイト）。越前大仏は通常期8:00〜17:00・冬季9:00〜16:00、大人500円、現金のみ（福井市の観光サイト）。",
             "• Echizen Daibutsu and the Dinosaur Museum (Katsuyama) don’t fit into either course. Katsuyama is about 30 minutes from Eiheiji-guchi on the Echizen Railway (¥620), then a bus, so give them a separate day from Fukui Station. Dinosaur Museum tickets are, as a rule, bought in advance for a set date and time (official site). Echizen Daibutsu: 8:00–17:00 (winter 9:00–16:00), ¥500, cash only (Fukui City tourism site).")

S = dict(
    kanazawa=dict(
        name=T("金沢駅（出発）", "Kanazawa Station (start)"), kind=T("駅（北陸新幹線）", "Station (Hokuriku Shinkansen)"),
        blurb=T("新幹線で芦原温泉（あわらおんせん）まで26分。そこからバスで福井の海へ、お寺へ。",
                "26 minutes by Shinkansen to Awara-Onsen, then buses to Fukui’s coast or its temples."),
        lat=36.578070, lng=136.647904,
        body=T("・北陸新幹線のつるぎは自由席で2,860円（乗車券990円＋特急券1,870円）。きっぷを券売機で買って乗ります。\n"
               "・在来線（IRいしかわ鉄道・ハピラインふくい）でも芦原温泉まで1時間ほど（1,260円）ですが、朝は9:40着でバスに間に合わないので、行きは新幹線で。\n"
               "・写真は金沢駅の鼓門（つづみもん）。2024年9月と2026年3月。",
               "• The Tsurugi Shinkansen is ¥2,860 in a non-reserved seat (¥990 fare + ¥1,870 express). Buy a ticket at the machines.\n"
               "• The local line (IR Ishikawa / Hapi-Line Fukui) also reaches Awara-Onsen in about an hour (¥1,260), but in the morning it arrives at 9:40, too late for the buses, so take the Shinkansen out.\n"
               "• Photos: the Tsuzumi-mon gate of Kanazawa Station, September 2024 and March 2026."),
        gmaps=[gm("金沢駅", "Kanazawa Station", 36.578070, 136.647904, "金沢駅")],
        links=[JR],
        rows=[row("train", "金沢9:05→芦原温泉9:31（つるぎ13号、平日・土日とも）", "Kanazawa 9:05 → Awara-Onsen 9:31 (Tsurugi 13, every day)"),
              row("fee", "新幹線 自由席2,860円", "Shinkansen ¥2,860 non-reserved")],
        tip=T("時刻と運賃は乗換案内で、2026年12月3日（木）と5日（土）のダイヤを確かめました。北陸新幹線は2027年3月ごろダイヤ改正があるはずです。",
              "Times and fares from a route planner for 3 and 5 December 2026. The Hokuriku Shinkansen timetable usually changes around March.")),

    awarast=dict(
        name=T("芦原温泉駅（バスのりば）", "Awara-Onsen Station (bus stops)"), kind=T("新幹線の駅・京福バス", "Shinkansen station and Keifuku buses"),
        blurb=T("新幹線を降りたら、駅前から京福バスへ。乗り換えは10分ほどです。",
                "From the Shinkansen, change to a Keifuku bus in front of the station: about 10 minutes to make the connection."),
        lat=36.2146591, lng=136.2327146,
        body=T("・京福バスは交通系ICカード（ICOCA・Suica など10種類）で乗れます。現金なら降りるときに払います。\n"
               "・東尋坊へは東尋坊線、丸岡城・永平寺へは芦原丸岡永平寺線。行き先を確かめて乗ります（のりばの番号は駅の案内で）。\n"
               "・東尋坊線を2回以上乗るなら「東尋坊2日フリーきっぷ」（1,500円、2日間）でも。駅の観光案内所（アフレアの中）で売っています。永平寺・丸岡城も入る2日フリーきっぷは2,600円。\n"
               "・写真は2025年6月。",
               "• Keifuku buses take IC cards (ten kinds, including ICOCA and Suica). Paying cash, pay as you get off.\n"
               "• For Tojinbo take the Tojinbo Line; for Maruoka Castle and Eiheiji, the Awara–Maruoka–Eiheiji Line. Check the destination (stop numbers are posted at the station).\n"
               "• Riding the Tojinbo Line several times? The Tojinbo 2-Day Pass (¥1,500) is sold at the tourist information inside the station’s Afurea building. A 2-day pass that also covers Eiheiji and Maruoka is ¥2,600.\n"
               "• Photos from June 2025."),
        gmaps=[gm("芦原温泉駅", "Awara-Onsen Station", 36.2146591, 136.2327146, "芦原温泉駅")],
        links=[BUS_T, BUS_87, link("info", "京福バス 交通系ICカード", "Keifuku Bus IC cards (Japanese)", U["kb_ic"])],
        rows=[row("fee", "バスは交通系ICカード可。東尋坊2日フリーきっぷ1,500円", "IC cards OK on buses; Tojinbo 2-Day Pass ¥1,500")],
        tip=T("時刻・運賃・きっぷは京福バスの公式サイト（時刻表と運賃表）で確かめました。", "Times, fares and passes from Keifuku Bus (official timetables and fare tables).")),

    oshima=dict(
        name=T("雄島（おしま）", "Oshima island"), kind=T("島と神社（無料）", "Island and shrine (free)"),
        blurb=T("朱色の長い橋を渡って、神の島へ。岩の柱が並ぶ島を、林の中の道でひと回り。",
                "Cross a long vermilion bridge to a sacred island, and walk round it on a path through the woods past columns of rock."),
        lat=36.2500, lng=136.1210,
        body=T("・周囲2km・高さ27mの小さな島。224mの朱塗りの橋を渡り、78段の石段を上がると大湊（おおみなと）神社があります。島をひと回りする道は約1km（さかい旅ナビ）。\n"
               "・東尋坊とは逆に、岩の柱が上から下へ蜂の巣のように見える場所があります。2月〜5月上旬は椿の花。\n"
               "・海の風が強い日は、橋の上がとても寒く、帽子が飛ばされることも。冬は手袋を。\n"
               "・東尋坊までは海沿いの荒磯（ありそ）遊歩道でもつながっていますが、このコースではバスで移動します（雄島→東尋坊5分、190円）。\n"
               "・写真はすべて Wikimedia Commons。",
               "• A small island, 2 km round and 27 m high. Cross the 224 m vermilion bridge and climb 78 stone steps to Ominato Shrine. A path of about 1 km loops round the island (Sakai City tourism).\n"
               "• Unlike at Tojinbo, the rock columns here look like a honeycomb seen from above. Camellias flower from February to early May.\n"
               "• On windy days the bridge is very cold and hats blow away. Bring gloves in winter.\n"
               "• The Ariso coastal path also links it to Tojinbo, but this course uses the bus (Oshima → Tojinbo 5 min, ¥190).\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("雄島", "Oshima", 36.251753, 136.119040, "雄島 坂井市")],
        links=[link("info", "雄島（さかい旅ナビ）", "Oshima (Sakai City tourism, Japanese)", U["sakai_oshima"]), BUS_T],
        rows=[row("bus", "芦原温泉駅→雄島 710円、雄島→東尋坊 190円", "Awara-Onsen → Oshima ¥710; Oshima → Tojinbo ¥190")],
        tip=T("島のことは坂井市公式観光ガイド「さかい旅ナビ」、運賃は京福バスの運賃表（2024年10月1日）で確かめました。",
              "Island details from Sakai City’s official tourism guide; fares from Keifuku Bus’s fare table (1 Oct 2024).")),

    tojinbo=dict(
        name=T("東尋坊（とうじんぼう）", "Tojinbo cliffs"), kind=T("断崖（散策は無料）・遊覧船", "Sea cliffs (free) and boat trip"),
        caution=T("遊覧船は水曜休み、12月29日〜1月31日運休", "Boats: closed Wednesdays; none 29 Dec–31 Jan"),
        blurb=T("岩の柱がびっしり並ぶ断崖が、海へ落ちていきます。写真で見るより、ずっと大きく、迫力があります。",
                "Cliffs of packed rock columns plunging into the sea, far bigger and more powerful in person than in photos."),
        lat=36.237684, lng=136.125281,
        body=T("・福井を代表する景勝地。柱状節理（ちゅうじょうせつり）の断崖の上を、そのまま歩けます。散策は24時間自由で無料。\n"
               "・岩は雨や雪で滑ります。崖のふちに近づきすぎないように。冬は海からの風が強い日があります。\n"
               "・東尋坊観光遊覧船は1周30分、大人2,000円。4〜10月は9:00〜16:00、11〜3月は9:00〜15:30。水曜定休、12月29日〜1月31日は運休、波が高いと欠航します（公式サイト）。\n"
               "・崖の手前の商店街（9:00〜17:00ごろ、冬は16時ごろまで。店ごとに違う）に、海鮮丼や浜焼きの店が並びます。お昼はここで。冬（11月6日に漁が解禁）は越前がにの季節です。\n"
               "・夕日の名所でもあります。12月の日の入りは16時40分ごろ（福井、国立天文台）。\n"
               "・写真はすべて Wikimedia Commons。",
               "• Fukui’s best-known scenic spot: you can walk right on top of the cliffs of columnar basalt. Open any time and free.\n"
               "• The rock is slippery in rain and snow; don’t go too near the edge. In winter the wind off the sea can be strong.\n"
               "• The Tojinbo sightseeing boat takes 30 minutes for ¥2,000: 9:00–16:00 April–October, 9:00–15:30 November–March. Closed Wednesdays, no boats 29 December–31 January, and cancelled in high seas (official site).\n"
               "• The shopping street before the cliffs (about 9:00–17:00, to around 16:00 in winter; varies by shop) has seafood-bowl and grilled-shellfish stalls: have lunch here. Winter is snow-crab season (fishing opens on 6 November).\n"
               "• It’s also a famous sunset spot: about 16:40 in December (Fukui, National Astronomical Observatory).\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("東尋坊", "Tojinbo", 36.237684, 136.125281, "東尋坊"),
               gm("東尋坊観光遊覧船 乗り場", "Tojinbo boat pier", 36.2380, 136.1262, "東尋坊観光遊覧船")],
        links=[link("info", "東尋坊（福いろ）", "Tojinbo (Fukui City tourism, Japanese)", U["fi_tojinbo"]),
               link("official", "東尋坊観光遊覧船", "Tojinbo sightseeing boat (Japanese)", U["yuransen"]), BUS_T],
        rows=[row("hours", "散策は自由。遊覧船 9:00〜16:00（11〜3月は15:30まで）", "Cliffs any time; boat 9:00–16:00 (to 15:30 Nov–Mar)"),
              row("fee", "散策は無料。遊覧船 大人2,000円", "Cliffs free; boat ¥2,000"),
              row("closed", "遊覧船は水曜、12月29日〜1月31日", "Boat: Wednesdays; 29 Dec–31 Jan")],
        tip=T("遊覧船は東尋坊観光遊覧船の公式サイト、商店街は福井市の観光サイト「福いろ」、越前がにの解禁日はあわら市観光協会で確かめました。",
              "Boat details from its official site; the shopping street from the Fukui City tourism site; the crab season from the Awara tourism association.")),

    mikuni=dict(
        name=T("三國湊（みくにみなと）と旧森田銀行", "Mikuni-minato and the former Morita Bank"), kind=T("港町の町並み（無料）", "Old port town (free)"),
        caution=T("旧森田銀行は月曜休み、町家館は水曜休み", "Morita Bank closed Mondays; Machiya-kan closed Wednesdays"),
        blurb=T("北前船の交易で栄えた港町。格子戸の町家の通りに、大正の洋風の銀行が建っています。",
                "A port town that grew rich on Kitamaebune trade: latticed merchant houses, and a Western-style Taisho-era bank."),
        lat=36.2136, lng=136.149562,
        body=T("・旧森田銀行本店は、三国湊の豪商・森田家の銀行として大正9年（1920年）に建てられた、県内でいちばん古い鉄筋コンクリートの建物。中のしっくいの飾りも見られます。9:00〜17:00、無料、月曜（祝日は開館）と年末年始休み（福いろ）。\n"
               "・三国湊町家館は、町歩きの休憩所。レンタサイクルもあります。9:00〜17:00、無料、水曜（祝日は開館）と12月29日〜1月3日休み。\n"
               "・バス停「三國湊北前通り」で降りて、えちぜん鉄道の三国駅まで町を歩きます（三国駅から旧森田銀行まで徒歩7分）。\n"
               "・写真はすべて Wikimedia Commons。",
               "• The former Morita Bank head office was built in 1920 for the bank of the Morita merchant family and is the oldest reinforced-concrete building in the prefecture. Inside, the ornate plasterwork survives. 9:00–17:00, free, closed Mondays (except holidays) and over New Year (Fukui City tourism site).\n"
               "• The Mikuni-minato Machiya-kan is a rest stop for walkers in a merchant house, with rental bikes. 9:00–17:00, free, closed Wednesdays (except holidays) and 29 December–3 January.\n"
               "• Get off at the Mikuni-minato Kitamae-dori stop and walk through town to Mikuni Station on the Echizen Railway (the bank is 7 minutes from the station).\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("旧森田銀行本店", "Former Morita Bank", 36.2136, 136.149562, "旧森田銀行本店"),
               gm("えちぜん鉄道 三国駅", "Mikuni Station (Echizen Railway)", 36.2166258, 136.1478588, "三国駅 えちぜん鉄道")],
        links=[link("info", "旧森田銀行本店（福いろ）", "Former Morita Bank (Fukui City tourism, Japanese)", U["fi_morita"]),
               link("info", "三國湊レトロ（福いろ）", "Mikuni-minato (Fukui City tourism, Japanese)", U["fi_mikuni"])],
        rows=[row("hours", "旧森田銀行・町家館 9:00〜17:00（無料）", "Morita Bank and Machiya-kan 9:00–17:00 (free)"),
              row("closed", "旧森田銀行は月曜、町家館は水曜（どちらも祝日は開館）", "Bank: Mondays; Machiya-kan: Wednesdays (both open on holidays)")],
        tip=T("時間・休みは福井市の観光サイト「福いろ」で確かめました。", "Hours and closing days from the Fukui City tourism site.")),

    awara=dict(
        name=T("あわら温泉（芦湯・セントピアあわら）", "Awara Onsen (Ashiyu foot bath, Saint-Pia Awara)"), kind=T("温泉（足湯は無料・総湯600円）", "Hot spring (foot bath free; public bath ¥600)"),
        caution=T("セントピアあわらは第3火曜休み。タトゥーの決まりは要確認", "Saint-Pia closed 3rd Tuesdays. Tattoo policy: please check"),
        blurb=T("歩いて疲れた足を、まず無料の足湯へ。それから総湯でゆっくり。東尋坊と組み合わせると、海と温泉の1日になります。",
                "Rest tired feet in the free foot bath, then soak at the public bath. With Tojinbo, it makes a day of sea views and hot springs."),
        lat=36.22398, lng=136.1927,
        body=T("・芦湯（あしゆ）は、あわら湯のまち駅から歩いて2分の広場にある無料の足湯。7:00〜23:00。温度の違う5つの湯船があり、タオルの自動販売機もあります。\n"
               "・総湯セントピアあわらは日帰り入浴の施設。大人600円、10:00〜23:00（最終受付22:30）、毎月第3火曜休み（祝日なら翌日）。食事は11:00〜14:00・17:00〜20:00（ラストオーダー19:30）。以上、あわら市観光協会（2026年9月現在）。\n"
               "・タトゥー・入れ墨の決まりは、公式の案内に書かれていません（要確認）。入れない場合は、芦湯（足湯）なら服を着たまま入れます。旅館の日帰り入浴もありますが、時間と条件は各旅館に電話で。\n"
               "・写真は2025年6月の芦湯。",
               "• Ashiyu is a free foot bath in the square 2 minutes from Awara-Yunomachi Station: 7:00–23:00, five tubs at different temperatures, and a towel vending machine.\n"
               "• Saint-Pia Awara is the town’s public day bath: ¥600, 10:00–23:00 (last entry 22:30), closed on the 3rd Tuesday of the month (the next day if that’s a holiday). Food 11:00–14:00 and 17:00–20:00 (last order 19:30). All per the Awara tourism association (as of September 2026).\n"
               "• Tattoo rules aren’t stated in the official information (please check). The Ashiyu foot bath is open to everyone, fully dressed. Ryokan inns also offer day bathing; call each one for times and conditions.\n"
               "• Photos: the Ashiyu foot bath, June 2025."),
        gmaps=[gm("あわら温泉 芦湯", "Ashiyu foot bath", 36.22398, 136.1927, "芦湯 あわら温泉"),
               gm("セントピアあわら", "Saint-Pia Awara", 36.225825, 136.193986, "セントピアあわら"),
               gm("あわら湯のまち駅", "Awara-Yunomachi Station", 36.223221, 136.193649, "あわら湯のまち駅")],
        links=[link("info", "あわら温泉の日帰り入浴（あわら市観光協会）", "Day bathing in Awara (Awara tourism, Japanese)", U["awara_bath"]),
               link("info", "芦湯（あわら市観光協会）", "Ashiyu foot bath (Awara tourism, Japanese)", U["awara_walk"])],
        rows=[row("hours", "芦湯 7:00〜23:00。セントピア 10:00〜23:00（受付22:30まで）", "Ashiyu 7:00–23:00; Saint-Pia 10:00–23:00 (last entry 22:30)"),
              row("fee", "芦湯 無料。セントピア 大人600円", "Ashiyu free; Saint-Pia ¥600"),
              row("closed", "セントピアは毎月第3火曜", "Saint-Pia: 3rd Tuesday of each month")],
        tip=T("時間・料金はあわら市観光協会のページ（2026年9月現在の情報）で確かめました。タトゥーの決まりは公式に書かれていません。",
              "Hours and fees from the Awara tourism association (as of Sept 2026). Tattoo rules are not stated officially.")),

    akaeri=dict(
        name=T("あわら湯のまち駅から金沢へ", "Back to Kanazawa from Awara-Yunomachi"), kind=T("バスで芦原温泉駅へ、新幹線・在来線", "Bus to Awara-Onsen Station, then train"),
        blurb=T("あわら湯のまちから駅までバスで15分。新幹線なら金沢まで27分です。",
                "Fifteen minutes by bus from the spa town to the station, then 27 minutes to Kanazawa by Shinkansen."),
        lat=36.223221, lng=136.193649,
        body=T("・あわら湯のまち駅→芦原温泉駅のバス：17:53→18:08、18:53→19:08（これが最終）。土日祝は16:23→16:38もあります。300円。\n"
               "・芦原温泉→金沢：新幹線は19:09→19:36、20:09→20:36、21:13→21:40（自由席2,860円）。在来線は18:24→19:34、19:29→20:32、20:35→21:39（1,260円）。\n"
               "・最終バスのあとは、えちぜん鉄道で福井へ出て新幹線に乗り継げます（あわら湯のまち19:49発→金沢21:40着、20:49発→22:39着）。\n"
               "・写真は2025年6月、あわら湯のまち駅と芦原温泉駅へのバス。",
               "• Buses Awara-Yunomachi Station → Awara-Onsen Station: 17:53→18:08, 18:53→19:08 (the last); at weekends also 16:23→16:38. ¥300.\n"
               "• Awara-Onsen → Kanazawa: Shinkansen 19:09→19:36, 20:09→20:36, 21:13→21:40 (¥2,860 non-reserved); local trains 18:24→19:34, 19:29→20:32, 20:35→21:39 (¥1,260).\n"
               "• After the last bus, take the Echizen Railway to Fukui and change to the Shinkansen (Awara-Yunomachi 19:49 → Kanazawa 21:40; 20:49 → 22:39).\n"
               "• Photos from June 2025: Awara-Yunomachi Station and the bus to Awara-Onsen Station."),
        gmaps=[gm("あわら湯のまち駅（バスのりば）", "Awara-Yunomachi Station (bus)", 36.223221, 136.193649, "あわら湯のまち駅"),
               gm("芦原温泉駅", "Awara-Onsen Station", 36.2146591, 136.2327146, "芦原温泉駅")],
        links=[JR, BUS_T],
        rows=[row("bus", "あわら湯のまち駅→芦原温泉駅 17:53・18:53（最終）", "Awara-Yunomachi → Awara-Onsen Station 17:53, 18:53 (last)"),
              row("train", "芦原温泉19:09→金沢19:36（新幹線）、19:29→20:32（在来線）ほか", "Awara-Onsen 19:09 → Kanazawa 19:36 (Shinkansen); 19:29 → 20:32 (local) and more")],
        tip=T("バスは京福バスの時刻表（2024年10月1日改正）、電車は乗換案内（2026年12月3日・5日）で確かめました。",
              "Buses from Keifuku Bus’s timetable (from 1 Oct 2024); trains from a route planner (3 and 5 Dec 2026).")),

    maruoka=dict(
        name=T("丸岡城（まるおかじょう）", "Maruoka Castle"), kind=T("現存天守（450円）", "Original castle keep (¥450)"),
        caution=T("天守は工事中。入れない日あり（坂井市の予定表で）", "Keep under repair; closed on some days (see the city’s schedule)"),
        blurb=T("江戸時代より前からの天守が残る12のお城のひとつ。小さくて、どっしりした石垣の上の天守です。",
                "One of the twelve castles whose keeps survive from before the Edo period: a small, sturdy keep on heavy stone walls."),
        lat=36.152358, lng=136.272125,
        body=T("・お城に詳しくなくても、日本の昔のお城を見てみたい人にちょうどいい大きさ。中の階段はとても急です。1948年の福井地震で倒れ、元の部材の多くを使って組み直された天守です（公式サイト）。\n"
               "・入城料は大人450円（一筆啓上 日本一短い手紙の館にも入れます）、8:30〜17:00（最終入場16:30）、年中無休（公式サイト）。\n"
               "・いまは天守の保存修理の工事中（2025年12月〜2027年11月の予定）。外から見る天守は足場で覆われ、天守に入れない日や、中から外が見えない日があります。行く前に坂井市の予定表を見てください。\n"
               "・バス停「丸岡城」から歩いてすぐ。\n"
               "・写真は2025年6月（工事の前）。",
               "• Even if you know little about castles, it’s a good size for seeing a real old Japanese one. The stairs inside are very steep. The keep fell in the 1948 Fukui earthquake and was rebuilt using much of its original timber (official site).\n"
               "• Admission ¥450, including the Ippitsu Keijo letter museum; 8:30–17:00 (last entry 16:30), open every day (official site).\n"
               "• The keep is under conservation work (planned December 2025–November 2027). From outside it’s covered in scaffolding, and on some days you can’t go in or can’t see out. Check Sakai City’s schedule before you go.\n"
               "• A short walk from the Maruoka-jo bus stop.\n"
               "• Photos from June 2025, before the works."),
        gmaps=[gm("丸岡城", "Maruoka Castle", 36.15235, 136.2721, "丸岡城"),
               gm("バス停 丸岡城", "Maruoka-jo bus stop", 36.1528785, 136.2716434, "丸岡城 バス停")],
        links=[link("official", "丸岡城（公式、ご利用案内）", "Maruoka Castle (official, Japanese)", U["maruoka"]),
               link("info", "丸岡城天守 修理工事の予定（坂井市）", "Keep repair schedule (Sakai City, Japanese)", U["maruoka_repair"]), BUS_87],
        rows=[row("hours", "8:30〜17:00（最終入場16:30）", "8:30–17:00 (last entry 16:30)"),
              row("fee", "大人450円", "¥450"),
              row("closed", "年中無休（工事で天守に入れない日あり）", "Open every day (keep closed on some days during repairs)")],
        tip=T("時間・料金は丸岡城の公式サイト、工事の予定は坂井市の公式サイト（2026年11月26日更新）で確かめました。",
              "Hours and fees from the castle’s website; the repair schedule from Sakai City (updated 26 Nov 2026).")),

    eiheiji=dict(
        name=T("大本山永平寺（えいへいじ）", "Daihonzan Eiheiji temple"), kind=T("禅寺（拝観700円）", "Zen temple (¥700)"),
        caution=T("16:00までに入る。建物の中は階段が多い", "Enter by 16:00. Many stairs inside"),
        blurb=T("修行僧が暮らす禅寺。杉の森の斜面に建物が並び、長い回廊の階段でつながっています。空気がぴんと張りつめた、本物のお寺です。",
                "A working Zen monastery: halls up a slope in a cedar forest, linked by long stepped corridors. The air feels taut and disciplined."),
        lat=36.055707, lng=136.356015,
        body=T("・観光地というより、修行の場です。静かに歩くと、金沢の町歩きとはまったく違う時間になります。\n"
               "・開門8:30、閉門16:30（16:00までに来てください）。拝観料 大人700円、小中学生300円（公式サイト）。建物の中は階段が多く、ベビーカーは受付で預かってもらいます。\n"
               "・お昼は門前の通りで。そば（福井は越前おろしそば）やごま豆腐の店が並びます。\n"
               "・帰りの「特急永平寺ライナー」の乗車券は、門前の「一休」「井の上」で買います（交通系ICカードでも乗れます）。\n"
               + DAIBUTSU["ja"] + "\n"
               "・写真は2025年6月。",
               "• It feels less like a sight than a place of practice. Walk quietly, and it’s a completely different kind of time from Kanazawa.\n"
               "• Gates open 8:30–16:30 (arrive by 16:00). ¥700, primary and junior-high pupils ¥300 (official site). There are many stairs inside; strollers are left at reception.\n"
               "• Have lunch on the street below the gate: soba (Fukui’s style is Echizen oroshi soba, with grated radish) and sesame tofu.\n"
               "• Tickets for the Eiheiji Liner bus back are sold at the Ikkyu and Inoue shops by the gate (IC cards also work).\n"
               + DAIBUTSU["en"] + "\n"
               "• Photos from June 2025."),
        gmaps=[gm("大本山永平寺", "Eiheiji", 36.05531, 136.35587, "大本山永平寺"),
               gm("バス停 永平寺", "Eiheiji bus stop", 36.0564389, 136.3509063, "永平寺 バス停")],
        links=[link("official", "大本山永平寺（参拝）", "Eiheiji (visiting, Japanese)", U["eiheiji"], U["eiheiji_en"]),
               link("timetable", "特急永平寺ライナー", "Eiheiji Liner (Japanese)", U["kb_liner"])],
        rows=[row("hours", "8:30〜16:30（16:00までに入る）", "8:30–16:30 (enter by 16:00)"),
              row("fee", "大人700円", "¥700")],
        tip=T("時間・拝観料は大本山永平寺の公式サイト、バスは京福バスの公式サイトで確かめました。越前大仏は福井市の観光サイト、恐竜博物館は公式サイト。",
              "Hours and fees from Eiheiji’s website; buses from Keifuku Bus. Echizen Daibutsu from the Fukui City tourism site; the Dinosaur Museum from its website.")),

    yokokan=dict(
        name=T("養浩館庭園（ようこうかんていえん）と福井城址", "Yokokan Garden and the Fukui Castle moat"), kind=T("大名の庭園（220円）", "Feudal lord’s garden (¥220)"),
        caution=T("11月6日〜2月末は17:00まで（入園16:30）", "6 Nov–end Feb: until 17:00 (last entry 16:30)"),
        blurb=T("福井藩主・松平家の別邸の庭。お屋敷の座敷に座って、池の庭を眺められます。",
                "The garden of the Matsudaira lords’ villa. You can sit in the mansion’s tatami rooms and look out over the pond."),
        lat=36.068448, lng=136.224414,
        body=T("・江戸時代の姿をよく残す庭園で、国の名勝。名勝の庭園ではめずらしく、座敷からゆっくり眺められます（福井市）。\n"
               "・3月1日〜11月5日は9:00〜19:00、11月6日〜2月末は9:00〜17:00（入園は閉園の30分前まで）。一般220円。12月28日〜1月4日は休み。福井駅から歩いて15分ほど。\n"
               "・帰りに、福井城の石垣とお堀（いまは県庁がある場所）のまわりを通って駅へ。\n"
               "・写真は昼が Wikimedia Commons、夜は2026年11月の秋のライトアップ（2026年は11月1日〜29日の金・土・日・祝日。来年の日程は福井市の発表で）。",
               "• A garden that keeps its Edo-period look well, designated a national Place of Scenic Beauty. Unusually for such gardens, you can sit in the rooms and take it in at leisure (City of Fukui).\n"
               "• 9:00–19:00 from 1 March to 5 November, 9:00–17:00 from 6 November to the end of February (last entry 30 minutes before closing). ¥220. Closed 28 December–4 January. About 15 minutes’ walk from Fukui Station.\n"
               "• Walk back past the stone walls and moat of Fukui Castle, where the prefectural office now stands.\n"
               "• Daytime photos from Wikimedia Commons; the night photos are the autumn illumination in November 2026 (in 2026: Fridays to Sundays and holidays, 1–29 November; check the city’s announcement for next year)."),
        gmaps=[gm("養浩館庭園", "Yokokan Garden", 36.068448, 136.224414, "養浩館庭園"),
               gm("福井城址（御廊下橋）", "Fukui Castle ruins (Oroka Bridge)", 36.065179, 136.220495, "御廊下橋 福井城址")],
        links=[link("official", "名勝 養浩館庭園（福井市）", "Yokokan Garden (City of Fukui, Japanese)", U["yokokan"])],
        rows=[row("hours", "11月6日〜2月末 9:00〜17:00、3月1日〜11月5日 9:00〜19:00（入園は30分前まで）", "6 Nov–Feb 9:00–17:00; 1 Mar–5 Nov 9:00–19:00 (last entry 30 min before)"),
              row("fee", "一般220円", "¥220"),
              row("closed", "12月28日〜1月4日", "28 Dec–4 Jan")],
        tip=T("時間・料金・休みは福井市の公式サイトで確かめました。", "Hours, fees and closing days from the City of Fukui website.")),

    fukui=dict(
        name=T("福井駅（恐竜の広場・晩ごはん・帰りの新幹線）", "Fukui Station (dinosaur plaza, dinner, Shinkansen home)"), kind=T("駅・晩ごはん", "Station and dinner"),
        blurb=T("駅前の広場では、大きな恐竜たちがお出迎え。晩ごはんは福井名物のソースカツ丼を。",
                "Big dinosaurs greet you on the station plaza. For dinner, Fukui’s famous sauce katsu-don."),
        lat=36.0619, lng=136.2232,
        body=T("・福井のカツ丼は、卵でとじずにウスターソースの薄いカツをのせる「ソースカツ丼」。元祖として知られるヨーロッパ軒 総本店は駅から歩いて10分、11:00〜19:50、月曜（祝日は営業）・火曜休み。駅前のハピリン1階の熟成とんかつ 天膳 ハピリン店は10:30〜21:30（どちらも福井市の観光サイト「福いろ」）。\n"
               "・福井→金沢の新幹線：つるぎ（自由席3,210円）17:59→18:35、19:00→19:36、20:00→20:36、20:40→21:06、22:03→22:39、最終22:49→23:25。かがやき（全席指定）は17:31・18:54・20:33発。\n"
               "・写真は2024年12月と2026年11月の夜。",
               "• Fukui’s katsu-don skips the egg: thin cutlets dipped in Worcestershire-style sauce on rice. Europe-ken’s main shop, known as the original, is 10 minutes’ walk away: 11:00–19:50, closed Mondays (open on holidays) and Tuesdays. Tenzen in Happiring, right outside the station, is open 10:30–21:30 (both per the Fukui City tourism site).\n"
               "• Shinkansen Fukui → Kanazawa: Tsurugi (¥3,210 non-reserved) 17:59→18:35, 19:00→19:36, 20:00→20:36, 20:40→21:06, 22:03→22:39, last 22:49→23:25. All-reserved Kagayaki at 17:31, 18:54 and 20:33.\n"
               "• Photos from December 2024 and November 2026, at night."),
        gmaps=[gm("福井駅", "Fukui Station", 36.0619, 136.2232, "福井駅"),
               gm("ヨーロッパ軒 総本店", "Europe-ken main shop", 36.064093, 136.214825, "ヨーロッパ軒 総本店")],
        links=[link("info", "ヨーロッパ軒 総本店（福いろ）", "Europe-ken (Fukui City tourism, Japanese)", U["fi_europe"]),
               link("info", "天膳 ハピリン店（福いろ）", "Tenzen Happiring (Fukui City tourism, Japanese)", U["fi_tenzen"]), JR],
        rows=[row("train", "福井19:00→金沢19:36ほか。最終22:49（新幹線）", "Fukui 19:00 → Kanazawa 19:36 and more. Last 22:49 (Shinkansen)"),
              row("fee", "新幹線 福井→金沢 自由席3,210円", "Shinkansen Fukui → Kanazawa ¥3,210 non-reserved")],
        tip=T("お店の時間は福井市の観光サイト「福いろ」、電車は乗換案内（2026年12月3日・5日）で確かめました。",
              "Shop hours from the Fukui City tourism site; trains from a route planner (3 and 5 Dec 2026).")),
)

S["tojinbo"]["notices"] = [N_YURANSEN]
S["mikuni"]["notices"] = [N_NEWYEAR_A]
S["maruoka"]["notices"] = [N_MARUOKA_NOW]
S["eiheiji"]["notices"] = [N_EIHEIJI_NY]
S["yokokan"]["notices"] = [N_YOKOKAN_NY]

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
LATE = dict(
    file="fukui.json", course="late",
    order=["kanazawa", "awarast", "oshima", "tojinbo", "mikuni", "awara", "akaeri"],
    auto=["kanazawa", "awarast", "akaeri"],
    default=["oshima", "tojinbo", "mikuni", "awara"],
    spots=dict(
        kanazawa=dict(
            pre=T("海のコースです。雄島と東尋坊の断崖、北前船の港町・三国を回って、夕方はあわら温泉。永平寺と丸岡城は、もう一つのコースで。",
                  "The coastal course: Oshima island, the Tojinbo cliffs and the old port of Mikuni, then Awara Onsen in the evening. Eiheiji and Maruoka Castle are in the other course."),
            time=(DEP, "金沢9:05（つるぎ13号）→芦原温泉9:31", "Kanazawa 9:05 (Tsurugi 13) → Awara-Onsen 9:31")),
        awarast=dict(
            pre=T("9:40発の東尋坊線（97系統、あわら湯のまち経由）で雄島へ。平日も土日も同じ時刻です。土日祝は9:10発もあります。",
                  "Take the 9:40 Tojinbo Line bus (Route 97, via Awara-Yunomachi) to Oshima, every day. At weekends there’s also a 9:10."),
            time=(MOV, "芦原温泉駅9:40 → 雄島10:12", "Awara-Onsen Station 9:40 → Oshima 10:12")),
        oshima=dict(
            pre=T("橋を渡って神社へ、島をひと回り。東尋坊へは11:12のバスで5分（土日祝は10:42・11:12）。",
                  "Cross the bridge to the shrine and loop round the island. Then the 11:12 bus to Tojinbo, 5 minutes (weekends 10:42 or 11:12)."),
            time=(VIS, "10:12〜11:10", "10:12–11:10")),
        tojinbo=dict(
            pre=T("崖の上を歩いて、商店街でお昼。遊覧船に乗るなら30分。三国へは13:17のバスで（土日祝は13:17・13:47）。",
                  "Walk the clifftops and have lunch on the shopping street. The boat takes 30 minutes. For Mikuni, the 13:17 bus (weekends 13:17 or 13:47)."),
            time=(VIS, "11:17〜13:15", "11:17–13:15")),
        mikuni=dict(
            pre=T("バス停「三國湊北前通り」で降りて（13:25着）、旧森田銀行と町並みを歩き、三国駅へ。えちぜん鉄道15:11発であわら湯のまち15:19着（300円、30分おき）。",
                  "Get off at Mikuni-minato Kitamae-dori (13:25), walk past the Morita Bank and the old streets to Mikuni Station, and take the 15:11 Echizen Railway train to Awara-Yunomachi (15:19; ¥300; every 30 minutes)."),
            time=(VIS, "13:25〜15:05", "13:25–15:05")),
        awara=dict(
            pre=T("まず芦湯で足を温めて、セントピアあわらでお風呂と晩ごはん（食事のラストオーダー19:30）。",
                  "Warm your feet at Ashiyu first, then bathe and have dinner at Saint-Pia Awara (food last order 19:30)."),
            time=(VIS, "15:20〜17:50", "15:20–17:50")),
        akaeri=dict(
            pre=T("あわら湯のまち駅17:53のバスで芦原温泉駅18:08着。在来線18:24発（金沢19:34着）か、新幹線19:09発（19:36着）で。ゆっくりするなら18:53の最終バスで。",
                  "The 17:53 bus from Awara-Yunomachi reaches Awara-Onsen Station at 18:08. Then the 18:24 local train (Kanazawa 19:34) or the 19:09 Shinkansen (19:36). To stay longer, take the last bus at 18:53."),
            time=(DEP, "芦原温泉18:24（在来線）→金沢19:34", "Awara-Onsen 18:24 (local) → Kanazawa 19:34")),
    ),
)

EARLY = dict(
    file="fukui-early.json", course="early",
    order=["kanazawa", "awarast", "maruoka", "eiheiji", "yokokan", "fukui"],
    auto=["kanazawa", "awarast", "eiheiji", "fukui"],
    default=["maruoka", "yokokan"],
    spots=dict(
        kanazawa=dict(
            pre=T("お城とお寺のコースです。芦原温泉駅からバスで丸岡城、同じ路線のバスで永平寺へ。帰りは福井駅に出て、大名の庭とソースカツ丼。東尋坊とあわら温泉は、もう一つのコースで。",
                  "The castle-and-temple course: by bus from Awara-Onsen to Maruoka Castle and on along the same route to Eiheiji, then out to Fukui Station for a feudal lord’s garden and sauce katsu-don. Tojinbo and Awara Onsen are in the other course."),
            time=(DEP, "金沢9:05（つるぎ13号）→芦原温泉9:31", "Kanazawa 9:05 (Tsurugi 13) → Awara-Onsen 9:31")),
        awarast=dict(
            pre=T("9:45発の芦原丸岡永平寺線（永平寺行き）で丸岡城へ18分（570円）。毎日同じ時刻です。",
                  "Take the 9:45 Awara–Maruoka–Eiheiji Line bus (for Eiheiji): 18 minutes to Maruoka Castle (¥570), the same every day."),
            time=(MOV, "芦原温泉駅9:45 → 丸岡城10:03", "Awara-Onsen Station 9:45 → Maruoka-jo 10:03")),
        maruoka=dict(
            pre=T("天守を見て、10:43の同じ路線のバスで永平寺へ（11:24着、800円。毎日）。工事で天守に入れない日は、石垣と外観だけ見て同じバスへ。",
                  "See the keep, then take the 10:43 bus on the same line to Eiheiji (11:24, ¥800, every day). On days the keep is closed for the works, look at the walls and outside and catch the same bus."),
            time=(VIS, "10:03〜10:40", "10:03–10:40")),
        eiheiji=dict(
            pre=T("着いたらまず門前でお昼、それからお寺へ。帰りは永平寺ライナー14:30発で福井駅東口14:59着（1,000円）。ゆっくりなら15:30発（15:59着）。",
                  "Have lunch by the gate first, then visit the temple. Back on the 14:30 Eiheiji Liner to Fukui Station East Exit (14:59, ¥1,000), or the 15:30 (15:59) for more time."),
            time=(VIS, "11:24〜14:25", "11:24–14:25")),
        yokokan=dict(
            pre=T("福井駅から歩いて15分。冬は入園16:30まで。帰りはお堀のまわりを通って駅へ。",
                  "Fifteen minutes’ walk from Fukui Station. In winter, last entry 16:30. Walk back to the station past the castle moat."),
            time=(VIS, "15:15〜16:30", "15:15–16:30")),
        fukui=dict(
            pre=T("ヨーロッパ軒 総本店は月・火曜休み。その日は駅前の天膳 ハピリン店で。19:00発のつるぎなら金沢19:36着。",
                  "Europe-ken is closed Mondays and Tuesdays; on those days, try Tenzen at Happiring by the station. The 19:00 Tsurugi reaches Kanazawa at 19:36."),
            time=(DEP, "福井19:00 → 金沢19:36（最終22:49）", "Fukui 19:00 → Kanazawa 19:36 (last 22:49)")),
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
    info = {"rows": o.get("rows", []) + b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED}
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [JR])),
               notices=o.get("notices", []) + b.get("notices", []), info=info, photos=PHOTOS[sid])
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
    if C is LATE:
        sections = [
            {"first": 1, "last": 2, "area": T("金沢 → 芦原温泉", "Kanazawa → Awara-Onsen"), "title": T("新幹線で26分、駅前からバス", "26 minutes by Shinkansen, then the bus")},
            {"first": N["oshima"], "last": N["tojinbo"], "area": T("越前海岸", "Echizen coast"), "title": T("朱色の橋の雄島と、東尋坊の断崖", "Oshima’s red bridge and the Tojinbo cliffs")},
            {"first": N["mikuni"], "last": N["mikuni"], "area": T("三国", "Mikuni"), "title": T("北前船の港町を歩く", "An old Kitamaebune port")},
            {"first": N["awara"], "last": N["akaeri"], "area": T("あわら温泉", "Awara Onsen"), "title": T("足湯と総湯、それから金沢へ", "Foot bath, public bath, then back to Kanazawa")},
        ]
        hints = [
            h("awara", {"none": ns("mikuni")},
              "三国に寄らないなら、東尋坊13:24か14:24のバスでセントピアあわら13:51・14:51着（平日。土日祝は30分おき）。",
              "Skipping Mikuni? From Tojinbo, the 13:24 or 14:24 bus reaches Saint-Pia Awara at 13:51 / 14:51 (weekdays; every 30 minutes at weekends)."),
            h("tojinbo", {"none": ns("oshima")},
              "雄島に寄らないなら、9:40のバスで東尋坊10:17着。三国まで時間に余裕ができます。",
              "Skipping Oshima? The 9:40 bus reaches Tojinbo at 10:17, leaving more time for Mikuni."),
        ]
        note = "「東尋坊と三国・あわら温泉」。金沢9:05→芦原温泉9:31→バス9:40→雄島10:12→11:12のバス→東尋坊（お昼）→13:17のバス→三國湊北前通り13:25→三国15:11→あわら湯のまち15:19→芦湯・セントピアあわら→バス17:53→芦原温泉18:08→金沢。"
    else:
        sections = [
            {"first": 1, "last": 2, "area": T("金沢 → 芦原温泉", "Kanazawa → Awara-Onsen"), "title": T("新幹線で26分、駅前からバス", "26 minutes by Shinkansen, then the bus")},
            {"first": N["maruoka"], "last": N["eiheiji"], "area": T("丸岡・永平寺", "Maruoka and Eiheiji"), "title": T("現存天守のお城と、杉の森の禅寺", "An original castle keep and a Zen temple in the cedars")},
            {"first": N["yokokan"], "last": N["fukui"], "area": T("福井", "Fukui"), "title": T("大名の庭と、ソースカツ丼", "A feudal lord’s garden and sauce katsu-don")},
        ]
        hints = [
            h("eiheiji", {"none": ns("maruoka")},
              "丸岡城に寄らないなら、芦原温泉駅10:25のバスで永平寺11:24着（同じバス）。または金沢から福井へ出て、福井駅東口9:50の永平寺ライナーで10:18着。",
              "Skipping Maruoka? Take the 10:25 bus from Awara-Onsen Station (the same bus, Eiheiji 11:24), or go to Fukui and take the 9:50 Eiheiji Liner (10:18)."),
            h("fukui", {"none": ns("yokokan")},
              "養浩館に寄らないなら、駅の西口の恐竜の広場を見て、早めの晩ごはんに。",
              "Skipping the garden? See the dinosaur plaza at the west exit and have an early dinner."),
        ]
        note = "「丸岡城と永平寺・福井」。金沢9:05→芦原温泉9:31→バス9:45→丸岡城10:03→バス10:43→永平寺11:24→門前でお昼→永平寺→ライナー14:30→福井駅東口14:59→養浩館庭園→福井で晩ごはん→福井19:00→金沢19:36。"
    data = {
        "id": ID, "course": C["course"],
        "_note": "福井（金沢から日帰り。fukui/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（2024-12・2025-06・2026-11）と、東尋坊・雄島・旧森田銀行・養浩館庭園の昼は Wikimedia Commons（一覧は scripts/fukui_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_fukui_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 2, "last": N[C["order"][-1]]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。自動で入るのは auto の場所。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": ns(*C["default"]), "auto": auto, "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]])
