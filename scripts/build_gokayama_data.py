#!/usr/bin/env python3
"""五箇山（相倉・菅沼）と白川郷（金沢から日帰り）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_gokayama_data.py   （そのあと python3 scripts/sync_gokayama.py）
- data/routes/gokayama.json          … late   ＝9時ごろに出発・予約なし。金沢9:17の新幹線→新高岡9:50の世界遺産バス→白川郷11:45（展望台・集落）
                                          →13:50のバスで菅沼→15:16のバスで相倉→16:45のバスで新高岡→金沢18:20
- data/routes/gokayama-early.json    … early  ＝金沢駅西口8:10の白川郷行き（予約制）。白川郷9:25（混む前の展望台と集落）→11:45の世界遺産バスで菅沼（お昼）
                                          →14:21のバスで相倉→16:45のバスで新高岡→金沢18:20
- data/routes/gokayama-nousaku.json  … nousaku＝白川郷に行かない。新高岡9:50の世界遺産バスで能作前（鋳物の体験・工場見学・お昼）→13:48のバスで相倉→16:45のバスで帰る
- 起点は金沢駅のまわりのホテル（担当への指示 2026-11-29）。オーナーは2025-01-26と2026-11-12に、新高岡9:50のバスで3つの集落を1日で回っている
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → コースごとの時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- 世界遺産バス（加越能バス）の時刻は公式サイトの時刻表（令和7年4月1日改正、画像）、運賃は公式の運賃表（令和7年11月1日改定）。
  新幹線と北陸鉄道の高速バスは乗換案内（2026年12月3日（木）・5日（土））。北陸鉄道の時刻・運賃は公式サイトでも確かめた
- 写真：すべてオーナーの写真（images/gokayama/<スポットのid>-<番号>.jpg、写真アプリから）。
  相倉は2025-01-26（雪）・2025-05-23（初夏）・2026-11-12（秋）、菅沼は2025-01-26、白川郷と展望台は2025-01-26・2026-11-12、
  能作は2025-11-10、新高岡は2025-01〜2025-11、金沢駅は2024-09-11・2025-11・2026-03-02
- 文章は金沢のページ（kanazawa/js/data.js の g-gassho・ainokura・suganuma・shirakawa・nousaku）のオーナーの一人称を生かしている（行った回数は書かない）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "gokayama"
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
    """確かめた乗換案内（Yahoo!路線情報）の検索結果のURL。day は '2026-12-03' の形"""
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": {"d": 1, "l": 2, "a": 4}[kind],
         "ticket": "ic", "expkind": 1, "shin": 1, "ex": 1, "hb": 1, "al": 1, "lb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    kanazawa=own("kanazawa", 2),
    nishiguchi=own("kanazawa", 2),
    shintakaoka=own("shintakaoka", 5),
    nousaku=own("nousaku", 10),
    tenbodai=own("tenbodai", 6),
    shirakawa=own("shirakawa", 10),
    suganuma=own("suganuma", 8),
    ainokura=own("ainokura", 10),
    kaeri=own("kaeri", 5),
)

D1, D2, D3 = "2026-12-03", "2026-12-05", "2026-12-06"     # 乗換案内で確かめた日：木曜・土曜・日曜
KB = "https://www.kaetsunou.co.jp"
U = dict(
    sekai=f"{KB}/regular/sekaiisan",
    sekai_down=f"{KB}/wordpress/wp-content/uploads/2025/02/ce4fb24811262688aa8411f3ffc5df14.png",
    sekai_up=f"{KB}/wordpress/wp-content/uploads/2025/02/f44e2bc18010f3b2f2c8342bf254ab07.png",
    sekai_fare=f"{KB}/wordpress/wp-content/uploads/2025/09/df406f13419a94ec6941500151fa1e75.png",
    sekai_touch=f"{KB}/19573/",
    hokutetsu="https://www.hokutetsu.co.jp/highway-bus/takayama/",
    gokayama="https://gokayama-info.jp/",
    ainokura="https://gokayama-info.jp/sightseeingspots/gokayama05.php",
    suganuma_gi="https://gokayama-info.jp/sightseeingspots/gokayama02.php",
    gi_rule="https://gokayama-info.jp/sightseeingspots/gokayama.php",
    matsuya="https://gokayama-info.jp/archives/569",
    ainokuraya="https://gokayama-info.jp/archives/567",
    yohachi="https://gokayama-info.jp/archives/537",
    gorobei="https://gokayama-info.jp/archives/533",
    gi_light="https://gokayama-info.jp/archives/9210",
    suganuma="https://suganuma.info/spot/see",
    suganuma_eat="https://suganuma.info/spot/eat",
    enshou="https://suganuma.info/archives/716",
    shirakawa="https://shirakawa-go.gr.jp/",
    shirakawa_en="https://shirakawa-go.gr.jp/en/",
    sg_light="https://shirakawa-go.gr.jp/events/460/",
    nousaku="https://www.nousaku.co.jp/factory/",
    nousaku_tour="https://www.nousaku.co.jp/factory/tour/",
    nousaku_lab="https://www.nousaku.co.jp/factory/imono/",
    nousaku_cafe="https://www.nousaku.co.jp/factory/cafe/",
    nousaku_access="https://www.nousaku.co.jp/factory/access/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s1712.html",
    kanazawa="../kanazawa/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("金沢→新高岡 朝（平日）", q("金沢", "新高岡", D1, "09:10"), "はくたか558号 9:17→9:30、つるぎ4号 9:30→9:43、つるぎ6号 9:53→10:07。自由席1,560円（乗車券680円＋特急券880円）。土曜（12/5）も同じ"),
    ("金沢→新高岡 早朝（平日）", q("金沢", "新高岡", D1, "08:25", "a"), "つるぎ62号 7:47→8:01、はくたか554号 7:19→7:33。土曜も同じ"),
    ("金沢→高岡（在来線）", q("金沢", "雨晴", D1, "08:40"), "IRいしかわ鉄道・あいの風とやま鉄道 金沢8:50→高岡9:29（直通）。土曜も同じ"),
    ("相倉口→新高岡（世界遺産バス）土曜", q("相倉口", "新高岡", D2, "16:30"), "相倉口16:45→新高岡駅17:55（駅まで歩いて17:59）"),
    ("新高岡→能作前 日曜", q("新高岡", "能作前", D3, "09:40"), "新高岡駅9:50→能作前10:03、11:10→11:23、13:35→13:48"),
    ("新高岡→金沢 夕方（平日・土曜）", q("新高岡", "金沢", D1, "17:55"), "はくたか569号 18:06→18:20、つるぎ43号 18:34→18:48、つるぎ45号 18:50→19:04、19:22→19:35。土曜（12/5）も同じ"),
    ("白川郷→新高岡（乗換案内）", q("白川郷", "新高岡", D1, "15:30"), "世界遺産バス 16:07（飛騨下田口）→新高岡17:55。高岡高山線（予約制）白川郷17:20→砺波駅前18:15→新高岡18:50"),
    ("金沢→白川郷（高速バス）平日・土曜", q("金沢駅前(高速・連絡バス)", "白川郷(高速・連絡バス)", D2, "08:00"), "8:00→9:15（名古屋線）、8:10→9:25（高山線・予約制）、8:40→10:05（予約制）。平日（12/3）も同じ"),
    ("白川郷→金沢（高速バス）", q("白川郷(高速・連絡バス)", "金沢駅前(高速・連絡バス)", D1, "14:30"), "15:10→16:35、15:55→17:20、17:30→18:45（予約制）、17:55→19:10（名古屋線）"),
    ("世界遺産バス（加越能バス公式）", U["sekai"], "高岡・城端〜五箇山・白川郷の路線バス。基本的に予約不要、各便16席は前日まで予約可（1か月前から）。フリーきっぷ：五箇山・白川郷4,000円、五箇山（ささら館前まで）2,800円、どちらも2日間（令和8年4月1日改正）。販売は加越能バス乗車券センター・新高岡駅観光交流センター・白川郷バスターミナル（五箇山・白川郷のみ）・南砺市観光協会（城端駅）・WEB・コンビニ。運休：高岡駅前16:00発白川郷行き、白川郷7:00発、土日祝の城端駅前発着の便。能作前〜城端駅前は高速道路のため乗り降りできない"),
    ("世界遺産バス 時刻表（白川郷行き、令和7年4月1日改正）", U["sekai_down"], "毎日：新高岡駅（4番のりば）8:25・9:50・11:10・13:35 → 能作前8:38・10:03・11:23・13:48 → 相倉口9:28・10:53・12:13・14:38 → 菅沼9:43・11:08・12:28・14:53 → 白川郷10:20・11:45・13:05・15:30。城端駅前7:20発（相倉口7:43・菅沼7:58・白川郷8:35）"),
    ("世界遺産バス 時刻表（高岡行き、令和7年4月1日改正）", U["sekai_up"], "毎日：白川郷11:45・13:50・14:45・16:00 → 菅沼12:16・14:21・15:16・16:31 → 相倉口12:30・14:35・15:30・16:45 → 能作前13:27・15:32・16:27・17:42 → 新高岡駅13:40・15:45・16:40・17:55 → 高岡駅前13:55・16:00・16:55・18:10。白川郷9:15発は城端駅前10:30まで"),
    ("世界遺産バス 運賃表（令和7年11月1日改定）", U["sekai_fare"], "新高岡・高岡駅前から：能作前460円、相倉口1,100円、菅沼1,300円、白川郷2,000円。能作前→相倉口1,100円・菅沼1,300円。相倉口↔菅沼610円、菅沼↔白川郷910円、相倉口↔白川郷1,400円"),
    ("世界遺産バスのタッチ決済（加越能バス）", U["sekai_touch"], "高岡－城端－白川郷線で、Visa・Mastercard・JCB・American Express・Diners Club・Discover のタッチ決済。乗るときと降りるときにタッチ"),
    ("北陸鉄道 白川郷・高山線（公式）", U["hokutetsu"], "金沢駅西口4番のりば8:10→白川郷9:25（北鉄・予約制）、8:40→10:05、9:10→10:35…。白川郷→金沢駅西口 13:50→15:05、15:10→16:35、15:55→17:20、17:30→18:45。金沢駅西口→白川郷2,800円。予約は1か月前の同日から、発車オ〜ライネットかテレホンセンター076-234-0123。五箇山菅沼は4〜11月だけ停車"),
    ("相倉（五箇山総合案内所）", U["ainokura"], "20棟の合掌造り。8:30〜17:00、無休。相倉口バス停から歩いて5分。撮影スポットは駐車場の登り口から段々畑沿いに5〜6分。コインロッカー：白川郷方面行き相倉口バス停8個・駐車場管理事務所横4個、各200円。相倉民俗館は当面休館。食事処：茶店まつや、合掌茶屋相倉屋"),
    ("茶店 まつや（五箇山総合案内所）", U["matsuya"], "相倉集落のほぼ中心。そば・うどん・ぜんざい。11:00〜15:30ラストオーダー、無休、相倉口から徒歩約6分"),
    ("合掌茶屋 相倉屋（五箇山総合案内所）", U["ainokuraya"], "山菜そば・とちもち入りぜんざい・五箇山とうふ。9:00〜16:00、不定休"),
    ("観光のお願い（五箇山総合案内所）", U["gi_rule"], "田畑・軒下を含む民家・私有地に入らない。日没後や早朝の立ち寄り・散策は遠慮。ゴミは持ち帰り"),
    ("菅沼（越中五箇山菅沼集落保存顕彰会）", U["suganuma"], "9棟の合掌造り。4〜11月8:00〜17:00、12〜3月9:00〜17:00（入場16:00まで）、12/31〜1/1休み。塩硝の館・五箇山民俗館：2館共通券 大人400円・小中学生200円、4〜11月9:00〜16:30、12〜3月9:00〜16:00、12/29〜1/1休館"),
    ("菅沼（五箇山総合案内所）", U["suganuma_gi"], "菅沼バス停から徒歩1分。駐車場から集落へは国道沿いに徒歩7分か、エレベーター（15人乗り）で徒歩5分。コインロッカー：相倉・高岡方面行きの菅沼バス停に大4個200円・小6個100円"),
    ("塩硝の館 営業再開（菅沼）", U["enshou"], "施設修繕のため休館していた塩硝の館は2026年10月24日から営業再開"),
    ("与八・吾郎平（菅沼の公式サイト）", U["suganuma_eat"], "天ぷら与八：天ぷら定食1,500円・1,950円、そば・うどん900円から、岩魚塩焼定食1,750円、不定休。吾郎平：いわな塩焼御膳・五箇山豆腐御膳、不定休"),
    ("与八の時間（五箇山総合案内所）", U["yohachi"], "9:00〜17:00、不定休、菅沼バス停から徒歩1分"),
    ("吾郎平の時間（五箇山総合案内所）", U["gorobei"], "10:00〜17:00（予約で延長可）、不定休、菅沼バス停から徒歩2分"),
    ("冬の五箇山ライトアップ（五箇山総合案内所）", U["gi_light"], "相倉：2027年2月20日・21日 日暮れ〜20時。菅沼：2027年1月26日 日没（17時30分ごろ）〜20時、雪あかりライトアップ2月6日・7日"),
    ("白川郷ライトアップ 2027年（白川郷観光協会）", U["sg_light"], "1/11・17・24・31。完全事前予約制、当日券なし。開催日は荻町城跡展望台の徒歩ルートが15:45まで、16:10に閉鎖。展望台シャトルバスは通常営業（上り9:00〜15:40、下り9:10〜16:10、12時台は運休）。和田家の裏の遊歩道から15〜20分で展望台"),
    ("能作 工場見学（公式）", U["nousaku_tour"], "無料、約30分、11:00・13:00・14:00・15:00・16:00、日曜・祝日・年末年始休み、土曜は不定休。予約制（空きがあれば当日も可）。ギャラリーは10:00〜18:00自由に見られる"),
    ("能作 鋳物製作体験（公式）", U["nousaku_lab"], "90分コース10:30・13:30・15:30（ぐい呑4,950円、小皿3,850円など）、30分コース13:00・15:00（箸置1個1,100円、小学生550円）。予約制（空きがあれば当日も可）。休みは年末年始"),
    ("能作 IMONO KITCHEN（公式）", U["nousaku_cafe"], "10:00〜18:00（LO17:30）、年末年始休み、70席、座席予約なし"),
    ("能作 アクセス（公式）", U["nousaku_access"], "高岡市オフィスパーク8-1。10:00〜18:00、入場無料、年末年始休み。新高岡駅からタクシー約15分、世界遺産バスも"),
    ("日の入り（富山）12月", U["sun_dec"], "12/1 16:35、12/15 16:36、12/31 16:45"),
]]

JR = link("timetable", "乗換案内（新幹線の時刻）", "Route planner (train times, Japanese)", "https://transit.yahoo.co.jp/")
SEKAI = link("timetable", "世界遺産バス（時刻・運賃）", "World Heritage Bus (times and fares, Japanese)", U["sekai"])

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_SG_LIGHT = notice(
    "1月11・17・24・31日は白川郷ライトアップ", "Shirakawa-go light-up: 11, 17, 24, 31 January",
    "夜のライトアップは完全予約制で、当日券はありません。この4日は昼の観光にも制限があり、荻町城跡展望台は歩いて上る道が15:45まで、16:10に閉まります（白川郷観光協会）。",
    "The evening light-up is by advance booking only, with no tickets on the day. On these four days daytime visits are restricted too: the walking path to the Ogimachi viewpoint closes at 15:45 and the viewpoint at 16:10 (Shirakawa-go Tourist Association).",
    U["sg_light"], start="2026-12-15", to="2027-01-31")
N_GK_LIGHT = notice(
    "冬の五箇山ライトアップ（夜）", "Winter light-ups in Gokayama (evening)",
    "菅沼は2027年1月26日と2月6・7日、相倉は2月20・21日、どれも日暮れから20時まで（五箇山総合案内所）。路線バスの最終は菅沼16:31・相倉口16:45なので、バスだけでは見られません。五箇山に泊まる人向けです。",
    "Suganuma on 26 January and 6–7 February 2027, Ainokura on 20–21 February, each from dusk until 20:00 (Gokayama tourist information). The last buses leave Suganuma at 16:31 and Ainokura-guchi at 16:45, so you can only see them if you stay overnight in Gokayama.",
    U["gi_light"], start="2027-01-05", to="2027-02-21")
N_NEWYEAR = notice(
    "年末年始の休み", "New Year closures",
    "菅沼の集落は12月31日〜1月1日、塩硝の館・五箇山民俗館は12月29日〜1月1日が休み。能作も年末年始は休みです（日にちは公式サイトで）。",
    "Suganuma village closes 31 December–1 January and its two museums 29 December–1 January. Nousaku also closes over New Year (dates on its website).",
    U["suganuma"], start="2026-12-15", to="2027-01-04")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    kanazawa=dict(
        name=T("金沢駅（出発）", "Kanazawa Station (start)"), kind=T("駅（北陸新幹線）", "Station (Hokuriku Shinkansen)"),
        blurb=T("新幹線で隣の新高岡まで13分。そこから五箇山・白川郷へ行く「世界遺産バス」に乗ります。",
                "Thirteen minutes by Shinkansen to Shin-Takaoka, where the World Heritage Bus leaves for Gokayama and Shirakawa-go."),
        lat=36.578070, lng=136.647904,
        body=T("・金沢→新高岡は北陸新幹線で13〜14分、自由席で1,560円（乗車券680円＋特急券880円、乗換案内）。\n"
               "・新幹線を使わないなら、在来線（IRいしかわ鉄道・あいの風とやま鉄道）の金沢8:50発で高岡9:29着。世界遺産バスは高岡駅前を9:35に出て、新高岡駅に寄ってから五箇山へ向かいます（高岡駅前は7番のりば。乗り換え6分なので少し急ぎます）。\n"
               "・白川郷へは金沢駅西口から直行の高速バス（予約制）もあります。「8:10の予約バスで白川郷へ」のコースを見てください。\n"
               "・写真は金沢駅の鼓門（つづみもん）。2024年9月と2026年3月。",
               "• Kanazawa → Shin-Takaoka takes 13–14 minutes on the Hokuriku Shinkansen: ¥1,560 in a non-reserved seat (route planner).\n"
               "• Without the Shinkansen: the 8:50 local train (IR Ishikawa / Ainokaze Toyama) reaches Takaoka at 9:29. The World Heritage Bus leaves Takaoka-ekimae (stop 7) at 9:35 and calls at Shin-Takaoka before heading to Gokayama. Only 6 minutes to change, so walk briskly.\n"
               "• There is also a direct highway bus to Shirakawa-go from Kanazawa Station West Exit (booking required): see the “8:10 booked bus” course.\n"
               "• Photos: the Tsuzumi-mon gate of Kanazawa Station, September 2024 and March 2026."),
        gmaps=[gm("金沢駅（新幹線のりば）", "Kanazawa Station (Shinkansen)", 36.578070, 136.647904, "金沢駅")],
        links=[JR],
        rows=[row("train", "金沢9:17→新高岡9:30（はくたか558号）、9:30→9:43（つるぎ4号）", "Kanazawa 9:17 → Shin-Takaoka 9:30 (Hakutaka 558); 9:30 → 9:43 (Tsurugi 4)"),
              row("fee", "金沢→新高岡 1,560円（自由席）", "Kanazawa → Shin-Takaoka ¥1,560 (non-reserved)")],
        tip=T("時刻と運賃は乗換案内で、2026年12月3日（木）と5日（土）のダイヤを確かめました（同じ時刻）。北陸新幹線は2027年3月ごろダイヤ改正があるはずです。",
              "Times and fares from a route planner for 3 and 5 December 2026 (the same on both days). The Hokuriku Shinkansen timetable usually changes around March.")),

    nishiguchi=dict(
        name=T("金沢駅西口（白川郷行きの高速バス）", "Kanazawa Station West Exit (highway bus to Shirakawa-go)"), kind=T("バス乗り場（予約制）", "Bus stop (booking required)"),
        caution=T("予約制。乗車券を買っておかないと乗れません", "Booking required: buy your ticket in advance"),
        blurb=T("西口（金沢港口）4番のりばから、白川郷まで1時間15分。混む前の白川郷に着けます。",
                "From stop 4 at the West Exit, 1 hr 15 min to Shirakawa-go, arriving before the crowds."),
        lat=36.578717, lng=136.646218,
        body=T("・北陸鉄道と濃飛バスの「白川郷・高山線」。8:10発は白川郷9:25着、次は8:40発（10:05着）、9:10発（10:35着）。片道2,800円（北陸鉄道の公式サイト）。\n"
               "・北陸鉄道の便は予約制。乗車日の1か月前の同じ日から、発車オ〜ライネット（ネット）かテレホンセンター（076-234-0123、日本語）で。期限までに払わないと予約は取り消されます。\n"
               "・帰りにこのバスで白川郷から金沢へ戻ることもできます（13:50・15:10・15:55・17:30発など、予約制）。\n"
               "・五箇山の菅沼にも止まる便がありますが、4〜11月だけで、菅沼では乗り降りの片方しかできません。五箇山へは世界遺産バスで動きます。\n"
               "・写真は金沢駅の東口（鼓門）。高速バスは反対側の西口（金沢港口）から出ます。",
               "• The Shirakawa-go/Takayama Line run by Hokuriku Railroad and Nohi Bus. The 8:10 arrives at 9:25; next are 8:40 (10:05) and 9:10 (10:35). ¥2,800 one way (Hokuriku Railroad website).\n"
               "• Hokuriku Railroad buses must be booked: from one month ahead, on the Hassha Orai Net website or by phone (076-234-0123, Japanese). Unpaid bookings are cancelled automatically.\n"
               "• You can also come back to Kanazawa on this line (e.g. 13:50, 15:10, 15:55, 17:30 from Shirakawa-go; booking required).\n"
               "• Some buses stop at Suganuma in Gokayama, but only April–November and only one way, so use the World Heritage Bus between the villages.\n"
               "• The photos show the station’s east side (Tsuzumi-mon gate); the highway bus leaves from the west side."),
        gmaps=[gm("金沢駅西口 4番のりば", "Kanazawa Station West Exit, stop 4", 36.578717, 136.646218, "金沢駅西口 バスのりば")],
        links=[link("official", "北陸鉄道 白川郷・高山線（時刻・予約）", "Hokuriku Railroad: Shirakawa-go/Takayama Line (Japanese)", U["hokutetsu"])],
        rows=[row("bus", "金沢駅西口8:10→白川郷9:25（予約制）", "Kanazawa West Exit 8:10 → Shirakawa-go 9:25 (booking required)"),
              row("fee", "金沢駅西口→白川郷 2,800円", "Kanazawa → Shirakawa-go ¥2,800")],
        tip=T("時刻・運賃・予約のしかたは北陸鉄道の公式サイト、時刻は乗換案内（2026年12月3日・5日）でも確かめました。",
              "Times, fares and booking from Hokuriku Railroad’s website; times also checked on a route planner (3 and 5 Dec 2026).")),

    shintakaoka=dict(
        name=T("新高岡駅と世界遺産バス", "Shin-Takaoka Station and the World Heritage Bus"), kind=T("駅・バス乗り場（予約なしで乗れる）", "Station and bus stop (no booking needed)"),
        caution=T("交通系ICカードではなく、現金かクレジットカードのタッチ決済で", "Pay in cash or by contactless credit card (not with Suica-type IC cards)"),
        blurb=T("新高岡駅の4番のりばから、五箇山の相倉・菅沼を通って白川郷まで行く路線バス。予約しなくても乗れます。",
                "From stop 4 at Shin-Takaoka, a regular bus runs through Ainokura and Suganuma in Gokayama to Shirakawa-go. No booking needed."),
        lat=36.726647, lng=137.011196,
        body=T("・白川郷行きは毎日、新高岡8:25・9:50・11:10・13:35発。相倉口まで約1時間、菅沼まで約1時間15分、白川郷まで約1時間55分。\n"
               "・帰りは白川郷11:45・13:50・14:45・16:00発。最終は菅沼16:31・相倉口16:45で、新高岡17:55着（加越能バスの公式時刻表、2025年4月1日改正）。\n"
               "・運賃は新高岡から相倉口1,100円、菅沼1,300円、白川郷2,000円。3つの集落を回る日は、2日間乗り放題の「五箇山・白川郷フリーきっぷ」（4,000円）のほうが安くなります。新高岡駅観光交流センターやコンビニ、WILLERのサイトで買えます（バスの中では売っていません）。\n"
               "・支払いは降りるときに現金か、Visa・Mastercard・JCBなどのタッチ決済（乗るときと降りるときにタッチ）。Suicaなど交通系ICカードが使えるとは書かれていません。\n"
               "・各便16席だけ、前日までネットで座席を予約できます（当日の予約はできません）。予約しなくても乗れます。\n"
               "・能作前〜城端駅前は高速道路を走るので、途中で乗り降りできません。",
               "• Buses to Shirakawa-go leave Shin-Takaoka daily at 8:25, 9:50, 11:10 and 13:35: about 1 hour to Ainokura-guchi, 1 hr 15 min to Suganuma and 1 hr 55 min to Shirakawa-go.\n"
               "• Back from Shirakawa-go at 11:45, 13:50, 14:45 and 16:00. The last bus leaves Suganuma at 16:31 and Ainokura-guchi at 16:45, reaching Shin-Takaoka at 17:55 (Kaetsuno Bus timetable from 1 April 2025).\n"
               "• Fares from Shin-Takaoka: Ainokura-guchi ¥1,100, Suganuma ¥1,300, Shirakawa-go ¥2,000. If you visit all three villages, the two-day Gokayama & Shirakawa-go Free Pass (¥4,000) is cheaper. Buy it at the tourist centre in Shin-Takaoka Station, at convenience stores or on the WILLER website (not on the bus).\n"
               "• Pay in cash when you get off, or tap a contactless Visa, Mastercard, JCB etc. when you get on and off. Suica-type IC cards are not listed as accepted.\n"
               "• Sixteen seats per bus can be booked online until the day before. You don’t need a booking to ride.\n"
               "• Between Nousaku-mae and Johana the bus uses the expressway, so you can’t get on or off there."),
        gmaps=[gm("新高岡駅 4番のりば", "Shin-Takaoka Station, bus stop 4", 36.726647, 137.011196, "新高岡駅 バスのりば")],
        links=[SEKAI, link("info", "世界遺産バスのタッチ決済", "Contactless payment on the bus (Japanese/English)", U["sekai_touch"])],
        rows=[row("bus", "白川郷行き：新高岡8:25・9:50・11:10・13:35発", "To Shirakawa-go: Shin-Takaoka 8:25, 9:50, 11:10, 13:35"),
              row("bus", "新高岡行きの最終：白川郷16:00→菅沼16:31→相倉口16:45→新高岡17:55", "Last bus back: Shirakawa-go 16:00 → Suganuma 16:31 → Ainokura-guchi 16:45 → Shin-Takaoka 17:55"),
              row("fee", "新高岡→相倉口1,100円・菅沼1,300円・白川郷2,000円。フリーきっぷ4,000円（2日間）", "Shin-Takaoka → Ainokura-guchi ¥1,100, Suganuma ¥1,300, Shirakawa-go ¥2,000. Free pass ¥4,000 (2 days)")],
        tip=T("時刻・運賃・フリーきっぷ・支払い方法は加越能バスの公式サイト（時刻表は2025年4月1日改正、運賃は2025年11月1日改定）で確かめました。写真は2025年1月の世界遺産バス（菅沼で）と、2025年の新高岡駅。",
              "Times, fares, the free pass and payment from Kaetsuno Bus’s website (timetable from 1 Apr 2025, fares from 1 Nov 2025). Photos: the World Heritage Bus in January 2025 (at Suganuma) and Shin-Takaoka Station in 2025.")),

    nousaku=dict(
        name=T("能作（のうさく）の工場と鋳物の体験", "Nousaku foundry: factory tour and casting workshop"), kind=T("工場見学・体験・カフェ", "Factory tour, workshop and café"),
        caution=T("見学も体験も予約制（空きがあれば当日も可）。工場見学は日曜・祝日休み", "Tour and workshop are bookable (same day if there’s space). No factory tours on Sundays/holidays"),
        blurb=T("高岡の鋳物（いもの）の工場。職人の仕事を間近で見て、自分で錫（すず）のぐい呑みや箸置きを作れます。",
                "A foundry in Takaoka, the town of metal casting. Watch the craftspeople up close and cast your own tin cup or chopstick rest."),
        lat=36.66826, lng=136.99764,
        body=T("伝統の職人技を間近で見て、ものづくりを通して日本の文化を体験できる、とてもおもしろい場所です。工場見学と体験は、どちらも公式サイトから予約しておくのがおすすめです。\n\n"
               "・10:00〜18:00、入場無料、休みは年末年始。ギャラリーと売店、カフェだけでも入れます。\n"
               "・工場見学は無料で約30分、11:00・13:00・14:00・15:00・16:00。日曜・祝日は休みで、土曜は休みの日があります。\n"
               "・鋳物製作体験は90分コース（10:30・13:30・15:30。ぐい呑4,950円、小皿3,850円など）と30分コース（13:00・15:00。動物や花の箸置1個1,100円）。作ったものはその日に持ち帰れます。\n"
               "・カフェ「IMONO KITCHEN」は10:00〜18:00（ラストオーダー17:30）。錫の器で出てくるランチ。席の予約はできません。\n"
               "・世界遺産バスの「能作前」で降りてすぐ（新高岡から13分、460円）。新高岡駅からタクシーなら約15分。\n"
               "・写真は2025年11月。",
               "It’s a really interesting place where you can see traditional craftsmanship up close and experience Japanese culture through making things. It’s best to book both the factory tour and the workshop on the website.\n\n"
               "• 10:00–18:00, free entry, closed over New Year. You can just visit the gallery, shop and café.\n"
               "• The factory tour is free and takes about 30 minutes, at 11:00, 13:00, 14:00, 15:00 and 16:00. No tours on Sundays and holidays, and some Saturdays.\n"
               "• The casting workshop has a 90-minute course (10:30, 13:30, 15:30; a sake cup ¥4,950, a small plate ¥3,850, etc.) and a 30-minute course (13:00, 15:00; an animal or flower chopstick rest ¥1,100 each). You take your piece home the same day.\n"
               "• Café IMONO KITCHEN: 10:00–18:00 (last order 17:30), lunch served on tin tableware. No seat reservations.\n"
               "• Right by the Nousaku-mae stop of the World Heritage Bus (13 min from Shin-Takaoka, ¥460), or about 15 minutes by taxi from Shin-Takaoka.\n"
               "• Photos from November 2025."),
        gmaps=[gm("能作 本社工場", "Nousaku head office and factory", 36.66826, 136.99764, "能作 高岡市オフィスパーク8-1")],
        links=[link("official", "能作 工場見学・体験・カフェ", "Nousaku: tour, workshop and café (Japanese)", U["nousaku"]),
               link("info", "工場見学（予約）", "Factory tour (booking, Japanese)", U["nousaku_tour"]),
               link("info", "鋳物製作体験（予約）", "Casting workshop (booking, Japanese)", U["nousaku_lab"])],
        rows=[row("hours", "10:00〜18:00（カフェのラストオーダー17:30）", "10:00–18:00 (café last order 17:30)"),
              row("fee", "入場無料。工場見学無料。体験は1,100円〜", "Free entry and free tour. Workshop from ¥1,100"),
              row("closed", "年末年始（工場見学は日曜・祝日も休み、土曜は不定休）", "New Year (tours also off on Sundays, holidays and some Saturdays)")],
        tip=T("時間・料金・休みは能作の公式サイトで確かめました。", "Hours, prices and closing days from Nousaku’s website.")),

    tenbodai=dict(
        name=T("荻町城跡（おぎまちじょうあと）展望台", "Ogimachi viewpoint (Shiroyama)"), kind=T("展望台（白川郷を見下ろす）", "Viewpoint over Shirakawa-go"),
        caution=T("シャトルバスは12時台に運休。歩くなら和田家の裏から15〜20分", "No shuttle bus in the 12:00 hour. On foot, 15–20 min from behind the Wada House"),
        blurb=T("白川郷の写真でよく見る、合掌造りの家並みを見下ろす眺めはここから。",
                "The famous view down over Shirakawa-go’s thatched houses is from here."),
        lat=36.262955, lng=136.907963,
        body=T("展望台から見下ろす合掌造りの家並みは、冬の雪景色も、秋の紅葉もみごとです。夕方は山の影が集落にかかって、また違う表情になります。\n\n"
               "・歩くなら、集落の中の和田家の裏の遊歩道から15〜20分の上り坂。展望台シャトルバスは上り9:00〜15:40、下り9:10〜16:10で、12時台は走りません（白川郷観光協会）。シャトルバスの運賃は要確認。\n"
               "・冬は遊歩道が雪や氷で滑りやすいので、滑りにくい靴で。上りはシャトルバス、下りを歩く、でも。\n"
               "・1月のライトアップの日は、歩いて上る道が15:45まで、展望台は16:10に閉まります。\n"
               "・写真は2025年1月（雪）と2026年11月の夕方。",
               "The view of the thatched houses from here is wonderful in winter snow and in autumn colour. Late in the day the mountain shadow falls across the village and it looks different again.\n\n"
               "• On foot it’s a 15–20 minute uphill walk from the path behind the Wada House in the village. The viewpoint shuttle bus runs up 9:00–15:40 and down 9:10–16:10, but not in the 12:00 hour (Shirakawa-go Tourist Association). Shuttle fare: please check.\n"
               "• In winter the path can be snowy or icy, so wear shoes with grip. You can ride up and walk down.\n"
               "• On January light-up days the walking path closes at 15:45 and the viewpoint at 16:10.\n"
               "• Photos from January 2025 (snow) and a November 2026 evening."),
        gmaps=[gm("荻町城跡展望台", "Ogimachi viewpoint", 36.262955, 136.907963, "荻町城跡展望台")],
        links=[link("official", "白川郷観光協会", "Shirakawa-go Tourist Association", U["shirakawa"], U["shirakawa_en"])],
        rows=[row("bus", "展望台シャトルバス 上り9:00〜15:40、下り9:10〜16:10（12時台は運休）", "Viewpoint shuttle: up 9:00–15:40, down 9:10–16:10 (none in the 12:00 hour)"),
              row("fee", "展望台は無料（シャトルバスの運賃は要確認）", "Viewpoint free (shuttle fare: please check)")],
        tip=T("シャトルバスの時間と歩く時間は、白川郷観光協会のお知らせ（2026年11月6日）で確かめました。", "Shuttle times and the walking time from the Shirakawa-go Tourist Association’s notice of 6 Nov 2026.")),

    shirakawa=dict(
        name=T("白川郷（しらかわごう）荻町の集落", "Shirakawa-go (Ogimachi village)"), kind=T("世界遺産の合掌造り集落", "World Heritage village of thatched farmhouses"),
        blurb=T("3つの集落の中でいちばん有名で、いちばん大きな村。庄川の吊り橋を渡って入ります。",
                "The best known and biggest of the three villages. You walk in across a suspension bridge over the Sho River."),
        lat=36.259924, lng=136.907628,
        body=T("3つの中でいちばん有名な集落で、そのぶん観光客もいちばん多いです。白川郷はとても有名で人気ですが、五箇山にも美しい合掌造りの集落があるので、このマップでは両方を1日で回ります。\n\n"
               "・バスは集落の入口の白川郷バスターミナルに着きます。庄川にかかる吊り橋「であい橋」を渡ると集落です。\n"
               "・大きな合掌造りの和田家（国の重要文化財）は中を見学できます（時間・料金は要確認）。展望台への遊歩道はこの裏から。\n"
               "・田んぼや畑、家の軒下は私有地です。家の人が暮らしている集落なので、入らないように。\n"
               "・お昼は集落の中に食事処やカフェがたくさんありますが、12時前後はどこも混みます。店ごとに時間が違うので、着いたら早めに。\n"
               "・帰りの世界遺産バスは11:45・13:50・14:45・16:00発。金沢へ直接帰る高速バス（予約制）は13:50・15:10・15:55・17:30発。\n"
               "・写真は2025年1月（雪）と2026年11月（紅葉）。",
               "It’s the most famous of the three villages, so it’s also the busiest. Shirakawa-go is very well known, but Gokayama has beautiful gassho villages too, so this map covers both in one day.\n\n"
               "• Buses arrive at Shirakawa-go Bus Terminal at the edge of the village. Cross the Deai-bashi suspension bridge over the Sho River to enter.\n"
               "• The big Wada House (a national Important Cultural Property) is open inside (hours and fee: please check). The path to the viewpoint starts behind it.\n"
               "• Rice fields, gardens and eaves are private. People live here, so stay on the streets.\n"
               "• There are plenty of restaurants and cafés, but everywhere is busy around noon. Hours vary by shop, so eat early.\n"
               "• World Heritage Buses back leave at 11:45, 13:50, 14:45 and 16:00. Highway buses straight to Kanazawa (booking required) leave at 13:50, 15:10, 15:55 and 17:30.\n"
               "• Photos from January 2025 (snow) and November 2026 (autumn)."),
        gmaps=[gm("白川郷バスターミナル", "Shirakawa-go Bus Terminal", 36.262017, 136.906870, "白川郷バスターミナル"),
               gm("和田家", "Wada House", 36.259924, 136.907628, "和田家 白川村")],
        links=[link("official", "白川郷観光協会", "Shirakawa-go Tourist Association", U["shirakawa"], U["shirakawa_en"]), SEKAI],
        rows=[row("bus", "新高岡行き：白川郷11:45・13:50・14:45・16:00発", "To Shin-Takaoka: 11:45, 13:50, 14:45, 16:00"),
              row("bus", "金沢行き（予約制）：13:50・15:10・15:55・17:30発", "To Kanazawa (booking required): 13:50, 15:10, 15:55, 17:30")],
        tip=T("バスの時刻は加越能バスと北陸鉄道の公式サイトで確かめました。和田家の時間・料金は公式の情報が見つからなかったので書いていません。",
              "Bus times from Kaetsuno Bus and Hokuriku Railroad. Official hours and fees for the Wada House could not be found, so they are not given.")),

    suganuma=dict(
        name=T("菅沼（すがぬま）合掌造り集落（五箇山）", "Suganuma, Gokayama"), kind=T("世界遺産の合掌造り集落（9棟）", "World Heritage village (9 thatched houses)"),
        caution=T("12〜3月は9:00から。入場は16:00まで", "From 9:00 in Dec–Mar. Entry until 16:00"),
        blurb=T("川の曲がり角の小さな集落。白川郷よりずっと静かで、雪の日の景色は本当にきれいです。",
                "A small village in a bend of the river, far quieter than Shirakawa-go, and beautiful on a snowy day."),
        lat=36.40411, lng=136.88690,
        body=T("小さくコンパクトで、とても可愛らしい雰囲気です。白川郷に比べて混雑していないことが多く、ゆっくり楽しみやすいです。海外からの観光客も少なめに感じることがあり、のんびりした空気です。そして冬の雪景色は本当に美しいです。\n\n"
               "・4〜11月8:00〜17:00、12〜3月9:00〜17:00（入場は16:00まで）、12月31日〜1月1日休み。入るのにお金はかかりません。\n"
               "・バス停「菅沼」から歩いて1分。上の展望広場からはエレベーター（15人乗り）で集落へ下りられます。\n"
               "・合掌造りの中の資料館が2つ。火薬の原料「塩硝（えんしょう）」づくりを見せる塩硝の館と、昔の暮らしの道具の五箇山民俗館。2館共通券で大人400円、9:00〜16:30（12〜3月は16:00まで）。塩硝の館は修繕のあと2026年10月24日に再開しました。\n"
               "・お昼は天ぷら与八（9:00〜17:00、天ぷら定食1,500円から）か、いろりで焼く岩魚の吾郎平（ごろべい、10:00〜17:00）。どちらも休みは不定期です。\n"
               "・コインロッカーは高岡方面行きの菅沼バス停に（大200円、小100円）。\n"
               "・写真は2025年1月。",
               "It’s small and compact with a lovely, cosy feel. Compared with Shirakawa-go it’s usually much less crowded and easier to enjoy slowly, sometimes with fewer overseas visitors, so the atmosphere is relaxed. And the snowy winter scenery is truly beautiful.\n\n"
               "• Open 8:00–17:00 April–November and 9:00–17:00 December–March (entry until 16:00); closed 31 December–1 January. Free to walk around.\n"
               "• One minute’s walk from the Suganuma bus stop. From the viewing area above, a lift (15 people) takes you down into the village.\n"
               "• Two small museums inside thatched houses: the Ensho-no-Yakata on making saltpetre for gunpowder, and the Gokayama Folk Museum of old tools. Joint ticket ¥400, 9:00–16:30 (16:00 in Dec–Mar). The Ensho-no-Yakata reopened on 24 October 2026 after repairs.\n"
               "• For lunch: Yohachi for tempura (9:00–17:00, tempura set from ¥1,500) or Gorobei for iwana (river fish) grilled over the hearth (10:00–17:00). Both close on irregular days.\n"
               "• Coin lockers at the Suganuma bus stop for Takaoka (large ¥200, small ¥100).\n"
               "• Photos from January 2025."),
        gmaps=[gm("菅沼合掌造り集落", "Suganuma village", 36.40411, 136.88690, "菅沼合掌造り集落"),
               gm("菅沼バス停", "Suganuma bus stop", 36.403170, 136.888470, "菅沼 バス停 南砺市")],
        links=[link("official", "世界遺産 五箇山菅沼合掌造り集落", "Suganuma village (Japanese)", U["suganuma"]),
               link("info", "菅沼（五箇山総合案内所）", "Suganuma (Gokayama tourist information, Japanese)", U["suganuma_gi"]),
               link("info", "菅沼のお食事処", "Places to eat in Suganuma (Japanese)", U["suganuma_eat"])],
        rows=[row("hours", "4〜11月8:00〜17:00、12〜3月9:00〜17:00（入場16:00まで）", "Apr–Nov 8:00–17:00, Dec–Mar 9:00–17:00 (entry until 16:00)"),
              row("fee", "集落は無料。塩硝の館・五箇山民俗館の共通券400円", "Village free. Joint museum ticket ¥400"),
              row("closed", "12月31日〜1月1日（資料館は12月29日〜1月1日）", "31 Dec–1 Jan (museums 29 Dec–1 Jan)")],
        tip=T("時間・料金は菅沼の集落の公式サイト、バス停・エレベーター・コインロッカー・お店の時間は五箇山総合案内所の案内で確かめました。",
              "Hours and fees from the Suganuma village website; bus stop, lift, lockers and restaurant hours from the Gokayama tourist information site.")),

    ainokura=dict(
        name=T("相倉（あいのくら）合掌造り集落（五箇山）", "Ainokura, Gokayama"), kind=T("世界遺産の合掌造り集落（20棟）", "World Heritage village (20 thatched houses)"),
        caution=T("日没後の散策は遠慮するよう案内されています。冬は16時半ごろ暗くなります", "Visitors are asked not to wander after dark. In winter it gets dark around 16:30"),
        blurb=T("山に囲まれた段々畑の中に、合掌造りの家が並びます。上の撮影スポットから見る全景がいちばん。",
                "Thatched houses among terraced fields, ringed by mountains. The view from the lookout above the village is the best."),
        lat=36.42724, lng=136.93620,
        body=T("比較的大きめの集落で、雰囲気がとても素敵です。混んでいないことが多いのも、特におすすめする理由のひとつです。\n\n"
               "・バス停「相倉口」から坂を上って歩いて5分。集落の案内は8:30〜17:00、休みなし。入るのにお金はかかりません。\n"
               "・集落の全景は、駐車場の登り口から段々畑に沿って5〜6分上った撮影スポットから（五箇山総合案内所）。1枚目の写真はここから。\n"
               "・合掌造りの中で五箇山の産業（塩硝・養蚕・和紙）を見せる相倉伝統産業館や、和紙すきを体験できる五箇山和紙漉き体験館があります。相倉民俗館は当面休館です。\n"
               "・ひと休みは集落のまん中の茶店まつや（そば・うどん・ぜんざい、11:00〜15:30ラストオーダー、休みなし）か、合掌茶屋 相倉屋（9:00〜16:00、不定休）。\n"
               "・コインロッカーは白川郷方面行きの相倉口バス停と、駐車場の管理事務所の横に（各200円）。\n"
               "・冬の日の入りは16時35分ごろ（12月、富山）。16:45の最終バスに合わせて、明るいうちにバス停へ戻ります。\n"
               "・写真は2025年1月（雪）、2025年5月（初夏の田植えのころ）、2026年11月（秋）。",
               "It’s a fairly large village with a wonderful atmosphere. It’s often not crowded, which is one of the reasons it’s especially recommended.\n\n"
               "• Five minutes uphill on foot from the Ainokura-guchi bus stop. Village information hours are 8:30–17:00, every day. Free to walk around.\n"
               "• The whole-village view is from a lookout 5–6 minutes’ walk up along the terraced fields from the car park entrance (Gokayama tourist information). Photo 1 is from there.\n"
               "• Inside thatched houses: the Ainokura Traditional Industry Museum (saltpetre, silk, washi paper) and a washi papermaking workshop. The Ainokura Folk Museum is closed for now.\n"
               "• For a break: Matsuya in the middle of the village (soba, udon, sweet bean soup; last order 15:30, open every day) or Gassho Chaya Ainokuraya (9:00–16:00, irregular closing days).\n"
               "• Coin lockers at the Ainokura-guchi stop for Shirakawa-go and next to the car park office (¥200 each).\n"
               "• Winter sunset is around 16:35 (December, Toyama). Head back to the stop while it’s still light for the last bus at 16:45.\n"
               "• Photos from January 2025 (snow), May 2025 (early summer, rice planting) and November 2026 (autumn)."),
        gmaps=[gm("相倉合掌造り集落", "Ainokura village", 36.42724, 136.93620, "相倉合掌造り集落"),
               gm("相倉口バス停", "Ainokura-guchi bus stop", 36.430613, 136.939021, "相倉口 バス停")],
        links=[link("official", "相倉（五箇山総合案内所）", "Ainokura (Gokayama tourist information, Japanese)", U["ainokura"], "https://gokayama-info.jp/en/"),
               link("info", "茶店 まつや", "Matsuya tea house (Japanese)", U["matsuya"]),
               SEKAI],
        rows=[row("hours", "集落の案内8:30〜17:00（休みなし）", "Village information 8:30–17:00 (open daily)"),
              row("bus", "新高岡行きの最終：相倉口16:45発（新高岡17:55着）", "Last bus to Shin-Takaoka: Ainokura-guchi 16:45 (arr. 17:55)")],
        tip=T("時間・撮影スポット・コインロッカー・お店の時間は五箇山総合案内所の案内、日の入りは国立天文台の暦で確かめました。",
              "Hours, the lookout, lockers and café hours from the Gokayama tourist information site; sunset from the National Astronomical Observatory.")),

    kaeri=dict(
        name=T("新高岡から金沢へ（夜は金沢駅で海鮮）", "Back to Kanazawa (seafood at the station)"), kind=T("駅", "Station"),
        blurb=T("最終の世界遺産バスで新高岡へ。新幹線で13分、18時台に金沢駅に戻れます。",
                "The last World Heritage Bus to Shin-Takaoka, then 13 minutes by Shinkansen: back in Kanazawa soon after 18:00."),
        lat=36.578070, lng=136.647904,
        body=T("・相倉口16:45発のバスは新高岡駅に17:55着。新幹線は18:06発（金沢18:20着）、18:34発（18:48着）、18:50発（19:04着）。\n"
               "・高岡駅前まで乗れば18:10着。在来線で金沢へ帰ることもできます。\n"
               "・金沢に来たら、海鮮は食べてほしいです。金沢駅の中の「魚がし食堂 Rinto店」は手頃で量が多く、満足度がとても高いお店。アクセスは抜群ですが、1時間ほど待つこともあります（営業時間は要確認）。金沢のページに詳しく書いています。\n"
               "・写真は金沢駅の鼓門と魚がし食堂（2025年11月）。",
               "• The 16:45 bus from Ainokura-guchi reaches Shin-Takaoka at 17:55. Shinkansen to Kanazawa at 18:06 (arr. 18:20), 18:34 (18:48) and 18:50 (19:04).\n"
               "• Or stay on to Takaoka-ekimae (18:10) and take a local train back.\n"
               "• If you come to Kanazawa, seafood is something you should try. Uogashi Shokudo’s Rinto branch inside Kanazawa Station is affordable, generous and very satisfying. You can’t beat the location, but sometimes there’s an hour’s wait (opening hours: please check). More on the Kanazawa page.\n"
               "• Photos: the station’s Tsuzumi-mon gate and Uogashi Shokudo (November 2025)."),
        gmaps=[gm("金沢駅", "Kanazawa Station", 36.578070, 136.647904, "金沢駅"),
               gm("魚がし食堂 Rinto店", "Uogashi Shokudo, Rinto branch", 36.57827, 136.64776, "魚がし食堂 Rinto店 金沢")],
        links=[JR, link("info", "金沢のページ（魚がし食堂）", "Kanazawa page (Uogashi Shokudo)", U["kanazawa"])],
        rows=[row("train", "新高岡18:06→金沢18:20、18:34→18:48、18:50→19:04", "Shin-Takaoka 18:06 → Kanazawa 18:20; 18:34 → 18:48; 18:50 → 19:04"),
              row("fee", "新高岡→金沢 1,560円（自由席）", "Shin-Takaoka → Kanazawa ¥1,560 (non-reserved)")],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました（同じ時刻）。魚がし食堂の時間は公式の情報が見つからず、要確認です。",
              "Times from a route planner for 3 and 5 December 2026 (the same on both days). Official hours for Uogashi Shokudo could not be found.")),
)

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
END = dict(
    ainokura=dict(
        pre=T("15:16のバスで相倉口15:30着。坂を上って5分で集落、まず撮影スポットへ上って全景を。16:45の最終バスの5分前にはバス停へ。",
              "The 15:16 bus reaches Ainokura-guchi at 15:30. Five minutes uphill to the village: go straight up to the lookout for the whole view. Be back at the stop 5 minutes before the last bus at 16:45."),
        time=(VIS, "15:30〜16:40", "15:30–16:40")),
    kaeri=dict(
        pre=T("相倉口16:45発→新高岡17:55着。新幹線18:06発で金沢18:20着。", "Ainokura-guchi 16:45 → Shin-Takaoka 17:55, then the 18:06 Shinkansen to Kanazawa (18:20)."),
        time=(DEP, "相倉口16:45 → 金沢18:20", "Ainokura-guchi 16:45 → Kanazawa 18:20")),
)

LATE = dict(
    file="gokayama.json", course="late",
    order=["kanazawa", "shintakaoka", "tenbodai", "shirakawa", "suganuma", "ainokura", "kaeri"],
    spots=dict(
        kanazawa=dict(
            pre=T("予約なしで3つの集落を回る日。金沢9:17発のはくたか558号（自由席）で新高岡9:30着。9:30発のつるぎ4号（9:43着）でも間に合います。",
                  "A day for all three villages with no booking. Take the 9:17 Hakutaka 558 (non-reserved) to Shin-Takaoka, arriving 9:30. The 9:30 Tsurugi 4 (arr. 9:43) also works."),
            time=(DEP, "金沢9:17（新幹線）", "Kanazawa 9:17 (Shinkansen)")),
        shintakaoka=dict(
            pre=T("新高岡駅9:50発の白川郷行き（4番のりば）。相倉・菅沼を通り過ぎて、先に白川郷へ（11:45着）。混むのは白川郷なので、五箇山は人が減る午後に回します。",
                  "The 9:50 to Shirakawa-go from stop 4. Ride past Ainokura and Suganuma to Shirakawa-go first (11:45). Shirakawa-go is the crowded one, so Gokayama comes in the quieter afternoon."),
            time=(MOV, "新高岡9:50 → 白川郷11:45", "Shin-Takaoka 9:50 → Shirakawa-go 11:45")),
        tenbodai=dict(
            pre=T("昼どきの混む時間は先に展望台へ。12時台はシャトルバスがないので、バスターミナルからであい橋を渡り、和田家の裏の遊歩道を歩いて上ります（15〜20分）。",
                  "Beat the lunch crowd by going up to the viewpoint first. There is no shuttle in the 12:00 hour, so cross Deai-bashi and walk up the path behind the Wada House (15–20 min)."),
            time=(VIS, "12:00〜12:40", "12:00–12:40")),
        shirakawa=dict(
            pre=T("展望台から下りて、お昼と集落歩き。13:50発の新高岡行きに乗るので、13:40にはバスターミナルへ。白川郷でもっとゆっくりしたい人は、14:45のバスで相倉へ直行（菅沼はバスの窓から）。",
                  "Walk down for lunch and the village. Be at the bus terminal by 13:40 for the 13:50 to Shin-Takaoka. Want more time here? Take the 14:45 straight to Ainokura and see Suganuma from the window."),
            time=(VIS, "12:40〜13:45", "12:40–13:45")),
        suganuma=dict(
            pre=T("白川郷13:50発で菅沼14:21着。資料館は16:00（冬）・16:30までなので、先に塩硝の館へ。15:16のバスで相倉へ。",
                  "The 13:50 from Shirakawa-go reaches Suganuma at 14:21. The museums close at 16:00 in winter (16:30 otherwise), so see the Ensho-no-Yakata first. Take the 15:16 bus on to Ainokura."),
            time=(VIS, "14:21〜15:15", "14:21–15:15")),
        **END,
    ),
)

EARLY = dict(
    file="gokayama-early.json", course="early",
    order=["nishiguchi", "tenbodai", "shirakawa", "suganuma", "ainokura", "kaeri"],
    spots=dict(
        nishiguchi=dict(
            pre=T("白川郷に人が増える前に着く日。金沢駅西口8:10発（予約制）で白川郷9:25着。帰りは予約のいらない世界遺産バスで五箇山を回ります。",
                  "Reach Shirakawa-go before the crowds. The 8:10 from Kanazawa West Exit (booking required) arrives at 9:25. Afterwards the World Heritage Bus (no booking) takes you through Gokayama."),
            time=(DEP, "金沢駅西口8:10（予約制）", "Kanazawa West Exit 8:10 (booked)")),
        tenbodai=dict(
            pre=T("バスターミナルから歩いて和田家の前の乗り場へ。シャトルバス（9:00〜）で上がるか、遊歩道を歩いて15〜20分。朝のうちは人が少なめです。",
                  "Walk to the shuttle stop by the Wada House and ride up (from 9:00), or take the path on foot (15–20 min). It’s quieter in the morning."),
            time=(VIS, "9:40〜10:20", "9:40–10:20")),
        shirakawa=dict(
            pre=T("下りたら集落をゆっくり。和田家、であい橋、田んぼの間の道。11:45発の新高岡行きに乗るので、11:35にはバスターミナルへ（お昼は菅沼で）。",
                  "Walk down and take your time: the Wada House, Deai-bashi, the lanes between the fields. Be at the bus terminal by 11:35 for the 11:45 to Shin-Takaoka (lunch is in Suganuma)."),
            time=(VIS, "10:20〜11:40", "10:20–11:40")),
        suganuma=dict(
            pre=T("白川郷11:45発で菅沼12:16着。お昼は与八か吾郎平で。塩硝の館と民俗館を見て、14:21のバスで相倉へ。",
                  "The 11:45 reaches Suganuma at 12:16. Lunch at Yohachi or Gorobei, then the two museums, and the 14:21 bus on to Ainokura."),
            time=(VIS, "12:16〜14:20", "12:16–14:20")),
        ainokura=dict(
            pre=T("菅沼14:21発で相倉口14:35着。撮影スポットから全景を見て、まつやでぜんざい（ラストオーダー15:30）。16:45の最終バスの5分前にはバス停へ。",
                  "The 14:21 reaches Ainokura-guchi at 14:35. See the view from the lookout, then sweet bean soup at Matsuya (last order 15:30). Be back at the stop 5 minutes before the last bus at 16:45."),
            time=(VIS, "14:35〜16:40", "14:35–16:40")),
        kaeri=END["kaeri"],
    ),
)

NOUSAKU = dict(
    file="gokayama-nousaku.json", course="nousaku",
    order=["kanazawa", "shintakaoka", "nousaku", "ainokura", "kaeri"],
    spots=dict(
        kanazawa=dict(
            pre=T("白川郷には行かず、鋳物づくりと相倉でゆっくりする日。金沢9:17発のはくたか558号で新高岡9:30着。",
                  "A slower day without Shirakawa-go: metal casting, then Ainokura. Take the 9:17 Hakutaka 558 to Shin-Takaoka (9:30)."),
            time=(DEP, "金沢9:17（新幹線）", "Kanazawa 9:17 (Shinkansen)")),
        shintakaoka=dict(
            pre=T("新高岡駅9:50発の白川郷行き（4番のりば）に乗って、13分の「能作前」で降ります（460円）。",
                  "Take the 9:50 to Shirakawa-go from stop 4 and get off 13 minutes later at Nousaku-mae (¥460)."),
            time=(MOV, "新高岡9:50 → 能作前10:03", "Shin-Takaoka 9:50 → Nousaku-mae 10:03")),
        nousaku=dict(
            pre=T("10:30から90分の鋳物製作体験（予約）。平日なら体験のあと13:00の工場見学も。お昼はIMONO KITCHENで。能作前13:48発のバスで相倉へ（相倉口14:38着）。",
                  "The 90-minute casting workshop from 10:30 (book ahead). On weekdays add the 13:00 factory tour. Lunch at IMONO KITCHEN, then the 13:48 bus from Nousaku-mae to Ainokura (arr. 14:38)."),
            time=(VIS, "10:03〜13:45", "10:03–13:45")),
        ainokura=dict(
            pre=T("能作前13:48発で相倉口14:38着。撮影スポット、伝統産業館、まつやでひと休み。菅沼にしたい人は乗ったまま菅沼で降りて（14:53着）、16:31の最終バスで帰ります。",
                  "The 13:48 reaches Ainokura-guchi at 14:38. The lookout, the industry museum and a break at Matsuya. Prefer Suganuma? Stay on to Suganuma (14:53) and take the last bus back at 16:31."),
            time=(VIS, "14:38〜16:40", "14:38–16:40")),
        kaeri=END["kaeri"],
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
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


S["shirakawa"]["notices"] = [N_SG_LIGHT]
S["tenbodai"]["notices"] = [N_SG_LIGHT]
S["suganuma"]["notices"] = [N_GK_LIGHT, N_NEWYEAR]
S["ainokura"]["notices"] = [N_GK_LIGHT]
S["nousaku"]["notices"] = [N_NEWYEAR]

NOTES = {
    "late": "「9時ごろに出発・予約なし」。金沢9:17→新高岡9:30→世界遺産バス9:50→白川郷11:45（展望台・集落）→13:50→菅沼14:21→15:16→相倉口15:30→16:45→新高岡17:55→金沢18:20。",
    "early": "「8:10の予約バスで白川郷へ」。金沢駅西口8:10（予約制）→白川郷9:25（展望台・集落）→世界遺産バス11:45→菅沼12:16（お昼）→14:21→相倉口14:35→16:45→新高岡17:55→金沢18:20。",
    "nousaku": "「能作と五箇山」。金沢9:17→新高岡9:50の世界遺産バス→能作前10:03（体験・お昼）→13:48→相倉口14:38→16:45→新高岡17:55→金沢18:20。",
}

for C in (LATE, EARLY, NOUSAKU):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    first_village = min(N[k] for k in C["order"] if k in ("tenbodai", "shirakawa", "suganuma", "ainokura", "nousaku"))
    sections = [{"first": 1, "last": first_village - 1, "area": T("金沢 → 新高岡", "Kanazawa → Shin-Takaoka"),
                 "title": T("新幹線と世界遺産バスで山の中へ", "Shinkansen, then the World Heritage Bus into the mountains")}]
    if C is EARLY:
        sections[0] = {"first": 1, "last": 1, "area": T("金沢 → 白川郷", "Kanazawa → Shirakawa-go"),
                       "title": T("予約したバスで、朝の白川郷へ", "A booked bus to Shirakawa-go in the morning")}
    if "nousaku" in N:
        sections.append({"first": N["nousaku"], "last": N["nousaku"], "area": T("高岡", "Takaoka"),
                         "title": T("鋳物の町の工場で、ものづくり体験", "Casting your own piece at a Takaoka foundry")})
    if "shirakawa" in N:
        sections.append({"first": N["tenbodai"], "last": N["shirakawa"], "area": T("白川郷", "Shirakawa-go"),
                         "title": T("展望台から見下ろして、集落を歩く", "The view from above, then the village streets")})
    g = [N[k] for k in ("suganuma", "ainokura") if k in N]
    sections.append({"first": min(g), "last": max(g), "area": T("五箇山", "Gokayama"),
                     "title": T("人の少ない、もう2つの合掌造りの集落", "Two quieter gassho villages")})
    sections.append({"first": N["kaeri"], "last": N["kaeri"], "area": T("新高岡 → 金沢", "Shin-Takaoka → Kanazawa"),
                     "title": T("最終バスで戻って、夜は金沢", "The last bus back, then evening in Kanazawa")})
    data = {
        "id": ID, "course": C["course"],
        "_note": "五箇山（相倉・菅沼）と白川郷（金沢から日帰り。gokayama/ のページ専用。形は eizan-line.json と同じ）。" + NOTES[C["course"]]
                 + "写真はすべてオーナーの写真（2024-09〜2026-11）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_gokayama_data.py で作る（直接直さない）。",
        "sections": sections,
        "focus": {"first": 2 if C is not EARLY else 2, "last": N["kaeri"] - 1},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]])
