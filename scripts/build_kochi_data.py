#!/usr/bin/env python3
"""高知市の1日（高知市内のホテルから）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_kochi_data.py   （そのあと python3 scripts/sync_kochi.py）
- data/routes/kochi.json       … city ＝高知市内で1日（最初に開く）7か所：
    路面電車で高知城 →（日曜は日曜市）→ ひろめ市場でお昼 → はりまや橋 → MY遊バスで桂浜 → 五台山の展望台で夕方 → 明神丸 本店で藁焼きの鰹
- data/routes/kochi-kure.json  … kure ＝久礼（くれ）の市場でお昼 6か所：
    特急で土佐久礼 → 久礼大正町市場でお昼 → 町を歩いて駅へ → 特急で高知に戻って高知城 → ひろめ市場 → 明神丸 本店
- 起点は高知市内のホテル（高知駅〜はりまや橋のあたり）。9時ごろに出る。高知は松山からの日帰りではなく、高知に泊まって回る町として作った（オーナー 2026-11-29）
- どちらも「選んで回る」で開く（最初は時間割どおりの組み合わせが選ばれている）
- 時刻：JR と路面電車は乗換案内の2026年12月3日（木）・5日（土）・6日（日）のダイヤ。JR四国は2027年3月ごろにダイヤ改正があるはずなので、そのあと確かめ直す。
  MY遊バスは公式のチラシ（2026年4月1日からの時刻表）。平日と土日祝で便が違う
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 写真：オーナーの写真は images/kochi/<スポットのid>-<番号>.jpg（写真アプリと四国のページ shikoku/img から。2025-09-12）。
  高知城・はりまや橋の橋・桂浜・五台山は Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/kochi_web_photos.json）。
  オーナーが行った場所（ひろめ市場・明神丸 本店・久礼大正町市場）の文章は四国のページ（shikoku/js/data.js）の一人称を生かしている（行った回数は書かない）
- 日曜市の写真は Commons に使えるもの（ライセンスがはっきりしていて、知らない人の顔が主役でないもの）がなく、高知城とひろめ市場の中で文章で案内している
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "kochi"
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


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/{ID}_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, *ns: [f"{sid}-{i}.jpg" for i in ns]
PHOTOS = dict(
    start=own("start", 1, 2),
    castle=W("castle"),
    hirome=own("hirome", 1, 4, 3, 5, 2, 6, 7),
    harimaya=W("harimaya") + own("harimaya", 1, 2),
    katsura=W("katsura"),
    godai=W("godai"),
    myojin=own("myojin", 1, 2, 3),
    kure=own("kure", 1, 2, 3, 4, 5, 6),
    kurest=own("kurest", 1, 3, 4, 5),
)

D1, D2, D3 = "2026-12-03", "2026-12-05", "2026-12-06"     # 乗換案内で確かめた日：木曜・土曜・日曜
U = dict(
    castle="https://kochipark.jp/kochijyo/",
    guide="https://www.city.kochi.kochi.jp/uploaded/attachment/176169.pdf",
    gairo="https://www.city.kochi.kochi.jp/uploaded/attachment/158885.pdf",
    hirome="https://www.hirome.co.jp/", hirome_access="https://www.hirome.co.jp/access.html", hirome_news="https://www.hirome.co.jp/notice.php",
    mybus="https://www.attaka.or.jp/kanko/kotsu_mybus.php", mybus_pdf="https://www.attaka.or.jp/images/page-image/mybus/chirashi_20260401.pdf",
    tosaden="https://www.tosaden.co.jp/train/annai.php", tosaden_1day="https://www.tosaden.co.jp/train/oneday.php",
    icoca="https://www.jr-shikoku.co.jp/icoca/icoca03-area.html",
    ryoma="https://ryoma-kinenkan.jp/visit/", ryoma_close="https://ryoma-kinenkan.jp/information/2026/04/8.html",
    aq="https://katurahama-aq.jp/", aq_price="https://katurahama-aq.jp/price.html",
    myojin="https://myojinmaru.jp/", myojin_ny="https://myojinmaru.jp/news/671/",
    myojin_vk="https://visitkochijapan.com/en/taste-of-kochi/10235",
    nakatosa="https://www.town.nakatosa.lg.jp/life/detail.php?hdnKey=168",
    kure="https://xn--3iqz5v2uac6ljot32netg.com/", kure_faq="https://xn--3iqz5v2uac6ljot32netg.com/%e3%82%88%e3%81%8f%e3%81%82%e3%82%8b%e3%81%94%e8%b3%aa%e5%95%8fq%ef%bc%86a",
    jr_info="https://www.jr-shikoku.co.jp/info/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s4012.html", sun_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s4006.html",
    niyodo="../niyodo/", shikoku="../shikoku/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("路面電車 高知駅前→高知城前（平日の朝）", q("高知駅前", "高知城前", D1, "09:10"), "9:13→9:27、9:18→9:34。はりまや橋で乗り換え、230円"),
    ("路面電車 高知駅前→高知城前（日曜の朝）", q("高知駅前", "高知城前", D3, "09:10"), "9:13→9:27、9:23→9:42"),
    ("路面電車 高知駅前→高知城前（平日の午後）", q("高知駅前", "高知城前", D1, "15:10"), "15:13→15:29、15:23→15:36"),
    ("高知城（公式）", U["castle"], "天守・懐徳館 9:00〜17:00（最終入館16:30）。18歳以上500円、18歳未満無料。12月26日〜1月1日休み。GW・よさこい祭のころなどは延長することがある"),
    ("高知市観光協会『GUIDE KOCHI』（2026年3月発行、高知市のサイトのPDF）", U["guide"],
     "高知城：天守と追手門がそろう城は全国で3か所、本丸の建物が全部残る唯一の城。日曜市：追手門から東へ約1km、約300店、6:00頃〜14:00頃、1月1・2日と8月10〜12日休み。はりまや橋：からくり時計9:00〜21:00の毎正時。路面電車：市内均一230円。桂浜：龍馬像は昭和3年、像5.3m・台座を含め約13.5m、龍王岬に海津見（わたつみ）神社、高知灯台（1883年）、「桂浜 海のテラス」。五台山：頂上の展望テラス、竹林寺（四国霊場31番）、牧野植物園"),
    ("高知市 街路市の資料（令和6年4月1日現在）", U["gairo"], "日曜市：毎週日曜、4〜9月5:00〜17:00、10〜3月5:30〜16:00（出店・片付けの時間を含む）、約350店・約900m。木曜市（県庁前、6〜16時）、金曜市（愛宕町、6〜14時）、火曜市（上町、6〜16時）"),
    ("ひろめ市場（公式）", U["hirome"], "月〜土10:00〜23:00、日9:00〜23:00（店ごとに違う）。路面電車の大橋通から歩いて2分"),
    ("ひろめ市場 2027年の休館日（2026年10月16日発表）", U["hirome_news"], "2027年1月1日、2月16〜18日、6月9〜10日、10月6〜7日。台風などで臨時休業あり"),
    ("MY遊バス（こうち旅ネット）", U["mybus"], "毎日運行。土日・祝日（元日をのぞく）・4/27〜5/6・8/10〜16・3/20〜31は土日祝ダイヤ。桂浜券は大人1,500円（MY遊バス＋路面電車の高知市内均一区間＋とさでん桂浜線の片道）、五台山券1,000円。前もって買う（とさてらす、はりまや橋サービスセンター、ジョルダンのアプリなど）"),
    ("MY遊バス 時刻表（2026年4月1日からのチラシ）", U["mybus_pdf"],
     "平日：高知駅9:00・10:00・11:25・12:35・14:45・15:45発、はりまや橋は8分後、五台山展望台は24分後、桂浜は52分後。桂浜発10:10・11:20・13:30・14:30・16:00・17:00、五台山展望台は26分後、はりまや橋観光BTは47分後、高知駅は56分後。土日祝は高知駅10:35・13:45・16:30発と桂浜12:30・15:15・17:45発が加わる（17:45発は高知駅の北側のバスターミナルに着く）"),
    ("とさでん交通 電車のご利用方法（2024年11月1日）", U["tosaden"], "運賃は降りるときに払う。現金・ICカード「ですか」・一日乗車券。おつりは出ない。両替は千円札だけ"),
    ("とさでん交通 電車一日乗車券（2024年11月1日）", U["tosaden_1day"], "市内均一区間 大人500円、軌道全線 大人1,000円。市内均一は高知駅前〜はりまや橋〜桟橋通五丁目と曙町東町〜はりまや橋〜介良通。電車の中、はりまや橋サービスセンター、とさてらすなどで買える"),
    ("とさでん交通 特別デザインの一日乗車券（2025年12月16日）", "https://www.tosaden.co.jp/info/dtl.php?ID=2379", "はりまや橋サービスセンターの営業時間 8:00〜19:00（年中無休）"),
    ("JR四国 ICOCAのご利用可能エリア（2024年3月現在）", U["icoca"], "四国でICOCAが使えるのは香川県の高松〜多度津〜観音寺・琴平の区間だけ。高知県の駅は入っていない"),
    ("高知県立坂本龍馬記念館（ご利用案内）", U["ryoma"], "9:00〜17:00（入館16:30ごろまで）、休館日なし。大人500円（企画展のときは900円）、高校生以下無料"),
    ("坂本龍馬記念館 常設展示室の閉室期間", U["ryoma_close"], "2027年1月14日〜21日"),
    ("桂浜水族館（公式）", U["aq_price"], "9:00〜17:00（最終入館16:30）。大人1,200円、小学生600円。トップページでは1月1日休み"),
    ("明神丸 本店（高知県観光コンベンション協会 Visit Kochi）", U["myojin_vk"], "高知市本町1-1-2。17:00〜23:30（ラストオーダー23:00）"),
    ("明神丸 高知エリアの年末年始（公式、2026年11月19日）", U["myojin_ny"], "本店の店休日は毎週月曜（12月28日は特別営業17:00〜23:30）、12月31日は17:00〜21:00。ひろめ市場店は2027年1月1日休み"),
    ("高知→土佐久礼（平日）", q("高知", "土佐久礼", D1, "09:00"), "特急あしずり1号 9:51→10:39、2,440円（乗車券1,240円＋自由席1,200円）。普通は12:06→13:46"),
    ("高知→土佐久礼（日曜）", q("高知", "土佐久礼", D3, "09:00"), "9:51→10:39。土日は観光列車「志国土佐 時代（トキ）の夜明けのものがたり」10:02→11:58（グリーン車）"),
    ("土佐久礼→高知（平日・土曜）", q("土佐久礼", "高知", D1, "12:00"), "特急 12:11→13:05、14:12→15:05、16:11→17:04。普通 13:02→14:41（1,240円）。土曜も同じ"),
    ("久礼大正町市場（中土佐町）", U["nakatosa"], "昼前〜夕方（店ごとに違う）。1月1〜3日と、海が荒れて漁に出られない日は休み。店によって定休日あり"),
    ("久礼大正町市場（公式 よくある質問）", U["kure_faq"], "水曜が定休日の店が多い。10時〜15時ごろの店が多い。食堂は予約を受けていない"),
    ("日の入り（高知）12月", U["sun_dec"], "12月1日16:58、12月15日16:59"),
    ("日の入り（高知）6月", U["sun_jun"], "6月1日19:11、6月15日19:17"),
]]

JR = link("info", "JR四国 列車運行情報", "JR Shikoku service status", U["jr_info"])
MYBUS = link("timetable", "MY遊バス（時刻表・切符）", "MY-YU Bus (times and tickets, Japanese)", U["mybus"])
MYBUS_PDF = link("timetable", "MY遊バスの時刻表（PDF）", "MY-YU Bus timetable (PDF)", U["mybus_pdf"])

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_NEWYEAR = notice(
    "年末年始の休み", "New Year closures",
    "高知城は12月26日〜1月1日、ひろめ市場は1月1日が休み。日曜市は1月1・2日がお休みです。明神丸 本店は12月31日が17:00〜21:00（公式のお知らせ）。",
    "Kochi Castle closes 26 December–1 January and Hirome Market on 1 January; the Sunday market does not run on 1–2 January. Myojinmaru’s main shop opens 17:00–21:00 on 31 December (official notice).",
    U["myojin_ny"], start="2026-12-15", to="2027-01-03")
N_HIROME_2027 = notice(
    "ひろめ市場の休館日（2027年）", "Hirome Market closing days in 2027",
    "2027年は1月1日、2月16〜18日、6月9〜10日、10月6〜7日が休館日です（公式の発表）。",
    "In 2027 the market closes on 1 January, 16–18 February, 9–10 June and 6–7 October (official announcement).",
    U["hirome_news"], start="2026-12-20", to="2027-10-07")
N_YOSAKOI = notice(
    "8月10〜12日はよさこい祭り", "Yosakoi Festival, 10–12 August",
    "追手筋がよさこい祭りの会場になるので、日曜市はお休み。街なかの道路が規制され、路面電車やバスも混みます。高知城は夜まで開く日があります。",
    "Otesuji becomes a Yosakoi Festival stage, so there is no Sunday market. Streets are closed and trams and buses are crowded; the castle may stay open into the evening.",
    U["guide"], start="2027-07-25", to="2027-08-12")
N_RYOMA_CLOSE = notice(
    "坂本龍馬記念館の常設展示室は閉室", "Ryoma museum’s permanent galleries closed",
    "2027年1月14日〜21日は常設展示室が閉室です（公式のお知らせ）。",
    "The permanent galleries close from 14 to 21 January 2027 (official notice).",
    U["ryoma_close"], start="2026-12-20", to="2027-01-21")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    start=dict(
        name=T("高知駅・はりまや橋（出発）", "Kochi Station / Harimaya-bashi (start)"), kind=T("駅・路面電車", "Station and streetcar"),
        caution=T("交通系ICカード（Suica・ICOCAなど）は、高知のJRでも路面電車でも使えないと考えて、現金を用意", "Assume Suica/ICOCA won’t work on Kochi’s JR trains or streetcars. Carry cash"),
        blurb=T("高知の街なかは、路面電車でつながっています。駅前から高知城まで15分ほど、1回230円。",
                "Kochi’s centre is tied together by streetcars: about 15 minutes from the station to the castle, ¥230 a ride."),
        lat=33.56678, lng=133.54369,
        body=T("・路面電車（とさでん交通）は、市内均一の区間なら1回230円。降りるときに払います。公式の乗り方の案内にあるのは、現金・高知のICカード「ですか」・一日乗車券だけです。おつりは出ないので、両替（千円札だけ）は止まっているあいだに。\n"
               "・高知駅前から高知城前へは、はりまや橋で乗り換えて15分ほど。乗り換えのときは、降りるときに運転士から乗り換え券をもらいます。\n"
               "・JR四国でICOCAなどの交通系ICカードが使えるのは香川県の一部の区間だけで、高知県の駅は入っていません（JR四国の案内、2024年3月現在）。JRは駅で切符を買います。\n"
               "・桂浜へ行く日は、MY遊バスの「桂浜券」（1,500円）が便利です。MY遊バスに乗り放題のうえ、その日の路面電車（市内均一の区間）も乗り放題。高知駅南口の観光案内所「とさてらす」や、はりまや橋サービスセンター（8:00〜19:00）で、乗る前に買っておきます。",
               "• Streetcars (Tosaden) cost ¥230 a ride within the flat-fare city zone, paid as you get off. The official guide lists only cash, Kochi’s own IC card “Desuca” and day passes. No change is given; the changer (¥1,000 notes only) works while the car is stopped.\n"
               "• From Kochi-eki-mae to Kochijo-mae takes about 15 minutes with a change at Harimaya-bashi; ask the driver for a transfer ticket when you get off.\n"
               "• On JR Shikoku, IC cards such as ICOCA only work on some lines in Kagawa; no station in Kochi Prefecture is included (JR Shikoku, as of March 2024). Buy JR tickets at the station.\n"
               "• On a Katsurahama day, the MY-YU Bus “Katsurahama ticket” (¥1,500) is the easy option: unlimited rides on the bus plus the streetcar’s flat-fare zone for the day. Buy it before boarding at Tosa Terrace (the tourist office at the south exit of Kochi Station) or the Harimaya-bashi Service Center (8:00–19:00)."),
        gmaps=[gm("高知駅前（路面電車）", "Kochi-eki-mae streetcar stop", 33.56678, 133.54369, "高知駅前 電停"),
               gm("JR高知駅", "JR Kochi Station", 33.56721, 133.54349, "JR高知駅")],
        links=[link("official", "とさでん交通 電車の乗り方", "Tosaden: how to ride (Japanese)", U["tosaden"]), MYBUS, JR],
        rows=[row("fee", "路面電車 市内均一230円（高知駅前→高知城前も230円）", "Streetcar ¥230 in the city zone (Kochi-eki-mae → Kochijo-mae included)"),
              row("fee", "MY遊バス 桂浜券1,500円（路面電車の市内均一区間も1日乗れる）", "MY-YU Bus Katsurahama ticket ¥1,500 (includes city-zone streetcars for the day)")],
        cash=True,
        tip=T("路面電車の時刻は乗換案内で2026年12月3日（木）・6日（日）のダイヤ、乗り方はとさでん交通の公式サイト、MY遊バスはこうち旅ネットで確かめました。写真は2025年9月。",
              "Streetcar times from a route planner (3 and 6 Dec 2026); how to ride from Tosaden; MY-YU Bus from the official tourism site. Photos from September 2025.")),

    castle=dict(
        name=T("高知城（こうちじょう）", "Kochi Castle"), kind=T("お城（天守と本丸御殿）", "Castle (keep and palace)"),
        caution=T("最終入館16:30。12月26日〜1月1日は休み", "Last entry 16:30. Closed 26 Dec–1 Jan"),
        blurb=T("江戸時代の天守と、殿様の御殿がつながったまま残るお城。追手門の前から、門と天守が1枚の写真に入ります。",
                "An Edo-period keep still joined to the lord’s palace. From the Otemon gate, gate and keep fit in one photo."),
        lat=33.56069, lng=133.53146,
        body=T("・天守と追手門の両方が残るお城は全国で3か所、本丸の建物が全部残るのは高知城だけです（高知市観光協会のガイド）。天守の中と本丸御殿（懐徳館）は18歳以上500円、18歳未満は無料（学生証などを見せる）。9:00〜17:00、最終入館16:30。\n"
               "・高知城前の電停から追手門まで歩いて数分、そこから天守までは石段をしばらく上ります（電停から天守まで歩いて10分ほど）。\n"
               "・天守のいちばん上の階からは、本丸の屋根と高知の町がぐるりと見えます。お城の公園は無料で歩けます。\n"
               "・日曜日は、追手門の前から東へ約1km、追手筋に日曜市が並びます（約300店、店が出そろうのは6:00ごろ〜14:00ごろ。1月1・2日と8月10〜12日は休み）。野菜や果物、田舎寿司、刃物や植木まで。お城のあと、ひろめ市場へ歩きながら見られます。\n"
               "・木曜日は、お城の南の県庁前通りで木曜市（6:00〜16:00）。\n"
               "・写真は Wikimedia Commons。",
               "• Only three castles in Japan keep both their keep and their main gate, and Kochi is the only one whose entire main enclosure survives (Kochi city tourism guide). Keep and palace (Kaitokukan): ¥500 for 18 and over, free under 18 (show ID). 9:00–17:00, last entry 16:30.\n"
               "• The Otemon gate is a few minutes from the Kochijo-mae stop, then stone steps lead up to the keep (about 10 minutes from the stop).\n"
               "• From the top floor you look down on the palace roofs and out over the town. The castle park is free to walk around.\n"
               "• On Sundays the Sunday market runs for about 1 km east along Otesuji from the Otemon gate: about 300 stalls, fully set up from around 6:00 to 14:00 (none on 1–2 January or 10–12 August). Vegetables, fruit, country-style sushi, knives, plants. Walk through it on your way to Hirome Market.\n"
               "• On Thursdays there is a smaller market on the avenue in front of the prefectural office, south of the castle (6:00–16:00).\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("高知城 追手門", "Kochi Castle Otemon gate", 33.56040, 133.53340, "高知城 追手門"),
               gm("高知城 天守", "Kochi Castle keep", 33.56069, 133.53146, "高知城")],
        links=[link("official", "高知城（公式）", "Kochi Castle (official)", U["castle"]),
               link("info", "高知市観光協会のガイド（PDF）", "Kochi city tourism guide (PDF, Japanese)", U["guide"]),
               link("info", "高知市の街路市（PDF）", "Kochi street markets (PDF, Japanese)", U["gairo"])],
        rows=[row("hours", "9:00〜17:00（最終入館16:30）", "9:00–17:00 (last entry 16:30)"),
              row("fee", "18歳以上500円、18歳未満無料", "¥500 for 18 and over; under 18 free"),
              row("closed", "12月26日〜1月1日", "26 Dec–1 Jan"),
              row("hours", "日曜市：毎週日曜、6:00ごろ〜14:00ごろ（1月1・2日、8月10〜12日は休み）", "Sunday market: every Sunday, about 6:00–14:00 (not 1–2 Jan or 10–12 Aug)")],
        tip=T("高知城は公式サイト、日曜市は高知市観光協会のガイド（2026年3月）と高知市の街路市の資料（店の数・時間は資料によって少し違います）で確かめました。",
              "Castle from its official site; Sunday market from the Kochi city tourism guide (March 2026) and the city’s street-market leaflet (stall numbers and hours differ slightly between them).")),

    hirome=dict(
        name=T("ひろめ市場", "Hirome Market"), kind=T("屋台村のような市場", "Covered food market"),
        caution=T("日曜は9:00、ほかの日は10:00から。席は空いているところに座る", "Opens 9:00 on Sundays, 10:00 other days. Grab any free seat"),
        blurb=T("60軒あまりの店が屋根の下に集まる市場。好きな店で料理とお酒を買って、まん中のテーブルで食べます。",
                "About sixty stalls under one roof: buy food and drinks wherever you like and eat at the shared tables."),
        lat=33.56045, lng=133.53569,
        body=T("・月〜土10:00〜23:00、日曜9:00〜23:00（店ごとに違います）。路面電車の大橋通から歩いて2分、高知城の追手門からは5分ほど。\n"
               "・鰹のたたきを目の前で藁で焼いてくれる店があり、夕方からはいつもにぎやか。まん中のテーブルは共用なので、空いている席に座って、好きな店で買ってきます。\n"
               "・となりの帯屋町（おびやまち）のアーケードも、雨の日に歩きやすい通りです。\n"
               "・写真は2025年9月。",
               "• Mon–Sat 10:00–23:00, Sundays 9:00–23:00 (stalls vary). Two minutes from the Ohashi-dori streetcar stop, about five from the castle gate.\n"
               "• Some stalls sear bonito over burning straw in front of you, and evenings are always busy. The tables in the middle are shared: find a free seat and bring food from any stall.\n"
               "• The Obiyamachi arcade next door is a good dry walk on a rainy day.\n"
               "• Photos from September 2025."),
        gmaps=[gm("ひろめ市場", "Hirome Market", 33.56045, 133.53569, "ひろめ市場")],
        links=[link("official", "ひろめ市場（公式）", "Hirome Market (official, Japanese)", U["hirome"])],
        rows=[row("hours", "月〜土10:00〜23:00、日9:00〜23:00（店ごとに違う）", "Mon–Sat 10:00–23:00, Sun 9:00–23:00 (stalls vary)"),
              row("closed", "年に数日（2027年は1月1日、2月16〜18日、6月9〜10日、10月6〜7日）", "A few days a year (2027: 1 Jan, 16–18 Feb, 9–10 Jun, 6–7 Oct)")],
        tip=T("時間と休館日はひろめ市場の公式サイト（2027年の休館日は2026年10月16日の発表）で確かめました。",
              "Hours and closing days from the official site (2027 dates announced 16 Oct 2026).")),

    harimaya=dict(
        name=T("はりまや橋", "Harimaya-bashi"), kind=T("橋と、MY遊バスの乗り場", "Bridge and MY-YU Bus stop"),
        caution=T("桂浜へ行くMY遊バスは、デンテツターミナルビル前から乗る", "Board the MY-YU Bus to Katsurahama in front of the Dentetsu Terminal Building"),
        blurb=T("よさこい節に歌われる赤い橋。路面電車が十字に交わる、高知の街のまん中です。",
                "The little red bridge from the Yosakoi song, where the city’s streetcar lines cross."),
        lat=33.55975, lng=133.54262,
        body=T("・ひろめ市場から歩いて13分ほど。橋の東側には、毎正時（9:00〜21:00）に踊り子や高知城、桂浜が出てくるからくり時計があります。\n"
               "・小さな橋なので、見るのは数分で十分。路面電車の東西の線と南北の線が交わる交差点で、いろいろな色の電車が行き来します。\n"
               "・桂浜へのMY遊バスは、ここ「はりまや橋」（デンテツターミナルビル前）から乗れます。帰りは「はりまや橋観光バスターミナル」か「北はりまや橋」で降ります（乗る場所と降りる場所が違います）。\n"
               "・写真は1枚目が Wikimedia Commons、2〜3枚目は2025年9月にはりまや橋の電停で。",
               "• About 13 minutes on foot from Hirome Market. On the east side, a mechanical clock brings out Yosakoi dancers, the castle and Katsurahama on every hour from 9:00 to 21:00.\n"
               "• It is a small bridge, so a few minutes is enough. The east–west and north–south streetcar lines cross here, and cars of every colour pass through.\n"
               "• The MY-YU Bus to Katsurahama stops here (“Harimaya-bashi”, in front of the Dentetsu Terminal Building). Coming back you get off at “Harimaya-bashi Kanko Bus Terminal” or “Kita-Harimaya-bashi”: a different spot.\n"
               "• Photo 1 from Wikimedia Commons; photos 2–3 at the Harimaya-bashi stop, September 2025."),
        gmaps=[gm("はりまや橋", "Harimaya-bashi bridge", 33.55975, 133.54262, "はりまや橋"),
               gm("デンテツターミナルビル（MY遊バス はりまや橋）", "Dentetsu Terminal Building (MY-YU Bus stop)", 33.55935, 133.54330, "デンテツターミナルビル 高知")],
        links=[MYBUS, MYBUS_PDF, link("info", "高知市観光協会のガイド（PDF）", "Kochi city tourism guide (PDF, Japanese)", U["guide"])],
        rows=[row("hours", "からくり時計 9:00〜21:00の毎正時", "Mechanical clock: every hour, 9:00–21:00"),
              row("bus", "MY遊バス はりまや橋→桂浜：毎日 9:08・10:08・11:33・12:43・14:53・15:53発（土日祝は10:43・13:53・16:38発も）", "MY-YU Bus Harimaya-bashi → Katsurahama: daily 9:08, 10:08, 11:33, 12:43, 14:53, 15:53 (weekends/holidays also 10:43, 13:53, 16:38)")],
        tip=T("からくり時計は高知市観光協会のガイド（2026年3月）、MY遊バスの時刻は2026年4月1日からの公式の時刻表で確かめました。",
              "Clock from the Kochi city tourism guide (March 2026); bus times from the official timetable valid from 1 April 2026.")),

    katsura=dict(
        name=T("桂浜（かつらはま）と坂本龍馬像", "Katsurahama and the Sakamoto Ryoma statue"), kind=T("浜・展望（MY遊バスで約45分）", "Beach and viewpoints (about 45 min by MY-YU Bus)"),
        caution=T("帰りのMY遊バスは平日17:00発が最後（土日祝は17:45発）", "Last MY-YU Bus back: 17:00 on weekdays (17:45 at weekends)"),
        blurb=T("弓なりの浜に太平洋の波が寄せ、丘の上には太平洋を見つめる坂本龍馬の像。",
                "A curved beach facing the Pacific, with Sakamoto Ryoma’s statue gazing out to sea from the hill above."),
        lat=33.49711, lng=133.57446,
        body=T("・坂本龍馬の像は、昭和3年に高知の若者たちが募金を集めて建てたもの。像の高さ5.3m、台座を入れると約13.5mあります（高知市観光協会のガイド）。終点の「桂浜」から歩いて3分ほど（経路検索の目安）。\n"
               "・浜の南の端の龍王岬（りゅうおうみさき）には、海の神様をまつる海津見（わたつみ）神社。岩場の上の小さな赤いお社で、浜を見渡せます。像からも歩いて7分ほど。\n"
               "・バスの乗り場のそばの「桂浜 海のテラス」に、食事やおみやげの店と観光案内所があります。\n"
               "・寄るなら：高知県立坂本龍馬記念館（9:00〜17:00、入館16:30ごろまで、大人500円・企画展のときは900円、高校生以下無料。バス停「龍馬記念館前」すぐ）、桂浜水族館（9:00〜17:00、最終入館16:30、大人1,200円）。\n"
               "・波が強い浜です。波打ちぎわには近づきすぎないでください。\n"
               "・写真は Wikimedia Commons。",
               "• The statue was put up in 1928 with money raised by young people of Kochi: 5.3 m tall, about 13.5 m with its pedestal (Kochi city tourism guide). About 3 minutes on foot from the “Katsurahama” terminus (route planner).\n"
               "• At the south end of the beach, Ryuo Point has Watatsumi Shrine to the god of the sea, a small red shrine on the rocks looking back over the beach. About 7 minutes from the statue.\n"
               "• “Katsurahama Umi no Terrace” by the bus stop has places to eat, souvenir shops and a tourist office.\n"
               "• If you have time: the Sakamoto Ryoma Memorial Museum (9:00–17:00, enter by about 16:30; ¥500, or ¥900 during special exhibitions; free for high-school age and under; right by the “Ryoma Kinenkan-mae” stop) and Katsurahama Aquarium (9:00–17:00, last entry 16:30, ¥1,200).\n"
               "• The waves here are strong. Keep back from the water’s edge.\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("坂本龍馬像（桂浜）", "Sakamoto Ryoma statue", 33.49859, 133.57548, "坂本龍馬像 桂浜"),
               gm("龍王岬・海津見神社", "Ryuo Point and Watatsumi Shrine", 33.495597, 133.574639, "海津見神社 桂浜"),
               gm("高知県立坂本龍馬記念館", "Sakamoto Ryoma Memorial Museum", 33.49637, 133.57192, "高知県立坂本龍馬記念館")],
        links=[MYBUS, link("official", "高知県立坂本龍馬記念館", "Sakamoto Ryoma Memorial Museum", U["ryoma"]),
               link("official", "桂浜水族館", "Katsurahama Aquarium (Japanese)", U["aq"])],
        rows=[row("bus", "MY遊バス 桂浜→五台山・高知駅：毎日 10:10・11:20・13:30・14:30・16:00・17:00発（土日祝は12:30・15:15・17:45発も）", "MY-YU Bus from Katsurahama: daily 10:10, 11:20, 13:30, 14:30, 16:00, 17:00 (weekends/holidays also 12:30, 15:15, 17:45)"),
              row("fee", "浜と龍馬像は無料。坂本龍馬記念館 大人500円（企画展のときは900円）、桂浜水族館 大人1,200円", "Beach and statue free. Ryoma museum ¥500 (¥900 during special exhibitions); aquarium ¥1,200"),
              row("hours", "坂本龍馬記念館 9:00〜17:00（休館日なし）、桂浜水族館 9:00〜17:00", "Ryoma museum 9:00–17:00 (open daily); aquarium 9:00–17:00")],
        tip=T("像と岬は高知市観光協会のガイド（2026年3月）、記念館と水族館はそれぞれの公式サイト、バスはMY遊バスの公式の時刻表で確かめました。",
              "Statue and point from the Kochi city tourism guide (March 2026); museum and aquarium from their sites; buses from the official timetable.")),

    godai=dict(
        name=T("五台山（ごだいさん）の展望台", "Mt Godai lookout"), kind=T("展望台（MY遊バスの途中）", "Lookout (on the MY-YU Bus route)"),
        caution=T("帰りのバスは平日17:26が最後（土日祝は18:11）", "Last bus down: 17:26 on weekdays (18:11 at weekends)"),
        blurb=T("高知の町と浦戸湾を見下ろす山の上の展望台。冬は帰りのバスを待つあいだに、ちょうど日が沈みます。",
                "A hilltop lookout over Kochi and Urado Bay. In winter the sun sets while you wait for the bus down."),
        lat=33.54682, lng=133.57400,
        body=T("・桂浜からのMY遊バスを「五台山展望台」で降ります。頂上の展望テラスから、高知の町と浦戸湾、まわりの山まで見渡せます。\n"
               "・すぐ近くに四国霊場31番の竹林寺（ちくりんじ）。展望台から歩いて5分ほどです。山の中には牧野植物園もあります。\n"
               "・日の入りは、12月は17時ごろ、6月は19時すぎ（国立天文台）。冬なら、平日17:26（土日祝は17:26か18:11）のバスを待つあいだに夕焼けの町が見られます。\n"
               "・展望台そのものの時間は要確認。\n"
               "・写真は Wikimedia Commons。",
               "• Get off the MY-YU Bus from Katsurahama at “Godaisan Tenbodai”. The terrace at the top looks over the town, Urado Bay and the mountains around.\n"
               "• Chikurin-ji, temple no. 31 of the Shikoku pilgrimage, is about 5 minutes’ walk away; the Makino Botanical Garden is also on the hill.\n"
               "• Sunset is around 17:00 in December and after 19:00 in June (National Astronomical Observatory). In winter you see the town in the evening light while waiting for the 17:26 bus (17:26 or 18:11 at weekends).\n"
               "• Hours for the lookout itself: please check.\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("五台山展望台", "Mt Godai lookout", 33.54682, 133.57400, "五台山展望台"),
               gm("竹林寺", "Chikurin-ji", 33.54651, 133.57675, "竹林寺 高知")],
        links=[MYBUS_PDF, link("info", "高知市観光協会のガイド（PDF）", "Kochi city tourism guide (PDF, Japanese)", U["guide"])],
        rows=[row("bus", "MY遊バス 五台山展望台→はりまや橋・高知駅：平日 10:36・11:46・13:56・14:56・16:26・17:26発（土日祝は12:56・15:41・18:11発も）", "MY-YU Bus Godaisan → Harimaya-bashi / Kochi Sta.: weekdays 10:36, 11:46, 13:56, 14:56, 16:26, 17:26 (weekends/holidays also 12:56, 15:41, 18:11)"),
              row("fee", "展望台は無料", "Lookout free")],
        tip=T("展望テラスと竹林寺は高知市観光協会のガイド（2026年3月）、バスは公式の時刻表、日の入りは国立天文台で確かめました。展望台の時間は確かめられていません（要確認）。",
              "Terrace and temple from the Kochi city tourism guide (March 2026); buses from the official timetable; sunset from the National Astronomical Observatory. Lookout hours not confirmed.")),

    myojin=dict(
        name=T("明神丸（みょうじんまる） 本店", "Myojinmaru (main shop)"), kind=T("藁焼きの鰹のたたき", "Straw-seared bonito"),
        caution=T("17:00から。月曜は休み（2026年12月の公式のお知らせ）。月曜はひろめ市場店へ", "From 17:00. Closed Mondays (official notice, Dec 2026); on Mondays go to the Hirome Market stall"),
        blurb=T("強い藁の火で表面だけを焼いた鰹は、香ばしくて中はしっとり。座ってゆっくり食べられる本店です。",
                "Bonito seared fast over roaring straw: smoky outside, moist inside. The main shop is the place to sit down and take your time."),
        lat=33.55935, lng=133.53815,
        body=T("・2025年9月の夜、ひろめ市場の中の店ではなく、座ってゆっくり食べられる本店に行きました。塩で食べるたたきもおすすめです。\n"
               "・17:00〜23:30（ラストオーダー23:00。高知県観光コンベンション協会の案内）。公式の年末年始のお知らせでは、本店は毎週月曜が休み。月曜や満席のときは、ひろめ市場の中の明神丸（ひろめ市場店）へ。\n"
               "・注文はテーブルのタブレット。はりまや橋から歩いて6分、ひろめ市場からも6分ほどです。\n"
               "・食べたあとは、夜遅くまで開いているひろめ市場（23:00まで）や帯屋町のアーケードへ。",
               "• One evening in September 2025 I skipped the stall inside Hirome Market and went to the main shop, where you can sit and eat at leisure. Try the salt-seasoned tataki too.\n"
               "• 17:00–23:30 (last order 23:00, per the Kochi Visitors & Convention Association). The official New Year notice lists Mondays as the main shop’s day off; on Mondays, or if it’s full, go to the Myojinmaru stall inside Hirome Market.\n"
               "• Orders are taken on a tablet at the table. Six minutes on foot from Harimaya-bashi or from Hirome Market.\n"
               "• Afterwards, Hirome Market (open until 23:00) and the Obiyamachi arcade carry on late."),
        gmaps=[gm("明神丸 本店", "Myojinmaru main shop", 33.55935, 133.53815, "明神丸 本店 高知")],
        links=[link("official", "明神丸（公式）", "Myojinmaru (official, Japanese)", U["myojin"]),
               link("info", "明神丸 本店（Visit Kochi）", "Myojinmaru (Visit Kochi)", U["myojin_vk"], U["myojin_vk"])],
        rows=[row("hours", "17:00〜23:30（ラストオーダー23:00）", "17:00–23:30 (last order 23:00)"),
              row("closed", "月曜（2026年12月の公式のお知らせ）", "Mondays (official notice, Dec 2026)")],
        tip=T("私が実際に行ったお店です。時間は高知県観光コンベンション協会の Visit Kochi、休みは明神丸の公式サイトの年末年始のお知らせ（2026年11月19日）で確かめました。写真は2025年9月。",
              "A place I’ve been to myself. Hours from Visit Kochi; days off from Myojinmaru’s New Year notice (19 Nov 2026). Photos from September 2025.")),

    kure=dict(
        name=T("久礼大正町市場（くれ たいしょうまち いちば）", "Kure Taisho-machi Market"), kind=T("鰹の港町の市場（お昼）", "Market in a bonito port (lunch)"),
        caution=T("水曜は休みの店が多い。10時〜15時ごろの店が多く、食堂は予約なし", "Many shops close on Wednesdays. Most open about 10:00–15:00; no bookings at the eateries"),
        blurb=T("鰹の一本釣りの港町。屋根のついた細い通りに、とれたての鰹が並びます。",
                "A pole-and-line bonito port, where fresh fish is laid out along a narrow covered street."),
        lat=33.32907, lng=133.2307,
        body=T("・2025年9月のお昼に行き、市場の中で鰹のたたきとお刺身の定食を食べました。\n"
               "・土佐久礼駅から歩いて10分ほど。営業は昼前〜夕方で、10時〜15時ごろの店が多く、水曜日は休みの店が多いです（市場の公式サイト）。1月1〜3日と、海が荒れて漁に出られない日は休み（中土佐町）。\n"
               "・食堂は予約を受けていないので、お昼の混む時間の前、11時ごろに入ると楽です。\n"
               "・写真は2025年9月。",
               "• I went for lunch in September 2025 and had a set of seared bonito and sashimi inside the market.\n"
               "• About ten minutes on foot from Tosa-Kure Station. Shops open from late morning to early evening, most roughly 10:00–15:00, and many close on Wednesdays (market website). Closed 1–3 January and on days when rough seas stop the boats (Nakatosa Town).\n"
               "• The eateries don’t take bookings, so arrive around 11:00, before the lunch rush.\n"
               "• Photos from September 2025."),
        gmaps=[gm("久礼大正町市場", "Kure Taisho-machi Market", 33.32907, 133.2307, "久礼大正町市場")],
        links=[link("official", "久礼大正町市場（公式）", "Kure Taisho-machi Market (official, Japanese)", U["kure"]),
               link("info", "久礼大正町市場（中土佐町）", "Kure market (Nakatosa Town, Japanese)", U["nakatosa"])],
        rows=[row("hours", "昼前〜夕方（10時〜15時ごろの店が多い）", "Late morning to early evening (most shops about 10:00–15:00)"),
              row("closed", "1月1〜3日、海が荒れて漁に出られない日。水曜休みの店が多い", "1–3 Jan and rough-sea days; many shops close on Wednesdays")],
        notices=[notice("水曜日は休みの店が多い", "Many shops close on Wednesdays",
                        "市場の公式サイトのよくある質問に、水曜日が定休日のお店が多いとあります。水曜日は市内のコースがおすすめです。",
                        "The market’s FAQ says many shops close on Wednesdays. On a Wednesday, the city course is the better choice.", U["kure_faq"])],
        tip=T("私が実際に行った市場です。時間と休みは中土佐町のサイトと市場の公式サイトで確かめました。",
              "A place I’ve been to myself. Hours and closing days from Nakatosa Town and the market’s website.")),

    kurest=dict(
        name=T("久礼の町と土佐久礼駅（帰り）", "Kure town and Tosa-Kure Station (return)"), kind=T("町歩き・駅", "Town walk and station"),
        caution=T("高知へ戻る特急は14:12発（次は16:11発）", "Limited express back to Kochi at 14:12 (next 16:11)"),
        blurb=T("市場のまわりには、古い木造の家や店が残る町並み。駅の前で観光列車に会えることもあります。",
                "Old wooden houses and shops around the market; you may meet a sightseeing train at the station."),
        lat=33.32904, lng=133.22669,
        body=T("・お昼のあとは、古い家の残る市場のまわりを歩いて駅へ。市場のそばには、中土佐町の観光拠点施設「ぜよぴあ」があります。\n"
               "・高知へは特急あしずり10号 14:12発→高知15:05着（平日も土日も同じ）。普通列車なら13:02発→14:41着（1,240円）。\n"
               "・12月の土曜・日曜の時刻表には、観光列車「志国土佐 時代（トキ）の夜明けのものがたり」が出てきます（土佐久礼13:50発→高知16:09着、グリーン車）。乗るなら、運転日と予約をJR四国で確かめてください。\n"
               "・写真は2025年9月。",
               "• After lunch, wander the old streets around the market back to the station. Zeyopia, Nakatosa’s visitor facility, is next to the market.\n"
               "• To Kochi: Ashizuri 10 limited express, 14:12 → Kochi 15:05 (same every day). Local trains: 13:02 → 14:41 (¥1,240).\n"
               "• The December Saturday and Sunday timetables also show the sightseeing train “Shikoku Toki no Yoake no Monogatari” (Tosa-Kure 13:50 → Kochi 16:09, Green Car). To ride it, check running days and book with JR Shikoku.\n"
               "• Photos from September 2025."),
        gmaps=[gm("土佐久礼駅", "Tosa-Kure Station", 33.32904, 133.22669, "土佐久礼駅")],
        links=[JR],
        rows=[row("train", "土佐久礼→高知：特急 12:11・14:12・16:11発（約53分）、普通 13:02発（1時間39分）", "Tosa-Kure → Kochi: limited express 12:11, 14:12, 16:11 (about 53 min); local 13:02 (1 h 39 min)"),
              row("fee", "特急（自由席）2,440円、普通1,240円", "Limited express (non-reserved) ¥2,440; local ¥1,240")],
        tip=T("時刻と運賃は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました。写真は2025年9月（観光列車は土佐久礼駅で）。",
              "Times and fares from a route planner (3 and 5 Dec 2026). Photos from September 2025 (the sightseeing train at Tosa-Kure Station).")),
)

S["castle"]["notices"] = [N_NEWYEAR, N_YOSAKOI]
S["hirome"]["notices"] = [N_HIROME_2027, N_NEWYEAR]
S["katsura"]["notices"] = [N_RYOMA_CLOSE]

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
CITY = dict(
    file="kochi.json", course="city",
    order=["start", "castle", "hirome", "harimaya", "katsura", "godai", "myojin"],
    default=["castle", "hirome", "harimaya", "katsura", "godai", "myojin"],
    auto=["start"],
    spots=dict(
        start=dict(
            pre=T("9時すぎにホテルを出て、路面電車で高知城へ。桂浜へ行くなら、先にMY遊バスの桂浜券（1,500円）を買っておくと、今日の路面電車もこれで乗れます。高知駅前9:13発（はりまや橋で乗り換え）→高知城前9:27着。",
                  "Leave the hotel a little after 9 and take the streetcar to the castle. If you buy the MY-YU Bus Katsurahama ticket (¥1,500) first, it covers today’s streetcars too. Kochi-eki-mae 9:13 (change at Harimaya-bashi) → Kochijo-mae 9:27."),
            time=(DEP, "高知駅前9:13（次は9:18・9:23）", "Kochi-eki-mae 9:13 (then 9:18, 9:23)")),
        castle=dict(
            pre=T("開いてまもない時間に、天守まで上がります。日曜日は、帰りに追手筋の日曜市を歩いてひろめ市場へ。",
                  "Climb to the keep soon after opening. On Sundays, walk back through the Sunday market on Otesuji to Hirome Market."),
            time=(VIS, "9:35〜11:00（日曜は日曜市を歩いて11:30ごろまで）", "9:35–11:00 (Sundays: the market until about 11:30)")),
        hirome=dict(
            pre=T("お昼は、ひろめ市場で藁焼きの鰹のたたき。12:20ごろに出て、はりまや橋へ歩きます（13分）。",
                  "Lunch: straw-seared bonito at Hirome Market. Leave about 12:20 and walk to Harimaya-bashi (13 min)."),
            time=(VIS, "11:10〜12:20", "11:10–12:20")),
        harimaya=dict(
            pre=T("橋を見て、デンテツターミナルビル前から12:43発のMY遊バスで桂浜へ（13:27着。毎日同じ時刻）。",
                  "See the bridge, then take the 12:43 MY-YU Bus from in front of the Dentetsu Terminal Building to Katsurahama (13:27; same every day)."),
            time=(MOV, "はりまや橋12:43 → 桂浜13:27", "Harimaya-bashi 12:43 → Katsurahama 13:27")),
        katsura=dict(
            pre=T("龍馬像、浜、龍王岬と歩いて、記念館か水族館にも寄れる2時間半。帰りは16:00発のMY遊バス。",
                  "Two and a half hours for the statue, the beach and Ryuo Point, with time for the museum or the aquarium. Back on the 16:00 MY-YU Bus."),
            time=(VIS, "13:27〜16:00", "13:27–16:00")),
        godai=dict(
            pre=T("16:26に五台山展望台で降りて、夕方の町を見下ろします。17:26発のバスで、はりまや橋観光バスターミナル17:47着（高知駅17:56着）。",
                  "Get off at Godaisan Tenbodai at 16:26 and look down on the town in the late light. The 17:26 bus reaches Harimaya-bashi Kanko Bus Terminal at 17:47 (Kochi Station 17:56)."),
            time=(VIS, "16:26〜17:26", "16:26–17:26")),
        myojin=dict(
            pre=T("はりまや橋から歩いて6分。晩ごはんは藁焼きの鰹。そのあとは、ひろめ市場や帯屋町で21〜22時ごろまで。",
                  "Six minutes’ walk from Harimaya-bashi. Dinner is straw-seared bonito; afterwards, Hirome Market or the Obiyamachi arcade until 21:00–22:00."),
            time=(VIS, "18:00〜19:30", "18:00–19:30")),
    ),
)

KURE = dict(
    file="kochi-kure.json", course="kure",
    order=["start", "kure", "kurest", "castle", "hirome", "myojin"],
    default=["kure", "castle", "hirome", "myojin"],
    auto=["start", "kurest"],
    spots=dict(
        start=dict(
            name=T("高知駅（出発）", "Kochi Station (start)"), kind=T("JR土讃線", "JR Dosan Line"),
            photos=own("start", 2, 1),
            pre=T("9:30ごろホテルを出て、高知駅から特急あしずり1号（9:51発、自由席）で土佐久礼へ。10:39着、毎日同じ時刻です。JRは駅で切符を買います（特急の自由席で2,440円）。",
                  "Leave about 9:30 and take the Ashizuri 1 limited express from Kochi (9:51, non-reserved) to Tosa-Kure, arriving 10:39, same every day. Buy JR tickets at the station (¥2,440 with the non-reserved express supplement)."),
            time=(DEP, "高知9:51 → 土佐久礼10:39", "Kochi 9:51 → Tosa-Kure 10:39")),
        kure=dict(
            pre=T("駅から歩いて10分ほど。食堂は予約を受けていないので、11時ごろ早めに。",
                  "About ten minutes on foot from the station. The eateries don’t take bookings, so go early, around 11:00."),
            time=(VIS, "10:45〜12:30", "10:45–12:30")),
        kurest=dict(
            pre=T("町を歩いて駅へ。14:12発の特急あしずり10号で高知15:05着。",
                  "Walk the town back to the station. The 14:12 Ashizuri 10 reaches Kochi at 15:05."),
            time=(DEP, "土佐久礼14:12 → 高知15:05", "Tosa-Kure 14:12 → Kochi 15:05")),
        castle=dict(
            pre=T("高知駅前15:13発の路面電車（はりまや橋で乗り換え）で高知城前15:29着。最終入館16:30なので、まっすぐ天守へ。",
                  "From Kochi-eki-mae take the 15:13 streetcar (change at Harimaya-bashi) to Kochijo-mae, arriving 15:29. Last entry is 16:30, so go straight up to the keep."),
            time=(VIS, "15:40〜16:50", "15:40–16:50")),
        hirome=dict(
            pre=T("お城から歩いて5分。夕方のひろめ市場で一杯。",
                  "Five minutes from the castle. A drink at Hirome Market as evening comes on."),
            time=(VIS, "17:00〜17:50", "17:00–17:50")),
        myojin=dict(
            pre=T("ひろめ市場から歩いて6分。そのあとは帯屋町やひろめ市場で21〜22時ごろまで。",
                  "Six minutes’ walk from Hirome Market. Afterwards, Obiyamachi or Hirome Market until 21:00–22:00."),
            time=(VIS, "18:00〜19:30", "18:00–19:30")),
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
               photos=o.get("photos", PHOTOS[sid]))
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


# 久礼のコースの出発は、路面電車ではなく JR の話を先に
KURE["spots"]["start"]["links"] = [JR, link("official", "とさでん交通 電車の乗り方", "Tosaden: how to ride (Japanese)", U["tosaden"])]

for C in (CITY, KURE):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in C["order"] if k not in C["auto"]]
    auto = {str(N[k]): {"always": True} for k in C["auto"]}
    default = ns(*C["default"])
    if C is CITY:
        sections = [
            {"first": 1, "last": N["harimaya"], "area": T("高知の街なか", "Central Kochi"),
             "title": T("路面電車で高知城へ、お昼はひろめ市場", "Streetcar to the castle, lunch at Hirome Market")},
            {"first": N["katsura"], "last": N["godai"], "area": T("桂浜・五台山", "Katsurahama and Mt Godai"),
             "title": T("MY遊バスで太平洋の浜と、夕方の展望台へ", "MY-YU Bus to the Pacific shore and an evening lookout")},
            {"first": N["myojin"], "last": N["myojin"], "area": T("高知の夜", "Kochi by night"),
             "title": T("藁焼きの鰹と、夜のひろめ市場", "Straw-seared bonito and Hirome Market at night")},
        ]
        hints = [
            h("katsura", {"any": ns("katsura"), "none": ns("godai")},
              "五台山に寄らない日は、桂浜16:00発（17:00発、土日祝は15:15・17:45発も）のMY遊バスでそのまま、はりまや橋観光バスターミナルへ（16:47着）。",
              "Skipping Mt Godai? Ride the 16:00 MY-YU Bus (also 17:00; weekends 15:15 and 17:45) straight back to Harimaya-bashi Kanko Bus Terminal (16:47)."),
            h("myojin", {"any": ns("myojin")},
              "月曜日は明神丸の本店が休み（2026年12月の公式のお知らせ）。ひろめ市場の中の明神丸で、藁焼きのたたきが食べられます。",
              "Myojinmaru’s main shop is closed on Mondays (official notice, Dec 2026); the Myojinmaru stall in Hirome Market serves the same straw-seared tataki."),
            h("castle", {"any": ns("castle"), "none": ns("katsura")},
              "桂浜に行かない日は、路面電車の一日乗車券（市内均一の区間で500円）で、高知城・ひろめ市場・はりまや橋をゆっくり回れます。",
              "Not going to Katsurahama? A streetcar day pass (¥500 for the city zone) lets you take the castle, Hirome Market and Harimaya-bashi slowly."),
        ]
        note = "「高知市内で1日」。高知駅前9:13（路面電車）→高知城9:35→ひろめ市場11:10→はりまや橋12:43（MY遊バス）→桂浜13:27→16:00発→五台山展望台16:26→17:26発→はりまや橋17:47→明神丸 本店18:00。"
    else:
        sections = [
            {"first": 1, "last": N["kurest"], "area": T("高知 → 久礼 → 高知", "Kochi → Kure → Kochi"),
             "title": T("特急で鰹の港町へ、市場でお昼", "Limited express to a bonito port, lunch at the market")},
            {"first": N["castle"], "last": N["myojin"], "area": T("高知の街なか", "Central Kochi"),
             "title": T("夕方の高知城、夜は藁焼きの鰹", "The castle late in the day, straw-seared bonito at night")},
        ]
        hints = [
            h("kure", {"any": ns("kure")},
              "水曜日は休みの店が多い市場です。水曜は「高知市内で1日」のコースがおすすめ。",
              "Many market shops close on Wednesdays; on a Wednesday the city course is the better day."),
            h("myojin", {"any": ns("myojin")},
              "月曜日は明神丸の本店が休み（2026年12月の公式のお知らせ）。ひろめ市場の中の明神丸へ。",
              "Myojinmaru’s main shop is closed on Mondays (official notice, Dec 2026); go to its stall in Hirome Market."),
        ]
        note = "「久礼の市場でお昼」。高知9:51（特急あしずり1号）→土佐久礼10:39→市場→14:12発→高知15:05→路面電車15:13→高知城15:40→ひろめ市場17:00→明神丸 本店18:00。"
    data = {
        "id": ID, "course": C["course"],
        "_note": "高知市の1日（kochi/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（2025-09-12）と、高知城・はりまや橋・桂浜・五台山は Wikimedia Commons（一覧は scripts/kochi_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_kochi_data.py で作る（直接直さない）。",
        "sections": sections,
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。出発の場所（と久礼のコースの帰りの駅）は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
