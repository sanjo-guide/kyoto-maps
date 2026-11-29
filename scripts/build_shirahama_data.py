#!/usr/bin/env python3
"""白浜の1日（白浜温泉のホテルに泊まって回る）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_shirahama_data.py   （そのあと python3 scripts/sync_shirahama.py）
- data/routes/shirahama.json        … late ＝「海と温泉をめぐる」。白良浜の朝→バスで三段壁と洞窟→千畳敷（お昼は海鮮家千畳）→崎の湯
                                      →バスで臨海へ：京都大学白浜水族館→南方熊楠記念館→円月島の夕日→長生の湯とめん吉→バスでホテルへ
- data/routes/shirahama-early.json  … early＝「アドベンチャーワールドの日」。白良浜9:39のバス→アドベンチャーワールド10:00〜16:10
                                      →バスで臨海（円月島）16:36、夕日→長生の湯とめん吉
  （内部の名前は late／early。どちらも「選んで回る」で開く）
- 起点は白浜温泉のホテル（白良浜・白浜バスセンターのあたり）。南紀の地域の決まり（2026-11-30 オーナー：白浜は白浜を拠点のまま）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 明光バスの時刻は公式の時刻表PDF（2026年4月1日改正）と、乗換案内の2026年12月3日（木）・5日（土）の検索。平日と土日で同じ時刻。
  101・102系統（臨海・空港・アドベンチャーワールド経由）の一部はアドベンチャーワールドの休園日に運休
- 写真：オーナーの写真は images/shirahama/<スポットのid>-<番号>.jpg。白良浜・三段壁・千畳敷・円月島は南紀のページ（nanki/img、2024-09-26）からの写し、
  崎の湯（建物と湯崎の源泉）と長生の湯は写真アプリから（2024-09-26）。京都大学白浜水族館・南方熊楠記念館・アドベンチャーワールド・崎の湯の1枚目は
  Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/shirahama_web_photos.json）
- オーナーの体験の話は書かない（2026-11-30 オーナーの決まり）。おすすめとして中立に書く
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/shirahama"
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


WEB = json.load(open(f"{R}/scripts/shirahama_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    shirarahama=own("shirarahama", 4),
    sandanbeki=own("sandanbeki", 8),
    senjojiki=own("senjojiki", 8),
    sakinoyu=W("sakinoyu") + own("sakinoyu", 3),
    aquarium=W("aquarium"),
    minakata=W("minakata"),
    engetsu=own("engetsu", 5),
    chosei=own("chosei", 7),
    aw=W("aw"),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
MK = "https://meikobus.jp"
NK = "https://www.nankishirahama.jp"
TOWN = "https://www.town.shirahama.wakayama.jp"
U = dict(
    tt_sandanbeki=f"{MK}/common/pdf/scheduled/shirahama/timetable16.pdf",
    tt_aw=f"{MK}/common/pdf/scheduled/shirahama/timetable15.pdf",
    fare=f"{MK}/common/pdf/scheduled/shirahama/fares16.pdf",
    meiko=f"{MK}/scheduled/shirahama/", free=f"{MK}/scheduled/shirahama/free/", howto=f"{MK}/scheduled/howto/",
    meiko_en=f"{MK}/en/",
    sakinoyu=f"{TOWN}/kanko/onsen/1454046714439.html", shiraraya=f"{TOWN}/kanko/onsen/1454045443064.html",
    muro=f"{TOWN}/kanko/onsen/1454046683492.html", ashiyu=f"{TOWN}/kanko/onsen/1454287587030.html",
    nk_sakinoyu=f"{NK}/spot/546/", nk_shiraraya=f"{NK}/spot/547/", nk_chosei=f"{NK}/spot/552/",
    nk_senjo=f"{NK}/spot/623/", nk_toretore=f"{NK}/spot/637/", nk_gake=f"{NK}/spot/19845/", nk_onsen=f"{NK}/onsen/",
    jnto_tattoo="https://www.japan.travel/en/au/story/7-tattoo-friendly-onsen-japan",
    cave="https://sandanbeki.com/cave/", cave_close="https://sandanbeki.com/news/detail.php?id=92",
    nightwalk="https://sandanbeki.com/nightwalk/", gake="https://sandanbeki.com/gake_cafe/",
    senjou="https://www.senjou-mar.jp/",
    aw_hours="https://www.aws-s.com/guide/opening_hours/", aw_fee="https://www.aws-s.com/guide/charge/",
    aw_faq="https://www.aws-s.com/guide/faq/", aw_access="https://www.aws-s.com/guide/access/", aw_en="https://www.aws-s.com/en/guide/opening_hours/",
    panda="https://www.nippon.com/ja/japan-data/h02394/",
    aqua="https://www.seto.kyoto-u.ac.jp/shirahama_aqua/%e6%96%bd%e8%a8%ad%e6%83%85%e5%a0%b1/%e9%96%8b%e9%a4%a8%e6%99%82%e9%96%93%e3%83%bb%e5%85%a5%e9%a4%a8%e6%96%99/",
    aqua_en="https://www.seto.kyoto-u.ac.jp/shirahama_aqua/english/hours-tickets/",
    minakata="https://www.minakatakumagusu-kinenkan.jp/how_to_use/open",
    chosei="https://choseinoyu.info/", menkichi="https://choseinoyu.info/ramen-menkichi/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s3112.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s3106.html",
    nanki="../nanki/", kushimoto="../kushimoto/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("明光バス 時刻表 白浜駅前→とれとれ市場→白浜バスセンター→三段壁（2026年4月1日改正、往復）", U["tt_sandanbeki"],
     "三段壁行き：白良浜9:52（30系統）・10:11（12系統）・10:37…、千畳口はその6分後、三段壁は7分後。三段壁発（白浜駅方面）：102系統（臨海経由）13:24・13:53・14:29・15:18・16:23・17:28、"
     "14:29発は湯崎14:33→白良浜14:36→白浜バスセンター14:38→臨海（円月島）14:42。11系統 三段壁9:15→白良浜9:22→白浜バスセンター9:24→白浜駅9:37。三段壁の最終は19:00発"),
    ("明光バス 時刻表 白浜駅→アドベンチャーワールド→白浜空港→白浜温泉（2026年4月1日改正、往復）", U["tt_aw"],
     "101系統（赤字＝アドベンチャーワールド休園日は運休）：白浜桟橋9:25→白良浜→三段壁→空港→アドベンチャーワールド着9:59ごろ。102系統：アドベンチャーワールド16:10発→三段壁16:23→白良浜16:30→白浜バスセンター16:32→臨海（円月島）16:36、"
     "17:15発→三段壁17:28→白良浜17:35→臨海17:41→古賀浦→白浜駅17:57"),
    ("明光バス 運賃表（令和3年4月8日改定）", U["fare"], "白浜駅→白良浜340円、白浜駅→三段壁480円、白良浜→三段壁240円、白良浜→千畳口210円、アドベンチャーワールド→白浜駅300円"),
    ("明光バス とくとくフリー乗車券", U["free"], "1日券1,100円・2日券1,600円（こども半額）。白浜駅前案内所（10:00〜17:00）、ローソン白浜町白浜店（白浜バスセンター前）などで販売。三段壁洞窟100円引き、京都大学白浜水族館50円引き"),
    ("明光バス 路線バス乗り方案内", U["howto"], "後払い。現金か交通系ICカード（ICOCA・PiTaPa・Suicaなど。高速バス・快速熊野古道号を除く）。両替は硬貨か千円札だけ"),
    ("乗換案内 白良浜→三段壁 平日・土曜", q("白良浜(明光バス)", "三段壁(明光バス)", D1, "09:45"), "白良浜9:52→三段壁9:59、10:11→10:18、10:37→10:44（240円）。12/5（土）も同じ"),
    ("乗換案内 千畳口→湯崎方面 平日・土曜", q("千畳口(明光バス)", "湯崎(明光バス)", D1, "12:50"), "千畳口13:02（11系統）・13:25（102系統）・13:35（150円）。12/5も同じ"),
    ("乗換案内 白良浜→アドベンチャーワールド 平日", q("白良浜(明光バス)", "アドベンチャーワールド", D1, "09:25"), "白良浜9:39（101白浜町内循環線※開園日）→アドベンチャーワールド、乗車22分、480円"),
    ("乗換案内 白浜バスセンター→古賀浦 平日・土曜", q("白浜バスセンター", "古賀浦(明光バス)", D1, "17:10"), "17:24→17:29（150円）、17:37（臨海経由）→17:49、18:19→18:24。12/5も同じ"),
    ("乗換案内 古賀浦→白浜バスセンター 平日", q("古賀浦(明光バス)", "白良浜(明光バス)", D1, "19:15"), "古賀浦19:43→白浜バスセンター19:48、20:18→20:23、21:21→21:26（最終）"),
    ("崎の湯（白浜町、2026年7月16日更新）", U["sakinoyu"], "10/1〜3/31 8:00〜17:00、4〜6月と9月 8:00〜18:00、7・8月 7:00〜19:00。入場は終わりの30分前まで。無休（メンテナンスなどの臨時休業あり）。3歳以上500円、タオル200円。「湯崎」バス停から歩いて約5分。入れ墨の記載なし"),
    ("崎の湯（南紀白浜観光協会、2024年12月20日更新）", U["nk_sakinoyu"], "洗髪や体を洗うことはできない。タオル販売あり。入れ墨の記載なし"),
    ("7 tattoo-friendly onsen in Japan（日本政府観光局 JNTO、日付なし）", U["jnto_tattoo"], "Saki-no-Yu in Shirahama をタトゥーのある人も入れる温泉の1つとして紹介"),
    ("白良湯（白浜町、2025年3月1日更新）", U["shiraraya"], "9:00〜11:00（最終入場10:30）と14:00〜21:30（最終入場21:00）はだれでも入れる（7:00〜9:00は町民のみ）。木曜休み。大人420円。「白良浜」バス停すぐ。入れ墨の記載なし"),
    ("足湯のご案内（白浜町、2016年2月1日更新）", U["ashiyu"], "御船足湯：無料、8:00〜22:00（7・8月は7:00〜22:00）、無休。円月島を見ながら入れる"),
    ("三段壁洞窟 営業時間・料金", U["cave"], "8:00〜17:00（最終入場16:50）、年中無休（12月中旬に点検で休館することあり）。大人（中学生以上）1,500円、小学生750円。エレベーターで地下36mの洞窟へ"),
    ("三段壁洞窟 休館日のお知らせ（2026年10月15日）", U["cave_close"], "2026年12月8日（火）〜11日（金）は館内総点検で休館。12日8時から営業"),
    ("星降る洞窟ナイトウォーク2026", U["nightwalk"], "12/26〜31、2027年1/1〜3・9・10、2/20・27。17:00〜19:00（最終入場18:50）、大人1,500円。帰りのバス（三段壁発）の最終は19:00"),
    ("崖cafe", U["gake"], "年中無休 9:00〜17:00（ラストオーダー16:50）。テイクアウトのカフェ"),
    ("海鮮家千畳（清新通産）", U["senjou"], "茜・千畳茶屋の2階。10:00〜17:00（L.O.16:30）、月曜休み"),
    ("茜・千畳茶屋（南紀白浜観光協会）", U["nk_senjo"], "2階が海鮮家千畳（10:30〜16:30）。月曜休み（祝日なら翌日）。「千畳口」バス停から歩いて約5分"),
    ("アドベンチャーワールド 営業時間", U["aw_hours"], "2026年12月：10:00〜17:00。休園日は12/1・2・8・9・16。17日からは毎日営業"),
    ("アドベンチャーワールド 料金", U["aw_fee"], "1日入園券 大人（18歳以上）5,300円、シニア（65歳以上）4,800円、中人（12〜17歳）4,300円、小人（4〜11歳）3,300円"),
    ("アドベンチャーワールド よくある質問", U["aw_faq"], "入園は営業終了の1時間前まで。当日に限り再入園できる"),
    ("アドベンチャーワールド アクセス", U["aw_access"], "JR白浜駅から路線バスで約10分"),
    ("ジャイアントパンダの返還（nippon.com、2025年4月24日）", U["panda"], "アドベンチャーワールドは飼育しているジャイアントパンダ全4頭を6月末ごろに中国に返還すると発表"),
    ("京都大学白浜水族館 開館時間・入館料", U["aqua"], "9:00〜17:00（入館16:30まで）、年中無休。大人（高校生以上）600円、小・中学生200円。現金のみ"),
    ("南方熊楠記念館 開館日・料金", U["minakata"], "9:00〜17:00（入館16:30まで）、毎週木曜と12/31・1/1休み（春休み・夏休み・GWは無休）。大人（高校生以上）700円、小・中学生300円。駐車場から急な坂"),
    ("長生の湯（公式）", U["chosei"], "10:00〜22:00（最終受付）、水曜休み（祝日なら翌日）。大人900円、小人500円（2026年に改定）。内風呂・露天風呂・備長炭風呂、入口の左に無料の足湯。白浜駅から三段壁行きのバスで「古賀浦」下車、歩いて1分。入れ墨の記載なし"),
    ("長生の湯（南紀白浜観光協会、2026年8月14日更新）", U["nk_chosei"], "10時〜22時、水曜休み（祝日なら翌日）、大人900円、足湯は無料"),
    ("ラーメン めん吉（長生の湯の公式サイト）", U["menkichi"], "昼11:30〜14:00（L.O.13:45）は土・日・月・火のみ。夜17:00〜21:00（L.O.20:45）、土日祝は23:00（L.O.22:45）まで。水曜（祝日なら翌日）と第2木曜休み。醤油ラーメン900円から"),
    ("海鮮寿司とれとれ市場（南紀白浜観光協会、2026年8月5日更新）", U["nk_toretore"], "11時〜21時15分（L.O.）、最終入場21時、不定休。「とれとれ市場前」バス停すぐ"),
    ("日の入り（和歌山市）12月", U["sun_dec"], "12/1 16:50、12/15 16:51、12/30 16:59"),
    ("日の入り（和歌山市）6月", U["sun_jun"], "6/1 19:06、6/15 19:13、6/30 19:15"),
]]

BUS = link("timetable", "明光バス 白浜の路線バス（時刻表・運賃表）", "Meiko Bus: Shirahama local buses (timetables, Japanese)", U["meiko"], U["meiko_en"])
FREE = link("official", "明光バス とくとくフリー乗車券", "Meiko Bus 1-day / 2-day pass (Japanese)", U["free"])

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_CAVE_CLOSED = notice(
    "12月8〜11日は三段壁洞窟が休館", "Sandanbeki Cave closed 8–11 December",
    "公式サイトの案内では、2026年12月8日（火）〜11日（金）は点検のため洞窟が休館です（12日8時から営業）。崖の上の展望台と千畳敷は、いつもどおり見られます。",
    "According to its website, the cave is closed for inspection from Tuesday 8 to Friday 11 December 2026 (open again from 8:00 on the 12th). The clifftop lookout and Senjojiki are not affected.",
    U["cave_close"], start="2026-11-30", to="2026-12-11")
N_NIGHTWALK = notice(
    "冬の夜の洞窟（ナイトウォーク）", "Sandanbeki Cave by night",
    "12月26〜31日、1月1〜3・9・10日、2月20・27日は、17:00〜19:00（最終入場18:50）に洞窟の中をプラネタリウムの星で照らす「星降る洞窟ナイトウォーク」があります（大人1,500円）。三段壁から帰る最終バスは19:00発です。",
    "On 26–31 December, 1–3, 9 and 10 January and 20 and 27 February, the cave is lit with projected stars from 17:00 to 19:00 (last entry 18:50; ¥1,500). The last bus back from Sandanbeki leaves at 19:00.",
    U["nightwalk"], start="2026-12-15", to="2027-02-27")
N_AW_DEC = notice(
    "12月の休園日", "Closing days in December",
    "公式サイトのカレンダーでは、2026年12月は1・2・8・9・16日が休園日です（17日からは毎日営業、10:00〜17:00）。休園日は白良浜からの直通のバス（101系統）も走りません。",
    "The official calendar shows the park closed on 1, 2, 8, 9 and 16 December 2026 (open every day from the 17th, 10:00–17:00). On closing days the direct bus from Shirarahama (route 101) does not run either.",
    U["aw_hours"], start="2026-11-30", to="2026-12-16")
N_AW_CAL = notice(
    "休園日は月によって違います", "Closing days change by month",
    "行く日が決まったら、公式サイトの営業カレンダーを見てください。休園日は、白良浜からアドベンチャーワールドへ行く101系統のバスも運休します。",
    "Once you know your date, check the park’s opening calendar. On closing days, the route 101 bus from Shirarahama to the park does not run either.",
    U["aw_hours"], start="2026-12-17")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    shirarahama=dict(
        name=T("白良浜（しららはま）と白浜温泉のホテル（出発）", "Shirarahama beach and the Shirahama Onsen hotels (start)"),
        kind=T("砂浜・バス停（白良浜・白浜バスセンター）", "Beach and bus stops (Shirarahama / Shirahama Bus Center)"),
        blurb=T("白浜温泉の真ん中にある、真っ白な砂浜。ホテルを出たら、まず朝の浜を歩きます。",
                "The white-sand beach at the heart of Shirahama Onsen. Start the day with a walk along it."),
        lat=33.68162, lng=135.34469,
        body=T("夏は海水浴でにぎわいますが、ほかの季節の朝は波の音が聞こえるくらい静かです。浜の北の端からは、白い砂の先に円月島（えんげつとう）の方向の海が見えます。\n\n"
               "・このマップは、白良浜と白浜バスセンターのまわりのホテルに泊まる前提です。白浜駅に着いた日は、駅前から明光（めいこう）バスで白良浜まで約15分、340円。\n"
               "・明光バスは後払いで、現金か交通系ICカード（ICOCA・Suicaなど）。1日乗り放題の「とくとくフリー乗車券」は1,100円で、バスセンター前のローソンや車内でも買えます（三段壁洞窟が100円引き、京都大学白浜水族館が50円引き）。このマップの1日なら、ふつうの運賃でも大きくは変わりません。\n"
               "・浜の前の町営の銭湯「白良湯（しららゆ）」は、9:00〜11:00と14:00〜21:30（最終入場21:00）、木曜休み、大人420円。2階の湯船から白良浜が見えます。",
               "In summer it fills with swimmers, but on mornings in other seasons it is quiet enough to hear the waves. From the north end you look out past the white sand towards Engetsu Island.\n\n"
               "• This map assumes a hotel around Shirarahama and the Shirahama Bus Center. On the day you arrive, Meiko buses from Shirahama Station reach Shirarahama in about 15 minutes (¥340).\n"
               "• Meiko buses: pay when you get off, in cash or with an IC card (ICOCA, Suica and others). The 1-day pass is ¥1,100, sold at the Lawson opposite the bus center and on the bus (¥100 off Sandanbeki Cave, ¥50 off the Kyoto University aquarium). For this map’s day, ordinary fares come to about the same.\n"
               "• Shiraraya, the town bathhouse facing the beach, is open 9:00–11:00 and 14:00–21:30 (last entry 21:00), closed Thursdays, ¥420. The beach is visible from the upstairs bath."),
        gmaps=[gm("白良浜", "Shirarahama beach", 33.68162, 135.34469, "白良浜"),
               gm("白浜バスセンター（バス停）", "Shirahama Bus Center (bus stop)", 33.684647, 135.344601, "白浜バスセンター"),
               gm("白良湯", "Shiraraya bathhouse", 33.683103, 135.344501, "白良湯 白浜")],
        links=[BUS, FREE, link("official", "白良湯（白浜町）", "Shiraraya bathhouse (Shirahama town, Japanese)", U["shiraraya"])],
        rows=[row("bus", "白浜駅→白良浜 340円（ICカード可）", "Shirahama Station → Shirarahama ¥340 (IC cards OK)"),
              row("fee", "バス1日乗り放題 1,100円", "Bus 1-day pass ¥1,100"),
              row("hours", "白良湯 9:00〜11:00・14:00〜21:30（木曜休み）", "Shiraraya bath 9:00–11:00 and 14:00–21:30 (closed Thu)")],
        tip=T("バスの時刻・運賃は明光バスの公式の時刻表・運賃表と乗換案内（2026年12月3日・5日）、白良湯は白浜町の公式サイトで確かめました。",
              "Bus times and fares from Meiko Bus’s official timetables and a route planner (3 and 5 December 2026); Shiraraya from the Shirahama town website.")),

    sandanbeki=dict(
        name=T("三段壁（さんだんべき）と三段壁洞窟", "Sandanbeki cliffs and cave"),
        kind=T("断崖と海の洞窟（エレベーターで下へ）", "Sea cliffs and a sea cave (lift down)"),
        caution=T("洞窟は8:00〜17:00（最終入場16:50）", "Cave 8:00–17:00 (last entry 16:50)"),
        blurb=T("高さ約50mの崖が海から切り立ち、2kmほど続きます。エレベーターで崖の下の洞窟へ下りると、すぐ目の前で波が岩にぶつかります。",
                "Cliffs about 50 m high rise straight out of the sea for some 2 km. A lift takes you down into the sea cave, where waves smash against the rock right in front of you."),
        lat=33.66544, lng=135.33522,
        body=T("展望台は無料で、いつでも見られます。洞窟は崖の上の建物から入り、エレベーターで地下36mへ。中は1周約200mの歩道で、波しぶきが上がる場所や、熊野水軍の船隠しといわれる洞窟、青銅の弁財天があります。\n\n"
               "・洞窟は8:00〜17:00（最終入場16:50）、大人（中学生以上）1,500円、小学生750円。年中無休ですが、12月中旬に点検で休むことがあります。\n"
               "・展望台の横の「崖cafe」はテイクアウトのカフェ（9:00〜17:00、ラストオーダー16:50、年中無休）。\n"
               "・波が高い日は、洞窟の中で水しぶきがかかることがあります。崖の上の柵の外へは出ないでください。",
               "The lookout is free and always open. The cave entrance is in the building on the clifftop; a lift drops 36 m. Inside, a 200 m loop of walkway passes spots where the spray flies up, a cave said to have hidden the boats of the Kumano navy, and a bronze statue of the goddess Benzaiten.\n\n"
               "• Cave: 8:00–17:00 (last entry 16:50), ¥1,500 (junior high and up), ¥750 (primary). Open every day, but may close for inspection in mid-December.\n"
               "• Gake Cafe next to the lookout does takeaway drinks and sweets (9:00–17:00, last order 16:50, open every day).\n"
               "• On rough days you may get splashed in the cave. Don’t go beyond the fences on the clifftop."),
        gmaps=[gm("三段壁（展望台・洞窟の入口）", "Sandanbeki (lookout and cave entrance)", 33.66544, 135.33522, "三段壁洞窟"),
               gm("三段壁（バス停）", "Sandanbeki bus stop", 33.666689, 135.336541, "三段壁 バス停 明光バス")],
        links=[link("official", "三段壁洞窟（営業時間・料金）", "Sandanbeki Cave (hours and fees, Japanese)", U["cave"]),
               link("official", "崖cafe", "Gake Cafe (Japanese)", U["gake"]), BUS],
        rows=[row("hours", "洞窟 8:00〜17:00（最終入場16:50）", "Cave 8:00–17:00 (last entry 16:50)"),
              row("fee", "大人1,500円、小学生750円", "¥1,500 (junior high and up), ¥750 (primary)"),
              row("closed", "年中無休（12月中旬に点検の休館あり）", "Open every day (inspection closure in mid-December)"),
              row("bus", "白良浜→三段壁 240円、約7分", "Shirarahama → Sandanbeki ¥240, about 7 min")],
        tip=T("時間・料金・休館日は三段壁洞窟の公式サイト（2026年11月30日）で確かめました。",
              "Hours, fees and closures from the Sandanbeki Cave website (30 November 2026)."),
        notices=[N_CAVE_CLOSED, N_NIGHTWALK]),

    senjojiki=dict(
        name=T("千畳敷（せんじょうじき）と海鮮家千畳でお昼", "Senjojiki rock terraces, with lunch at Kaisenya Senjo"),
        kind=T("海に向かう岩畳（無料）・海鮮料理の店", "Sandstone terraces by the sea (free) and a seafood restaurant"),
        caution=T("海鮮家千畳は月曜休み", "Kaisenya Senjo closed Mondays"),
        blurb=T("海に向かってゆるやかに傾いた、白っぽい砂岩の岩畳。三段壁から海沿いに歩いて10分ほどです。",
                "Broad shelves of pale sandstone sloping gently into the sea, ten minutes’ walk along the coast from Sandanbeki."),
        lat=33.67082, lng=135.33047,
        body=T("畳を千枚敷けるほど広い、というのが名前の由来。波に削られた岩のしま模様や、潮だまりに映る空を見ながら、岩の上を歩けます。午後は海が光ってまぶしいので、晴れた日は午前中のほうが岩の色がよく見えます。\n\n"
               "・お昼は、千畳敷の前の「茜・千畳茶屋」の2階、漁師が営む「海鮮家千畳」で。公式サイトの案内では10:00〜17:00（ラストオーダー16:30）、月曜休み。1階は白浜の米のお団子の店です。\n"
               "・月曜は、三段壁の崖cafe（ドリンクとスイーツ）で軽く済ませて、晩ごはんを早めにするのも手です。\n"
               "・岩の端は波が高く、ぬれた岩はすべります。海の近くまで下りないでください。",
               "The name means “a thousand tatami mats”, for its size. You can walk out over the rock, looking at the wave-cut stripes and the sky in the rock pools. In the afternoon the sea glares, so on sunny days the colours of the rock look best before noon.\n\n"
               "• For lunch, go upstairs at Akane Senjo-Chaya, facing the rocks: Kaisenya Senjo is run by a fisherman. Its website lists 10:00–17:00 (last order 16:30), closed Mondays. Downstairs sells dango made from Shirahama rice.\n"
               "• On Mondays, have something light at Gake Cafe at Sandanbeki and an early dinner instead.\n"
               "• Waves run high at the edge and wet rock is slippery. Don’t go down close to the water."),
        gmaps=[gm("千畳敷", "Senjojiki", 33.67082, 135.33047, "千畳敷 白浜"),
               gm("茜・千畳茶屋（2階 海鮮家千畳）", "Akane Senjo-Chaya (Kaisenya Senjo upstairs)", 33.671387, 135.330954, "茜・千畳茶屋")],
        links=[link("official", "海鮮家千畳（清新通産）", "Kaisenya Senjo (Japanese)", U["senjou"]),
               link("info", "茜・千畳茶屋（南紀白浜観光協会）", "Akane Senjo-Chaya (Shirahama Tourism Association, Japanese)", U["nk_senjo"])],
        rows=[row("hours", "千畳敷はいつでも自由に。海鮮家千畳 10:00〜17:00（L.O.16:30）", "Senjojiki: open any time. Kaisenya Senjo 10:00–17:00 (last order 16:30)"),
              row("closed", "海鮮家千畳 月曜", "Kaisenya Senjo: Mondays")],
        tip=T("店の時間は海鮮家千畳の運営会社の公式サイトと南紀白浜観光協会の案内で確かめました（観光協会の案内では2階は10:30〜16:30）。",
              "Restaurant hours from the operator’s website and the Shirahama Tourism Association (which lists the upstairs restaurant as 10:30–16:30).")),

    sakinoyu=dict(
        name=T("崎の湯（さきのゆ）", "Saki-no-yu open-air bath"),
        kind=T("海辺の露天風呂（町営）", "Seaside open-air bath (town-run)"),
        caution=T("石けん・シャンプー不可。受付は閉まる30分前まで", "No soap or shampoo. Last entry 30 min before closing"),
        blurb=T("白浜温泉の南のはし、海に突き出た岩場の露天風呂。湯船のすぐ先が太平洋です。",
                "An open-air bath on the rocks at the southern tip of Shirahama Onsen, with the Pacific right beyond the edge."),
        lat=33.676955, lng=135.337022,
        body=T("日本書紀や万葉集に出てくる「牟婁（むろ）の湯」がここだといわれる、白浜でいちばん古い湯つぼです。波の音を聞きながら、硫黄と潮の香りの中で入ります。\n\n"
               "・10〜3月は8:00〜17:00、4〜6月と9月は18:00まで、7・8月は7:00〜19:00。受付は閉まる30分前まで。無休（メンテナンスなどで臨時休業あり）。3歳以上500円、タオル200円。\n"
               "・お湯がそのまま海へ流れるので、体や髪は洗えません。洗いたい人は、夜に長生の湯か白良湯で。\n"
               "・タトゥー：白浜町と観光協会の案内には、入れ墨の決まりは書かれていません。日本政府観光局（JNTO）の英語の記事では、タトゥーがあっても入れる温泉の1つとして紹介されています。念のため受付で確かめてください。\n"
               "・バス停「湯崎」から歩いて約5分。千畳敷からは海沿いに歩いて20分ほどです。まわりには湯けむりの上がる源泉の櫓があります。",
               "This is said to be the Muro hot spring mentioned in Japan’s oldest chronicles: Shirahama’s oldest bath. You soak to the sound of the waves, in the smell of sulphur and salt.\n\n"
               "• Oct–Mar 8:00–17:00; Apr–Jun and Sep until 18:00; Jul–Aug 7:00–19:00. Last entry 30 minutes before closing. Open every day (occasional closures for maintenance). ¥500 (age 3 and up), towel ¥200.\n"
               "• The water runs straight into the sea, so you cannot wash. If you want to wash, go to Chosei-no-yu or Shiraraya in the evening.\n"
               "• Tattoos: the town and tourism association pages say nothing about tattoos. An English article by the Japan National Tourism Organization (JNTO) lists Saki-no-yu as a tattoo-friendly onsen. Ask at the entrance to be sure.\n"
               "• About 5 minutes’ walk from the Yuzaki bus stop, or about 20 minutes along the coast from Senjojiki. Around it are the steaming towers of the hot-spring wells."),
        gmaps=[gm("崎の湯", "Saki-no-yu", 33.676955, 135.337022, "崎の湯 白浜")],
        links=[link("official", "崎の湯（白浜町）", "Saki-no-yu (Shirahama town, Japanese)", U["sakinoyu"]),
               link("info", "7 tattoo-friendly onsen in Japan（JNTO）", "7 tattoo-friendly onsen in Japan (JNTO)", U["jnto_tattoo"])],
        rows=[row("hours", "10〜3月 8:00〜17:00、4〜6・9月 8:00〜18:00、7・8月 7:00〜19:00", "Oct–Mar 8:00–17:00; Apr–Jun, Sep 8:00–18:00; Jul–Aug 7:00–19:00"),
              row("fee", "500円（3歳以上）、タオル200円", "¥500 (age 3+), towel ¥200"),
              row("tattoo", "町の案内に記載なし。JNTOの記事ではタトゥー可の温泉として紹介（要確認）", "Not mentioned by the town; listed as tattoo-friendly by JNTO (please check)")],
        tip=T("時間・料金は白浜町の公式サイト（2026年7月16日更新）で確かめました。", "Hours and fees from the Shirahama town website (updated 16 July 2026).")),

    aquarium=dict(
        name=T("京都大学白浜水族館", "Kyoto University Shirahama Aquarium"),
        kind=T("大学の研究所の水族館", "A university research aquarium"),
        caution=T("入館料は現金のみ。入館16:30まで", "Cash only. Last entry 16:30"),
        blurb=T("京都大学の臨海実験所の水族館。白浜の海にいる魚や、カニ・ウニ・ナマコなど、生きものの種類の多さで知られています。",
                "The aquarium of Kyoto University’s marine biological station, known for the sheer variety of creatures from the local sea: fish, crabs, urchins, sea cucumbers and more."),
        lat=33.69278, lng=135.33752,
        body=T("大きなショーはありませんが、そのぶん水槽の生きものをじっくり見られます。館内は撮影自由で、段差がありません。\n\n"
               "・9:00〜17:00（入館16:30まで）、年中無休。大人（高校生以上）600円、小・中学生200円。**現金のみ**。\n"
               "・バス停「臨海（円月島）」のすぐそば。南方熊楠記念館（番所山の上）へは歩いて10分ほどで、円月島も近くです。",
               "There are no big shows, so you can take your time at the tanks. Photography is allowed throughout, and there are no steps inside.\n\n"
               "• 9:00–17:00 (last entry 16:30), open every day. ¥600 (high school and up), ¥200 (primary and junior high). Cash only.\n"
               "• Right by the Rinkai (Engetsu Island) bus stop. The Minakata Kumagusu Museum on Bansho hill is about 10 minutes’ walk, and Engetsu Island is close by."),
        gmaps=[gm("京都大学白浜水族館", "Kyoto University Shirahama Aquarium", 33.69278, 135.33752, "京都大学白浜水族館"),
               gm("臨海（円月島）バス停", "Rinkai (Engetsu Island) bus stop", 33.692404, 135.340111, "臨海 円月島 バス停")],
        links=[link("official", "京都大学白浜水族館（開館時間・入館料）", "Kyoto University Shirahama Aquarium (hours and tickets)", U["aqua"], U["aqua_en"]), BUS],
        rows=[row("hours", "9:00〜17:00（入館16:30まで）", "9:00–17:00 (last entry 16:30)"),
              row("fee", "大人600円、小・中学生200円", "¥600 (high school+), ¥200 (primary/junior high)"),
              row("pay", "現金のみ", "Cash only")],
        tip=T("時間・料金は京都大学白浜水族館の公式サイトで確かめました。", "Hours and fees from the aquarium’s official website.")),

    minakata=dict(
        name=T("南方熊楠記念館（みなかたくまぐすきねんかん）", "Minakata Kumagusu Museum"),
        kind=T("博物学者の記念館（屋上展望台）", "Museum of a naturalist (rooftop lookout)"),
        caution=T("木曜休み。入館16:30まで", "Closed Thursdays. Last entry 16:30"),
        blurb=T("和歌山が生んだ博物学者・南方熊楠の記念館。番所山（ばんしょやま）の上にあり、屋上の展望台から白浜の海を見渡せます。",
                "A museum to Minakata Kumagusu, the Wakayama-born naturalist, on top of Bansho hill. Its rooftop lookout gives a wide view of the sea around Shirahama."),
        lat=33.69369, lng=135.33611,
        body=T("粘菌（ねんきん）の研究や民俗学で知られ、若いころはアメリカやイギリスで学んだ人物です。標本やノート、手紙が並びます。\n\n"
               "・9:00〜17:00（入館16:30まで）。毎週木曜と12月31日・1月1日は休み（春休み・夏休み・GWは無休）。大人（高校生以上）700円、小・中学生300円。\n"
               "・水族館の前から番所山の坂を上って10分ほど。坂は急なので、歩きやすい靴で。\n"
               "・木曜は休館なので、そのぶん水族館と円月島の海沿いをゆっくり歩いてください。",
               "He was known for his research on slime moulds and for folklore studies, and studied in the US and Britain as a young man. Specimens, notebooks and letters are on show.\n\n"
               "• 9:00–17:00 (last entry 16:30). Closed Thursdays and 31 Dec–1 Jan (open every day in spring and summer school holidays and Golden Week). ¥700 (high school and up), ¥300 (primary and junior high).\n"
               "• About 10 minutes up Bansho hill from the aquarium. The slope is steep, so wear good shoes.\n"
               "• On Thursdays it is closed: spend the time at the aquarium and along the shore by Engetsu Island instead."),
        gmaps=[gm("南方熊楠記念館", "Minakata Kumagusu Museum", 33.69369, 135.33611, "南方熊楠記念館")],
        links=[link("official", "南方熊楠記念館（開館日・料金）", "Minakata Kumagusu Museum (opening days and fees, Japanese)", U["minakata"])],
        rows=[row("hours", "9:00〜17:00（入館16:30まで）", "9:00–17:00 (last entry 16:30)"),
              row("fee", "大人700円、小・中学生300円", "¥700 (high school+), ¥300 (primary/junior high)"),
              row("closed", "毎週木曜、12月31日・1月1日", "Thursdays, 31 Dec and 1 Jan")],
        tip=T("時間・料金・休館日は南方熊楠記念館の公式サイトで確かめました。坂を上る時間は地図上の道のりからの目安です。",
              "Hours, fees and closing days from the museum’s website. The walking time up the hill is estimated from the map.")),

    engetsu=dict(
        name=T("円月島（えんげつとう）の夕日と御船足湯", "Sunset at Engetsu Island, and the Mifune footbath"),
        kind=T("夕日の名所（海沿いの道から）・無料の足湯", "Sunset spot (from the coast road) and a free footbath"),
        blurb=T("真ん中に丸い穴があいた小さな島。日が沈むころ、島のシルエットと赤く染まる空が重なります。",
                "A small island with a round hole through the middle. As the sun goes down, its silhouette sits against a reddening sky."),
        lat=33.690059, lng=135.336458,
        body=T("正式な名前は高嶋（たかしま）で、穴の形から「円月島」と呼ばれています。島には渡れないので、臨海のバス停のまわりの海沿いの道から眺めます。\n\n"
               "・日の入りは、和歌山市で12月なら16時50分ごろ、6月なら19時10分ごろ（国立天文台）。日が沈む20〜30分前から空の色が変わり始めます。\n"
               "・日が沈んだら、海沿いを白浜バスセンターの方へ歩くと、途中に「御船足湯（みふねあしゆ）」があります。円月島を見ながら入れる無料の足湯で、8:00〜22:00（7・8月は7:00から）、無休。タトゥーがあっても気にせず入れます。タオルを1枚持っていくと便利です。\n"
               "・雲の多い日も、雲のすき間から光が差す景色になることがあります。",
               "Its official name is Takashima; it is called Engetsu (“round moon”) for the hole. You can’t go onto the island, so watch from the coast road around the Rinkai bus stop.\n\n"
               "• Sunset in Wakayama is around 16:50 in December and around 19:10 in June (National Astronomical Observatory). The sky starts to change 20–30 minutes before.\n"
               "• After sunset, walk along the shore towards the bus center and you pass the Mifune footbath: free, with a view of Engetsu Island, 8:00–22:00 (from 7:00 in July and August), open every day. It is only a footbath, so tattoos are no issue. Bring a small towel.\n"
               "• Even on cloudy evenings, light sometimes breaks through around the island."),
        gmaps=[gm("円月島（臨海の海沿いの道から）", "Engetsu Island (from the coast road at Rinkai)", 33.69100, 135.33900, "円月島"),
               gm("御船足湯", "Mifune footbath", 33.686431, 135.343716, "御船足湯 白浜")],
        links=[link("official", "足湯のご案内（白浜町）", "Footbaths (Shirahama town, Japanese)", U["ashiyu"]),
               link("info", "日の入りの時刻（国立天文台、和歌山）", "Sunset times (National Astronomical Observatory, Wakayama)", U["sun_dec"])],
        rows=[row("hours", "円月島はいつでも。御船足湯 8:00〜22:00（無料）", "Engetsu Island: any time. Mifune footbath 8:00–22:00 (free)")],
        tip=T("日の入りは国立天文台の暦（和歌山市）、足湯は白浜町の公式サイトで確かめました。写真は2024年9月の夕方です。",
              "Sunset times from the National Astronomical Observatory (Wakayama city); footbath details from the Shirahama town website. Photos from an evening in September 2024.")),

    chosei=dict(
        name=T("長生の湯（ちょうせいのゆ）とラーメン めん吉", "Chosei-no-yu hot spring and Menkichi ramen"),
        kind=T("日帰り温泉・和歌山ラーメンの店", "Day-use hot spring and a Wakayama ramen shop"),
        caution=T("どちらも水曜休み。めん吉は第2木曜も休み", "Both closed Wednesdays; Menkichi also on the 2nd Thursday"),
        blurb=T("昭和の木造倉庫の骨組みを使った、静かな日帰り温泉。同じ敷地のめん吉で和歌山ラーメンを食べて、バスでホテルへ帰ります。",
                "A quiet day-use hot spring built on the frame of an old Showa-era wooden storehouse. Have Wakayama ramen at Menkichi on the same grounds, then take the bus back to your hotel."),
        lat=33.680075, lng=135.357431,
        body=T("内風呂、紅葉に囲まれた露天風呂、紀州の備長炭を敷いた湯船の3つ。源泉かけ流しで、体も洗えます。崎の湯で洗えなかった日の仕上げにちょうどいいお風呂です。\n\n"
               "・長生の湯：10:00〜22:00（最終受付）、水曜休み（祝日なら翌日）。大人900円、小人500円。入口の左に、だれでも無料で入れる足湯があります。\n"
               "・タトゥー：公式サイトと観光協会の案内には書かれていません（要確認）。入れなかったときは、入口の足湯へ。\n"
               "・ラーメン めん吉：夜は17:00〜21:00（ラストオーダー20:45）、土日祝は23:00（ラストオーダー22:45）まで。昼（11:30〜14:00）は土・日・月・火曜だけ。水曜（祝日なら翌日）と第2木曜が休み。醤油ラーメン900円から。\n"
               "・バス停「古賀浦（こがうら）」から歩いて1分。白浜バスセンターから5分、150円。帰りは古賀浦19:43・20:18・21:21発（最終）で白浜バスセンターまで5分。\n"
               "・水曜は、白良浜の前の白良湯（木曜休み）でお風呂、晩ごはんは白浜駅へ向かう途中の「とれとれ市場」の海鮮寿司（観光協会の案内で11:00〜21:15ラストオーダー、不定休）が手です。",
               "Three baths: an indoor one, an open-air bath ringed by maples, and one lined with Kishu binchotan charcoal. The water flows straight from the source, and you can wash here: a good way to finish a day that began at Saki-no-yu.\n\n"
               "• Chosei-no-yu: 10:00–22:00 (last entry), closed Wednesdays (the next day if Wednesday is a holiday). ¥900 (adult), ¥500 (child). Left of the entrance is a free footbath anyone can use.\n"
               "• Tattoos: not mentioned on the official site or by the tourism association (please check). If you can’t go in, use the footbath at the entrance.\n"
               "• Menkichi ramen: evenings 17:00–21:00 (last order 20:45), to 23:00 at weekends and on holidays (last order 22:45). Lunch (11:30–14:00) only Saturday to Tuesday. Closed Wednesdays (the next day after a Wednesday holiday) and the 2nd Thursday. Soy-sauce ramen from ¥900.\n"
               "• One minute from the Kogaura bus stop: 5 minutes from Shirahama Bus Center (¥150). Buses back leave Kogaura at 19:43, 20:18 and 21:21 (last), reaching the bus center in 5 minutes.\n"
               "• On Wednesdays, bathe at Shiraraya by the beach (closed Thursdays) and eat at the seafood sushi restaurant in Toretore Market on the way to the station (11:00–21:15 last order, irregular closures, per the tourism association)."),
        gmaps=[gm("長生の湯（めん吉）", "Chosei-no-yu (Menkichi)", 33.680075, 135.357431, "長生の湯 白浜"),
               gm("古賀浦（バス停）", "Kogaura bus stop", 33.680302, 135.358358, "古賀浦 バス停 白浜")],
        links=[link("official", "長生の湯（公式）", "Chosei-no-yu (official, Japanese)", U["chosei"]),
               link("official", "ラーメン めん吉（営業時間）", "Menkichi ramen (hours, Japanese)", U["menkichi"]), BUS],
        rows=[row("hours", "長生の湯 10:00〜22:00（最終受付）。めん吉 夜17:00〜21:00（土日祝23:00まで）", "Bath 10:00–22:00 (last entry). Menkichi 17:00–21:00 (to 23:00 Sat, Sun, holidays)"),
              row("fee", "入浴 大人900円。醤油ラーメン900円から", "Bath ¥900. Ramen from ¥900"),
              row("closed", "水曜（祝日なら翌日）。めん吉は第2木曜も", "Wednesdays (next day if a holiday); Menkichi also 2nd Thursday"),
              row("tattoo", "公式に記載なし（要確認）。入口の足湯は無料でだれでも", "Not stated (please check). The footbath at the entrance is free for anyone"),
              row("bus", "白浜バスセンター→古賀浦 5分、150円。帰りの最終 古賀浦21:21", "Bus center → Kogaura 5 min, ¥150. Last bus back 21:21")],
        tip=T("時間・料金は長生の湯の公式サイト（2026年の料金）と南紀白浜観光協会の案内、バスは乗換案内（2026年12月3日・5日）で確かめました。写真は2024年9月。",
              "Hours and prices from the Chosei-no-yu website (2026 prices) and the Shirahama Tourism Association; buses from a route planner (3 and 5 December 2026). Photos from September 2024.")),

    aw=dict(
        name=T("アドベンチャーワールド", "Adventure World"),
        kind=T("動物園・水族館・遊園地（1日いられる）", "Zoo, aquarium and amusement park (a full day)"),
        caution=T("休園日は月によって違う。入園は閉園の1時間前まで", "Closing days vary by month. Last entry 1 hour before closing"),
        blurb=T("イルカとクジラのライブ、サファリを走る「ケニア号」、10種のペンギン。白浜でいちばん大きなテーマパークで、まる1日過ごせます。",
                "Dolphin and whale shows, the Kenya-go tram through the safari, and ten kinds of penguins. Shirahama’s biggest theme park fills a whole day."),
        lat=33.667603, lng=135.376778,
        body=T("動物園と水族館と遊園地がひとつになった施設です。入園料で、マリンライブ（イルカ・クジラ）や、草食動物と肉食動物のいるサファリをめぐる「ケニア号」に乗れます。ツアーの一部と遊園地は別料金です。\n\n"
               "・営業時間は日によって変わり、2026年12月は10:00〜17:00。入園は閉園の1時間前まで。当日なら再入園できます。\n"
               "・1日入園券 大人（18歳以上）5,300円、65歳以上4,800円、12〜17歳4,300円、4〜11歳3,300円。\n"
               "・ジャイアントパンダの4頭は、2025年4月に、6月末ごろ中国へ返還すると発表されました。いまはパンダを見る施設ではありません。\n"
               "・お昼は園内のレストランで。\n"
               "・白良浜から：101系統のバス（白良浜9:39発、休園日は運休）で約20分、480円。白浜駅からは約10分、300円。",
               "Zoo, aquarium and amusement park in one. Admission covers the Marine Live show with dolphins and whales and the Kenya-go tram through the safari, with grazing animals and big cats. Some tours and the rides cost extra.\n\n"
               "• Hours vary by day; in December 2026, 10:00–17:00. Last entry 1 hour before closing; same-day re-entry allowed.\n"
               "• 1-day ticket: ¥5,300 (18 and over), ¥4,800 (65 and over), ¥4,300 (12–17), ¥3,300 (4–11).\n"
               "• In April 2025 the park announced that its four giant pandas would return to China around the end of June. It is no longer a place to see pandas.\n"
               "• Have lunch at one of the restaurants inside.\n"
               "• From Shirarahama: route 101 bus (9:39, not on closing days), about 20 minutes, ¥480. From Shirahama Station, about 10 minutes, ¥300."),
        gmaps=[gm("アドベンチャーワールド", "Adventure World", 33.667603, 135.376778, "アドベンチャーワールド")],
        links=[link("official", "アドベンチャーワールド 営業時間（カレンダー）", "Adventure World opening hours (calendar)", U["aw_hours"], U["aw_en"]),
               link("official", "料金", "Tickets (Japanese)", U["aw_fee"]), BUS],
        rows=[row("hours", "2026年12月は10:00〜17:00（日によって変わる）", "December 2026: 10:00–17:00 (varies by day)"),
              row("fee", "大人5,300円、65歳以上4,800円、12〜17歳4,300円、4〜11歳3,300円", "¥5,300 adult, ¥4,800 65+, ¥4,300 age 12–17, ¥3,300 age 4–11"),
              row("bus", "白良浜9:39→約20分、480円（休園日は運休）", "Shirarahama 9:39 → about 20 min, ¥480 (no service on closing days)")],
        tip=T("時間・休園日・料金はアドベンチャーワールドの公式サイト（2026年11月30日）、バスは明光バスの時刻表と乗換案内で確かめました。",
              "Hours, closing days and prices from the Adventure World website (30 November 2026); buses from Meiko Bus timetables and a route planner."),
        notices=[N_AW_DEC, N_AW_CAL]),
)

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
EVENING = dict(
    engetsu=dict(
        pre=T("臨海のバス停のまわりの海沿いの道から。12月は16時50分ごろ日が沈みます。そのあと海沿いを白浜バスセンターへ歩きます（15〜20分）。途中の御船足湯で足を温めるなら、バスは18:19発に。夏（6〜8月）は日の入りが19時すぎなので、先に長生の湯へ行き、夕日はそのあとに。",
              "Watch from the coast road by the Rinkai bus stop; in December the sun sets around 16:50. Then walk along the shore to Shirahama Bus Center (15–20 minutes). If you stop at the Mifune footbath on the way, take the 18:19 bus instead. In summer (June–August) sunset is after 19:00, so go to Chosei-no-yu first and come back for the sunset."),
        time=(VIS, "16:30〜17:05（12月）", "16:30–17:05 (December)")),
    chosei=dict(
        pre=T("白浜バスセンター17:24発のバスで古賀浦17:29着（150円。次は18:19発）。お風呂のあと、めん吉で晩ごはん。帰りは古賀浦19:43・20:18・21:21（最終）発で白浜バスセンターへ5分。",
              "From Shirahama Bus Center, the 17:24 bus reaches Kogaura at 17:29 (¥150; the next is 18:19). Bath first, then dinner at Menkichi. Buses back leave Kogaura at 19:43, 20:18 and 21:21 (last) for the bus center, 5 minutes away."),
        time=(VIS, "17:30〜19:40", "17:30–19:40")),
)

SEA = dict(
    file="shirahama.json", course="late",
    order=["shirarahama", "sandanbeki", "senjojiki", "sakinoyu", "aquarium", "minakata", "engetsu", "chosei"],
    default=["sandanbeki", "senjojiki", "sakinoyu", "aquarium", "minakata", "engetsu", "chosei"],
    spots=dict(
        shirarahama=dict(
            pre=T("朝ごはんのあと、9時半ごろにホテルを出て白良浜を歩きます。10:11に「白良浜」バス停から三段壁行きのバス（12系統）に乗り、三段壁10:18着（240円、平日も土日も同じ時刻）。1本前の9:52発でも行けます。",
                  "After breakfast, leave the hotel around 9:30 and walk the beach. At 10:11, take the bus for Sandanbeki (route 12) from the Shirarahama stop, arriving 10:18 (¥240, same times every day). The 9:52 also works."),
            time=(DEP, "白良浜10:11のバス（三段壁10:18）", "Bus from Shirarahama at 10:11 (Sandanbeki 10:18)")),
        sandanbeki=dict(
            pre=T("バス停の目の前が展望台。先に崖の上から海を見て、それから洞窟へ。洞窟の中は30〜40分ほど。",
                  "The lookout is right by the bus stop. See the cliffs from above first, then go down into the cave (30–40 minutes inside)."),
            time=(VIS, "10:20〜11:20", "10:20–11:20")),
        senjojiki=dict(
            pre=T("三段壁から海沿いの道を北へ歩いて10分ほど。岩の上を歩いてから、12時ごろ茜・千畳茶屋の2階でお昼に。",
                  "About 10 minutes’ walk north along the coast road from Sandanbeki. Walk out on the rocks, then go upstairs at Akane Senjo-Chaya for lunch around 12:00."),
            time=(VIS, "11:30〜12:50（お昼を含む）", "11:30–12:50 (with lunch)")),
        sakinoyu=dict(
            pre=T("千畳敷から海沿いに歩いて20分ほど（バスなら千畳口13:02発で湯崎へ2分、そこから歩いて5分）。入ったあとは、湯崎14:33発のバス（102系統）で臨海（円月島）14:42着。102系統はアドベンチャーワールドの休園日は走らないので、その日は白浜バスセンター行きのバス（20〜30分ごと）に乗り、バスセンターから海沿いを臨海まで歩いて15分ほど。",
                  "About 20 minutes’ walk along the coast from Senjojiki (or the 13:02 bus from Senjo-guchi to Yuzaki, 2 minutes, then a 5-minute walk). Afterwards, the 14:33 bus (route 102) from Yuzaki reaches Rinkai (Engetsu Island) at 14:42. Route 102 does not run on Adventure World’s closing days; then take any bus to Shirahama Bus Center (every 20–30 minutes) and walk about 15 minutes along the shore to Rinkai."),
            time=(VIS, "13:15〜14:20", "13:15–14:20")),
        aquarium=dict(
            pre=T("臨海のバス停のすぐそば。小さな水族館なので、40〜50分あれば見て回れます。",
                  "Right by the Rinkai bus stop. It is small: 40–50 minutes is enough."),
            time=(VIS, "14:45〜15:30", "14:45–15:30")),
        minakata=dict(
            pre=T("水族館の前から番所山の坂を上って10分ほど。入館は16:30まで。屋上の展望台から、円月島と白浜の海を見ておきます。木曜は休館。",
                  "About 10 minutes up Bansho hill from the aquarium. Last entry 16:30. Take in Engetsu Island and the sea from the rooftop. Closed Thursdays."),
            time=(VIS, "15:40〜16:25", "15:40–16:25")),
        **EVENING,
    ),
)

AW = dict(
    file="shirahama-early.json", course="early",
    order=["shirarahama", "aw", "engetsu", "chosei"],
    default=["aw", "engetsu", "chosei"],
    spots=dict(
        shirarahama=dict(
            pre=T("朝の白良浜を少し歩いてから、「白良浜」バス停9:39発の101系統（アドベンチャーワールド行きの循環バス、休園日は運休）で約20分、480円。開園の10:00ごろに着きます。",
                  "Walk the beach for a while, then take the 9:39 route 101 loop bus from the Shirarahama stop (does not run on the park’s closing days): about 20 minutes, ¥480, arriving around the 10:00 opening."),
            time=(DEP, "白良浜9:39のバス", "Bus from Shirarahama at 9:39")),
        aw=dict(
            pre=T("開園の10:00から。マリンライブの時間は公式サイトのスケジュールで確かめて、1日の予定を決めます。お昼は園内で。帰りは16:10発の102系統（園の外の道路のバス停ではなく、園内のバス乗り場から）で、三段壁・白良浜を通って臨海（円月島）16:36着。夏は17:15発（臨海17:41着）でもかまいません。",
                  "In from the 10:00 opening. Check the Marine Live show times on the park website and plan around them. Lunch inside. Leave on the 16:10 route 102 bus from the park’s bus stop, via Sandanbeki and Shirarahama to Rinkai (Engetsu Island) at 16:36. In summer the 17:15 (Rinkai 17:41) is fine too."),
            time=(VIS, "10:00〜16:05", "10:00–16:05")),
        **EVENING,
    ),
)
AW["spots"]["engetsu"] = dict(
    pre=T("16:36に臨海（円月島）のバス停に着いたら、すぐ海沿いへ。12月は16時50分ごろ日が沈みます。そのあと海沿いを白浜バスセンターへ歩きます（15〜20分）。途中の御船足湯で足を温めるなら、バスは18:19発に。夏（6〜8月）は日の入りが19時すぎなので、先に長生の湯へ行き、夕日はそのあとに。",
          "Arriving at Rinkai (Engetsu Island) at 16:36, head straight for the shore: in December the sun sets around 16:50. Then walk along the shore to Shirahama Bus Center (15–20 minutes). If you stop at the Mifune footbath on the way, take the 18:19 bus instead. In summer (June–August) sunset is after 19:00, so go to Chosei-no-yu first and come back for the sunset."),
    time=(VIS, "16:40〜17:05（12月）", "16:40–17:05 (December)"))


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
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [BUS])),
               notices=o.get("notices", []) + b.get("notices", []),
               info={"rows": o.get("rows", []) + b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED},
               photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


for C in (SEA, AW):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks if k in N]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in C["order"] if k != "shirarahama"]
    auto = {str(N["shirarahama"]): {"always": True}}
    default = ns(*C["default"])
    if C is SEA:
        sections = [
            {"first": 1, "last": N["senjojiki"], "area": T("白良浜 → 三段壁・千畳敷", "Shirarahama → Sandanbeki and Senjojiki"),
             "title": T("朝の浜から、海の断崖と岩畳へ", "From the morning beach to the cliffs and rock terraces")},
            {"first": N["sakinoyu"], "last": N["minakata"], "area": T("湯崎・臨海", "Yuzaki and Rinkai"),
             "title": T("海辺の露天風呂と、番所山のまわり", "A seaside bath and the area around Bansho hill")},
            {"first": N["engetsu"], "last": N["chosei"], "area": T("円月島 → 古賀浦", "Engetsu Island → Kogaura"),
             "title": T("夕日を見て、温泉と晩ごはん", "Sunset, then a hot bath and dinner")},
        ]
        hints = [
            h("aquarium", {"none": ns("sakinoyu")},
              "崎の湯に入らない日は、千畳口から臨海へ直通の102系統（千畳口13:25発、臨海13:37着。アドベンチャーワールドの休園日は運休）に乗れば、水族館と記念館をゆっくり回れます。",
              "Skipping Saki-no-yu? The route 102 bus from Senjo-guchi at 13:25 runs straight to Rinkai (13:37; not on Adventure World’s closing days), leaving more time for the aquarium and the museum."),
            h("engetsu", {"none": ns("aquarium", "minakata")},
              "水族館と記念館に寄らない日は、崎の湯のあと湯崎から海沿いを白良浜へ歩き（20分ほど）、浜で日の入りを待つのもおすすめです。",
              "Not going to the aquarium or the museum? After Saki-no-yu, walk along the shore from Yuzaki to Shirarahama (about 20 minutes) and wait for the sunset on the beach."),
        ]
        note = "「海と温泉をめぐる」。白良浜10:11→三段壁→千畳敷（海鮮家千畳でお昼）→崎の湯→湯崎14:33→臨海14:42→水族館→南方熊楠記念館→円月島の夕日→海沿いを歩いて白浜バスセンター17:24→古賀浦（長生の湯・めん吉）→古賀浦19:43など。"
    else:
        sections = [
            {"first": 1, "last": N["aw"], "area": T("白良浜 → アドベンチャーワールド", "Shirarahama → Adventure World"),
             "title": T("開園から閉園近くまで", "From opening to late afternoon")},
            {"first": N["engetsu"], "last": N["chosei"], "area": T("円月島 → 古賀浦", "Engetsu Island → Kogaura"),
             "title": T("夕日を見て、温泉と晩ごはん", "Sunset, then a hot bath and dinner")},
        ]
        hints = [
            h("chosei", {"none": ns("engetsu")},
              "円月島に寄らない日は、アドベンチャーワールドから白浜駅行きのバス（13:20〜17:10におおむね30分ごと）で「とれとれ市場前」へ出て、海鮮寿司で早めの晩ごはんにするのも手です。",
              "Skipping Engetsu Island? Buses from the park towards Shirahama Station (roughly every 30 minutes, 13:20–17:10) stop at Toretore Market, good for an early seafood dinner."),
        ]
        note = "「アドベンチャーワールドの日」。白良浜9:39→アドベンチャーワールド10:00〜16:10→臨海（円月島）16:36→夕日→御船足湯→白浜バスセンター17:24→古賀浦（長生の湯・めん吉）。"
    data = {
        "id": "shirahama", "course": C["course"],
        "_note": "白浜の1日（白浜温泉のホテルに泊まって回る。shirahama/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（2024-09）と、京都大学白浜水族館・南方熊楠記念館・アドベンチャーワールド・崎の湯の1枚目は Wikimedia Commons（一覧は scripts/shirahama_web_photos.json）。"
                 + "info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。このファイルは scripts/build_shirahama_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 1, "last": len(C["order"])},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。白良浜（出発）は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": "../images/shirahama/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
