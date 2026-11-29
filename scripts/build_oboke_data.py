#!/usr/bin/env python3
"""大歩危・小歩危と祖谷（高知か高松のホテルから日帰り）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_oboke_data.py   （そのあと python3 scripts/sync_oboke.py）
- 車なしで回る1日。祖谷（いや）の中は四国交通のバス（西祖谷線・祖谷渓線、2026年10月1日改正）の時刻に合わせて組んである。
  バスは西祖谷線が1日8往復、祖谷渓線（ひの字渓谷・ホテル祖谷温泉へ）が3往復だけなので、時刻はバスが先、見学はそのあいだ。
- 拠点は高知と高松の両方を調べた。どちらも大歩危に10時ごろ着いて、同じ時刻のバスで回れる（谷の中の時間割は同じ）。
  高知のほうが近くて安い（特急南風で50分、片道2,630円）。高松は特急しまんと3号（8:25発、乗り換えなし、1時間17分、3,210円）。
  なのでコースは拠点で2つ（内部の名前は late／early。sync_oboke.py のボタンは「高知から」「高松から」）:
- data/routes/oboke.json        … late ＝高知から（最初に開く）:
    高知9:13 南風8号→大歩危10:02→バス10:08→かずら橋夢舞台10:29→10:35 祖谷渓線でひの字渓谷（13分だけ降りる）→夢舞台11:06
    →かずら橋と琵琶の滝→12:11のバスで祖谷美人（祖谷そば）→13:13のバスで平家屋敷→14:26のバスで大歩危峡→遊覧船→道の駅大歩危
    →16:28のバス→大歩危16:42 南風15号→高知17:41（夜はひろめ市場など）
- data/routes/oboke-early.json  … early＝高松から:
    高松8:25 しまんと3号（阿波池田のあと小歩危の谷を通る）→大歩危9:42→あとは同じ→大歩危17:02 南風22号→宇多津→高松18:37
- どちらも「選んで回る」で開く。平家屋敷と道の駅の代わりに「ホテル祖谷温泉のケーブルカーと露天風呂」「小便小僧」を選べる
  （13:35の祖谷渓線で行き、14:52のバスで戻る。そのときの遊覧船は15:45ごろ）。高知からのコースは、帰りにバスで小歩危を通って
  阿波池田から帰る案も選べる（道の駅15:37のバス→阿波池田16:15→16:24の南風15号、高知着は同じ17:41）
- 季節：一年中使える。かずら橋の架け替え（2027年1月12日〜2月末ごろ、橋を渡れない）、道の駅の冬の火曜休み、1月1日のバス運休、
  冬の雪と凍結、定期観光バスの冬の運行日は notices の from/to で出す
- 時刻：JR は乗換案内の2026年12月3日（木）・5日（土）のダイヤ（どちらも同じ時刻だった）。JR四国は2027年3月ごろにダイヤ改正があり、
  2027年春には南風が全席指定になる予定（JR四国の ALL SHIKOKU Rail Pass の発表、2026年10月29日）。そのあと確かめ直す。
  バスは四国交通の時刻表 PDF（西祖谷線・祖谷渓線、2026年10月1日改正）。運賃は四国交通の GTFS-JP（2026年10月1日版、CC BY 4.0）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → コースごとの時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- 写真：谷の中はすべて Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧とクレジットは scripts/oboke_web_photos.json）。
  オーナーは行ったことがあるが写真がない（写真アプリには列車の窓から撮った数枚だけ）。オーナーの写真が入るときは <スポットのid>-<番号>.jpg。
  出発の駅だけはオーナーの写真（高知駅＝images/shimanto/kochi-* の写し、2025-09。高松駅＝images/takamatsu/eki-1・2 の写し、2025-09・2026-09）
- 文章は中立に（オーナーの体験・一人称は書かない。2026-11-30 オーナーの決まり）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "oboke"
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


WEB = json.load(open(f"{R}/scripts/{ID}_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    kochi=own("kochi", 2),
    takamatsu=own("takamatsu", 2),
    koboke=W("koboke"),
    eki=W("eki"),
    hinoji=W("hinoji"),
    kazura=W("kazura"),
    heike=W("heike"),
    iyaonsen=W("iyaonsen"),
    shoben=W("shoben"),
    boat=W("boat"),
    michinoeki=W("michinoeki"),
    kaeri=W("kaeri"),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
YK = "https://yonkoh.co.jp"
MT = "https://miyoshi-tourism.jp"
U = dict(
    yk_route=f"{YK}/routebus",
    yk_kaisei=f"{YK}/archives/info/local20261001-1",
    yk_nishiiya=f"{YK}/wp/wp-content/uploads/2026/09/20260921184153246.pdf",
    yk_iyakei=f"{YK}/wp/wp-content/uploads/2026/09/timetabele_iyakei_20261001.pdf",
    yk_iyakei_fare=f"{YK}/wp/wp-content/uploads/2026/09/fare_iyakei_20261001.pdf",
    yk_gtfs_info=f"{YK}/archives/info/%e6%a8%99%e6%ba%96%e7%9a%84%e3%81%aa%e3%83%90%e3%82%b9%e6%83%85%e5%a0%b1%e3%83%95%e3%82%a9%e3%83%bc%e3%83%9e%e3%83%83%e3%83%88%ef%bc%88gtfs-jp%ef%bc%89%e6%9b%b4%e6%96%b0%e3%81%ae%e3%81%8a%e3%81%97-2",
    yk_gtfs=f"{YK}/gtfs/gtfs.zip",
    yk_teikan=f"{YK}/teikan_oboke_iya",
    yk_teikan_cal=f"{YK}/teikan_list_oi",
    yk_teikan_en=f"{YK}/wp/wp-content/uploads/2026/08/20260808_teikan_en.pdf",
    yk_unkou=f"{YK}/unkouinfo",
    mt_kazura=f"{MT}/spot/iyanokazurabashi/",
    mt_kazura_en=f"{MT}/en/",
    mt_kakekae=f"{MT}/news/26012/",
    mt_kengaku=f"{MT}/news/25992/",
    mt_heike=f"{MT}/spot/heikeyashikimuseum/",
    mt_iyakei=f"{MT}/spot/iyakei-peeingboy/",
    mt_michinoeki=f"{MT}/spot/restareaoboke-lapisoboke/",
    mt_boat=f"{MT}/spot/obokeyuransen/",
    boat="https://mannaka.co.jp/sightseeingboat/",
    boat_price="https://mannaka.co.jp/%e5%a4%a7%e6%ad%a9%e5%8d%b1%e5%b3%a1%e8%a6%b3%e5%85%89%e9%81%8a%e8%a6%a7%e8%88%b9-%e4%b9%97%e8%88%b9%e6%96%99%e9%87%91%e5%a4%89%e6%9b%b4%e3%81%ae%e3%81%8a%e7%9f%a5%e3%82%89%e3%81%9b/",
    mannaka_rest="https://mannaka.co.jp/restaurant",
    yamashiro="https://yamashiro-info.jp/",
    yamashiro_see="https://yamashiro-info.jp/?page_id=71",
    iyaonsen="https://www.iyaonsen.co.jp/",
    iyaonsen_roten="https://www.iyaonsen.co.jp/onsen/roten/",
    iyaonsen_onsen="https://www.iyaonsen.co.jp/onsen/",
    iyaonsen_cable="https://www.iyaonsen.co.jp/cablecar/",
    iyaonsen_access="https://www.iyaonsen.co.jp/access/",
    iyaonsen_rest="https://www.iyaonsen.co.jp/restaurant/",
    iyaonsen_en="https://www.iyaonsen.co.jp/en/",
    iyabijin="https://www.iyabijin.jp/",
    st_oboke="https://www.jr-shikoku.co.jp/01_trainbus/kakueki/oboke/",
    icoca="https://www.jr-shikoku.co.jp/icoca/icoca03-area.html",
    asrp="https://www.jr-shikoku.co.jp/global/en/news/pdf/20261029_all-shikoku-rail-pass.pdf",
    jr_info="https://www.jr-shikoku.co.jp/info/",
    hirome="https://www.hirome.co.jp/",
    kochi_map="../kochi/", takamatsu_map="../takamatsu/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("高知→大歩危 朝（平日・土曜）", q("高知", "大歩危", D1, "06:30"), "特急南風4号 7:00→7:50、南風6号 8:01→8:49、南風8号 9:13→10:02。2,630円（乗車券1,430円＋自由席1,200円）。土曜（12/5）も同じ"),
    ("高知→大歩危 9時ごろ（平日・土曜）", q("高知", "大歩危", D1, "08:30"), "南風8号 9:13→10:02、南風10号 10:13→11:04、南風12号 11:13→12:05。土曜も同じ"),
    ("高松→大歩危 朝（平日・土曜）", q("高松(香川県)", "大歩危", D1, "08:20"),
     "特急しまんと3号 高松8:25→（坂出8:40・多度津8:50・琴平9:01・阿波池田9:24）→大歩危9:42、乗り換えなし、3,210円（乗車券2,010円＋自由席1,200円）。"
     "次は9:04 快速サンポート南風リレー号→宇多津9:26／9:33 南風3号→大歩危10:41。土曜も同じ"),
    ("高松→大歩危 7時台（平日・土曜）", q("高松(香川県)", "大歩危", D1, "07:00"), "7:10 南風リレー号→宇多津7:44／7:46 南風1号→大歩危8:47"),
    ("大歩危→高知 夕方〜夜（平日・土曜）", q("大歩危", "高知", D1, "15:30"),
     "南風13号 15:42→16:39、15号 16:42→17:41、17号 17:42→18:44、19号 18:52→19:44、21号 19:48→20:42、23号 20:52→21:44、21:58→22:47（最終）。2,630円。土曜も同じ"),
    ("大歩危→高松 夕方〜夜（平日・土曜）", q("大歩危", "高松(香川県)", D1, "16:30"),
     "南風20号 16:02→宇多津17:06／17:11 快速→高松17:33、南風22号 17:02→宇多津18:05／18:11→高松18:37、南風24号 18:05→19:35、"
     "南風26号 19:30→21:04、南風28号 20:23→21:55、しまんと4号 21:28→22:46（乗り換えなし、最終）。3,210円。土曜も同じ"),
    ("阿波池田→高知・高松（小歩危をバスで通って帰る日）", q("阿波池田", "高知", D1, "16:20"),
     "南風15号 阿波池田16:24→高知17:41（3,030円）、17号 17:24→18:44。高松へは南風20号 16:23→宇多津→高松17:33（2,840円）、南風22号 17:23→18:37。土曜も同じ"),
    ("四国交通 西祖谷線 時刻表（2026年10月1日改正、PDF）", U["yk_nishiiya"],
     "大歩危駅前→かずら橋夢舞台（21分）：8:58・10:08・11:08・11:58・13:08・14:53・16:33・17:08発。かずら橋夢舞台→大歩危駅前：8:11・9:11・11:11・12:11・13:11・14:11・15:11・17:41発。"
     "平家屋敷前（下り）9:04・10:14・11:14・12:04・13:14・15:04・16:39・17:14、（上り）8:26・9:26・11:26・12:26・13:26・14:26・15:26・18:01。"
     "祖谷美人（上り）8:13・9:13・11:13・12:13・13:13・14:13・15:13・17:43、（下り）9:16・10:26・11:26・12:16・13:26・15:16・16:51・17:26。"
     "大歩危峡（上り）8:38・9:38・11:38・12:38・13:38・14:38・15:38・18:13、（下り）8:52・10:02・11:02・11:52・13:02・14:47・16:27・16:52。"
     "道の駅大歩危（上り）15:37→小歩危峡15:45→阿波池田バスターミナル16:15、（下り）16:28→大歩危駅前16:31。1月1日は全便運休。平日・土日祝とも同じ"),
    ("四国交通 祖谷渓線 時刻表（2026年10月1日改正、PDF）", U["yk_iyakei"],
     "かずら橋夢舞台10:35・13:35・14:35→ひの字渓谷10:44・13:44・14:44→ホテル祖谷温泉10:49・13:49・14:49。ホテル祖谷温泉10:52・13:52・14:52→ひの字渓谷10:57・13:57・14:57→かずら橋夢舞台11:06・14:06・15:06。1月1日は全便運休"),
    ("四国交通 路線バスダイヤ改正のお知らせ（2026年10月1日）", U["yk_kaisei"], "西祖谷線を6往復から8往復に。祖谷線（シャトル）を廃止し、かずら橋夢舞台〜ホテル祖谷温泉の祖谷渓線を新設"),
    ("四国交通 路線バス", U["yk_route"], "ホテル祖谷温泉・ひの字渓谷など祖谷渓谷方面は祖谷渓線。大歩危方面からはかずら橋夢舞台で乗り換え"),
    ("四国交通 GTFS-JP（2026年10月1日版、CC BY 4.0）の運賃", U["yk_gtfs"],
     "大歩危駅前→かずら橋夢舞台670円、かずら橋夢舞台→ひの字渓谷420円、かずら橋夢舞台↔ホテル祖谷温泉570円、かずら橋夢舞台↔祖谷美人250円、祖谷美人→平家屋敷前530円、"
     "平家屋敷前→大歩危峡330円、かずら橋夢舞台→大歩危峡730円、大歩危峡・道の駅大歩危→大歩危駅前110円、道の駅大歩危→阿波池田バスターミナル670円。停留所の位置もこのデータから"),
    ("四国交通 定期観光バス 大歩危祖谷コース", U["yk_teikan"],
     "JR阿波池田駅10:55発→阿波池田BT11:10→JR大歩危駅11:45（予約専用乗車）→平家屋敷→昼食→かずら橋13:10〜13:55→ひの字渓谷→小便小僧→道の駅大歩危→大歩危峡船下り15:30〜16:15→JR阿波池田駅16:50着。"
     "大人13,000円（かずら橋・平家屋敷・道の駅大歩危・船下り・食事込み）。2026年4〜11月の運行日カレンダーの日。2か月前から予約、2日前までに支払い。"
     "にし阿波体験割引キャンペーン：2026年12月〜2027年2月の土日祝は8,000円（12/26〜1/3は運休、専用サイトから予約）。大きな荷物は載せられない"),
    ("祖谷のかずら橋（三好市観光協会）", U["mt_kazura"],
     "シラクチカズラ（約6トン）、長さ45m・幅2m・水面上14m、3年ごとに架け替え、国の重要有形民俗文化財。4〜6月8:00〜18:00、7〜8月7:30〜18:30、9〜3月8:00〜17:00（時間に橋の入口が閉まる）。"
     "年中無休、雨天も営業（大雨警報などで臨時休業あり）。大人550円・小学生350円、キャッシュレス可。かずら橋夢舞台から徒歩約5分。ライトアップ毎日19:00〜21:30（渡橋不可）。橋を渡って左へ50mほどで落差約40mの琵琶の滝"),
    ("祖谷のかずら橋 架け替え工事のお知らせ（三好市観光協会、2026年10月16日）", U["mt_kakekae"],
     "3年に一度の架け替え。期間中は渡橋できない、夜のライトアップも中止。架け替え期間 2027年1月12日〜2月末日頃まで（雪で遅れることあり）"),
    ("祖谷のかずら橋 架け替え見学会（三好市観光協会）", U["mt_kengaku"],
     "2027年1月16日・23日・30日・2月6日（土）の10:00〜11:30と13:00〜14:30、各回約90分・定員15名程度、1人1,500円、集合はかずら橋夢舞台、予約は三好市観光協会（0883-76-0877）。冬の祖谷は積雪・路面凍結の場合がある"),
    ("平家屋敷民俗資料館（三好市観光協会）", U["mt_heike"],
     "三好市重要有形文化財。安徳帝の御典医・堀川内記の子孫代々の屋敷。樹齢800年の老樹、鎧・旗・古文書・生活用具の展示。3〜11月9:00〜17:00、12〜2月9:00〜16:00、年中無休（臨時休業あり）。一般500円・小学生300円。平家屋敷前バス停下車すぐ"),
    ("祖谷渓・小便小僧・ひの字渓谷（三好市観光協会）", U["mt_iyakei"],
     "V字の渓谷、エメラルドグリーンの祖谷川。秋は谷底から峰まで紅葉、車・バスからも見える。祖谷街道の開設工事で残った岩の上に、度胸試しの逸話をもとにした小便小僧。無料"),
    ("大歩危峡観光遊覧船（公式）", U["boat"],
     "9:00〜17:00（最終出航16:30）、随時運航、年中無休（増水・強風などで欠航、水量が少ないと短縮運航）。大人1,800円・小人900円（3歳〜小学生）。予約不要、1名から。"
     "往復約30分（4km）。乗船券は大歩危峡まんなか1階で、乗船名簿を記入。救命具の着用が必要"),
    ("大歩危峡観光遊覧船 乗船料金変更のお知らせ（2026年6月17日）", U["boat_price"], "2026年9月1日から大人1,500円→1,800円、小人750円→900円"),
    ("大歩危峡まんなか レストラン（公式）", U["mannaka_rest"], "レストラン9:00〜17:00（16:00ラストオーダー）、祖谷そば・川魚の塩焼き。お土産店9:00〜17:00"),
    ("大歩危峡まんなか・遊覧船（三好市観光協会）", U["mt_boat"], "JR大歩危駅から徒歩約25分、またはバスで大歩危峡バス停下車すぐ"),
    ("道の駅大歩危（公式）", U["yamashiro"],
     "9:00〜17:00。3〜11月は無休、12〜2月は火曜休館（祝日は翌日）、年末年始は臨時営業。共通手形（大歩危峡観光遊覧船・妖怪屋敷と石の博物館・かずら橋）大人2,550円・小学生1,300円、2日間有効"),
    ("妖怪屋敷と石の博物館（道の駅大歩危）", U["yamashiro_see"], "9:00〜16:30（最終入館）、大人800円・小中学生350円（セット）。2008年に世界妖怪協会から「怪遺産」に認定"),
    ("道の駅大歩危（三好市観光協会）", U["mt_michinoeki"], "JR大歩危駅から徒歩20分。トイレは24時間"),
    ("ホテル祖谷温泉 露天風呂（公式）", U["iyaonsen_roten"],
     "日帰り入浴7:30〜17:00（受付16:00まで）、大人2,000円・小人1,000円（ケーブルカー・露天風呂・展望風呂込み）、毎週水曜定休（祝日は別日）。"
     "貸切露天風呂 60分3,000円（税別）、日帰りは事前予約不可・空きがあれば、別に入浴料2,000円/人"),
    ("ホテル祖谷温泉 温泉（公式）", U["iyaonsen_onsen"], "展望風呂だけの日帰り入浴 大人700円・小人300円、7:30〜17:00（受付16時まで）、水曜定休。写真撮影NG、水着不可。タトゥーについての記載なし"),
    ("ホテル祖谷温泉 ケーブルカー（公式）", U["iyaonsen_cable"], "高低差170m・レール250m、露天風呂まで約5分、傾斜角42度。2023年春に4代目の新しい車体"),
    ("ホテル祖谷温泉 アクセス（公式）", U["iyaonsen_access"], "小便小僧は当館より徒歩5分"),
    ("ホテル祖谷温泉 レストラン（公式）", U["iyaonsen_rest"], "朝食7:00〜9:00・夕食18:00〜21:00。現在、お昼の営業は休み"),
    ("祖谷美人（公式）", U["iyabijin"], "そば処・祖谷美人 8:00〜17:00、定休日なし、食事だけの利用可。琵琶の滝の湧水を使う手打ちそば。ざるそば・ぼけあげそば・あめご膳など"),
    ("JR四国 大歩危駅", U["st_oboke"], "駅窓口なし（みどりの窓口・駅窓口とも「−」）。コインロッカー 有"),
    ("JR四国 ICOCAのご利用可能エリア", U["icoca"], "四国でICOCAが使えるのは香川県の一部の区間だけ。高知県・徳島県の土讃線の駅は入っていない"),
    ("JR四国 ALL SHIKOKU Rail Pass の変更（2026年10月29日）", U["asrp"],
     "2026年12月1日から3日間15,000円・7日間23,000円、指定席も利用可。四国の会社のバス路線は対象外。2027年春に特急しおかぜ・南風を全車指定席にする予定"),
    ("ひろめ市場（公式）", U["hirome"], "月〜土10:00〜23:00、日曜9:00〜23:00。店舗の営業時間は店舗により異なる"),
]]

JR = link("timetable", "JR四国 運行情報", "JR Shikoku service status", U["jr_info"])
BUS = link("timetable", "四国交通 西祖谷線・祖谷渓線の時刻表", "Shikoku Kotsu bus timetables (Japanese)", U["yk_route"])
BUS_NISHI = link("timetable", "西祖谷線の時刻表（PDF）", "West Iya Line timetable (PDF)", U["yk_nishiiya"])
BUS_IYAKEI = link("timetable", "祖谷渓線の時刻表（PDF）", "Iya Gorge Line timetable (PDF)", U["yk_iyakei"])

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_KAKEKAE = notice(
    "2027年1月12日〜2月末ごろは、かずら橋を渡れません", "Kazurabashi closed to walkers, 12 Jan – about end of Feb 2027",
    "3年に一度の架け替え工事です。期間中は橋を渡れず、夜のライトアップもありません（雪で工事が延びることもあります）。"
    "1月16日・23日・30日・2月6日（土）は架け替えの見学会（13:00〜14:30の回ならバスで間に合います。1,500円、三好市観光協会に予約 0883-76-0877）。",
    "The bridge is rebuilt every three years. During the work you can’t cross it and there is no night lighting (snow can delay the work). "
    "On Saturdays 16, 23, 30 January and 6 February there are guided viewings of the rebuilding (the 13:00–14:30 session fits the bus times; ¥1,500, book with the Miyoshi tourism association, 0883-76-0877, Japanese).",
    U["mt_kakekae"], start="2026-11-30", to="2027-03-10")
N_NEWYEAR = notice(
    "1月1日は祖谷のバスが全部運休", "No Iya buses on 1 January",
    "四国交通の西祖谷線・祖谷渓線は、1月1日は全便運休です（時刻表）。",
    "Shikoku Kotsu’s West Iya and Iya Gorge buses do not run at all on 1 January (timetable).",
    U["yk_nishiiya"], start="2026-12-20", to="2027-01-01")
N_SNOW = notice(
    "冬は雪と凍結に注意", "Snow and ice in winter",
    "冬の祖谷は、積雪や路面の凍結があります（三好市観光協会）。かずら橋のまわりの道や階段は滑りやすいので、滑りにくい靴で。バスが遅れることもあるので、四国交通の運行情報（0883-72-2171）も見てください。",
    "In winter Iya can get snow and icy roads (Miyoshi tourism association). Paths and steps around the bridge get slippery, so wear shoes with grip. Buses can run late; check Shikoku Kotsu’s service info (0883-72-2171, Japanese).",
    U["yk_unkou"], start="2026-12-01", to="2027-02-28")
N_MICHI_TUE = notice(
    "12〜2月は火曜休み", "Closed Tuesdays, December–February",
    "道の駅大歩危（妖怪屋敷と石の博物館）は、12〜2月は火曜が休館です（祝日なら翌日）。年末年始は臨時で開きます。火曜は遊覧船のあと、大歩危峡まんなかのレストランやお土産店（9:00〜17:00）で過ごしてから駅へ。",
    "The roadside station and its yokai and stone museum close on Tuesdays from December to February (the next day if Tuesday is a holiday); they open specially over New Year. On a Tuesday, spend the time after the boat at the Mannaka restaurant and shop (9:00–17:00) instead.",
    U["yamashiro"], start="2026-12-01", to="2027-02-28")
N_TEIKAN_WINTER = notice(
    "冬の定期観光バスは土日祝だけ", "Winter sightseeing bus: weekends and holidays only",
    "四国交通の定期観光バス「大歩危祖谷コース」は、2026年12月〜2027年2月は土日祝だけ（12月26日〜1月3日は運休）。この期間は専用サイトからの予約で8,000円（ふだんは13,000円）。",
    "Shikoku Kotsu’s Oboke–Iya sightseeing bus runs only at weekends and on holidays from December 2026 to February 2027 (not 26 Dec – 3 Jan). Booked through the campaign site it costs ¥8,000 instead of ¥13,000.",
    U["yk_teikan"], start="2026-11-30", to="2027-02-28")
N_NANPU_2027 = notice(
    "2027年春から南風は全席指定の予定", "Nanpu to become all-reserved in spring 2027",
    "JR四国の発表（2026年10月29日）では、特急南風・しおかぜは2027年春に全席指定になる予定です。そのあとは、このマップの自由席の料金と乗り方が変わります。",
    "JR Shikoku announced (29 Oct 2026) that the Nanpu and Shiokaze expresses will become all-reserved in spring 2027. After that, the unreserved-seat fares on this map no longer apply.",
    U["asrp"], start="2027-02-01", to="2027-06-30")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    kochi=dict(
        name=T("高知駅（出発）", "Kochi Station (start)"), kind=T("JR土讃線 特急南風", "JR Dosan Line, Nanpu express"),
        blurb=T("特急南風で大歩危まで50分ほど。山に入ると、線路は吉野川の深い谷に沿って走ります。",
                "The Nanpu express reaches Oboke in about 50 minutes, running up into the mountains along the deep valley of the Yoshino River."),
        lat=33.56721, lng=133.54349,
        body=T("・高知→大歩危は2,630円（乗車券1,430円＋自由席特急券1,200円）。南風は毎時ほぼ1本で、平日も土日も同じ時刻です。\n"
               "・大歩危駅には切符売り場がありません（JR四国の駅の案内）。帰りの切符も高知駅で一緒に買っておくと、あとが楽です。\n"
               "・高知県のJRでは、交通系ICカード（ICOCA・Suicaなど）は使えません（JR四国のICOCAエリアは香川県の一部だけ）。\n"
               "・ALL SHIKOKU Rail Pass（2026年12月1日からの販売分は3日間15,000円）でJRは乗れますが、祖谷のバスはパスの対象外です。\n"
               "・写真は2025年9月の高知駅。",
               "• Kochi → Oboke is ¥2,630 (¥1,430 fare + ¥1,200 unreserved express ticket). The Nanpu runs roughly hourly, at the same times on weekdays and weekends.\n"
               "• Oboke Station has no ticket office (JR Shikoku station guide). Buy your return ticket at Kochi Station too.\n"
               "• IC cards (ICOCA, Suica…) do not work on JR in Kochi Prefecture: JR Shikoku’s ICOCA area covers only part of Kagawa.\n"
               "• The ALL SHIKOKU Rail Pass (¥15,000 for 3 days for passes sold from 1 December 2026) covers the trains, but not the buses in Iya.\n"
               "• Photos: Kochi Station, September 2025."),
        gmaps=[gm("JR高知駅", "JR Kochi Station", 33.56721, 133.54349, "JR高知駅")],
        links=[JR, link("official", "JR四国 ICOCAが使える区間", "Where ICOCA works on JR Shikoku (Japanese)", U["icoca"]),
               link("official", "ALL SHIKOKU Rail Pass の変更（PDF）", "ALL SHIKOKU Rail Pass changes (PDF)", U["asrp"])],
        notices=[N_NANPU_2027],
        rows=[row("train", "南風8号 9:13→大歩危10:02（早めなら8:01→8:49）", "Nanpu 8: 9:13 → Oboke 10:02 (earlier: 8:01 → 8:49)"),
              row("fee", "高知→大歩危 2,630円（自由席）", "Kochi → Oboke ¥2,630 (unreserved)")],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました（どちらも同じ）。JR四国は2027年3月ごろにダイヤ改正があるはずです。",
              "Times from a route planner for 3 and 5 December 2026 (identical). JR Shikoku usually revises its timetable around March.")),

    takamatsu=dict(
        name=T("高松駅（出発）", "Takamatsu Station (start)"), kind=T("JR予讃線・土讃線 特急しまんと", "JR Yosan & Dosan lines, Shimanto express"),
        blurb=T("8:25の特急しまんと3号は、乗り換えなしで大歩危まで1時間17分。讃岐の平野から、阿波池田を過ぎると一気に谷へ入ります。",
                "The 8:25 Shimanto 3 runs straight to Oboke in 1 hr 17 min, leaving the Sanuki plain and plunging into the gorge after Awa-Ikeda."),
        lat=34.35050, lng=134.04660,
        body=T("・高松→大歩危は3,210円（乗車券2,010円＋自由席特急券1,200円）。しまんと3号は坂出・丸亀・多度津・善通寺・琴平・阿波池田に止まります。\n"
               "・このあとの列車は、9:04の快速サンポート南風リレー号で宇多津へ、南風3号に乗り換えて大歩危10:41着。これだと祖谷のバスが1本遅くなり、ひの字渓谷に寄る時間がなくなります。\n"
               "・ICOCAが使えるのは香川県の一部だけで、大歩危はエリアの外です。高松駅で切符を買います（大歩危駅には切符売り場がありません）。\n"
               "・ALL SHIKOKU Rail Pass でJRは乗れますが、祖谷のバスは対象外です。\n"
               "・写真は2025年9月・2026年9月の高松駅。",
               "• Takamatsu → Oboke is ¥3,210 (¥2,010 fare + ¥1,200 unreserved express ticket). Shimanto 3 stops at Sakaide, Marugame, Tadotsu, Zentsuji, Kotohira and Awa-Ikeda.\n"
               "• The next option is the 9:04 rapid to Utazu and the Nanpu 3 to Oboke (10:41). That puts you one bus later in Iya, with no time for the Hinoji viewpoint.\n"
               "• ICOCA works only on part of the Kagawa network and Oboke is outside it. Buy a ticket at Takamatsu (Oboke Station has no ticket office).\n"
               "• The ALL SHIKOKU Rail Pass covers the trains, not the buses in Iya.\n"
               "• Photos: Takamatsu Station, September 2025 and September 2026."),
        gmaps=[gm("JR高松駅", "JR Takamatsu Station", 34.35050, 134.04660, "JR高松駅")],
        links=[JR, link("official", "JR四国 ICOCAが使える区間", "Where ICOCA works on JR Shikoku (Japanese)", U["icoca"]),
               link("official", "ALL SHIKOKU Rail Pass の変更（PDF）", "ALL SHIKOKU Rail Pass changes (PDF)", U["asrp"])],
        notices=[N_NANPU_2027],
        rows=[row("train", "しまんと3号 8:25→大歩危9:42（乗り換えなし）", "Shimanto 3: 8:25 → Oboke 9:42 (direct)"),
              row("fee", "高松→大歩危 3,210円（自由席）", "Takamatsu → Oboke ¥3,210 (unreserved)")],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました（どちらも同じ）。JR四国は2027年3月ごろにダイヤ改正があるはずです。",
              "Times from a route planner for 3 and 5 December 2026 (identical). JR Shikoku usually revises its timetable around March.")),

    koboke=dict(
        name=T("小歩危（こぼけ）", "Koboke Gorge"), kind=T("峡谷（列車とバスの窓から）", "Gorge (seen from the train or bus)"),
        blurb=T("大歩危から3kmほど下流の峡谷。谷はせまく、白っぽい岩の間を吉野川が勢いよく流れます。",
                "About 3 km downstream from Oboke: a narrower gorge where the Yoshino River races between pale rocks."),
        lat=33.92400, lng=133.76000,
        body=T("・大歩危と合わせて「大歩危小歩危」として国の名勝です（2018年、三好市観光協会）。\n"
               "・車がない日は、列車かバスの窓から見るのがいちばん手軽です。土讃線は小歩危駅のあたりで吉野川のすぐ上を走り、国道32号を通る四国交通のバス（西祖谷線）も、川沿いの「小歩危峡」「小歩危駅前」に止まります。\n"
               "・遊覧船が走るのは上流の大歩危の区間です。",
               "• Together with Oboke it is a national Place of Scenic Beauty, “Oboke-Koboke” (2018; Miyoshi tourism association).\n"
               "• Without a car, the easiest view is from the train or bus window. The Dosan Line runs just above the river around Koboke Station, and Shikoku Kotsu’s West Iya bus along Route 32 stops at “Koboke-kyo” and “Koboke-eki-mae”.\n"
               "• The sightseeing boats run in the Oboke section upstream."),
        gmaps=[gm("小歩危峡", "Koboke Gorge", 33.92400, 133.76000, "小歩危峡"),
               gm("バス停 小歩危峡", "Koboke-kyo bus stop", 33.926313, 133.760251, "小歩危峡 バス停")],
        links=[BUS_NISHI, link("info", "大歩危小歩危（三好市観光協会）", "Oboke & Koboke (Miyoshi tourism, Japanese)", U["mt_kazura"])],
        rows=[],
        tip=T("名勝の指定は三好市観光協会、バスの時刻は四国交通の時刻表（2026年10月1日改正）で確かめました。",
              "Scenic designation from the Miyoshi tourism association; bus times from Shikoku Kotsu’s timetable (from 1 October 2026).")),

    eki=dict(
        name=T("大歩危駅（おおぼけ）と祖谷へのバス", "Oboke Station and the bus into Iya"), kind=T("駅・バス停（四国交通 西祖谷線）", "Station and bus stop (Shikoku Kotsu, West Iya Line)"),
        caution=T("祖谷へのバスは1日8本。現金を用意", "Only 8 buses a day into Iya. Bring cash"),
        blurb=T("祖谷（いや）へは、駅前から四国交通のバスで。1日8本なので、この1日はバスの時刻に合わせて組んであります。",
                "Buses into the Iya Valley leave from in front of the station. There are only eight a day, so this whole day is built around them."),
        lat=33.87640, lng=133.76750,
        body=T("・駅前のバス停「大歩危駅前」から西祖谷線で、かずら橋夢舞台まで21分・670円。かずら橋夢舞台行きは8:58・10:08・11:08・11:58・13:08・14:53・16:33・17:08発（2026年10月1日改正、平日も土日も同じ。1月1日は全便運休）。\n"
               "・祖谷からの帰り（かずら橋夢舞台発）は8:11・9:11・11:11・12:11・13:11・14:11・15:11・17:41で、大歩危駅前まで21分。\n"
               "・運賃は降りるときに払います。交通系ICカードが使えるかは公式に書かれていないので、小銭と千円札を用意しておきます。\n"
               "・駅にはコインロッカーがあります。切符売り場はありません（JR四国の駅の案内）。\n"
               "・列車が遅れて10:08のバスに乗れなかったら、次は11:08。そのときは、ひの字渓谷は午後の祖谷渓線（13:35）にまわします。\n"
               "・ガイドつきで回るなら、四国交通の定期観光バス「大歩危祖谷コース」も。大歩危駅11:45（予約した人だけ乗れる）から、平家屋敷・お昼・かずら橋・ひの字渓谷・小便小僧・道の駅大歩危・遊覧船を回って、阿波池田駅16:50着。大人13,000円（入場料・遊覧船・昼食込み）。2026年は4〜11月の決まった日、2026年12月〜2027年2月は土日祝だけ。2か月前から予約できます（英語・中国語の予約サイトもある）。高知10:13発の南風なら11:04、高松9:04発なら10:41に大歩危に着きます。",
               "• From the “Oboke-eki-mae” stop, the West Iya Line runs to Kazurabashi Yumebutai in 21 minutes for ¥670. Departures for Kazurabashi Yumebutai: 8:58, 10:08, 11:08, 11:58, 13:08, 14:53, 16:33, 17:08 (timetable from 1 October 2026, same every day; no buses on 1 January).\n"
               "• Back from Kazurabashi Yumebutai: 8:11, 9:11, 11:11, 12:11, 13:11, 14:11, 15:11, 17:41 (21 minutes to the station).\n"
               "• Pay when you get off. The company doesn’t say whether IC cards work, so carry coins and ¥1,000 notes.\n"
               "• The station has coin lockers but no ticket office (JR Shikoku station guide).\n"
               "• If a late train makes you miss the 10:08 bus, the next is 11:08; then see Hinoji Gorge from the 13:35 Iya Gorge bus instead.\n"
               "• For a guided day, Shikoku Kotsu’s Oboke–Iya sightseeing bus picks up at Oboke at 11:45 (booked passengers only) and visits the Heike house, lunch, Kazurabashi, Hinoji Gorge, the Peeing Boy, the roadside station and the boat, ending at Awa-Ikeda at 16:50. ¥13,000 including entries, the boat and lunch. In 2026 it ran on set days from April to November; from December 2026 to February 2027 at weekends and on holidays only. Booking opens two months ahead (English and Chinese booking site available). The 10:13 Nanpu from Kochi reaches Oboke at 11:04; the 9:04 from Takamatsu at 10:41."),
        gmaps=[gm("JR大歩危駅", "JR Oboke Station", 33.87640, 133.76750, "JR大歩危駅"),
               gm("バス停 大歩危駅前", "Oboke-eki-mae bus stop", 33.876675, 133.767317, "大歩危駅前 バス停")],
        links=[BUS_NISHI, BUS,
               link("official", "定期観光バス 大歩危祖谷コース", "Oboke–Iya sightseeing bus", U["yk_teikan"], U["yk_teikan_en"]),
               link("official", "JR四国 大歩危駅", "JR Shikoku: Oboke Station (Japanese)", U["st_oboke"])],
        notices=[N_NEWYEAR, N_TEIKAN_WINTER],
        rows=[row("bus", "大歩危駅前→かずら橋夢舞台 8:58・10:08・11:08・11:58・13:08・14:53・16:33・17:08（21分）", "Oboke-eki-mae → Kazurabashi Yumebutai 8:58, 10:08, 11:08, 11:58, 13:08, 14:53, 16:33, 17:08 (21 min)"),
              row("fee", "バス 大歩危駅前→かずら橋夢舞台 670円", "Bus Oboke-eki-mae → Kazurabashi Yumebutai ¥670"),
              row("pay", "バスは現金（ICカードは公式に記載なし）", "Bus: cash (IC cards not mentioned officially)")],
        tip=T("バスの時刻は四国交通の時刻表（2026年10月1日改正）、運賃は四国交通の公開データ（GTFS-JP、2026年10月1日版）、駅の設備はJR四国の駅の案内、定期観光バスは四国交通の公式ページで確かめました（2026年11月30日）。",
              "Bus times from Shikoku Kotsu’s timetable (from 1 October 2026), fares from its open data (GTFS-JP, 1 October 2026), station facilities from JR Shikoku, sightseeing bus from Shikoku Kotsu’s page (checked 30 November 2026).")),

    hinoji=dict(
        name=T("ひの字渓谷（ひのじけいこく）", "Hinoji Gorge"), kind=T("祖谷渓の展望（バス停の前）", "Iya Gorge viewpoint (at the bus stop)"),
        blurb=T("祖谷川が山すそをぐるりと回って、ひらがなの「ひ」の字を描く場所。深いV字の谷を上からのぞき込みます。",
                "Here the Iya River loops around a ridge in the shape of the hiragana “ひ” (hi). You look straight down into a deep V-shaped gorge."),
        lat=33.909131, lng=133.818476,
        body=T("・祖谷渓（いやけい）は深いV字の谷で、エメラルドグリーンの祖谷川が見下ろせます。秋は谷底から峰まで紅葉します（三好市観光協会）。無料。\n"
               "・行き方は、かずら橋夢舞台からの祖谷渓線（9分・420円）。祖谷渓線は1日3往復だけです（夢舞台発10:35・13:35・14:35、ホテル祖谷温泉発10:52・13:52・14:52）。\n"
               "・降りたら、帰りのバスまで13分。乗り遅れると次は3時間後なので、時計を見ながら。\n"
               "・温泉と小便小僧を選んだ日は、ここは13:44と14:57にバスの窓から見ます。",
               "• Iya Gorge is a deep V-shaped valley with the emerald-green Iya River far below. In autumn it is coloured from the riverbed to the ridges (Miyoshi tourism association). Free.\n"
               "• Take the Iya Gorge Line from Kazurabashi Yumebutai (9 minutes, ¥420). It runs only three times each way (from Yumebutai 10:35, 13:35, 14:35; from Hotel Iya Onsen 10:52, 13:52, 14:52).\n"
               "• Once off, you have 13 minutes before the bus back. Miss it and the next is three hours later, so keep an eye on the time.\n"
               "• If you pick the hot spring and the Peeing Boy, you see this view from the bus window at 13:44 and 14:57 instead."),
        gmaps=[gm("ひの字渓谷", "Hinoji Gorge", 33.909131, 133.818476, "ひの字渓谷")],
        links=[BUS_IYAKEI, link("info", "祖谷渓・小便小僧・ひの字渓谷（三好市観光協会）", "Iya Gorge (Miyoshi tourism, Japanese)", U["mt_iyakei"])],
        rows=[row("bus", "かずら橋夢舞台10:35→ひの字渓谷10:44、ひの字渓谷10:57→夢舞台11:06", "Yumebutai 10:35 → Hinoji 10:44; Hinoji 10:57 → Yumebutai 11:06"),
              row("fee", "無料（バスは夢舞台から420円）", "Free (bus from Yumebutai ¥420)")],
        tip=T("時刻は四国交通の祖谷渓線の時刻表（2026年10月1日改正）、運賃は四国交通の公開データで確かめました。",
              "Times from Shikoku Kotsu’s Iya Gorge Line timetable (from 1 October 2026); fare from its open data.")),

    kazura=dict(
        name=T("祖谷のかずら橋（いやのかずらばし）と琵琶の滝", "Iya Kazurabashi vine bridge and Biwa Falls"), kind=T("吊り橋（国の重要有形民俗文化財）", "Vine suspension bridge (Important Tangible Folk Cultural Property)"),
        caution=T("2027年1月12日〜2月末ごろは架け替えで渡れない", "Closed for rebuilding 12 Jan – about end of Feb 2027"),
        blurb=T("シラクチカズラのつるで編んだ長さ45mの吊り橋。足もとの板のすき間から、14m下の祖谷川が見えます。",
                "A 45-metre bridge woven from vines. Through the gaps between the boards you see the Iya River 14 metres below."),
        lat=33.87535, lng=133.83560,
        body=T("・シラクチカズラ（重さ約6トン）で編んだ吊り橋で、長さ45m・幅2m・水面から14m。3年ごとに架け替えます（三好市観光協会）。\n"
               "・渡れる時間は、9〜3月8:00〜17:00、4〜6月8:00〜18:00、7〜8月7:30〜18:30（時間になると橋の入口が閉まる）。年中無休で、雨でも渡れます（大雨警報などで休むことがあります）。550円、キャッシュレス可。\n"
               "・橋を渡ってすぐ左へ50mほど行くと、落差約40mの琵琶の滝。\n"
               "・バスの終点「かずら橋夢舞台」から歩いて5分。\n"
               "・お昼は祖谷そば。夢舞台12:11のバスで2分（250円）の「祖谷美人」は、琵琶の滝の湧き水で打つ手打ちそばの店で、8:00〜17:00・定休日なし（公式サイト）。降りるバス停は「祖谷美人」。\n"
               "・夜は19:00〜21:30にライトアップ（橋は渡れません）。帰りのバスはもうないので、祖谷に泊まる人向けです。",
               "• Woven from about six tonnes of silver-vine, the bridge is 45 m long, 2 m wide and 14 m above the water, and is rebuilt every three years (Miyoshi tourism association).\n"
               "• Open for crossing 8:00–17:00 (Sep–Mar), 8:00–18:00 (Apr–Jun), 7:30–18:30 (Jul–Aug); the gate closes at that time. Open every day, rain or shine (it may close in heavy-rain warnings). ¥550, cards and e-money accepted.\n"
               "• Turn left just after the bridge and walk about 50 m to Biwa Falls, a 40-metre drop.\n"
               "• Five minutes’ walk from the bus terminus, “Kazurabashi Yumebutai”.\n"
               "• Lunch: Iya soba. Take the 12:11 bus two minutes (¥250) to “Iya Bijin”, a soba restaurant using spring water from Biwa Falls, open 8:00–17:00 every day (official site). Get off at the “Iya Bijin” stop.\n"
               "• The bridge is lit 19:00–21:30 (no crossing), but there is no bus back by then, so this is for people staying in Iya."),
        gmaps=[gm("祖谷のかずら橋", "Iya Kazurabashi", 33.87535, 133.83560, "祖谷のかずら橋"),
               gm("バス停 かずら橋夢舞台", "Kazurabashi Yumebutai bus terminus", 33.874089, 133.832686, "かずら橋夢舞台"),
               gm("祖谷美人（そば処）", "Iya Bijin (soba)", 33.88321, 133.82157, "祖谷美人 そば 西祖谷山村善徳")],
        links=[link("info", "祖谷のかずら橋（三好市観光協会）", "Iya Kazurabashi (Miyoshi tourism, Japanese)", U["mt_kazura"]),
               link("official", "祖谷美人（そば処）", "Iya Bijin soba restaurant (Japanese)", U["iyabijin"]), BUS_NISHI],
        notices=[N_KAKEKAE, N_SNOW],
        rows=[row("hours", "9〜3月 8:00〜17:00、4〜6月 8:00〜18:00、7〜8月 7:30〜18:30", "Sep–Mar 8:00–17:00, Apr–Jun 8:00–18:00, Jul–Aug 7:30–18:30"),
              row("fee", "550円（小学生350円）", "¥550 (elementary pupils ¥350)"),
              row("closed", "なし（2027年1月12日〜2月末ごろは架け替えで渡れない）", "None (closed for rebuilding 12 Jan – about end of Feb 2027)", until="2027-03-10"),
              row("hours", "祖谷美人（お昼）8:00〜17:00、定休日なし", "Iya Bijin (lunch) 8:00–17:00, open daily")],
        tip=T("かずら橋の時間・料金・架け替えは三好市観光協会、祖谷美人は店の公式サイトで確かめました（2026年11月30日）。",
              "Bridge hours, fee and rebuilding from the Miyoshi tourism association; Iya Bijin from its own website (checked 30 November 2026).")),

    heike=dict(
        name=T("平家屋敷民俗資料館（へいけやしき）", "Heike Yashiki folk museum"), kind=T("資料館（江戸時代の民家）", "Museum in an Edo-period house"),
        blurb=T("平家の落人とともに祖谷に入ったと伝わる医師・堀川内記の子孫の屋敷。かやぶきの家に、鎧や古文書、山の暮らしの道具。",
                "The family home of the descendants of Horikawa Naiki, a court physician said to have come into Iya with the fleeing Heike clan. Armour, old documents and mountain tools fill a thatched house."),
        lat=33.88328, lng=133.78128,
        body=T("・安徳天皇の御典医だった堀川内記は、平家が滅んだとき一族とともに祖谷に入り、薬草の多いこの地で医者と神官を務めたと伝わります。江戸時代の民家をそのまま残し、庭には樹齢800年の木（三好市観光協会。三好市の重要有形文化財）。\n"
               "・3〜11月9:00〜17:00、12〜2月9:00〜16:00、年中無休（臨時休業あり）。500円（小学生300円）。\n"
               "・バス停「平家屋敷前」で降りてすぐ。",
               "• Horikawa Naiki, physician to the child emperor Antoku, is said to have come into Iya with the Heike clan after their defeat and worked here as a doctor and priest among the medicinal herbs. The Edo-period house is preserved as it was, with an 800-year-old tree in the garden (Miyoshi tourism association; a Miyoshi City cultural property).\n"
               "• 9:00–17:00 (Mar–Nov), 9:00–16:00 (Dec–Feb), open daily (occasional closures). ¥500 (elementary pupils ¥300).\n"
               "• Right by the “Heike-yashiki-mae” bus stop."),
        gmaps=[gm("平家屋敷民俗資料館", "Heike Yashiki folk museum", 33.88328, 133.78128, "平家屋敷民俗資料館")],
        links=[link("info", "平家屋敷民俗資料館（三好市観光協会）", "Heike Yashiki (Miyoshi tourism, Japanese)", U["mt_heike"]), BUS_NISHI],
        rows=[row("hours", "3〜11月 9:00〜17:00、12〜2月 9:00〜16:00", "Mar–Nov 9:00–17:00, Dec–Feb 9:00–16:00"),
              row("fee", "500円（小学生300円）", "¥500 (elementary pupils ¥300)")],
        tip=T("時間・料金・由来は三好市観光協会のページで確かめました（2026年11月30日）。",
              "Hours, fee and history from the Miyoshi tourism association (checked 30 November 2026).")),

    iyaonsen=dict(
        name=T("ホテル祖谷温泉のケーブルカーと露天風呂", "Hotel Iya Onsen: cable car and riverside bath"), kind=T("日帰り温泉（水曜休み）", "Day-visit hot spring (closed Wednesdays)"),
        caution=T("水曜休み。日帰りの受付は16:00まで。タトゥーの決まりは公式に記載なし", "Closed Wednesdays. Day entry until 16:00. Tattoo policy not stated"),
        blurb=T("傾斜42度の崖をケーブルカーで5分下ると、祖谷川のすぐ上に源泉かけ流しの露天風呂があります。",
                "A cable car drops five minutes down a 42-degree cliff to open-air baths of free-flowing spring water right above the Iya River."),
        lat=33.921324, lng=133.817731,
        body=T("・ケーブルカーは高低差170m・レール250mで、露天風呂まで約5分。車両は2023年春に新しくなりました（公式）。\n"
               "・日帰り入浴は7:30〜17:00（受付16:00まで）、水曜休み（祝日なら別の日）。露天風呂・ケーブルカー・展望風呂で大人2,000円。上の展望風呂だけなら700円。\n"
               "・貸切の露天風呂は60分3,000円（税別）＋1人2,000円の入浴料。日帰りは予約できず、空いていれば使えます（公式）。\n"
               "・タトゥーについては公式サイトに書かれていません（要確認。電話 0883-75-2311）。\n"
               "・お風呂の中は写真撮影ができません。ホテルのレストランは今は昼の営業を休んでいるので、お昼は先に済ませて来ます（公式）。\n"
               "・バス停「ホテル祖谷温泉」は祖谷渓線の終点。小便小僧へは歩いて5分です。",
               "• The cable car drops 170 m on 250 m of track, about five minutes to the open-air baths; new cars arrived in spring 2023 (official site).\n"
               "• Day visits 7:30–17:00 (last entry 16:00), closed Wednesdays (moved if a holiday). ¥2,000 for the riverside baths, cable car and view bath; the upstairs view bath alone is ¥700.\n"
               "• A private open-air bath costs ¥3,000 + tax for 60 minutes plus ¥2,000 entry per person; day visitors can’t book ahead and use it if free (official site).\n"
               "• The website says nothing about tattoos (please check by phone, 0883-75-2311, Japanese).\n"
               "• No photos in the baths. The hotel restaurant is not serving lunch at present, so eat before you come (official site).\n"
               "• The “Hotel Iya Onsen” stop is the end of the Iya Gorge Line. The Peeing Boy is five minutes’ walk."),
        gmaps=[gm("ホテル祖谷温泉", "Hotel Iya Onsen", 33.921324, 133.817731, "ホテル祖谷温泉")],
        links=[link("official", "ホテル祖谷温泉 露天風呂（公式）", "Hotel Iya Onsen baths (official, Japanese)", U["iyaonsen_roten"], U["iyaonsen_en"]),
               link("official", "ケーブルカー（公式）", "Cable car (official, Japanese)", U["iyaonsen_cable"]), BUS_IYAKEI],
        rows=[row("hours", "日帰り入浴 7:30〜17:00（受付16:00まで）", "Day bathing 7:30–17:00 (last entry 16:00)"),
              row("closed", "水曜（祝日なら別の日）", "Wednesdays (moved if a holiday)"),
              row("fee", "露天風呂・ケーブルカー込み2,000円、展望風呂だけ700円", "¥2,000 with cable car and riverside baths; view bath only ¥700"),
              row("tattoo", "公式に記載なし（要確認）", "Not stated officially (please check)")],
        tip=T("時間・料金・休み・ケーブルカーはホテル祖谷温泉の公式サイトで確かめました（2026年11月30日）。タトゥーの決まりは書かれていませんでした。",
              "Hours, fees, closing day and cable car from Hotel Iya Onsen’s website (checked 30 November 2026). It says nothing about tattoos.")),

    shoben=dict(
        name=T("祖谷渓の小便小僧（しょうべんこぞう）", "The Peeing Boy of Iya Gorge"), kind=T("断崖の上の像（無料）", "Statue on a cliff (free)"),
        blurb=T("谷に突き出た岩の上に、小さな男の子の像。昔はここで度胸試しをしたという話から作られました。",
                "A small boy’s statue on a rock jutting over the gorge, made after the story of locals testing their nerve here."),
        lat=33.92280, lng=133.81830,
        body=T("・祖谷街道を開いたときの工事で残った岩が、断崖から突き出ています。昔、地元の子どもや旅人がここで度胸試しをしたという話をもとに作られた像です（三好市観光協会）。無料。\n"
               "・ホテル祖谷温泉から歩いて5分（ホテルの案内）。車も通る道なので、端を歩きます。\n"
               "・像の向こうに、はるか下の祖谷川が見えます。",
               "• The rock was left sticking out of the cliff when the old Iya road was cut. The statue is based on the story that local children and travellers tested their courage on it (Miyoshi tourism association). Free.\n"
               "• Five minutes’ walk from Hotel Iya Onsen (hotel’s access page). Cars use the road, so keep to the edge.\n"
               "• Beyond the statue the Iya River lies far below."),
        gmaps=[gm("祖谷渓の小便小僧", "Peeing Boy of Iya Gorge", 33.92280, 133.81830, "祖谷渓の小便小僧")],
        links=[link("info", "祖谷渓・小便小僧・ひの字渓谷（三好市観光協会）", "Iya Gorge & Peeing Boy (Miyoshi tourism, Japanese)", U["mt_iyakei"]),
               link("official", "ホテル祖谷温泉 アクセス（小便小僧まで徒歩5分）", "Hotel Iya Onsen access (Japanese)", U["iyaonsen_access"])],
        rows=[row("fee", "無料", "Free")],
        tip=T("由来は三好市観光協会、歩く時間はホテル祖谷温泉の公式サイトで確かめました。", "Story from the Miyoshi tourism association; walking time from Hotel Iya Onsen’s website.")),

    boat=dict(
        name=T("大歩危峡（おおぼけきょう）の遊覧船", "Oboke Gorge sightseeing boat"), kind=T("遊覧船（往復約30分）", "River boat (about 30 min round trip)"),
        caution=T("最終の出航16:30。増水・強風で欠航", "Last sailing 16:30. Cancelled in high water or strong wind"),
        blurb=T("2億年から1億年前に海の底でできた白い岩の壁を、エメラルド色の吉野川からゆっくり見上げる30分。",
                "Thirty minutes on the emerald Yoshino River, looking up at pale rock walls formed on the seabed 100–200 million years ago."),
        lat=33.88570, lng=133.76020,
        body=T("・9:00〜17:00（最終の出航16:30）、人が集まりしだい出ます。年中無休（増水・強風などで欠航、水が少ないと短く回ることも）。大人1,800円・小人900円（2026年9月1日から）。予約はいらず、1人でも乗れます。\n"
               "・乗船券は「大歩危峡まんなか」の1階で買い、乗船名簿を書きます。乗るときは救命具を着けます。往復約4kmで、乗った場所に戻ります（公式）。\n"
               "・両岸の岩は結晶片岩という、海の底で圧力と熱を受けてできた岩。大歩危は国の天然記念物と名勝の両方に指定されています（公式）。\n"
               "・春は桜、秋は紅葉の時期です（三好市観光協会）。\n"
               "・同じ建物のレストランは9:00〜17:00（ラストオーダー16:00）で、祖谷そばや川魚の塩焼き（公式）。\n"
               "・バス停「大歩危峡」の前。大歩危駅から歩くと約25分。",
               "• 9:00–17:00 (last sailing 16:30), leaving as passengers gather. Open daily but cancelled in high water or strong wind; a shorter course may run when the river is low. ¥1,800 adults, ¥900 children (from 1 September 2026). No booking needed, and one person can ride.\n"
               "• Buy tickets on the ground floor of “Oboke-kyo Mannaka” and fill in the passenger list; life jackets are compulsory. It’s about 4 km there and back, returning to the same pier (official site).\n"
               "• The rock is crystalline schist, formed under heat and pressure deep under the sea; Oboke is both a Natural Monument and a Place of Scenic Beauty (official site).\n"
               "• Cherry blossom in spring, autumn colours in autumn (Miyoshi tourism association).\n"
               "• The restaurant in the same building is open 9:00–17:00 (last order 16:00), with Iya soba and salt-grilled river fish (official site).\n"
               "• Right by the “Oboke-kyo” bus stop; about 25 minutes’ walk from Oboke Station."),
        gmaps=[gm("大歩危峡まんなか（遊覧船乗り場）", "Oboke-kyo Mannaka (boat pier)", 33.88570, 133.76020, "大歩危峡まんなか 遊覧船")],
        links=[link("official", "大歩危峡観光遊覧船（公式）", "Oboke Gorge boat (official, Japanese)", U["boat"]),
               link("official", "レストラン大歩危峡まんなか", "Mannaka restaurant (Japanese)", U["mannaka_rest"]), BUS_NISHI],
        rows=[row("hours", "9:00〜17:00（最終の出航16:30）", "9:00–17:00 (last sailing 16:30)"),
              row("fee", "大人1,800円・小人900円", "Adults ¥1,800, children ¥900"),
              row("closed", "なし（増水・強風で欠航）", "None (cancelled in high water or wind)")],
        tip=T("時間・料金・乗り方は大歩危峡観光遊覧船の公式サイトと料金改定のお知らせ（2026年6月17日）で確かめました。",
              "Hours, fares and procedure from the boat company’s website and its fare notice (17 June 2026).")),

    michinoeki=dict(
        name=T("道の駅大歩危（妖怪屋敷と石の博物館）", "Michi-no-Eki Oboke: yokai house and stone museum"), kind=T("道の駅・博物館", "Roadside station and museum"),
        caution=T("12〜2月は火曜休み。最終入館16:30", "Closed Tuesdays Dec–Feb. Last entry 16:30"),
        blurb=T("妖怪の言い伝えが多く残る山城（やましろ）の妖怪たちと、大歩危の岩の博物館。売店と展望もあります。",
                "Yokai spirits from the legends of Yamashiro, plus a museum of the rocks that make the gorge. Shop and river view too."),
        lat=33.88106, lng=133.76000,
        body=T("・山城町は妖怪にまつわる祠や言い伝えが多く、2008年に世界妖怪協会から「怪遺産」に認定されました。妖怪屋敷では、出たと言われる場所ごとに妖怪を展示しています（道の駅の公式サイト）。\n"
               "・9:00〜17:00。妖怪屋敷と石の博物館は最終入館16:30、大人800円（2つでセット）。3〜11月は無休、12〜2月は火曜休館（祝日なら翌日）、年末年始は臨時で開きます。\n"
               "・遊覧船・妖怪屋敷・かずら橋がセットの「共通手形」（2日間有効）も売っていて、公式サイトの表示は大人2,550円。遊覧船の料金が2026年9月に上がっているので、今の値段は要確認です。\n"
               "・遊覧船の乗り場から国道沿いに歩いて7〜8分。大歩危駅へは歩いて20分（三好市観光協会）か、バス（16:28発→大歩危駅前16:31、110円）。トイレは24時間使えます。",
               "• Yamashiro has many shrines and tales linked to yokai, and in 2008 the World Yokai Association recognised it as a “Yokai Heritage” site. The museum shows the yokai by where they were said to appear (roadside station website).\n"
               "• 9:00–17:00. Yokai house and stone museum: last entry 16:30, ¥800 for both. Open daily March–November; closed Tuesdays December–February (the next day if a holiday); open specially over New Year.\n"
               "• It also sells a two-day combined pass (boat, yokai house, Kazurabashi), listed at ¥2,550 on its website. The boat fare rose in September 2026, so please check the current price.\n"
               "• 7–8 minutes’ walk along the main road from the boat pier. To Oboke Station: 20 minutes on foot (Miyoshi tourism) or the 16:28 bus (Oboke-eki-mae 16:31, ¥110). Toilets open 24 hours."),
        gmaps=[gm("道の駅大歩危", "Michi-no-Eki Oboke", 33.88106, 133.76000, "道の駅大歩危")],
        links=[link("official", "道の駅大歩危（公式）", "Michi-no-Eki Oboke (official, Japanese)", U["yamashiro"]),
               link("official", "妖怪屋敷と石の博物館（公式）", "Yokai house & stone museum (Japanese)", U["yamashiro_see"]), BUS_NISHI],
        notices=[N_MICHI_TUE],
        rows=[row("hours", "9:00〜17:00（妖怪屋敷は最終入館16:30）", "9:00–17:00 (museum last entry 16:30)"),
              row("fee", "妖怪屋敷と石の博物館 800円", "Yokai house & stone museum ¥800"),
              row("closed", "12〜2月の火曜（祝日なら翌日）", "Tuesdays Dec–Feb (next day if a holiday)")],
        tip=T("時間・料金・休みは道の駅大歩危の公式サイトで確かめました（2026年11月30日）。", "Hours, fees and closing days from the roadside station’s website (checked 30 November 2026).")),

    kaeri=dict(
        name=T("大歩危駅から帰る", "Back from Oboke Station"), kind=T("駅", "Station"),
        blurb=T("夕方の南風で拠点の町へ。", "An evening Nanpu back to your base."),
        lat=33.87640, lng=133.76750,
        body=T("", ""),
        gmaps=[gm("JR大歩危駅", "JR Oboke Station", 33.87640, 133.76750, "JR大歩危駅")],
        links=[JR],
        rows=[],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました（どちらも同じ）。", "Times from a route planner for 3 and 5 December 2026 (identical).")),
)

# 帰りはコースで中身が違う
KAERI_KOCHI = dict(
    name=T("大歩危駅から高知へ（夜は高知の街で）", "Back to Kochi (evening in town)"),
    blurb=T("南風で高知まで1時間。夜はひろめ市場で鰹のたたきを。", "An hour on the Nanpu back to Kochi, then seared bonito at Hirome Market."),
    body=T("・大歩危→高知（2,630円）：16:42→17:41、17:42→18:44、18:52→19:44、19:48→20:42、20:52→21:44。最終は21:58→22:47。平日も土日も同じです。\n"
           "・大歩危駅に切符売り場はありません。行きに高知駅で買っていなければ、列車の中で買います。\n"
           "・高知駅から路面電車で、はりまや橋・ひろめ市場のあたりへ。ひろめ市場は月〜土10:00〜23:00、日9:00〜23:00（店ごとに違う、公式）。高知の街の過ごし方は、このサイトの「高知の1日」のマップに。",
           "• Oboke → Kochi (¥2,630): 16:42→17:41, 17:42→18:44, 18:52→19:44, 19:48→20:42, 20:52→21:44; last train 21:58→22:47. Same every day.\n"
           "• Oboke has no ticket office: if you didn’t buy a return at Kochi, buy on the train.\n"
           "• From Kochi Station take the streetcar to Harimaya-bashi and Hirome Market (Mon–Sat 10:00–23:00, Sun 9:00–23:00; stalls vary — official site). See the “A day in Kochi” map on this site for the city."),
    gmaps=[gm("JR大歩危駅", "JR Oboke Station", 33.87640, 133.76750, "JR大歩危駅"),
           gm("ひろめ市場", "Hirome Market", 33.56045, 133.53569, "ひろめ市場")],
    links=[JR, link("info", "高知の1日（このサイトのマップ）", "A day in Kochi (map on this site)", U["kochi_map"]),
           link("official", "ひろめ市場（公式）", "Hirome Market (official, Japanese)", U["hirome"])],
    rows=[row("train", "大歩危16:42→高知17:41（最終21:58→22:47）", "Oboke 16:42 → Kochi 17:41 (last 21:58 → 22:47)"),
          row("fee", "大歩危→高知 2,630円（自由席）", "Oboke → Kochi ¥2,630 (unreserved)")],
)
KAERI_TAKAMATSU = dict(
    name=T("大歩危駅から高松へ", "Back to Takamatsu"),
    blurb=T("南風で宇多津まで行き、快速に乗り換えて高松へ。", "Nanpu to Utazu, then a rapid to Takamatsu."),
    body=T("・大歩危→高松（3,210円）：17:02の南風22号で宇多津18:05着、18:11の快速サンポート南風リレー号で高松18:37着。そのあとは18:05→19:35、19:30→21:04、20:23→21:55（いずれも宇多津で乗り換え）。最終は21:28の特急しまんと4号で、乗り換えなしの高松22:46着。平日も土日も同じです。\n"
           "・道の駅を早めに切り上げるなら、16:02の南風20号で高松17:33着。\n"
           "・大歩危駅に切符売り場はありません。行きに高松駅で買っていなければ、列車の中で買います。\n"
           "・高松の街の過ごし方は、このサイトの「高松の1日」のマップに。",
           "• Oboke → Takamatsu (¥3,210): Nanpu 22 at 17:02 to Utazu (18:05), then the 18:11 rapid to Takamatsu (18:37). Later: 18:05→19:35, 19:30→21:04, 20:23→21:55 (all changing at Utazu). Last: the direct Shimanto 4 at 21:28, arriving 22:46. Same every day.\n"
           "• Cutting the roadside station short? The 16:02 Nanpu 20 reaches Takamatsu at 17:33.\n"
           "• Oboke has no ticket office: if you didn’t buy a return at Takamatsu, buy on the train.\n"
           "• For the evening in town, see the “A day in Takamatsu” map on this site."),
    gmaps=[gm("JR大歩危駅", "JR Oboke Station", 33.87640, 133.76750, "JR大歩危駅"),
           gm("JR高松駅", "JR Takamatsu Station", 34.35050, 134.04660, "JR高松駅")],
    links=[JR, link("info", "高松の1日（このサイトのマップ）", "A day in Takamatsu (map on this site)", U["takamatsu_map"])],
    rows=[row("train", "大歩危17:02→（宇多津で乗り換え）→高松18:37（最終21:28→22:46）", "Oboke 17:02 → (change at Utazu) → Takamatsu 18:37 (last 21:28 → 22:46)"),
          row("fee", "大歩危→高松 3,210円（自由席）", "Oboke → Takamatsu ¥3,210 (unreserved)")],
)

# ---------------------------------------------------------------------------
# コース（谷の中の時間割はどちらも同じ）
# ---------------------------------------------------------------------------
VALLEY = dict(
    hinoji=dict(
        pre=T("大歩危駅前10:08のバスでかずら橋夢舞台10:29着。同じ乗り場から10:35の祖谷渓線に乗り換えて、ひの字渓谷10:44着。10:57の帰りのバスで夢舞台に戻ります（11:06着）。",
              "The 10:08 bus from the station reaches Kazurabashi Yumebutai at 10:29. Change to the 10:35 Iya Gorge bus at the same stop, arriving at Hinoji 10:44, and ride the 10:57 back to Yumebutai (11:06)."),
        time=(VIS, "10:44〜10:57", "10:44–10:57")),
    kazura=dict(
        pre=T("夢舞台から歩いて5分。橋と琵琶の滝を見たら、12:11のバスで「祖谷美人」へ（2分）。お昼のあとは13:13のバスで平家屋敷へ。温泉と小便小僧を選んだ日は、13:26の下りのバスで夢舞台へ戻って（13:29着）、13:35の祖谷渓線に乗ります。",
              "Five minutes’ walk from Yumebutai. After the bridge and falls, take the 12:11 bus two minutes to “Iya Bijin” for lunch, then the 13:13 bus to the Heike house. If you chose the hot spring and the Peeing Boy, ride the 13:26 bus back to Yumebutai (13:29) for the 13:35 Iya Gorge bus."),
        time=(VIS, "11:10〜12:05（お昼 12:15〜13:10）", "11:10–12:05 (lunch 12:15–13:10)")),
    heike=dict(
        pre=T("祖谷美人13:13のバスで平家屋敷前13:26着（530円）。見学のあと、14:26のバスで大歩危峡へ（14:38着、330円）。",
              "The 13:13 bus from Iya Bijin reaches Heike-yashiki-mae at 13:26 (¥530). Afterwards, the 14:26 bus takes you to Oboke-kyo (14:38, ¥330)."),
        time=(VIS, "13:26〜14:20", "13:26–14:20")),
    iyaonsen=dict(
        pre=T("選んだ日は、かずら橋夢舞台13:35の祖谷渓線でホテル祖谷温泉13:49着（570円。ひの字渓谷は13:44に窓から）。帰りの14:52のバスまで約1時間なので、露天風呂に入るなら着いてすぐに。急ぐ日は展望風呂だけ（700円）でも。",
              "If chosen: the 13:35 Iya Gorge bus from Kazurabashi Yumebutai reaches Hotel Iya Onsen at 13:49 (¥570; Hinoji passes at 13:44). You have about an hour before the 14:52 bus back, so head for the bath straight away, or use only the view bath (¥700) if short of time."),
        time=(VIS, "13:49〜14:30（選んだとき）", "13:49–14:30 (if chosen)")),
    shoben=dict(
        pre=T("選んだ日は、ホテル祖谷温泉から歩いて5分。見たら14:52のバスに乗ります（ひの字渓谷を14:57に窓から見て、かずら橋夢舞台15:06着）。夢舞台15:11のバスで大歩危峡へ（15:38着、730円）。",
              "If chosen: five minutes’ walk from Hotel Iya Onsen. Then catch the 14:52 bus (Hinoji from the window at 14:57, Yumebutai 15:06) and the 15:11 bus to Oboke-kyo (15:38, ¥730)."),
        time=(VIS, "14:30〜14:50（選んだとき）", "14:30–14:50 (if chosen)")),
    boat=dict(
        pre=T("バス停「大歩危峡」の前。14:45ごろの船に乗ります。温泉と小便小僧を選んだ日は15:38に着いて、15:45ごろの船（最終の出航16:30）。そのあと16:27のバスで大歩危駅前へ（16:31着、110円）。",
              "Right by the Oboke-kyo stop; take a boat at about 14:45. On a hot-spring day you arrive at 15:38 and take a boat at about 15:45 (last sailing 16:30), then the 16:27 bus to the station (16:31, ¥110)."),
        time=(VIS, "14:45〜15:15（温泉の日は15:45〜16:15）", "14:45–15:15 (hot-spring day 15:45–16:15)")),
    michinoeki=dict(
        pre=T("遊覧船の乗り場から国道沿いに歩いて7〜8分。16:28のバスで大歩危駅前へ（16:31着、110円）。歩いても20分です。",
              "A 7–8 minute walk along the main road from the boat. The 16:28 bus reaches the station at 16:31 (¥110); it’s also a 20-minute walk."),
        time=(VIS, "15:25〜16:20", "15:25–16:20")),
)

LATE = dict(
    file="oboke.json", course="late", start="kochi",
    order=["kochi", "eki", "hinoji", "kazura", "heike", "iyaonsen", "shoben", "boat", "michinoeki", "koboke", "kaeri"],
    default=["hinoji", "kazura", "heike", "boat", "michinoeki"],
    always=["kochi", "eki", "kaeri"],
    spots=dict(
        kochi=dict(
            pre=T("9時すぎに高知を出て、夕方の6時前に戻る日帰り。高知9:13の特急南風8号（岡山行き）で、乗り換えなしで大歩危10:02着。もっとゆっくりかずら橋を歩きたいなら、8:01発（8:49着）で8:58のバスに。",
                  "A day trip leaving Kochi just after 9 and back before 6 pm. The 9:13 Nanpu 8 (for Okayama) runs straight to Oboke, arriving 10:02. For more time at the vine bridge, take the 8:01 (arriving 8:49) and the 8:58 bus."),
            time=(DEP, "高知9:13（大歩危10:02着）", "Kochi 9:13 (Oboke 10:02)")),
        eki=dict(
            pre=T("大歩危10:02着、駅前10:08のバスへ（6分の乗り換え）。", "Arrive 10:02 and catch the 10:08 bus outside (6-minute change)."),
            time=(MOV, "大歩危駅前10:08 → かずら橋夢舞台10:29", "Oboke-eki-mae 10:08 → Kazurabashi Yumebutai 10:29")),
        koboke=dict(
            pre=T("選んだ日は、道の駅を15:30すぎに出て、道の駅大歩危15:37のバスで阿波池田へ（小歩危峡15:45、阿波池田バスターミナル16:15着、670円）。阿波池田駅16:24の南風15号に乗れば、高知着は大歩危から帰るのと同じ17:41（3,030円）。乗り換えは9分なので、バスが遅れたら次の17:24発（高知18:44着）。",
                  "If chosen: leave the roadside station by 15:35 and take the 15:37 bus to Awa-Ikeda (Koboke-kyo 15:45, Awa-Ikeda bus terminal 16:15, ¥670). The 16:24 Nanpu 15 from Awa-Ikeda gets you to Kochi at 17:41, the same as from Oboke (¥3,030). It’s a 9-minute change; if the bus is late, take the 17:24 (Kochi 18:44)."),
            time=(MOV, "道の駅大歩危15:37 → 小歩危峡15:45 → 阿波池田16:15（選んだとき）", "Roadside station 15:37 → Koboke 15:45 → Awa-Ikeda 16:15 (if chosen)")),
        kaeri=dict(
            pre=T("道の駅16:28のバスで大歩危駅前16:31着。16:42の南風15号（高知行き）で高知17:41着。", "The 16:28 bus reaches the station at 16:31; the 16:42 Nanpu 15 gets to Kochi at 17:41."),
            time=(DEP, "大歩危16:42（高知17:41着）", "Oboke 16:42 (Kochi 17:41)")),
        **VALLEY,
    ),
)

EARLY = dict(
    file="oboke-early.json", course="early", start="takamatsu",
    order=["takamatsu", "koboke", "eki", "hinoji", "kazura", "heike", "iyaonsen", "shoben", "boat", "michinoeki", "kaeri"],
    default=["hinoji", "kazura", "heike", "boat", "michinoeki"],
    always=["takamatsu", "koboke", "eki", "kaeri"],
    spots=dict(
        takamatsu=dict(
            pre=T("8時すぎに高松を出て、夕方の6時半すぎに戻る日帰り。高松8:25の特急しまんと3号（高知行き）で、乗り換えなしで大歩危9:42着。",
                  "A day trip leaving Takamatsu just after 8 and back around 6:30 pm. The 8:25 Shimanto 3 (for Kochi) runs straight to Oboke, arriving 9:42."),
            time=(DEP, "高松8:25（大歩危9:42着）", "Takamatsu 8:25 (Oboke 9:42)")),
        koboke=dict(
            pre=T("しまんと3号が阿波池田（9:24発）を出てしばらくすると、線路は吉野川の谷に入り、小歩危のあたりを通って大歩危に着きます。帰りも同じ線路を戻ります。",
                  "Soon after the Shimanto 3 leaves Awa-Ikeda (9:24) the line drops into the Yoshino gorge, passes Koboke and reaches Oboke. You come back the same way."),
            time=(MOV, "9:25〜9:40ごろ（列車の窓から）", "About 9:25–9:40 (from the train)")),
        eki=dict(
            pre=T("大歩危9:42着。10:08のバスまで26分あるので、駅のまわりで谷の景色を。", "Arrive 9:42; you have 26 minutes before the 10:08 bus to look at the valley around the station."),
            time=(MOV, "大歩危駅前10:08 → かずら橋夢舞台10:29", "Oboke-eki-mae 10:08 → Kazurabashi Yumebutai 10:29")),
        kaeri=dict(
            pre=T("道の駅16:28のバスで大歩危駅前16:31着。17:02の南風22号で宇多津へ、18:11の快速に乗り換えて高松18:37着。",
                  "The 16:28 bus reaches the station at 16:31; the 17:02 Nanpu 22 to Utazu connects with the 18:11 rapid to Takamatsu (18:37)."),
            time=(DEP, "大歩危17:02（高松18:37着）", "Oboke 17:02 (Takamatsu 18:37)")),
        **VALLEY,
    ),
)
EARLY["spots"]["michinoeki"] = dict(
    pre=T("遊覧船の乗り場から国道沿いに歩いて7〜8分。17:02の列車なので、16:28のバス（大歩危駅前16:31着）か、16:35ごろに出て歩いて20分。",
          "A 7–8 minute walk along the main road from the boat. For the 17:02 train, take the 16:28 bus (station 16:31) or leave around 16:35 and walk 20 minutes."),
    time=(VIS, "15:25〜16:25", "15:25–16:25"))


def spot(C, no, sid):
    b, o = dict(S[sid]), C["spots"][sid]
    if sid == "kaeri":
        b.update(KAERI_KOCHI if C is LATE else KAERI_TAKAMATSU)
    name = o.get("name", b["name"])
    kind = o.get("kind", b["kind"])
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for l in ("ja", "en"):
        parts = [name[l]] + ([pre[l]] if pre else []) + ([b["body"][l]] if b["body"][l] else [])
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


for C in (LATE, EARLY):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en, **kw: dict({"spot": N[sid], "rule": rule, "text": T(ja, en)}, **kw)
    picks = [N[k] for k in C["order"] if k not in C["always"]]
    auto = {str(N[k]): {"always": True} for k in C["always"]}
    default = ns(*C["default"])
    onsen = ns("iyaonsen", "shoben")
    if C is LATE:
        sections = [
            {"first": 1, "last": N["eki"], "area": T("高知 → 大歩危", "Kochi → Oboke"),
             "title": T("特急南風で吉野川の谷へ", "The Nanpu express up the Yoshino gorge")},
            {"first": N["hinoji"], "last": N["shoben"], "area": T("祖谷", "Iya Valley"),
             "title": T("祖谷渓と、かずら橋", "Iya Gorge and the vine bridge")},
            {"first": N["boat"], "last": N["michinoeki"], "area": T("大歩危", "Oboke"),
             "title": T("遊覧船と妖怪の道の駅", "The boat and the yokai roadside station")},
            {"first": N["koboke"], "last": N["kaeri"], "area": T("大歩危 → 高知", "Oboke → Kochi"),
             "title": T("夕方の南風で高知へ", "An evening Nanpu back to Kochi")},
        ]
    else:
        sections = [
            {"first": 1, "last": N["eki"], "area": T("高松 → 小歩危 → 大歩危", "Takamatsu → Koboke → Oboke"),
             "title": T("特急しまんとで谷の中へ", "The Shimanto express into the gorge")},
            {"first": N["hinoji"], "last": N["shoben"], "area": T("祖谷", "Iya Valley"),
             "title": T("祖谷渓と、かずら橋", "Iya Gorge and the vine bridge")},
            {"first": N["boat"], "last": N["michinoeki"], "area": T("大歩危", "Oboke"),
             "title": T("遊覧船と妖怪の道の駅", "The boat and the yokai roadside station")},
            {"first": N["kaeri"], "last": N["kaeri"], "area": T("大歩危 → 高松", "Oboke → Takamatsu"),
             "title": T("南風と快速で高松へ", "Nanpu and a rapid back to Takamatsu")},
        ]
    hints = [
        h("heike", {"any": onsen},
          "温泉と小便小僧を選んだ日は、平家屋敷とは時間が重なります（祖谷渓線は13:35発、帰りは14:52発の1本だけ）。どちらかを選んでください。",
          "The hot spring and the Peeing Boy overlap with the Heike house (the Iya Gorge bus goes at 13:35 and returns only at 14:52). Choose one or the other."),
        h("michinoeki", {"any": onsen},
          "温泉と小便小僧を選んだ日は、遊覧船が15:45ごろになるので、道の駅に寄る時間はほとんどありません。遊覧船のあとは16:27のバスで駅へ。",
          "On a hot-spring day the boat is at about 15:45, which leaves almost no time for the roadside station. After the boat, take the 16:27 bus to the station."),
        h("iyaonsen", {"any": ns("iyaonsen")},
          "ホテル祖谷温泉は水曜休み。タトゥーの決まりは公式に書かれていないので、入る前に確認を（0883-75-2311）。",
          "Hotel Iya Onsen is closed on Wednesdays, and its tattoo policy isn’t published: check before you go (0883-75-2311, Japanese)."),
        h("kazura", {"none": ns("hinoji")},
          "ひの字渓谷に寄らない日は、10:29に夢舞台に着いたらそのまま橋へ。お昼まで時間があるので、琵琶の滝の下の河原や、夢舞台のまわりもゆっくり。",
          "Skipping Hinoji? Walk straight to the bridge from Yumebutai at 10:29; there is time before lunch for the riverbed below Biwa Falls and the area around Yumebutai."),
        h("kazura", {"any": ns("kazura")},
          "2027年1月12日〜2月末ごろは架け替えで橋を渡れません。見学会（1月16日・23日・30日・2月6日の13:00〜14:30）はバスで間に合います。",
          "From 12 January to about the end of February 2027 the bridge is closed for rebuilding. The 13:00–14:30 viewing sessions (16, 23, 30 Jan and 6 Feb) fit the bus times.",
          **{"from": "2026-12-01", "to": "2027-03-10"}),
    ]
    if C is LATE:
        hints.append(h("koboke", {"any": ns("koboke")},
                       "小歩危を選んだ日は、道の駅を15:35ごろに出て15:37のバスに。妖怪屋敷は時間が足りないので、遊覧船のあとはまんなかのお土産店をのぞく程度に。",
                       "With Koboke, leave the roadside station by 15:35 for the 15:37 bus. There isn’t time for the yokai museum, so after the boat just browse the Mannaka shop."))
        note = "「高知から」。高知9:13 南風8号→大歩危10:02→バス10:08→かずら橋夢舞台10:29→祖谷渓線10:35→ひの字渓谷10:44〜10:57→夢舞台11:06→かずら橋→12:11 祖谷美人でお昼→13:13→平家屋敷13:26→14:26→大歩危峡14:38 遊覧船→道の駅大歩危→16:28→大歩危16:42 南風15号→高知17:41。"
    else:
        note = "「高松から」。高松8:25 しまんと3号（小歩危を通る）→大歩危9:42→あとは高知からのコースと同じ→大歩危17:02 南風22号→宇多津18:05／18:11 快速→高松18:37。"
    data = {
        "id": ID, "course": C["course"],
        "_note": "大歩危・小歩危と祖谷（oboke/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "祖谷の中の時刻は四国交通の時刻表（2026年10月1日改正）。写真は Wikimedia Commons（一覧は scripts/oboke_web_photos.json）、出発の駅だけオーナーの写真。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_oboke_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": N["eki"], "last": N["michinoeki"]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。出発の駅・大歩危駅とバス・帰りの駅（高松からのコースは小歩危の車窓も）は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
