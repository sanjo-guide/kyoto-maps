#!/usr/bin/env python3
"""唐津と呼子（福岡から日帰り）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_karatsu_data.py   （そのあと python3 scripts/sync_karatsu.py）
- data/routes/karatsu.json        … late ＝9時ごろに出発。博多8:47→唐津→バスで呼子11:10→朝市→河太郎→唐津に14:05→旧唐津銀行→唐津神社→唐津城→竹屋→18時ごろの電車で福岡へ
- data/routes/karatsu-early.json  … early＝7時ごろに出発。呼子9:20の朝市→イカ丸（七ツ釜）→開店すぐの河太郎→午後は同じ
  （どちらも「選んで回る」で開く。風の見える丘・曳山展示場・虹の松原・KARAE TABLE は選んだときだけ）
- 起点は福岡のホテル（博多駅〜天神のあたり）。九州のマップの決まり（2026-11-29）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → コースごとの時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- 電車の時刻は乗換案内の2026年12月3日（木）・5日（土）・6日（日）のダイヤ（土曜と日曜は同じ）。JR九州のダイヤ改正（2027年3月ごろ）のあとは確かめ直す
- 昭和バスの時刻も乗換案内（同じ日）。運賃は昭和バスの呼子線運賃表（2026年10月1日改定）
- 写真：オーナーの写真は images/karatsu/<スポットのid>-<番号>.jpg（写真アプリから。2022-09-12・2023-08-19・2024-09-10・2025-03-16）。
  呼子の朝市・七ツ釜・曳山展示場は Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/karatsu_web_photos.json）。
  オーナーが行った場所の文章は福岡のページ（fukuoka/js/data.js）の一人称を生かしている（行った回数は書かない）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/karatsu"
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


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/karatsu_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    hakata=own("hakata", 2),
    eki=own("eki", 3),
    asaichi=W("asaichi")[:1] + own("asaichi", 1) + W("asaichi")[1:],
    ikamaru=W("ikamaru"),
    kawataro=own("kawataro", 7),
    kabeshima=own("kabeshima", 4),
    hikiyama=W("hikiyama"),
    bank=own("bank", 5),
    jinja=own("jinja", 6),
    castle=own("castle", 6),
    niji=own("niji", 4),
    takeya=own("takeya", 6),
    karae=own("karae", 5),
    kaeri=own("kaeri", 2),
)

D1, D2, D3 = "2026-12-03", "2026-12-05", "2026-12-06"     # 乗換案内で確かめた日：木曜・土曜・日曜
KK = "https://www.karatsu-kankou.jp"
U = dict(
    kk_castle=f"{KK}/history_and_culture/detail/181/HistoryAndCulture",
    kk_hikiyama=f"{KK}/history_and_culture/detail/188/HistoryAndCulture",
    kk_jinja=f"{KK}/history_and_culture/detail/189/HistoryAndCulture",
    kk_bank=f"{KK}/history_and_culture/detail/194/HistoryAndCulture",
    kk_takatori=f"{KK}/history_and_culture/detail/195/HistoryAndCulture",
    kk_nakao=f"{KK}/history_and_culture/detail/224/HistoryAndCulture",
    kk_nagoya=f"{KK}/history_and_culture/detail/220/HistoryAndCulture",
    kk_asaichi=f"{KK}/spots/detail/52", kk_marinepal=f"{KK}/spots/detail/53", kk_nanatsugama=f"{KK}/spots/detail/4",
    kk_bridge=f"{KK}/spots/detail/54", kk_kaze=f"{KK}/spots/detail/399/", kk_niji=f"{KK}/spots/detail/1",
    kk_takeya=f"{KK}/spots/detail/124", kk_ohara=f"{KK}/products/detail/236/Products", kk_karae=f"{KK}/spots/detail/536",
    kk_en=f"{KK}/en/",
    castle="https://karatsujo.com/", castle_guide="https://karatsujo.com/guide", castle_access="https://karatsujo.com/access",
    hikiyama="https://www.city.karatsu.lg.jp/page/1225.html",
    jinja="https://www.karatsu-jinja.org/", bank="http://karatsu-bank.jp/",
    asaichi="https://yobuko-asaichi.saga.jp/",
    kawataro="https://www.kawataro.jp/yobuko/index.html",
    mp_ika="https://www.marinepal-yobuko.co.jp/ikamaru.html", mp_cal="https://www.marinepal-yobuko.co.jp/schedule.html",
    mp_today="https://www.marinepal-yobuko.co.jp/today.html", mp_faq="https://www.marinepal-yobuko.co.jp/faq.html",
    karae="https://www.hotelkarae.com/",
    showa="https://www.showa-bus.jp/", showa_fare="https://www.showa-bus.jp/wp-content/uploads/2026/09/yobuko20261001.pdf",
    showa_kaitei="https://www.showa-bus.jp/2026/09/10/kaitei2026/",
    showa_ic="https://www.showa-bus.jp/wp-content/uploads/2018/03/nimoca_saga.pdf",
    showa_navi="https://transfer.navitime.biz/showa-bus/pc/top/Top",
    sugoca="https://www.jrkyushu.co.jp/sugoca/area/pdf/area_202606.pdf",
    jr_info="https://www.jrkyushu.co.jp/trains/info/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s4112.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s4106.html",
    fukuoka="../fukuoka/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("博多→唐津 平日 朝", q("博多", "唐津", D1, "06:50"), "博多7:01（天神7:07）西唐津行き→唐津8:25、乗り換えなし、IC 1,290円。7:13→（筑前前原乗り換え）→8:35"),
    ("博多→唐津 土曜 朝", q("博多", "唐津", D2, "06:50"), "博多6:52（天神6:57）西唐津行き→唐津8:25、乗り換えなし。次は7:27→8:58。日曜（12/6）も同じ"),
    ("博多→唐津 平日 9時ごろ", q("博多", "唐津", D1, "08:40"), "博多8:47（天神8:54）西唐津行き→唐津10:18、乗り換えなし。快速9:10（天神9:16）→10:29"),
    ("博多→唐津 土曜 9時ごろ", q("博多", "唐津", D2, "08:40"), "博多8:44（天神8:50）筑前前原行き→筑前前原で乗り換え→唐津10:15。快速9:27→10:36。日曜も同じ"),
    ("大手口→呼子（昭和バス）平日", q("大手口〔昭和バス〕", "呼子〔昭和バス〕", D1, "07:30"), "大手口7:50→8:20、8:50→9:20、9:40→10:10、10:40→11:10、11:40→12:10（呼子線、30分、850円）。唐津駅前のバス停は4分前（10:36など）"),
    ("大手口→呼子（昭和バス）土曜・日曜", q("大手口〔昭和バス〕", "呼子〔昭和バス〕", D2, "07:30"), "平日と同じ時刻（12/6も同じ）"),
    ("呼子→大手口（昭和バス）平日", q("呼子〔昭和バス〕", "大手口〔昭和バス〕", D1, "12:00"), "12:35→13:05、13:35→14:05、14:35→15:05、15:35→16:05、16:35→17:05（30分）。毎時55分発の持山経由は40分。夕方は17:30・18:25・18:40・19:15"),
    ("呼子→大手口（昭和バス）土曜", q("呼子〔昭和バス〕", "大手口〔昭和バス〕", D2, "12:00"), "12:35・13:35・14:35・15:35・16:35・17:35・18:25・19:15発（日曜も同じ）"),
    ("加部島へのバス", q("呼子〔昭和バス〕", "片島〔昭和バス〕", D1, "07:00"), "呼子乗換線は呼子18:07→片島18:16の1本だけ（土曜も同じ）"),
    ("呼子→風の見える丘公園 徒歩", q("風の見える丘公園", "呼子〔昭和バス〕", D1, "13:30"), "徒歩40分、3.2km"),
    ("唐津→博多 平日 夕方", q("唐津", "博多", D1, "17:40"), "17:57→19:21、18:20→19:55、18:44→20:17、19:20→20:52。最終22:01→23:23"),
    ("唐津→博多 土曜 夕方", q("唐津", "博多", D2, "17:40"), "17:46→19:10、18:20→19:44、18:41→20:12、19:12→20:39。最終22:01→23:27（日曜も同じ）"),
    ("東唐津→博多 平日・土曜", q("東唐津", "博多", D1, "17:00"), "平日17:35→18:52、18:02→19:21。土曜17:51→19:10、18:25→19:44。1,170円"),
    ("昭和バス 呼子線運賃表（2026年10月1日改定）", U["showa_fare"], "唐津駅・大手口→呼子 850円"),
    ("昭和バス 交通系ICカード（2018年3月）", U["showa_ic"], "佐賀県内の一般路線でnimocaと全国相互利用の10種類のICカードが使える。呼子フィーダー路線（呼子・加部島線など）は対象外"),
    ("SUGOCA 利用エリア（2026年6月）", U["sugoca"], "筑肥線は筑前前原〜唐津・西唐津までエリア内。福岡市地下鉄・はやかけん・Suicaなども使える"),
    ("唐津城（唐津観光協会）", U["kk_castle"], "9:00〜17:00（入館16:40まで、季節で変更あり）、一般500円・小中学生250円、12/29〜31休み。舞鶴公園エレベーター片道100円（小中学生50円、未就学児・70歳以上無料）"),
    ("唐津城（公式）", U["castle"], "1602年から7年かけて完成、今の天守は昭和41年、中は郷土博物館、5階が展望フロア。桜は3月下旬、藤は4月下旬〜5月上旬。天守閣の中は階段のみ。唐津駅・大手口から昭和バス「からワンライン」で唐津城入口まで約10分"),
    ("曳山展示場（唐津市）", U["hikiyama"], "2025年7月11日更新。新興町2881-1、9:00〜17:00（最終入館16:40）、一般310円・小中学生150円、12/29〜31休み、唐津駅から徒歩約5分"),
    ("曳山展示場（唐津観光協会）", U["kk_hikiyama"], "建て替えのため2021年10月1日からふるさと会館アルピノ旧多目的ホールで一時移転開業中。14台の曳山。11/3・4休み"),
    ("唐津神社（唐津観光協会）", U["kk_jinja"], "無料、9:00〜17:00、休み無し、唐津くんちは11/2〜4、JR唐津駅から徒歩15分"),
    ("旧唐津銀行（唐津観光協会）", U["kk_bank"], "1912年竣工、辰野金吾が設計監修、県重要文化財。9:00〜18:00、無料、12/29〜31休み"),
    ("旧高取邸（唐津観光協会）", U["kk_takatori"], "国の重要文化財。9:30〜17:00（入館16:30）、一般520円、月曜休み（祝日なら翌日）、12/29〜1/3休み"),
    ("鯨組主中尾家屋敷（唐津観光協会）", U["kk_nakao"], "8:45〜17:00（入館16:30）、一般210円、水曜休み、12/29〜1/3休み、呼子バスのりばから徒歩約5分"),
    ("呼子朝市（公式）", U["asaichi"], "出店時間 7:30〜12:00、元旦休業"),
    ("呼子朝市（唐津観光協会）", U["kk_asaichi"], "元旦を除き毎日。出店業者により開店時間は異なる。呼子下車徒歩1分"),
    ("河太郎 呼子店（公式）", U["kawataro"], "月〜金 11:00〜17:00（LO16:00、最終入店15:30）、土日祝 10:00〜19:00（LO18:00、最終入店17:30）。仕入れや予約状況で最終入店を繰り上げることあり。休み お盆・年末年始（12/30〜1/4）。予約は基本受け付けない。天候でいかが入荷しない場合あり。現金のみ。待ち時間はXで更新。「呼子」停留所から徒歩17分"),
    ("七ツ釜遊覧船イカ丸（公式）", U["mp_ika"], "所要40分。出航9:30〜16:30の毎時30分（多客時は増便）。大人2,200円・小学生1,100円"),
    ("マリンパル呼子 定休日カレンダー", U["mp_cal"], "4〜11月は定休日なし。12〜3月は定休日あり：2026年12月2・9・16・23日、2027年1月1・6・13・20・27日、2月・3月の水曜（3・10・17・24日）。海上不良時は欠航"),
    ("マリンパル呼子 よくある質問", U["mp_faq"], "元日休業。予約は10名以上から。出航10分前から乗船、5分前までに来る"),
    ("七ツ釜（唐津観光協会）", U["kk_nanatsugama"], "国の天然記念物。玄武岩の柱状節理、最大の海食洞は間口3m・奥行110m、波の状況により舟で中に入れる"),
    ("風の見える丘公園（唐津観光協会）", U["kk_kaze"], "入場無料、9:00〜17:00、火曜と年末年始休み"),
    ("虹の松原（唐津観光協会）", U["kk_niji"], "唐津市東唐津〜浜玉町、自由散策、JR虹ノ松原駅下車すぐ"),
    ("うなぎ 竹屋（唐津観光協会）", U["kk_takeya"], "11:30〜19:00（OS18:30）、17:00以降は予約のみ。休み 毎週水・木曜、1/1〜1/3、8/15。うなぎ定食3,070円〜、うなぎ丼（肝吸付）2,910円〜。大正12年築の木造3階建て、登録有形文化財。大手口バスセンターから徒歩3分"),
    ("大原老舗（唐津観光協会）", U["kk_ohara"], "本店 本町1513-17、9:00〜19:00、1/1・2休み、唐津駅から徒歩7分"),
    ("HOTEL KARAE（KARAEの施設）", U["karae"], "KARAE TABLE（KARAE1F）7:30〜18:00（L.O.17:00）、KARAE SHOP 10:00〜18:00、GALLERY唐重 10:00〜18:00。唐津駅北口から徒歩2分"),
    ("日の入り（福岡）12月", U["sun_dec"], "12/1 17:10、12/15 17:12"),
    ("日の入り（福岡）6月", U["sun_jun"], "6/1 19:23、6/15 19:30"),
]]

JR = link("timetable", "JR九州 運行情報", "JR Kyushu service status", U["jr_info"])
BUS = link("timetable", "昭和バス 時刻・運賃検索", "Showa Bus timetable search", U["showa_navi"], "https://transfer.navitime.biz/showa-bus-en/pc/top/Top")

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_KAWATARO_NY = notice(
    "河太郎は年末年始が休み", "Kawataro closes over New Year",
    "公式サイトの案内では、12月30日〜1月4日が休みです。唐津城・旧唐津銀行・曳山展示場は12月29〜31日、竹屋は1月1〜3日が休み。",
    "According to its website, Kawataro closes 30 December–4 January. Karatsu Castle, the old Karatsu Bank and the float hall close 29–31 December, and Takeya 1–3 January.",
    U["kawataro"], start="2026-12-15", to="2027-01-04")
N_KUNCHI = notice(
    "11月2〜4日は唐津くんち", "Karatsu Kunchi, 2–4 November",
    "唐津神社の秋のお祭りで、14台の曳山が町を回ります。町も電車も混み、曳山展示場は11月3・4日が休み（曳山が外に出るため）。",
    "Karatsu Shrine’s autumn festival: the 14 floats are pulled through the streets. The town and trains are crowded, and the float hall closes on 3–4 November while the floats are out.",
    U["kk_hikiyama"], start="2027-10-15", to="2027-11-04")
N_IKAMARU_WED = notice(
    "12〜3月は水曜が休み", "Closed Wednesdays, December–March",
    "マリンパル呼子は12〜3月に定休日があり、公式のカレンダーでは2026年12月〜2027年3月の水曜と1月1日が休みです。海が荒れると欠航します。",
    "Marine Pal Yobuko has closing days from December to March: its calendar shows Wednesdays from December 2026 to March 2027, plus 1 January. Boats are cancelled in rough seas.",
    U["mp_cal"], start="2026-11-29", to="2027-03-31")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    hakata=dict(
        name=T("博多駅・天神（出発）", "Hakata or Tenjin (start)"), kind=T("駅（地下鉄からJR筑肥線へ直通）", "Station (subway running through onto the JR Chikuhi Line)"),
        blurb=T("地下鉄空港線の電車が、そのままJR筑肥線に入って唐津まで走ります。乗り換えなしで1時間20〜30分。",
                "Airport Line subway trains run straight onto the JR Chikuhi Line to Karatsu: no change, about 1 hr 20–30 min."),
        lat=33.590041, lng=130.419902,
        body=T("・博多・中洲川端・天神・赤坂・大濠公園・唐人町・西新から同じ電車に乗れます。行き先が「西唐津」なら唐津まで乗り換えなし、「筑前前原」行きなら筑前前原で唐津行きに乗り換えます。\n"
               "・運賃は博多→唐津1,290円。交通系ICカード（はやかけん・SUGOCA・nimoca・Suica など）でそのまま乗れます。筑肥線は唐津・西唐津までSUGOCAのエリアです。\n"
               "・筑前深江を過ぎると、線路が海のすぐそばを走ります。唐津へ向かうときは、進行方向の右側が海側です。浜崎〜東唐津では虹の松原の松林の中を走ります。",
               "• Board the same train at Hakata, Nakasu-Kawabata, Tenjin, Akasaka, Ohori-koen, Tojinmachi or Nishijin. Trains for Nishi-Karatsu run through to Karatsu; on a train for Chikuzen-Maebaru, change there for Karatsu.\n"
               "• Hakata → Karatsu is ¥1,290. IC cards (Hayakaken, SUGOCA, nimoca, Suica and others) work all the way: the Chikuhi Line is in the SUGOCA area as far as Karatsu and Nishi-Karatsu.\n"
               "• After Chikuzen-Fukae the line runs right beside the sea. Heading to Karatsu, the sea is on the right. Between Hamasaki and Higashi-Karatsu you ride through the pines of Niji-no-Matsubara."),
        gmaps=[gm("博多駅（地下鉄空港線）", "Hakata Station (subway)", 33.590041, 130.419902, "博多駅 地下鉄空港線")],
        links=[JR, link("official", "SUGOCA の利用エリア（PDF）", "SUGOCA area map (PDF, Japanese)", U["sugoca"])],
        rows=[row("fee", "博多→唐津 1,290円（ICカード可）", "Hakata → Karatsu ¥1,290 (IC cards OK)")],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）・6日（日）のダイヤを確かめました（土曜と日曜は同じ）。JR九州は2027年3月ごろにダイヤ改正があるはずです。",
              "Times from a route planner for 3, 5 and 6 December 2026 (Saturday and Sunday are the same). JR Kyushu usually revises its timetable around March.")),

    eki=dict(
        name=T("唐津駅と大手口バスセンター（呼子行きのバス）", "Karatsu Station and Otemachi Bus Centre (bus to Yobuko)"), kind=T("駅・バス乗り場", "Station and bus terminal"),
        blurb=T("唐津駅から歩いて7分の大手口バスセンターから、昭和バスで呼子まで30分、850円。",
                "Seven minutes’ walk from Karatsu Station, Otemachi Bus Centre has Showa buses to Yobuko: 30 minutes, ¥850."),
        lat=33.446272, lng=129.967750,
        body=T("・呼子行きの昭和バス（呼子線）は、大手口バスセンターを毎時40分ごろに出て、呼子まで30分（7:50・8:50・9:40・10:40・11:40・12:40発。平日も土日祝も同じ）。同じバスは唐津駅前のバス停をその4分ほど前に出ます。唐津駅前で乗り遅れそうなら、大手口バスセンターへ歩くのが確実です。\n"
               "・運賃は唐津駅・大手口→呼子850円（2026年10月1日からの運賃）。降りるときに払います。昭和バスの案内（2018年）では、呼子線では nimoca・SUGOCA・はやかけん・Suica など交通系ICカードが使えます（加部島などへの小さな路線「呼子フィーダー線」は使えません）。\n"
               "・帰りは呼子から毎時35分ごろ（12:35・13:35・14:35・15:35・16:35）に大手口行きがあり、30分です。毎時55分ごろの「持山」回りは40分かかります。\n"
               "・唐津城へは、唐津駅・大手口から昭和バス「からワンライン」で唐津城入口まで10分ほど（唐津城の公式サイト）。",
               "• Showa buses to Yobuko (Yobuko Line) leave Otemachi Bus Centre at about 40 past the hour and take 30 minutes (7:50, 8:50, 9:40, 10:40, 11:40, 12:40, the same every day). The same bus calls at the Karatsu Station stop about 4 minutes earlier. If you’re cutting it fine, walk to the bus centre.\n"
               "• Karatsu Station or Otemachi → Yobuko is ¥850 (fare from 1 October 2026), paid when you get off. According to Showa Bus (2018), IC cards such as nimoca, SUGOCA, Hayakaken and Suica work on the Yobuko Line (not on the small “feeder” routes to Kabeshima and other places).\n"
               "• Back from Yobuko, buses for Otemachi leave at about 35 past the hour (12:35, 13:35, 14:35, 15:35, 16:35) and take 30 minutes; the ones at about 55 past go via Mochiyama and take 40.\n"
               "• For Karatsu Castle, Showa’s Karawan Line bus runs from the station and Otemachi to Karatsu-jo-iriguchi in about 10 minutes (castle website)."),
        gmaps=[gm("JR唐津駅", "JR Karatsu Station", 33.446272, 129.967750, "JR唐津駅"),
               gm("唐津大手口バスセンター", "Karatsu Otemachi Bus Centre", 33.449402, 129.969358, "唐津大手口バスセンター")],
        links=[BUS, link("info", "昭和バス 呼子線の運賃表（PDF）", "Yobuko Line fares (PDF, Japanese)", U["showa_fare"]),
               link("info", "昭和バス 交通系ICカードの案内（PDF、2018年）", "Showa Bus IC card notice (PDF, 2018, Japanese)", U["showa_ic"])],
        rows=[row("bus", "大手口→呼子：7:50・8:50・9:40・10:40・11:40・12:40発（30分）", "Otemachi → Yobuko: 7:50, 8:50, 9:40, 10:40, 11:40, 12:40 (30 min)"),
              row("bus", "呼子→大手口：12:35・13:35・14:35・15:35・16:35発（30分）", "Yobuko → Otemachi: 12:35, 13:35, 14:35, 15:35, 16:35 (30 min)"),
              row("fee", "唐津駅・大手口→呼子 850円", "Karatsu Station / Otemachi → Yobuko ¥850")],
        tip=T("バスの時刻は乗換案内（2026年12月3日・5日・6日）、運賃は昭和バスの呼子線運賃表（2026年10月1日改定）で確かめました。",
              "Bus times from a route planner (3, 5 and 6 Dec 2026); fares from Showa Bus’s Yobuko Line fare table (from 1 Oct 2026).")),

    asaichi=dict(
        name=T("呼子（よぶこ）朝市", "Yobuko morning market"), kind=T("朝市（7:30〜12:00）", "Morning market (7:30–12:00)"),
        caution=T("朝市は7:30〜12:00。店ごとに開く時間が違います", "7:30–12:00; each stall keeps its own hours"),
        blurb=T("元日のほかは毎朝、通りに干物やイカ、野菜の露店が並びます。港の町・呼子の朝の顔です。",
                "Every morning except New Year’s Day, stalls of dried fish, squid and vegetables line the street of this harbour town."),
        lat=33.537029, lng=129.895091,
        body=T("・7:30〜12:00、元日のほかは毎日（呼子朝市の公式サイト）。店ごとに開く時間が違い、昼が近づくと片づけを始める店もあります。\n"
               "・バス停「呼子」から歩いて1分。通りの入口に「呼子朝市通り」の門があります。\n"
               "・干物やイカ、野菜、果物、漬物、お菓子などが並びます（唐津観光協会）。店の人と話しながら選ぶのが朝市の楽しみです。\n"
               "・すぐ近くに、江戸時代から明治にかけて捕鯨で栄えた鯨組主（くじらぐみぬし）中尾家屋敷があります（県の重要文化財、8:45〜17:00、入館16:30まで、一般210円、水曜休み。唐津観光協会の案内）。\n"
               "・河太郎までは、港に沿って北へ歩いて17分ほどです。",
               "• 7:30–12:00 every day except 1 January (market website). Stalls keep their own hours, and some start packing up as noon gets close.\n"
               "• One minute’s walk from the Yobuko bus stop, through the “Yobuko Morning Market Street” gate.\n"
               "• Dried fish, squid, vegetables, fruit, pickles and sweets (Karatsu Tourism Association). Half the fun is chatting with the stallholders as you choose.\n"
               "• Nearby is the Nakao House of the Whaling Group Chief, the mansion of a family that ran whaling here from the Edo period to early Meiji (prefectural cultural property; 8:45–17:00, last entry 16:30, ¥210, closed Wednesdays, per the Karatsu Tourism Association).\n"
               "• Kawataro is about 17 minutes’ walk north along the harbour."),
        gmaps=[gm("呼子朝市通り", "Yobuko morning market street", 33.537029, 129.895091, "呼子朝市通り")],
        links=[link("official", "呼子朝市通り", "Yobuko morning market (Japanese)", U["asaichi"]),
               link("info", "呼子朝市（唐津観光協会）", "Yobuko morning market (Karatsu Tourism Association)", U["kk_asaichi"]),
               link("info", "鯨組主中尾家屋敷（唐津観光協会）", "Nakao House (Karatsu Tourism Association)", U["kk_nakao"])],
        rows=[row("hours", "7:30〜12:00（店ごとに違う）", "7:30–12:00 (varies by stall)"),
              row("closed", "1月1日", "1 January")],
        tip=T("朝市の時間は呼子朝市の公式サイトと唐津観光協会、中尾家屋敷は唐津観光協会の案内で確かめました。写真は1枚目と3〜6枚目が Wikimedia Commons、2枚目（港と呼子大橋）は2024年9月。",
              "Market hours from its website and the Karatsu Tourism Association; Nakao House from the association. Photos 1 and 3–6 from Wikimedia Commons; photo 2 (the harbour and Yobuko Bridge) is from September 2024.")),

    ikamaru=dict(
        name=T("七ツ釜（ななつがま）遊覧船「イカ丸」", "Nanatsugama cruise on the Ikamaru"), kind=T("遊覧船（40分）", "Sightseeing boat (40 min)"),
        caution=T("海が荒れると欠航。12〜3月は水曜休み", "Cancelled in rough seas. Closed Wednesdays, Dec–Mar"),
        blurb=T("イカの形をした船で、玄武岩の柱が並ぶ七ツ釜の海の洞窟へ。国の天然記念物です。",
                "A squid-shaped boat to Nanatsugama, sea caves cut into basalt columns, a national natural monument."),
        lat=33.53823, lng=129.893849,
        body=T("・乗り場はマリンパル呼子（呼子朝市から歩いてすぐ）。出航は9:30〜16:30の毎時30分（多いときは増便）、所要40分。大人2,200円、小学生1,100円（公式サイト）。\n"
               "・予約は10人以上だけ。少人数なら当日、乗り場の窓口で買います。出航の10分前から乗れるので、5分前までに。\n"
               "・七ツ釜は、溶岩が冷えて固まるときにできた柱のような岩（柱状節理）が玄界灘の波に削られてできた海食洞。いちばん大きい洞窟は間口3m・奥行110mで、波が穏やかなら船で中に入れます（唐津観光協会）。\n"
               "・同じ乗り場から、海の中をのぞける海中展望船「ジーラ」も出ています（2,200円）。\n"
               "・写真はすべて Wikimedia Commons。",
               "• Boats leave from Marine Pal Yobuko, a short walk from the morning market, at 30 past every hour from 9:30 to 16:30 (extra sailings when busy) and take 40 minutes. ¥2,200, primary-school children ¥1,100 (official site).\n"
               "• Bookings only for groups of 10 or more; otherwise buy at the counter on the day. Boarding starts 10 minutes before departure, so be there 5 minutes before.\n"
               "• Nanatsugama is a row of sea caves where the waves of the Genkai Sea have cut into column-shaped basalt. The largest is 3 m wide and 110 m deep, and on calm days the boat goes inside (Karatsu Tourism Association).\n"
               "• The same pier runs the Zeela, an underwater viewing boat (¥2,200).\n"
               "• All photos from Wikimedia Commons."),
        gmaps=[gm("マリンパル呼子（イカ丸乗り場）", "Marine Pal Yobuko (Ikamaru pier)", 33.53823, 129.893849, "マリンパル呼子"),
               gm("七ツ釜", "Nanatsugama", 33.548962, 129.931957, "七ツ釜 唐津")],
        links=[link("official", "七ツ釜遊覧船イカ丸（マリンパル呼子）", "Ikamaru cruise (Marine Pal Yobuko, Japanese)", U["mp_ika"]),
               link("timetable", "本日の運航状況", "Today’s sailings (Japanese)", U["mp_today"]),
               link("info", "定休日カレンダー", "Closing-day calendar (Japanese)", U["mp_cal"])],
        rows=[row("hours", "9:30〜16:30の毎時30分に出航（40分）", "Departs at 30 past each hour, 9:30–16:30 (40 min)"),
              row("fee", "大人2,200円、小学生1,100円", "¥2,200; primary-school children ¥1,100"),
              row("closed", "1月1日。12〜3月は定休日あり（2026年12月〜2027年3月は水曜）。海が荒れると欠航", "1 January; closing days Dec–Mar (Wednesdays, Dec 2026–Mar 2027); cancelled in rough seas")],
        tip=T("時刻・料金・定休日はマリンパル呼子の公式サイト、七ツ釜の説明は唐津観光協会の案内で確かめました。",
              "Times, fares and closing days from Marine Pal Yobuko’s website; the description of Nanatsugama from the Karatsu Tourism Association.")),

    kawataro=dict(
        name=T("河太郎（かわたろう）呼子店のいかの活き造り", "Squid ikizukuri at Kawataro, Yobuko"), kind=T("いか料理の店（お昼）", "Squid restaurant (lunch)"),
        caution=T("現金のみ・予約なし。平日は最終入店15:30", "Cash only, no bookings. Weekdays: last entry 15:30"),
        blurb=T("呼子名物の「いかの活き造り」が食べられるお店です。透き通ったイカは、甘くてコリコリ。",
                "The place to try Yobuko’s famous ika no ikizukuri, live squid sashimi. The translucent squid is sweet and crunchy."),
        lat=33.546714, lng=129.891346,
        body=T("食べ終わったあとのゲソなどは天ぷらにしてもらえて、これもおいしいです。窓からは呼子の港と呼子大橋が見えます。とても人気なので、着いたらまず受付をして順番を待つのがおすすめです。\n\n"
               "・月〜金 11:00〜17:00（ラストオーダー16:00、最終入店15:30）、土日祝 10:00〜19:00（ラストオーダー18:00、最終入店17:30）。仕入れや予約の状況で、最終入店が早まることがあります。\n"
               "・休みはお盆と年末年始。支払いは現金だけ（クレジットカード不可）。予約は基本的に受け付けていません。\n"
               "・天気によって、イカが入らない日もあります（公式サイト）。待ち時間は店の公式X（旧Twitter）で知らせています。\n"
               "・「いか活造り定食」は、活き造りに玄界灘の魚、名物のしゅうまい、吸い物、小鉢がつく定食です。\n"
               "・バス停「呼子」から歩いて17分（公式サイト）。写真は2024年9月。",
               "Afterwards, the tentacles and the rest are made into tempura, which is delicious too. From the window you can see Yobuko harbour and Yobuko Bridge. It’s very popular, so put your name down as soon as you arrive and wait for your turn.\n\n"
               "• Mon–Fri 11:00–17:00 (last order 16:00, last entry 15:30); weekends and holidays 10:00–19:00 (last order 18:00, last entry 17:30). Last entry can come earlier depending on stock and bookings.\n"
               "• Closed during Obon and New Year. Cash only (no credit cards). As a rule they don’t take bookings.\n"
               "• On some days bad weather means no squid comes in (official site). Waiting times are posted on the restaurant’s X (Twitter) account.\n"
               "• The ika ikizukuri set comes with Genkai Sea fish, the house shumai dumplings, soup and small side dishes.\n"
               "• 17 minutes’ walk from the Yobuko bus stop (official site). Photos from September 2024."),
        gmaps=[gm("河太郎 呼子店", "Kawataro Yobuko", 33.546714, 129.891346, "河太郎 呼子店")],
        links=[link("official", "河太郎 呼子店", "Kawataro Yobuko (Japanese)", U["kawataro"])],
        rows=[row("hours", "月〜金 11:00〜17:00（最終入店15:30）、土日祝 10:00〜19:00（最終入店17:30）", "Mon–Fri 11:00–17:00 (last entry 15:30); weekends/holidays 10:00–19:00 (last entry 17:30)"),
              row("closed", "お盆・年末年始（12月30日〜1月4日）", "Obon and New Year (30 Dec–4 Jan)")],
        cash=True,
        tip=T("営業時間・休み・支払いは河太郎の公式サイトで確かめました。定食の値段は公式サイトに載っていなかったので書いていません。",
              "Hours, closing days and payment from Kawataro’s website. Set prices are not listed there, so they are not given here.")),

    kabeshima=dict(
        name=T("呼子大橋と風の見える丘公園", "Yobuko Bridge and Kaze-no-Mieru-Oka Park"), kind=T("展望の公園（加部島）", "Hilltop viewpoint (Kabeshima)"),
        caution=T("呼子から歩いて片道40分ほど。建物は火曜休み", "About 40 min on foot each way. Building closed Tuesdays"),
        blurb=T("呼子大橋を渡った先の加部島（かべしま）にある、丘の上の公園です。呼子大橋と青い海を見下ろす景色が本当にきれいです。",
                "A hilltop park on Kabeshima island, just across Yobuko Bridge. The view down over the bridge and the blue sea is beautiful."),
        lat=33.549496, lng=129.881552,
        body=T("売店では、加部島の甘夏を使ったシャーベットも売っていました（写真は2024年9月）。\n\n"
               "・入場無料。建物は9:00〜17:00、火曜と年末年始は休み（唐津観光協会）。\n"
               "・行き方：加部島へ行くバスは夕方の1本だけ（呼子18:07発）なので使えません。呼子のバス停から歩いて40分ほど（約3.2km、乗換案内の徒歩ルート。呼子大橋を渡ります。橋に歩道があるかは要確認）。往復で1時間半はみておきます。\n"
               "・歩くのが大変なら、河太郎の窓や港からも呼子大橋が見えます。",
               "The little shop there was selling sherbet made with Kabeshima’s amanatsu oranges (photos from September 2024).\n\n"
               "• Free. The building is open 9:00–17:00, closed Tuesdays and over New Year (Karatsu Tourism Association).\n"
               "• Getting there: the only bus to Kabeshima leaves Yobuko at 18:07, so it’s no use. On foot it is about 40 minutes from the Yobuko bus stop (about 3.2 km by a route planner’s walking route, across Yobuko Bridge; whether the bridge has a footpath is unconfirmed). Allow an hour and a half there and back.\n"
               "• If that’s too far, you can see Yobuko Bridge from Kawataro’s windows and from the harbour."),
        gmaps=[gm("風の見える丘公園", "Kaze-no-Mieru-Oka Park", 33.549496, 129.881552, "風の見える丘公園")],
        links=[link("info", "風の見える丘公園（唐津観光協会）", "Kaze-no-Mieru-Oka Park (Karatsu Tourism Association)", U["kk_kaze"]),
               link("info", "呼子大橋（唐津観光協会）", "Yobuko Bridge (Karatsu Tourism Association)", U["kk_bridge"])],
        rows=[row("hours", "建物 9:00〜17:00（入場無料）", "Building 9:00–17:00 (free)"),
              row("closed", "火曜・年末年始", "Tuesdays; New Year")],
        tip=T("時間・休みは唐津観光協会、歩く時間とバスは乗換案内で確かめました。", "Hours from the Karatsu Tourism Association; walking time and buses from a route planner.")),

    hikiyama=dict(
        name=T("唐津市曳山（ひきやま）展示場", "Karatsu Hikiyama float hall"), kind=T("展示（唐津くんちの曳山）", "Exhibition (Karatsu Kunchi floats)"),
        caution=T("最終入館16:40。11月3・4日は休み", "Last entry 16:40. Closed 3–4 November"),
        blurb=T("11月の唐津くんちで町を回る14台の曳山を、まとめて間近に見られます。赤い鯛、獅子、兜。",
                "See all 14 floats from the November Karatsu Kunchi festival up close: a red sea bream, lions, samurai helmets."),
        lat=33.445959, lng=129.969919,
        body=T("・唐津くんち（毎年11月2〜4日、唐津神社の秋のお祭り）で使う14台の曳山を並べています。工芸品としても見ごたえがあり、県の文化財に指定されています（唐津観光協会）。\n"
               "・展示場の建て替えのため、2021年10月から唐津駅前のふるさと会館アルピノの中で公開しています（唐津観光協会）。唐津駅から歩いて5分。\n"
               "・9:00〜17:00（最終入館16:40）、一般310円・小中学生150円、12月29〜31日休み（唐津市の公式サイト）。くんちの曳山巡行がある11月3・4日も休みです（唐津観光協会）。\n"
               "・写真は Wikimedia Commons（今の展示場）。",
               "• The 14 floats used in Karatsu Kunchi (2–4 November every year, the autumn festival of Karatsu Shrine) stand side by side. Prized as works of craft, they are designated cultural properties of the prefecture (Karatsu Tourism Association).\n"
               "• While the hall is being rebuilt, they have been shown since October 2021 inside the Furusato Kaikan Arpino building in front of Karatsu Station (Karatsu Tourism Association), 5 minutes’ walk from the station.\n"
               "• 9:00–17:00 (last entry 16:40), ¥310, children ¥150, closed 29–31 December (City of Karatsu). Also closed on 3–4 November, when the floats are out in the streets (Karatsu Tourism Association).\n"
               "• Photos from Wikimedia Commons (the current hall)."),
        gmaps=[gm("曳山展示場（ふるさと会館アルピノ）", "Hikiyama float hall (Arpino)", 33.445959, 129.969919, "唐津市曳山展示場")],
        links=[link("official", "曳山展示場（唐津市）", "Hikiyama float hall (City of Karatsu, Japanese)", U["hikiyama"]),
               link("info", "曳山展示場（唐津観光協会）", "Hikiyama float hall (Karatsu Tourism Association)", U["kk_hikiyama"])],
        rows=[row("hours", "9:00〜17:00（最終入館16:40）", "9:00–17:00 (last entry 16:40)"),
              row("fee", "一般310円、小中学生150円", "¥310; children ¥150"),
              row("closed", "12月29〜31日、11月3・4日", "29–31 Dec; 3–4 Nov")],
        tip=T("時間・料金は唐津市の公式サイト（2025年7月11日更新）、仮の展示場と11月の休みは唐津観光協会の案内で確かめました。",
              "Hours and fees from the City of Karatsu (updated 11 Jul 2025); the temporary hall and November closing from the Karatsu Tourism Association.")),

    bank=dict(
        name=T("旧唐津銀行", "Former Karatsu Bank"), kind=T("明治の銀行建築（無料）", "Meiji-era bank building (free)"),
        blurb=T("唐津出身の建築家・辰野金吾（たつのきんご、東京駅を設計した人）が監修した、赤レンガの銀行建築です。",
                "A red-brick bank building supervised by Karatsu-born architect Tatsuno Kingo, who designed Tokyo Station."),
        lat=33.448711, lng=129.971121,
        body=T("中に入ると、吹き抜けの営業室など、明治の終わりの華やかな空間が残っています。竹屋や松露饅頭のお店からも歩いてすぐです。\n\n"
               "・1912年（明治45年）完成、佐賀県の重要文化財。9:00〜18:00、無料、12月29〜31日休み（唐津観光協会）。\n"
               "・松露饅頭（しょうろまんじゅう）は、虹の松原に生えるきのこ「松露」に見立てた小さな丸い焼き菓子。大原老舗の本店がすぐ近く（9:00〜19:00、1月1・2日休み。唐津観光協会）。\n"
               "・写真は2022年9月と2023年8月（5枚目は大原老舗の店先、2024年9月）。",
               "Inside you can see the elegant late-Meiji interiors, like the open banking hall. It’s a short walk from Takeya and the shoro manju shop.\n\n"
               "• Completed in 1912; an Important Cultural Property of Saga Prefecture. 9:00–18:00, free, closed 29–31 December (Karatsu Tourism Association).\n"
               "• Shoro manju are small round cakes shaped like the shoro mushroom that grows in Niji-no-Matsubara. Ohara Roho’s main shop is close by (9:00–19:00, closed 1–2 January, per the Karatsu Tourism Association).\n"
               "• Photos from September 2022 and August 2023 (photo 5: Ohara Roho’s shop, September 2024)."),
        gmaps=[gm("旧唐津銀行", "Former Karatsu Bank", 33.448711, 129.971121, "旧唐津銀行")],
        links=[link("official", "旧唐津銀行", "Former Karatsu Bank (Japanese)", U["bank"]),
               link("info", "旧唐津銀行本店（唐津観光協会）", "Former Karatsu Bank (Karatsu Tourism Association)", U["kk_bank"]),
               link("info", "大原老舗（唐津観光協会）", "Ohara Roho (Karatsu Tourism Association)", U["kk_ohara"])],
        rows=[row("hours", "9:00〜18:00（無料）", "9:00–18:00 (free)"),
              row("closed", "12月29〜31日", "29–31 Dec")],
        tip=T("時間・休みは唐津観光協会の案内で確かめました。", "Hours from the Karatsu Tourism Association.")),

    jinja=dict(
        name=T("唐津神社と城下町", "Karatsu Shrine and the old town"), kind=T("神社・町歩き", "Shrine and old streets"),
        blurb=T("11月の「唐津くんち」で知られる神社。白い大鳥居の先に朱塗りの玉垣。まわりには昔ながらの町並みが残ります。",
                "The shrine behind the Karatsu Kunchi festival in November: a white torii, then red-lacquered fences. Old streets surround it."),
        lat=33.452179, lng=129.96959,
        body=T("巨大な曳山が町を練り歩くお祭りの時期は、唐津がとてもにぎやかになります。神社のまわりは昔ながらの町並みが残っていて、のんびり散歩するのが楽しいエリアです。\n\n"
               "・境内は無料（唐津観光協会の案内では9:00〜17:00）。\n"
               "・呉服町（ごふくまち）の「五福の縁結び通り」には唐津焼の店、京町には川島豆腐店。町田川沿いは朝の散歩にも。\n"
               "・炭鉱で財をなした高取伊好（たかとりこれよし）の屋敷・旧高取邸（国の重要文化財）は、神社から歩いて5分ほど。9:30〜17:00（入館16:30まで）、一般520円、月曜休み（唐津観光協会）。\n"
               "・写真は2023年8月と2024年9月。",
               "When the giant floats are pulled through the streets at festival time, the whole town comes alive. The streets around the shrine still have an old-town feel and are nice for a slow walk.\n\n"
               "• The grounds are free (9:00–17:00 according to the Karatsu Tourism Association).\n"
               "• Gofukumachi’s “Gofuku no Enmusubi” street has Karatsu-ware shops; Kyomachi has the Kawashima tofu shop. The Machida River is lovely for a morning walk.\n"
               "• The former Takatori residence, home of a coal-mining magnate and a national Important Cultural Property, is about 5 minutes’ walk away: 9:30–17:00 (last entry 16:30), ¥520, closed Mondays (Karatsu Tourism Association).\n"
               "• Photos from August 2023 and September 2024."),
        gmaps=[gm("唐津神社", "Karatsu Shrine", 33.452179, 129.96959, "唐津神社"),
               gm("旧高取邸", "Former Takatori residence", 33.454335, 129.97216, "旧高取邸")],
        links=[link("official", "唐津神社", "Karatsu Shrine (Japanese)", U["jinja"]),
               link("info", "唐津神社（唐津観光協会）", "Karatsu Shrine (Karatsu Tourism Association)", U["kk_jinja"]),
               link("info", "旧高取邸（唐津観光協会）", "Former Takatori residence (Karatsu Tourism Association)", U["kk_takatori"])],
        rows=[row("fee", "境内は無料", "Grounds free")],
        tip=T("唐津神社と旧高取邸は唐津観光協会の案内で確かめました。", "Shrine and Takatori residence details from the Karatsu Tourism Association.")),

    castle=dict(
        name=T("唐津城と舞鶴公園", "Karatsu Castle and Maizuru Park"), kind=T("城（天守は博物館と展望台）", "Castle (museum and lookout)"),
        caution=T("最終入館16:40。天守の中は階段だけ", "Last entry 16:40. Stairs only inside the keep"),
        blurb=T("海に突き出た小さな山の上に建つお城です。天守閣の上からは、唐津湾と虹の松原を一望できます。",
                "A castle standing on a small hill that juts out into the sea. From the top of the keep you can see all of Karatsu Bay and the Niji-no-Matsubara pine forest."),
        lat=33.45686, lng=129.9766,
        body=T("城のまわりの舞鶴公園や、川をはさんで見る城の姿もきれいです。\n\n"
               "・1602年から7年かけて築かれた城。今の天守は1966年（昭和41年）に建てられ、中は唐津の歴史と唐津焼の博物館、5階が展望フロアです（公式サイト）。\n"
               "・9:00〜17:00（入館は16:40まで。季節で変わることあり）、一般500円・小中学生250円、12月29〜31日休み。坂の下から本丸へのエレベーターは片道100円（小中学生50円、未就学児と70歳以上は無料）。以上、唐津観光協会の案内。\n"
               "・天守の中は階段だけです。桜は3月下旬、藤は4月下旬〜5月上旬（公式サイト）。\n"
               "・唐津神社から歩いて15分ほど。唐津駅・大手口からは昭和バス「からワンライン」で唐津城入口まで10分ほど。\n"
               "・城の下の東城内からは、宝当（ほうとう）神社のある高島への定期船も出ています（公式サイトのアクセスのページに時刻）。\n"
               "・写真は2022年9月・2023年8月。",
               "The park around the castle, and the view of the castle from across the river, are lovely too.\n\n"
               "• Built over seven years from 1602. The present keep dates from 1966 and holds a museum of Karatsu’s history and Karatsu ware, with a lookout floor on the 5th floor (official site).\n"
               "• 9:00–17:00 (last entry 16:40; can vary by season), ¥500, children ¥250, closed 29–31 December. The lift from the foot of the hill to the top is ¥100 one way (children ¥50; free for under-6s and over-70s). All per the Karatsu Tourism Association.\n"
               "• Inside the keep there are only stairs. Cherry blossom in late March, wisteria from late April to early May (official site).\n"
               "• About 15 minutes’ walk from Karatsu Shrine, or 10 minutes by Showa’s Karawan Line bus from the station or Otemachi to Karatsu-jo-iriguchi.\n"
               "• Below the castle, ferries leave Higashi-Jonai for Takashima island and its Hoto Shrine (times on the castle website’s access page).\n"
               "• Photos from September 2022 and August 2023."),
        gmaps=[gm("唐津城", "Karatsu Castle", 33.45686, 129.9766, "唐津城")],
        links=[link("official", "唐津城（公式）", "Karatsu Castle (official, Japanese)", U["castle"]),
               link("info", "アクセス・高島行き定期船", "Access and Takashima ferry (Japanese)", U["castle_access"]),
               link("info", "唐津城（唐津観光協会）", "Karatsu Castle (Karatsu Tourism Association)", U["kk_castle"], U["kk_en"])],
        rows=[row("hours", "9:00〜17:00（入館16:40まで）", "9:00–17:00 (last entry 16:40)"),
              row("fee", "一般500円、小中学生250円。エレベーター片道100円", "¥500; children ¥250. Lift ¥100 one way"),
              row("closed", "12月29〜31日", "29–31 Dec")],
        tip=T("時間・料金は唐津観光協会、城の説明と行き方は唐津城の公式サイトで確かめました。",
              "Hours and fees from the Karatsu Tourism Association; history and access from the castle’s website.")),

    niji=dict(
        name=T("虹の松原（にじのまつばら）", "Niji-no-Matsubara pine grove"), kind=T("松林と浜（自由に散策）", "Pine forest and beach (free)"),
        blurb=T("唐津湾に沿って、黒松の林が長く続く日本三大松原のひとつです。",
                "One of Japan’s three great pine groves: a long forest of black pines running along Karatsu Bay."),
        lat=33.4487, lng=129.9910,
        body=T("松林の中の道を歩いたり、海辺を歩いたり。電車からも松林の中を走る景色が見られます。\n\n"
               "・唐津城から松浦橋（まつうらばし）を渡って東唐津側の浜まで、歩いて25分ほど。浜から東唐津駅までは歩いて20分ほど。\n"
               "・冬は日が短く、福岡の日の入りは12月なら17時10分ごろ（6月は19時半ごろ。国立天文台）。暗くなる前に浜へ。\n"
               "・唐津城の天守からも、東に長く続く松林が見えます（1枚目）。\n"
               "・写真は2022年9月。",
               "Walk the paths through the pines or along the shore. Even from the train you can see the pines rushing past.\n\n"
               "• From Karatsu Castle, cross Matsuura Bridge to the beach on the Higashi-Karatsu side: about 25 minutes on foot. From the beach to Higashi-Karatsu Station is about 20 minutes.\n"
               "• Winter days are short: sunset in Fukuoka is about 17:10 in December (about 19:30 in June; National Astronomical Observatory). Reach the beach before dark.\n"
               "• From the top of Karatsu Castle you can also see the pines stretching away to the east (photo 1).\n"
               "• Photos from September 2022."),
        gmaps=[gm("虹の松原（東唐津側の浜）", "Niji-no-Matsubara (Higashi-Karatsu beach)", 33.4487, 129.9910, "虹の松原 東唐津"),
               gm("JR東唐津駅", "JR Higashi-Karatsu Station", 33.439405, 129.996848, "JR東唐津駅")],
        links=[link("info", "虹の松原（唐津観光協会）", "Niji-no-Matsubara (Karatsu Tourism Association)", U["kk_niji"])],
        rows=[row("hours", "自由に散策できます", "Open any time")],
        tip=T("歩く時間は地図上の道のりから、日の入りは国立天文台の暦で確かめました。", "Walking times from map distances; sunset times from the National Astronomical Observatory.")),

    takeya=dict(
        name=T("うなぎ 竹屋（たけや）", "Takeya eel restaurant"), kind=T("うなぎの店（早めの晩ごはん）", "Eel restaurant (early dinner)"),
        caution=T("水・木曜休み。17時からは予約のみ", "Closed Wed and Thu. Bookings only from 17:00"),
        blurb=T("唐津に来たら寄ってほしい、うなぎのお店です。古い木造3階建ての建物で、うな丼をいただきます。",
                "An eel restaurant I recommend to anyone visiting Karatsu. You eat your unadon inside an old three-storey wooden building."),
        lat=33.44844, lng=129.96999,
        body=T("香ばしく焼けたうなぎがたっぷりのった一杯は、大満足です。人気店なので、時間に余裕をもって行ってください。\n\n"
               "・明治創業。建物は大正12年の木造3階建てで、国の登録有形文化財（唐津観光協会）。\n"
               "・11:30〜19:00（オーダーストップ18:30）。17:00からは予約の人だけなので、予約しない日は16時台に入ります。休みは水曜と木曜、1月1〜3日、8月15日。\n"
               "・唐津観光協会の案内では、うなぎ定食3,070円から、うなぎ丼（肝吸い付き）2,910円から（いつの値段かは書かれていません。要確認）。**現金のみ**です。\n"
               "・予約は電話（0955-73-3244、日本語）。大手口バスセンターから歩いて3分。\n"
               "・写真は2022年9月・2023年8月・2025年3月。",
               "The bowl is generously topped with fragrant grilled eel, and it’s completely satisfying. It’s popular, so give yourself some extra time.\n\n"
               "• Founded in the Meiji era. The three-storey wooden building dates from 1923 and is a registered tangible cultural property (Karatsu Tourism Association).\n"
               "• 11:30–19:00 (last order 18:30). From 17:00 it is bookings only, so without a booking go in before 17:00. Closed Wednesdays and Thursdays, 1–3 January and 15 August.\n"
               "• The tourism association lists an eel set from ¥3,070 and unadon with liver soup from ¥2,910 (undated; please check). Cash only.\n"
               "• Bookings by phone (0955-73-3244, Japanese). Three minutes’ walk from Otemachi Bus Centre.\n"
               "• Photos from September 2022, August 2023 and March 2025."),
        gmaps=[gm("うなぎ 竹屋", "Takeya", 33.44844, 129.96999, "竹屋 うなぎ 唐津")],
        links=[link("info", "うなぎ 竹屋（唐津観光協会）", "Takeya (Karatsu Tourism Association)", U["kk_takeya"])],
        rows=[row("hours", "11:30〜19:00（17:00からは予約のみ）", "11:30–19:00 (bookings only from 17:00)"),
              row("closed", "水曜・木曜、1月1〜3日、8月15日", "Wed, Thu, 1–3 Jan, 15 Aug"),
              row("pay", "現金のみ", "Cash only")],
        tip=T("時間・休みは唐津観光協会の案内で確かめました（店の公式サイトはありません）。現金のみは、実際に行ったときのことです（2026年11月に確認）。", "Hours from the Karatsu Tourism Association (the restaurant has no website). Cash only is from my own visit (confirmed November 2026).")),

    karae=dict(
        name=T("KARAE TABLE（カラエ テーブル）", "KARAE TABLE café"), kind=T("カフェ（唐津駅前）", "Café (by Karatsu Station)"),
        caution=T("ラストオーダー17:00", "Last order 17:00"),
        blurb=T("唐津駅前の「KARAE（からえ）」という建物の1階のカフェです。ひと休みにぴったりです。",
                "A café on the ground floor of KARAE, a building by Karatsu Station. A nice place for a break."),
        lat=33.44717, lng=129.96899,
        body=T("コーヒーフロートや夏のかき氷が好きです。同じ建物には唐津焼の器を見られるコーナーもあります。\n\n"
               "・7:30〜18:00（ラストオーダー17:00）。同じ建物の唐津焼のギャラリー「GALLERY唐重」とKARAE SHOPは10:00〜18:00（HOTEL KARAEの公式サイト）。休みの日は要確認。\n"
               "・唐津駅北口から歩いて2分。竹屋が休みの水曜・木曜は、ここで軽く食べて早めに福岡へ戻るのも手です。\n"
               "・写真は2023年8月と2024年9月。",
               "I love their coffee float and, in summer, the kakigori shaved ice. The same building also has a corner where you can see Karatsu-ware pottery.\n\n"
               "• 7:30–18:00 (last order 17:00). The Karatsu-ware gallery and KARAE SHOP in the same building are open 10:00–18:00 (HOTEL KARAE website). Closing days: please check.\n"
               "• Two minutes from the north exit of Karatsu Station. On Wednesdays and Thursdays, when Takeya is closed, eat something light here and head back to Fukuoka early.\n"
               "• Photos from August 2023 and September 2024."),
        gmaps=[gm("KARAE（KARAE TABLE）", "KARAE (KARAE TABLE)", 33.44717, 129.96899, "KARAE TABLE 唐津")],
        links=[link("official", "HOTEL KARAE（KARAEの施設と時間）", "HOTEL KARAE (facilities and hours, Japanese)", U["karae"])],
        rows=[row("hours", "7:30〜18:00（ラストオーダー17:00）", "7:30–18:00 (last order 17:00)")],
        tip=T("時間はHOTEL KARAEの公式サイトで確かめました。", "Hours from the HOTEL KARAE website.")),

    kaeri=dict(
        name=T("唐津駅から福岡へ（夜は中洲・天神）", "Back to Fukuoka from Karatsu (evening in Nakasu and Tenjin)"), kind=T("駅", "Station"),
        blurb=T("唐津から博多まで1時間20〜30分。福岡に戻ったら、川沿いの屋台で2軒目を。",
                "Karatsu to Hakata takes 1 hr 20–30 min. Back in Fukuoka, try a riverside yatai food stall."),
        lat=33.446272, lng=129.967750,
        body=T("・唐津→博多（乗り換えなし、または筑前前原で乗り換え）：平日は17:57→19:21、18:20→19:55、18:44→20:17、19:20→20:52。土日祝は17:46→19:10、18:20→19:44、18:41→20:12、19:12→20:39。1,290円。\n"
               "・最終は唐津22:01発（博多23:23着、土日祝は23:27着）。\n"
               "・天神・中洲で降りるなら、同じ電車でそのまま行けます。中洲の那珂川沿いの屋台は18時ごろから（雨の日や定休日は休むこともあります）。福岡のページに屋台の案内があります。",
               "• Karatsu → Hakata (direct, or change at Chikuzen-Maebaru): weekdays 17:57→19:21, 18:20→19:55, 18:44→20:17, 19:20→20:52; weekends and holidays 17:46→19:10, 18:20→19:44, 18:41→20:12, 19:12→20:39. ¥1,290.\n"
               "• The last train leaves Karatsu at 22:01 (Hakata 23:23; 23:27 at weekends).\n"
               "• The same train continues to Tenjin and Nakasu-Kawabata. The yatai stalls along the Naka River in Nakasu open from around 18:00 (some close on rainy days or their days off). The Fukuoka page has more on the yatai."),
        gmaps=[gm("JR唐津駅", "JR Karatsu Station", 33.446272, 129.967750, "JR唐津駅"),
               gm("中洲の屋台（那珂川沿い）", "Nakasu yatai (Naka River)", 33.591393, 130.407063, "中洲 屋台")],
        links=[JR, link("info", "福岡のページ（中洲の屋台）", "Fukuoka page (Nakasu yatai)", U["fukuoka"])],
        rows=[row("train", "平日 17:57→博多19:21、18:20→19:55。土日祝 17:46→19:10、18:20→19:44。最終22:01", "Weekdays 17:57→Hakata 19:21, 18:20→19:55. Weekends 17:46→19:10, 18:20→19:44. Last 22:01"),
              row("fee", "唐津→博多 1,290円", "Karatsu → Hakata ¥1,290")],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）・6日（日）のダイヤを確かめました。", "Times from a route planner for 3, 5 and 6 December 2026.")),
)

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
AFTERNOON = dict(
    hikiyama=dict(
        pre=T("大手口に13:05に着ける日（土日祝の早めのコースなど）に。大手口バスセンターから歩いて7分、最終入館16:40。14:05に着く日は、唐津神社の代わりに入れると時間が合います。",
              "For days you’re back at Otemachi by 13:05 (e.g. the early course at weekends): 7 minutes’ walk, last entry 16:40. If you arrive at 14:05, swap it for Karatsu Shrine."),
        time=(VIS, "13:15〜13:50（選んだとき）", "13:15–13:50 (if chosen)")),
    bank=dict(
        pre=T("呼子13:35発のバスで大手口14:05着。旧唐津銀行は歩いて3分です。", "The 13:35 bus from Yobuko reaches Otemachi at 14:05; the old bank is 3 minutes’ walk."),
        time=(VIS, "14:10〜14:30", "14:10–14:30")),
    jinja=dict(
        pre=T("銀行から歩いて7分。神社のあとは呉服町のあたりを歩いて、城へ。", "Seven minutes’ walk from the bank. Afterwards, wander through Gofukumachi towards the castle."),
        time=(VIS, "14:40〜15:05", "14:40–15:05")),
    castle=dict(
        pre=T("神社から歩いて15分ほど。坂の下のエレベーター（片道100円）で本丸へ上がれます。最終入館16:40。", "About 15 minutes’ walk from the shrine; the lift (¥100) takes you up the hill. Last entry 16:40."),
        time=(VIS, "15:20〜16:20", "15:20–16:20")),
    niji=dict(
        pre=T("竹屋に行かない日の夕方に。城から松浦橋を渡って浜まで歩いて25分ほど。帰りは東唐津駅から（平日17:35・18:02発、土日祝17:51・18:25発）。",
              "For an evening without Takeya. From the castle, cross Matsuura Bridge to the beach (about 25 minutes). Go home from Higashi-Karatsu Station (weekdays 17:35 or 18:02, weekends 17:51 or 18:25)."),
        time=(VIS, "16:45〜17:20（選んだとき）", "16:45–17:20 (if chosen)")),
    takeya=dict(
        pre=T("城から歩いて15分。17時からは予約だけなので、16時台に入ります。水・木曜は休み。", "Fifteen minutes’ walk from the castle. From 17:00 it’s bookings only, so arrive before then. Closed Wednesdays and Thursdays."),
        time=(VIS, "16:35〜17:35", "16:35–17:35")),
    karae=dict(
        pre=T("水・木曜で竹屋が休みの日や、甘いものでひと休みしたい日に。ラストオーダー17:00。", "For Wednesdays and Thursdays when Takeya is closed, or for a sweet break. Last order 17:00."),
        time=(VIS, "16:30〜17:15（選んだとき）", "16:30–17:15 (if chosen)")),
    kaeri=dict(
        pre=T("竹屋から唐津駅まで歩いて6分。平日は17:57発（博多19:21着）、土日祝は17:46発（19:10着）か18:20発（19:44着）。",
              "Six minutes’ walk from Takeya to the station. Weekdays: the 17:57 (Hakata 19:21). Weekends: the 17:46 (19:10) or 18:20 (19:44)."),
        time=(DEP, "平日17:57・土日祝18:20（博多19:21・19:44着）", "Weekdays 17:57, weekends 18:20 (Hakata 19:21 / 19:44)")),
)

LATE = dict(
    file="karatsu.json", course="late",
    order=["hakata", "eki", "asaichi", "kawataro", "ikamaru", "kabeshima", "hikiyama", "bank", "jinja", "castle", "niji", "takeya", "karae", "kaeri"],
    default=["asaichi", "kawataro", "bank", "jinja", "castle", "takeya"],
    spots=dict(
        hakata=dict(
            pre=T("9時ごろに出て、呼子でイカの活き造り、午後は唐津の町と城、夕方はうなぎ。平日は博多8:47発（天神8:54）の西唐津行きで、乗り換えなしで唐津10:18着。土日祝は博多8:44発（天神8:50）、筑前前原で乗り換えて唐津10:15着。平日は博多9:10発の快速（天神9:16）でも唐津10:29に着きますが、バスまで7分しかありません。",
                  "Leave around 9 for squid ikizukuri in Yobuko, the town and castle of Karatsu in the afternoon, and eel before heading back. Weekdays: the 8:47 from Hakata (Tenjin 8:54) for Nishi-Karatsu runs through to Karatsu, arriving 10:18. Weekends and holidays: the 8:44 from Hakata (Tenjin 8:50), changing at Chikuzen-Maebaru, arrives 10:15. On weekdays the 9:10 rapid (Tenjin 9:16) reaches Karatsu at 10:29, but leaves only 7 minutes for the bus."),
            time=(DEP, "博多8:47（土日祝8:44）", "Hakata 8:47 (weekends 8:44)")),
        eki=dict(
            pre=T("唐津駅から大手口バスセンターまで歩いて7分。10:40発の呼子行きで、呼子11:10着（毎日同じ時刻）。同じバスは唐津駅前のバス停を10:36ごろに出ます。",
                  "Walk 7 minutes from Karatsu Station to Otemachi Bus Centre for the 10:40 to Yobuko (11:10; same time every day). The same bus calls at the station stop at about 10:36."),
            time=(MOV, "大手口10:40 → 呼子11:10", "Otemachi 10:40 → Yobuko 11:10")),
        asaichi=dict(
            pre=T("朝市は12:00まで。バスを降りたら、まず通りをひと回り。早い時間の朝市を歩きたい人は「早めに出発」のコースへ。",
                  "The market runs until 12:00, so walk the street as soon as you’re off the bus. For the market at its busiest, use the early course."),
            time=(VIS, "11:10〜11:35", "11:10–11:35")),
        kawataro=dict(
            pre=T("朝市から港沿いに北へ歩いて17分ほど。平日は11:00に開いていて、昼どきは待つことがあります。土日祝は10:00から開いていて、昼はもっと混みます。帰りは13:35のバスに乗れるように、13:10ごろ店を出て呼子のバス停へ歩きます（17分）。",
                  "About 17 minutes’ walk north along the harbour. On weekdays it opens at 11:00 and you may wait at lunchtime; at weekends it opens at 10:00 and lunch is busier still. Leave about 13:10 to walk back (17 minutes) for the 13:35 bus."),
            time=(VIS, "11:55〜13:10", "11:55–13:10")),
        ikamaru=dict(
            pre=T("乗るなら、河太郎のあと13:30の便（〜14:10）。そのときは14:35のバスで唐津15:05着になるので、唐津では銀行と神社を外して、城（最終入館16:40）と竹屋へ。",
                  "If you go, take the 13:30 sailing after lunch (back 14:10). You then catch the 14:35 bus (Karatsu 15:05), so skip the bank and shrine and go to the castle (last entry 16:40) and Takeya."),
            notices=[N_IKAMARU_WED],
            time=(VIS, "13:30〜14:10（選んだとき）", "13:30–14:10 (if chosen)")),
        kabeshima=dict(
            pre=T("行くなら、河太郎のあと呼子大橋を歩いて渡ります。帰りは呼子のバス停まで歩いて40分ほど、15:35のバスで大手口16:05着。唐津では竹屋（17時前）だけになります。",
                  "If you go, walk across Yobuko Bridge after lunch. It’s about 40 minutes back to the Yobuko bus stop for the 15:35 bus (Otemachi 16:05), which leaves time only for Takeya (before 17:00)."),
            time=(VIS, "13:10〜15:00（選んだとき）", "13:10–15:00 (if chosen)")),
        **AFTERNOON,
    ),
)

EARLY = dict(
    file="karatsu-early.json", course="early",
    order=["hakata", "eki", "asaichi", "ikamaru", "kawataro", "kabeshima", "hikiyama", "bank", "jinja", "castle", "niji", "takeya", "karae", "kaeri"],
    default=["asaichi", "ikamaru", "kawataro", "bank", "jinja", "castle", "takeya"],
    spots=dict(
        hakata=dict(
            pre=T("朝市が開いている朝のうちに呼子へ。平日は博多7:01発（天神7:07）の西唐津行きで唐津8:25着。土日祝は博多6:52発（天神6:57）で唐津8:25着。どちらも乗り換えなしです。平日は博多7:13発（筑前前原で乗り換え）でも唐津8:35に着きます。",
                  "Reach Yobuko while the morning market is in full swing. Weekdays: the 7:01 from Hakata (Tenjin 7:07) for Nishi-Karatsu arrives 8:25. Weekends and holidays: the 6:52 from Hakata (Tenjin 6:57) arrives 8:25. Both run through without a change. On weekdays the 7:13 from Hakata (change at Chikuzen-Maebaru) arrives 8:35."),
            time=(DEP, "博多7:01（土日祝6:52）", "Hakata 7:01 (weekends 6:52)")),
        eki=dict(
            pre=T("唐津駅から大手口バスセンターまで歩いて7分。8:50発の呼子行きで、呼子9:20着（毎日同じ時刻）。唐津駅前のバス停からなら8:46ごろ発。",
                  "Walk 7 minutes to Otemachi Bus Centre for the 8:50 to Yobuko (9:20; same every day), or catch it at the station stop at about 8:46."),
            time=(MOV, "大手口8:50 → 呼子9:20", "Otemachi 8:50 → Yobuko 9:20")),
        asaichi=dict(
            pre=T("店が出そろっている朝のうちに、通りをゆっくり。中尾家屋敷（8:45から）にも寄れます。土日祝は河太郎が10:00に開くので、9:45ごろ朝市を出て先に河太郎へ。",
                  "Walk the street slowly while the stalls are all out; Nakao House opens at 8:45. At weekends Kawataro opens at 10:00, so leave the market around 9:45 and eat first."),
            time=(VIS, "9:20〜10:15", "9:20–10:15")),
        ikamaru=dict(
            pre=T("平日は河太郎が11:00に開くので、その前に10:30の便で七ツ釜へ（〜11:10）。土日祝は河太郎のあと、11:30か12:30の便に乗ります。",
                  "On weekdays Kawataro opens at 11:00, so take the 10:30 sailing first (back 11:10). At weekends, sail at 11:30 or 12:30 after lunch."),
            notices=[N_IKAMARU_WED],
            time=(VIS, "10:30〜11:10（土日祝は11:30〜12:10）", "10:30–11:10 (weekends 11:30–12:10)")),
        kawataro=dict(
            pre=T("乗り場から港沿いに北へ歩いて20分ほど。昼どきは待つことがあるので、早めの時間に。帰りは呼子のバス停から13:35のバス（歩いて17分。土日祝は遊覧船のあと12:35のバス）。時間が余ったら、呼子大橋が見える港沿いをゆっくり歩いてバス停へ。",
                  "About 20 minutes’ walk north from the pier. You may have to wait at lunchtime, so earlier is better. Walk back to the Yobuko bus stop (17 minutes) for the 13:35 bus (at weekends, the 12:35 after the boat). With time to spare, stroll along the harbour with Yobuko Bridge in view."),
            time=(VIS, "11:30〜12:40（土日祝は10:00〜11:00）", "11:30–12:40 (weekends 10:00–11:00)")),
        kabeshima=dict(
            pre=T("行くなら、河太郎のあと呼子大橋を歩いて渡ります（呼子のバス停から40分ほど）。帰りは14:35のバスで大手口15:05着。唐津では城（最終入館16:40）と竹屋に。",
                  "If you go, walk across Yobuko Bridge after lunch (about 40 minutes from the Yobuko bus stop). Take the 14:35 bus back (Otemachi 15:05) and do the castle (last entry 16:40) and Takeya."),
            time=(VIS, "12:40〜14:15（選んだとき）", "12:40–14:15 (if chosen)")),
        **AFTERNOON,
    ),
)
EARLY["spots"]["bank"] = dict(
    pre=T("呼子13:35発のバスで大手口14:05着（土日祝は12:35発で13:05着。曳山展示場にも寄れます）。旧唐津銀行は歩いて3分です。",
          "The 13:35 bus from Yobuko reaches Otemachi at 14:05 (at weekends the 12:35 arrives 13:05, leaving time for the float hall). The old bank is 3 minutes’ walk."),
    time=(VIS, "14:10〜14:30", "14:10–14:30"))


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


S["hikiyama"]["notices"] = [N_KUNCHI]
S["kawataro"]["notices"] = [N_KAWATARO_NY]
S["jinja"]["notices"] = [N_KUNCHI]

for C in (LATE, EARLY):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in C["order"] if k not in ("hakata", "eki", "kaeri")]
    auto = {str(N["hakata"]): {"always": True}, str(N["eki"]): {"always": True}, str(N["kaeri"]): {"always": True}}
    default = ns(*C["default"])
    first_yobuko = min(N["asaichi"], N["ikamaru"], N["kawataro"])
    sections = [
        {"first": 1, "last": N["eki"], "area": T("福岡 → 唐津", "Fukuoka → Karatsu"),
         "title": T("海沿いの電車で唐津へ、バスで呼子へ", "A seaside train to Karatsu, then the bus to Yobuko")},
        {"first": first_yobuko, "last": N["kabeshima"], "area": T("呼子", "Yobuko"),
         "title": T("朝市といかの活き造り", "The morning market and live squid")},
        {"first": N["hikiyama"], "last": N["niji"], "area": T("唐津", "Karatsu"),
         "title": T("城下町と、海の上の唐津城", "The old town and the castle above the sea")},
        {"first": N["takeya"], "last": N["kaeri"], "area": T("唐津 → 福岡", "Karatsu → Fukuoka"),
         "title": T("うなぎを食べて、福岡の夜へ", "Eel, then back to Fukuoka for the evening")},
    ]
    hints = [
        h("castle", {"any": ns("ikamaru", "kabeshima")} if C is LATE else {"any": ns("kabeshima")},
          "遊覧船か風の見える丘を入れた日は、唐津に着くのが15時台。旧唐津銀行と唐津神社は外して、先に城へ（最終入館16:40）。" if C is LATE else
          "風の見える丘を入れた日は、唐津に15:05着。旧唐津銀行と唐津神社は外して、先に城へ（最終入館16:40）。",
          "With the boat or the hilltop park you reach Karatsu after 15:00. Skip the bank and the shrine and go straight to the castle (last entry 16:40)." if C is LATE else
          "With the hilltop park you reach Karatsu at 15:05. Skip the bank and the shrine and go straight to the castle (last entry 16:40)."),
        h("jinja", {"any": ns("hikiyama")},
          "曳山展示場を入れた日は、唐津神社は鳥居の前だけにして城へ急ぎます（城の最終入館16:40）。",
          "With the float hall added, just look at the shrine gate and hurry on to the castle (last entry 16:40)."),
        h("kaeri", {"any": ns("niji"), "none": ns("takeya")},
          "虹の松原から帰る日は東唐津駅から。平日17:35発（博多18:52着）・18:02発（19:21着）、土日祝17:51発（19:10着）・18:25発（19:44着）。",
          "Coming from the pine grove, take the train from Higashi-Karatsu: weekdays 17:35 (Hakata 18:52) or 18:02 (19:21); weekends 17:51 (19:10) or 18:25 (19:44)."),
        h("karae", {"any": ns("karae"), "none": ns("takeya")},
          "竹屋に行かない日（水・木曜など）は、KARAE TABLEで軽く食べて、福岡の屋台へ向かうのもおすすめです。",
          "Not going to Takeya (e.g. on Wednesdays and Thursdays)? Have something light at KARAE TABLE and save room for the yatai in Fukuoka."),
    ]
    if C is LATE:
        note = "「9時ごろに出発」。博多8:47（土日祝8:44）→唐津→大手口10:40→呼子11:10。朝市→河太郎→呼子13:35→大手口14:05→旧唐津銀行→唐津神社→唐津城→竹屋→唐津17:57（土日祝18:20）。"
    else:
        note = "「早めに出発」。博多7:01（土日祝6:52）→唐津8:25→大手口8:50→呼子9:20。朝市→イカ丸10:30→河太郎11:30（土日祝は河太郎10:00→イカ丸）→呼子13:35（土日祝12:35）→午後は9時ごろのコースと同じ。"
    data = {
        "id": "karatsu", "course": C["course"],
        "_note": "唐津と呼子（福岡から日帰り。karatsu/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（2022-09〜2025-03）と、呼子の朝市・七ツ釜・曳山展示場は Wikimedia Commons（一覧は scripts/karatsu_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_karatsu_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 2, "last": N["kaeri"]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。博多・天神、唐津駅とバス乗り場、帰りの電車は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": "../images/karatsu/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
