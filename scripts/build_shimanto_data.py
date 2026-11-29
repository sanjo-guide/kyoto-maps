#!/usr/bin/env python3
"""四万十川と宇和島（松山⇔高知を予土線で移る日）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_shimanto_data.py   （そのあと python3 scripts/sync_shimanto.py）
- これは「日帰り」ではなく、松山と高知のあいだを移る日のマップ（四国の町はそれぞれ泊まって回る、というオーナーの決まり 2026-11-29）。
  松山のホテルを出て、宇和島で城と鯛めし、予土線で四万十川に沿って窪川へ、夜は高知のホテル。逆向きのコースも。
- data/routes/shimanto.json        … late ＝松山→高知、9時ごろ出発（最初に開く）：
    松山9:07 宇和海7号→宇和島10:30→宇和島城→かどや 本店でお昼→宇和島13:27 予土線→江川崎→四万十川→窪川15:34→15:56 あしずり12号→高知17:04
    （天赦園・岩本寺・魚浩鮮魚店は選んだときだけ。魚浩はかどやの代わりにお刺身を列車で食べる案）
- data/routes/shimanto-early.json  … early＝松山→高知、朝6:49発（しまんトロッコ2号の列車）：
    松山6:49 宇和海3号→宇和島8:14→9:00 フジ宇和島店で白ごはん・向かいの魚浩鮮魚店でお刺身（列車の中で食べる）→宇和島9:34 予土線→窪川12:11→12:33 普通→土佐久礼13:01 市場でお昼→14:12 あしずり10号→高知15:05
    （オーナーが 2026-09-12 に実際に回った順。宇和島城・岩本寺は選んだときだけ）
- data/routes/shimanto-west.json   … west ＝高知→松山、9時半ごろ出発（しまんトロッコ1号の列車）：
    高知9:51 あしずり1号→土佐久礼10:39 市場でお昼→12:41 あしずり3号→窪川12:57→13:15 予土線→江川崎（27分停車）→宇和島16:08
    →宇和島城の夕方→かどや 本店で晩ごはん→18:46 宇和海28号→松山20:18（宇和島に泊まる案も）
- しまんトロッコは冬は走らない（2026年は11月29日まで、次は2027年3月20日から。JR四国の運転日カレンダー）。
  列車（宇和島9:34発・窪川13:15発）は毎日同じ時刻で走るので、マップは一年中使える。冬の期間はお知らせ（notices の from/to）で出す。
  来年の運転日が発表されたら N_TOROKKO_WINTER の日付と、予土線のスポットの文章を直す
- 時刻：JR は乗換案内の2026年12月3日（木）・5日（土）のダイヤ（どちらも同じ時刻だった）。JR四国は2027年3月ごろにダイヤ改正があるはずなので、そのあと確かめ直す
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → コースごとの時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- 写真：オーナーの写真は images/shimanto/<スポットのid>-<番号>.jpg（写真アプリから。2026-09-12 の宇和島・予土線・窪川、松山駅は2026-09-12、
  高知駅は2025-09-12、久礼は images/kochi/kure-* と kurest-1 の写し＝2025-09-12）。
  魚浩鮮魚店（uoko-*）は 2026-09-12 のオーナーの写真（1枚目は予土線の中でお刺身を白ごはんにのせたところ）。店名・住所は商品ラベル、「7時まで営業」は店先の看板の写真から。開く時間・休みは要確認（2026-11-30 オーナーの話で追加）。
  宇和島城・天赦園・かどやの鯛めし・岩本寺・土佐昭和の三つの橋は Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/shimanto_web_photos.json）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "shimanto"
IMG = f"{R}/images/{ID}"
CHECKED = "2026-11-29"
DEP = ("おすすめ出発時間", "Recommended departure time")
VIS = ("おすすめ訪問時間", "Recommended visit time")
MOV = ("おすすめ移動時間", "Recommended travel time")
ARR = ("到着の目安", "Arrival")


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


def q(f, t, day, hm, kind="d", via=None):
    """確かめた乗換案内（Yahoo!路線情報）の検索結果のURL。day は '2026-12-03' の形"""
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t}
    if via:
        p["via"] = via
    p.update({"y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": {"d": 1, "l": 2, "a": 4}[kind],
              "ticket": "ic", "expkind": 1, "shin": 1, "ex": 1, "hb": 1, "al": 1, "lb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3})
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/{ID}_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, *ns: [f"{sid}-{i}.jpg" for i in ns]
PHOTOS = dict(
    matsuyama=own("matsuyama", 1, 2, 3),
    uwajima=own("uwajima", 1, 2, 3, 4, 5),
    castle=W("castle")[:3] + [W("castle")[4], W("castle")[5], W("castle")[3]] + own("castle", 1),
    tensha=W("tensha"),
    kadoya=W("kadoya"),
    uoko=own("uoko", 1, 2, 3, 4, 5, 6),
    yodo=own("yodo", 1, 2, 3, 4, 5, 6),
    river=own("river", 1, 2, 3) + W("river") + own("river", 4, 5, 6, 7),
    kubokawa=own("kubokawa", 1, 2, 3),
    iwamotoji=W("iwamotoji"),
    kure=own("kure", 1, 2, 3, 4, 5, 6, 7),
    kochi=own("kochi", 1, 2),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
U = dict(
    torokko="https://www.jr-shikoku.co.jp/yodo_line/shimantorokko.html",
    torokko_web="https://www.jr-shikoku.co.jp/yodo_line/shimantorokko_web/",
    yodo="https://www.jr-shikoku.co.jp/yodo_line/",
    kappa="https://www.jr-shikoku.co.jp/yodo_line/kaiyodohobby.html",
    tetsudo="https://www.jr-shikoku.co.jp/yodo_line/tetsudohobby.html",
    ksb="https://news.ksb.co.jp/article/16304659",
    odekake_up="https://timetable.jr-odekake.net/line-timetable/2478",
    odekake_down="https://timetable.jr-odekake.net/line-timetable/2477",
    st_uwajima="https://www.jr-shikoku.co.jp/01_trainbus/kakueki/uwajima/",
    st_kubokawa="https://www.jr-shikoku.co.jp/01_trainbus/kakueki/kubokawa/",
    st_matsuyama="https://www.jr-shikoku.co.jp/01_trainbus/kakueki/matsuyama/",
    st_kochi="https://www.jr-shikoku.co.jp/01_trainbus/kakueki/kochi/",
    ecomo_uwajima="https://www.ecomo-rakuraku.jp/ja/station/%E5%AE%87%E5%92%8C%E5%B3%B6/",
    icoca="https://www.jr-shikoku.co.jp/icoca/icoca03-area.html",
    kippu="https://www.jr-shikoku.co.jp/02_information/kippu_info/jyosyaken.shtm",
    kippu_en="https://www.jr-shikoku.co.jp/global/en/kippu_info/jyosyaken.html",
    jr_info="https://www.jr-shikoku.co.jp/info/",
    castle="https://www.city.uwajima.ehime.jp/site/uwajima-jo/",
    castle_guide="https://www.city.uwajima.ehime.jp/site/uwajima-jo/ujouannnai3.html",
    castle_south="https://www.city.uwajima.ehime.jp/site/uwajima-jo/r8-01tsuukoudome.html",
    castle_nagaya="https://www.city.uwajima.ehime.jp/site/uwajima-jo/r8-nagayamon-repair.html",
    tensha="https://www.uwajima.org/spot/index2.html",
    datehaku="https://www.city.uwajima.ehime.jp/site/datehaku-top/datehaku-riyou.html",
    kyotsu="https://www.uwajima.org/news/topics/3kankyotsu.html",
    kadoya="https://www.kadoya-taimeshi.com/kadoyamanage/shoplist/kadoyaekimae/",
    kadoya_benten="https://www.kadoya-taimeshi.com/kadoyamanage/shoplist/kadoyabentencho/",
    uwa_taimeshi="https://www.uwajima.org/restaurant/uwajimataimeshi.html",
    iwamotoji="https://iwamotoji.or.jp/",
    iwamotoji_guide="https://iwamotoji.or.jp/guide",
    iwamotoji_en="https://iwamotoji.or.jp/en/",
    nakatosa="https://www.town.nakatosa.lg.jp/life/detail.php?hdnKey=168",
    kure="https://xn--3iqz5v2uac6ljot32netg.com/",
    kure_faq="https://xn--3iqz5v2uac6ljot32netg.com/%e3%82%88%e3%81%8f%e3%81%82%e3%82%8b%e3%81%94%e8%b3%aa%e5%95%8fq%ef%bc%86a",
    hirome="https://www.hirome.co.jp/", hirome_news="https://www.hirome.co.jp/notice.php",
    myojin="https://myojinmaru.jp/", myojin_vk="https://visitkochijapan.com/en/taste-of-kochi/10235",
    kochijo="https://kochipark.jp/kochijo/",
    sun_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s3912.html",
    uoko_x="https://x.com/uokou911",
    fuji="https://www.the-fuji.com/fuji/store/shop/ehime/fuji_uwajima.php",
    kochi_map="../kochi/", matsuyama_map="../matsuyama/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("松山→宇和島 朝（平日・土曜）", q("松山", "宇和島", D1, "06:00"), "特急宇和海3号 松山6:49→宇和島8:14。3,210円（乗車券2,010円＋自由席1,200円）。土曜（12/5）も同じ"),
    ("松山→宇和島 9時ごろ（平日・土曜）", q("松山", "宇和島", D1, "08:20"), "特急宇和海7号 松山9:07→宇和島10:30。次は10:30→12:03（宇和海9号）。土曜も同じ"),
    ("路面電車 大街道→JR松山駅前（土曜の朝）", q("大街道", "ＪＲ松山駅前", D2, "06:00"), "5系統 大街道6:27→JR松山駅前6:40、230円。6:12発は南堀端で乗り換えて6:39着。平日も同じ"),
    ("路面電車 大街道→JR松山駅前（平日 9時前）", q("大街道", "ＪＲ松山駅前", D1, "08:45", "a"), "5系統 8:22→8:35、8:32→8:45（230円）"),
    ("宇和島→窪川 朝（平日・土曜）", q("宇和島", "窪川", D1, "09:00"), "予土線 宇和島9:34→江川崎10:45→半家10:54→土佐昭和11:08→土佐大正11:42発→窪川12:11、2,040円。土曜（12/5）も同じ"),
    ("宇和島→窪川 昼（平日・土曜）", q("宇和島", "窪川", D1, "13:00"), "予土線 宇和島13:27→江川崎14:35→半家14:44→土佐大正15:07→窪川15:34。土曜も同じ"),
    ("予土線 上り（宇和島→窪川）の時刻表（JRおでかけネット、2026年11月29日）", U["odekake_up"],
     "宇和島発 5:46・7:27・9:34・11:27・13:27・15:27・17:27・19:27・21:11。窪川まで行くのは5:46・9:34・13:27・17:27（江川崎発7:10・10:45・14:35・18:41）。ほかは江川崎・近永止まり"),
    ("予土線 下り（窪川→宇和島）の時刻表（JRおでかけネット、2026年11月29日）", U["odekake_down"],
     "窪川発 5:50・9:39・13:15・17:41（江川崎着6:45・10:39・14:33・18:40）。江川崎発 7:00・9:00・11:00・13:00・15:00・17:00・19:00・20:44、宇和島着は8:07・10:11・12:07・14:07・16:08・18:07・20:07・21:49"),
    ("窪川→高知 夕方（平日・土曜）", q("窪川", "高知", D1, "15:30"), "特急あしずり12号 15:56→17:04、あしずり14号 17:19→18:29（2,840円＝乗車券1,640円＋自由席1,200円）。土曜も同じ"),
    ("窪川→土佐久礼（平日・土曜）", q("窪川", "土佐久礼", D1, "12:11"), "普通 12:33→13:01（430円）、特急あしずり10号 13:56→14:11。土曜も同じ"),
    ("土佐久礼→高知（平日・土曜）", q("土佐久礼", "高知", D1, "14:00"), "特急あしずり10号 14:12→15:05、12号 16:11→17:04（2,440円＝乗車券1,240円＋自由席1,200円）。土曜も同じ"),
    ("高知→土佐久礼（平日・土曜）", q("高知", "土佐久礼", D1, "09:00"), "特急あしずり1号 9:51→10:39（2,440円）。土曜は観光列車「志国土佐 時代の夜明けのものがたり」10:02→11:58 もある"),
    ("土佐久礼→窪川（平日・土曜）", q("土佐久礼", "窪川", D1, "11:30"), "特急あしずり3号 12:41→12:57（880円＝430円＋450円）。土曜も同じ"),
    ("窪川→宇和島 昼（平日・土曜）", q("窪川", "宇和島", D1, "13:00"), "予土線 窪川13:15→宇和島16:08、2,040円。土曜も同じ"),
    ("宇和島→松山 夕方〜夜（平日・土曜）", q("宇和島", "松山", D1, "18:40"),
     "特急宇和海28号 18:46→20:18、30号 19:46→21:19、最終32号 21:25→22:47。17:00から探すと26号 17:46→19:17。土曜も同じ"),
    ("松山→高知（予土線経由）の運賃", q("松山", "高知", D1, "09:00", via="江川崎"),
     "江川崎経由、251.2km。乗車券5,380円＋特急券（自由席1,200円×2）＝7,780円。松山11:30→宇和島13:03／13:27→窪川15:34／15:56→高知17:04の例"),
    ("高知→松山（予土線経由）の運賃", q("高知", "松山", D1, "09:40", via="江川崎"), "乗車券5,380円。高知11:49→窪川12:57／13:15→宇和島16:08／16:46→松山18:18の例"),
    ("JR四国 きっぷのご利用案内（乗車券）", U["kippu"], "片道101km以上の乗車券は途中下車ができる。有効期間は営業キロ÷200km＋1日（小数点以下切り上げ）"),
    ("JR四国 ICOCAのご利用可能エリア（2024年3月現在）", U["icoca"], "四国でICOCAが使えるのは香川県の高松〜多度津〜観音寺・琴平と栗林公園北口〜屋島だけ（地図）。愛媛・高知の駅は入っていない"),
    ("JR四国 しまんトロッコ", U["torokko"],
     "2号は宇和島9:34発の普通列車（窪川行き）に、1号は窪川13:15発の普通列車（宇和島行き）にトロッコ車両を連結。当分の間、トロッコ乗車区間は2号が半家〜土佐大正、1号が土佐昭和〜半家（2026年7月15日のお知らせ）。"
     "座席指定券 おとな530円・こども260円（乗車券は別）、乗る日の1か月前の10:00から。車両にトイレなし、窓がなく葉や虫が入ることがある。"
     "運転日カレンダー：2026年10月は3・4・10〜12・17・18・24・25・31日、11月は1・3・7・8・14・15・21〜23・28・29日。12月〜2027年3月19日は運転日なし、2027年3月は20〜22・27・28日。"
     "お弁当「にしべん」700円（道の駅よって西土佐、3日前までに電話予約、江川崎駅で受け取り、2号だけ）"),
    ("KSBニュース（2026年1月23日）JR四国の観光列車 春〜夏の運行計画", U["ksb"], "しまんトロッコは2026年4月4日〜9月27日の土日祝と8・9月の金曜を中心に57日"),
    ("JR四国 予土線（しまんとグリーンライン）", U["yodo"],
     "江川崎〜土佐大正の区間は四万十川沿いを右へ左へ走り、川の流れや沈下橋が見える。2026年9月現在の車両：宇和島13:27発がかっぱうようよ号、宇和島17:27発・窪川5:50発・9:39発が鉄道ホビートレイン。事故や大雨などで予告なく車両が変わることがある"),
    ("JR四国 海洋堂ホビートレイン かっぱうようよ号", U["kappa"], "車両にトイレ設備はない。親かっぱがしゃべるのは日中の宇和島〜窪川の一往復のみ"),
    ("JR四国 鉄道ホビートレイン", U["tetsudo"], "初代新幹線0系をイメージした車両。トイレ設備はない"),
    ("JR四国 宇和島駅の案内", U["st_uwajima"], "コインロッカー 有。きっぷ売り場あり"),
    ("JR四国 窪川駅の案内", U["st_kubokawa"], "コインロッカー なし"),
    ("JR四国 松山駅・高知駅の案内", U["st_matsuyama"], "どちらもコインロッカー 有"),
    ("らくらくおでかけネット 宇和島駅", U["ecomo_uwajima"], "トイレは改札の中と外にある"),
    ("宇和島城（宇和島市）アクセス・開城時間・料金（2026年4月15日更新）", U["castle_guide"],
     "開門 11〜2月6:00〜17:00、3〜10月6:00〜18:30。天守 11〜2月9:00〜16:00、3〜10月9:00〜17:00。天守ライトアップ 日没〜22時。天守 大人200円、65歳以上160円、高校生以下無料。天守は無休（台風などで臨時閉城あり）。JR宇和島駅から登城口まで徒歩約15分（約1km）、天守まで約35分"),
    ("宇和島城のお知らせ（宇和島市）", U["castle"], "北側登城口：桑折氏武家長屋門の修理（令和8年3月〜令和9年3月）。徒歩の登城はでき、登城口の右手の迂回路を使う"),
    ("宇和島城 南側登城口の暫定通行（2026年7月31日）", U["castle_south"], "8月1日から上り立ち門〜城山郷土館の登城道を暫定通行。上り立ち門〜児童公園の区間は通行止めのまま"),
    ("天赦園（うわじま観光ガイド・宇和島市観光物産協会）", U["tensha"],
     "4〜6月8:30〜17:00、7〜3月8:30〜16:30。大人500円、高校生・65歳以上300円、中学生200円、小学生100円。休み：12月第2月曜〜2月末の月曜（祝日なら翌日）、12/28〜1/1。池の太鼓橋の藤棚と白玉藤、伊達家の家紋にちなむ竹、6月上旬の花菖蒲、潜渕館"),
    ("宇和島市立伊達博物館 利用案内（2025年11月16日更新）", U["datehaku"], "9:00〜17:00（入館16:30まで）、火曜休み（祝日なら翌平日）、12/29〜1/3休み。一般500円。3館共通券（宇和島城天守・伊達博物館・天赦園）700円"),
    ("かどや 本店（公式）", U["kadoya"], "宇和島市鶴島町1-23、JR宇和島駅から徒歩3分。11:00〜14:30（L.O.14:00）、17:00〜21:00（L.O.20:30）。年中無休、12/31〜1/1は休み。駐車場なし"),
    ("かどや 弁天町店（公式）", U["kadoya_benten"], "宇和島市弁天町1-4-6、JR宇和島駅から891m。11:00〜14:30（L.O.14:00）、17:00〜21:00（L.O.20:30）。年中無休、1月1日は休み"),
    ("宇和島の鯛めし 店舗一覧（宇和島市観光物産協会）", U["uwa_taimeshi"], "かどや 駅前本店は「木曜日は17:00〜21:00のみ」と書かれている（お店の公式サイトの時間と違う）"),
    ("岩本寺（公式）", U["iwamotoji_guide"], "1978年に新築した本堂の天井に、画家や一般の人が描いた575枚の天井絵。マリリン・モンローの絵もある。大師堂は200年ほど前の建物。拝観時間・料金の記載はない。所在地 四万十町茂串町3-13、宿坊あり（要予約）"),
    ("久礼大正町市場（中土佐町）", U["nakatosa"], "昼前〜夕方（店ごとに違う）。1月1〜3日と、海が荒れて漁に出られない日は休み"),
    ("久礼大正町市場（公式 よくある質問）", U["kure_faq"], "水曜が定休日の店が多い。10時〜15時ごろの店が多い。食堂は予約を受けていない"),
    ("ひろめ市場（公式）", U["hirome"], "月〜土10:00〜23:00、日9:00〜23:00（店ごとに違う）"),
    ("ひろめ市場 2027年の休館日", U["hirome_news"], "2027年1月1日、2月16〜18日、6月9〜10日、10月6〜7日"),
    ("明神丸 本店（Visit Kochi・公式）", U["myojin_vk"], "17:00〜23:30（ラストオーダー23:00）。休みは月曜（公式サイトの2026年12月のお知らせ）"),
    ("日の入り（松山）12月", U["sun_dec"], "12月1日17:00、12月15日17:02、12月31日17:10"),
    ("魚浩鮮魚店（オーナーの写真 2026-09-12）", "", "店の看板「魚浩鮮魚店」。商品のラベル「加工者 株式会社 魚浩 愛媛県宇和島市恵美須町2丁目2-7」。店先の立て看板「7時まで営業」。9:08〜9:10に店内で撮影（土曜）。公式サイトはなく、公式Xは @uokou911（検索で確認。中身はログインが必要で見られなかった）。開く時間・休みは確かめられず要確認"),
    ("フジ宇和島店（フジ公式）", U["fuji"], "愛媛県宇和島市恵美須町二丁目3番28号。営業時間 9:00〜22:00"),
]]

JR = link("info", "JR四国 列車運行情報", "JR Shikoku service status", U["jr_info"])
TOROKKO = link("official", "しまんトロッコ（JR四国）", "Shimanto Torocco (JR Shikoku, Japanese)", U["torokko"])
YODO = link("official", "予土線（JR四国）", "Yodo Line (JR Shikoku, Japanese)", U["yodo"])

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_TOROKKO_WINTER = notice(
    "冬はしまんトロッコが走りません", "No Shimanto Torocco in winter",
    "JR四国の運転日カレンダーでは、2026年12月〜2027年3月19日は運転日がなく、次は3月20日（土）から。同じ時刻の普通列車は毎日走るので、窓から四万十川を見る旅はそのままできます。",
    "JR Shikoku’s calendar shows no Torocco days from December 2026 to 19 March 2027; the next run is Saturday 20 March. The ordinary train at the same time runs every day, so you still see the Shimanto from the window.",
    U["torokko"], start="2026-11-30", to="2027-03-19")
N_DIA = notice(
    "ダイヤ改正", "Timetable change",
    "JR四国は例年3月ごろにダイヤ改正があります。このマップの時刻は2026年12月の時刻なので、乗る前に乗換案内やJR四国で確かめてください。",
    "JR Shikoku usually revises its timetable around March. The times on this map are for December 2026, so check a route planner or JR Shikoku before you travel.",
    U["jr_info"], start="2027-03-01")
N_NAGAYA = notice(
    "北の登城口は工事中（2027年3月まで）", "North entrance under repair (until March 2027)",
    "桑折氏武家長屋門の修理のため、北の登城口は右手の迂回路から上ります（歩いて上れます）。南の上り立ち門からは、城山郷土館までの道が暫定で通れます（児童公園へ下りる道は通行止め）。",
    "While the Koori Samurai Longhouse Gate is repaired, use the detour on the right at the north entrance (open on foot). From the south, the path from Noboritachi Gate to the Shiroyama local museum is provisionally open (the path down to the children’s park is closed).",
    U["castle"], to="2027-03-31")
N_TENSHA_WINTER = notice(
    "12月14日〜2月末は月曜休み", "Closed Mondays, 14 Dec–end Feb",
    "天赦園は、12月の第2月曜から2月末まで月曜が休み（祝日なら翌日）。12月28日〜1月1日も休みです。",
    "Tenshaen closes on Mondays from the second Monday of December to the end of February (the next day if Monday is a holiday), and 28 Dec–1 Jan.",
    U["tensha"], start="2026-12-07", to="2027-02-28")
N_KADOYA_THU = notice(
    "木曜のお昼は要確認", "Thursday lunch: please check",
    "お店の公式サイトでは昼も夜も毎日営業ですが、宇和島市観光物産協会の案内には「木曜は夜だけ」とあります。木曜のお昼は、同じかどやの弁天町店（駅から891m、11:00〜14:30、元日休み）が確実です。",
    "The restaurant’s own site says it opens for lunch and dinner every day, but the Uwajima tourist association lists it as dinner-only on Thursdays. On a Thursday, the Bentencho branch of Kadoya (891 m from the station, 11:00–14:30, closed 1 Jan) is the safe choice for lunch.",
    U["uwa_taimeshi"])
N_NEWYEAR = notice(
    "年末年始", "New Year",
    "かどや 本店は12月31日・1月1日、天赦園は12月28日〜1月1日、伊達博物館は12月29日〜1月3日、久礼大正町市場は1月1〜3日が休みです。",
    "Kadoya main shop closes 31 Dec–1 Jan, Tenshaen 28 Dec–1 Jan, the Date Museum 29 Dec–3 Jan, and Kure market 1–3 Jan.",
    start="2026-12-20", to="2027-01-03")
N_KURE_WED = notice(
    "水曜日は休みの店が多い", "Many shops close on Wednesdays",
    "市場の公式サイトのよくある質問に、水曜日が定休日のお店が多いとあります。",
    "The market’s FAQ says many shops close on Wednesdays.", U["kure_faq"])

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    matsuyama=dict(
        name=T("松山駅（出発）", "Matsuyama Station (start)"), kind=T("JR予讃線・特急宇和海", "JR Yosan Line, Uwakai limited express"),
        blurb=T("宇和島行きの特急宇和海は松山駅が始発。1時間25分ほどで宇和島に着きます。",
                "The Uwakai limited express starts here and reaches Uwajima in about 1 hr 25 min."),
        lat=33.839782, lng=132.750762,
        body=T("・街なかのホテルからは、大街道から路面電車の5系統でJR松山駅前まで13分、230円。\n"
               "・切符は「松山→高知（予土線経由）」の1枚の乗車券（5,380円）にします。区間ごとに買うより安く、100kmを超える乗車券なので、宇和島や窪川で改札を出ても（途中下車）そのまま使えます。この距離だと3日間有効（JR四国の案内）。特急に乗る区間は、別に特急券（自由席1,200円）が要ります。駅の窓口で「予土線経由で高知まで」と言えば通じます。\n"
               "・JRでは交通系ICカード（Suica・ICOCAなど）が使えません。JR四国でICOCAが使えるのは香川県の一部の区間だけです（JR四国、2024年3月現在）。\n"
               "・駅にコインロッカーがあります（JR四国の駅の案内）。",
               "• From central hotels, the No. 5 streetcar runs from Okaido to JR Matsuyama-ekimae in 13 minutes (¥230).\n"
               "• Buy one ticket “Matsuyama → Kochi via the Yodo Line” (¥5,380). It is cheaper than buying each leg, and because it is over 100 km you may leave the station on the way (at Uwajima or Kubokawa) and carry on with the same ticket; it is valid for 3 days (JR Shikoku rules). Limited-express legs need a separate express ticket (non-reserved ¥1,200 each). At the ticket office, “Yodo-sen keiyu, Kochi made” is enough.\n"
               "• IC cards (Suica, ICOCA, etc.) do not work on JR here: on JR Shikoku, ICOCA covers only part of Kagawa (JR Shikoku, March 2024).\n"
               "• The station has coin lockers (JR Shikoku station guide)."),
        gmaps=[gm("JR松山駅", "JR Matsuyama Station", 33.839782, 132.750762, "JR松山駅")],
        links=[JR, link("official", "JR四国 きっぷのご利用案内（途中下車）", "JR Shikoku ticket rules (stopovers)", U["kippu"], U["kippu_en"])],
        rows=[row("fee", "乗車券 松山→高知（予土線経由）5,380円。特急券（自由席）1,200円", "Ticket Matsuyama → Kochi via the Yodo Line ¥5,380; limited express (non-reserved) ¥1,200")],
        tip=T("時刻と運賃は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました（どちらも同じ時刻）。写真は2026年9月。",
              "Times and fares from a route planner for 3 and 5 December 2026 (same both days). Photos from September 2026.")),

    uwajima=dict(
        name=T("宇和島駅（うわじま）", "Uwajima Station"), kind=T("予讃線の終点・予土線の始発", "End of the Yosan Line, start of the Yodo Line"),
        caution=T("窪川まで行く予土線は1日4本（宇和島5:46・9:34・13:27・17:27発）", "Only four Yodo Line trains a day run through to Kubokawa (5:46, 9:34, 13:27, 17:27)"),
        blurb=T("駅前の通りにヤシの木が並ぶ、南の港町の駅。ここから予土線で四万十川へ向かいます。",
                "Palm trees line the street outside this southern port-town station, where the Yodo Line sets off for the Shimanto."),
        lat=33.225812, lng=132.567512,
        body=T("・宇和島から窪川まで通しで走る予土線は、1日4本だけ（5:46・9:34・13:27・17:27発、2026年12月の時刻）。ほかは江川崎か近永止まりです。乗り遅れると、次は4時間後。\n"
               "・駅にコインロッカーがあります（JR四国の駅の案内）。窪川駅にはないので、町を歩くあいだの荷物はここで。\n"
               "・トイレは改札の中と外にあります。予土線のトロッコ車両とホビートレインの車両にはトイレがないので、乗る前に駅で。\n"
               "・写真は2026年9月12日の朝。",
               "• Only four Yodo Line trains a day run all the way to Kubokawa (5:46, 9:34, 13:27, 17:27 in December 2026); the rest stop short at Ekawasaki or Chikanaga. Miss one and the next is four hours later.\n"
               "• The station has coin lockers (JR Shikoku station guide). Kubokawa has none, so leave your bags here while you walk the town.\n"
               "• Toilets inside and outside the gates. The Torocco car and the Hobby Trains have no toilet, so go before boarding.\n"
               "• Photos from the morning of 12 September 2026."),
        gmaps=[gm("宇和島駅", "Uwajima Station", 33.225812, 132.567512, "宇和島駅")],
        links=[link("info", "JR四国 宇和島駅の案内", "JR Shikoku: Uwajima Station (Japanese)", U["st_uwajima"]), YODO],
        rows=[row("train", "宇和島→窪川の直通：5:46・9:34・13:27・17:27発", "Through trains to Kubokawa: 5:46, 9:34, 13:27, 17:27")],
        tip=T("時刻はJRおでかけネットの時刻表（2026年11月29日）と乗換案内（2026年12月3日・5日）で確かめました。",
              "Times from the JR Odekake timetable (29 Nov 2026) and a route planner (3 and 5 Dec 2026).")),

    castle=dict(
        name=T("宇和島城（うわじまじょう）", "Uwajima Castle"), kind=T("江戸時代の天守が残る城", "Castle with an original Edo-period keep"),
        caution=T("天守は9:00〜16:00（3〜10月は17:00まで）。城山の門は11〜2月は17:00に閉まる", "Keep 9:00–16:00 (to 17:00 Mar–Oct). Gates close at 17:00 Nov–Feb"),
        blurb=T("町の真ん中の森の山の上に、小さな白い三重の天守。本丸からは宇和島の港と島が見えます。",
                "A small white three-storey keep on a wooded hill in the middle of town, with the harbour and islands below."),
        lat=33.219460, lng=132.565246,
        body=T("・江戸時代に建てられた天守が、そのまま残っています（国の重要文化財）。\n"
               "・駅から北の登城口まで歩いて15分、天守までは35分ほど（宇和島市の案内）。石段と坂が続くので、歩きやすい靴で。\n"
               "・天守は大人200円（65歳以上160円、高校生以下は無料）。休みはありません（台風などで閉めることはあります）。天守・伊達博物館・天赦園の3館共通券は700円。\n"
               "・日が暮れると、22時まで天守がライトアップされます。\n"
               "・写真は Wikimedia Commons（天守、本丸からの眺め、石垣と石段、上り立ち門、桜）。最後の1枚は2026年9月、町から城山を見上げたところ。",
               "• The keep is the original one built in the Edo period (a national Important Cultural Property).\n"
               "• From the station it is 15 minutes on foot to the north entrance and about 35 minutes to the keep (Uwajima City). Stone steps and slopes all the way, so wear good shoes.\n"
               "• Keep ¥200 (65+ ¥160, high-school age and under free). Open every day (may close for typhoons). A combined ticket for the keep, Date Museum and Tenshaen is ¥700.\n"
               "• After dark the keep is lit up until 22:00.\n"
               "• Photos from Wikimedia Commons (keep, view from the main enclosure, walls and steps, Noboritachi Gate, cherry blossom); the last is from September 2026, looking up at the castle hill from town."),
        gmaps=[gm("宇和島城 天守", "Uwajima Castle keep", 33.219460, 132.565246, "宇和島城"),
               gm("北の登城口（桑折氏武家長屋門）", "North entrance (Koori Gate)", 33.220924, 132.565152, "桑折氏武家長屋門")],
        links=[link("official", "宇和島城（宇和島市）", "Uwajima Castle (Uwajima City, Japanese)", U["castle"]),
               link("info", "アクセス・開城時間・料金", "Access, hours and fees (Japanese)", U["castle_guide"])],
        rows=[row("hours", "天守 9:00〜16:00（11〜2月）、9:00〜17:00（3〜10月）。城山の門 6:00〜17:00（11〜2月）、6:00〜18:30（3〜10月）",
                  "Keep 9:00–16:00 (Nov–Feb), 9:00–17:00 (Mar–Oct). Castle-hill gates 6:00–17:00 (Nov–Feb), 6:00–18:30 (Mar–Oct)"),
              row("fee", "天守 大人200円、65歳以上160円、高校生以下無料。3館共通券700円", "Keep ¥200 adults, ¥160 aged 65+, free for high-school age and under; combined ticket ¥700"),
              row("closed", "休みなし（台風などで臨時に閉めることあり）", "Open every day (may close for typhoons)")],
        notices=[N_NAGAYA],
        tip=T("時間・料金・道の様子は宇和島市の宇和島城のページ（2026年4月15日更新・7月31日のお知らせ）で確かめました。",
              "Hours, fees and path conditions from Uwajima City’s castle pages (updated 15 April and 31 July 2026).")),

    tensha=dict(
        name=T("天赦園（てんしゃえん）", "Tenshaen Garden"), kind=T("伊達家の庭園", "Garden of the Date lords"),
        caution=T("12月第2月曜〜2月末は月曜休み。8:30〜16:30（4〜6月は17:00まで）", "Closed Mondays mid-Dec to end Feb. 8:30–16:30 (to 17:00 Apr–Jun)"),
        blurb=T("池にかかる藤棚の太鼓橋と、伊達家の家紋にちなんで植えた竹。城の南にある、宇和島藩の伊達家の庭です。",
                "A wisteria-covered arched bridge over the pond and bamboo planted for the Date family crest, just south of the castle."),
        lat=33.21575, lng=132.56160,
        body=T("・池の上の太鼓橋は白玉藤の藤棚。伊達家の家紋「竹に雀」にちなんで、池のまわりに珍しい竹が植えてあります。花菖蒲は6月上旬が見ごろ（宇和島市観光物産協会）。\n"
               "・大人500円（高校生・65歳以上300円）。8:30〜16:30（4〜6月は17:00まで）。\n"
               "・となりの伊達博物館は9:00〜17:00（入館16:30まで）、火曜休み、500円。天守・伊達博物館・天赦園の3館共通券は700円。\n"
               "・駅から歩いて25分ほど。城の南の上り立ち門からは歩いて8分ほど。\n"
               "・写真は Wikimedia Commons。",
               "• The arched bridge over the pond carries a trellis of white wisteria. Rare bamboos surround the pond, a nod to the Date family crest of bamboo and sparrows. Irises peak in early June (Uwajima tourist association).\n"
               "• ¥500 (high-school students and 65+ ¥300). 8:30–16:30 (to 17:00 April–June).\n"
               "• Next door, the Date Museum: 9:00–17:00 (last entry 16:30), closed Tuesdays, ¥500. Combined ticket for the castle keep, museum and garden ¥700.\n"
               "• About 25 minutes on foot from the station, 8 minutes from Noboritachi Gate at the south of the castle.\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("天赦園", "Tenshaen", 33.21575, 132.56160, "天赦園 宇和島"),
               gm("伊達博物館", "Date Museum", 33.215980, 132.562659, "宇和島市立伊達博物館")],
        links=[link("info", "天赦園（うわじま観光ガイド）", "Tenshaen (Uwajima tourist guide, Japanese)", U["tensha"]),
               link("official", "伊達博物館（宇和島市）", "Date Museum (Uwajima City, Japanese)", U["datehaku"])],
        rows=[row("hours", "8:30〜16:30（4〜6月は8:30〜17:00）", "8:30–16:30 (8:30–17:00 April–June)"),
              row("fee", "大人500円、高校生・65歳以上300円、中学生200円、小学生100円", "¥500 adults, ¥300 high school and 65+, ¥200 junior high, ¥100 elementary"),
              row("closed", "12月第2月曜〜2月末の月曜（祝日なら翌日）、12月28日〜1月1日", "Mondays from the 2nd Monday of Dec to end Feb (next day if a holiday); 28 Dec–1 Jan")],
        notices=[N_TENSHA_WINTER],
        tip=T("時間・料金・休みは宇和島市観光物産協会の「うわじま観光ガイド」、伊達博物館は宇和島市のページ（2025年11月16日更新）で確かめました。",
              "Hours, fees and closures from the Uwajima tourist association’s guide; the museum from Uwajima City (updated 16 Nov 2025).")),

    kadoya=dict(
        name=T("かどや 本店（宇和島鯛めし）", "Kadoya main shop (Uwajima tai-meshi)"), kind=T("宇和島鯛めしの店", "Sea bream rice restaurant"),
        caution=T("昼11:00〜14:30（L.O.14:00）、夜17:00〜21:00（L.O.20:30）。木曜のお昼は下のお知らせを", "Lunch 11:00–14:30 (L.O. 14:00), dinner 17:00–21:00 (L.O. 20:30). Thursday lunch: see the notice"),
        blurb=T("宇和島鯛めしは、鯛のお刺身を卵入りのたれにからめて、ごはんにのせて食べる宇和島の料理。駅から歩いて3分。",
                "Uwajima tai-meshi: raw sea bream dipped in an egg sauce and spooned over rice. Three minutes from the station."),
        lat=33.22552, lng=132.56583,
        body=T("・宇和島鯛めしは、炊き込みごはんではありません。生の鯛の切り身を、卵を溶いたたれにからめて、温かいごはんにのせます。\n"
               "・駅から歩いて3分。お店の公式サイトでは、昼11:00〜14:30（ラストオーダー14:00）、夜17:00〜21:00（20:30）、休みは12月31日と1月1日。駐車場はありません。\n"
               "・写真は、宇和島のかどやで撮られた鯛めし（Wikimedia Commons）。",
               "• Uwajima tai-meshi is not rice cooked with fish: slices of raw sea bream are mixed with a sauce of beaten egg and poured over warm rice.\n"
               "• Three minutes on foot from the station. The restaurant’s website lists lunch 11:00–14:30 (last order 14:00), dinner 17:00–21:00 (20:30), closed 31 Dec and 1 Jan.\n"
               "• Photo: tai-meshi at Kadoya in Uwajima (Wikimedia Commons)."),
        gmaps=[gm("かどや 本店", "Kadoya main shop", 33.22552, 132.56583, "かどや 本店 宇和島 鶴島町"),
               gm("かどや 弁天町店", "Kadoya Bentencho", 33.224239, 132.558446, "かどや 弁天町店 宇和島")],
        links=[link("official", "かどや 本店（公式）", "Kadoya main shop (official, Japanese)", U["kadoya"]),
               link("official", "かどや 弁天町店（公式）", "Kadoya Bentencho (official, Japanese)", U["kadoya_benten"])],
        rows=[row("hours", "11:00〜14:30（L.O.14:00）、17:00〜21:00（L.O.20:30）", "11:00–14:30 (L.O. 14:00), 17:00–21:00 (L.O. 20:30)"),
              row("closed", "12月31日・1月1日", "31 Dec and 1 Jan")],
        notices=[N_KADOYA_THU],
        tip=T("時間と休みは、お店の公式サイト（かどやグループ）と宇和島市観光物産協会の案内で確かめました。",
              "Hours and closures from the restaurant group’s website and the Uwajima tourist association.")),

    uoko=dict(
        name=T("魚浩鮮魚店（お刺身）", "Uokou fish shop (sashimi)"), kind=T("町の魚屋さん", "Town fishmonger"),
        caution=T("開く時間と休みの日は要確認（2026年9月の店先の看板は「7時まで営業」）", "Opening time and closing days unconfirmed (the sign in September 2026 said “open until 7”)"),
        blurb=T("安くておいしいお刺身が並ぶ、おすすめの魚屋さん。向かいのスーパーの白ごはんと合わせて、予土線の中のお昼に。",
                "Recommended: a town fishmonger with cheap, good sashimi. Add white rice from the supermarket opposite for lunch on the Yodo Line."),
        lat=33.22507, lng=132.56466,
        body=T("・安くておいしいお刺身が並ぶ、おすすめの魚屋さんです。魚やタコのお刺身のほか、ハモの湯引きや手づくりのちらし寿司も。2026年9月の値札では、宇和海産のタコのお刺身が500円、ハモの湯引きが400円（どちらも税込）。\n"
               "・お刺身をここで、白ごはんを向かいのフジ宇和島店（9:00〜22:00、フジの公式サイト）で買って、予土線の中で川を見ながら食べるのがおすすめです。お箸やしょうゆがつくかは、買うときに確かめてください。\n"
               "・天気のいい日は、公園のベンチで食べるのもおすすめです。ごみは持ち帰ってください。\n"
               "・2026年9月の店先の看板は「7時まで営業」。開く時間と休みの日は確かめられませんでした（要確認）。\n"
               "・宇和島駅から歩いて5分ほど。\n"
               "・1枚目の写真は、お刺身を白ごはんにのせたところ。",
               "• Recommended: a town fishmonger with cheap, good sashimi of fish and octopus, plus blanched pike conger (hamo) and home-made chirashi-zushi. Price tags in September 2026: Uwa Sea octopus sashimi ¥500, hamo ¥400 (tax included).\n"
               "• Our tip: buy sashimi here and white rice at Fuji Uwajima opposite (9:00–22:00, Fuji’s website), and eat it on the Yodo Line with the river outside. Ask when you buy whether chopsticks and soy sauce come with it.\n"
               "• On a fine day, a park bench works well too. Please take your rubbish with you.\n"
               "• In September 2026 the sign outside said “open until 7”. Opening time and closing days could not be confirmed (please check).\n"
               "• About 5 minutes on foot from Uwajima Station.\n"
               "• The first photo shows the sashimi laid on white rice."),
        gmaps=[gm("魚浩鮮魚店", "Uokou fish shop", 33.22507, 132.56466, "魚浩鮮魚店 宇和島"),
               gm("フジ宇和島店", "Fuji Uwajima (supermarket)", 33.225036, 132.564088, "フジ宇和島店")],
        links=[link("official", "魚浩鮮魚店（公式X）", "Uokou fish shop (official X, Japanese)", U["uoko_x"]),
               link("official", "フジ宇和島店（公式）", "Fuji Uwajima (official, Japanese)", U["fuji"])],
        rows=[row("hours", "2026年9月の店先の看板では「7時まで営業」。開く時間と休みは要確認", "Sign in September 2026: “open until 7”. Opening time and closing days unconfirmed"),
              row("hours", "フジ宇和島店（白ごはん）9:00〜22:00", "Fuji Uwajima (white rice) 9:00–22:00")],
        verified=False,
        tip=T("店名と住所は商品のラベル（株式会社 魚浩、恵美須町2丁目2-7）、営業の看板と値札は2026年9月の写真、フジ宇和島店の時間はフジの公式サイト（2026年11月30日）で確かめました。",
              "Name and address from the product labels; the sign and prices from photos taken in September 2026; Fuji’s hours from its website (30 November 2026).")),

    yodo=dict(
        name=T("予土線と江川崎駅（えかわさき）", "The Yodo Line and Ekawasaki Station"), kind=T("予土線（しまんとグリーンライン）", "JR Yodo Line (Shimanto Green Line)"),
        caution=T("交通系ICカードは使えない。トロッコ車両とホビートレインにはトイレがない", "No IC cards. No toilet on the Torocco car or the Hobby Trains"),
        blurb=T("宇和島を出ると広見川に沿って山へ。江川崎から先は、四万十川に沿って走ります。",
                "From Uwajima the line follows the Hiromi River into the hills; from Ekawasaki it runs beside the Shimanto."),
        lat=33.178114, lng=132.783136,
        body=T("・宇和島〜窪川は2時間〜2時間50分ほど、普通列車で2,040円（「松山→高知（予土線経由）」の乗車券なら追加はいりません）。\n"
               "・しまんトロッコ：春〜秋の土日祝を中心に、宇和島9:34発（2号）と窪川13:15発（1号）の普通列車に、窓のないトロッコ車両がつきます。トロッコに乗れるのは、当分の間、2号は半家〜土佐大正、1号は土佐昭和〜半家だけ。ほかの区間は、つながっている普通の車両に乗ります。トロッコには座席指定券（530円）が要り、乗る日の1か月前の10時から、駅のみどりの窓口や旅行会社、JR四国のネット予約で買えます。車内販売があり、日によってボランティアのガイドが乗ります。\n"
               "・2026年の運転日は、春〜夏が4〜9月の土日祝と8・9月の金曜、秋が10・11月の土日祝で、11月29日が最後。次は2027年3月20日から（JR四国）。トロッコのない日も、同じ時刻の列車は毎日走ります。\n"
               "・予土線には、かっぱの「海洋堂ホビートレイン かっぱうようよ号」と、0系新幹線の形の「鉄道ホビートレイン」も走ります。2026年9月のJR四国の案内では、宇和島13:27発がかっぱうようよ号、窪川9:39発と宇和島17:27発が鉄道ホビートレイン（車両は予告なく変わることがあります）。\n"
               "・江川崎駅のそばに道の駅よって西土佐（7:30〜18:00）。しまんトロッコ2号の日は、ここの四万十牛の丼「にしべん」（700円、乗る日の3日前までに道の駅へ電話予約）を江川崎駅で受け取れます。\n"
               "・写真は2026年9月12日、しまんトロッコ2号に乗った日（江川崎駅、窪川駅のトロッコ車両、宇和島駅）。",
               "• Uwajima to Kubokawa takes 2 hours to 2 hours 50 minutes on a local train, ¥2,040 (nothing extra on a “Matsuyama → Kochi via the Yodo Line” ticket).\n"
               "• Shimanto Torocco: mainly on weekends and holidays from spring to autumn, an open-sided trolley car is added to the 9:34 from Uwajima (No. 2) and the 13:15 from Kubokawa (No. 1). For now you can ride the trolley car only between Hage and Tosa-Taisho on No. 2, and between Tosa-Showa and Hage on No. 1; for the rest you sit in the ordinary car attached. The trolley needs a seat ticket (¥530), on sale from 10:00 one month before at JR ticket offices, travel agents and JR Shikoku’s online booking. Local goods are sold on board, and volunteer guides ride on some days.\n"
               "• In 2026 it ran on weekends and holidays from April to September (plus Fridays in August and September) and in October–November, ending on 29 November; the next season starts 20 March 2027 (JR Shikoku). On other days the same trains run as ordinary trains.\n"
               "• The line also has the kappa-themed Kaiyodo Hobby Train and the “Railway Hobby Train” shaped like the first Shinkansen. JR Shikoku’s September 2026 list has the kappa train on the 13:27 from Uwajima and the Railway Hobby Train on the 9:39 from Kubokawa and the 17:27 from Uwajima (cars can change without notice).\n"
               "• Michi-no-Eki Yotte Nishitosa (7:30–18:00) is beside Ekawasaki Station. On Torocco No. 2 days you can collect its Shimanto beef rice bowl “Nishiben” (¥700) at Ekawasaki Station if you phone the roadside station at least three days ahead (Japanese).\n"
               "• Photos from 12 September 2026, a Torocco No. 2 day (Ekawasaki, the trolley car at Kubokawa, Uwajima)."),
        gmaps=[gm("江川崎駅", "Ekawasaki Station", 33.178114, 132.783136, "江川崎駅")],
        links=[TOROKKO, link("official", "しまんトロッコのネット予約（JR四国）", "Torocco online booking (JR Shikoku, Japanese)", U["torokko_web"]), YODO],
        rows=[row("fee", "宇和島→窪川 2,040円。しまんトロッコの座席指定券 530円（こども260円）", "Uwajima → Kubokawa ¥2,040. Torocco seat ticket ¥530 (children ¥260)")],
        notices=[N_TOROKKO_WINTER],
        tip=T("トロッコの運転日・時刻・料金・乗れる区間はJR四国のしまんトロッコのページ、ホビートレインはJR四国の予土線のページ（2026年9月現在の情報）で確かめました。",
              "Torocco days, times, fares and sections from JR Shikoku’s Torocco page; the Hobby Trains from its Yodo Line page (as of September 2026).")),

    river=dict(
        name=T("四万十川の車窓（江川崎〜土佐大正）", "The Shimanto from the train (Ekawasaki–Tosa-Taisho)"), kind=T("列車の窓から見る川と沈下橋", "River and low bridges from the window"),
        blurb=T("線路は四万十川を何度も渡り、川を右に左に見ながら走ります。欄干のない低い沈下橋も見えます。",
                "The line crosses the Shimanto again and again, the river switching from side to side, with low parapet-less bridges along the way."),
        lat=33.2145, lng=132.9050,
        body=T("・JR四国の案内のとおり、江川崎〜土佐大正のあいだは四万十川に沿って走り、川の流れや沈下橋（大水のときは水の下に沈む、欄干のない橋）が見えます。川は右にも左にも出てくるので、窓の外を両側とも。\n"
               "・土佐昭和駅のそばでは、鉄橋・道路の橋・沈下橋が並んで見えます（4枚目、Wikimedia Commons）。\n"
               "・写真は2026年9月12日、しまんトロッコ2号の窓から。",
               "• As JR Shikoku says, between Ekawasaki and Tosa-Taisho the line follows the Shimanto: you see the river and its chinka-bashi, low bridges without parapets that go under water in a flood. The river appears on both sides, so watch both windows.\n"
               "• Near Tosa-Showa Station a railway bridge, a road bridge and a low chinka-bashi sit side by side (4th photo, Wikimedia Commons).\n"
               "• Photos from the Torocco No. 2 on 12 September 2026."),
        gmaps=[gm("土佐昭和駅", "Tosa-Showa Station", 33.2165, 132.9068, "土佐昭和駅"),
               gm("半家駅", "Hage Station", 33.201536, 132.791531, "半家駅")],
        links=[YODO, TOROKKO],
        rows=[],
        notices=[N_TOROKKO_WINTER],
        tip=T("区間の説明はJR四国の予土線のページで確かめました。時刻は乗換案内（2026年12月3日・5日）。",
              "Route description from JR Shikoku’s Yodo Line page; times from a route planner (3 and 5 Dec 2026).")),

    kubokawa=dict(
        name=T("窪川駅（くぼかわ）", "Kubokawa Station"), kind=T("予土線と土讃線の乗りかえ", "Change between the Yodo and Dosan lines"),
        caution=T("コインロッカーはありません", "No coin lockers"),
        blurb=T("四万十町の中心の駅。予土線はここまで。高知へは特急あしずり・しまんとで1時間10分ほど。",
                "The main station of Shimanto Town and the end of the Yodo Line. Limited expresses reach Kochi in about 70 minutes."),
        lat=33.212425, lng=133.137357,
        body=T("・窪川→高知は特急で2,840円（乗車券1,640円＋自由席1,200円）。「松山→高知（予土線経由）」の乗車券があれば、特急券だけ買い足します。\n"
               "・駅にコインロッカーはありません（JR四国の駅の案内）。\n"
               "・歩いて10分ほどのところに、四国八十八か所の37番札所・岩本寺。\n"
               "・写真は2026年9月12日。",
               "• Kubokawa → Kochi by limited express is ¥2,840 (¥1,640 fare + ¥1,200 non-reserved). With a “via the Yodo Line” ticket you only add the express ticket.\n"
               "• No coin lockers (JR Shikoku station guide).\n"
               "• Iwamoto-ji, temple 37 of the Shikoku pilgrimage, is about 10 minutes’ walk away.\n"
               "• Photos from 12 September 2026."),
        gmaps=[gm("窪川駅", "Kubokawa Station", 33.212425, 133.137357, "窪川駅")],
        links=[JR, link("info", "JR四国 窪川駅の案内", "JR Shikoku: Kubokawa Station (Japanese)", U["st_kubokawa"])],
        rows=[row("fee", "窪川→高知 特急2,840円（乗車券1,640円＋自由席1,200円）", "Kubokawa → Kochi ¥2,840 by limited express (¥1,640 + ¥1,200)")],
        tip=T("時刻と運賃は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました。", "Times and fares from a route planner for 3 and 5 December 2026.")),

    iwamotoji=dict(
        name=T("岩本寺（いわもとじ）", "Iwamoto-ji Temple"), kind=T("四国八十八か所 37番札所", "Temple 37 of the Shikoku pilgrimage"),
        blurb=T("本堂の天井に575枚の絵。花や鳥のあいだに、マリリン・モンローもいます。",
                "575 paintings on the main hall ceiling: flowers, birds, and Marilyn Monroe."),
        lat=33.208173, lng=133.134667,
        body=T("・本堂の天井絵は、1978年に本堂を新しくしたとき、全国から募った575枚（お寺の公式サイト）。境内のあちこちに、アーティスト SHETA のポップアートもあります。大師堂は200年ほど前の建物です。\n"
               "・窪川駅から歩いて10分ほど（約600m）。拝観の時間と料金は、お寺の公式サイトに書かれていません（要確認）。\n"
               "・宿坊があります（要予約）。\n"
               "・写真は Wikimedia Commons。",
               "• The ceiling of the main hall, rebuilt in 1978, holds 575 paintings sent in from all over Japan (temple website). Pop art by the artist SHETA is dotted around the grounds; the Daishi hall is about 200 years old.\n"
               "• About 10 minutes (600 m) on foot from Kubokawa Station. Visiting hours and fees are not given on the temple’s website (please check).\n"
               "• The temple has pilgrim lodging (booking required).\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("岩本寺", "Iwamoto-ji", 33.208173, 133.134667, "岩本寺 四万十町")],
        links=[link("official", "岩本寺（公式）", "Iwamoto-ji (official)", U["iwamotoji"], U["iwamotoji_en"])],
        rows=[row("hours", "拝観の時間は公式サイトに書かれていない（要確認）", "Hours not given on the official site (please check)")],
        verified=False,
        tip=T("天井絵と建物のことはお寺の公式サイトで確かめました。歩く時間は地図（OpenStreetMap）の道のりから。",
              "Ceiling and buildings from the temple website; walking time from OpenStreetMap.")),

    kure=dict(
        name=T("久礼大正町市場（くれ たいしょうまち いちば）", "Kure Taisho-machi Market"), kind=T("鰹の港町の市場（お昼）", "Market in a bonito port (lunch)"),
        caution=T("水曜は休みの店が多い。10時〜15時ごろの店が多く、食堂は予約なし", "Many shops close on Wednesdays. Most open about 10:00–15:00; no bookings at the eateries"),
        blurb=T("鰹の一本釣りの港町。屋根のついた細い通りに、とれたての鰹が並びます。",
                "A pole-and-line bonito port, where fresh fish is laid out along a narrow covered street."),
        lat=33.329073, lng=133.230696,
        body=T("・2025年9月のお昼に行き、市場の中で鰹のたたきとお刺身の定食を食べました。\n"
               "・土佐久礼駅から歩いて10分ほど。営業は昼前〜夕方で、10時〜15時ごろの店が多く、水曜日は休みの店が多いです（市場の公式サイト）。1月1〜3日と、海が荒れて漁に出られない日は休み（中土佐町）。\n"
               "・食堂は予約を受けていません。\n"
               "・写真は2025年9月。",
               "• I went for lunch in September 2025 and had a set of seared bonito and sashimi inside the market.\n"
               "• About ten minutes on foot from Tosa-Kure Station. Shops open from late morning to early evening, most roughly 10:00–15:00, and many close on Wednesdays (market website). Closed 1–3 January and on days when rough seas stop the boats (Nakatosa Town).\n"
               "• The eateries don’t take bookings.\n"
               "• Photos from September 2025."),
        gmaps=[gm("久礼大正町市場", "Kure Taisho-machi Market", 33.329073, 133.230696, "久礼大正町市場"),
               gm("土佐久礼駅", "Tosa-Kure Station", 33.329040, 133.226692, "土佐久礼駅")],
        links=[link("official", "久礼大正町市場（公式）", "Kure Taisho-machi Market (official, Japanese)", U["kure"]),
               link("info", "久礼大正町市場（中土佐町）", "Kure market (Nakatosa Town, Japanese)", U["nakatosa"])],
        rows=[row("hours", "昼前〜夕方（10時〜15時ごろの店が多い）", "Late morning to early evening (most shops about 10:00–15:00)"),
              row("closed", "1月1〜3日、海が荒れて漁に出られない日。水曜休みの店が多い", "1–3 Jan and rough-sea days; many shops close on Wednesdays")],
        notices=[N_KURE_WED],
        tip=T("私が実際に行った市場です。時間と休みは中土佐町のサイトと市場の公式サイトで確かめました。",
              "A place I’ve been to myself. Hours and closing days from Nakatosa Town and the market’s website.")),

    kochi=dict(
        name=T("高知駅（到着）", "Kochi Station (arrival)"), kind=T("JR土讃線", "JR Dosan Line"),
        blurb=T("高知の夜は、ひろめ市場か、藁で焼く鰹のたたきの店へ。",
                "In Kochi, spend the evening at Hirome Market or over straw-seared bonito."),
        lat=33.56721, lng=133.54349,
        body=T("・駅前から路面電車で、はりまや橋・ひろめ市場のあたりへ（市内230円）。\n"
               "・ひろめ市場は月〜土10:00〜23:00、日9:00〜23:00（店ごとに違う）。鰹のたたきの明神丸 本店は17:00〜23:30（ラストオーダー23:00）、月曜休み。高知の1日は、このサイトの「高知の1日」のマップへ。\n"
               "・駅にコインロッカーがあります（JR四国の駅の案内）。\n"
               "・写真は2025年9月。",
               "• From the station, take the streetcar to Harimaya-bashi and Hirome Market (¥230 in the city zone).\n"
               "• Hirome Market: Mon–Sat 10:00–23:00, Sun 9:00–23:00 (stalls vary). Myojinmaru main shop for straw-seared bonito: 17:00–23:30 (last order 23:00), closed Mondays. For a full day in Kochi, see the “A day in Kochi” map on this site.\n"
               "• The station has coin lockers (JR Shikoku station guide).\n"
               "• Photos from September 2025."),
        gmaps=[gm("JR高知駅", "JR Kochi Station", 33.56721, 133.54349, "JR高知駅"),
               gm("ひろめ市場", "Hirome Market", 33.56045, 133.53569, "ひろめ市場")],
        links=[link("info", "高知の1日（このサイトのマップ）", "A day in Kochi (map on this site)", U["kochi_map"]),
               link("official", "ひろめ市場（公式）", "Hirome Market (official, Japanese)", U["hirome"])],
        rows=[row("hours", "ひろめ市場 月〜土10:00〜23:00、日9:00〜23:00", "Hirome Market Mon–Sat 10:00–23:00, Sun 9:00–23:00")],
        tip=T("ひろめ市場は公式サイト、明神丸は Visit Kochi と公式サイトのお知らせで確かめました（2026年11月）。",
              "Hirome Market from its website; Myojinmaru from Visit Kochi and the shop’s notices (November 2026).")),
)

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
LATE = dict(
    file="shimanto.json", course="late",
    order=["matsuyama", "uwajima", "castle", "tensha", "kadoya", "uoko", "yodo", "river", "kubokawa", "iwamotoji", "kochi"],
    picks=["castle", "tensha", "kadoya", "uoko", "iwamotoji"],
    default=["castle", "kadoya"],
    spots=dict(
        matsuyama=dict(
            pre=T("8時半すぎにホテルを出て、9:07発の特急宇和海7号（自由席）で宇和島へ。毎日同じ時刻で、宇和島10:30着。大街道からは8:32発の路面電車（5系統）でJR松山駅前8:45着。",
                  "Leave the hotel after 8:30 for the 9:07 Uwakai 7 limited express (non-reserved) to Uwajima, arriving 10:30, same every day. From Okaido, the 8:32 No. 5 streetcar reaches JR Matsuyama-ekimae at 8:45."),
            time=(DEP, "松山9:07 → 宇和島10:30", "Matsuyama 9:07 → Uwajima 10:30")),
        uwajima=dict(
            pre=T("宇和島10:30着。荷物はコインロッカーへ。帰りの予土線は13:27発なので、それまでの3時間で城とお昼を。",
                  "Arrive 10:30 and put your bags in a locker. The Yodo Line train leaves at 13:27, giving you three hours for the castle and lunch."),
            time=(VIS, "10:30〜10:40", "10:30–10:40")),
        castle=dict(
            pre=T("駅から北の登城口へ歩いて15分、石段を上って天守まで35分ほど。天守を見たら、北の登城口へ下りて、お昼へ。",
                  "Fifteen minutes on foot to the north entrance, then up the stone steps: about 35 minutes to the keep. Afterwards, come back down the north side for lunch."),
            time=(VIS, "10:40〜11:55", "10:40–11:55")),
        tensha=dict(
            pre=T("城と両方入れると忙しい日になります（下の一言）。天赦園だけにするなら、駅から歩いて25分。",
                  "Doing this and the castle makes for a busy morning (see the note below). On its own, it is 25 minutes’ walk from the station."),
            time=(VIS, "10:55〜11:25（選んだとき）", "10:55–11:25 (if chosen)")),
        kadoya=dict(
            pre=T("北の登城口から歩いて10分。お昼のあと駅へ戻って、13:20までに列車へ。列車の中は食べ物が買えないので、飲み物もここで。",
                  "Ten minutes’ walk from the north entrance. After lunch, be back on the platform by 13:20. You can’t buy food on the train, so get drinks now."),
            time=(VIS, "12:05〜12:55", "12:05–12:55")),
        uoko=dict(
            pre=T("かどやの代わりに、ここでお刺身、向かいのフジ宇和島店で白ごはんを買って、13:27の列車の中で川を見ながら食べる手もあります。駅まで歩いて5分。",
                  "Instead of Kadoya, you can buy sashimi here and white rice at Fuji opposite, and eat on the 13:27 train with the river outside. Five minutes’ walk to the station."),
            time=(VIS, "12:05〜13:15（選んだとき）", "12:05–13:15 (if chosen)")),
        yodo=dict(
            pre=T("13:27発の窪川行き。2026年9月のJR四国の案内では、この列車は「かっぱうようよ号」（トイレなし）。江川崎14:35着、ここから四万十川沿いへ。",
                  "The 13:27 for Kubokawa. JR Shikoku’s September 2026 list has the kappa Hobby Train on this run (no toilet). Ekawasaki at 14:35, where the Shimanto begins."),
            time=(MOV, "宇和島13:27 → 江川崎14:35", "Uwajima 13:27 → Ekawasaki 14:35")),
        river=dict(
            pre=T("江川崎14:35、半家14:44、土佐大正15:07。この列車にはトロッコはつきません。午後の光の川を窓から。",
                  "Ekawasaki 14:35, Hage 14:44, Tosa-Taisho 15:07. No trolley car on this train: watch the river in the afternoon light from the window."),
            time=(VIS, "江川崎14:35 → 土佐大正15:07（車窓）", "Ekawasaki 14:35 → Tosa-Taisho 15:07 (from the train)")),
        kubokawa=dict(
            pre=T("窪川15:34着。15:56発の特急あしずり12号（自由席）で高知17:04着。",
                  "Arrive Kubokawa 15:34 and change to the 15:56 Ashizuri 12 limited express (non-reserved), reaching Kochi at 17:04."),
            time=(MOV, "窪川15:34着 → 15:56発", "Kubokawa 15:34 → 15:56")),
        iwamotoji=dict(
            pre=T("寄るなら、窪川から歩いて10分。高知へは17:19発の特急あしずり14号で18:29着になります。",
                  "If you go, it is 10 minutes’ walk from Kubokawa. You then take the 17:19 Ashizuri 14, arriving in Kochi at 18:29."),
            time=(VIS, "15:45〜16:50（選んだとき）", "15:45–16:50 (if chosen)")),
        kochi=dict(
            pre=T("高知17:04着（岩本寺に寄った日は18:29着）。ホテルに荷物を置いて、夜の高知へ。",
                  "Arrive Kochi 17:04 (18:29 if you stopped at Iwamoto-ji). Drop your bags at the hotel and head out."),
            time=(ARR, "高知17:04", "Kochi 17:04")),
    ),
)

EARLY = dict(
    file="shimanto-early.json", course="early",
    order=["matsuyama", "uwajima", "castle", "uoko", "yodo", "river", "kubokawa", "iwamotoji", "kure", "kochi"],
    picks=["castle", "uoko", "iwamotoji", "kure"],
    default=["uoko", "kure"],
    spots=dict(
        matsuyama=dict(
            pre=T("宇和島9:34発の予土線（トロッコの日は「しまんトロッコ2号」）に合わせて、松山6:49発の特急宇和海3号（自由席）へ。宇和島8:14着、毎日同じ時刻。大街道からは6:27発の路面電車（5系統）でJR松山駅前6:40着なので、切符は前の日に買っておくと安心。駅の近くに泊まると楽です。",
                  "To make the 9:34 Yodo Line train from Uwajima (the Torocco No. 2 on running days), take the 6:49 Uwakai 3 limited express (non-reserved), arriving Uwajima 8:14, same every day. From Okaido, the 6:27 No. 5 streetcar reaches JR Matsuyama-ekimae at 6:40, so buy your ticket the day before. Staying near the station makes this easier."),
            time=(DEP, "松山6:49 → 宇和島8:14", "Matsuyama 6:49 → Uwajima 8:14")),
        uwajima=dict(
            pre=T("宇和島8:14着。9:34の列車まで1時間20分。駅前のヤシの通りや商店街を歩いて、9時になったら、列車の中で食べるお刺身と白ごはんを買いに（トロッコの日は車内販売もあります）。トイレは駅で。",
                  "Arrive 8:14, with 80 minutes before the 9:34. Walk the palm-lined street and the arcade, then at 9:00 go and buy sashimi and white rice to eat on the train (on Torocco days there are sales on board). Use the station toilets before boarding."),
            time=(VIS, "8:14〜9:25", "8:14–9:25")),
        castle=dict(
            pre=T("城山の門は朝6時から開いています。天守の中は9時からなので、この朝は外から。駅から天守まで35分ほどかかるので、9:00には下り始めて9:25までに駅へ。",
                  "The castle hill opens at 6:00, but the keep only at 9:00, so this morning you see it from outside. The keep is about 35 minutes from the station: start down by 9:00 and be back by 9:25."),
            time=(VIS, "8:20〜9:25（選んだとき）", "8:20–9:25 (if chosen)")),
        uoko=dict(
            pre=T("フジ宇和島店が開く9:00に白ごはんを買って、向かいの魚浩でお刺身を。9:20には駅へ（歩いて5分）。魚浩が開く時間は要確認です。",
                  "Buy white rice at Fuji Uwajima when it opens at 9:00, then sashimi at Uokou opposite. Head to the station by 9:20 (5 minutes’ walk). Uokou’s opening time is unconfirmed."),
            time=(VIS, "9:00〜9:20", "9:00–9:20")),
        yodo=dict(
            pre=T("9:34発の窪川行き（トロッコの日は「しまんトロッコ2号」）。江川崎10:41着・10:45発。トロッコの日は、予約した「にしべん」をここで受け取ります。",
                  "The 9:34 for Kubokawa (Torocco No. 2 on running days). Ekawasaki 10:41–10:45; on Torocco days, collect your pre-ordered Nishiben here."),
            time=(MOV, "宇和島9:34 → 江川崎10:45", "Uwajima 9:34 → Ekawasaki 10:45")),
        river=dict(
            pre=T("半家10:54、土佐昭和11:08、土佐大正11:42発。トロッコの日は、半家〜土佐大正のあいだだけトロッコ車両に乗れます（座席指定券が要ります）。宇和島で買ったお刺身は、川を見ながら。",
                  "Hage 10:54, Tosa-Showa 11:08, Tosa-Taisho dep. 11:42. On Torocco days you can ride the trolley car between Hage and Tosa-Taisho (seat ticket required). Eat the sashimi from Uwajima with the river going by."),
            time=(VIS, "半家10:54 → 土佐大正11:42（車窓）", "Hage 10:54 → Tosa-Taisho 11:42 (from the train)")),
        kubokawa=dict(
            pre=T("窪川12:11着。12:33発の普通列車で土佐久礼13:01着（430円、乗車券を通しで買っていれば追加なし）。",
                  "Arrive Kubokawa 12:11 and take the 12:33 local to Tosa-Kure, arriving 13:01 (¥430, nothing extra on a through ticket)."),
            time=(MOV, "窪川12:11着 → 12:33発", "Kubokawa 12:11 → 12:33")),
        iwamotoji=dict(
            pre=T("寄るなら、窪川から歩いて10分。そのあとは13:56発の特急あしずり10号へ（土佐久礼14:11着、高知15:05着）。",
                  "If you go, it is 10 minutes’ walk from Kubokawa. Then take the 13:56 Ashizuri 10 (Tosa-Kure 14:11, Kochi 15:05)."),
            time=(VIS, "12:20〜13:45（選んだとき）", "12:20–13:45 (if chosen)")),
        kure=dict(
            pre=T("土佐久礼13:01着、駅から歩いて10分。お昼のあとは14:12発の特急あしずり10号へ（駅まで10分）。",
                  "Arrive Tosa-Kure 13:01; the market is 10 minutes’ walk. After lunch, catch the 14:12 Ashizuri 10 (10 minutes back to the station)."),
            time=(VIS, "13:10〜14:00", "13:10–14:00")),
        kochi=dict(
            pre=T("高知15:05着。高知城に行くなら、高知駅前15:13発の路面電車（はりまや橋で乗りかえ）で高知城前15:29着。最終入館は16:30。夜はひろめ市場へ。",
                  "Arrive Kochi 15:05. For Kochi Castle, the 15:13 streetcar from Kochi-ekimae (change at Harimaya-bashi) reaches Kochijo-mae at 15:29; last entry 16:30. Evening at Hirome Market."),
            time=(ARR, "高知15:05", "Kochi 15:05")),
    ),
)

WEST = dict(
    file="shimanto-west.json", course="west",
    order=["kochi", "kure", "kubokawa", "river", "yodo", "uwajima", "castle", "uoko", "kadoya", "matsuyama"],
    picks=["kure", "castle", "uoko", "kadoya"],
    default=["kure", "castle", "kadoya"],
    spots=dict(
        kochi=dict(
            name=T("高知駅（出発）", "Kochi Station (start)"),
            pre=T("9時半ごろホテルを出て、高知駅9:51発の特急あしずり1号（自由席）で土佐久礼10:39着。切符は「高知→松山（予土線経由）」の乗車券（5,380円）と、特急券（自由席1,200円）を。宇和島から松山までの特急券は、宇和島駅で買えます。",
                  "Leave the hotel around 9:30 for the 9:51 Ashizuri 1 limited express (non-reserved) to Tosa-Kure, arriving 10:39. Buy a “Kochi → Matsuyama via the Yodo Line” ticket (¥5,380) plus an express ticket (non-reserved ¥1,200); the express ticket from Uwajima to Matsuyama can be bought at Uwajima Station."),
            body=T("・交通系ICカード（Suica・ICOCAなど）は、高知のJRでは使えません。JR四国でICOCAが使えるのは香川県の一部の区間だけです（JR四国、2024年3月現在）。\n"
                   "・100kmを超える乗車券なので、土佐久礼・窪川・宇和島で改札を出ても（途中下車）そのまま使えます。この距離だと3日間有効（JR四国の案内）。\n"
                   "・駅にコインロッカーがあります（JR四国の駅の案内）。\n"
                   "・写真は2025年9月。",
                   "• IC cards (Suica, ICOCA, etc.) do not work on JR in Kochi: on JR Shikoku, ICOCA covers only part of Kagawa (JR Shikoku, March 2024).\n"
                   "• The ticket is over 100 km, so you may leave the station at Tosa-Kure, Kubokawa and Uwajima and carry on; it is valid for 3 days (JR Shikoku rules).\n"
                   "• The station has coin lockers (JR Shikoku station guide).\n"
                   "• Photos from September 2025."),
            blurb=T("高知駅から特急で鰹の港町・久礼へ。予土線に乗りかえて、四万十川に沿って宇和島へ向かいます。",
                    "A limited express to the bonito port of Kure, then the Yodo Line along the Shimanto to Uwajima."),
            links=[JR, link("official", "JR四国 きっぷのご利用案内（途中下車）", "JR Shikoku ticket rules (stopovers)", U["kippu"], U["kippu_en"])],
            rows=[row("fee", "乗車券 高知→松山（予土線経由）5,380円。特急券（自由席）1,200円", "Ticket Kochi → Matsuyama via the Yodo Line ¥5,380; limited express (non-reserved) ¥1,200")],
            tip=T("時刻と運賃は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました（どちらも同じ時刻）。",
                  "Times and fares from a route planner for 3 and 5 December 2026 (same both days)."),
            time=(DEP, "高知9:51 → 土佐久礼10:39", "Kochi 9:51 → Tosa-Kure 10:39")),
        kure=dict(
            pre=T("駅から歩いて10分。食堂は予約を受けていないので、11時ごろ早めにお昼を。12:30には駅へ戻ります。",
                  "Ten minutes’ walk from the station. The eateries don’t take bookings, so have an early lunch around 11:00. Head back to the station by 12:30."),
            time=(VIS, "10:45〜12:30", "10:45–12:30")),
        kubokawa=dict(
            pre=T("土佐久礼12:41発の特急あしずり3号で窪川12:57着。13:15発の宇和島行きへ乗りかえ。予土線の車両にはトイレがないこともあるので、窪川駅で。",
                  "The 12:41 Ashizuri 3 reaches Kubokawa at 12:57; change to the 13:15 for Uwajima. Some Yodo Line cars have no toilet, so use the station."),
            time=(MOV, "土佐久礼12:41 → 窪川12:57、13:15発", "Tosa-Kure 12:41 → Kubokawa 12:57, dep. 13:15")),
        river=dict(
            pre=T("13:15発の宇和島行き（トロッコの日は「しまんトロッコ1号」）。土佐大正13:46発。トロッコの日は、土佐昭和〜半家のあいだだけトロッコ車両に乗れます（座席指定券が要ります）。",
                  "The 13:15 for Uwajima (Torocco No. 1 on running days), leaving Tosa-Taisho at 13:46. On Torocco days you can ride the trolley car between Tosa-Showa and Hage (seat ticket required)."),
            time=(VIS, "窪川13:15 → 江川崎（車窓）", "Kubokawa 13:15 → Ekawasaki (from the train)")),
        yodo=dict(
            pre=T("江川崎では15:00の発車まで止まります（2026年12月の時刻では14:18着で40分ほど。トロッコの日は14:33着）。ホームに出て山と列車を眺めて、発車時刻に気をつけて。宇和島16:08着。",
                  "The train waits at Ekawasaki until it leaves at 15:00 (arriving 14:18 in the December 2026 timetable, about 40 minutes; 14:33 on Torocco days). Step onto the platform for the hills and the train, and watch the time. Uwajima at 16:08."),
            time=(MOV, "江川崎15:00 → 宇和島16:08", "Ekawasaki 15:00 → Uwajima 16:08")),
        uwajima=dict(
            name=T("宇和島駅（うわじま）", "Uwajima Station"),
            caution=T("松山へ戻る特急は16:46・17:46・18:46・19:46・21:25（最終）発", "Limited expresses to Matsuyama: 16:46, 17:46, 18:46, 19:46, 21:25 (last)"),
            pre=T("宇和島16:08着。このあと松山へ向かうなら、荷物はコインロッカーへ。宇和島に泊まるなら、先にホテルへ。",
                  "Arrive 16:08. If you’re going on to Matsuyama tonight, use a coin locker; if you’re staying in Uwajima, check in first."),
            time=(VIS, "16:08〜16:15", "16:08–16:15")),
        castle=dict(
            pre=T("11〜2月は天守が16:00まで、城山の門は17:00に閉まります。夕方は北の登城口のあたりまでにして、日が暮れたら（12月は17時ごろ）ライトアップされた天守を見上げて。3〜10月は門が18:30まで開いているので、天守の前まで上がれます（天守の中は17:00まで）。",
                  "From November to February the keep closes at 16:00 and the castle-hill gates at 17:00. Stay around the north entrance, then look up at the keep lit after dark (sunset about 17:00 in December). From March to October the gates stay open until 18:30, so you can climb to the keep (inside until 17:00)."),
            time=(VIS, "16:15〜17:00", "16:15–17:00")),
        uoko=dict(
            pre=T("宇和島に泊まる日の晩ごはんや、松山へ戻る特急の中で食べるなら、かどやの代わりに、ここでお刺身、向かいのフジ宇和島店（22:00まで）で白ごはんを。店先の看板では7時まで。",
                  "For dinner at your Uwajima hotel, or on the express back to Matsuyama, buy sashimi here instead of eating at Kadoya, with white rice from Fuji opposite (open until 22:00). The shop sign says it is open until 7."),
            time=(VIS, "17:00〜17:20（選んだとき）", "17:00–17:20 (if chosen)")),
        kadoya=dict(
            caution=T("夜は17:00〜21:00（L.O.20:30）。12月31日・1月1日は休み", "Dinner 17:00–21:00 (L.O. 20:30). Closed 31 Dec and 1 Jan"),
            pre=T("夜の部は17:00から。宇和島鯛めしで晩ごはん。ラストオーダーは20:30。",
                  "Dinner from 17:00: Uwajima tai-meshi. Last order 20:30."),
            notices_only=[N_NEWYEAR],
            time=(VIS, "17:15〜18:30", "17:15–18:30")),
        matsuyama=dict(
            name=T("松山駅（到着）", "Matsuyama Station (arrival)"),
            pre=T("宇和島18:46発の特急宇和海28号で松山20:18着（19:46発→21:19着、最終は21:25発→22:47着）。特急券は宇和島駅で。宇和島に泊まれば、次の朝に天赦園（8:30から）と天守（9:00から）へ行けます。",
                  "Take the 18:46 Uwakai 28 to Matsuyama, arriving 20:18 (or 19:46 → 21:19; the last is 21:25 → 22:47). Buy the express ticket at Uwajima Station. If you stay the night in Uwajima, you can see Tenshaen (from 8:30) and the keep (from 9:00) the next morning."),
            body=T("・松山駅から街なか（大街道）へは路面電車で13分ほど、230円。\n"
                   "・道後温泉本館は23:00まで（札止め22:30）。入れ墨・タトゥーの決まりは、道後温泉の公式サイトに書かれていません（要確認）。\n"
                   "・写真は2026年9月。",
                   "• From JR Matsuyama, the streetcar to Okaido in the centre takes about 13 minutes (¥230).\n"
                   "• Dogo Onsen Honkan is open until 23:00 (last entry 22:30). Its website gives no rule on tattoos (please check).\n"
                   "• Photos from September 2026."),
            blurb=T("宇和島から特急宇和海で1時間半ほど。夜の松山へ戻ります。",
                    "About 1½ hours from Uwajima by the Uwakai limited express, back to Matsuyama for the night."),
            links=[JR, link("info", "松山・道後の1日（このサイトのマップ）", "Matsuyama & Dogo (map on this site)", U["matsuyama_map"])],
            rows=[row("train", "宇和島→松山：16:46・17:46・18:46・19:46・21:25（最終）発", "Uwajima → Matsuyama: 16:46, 17:46, 18:46, 19:46, 21:25 (last)"),
                  row("fee", "宇和島→松山 特急 3,210円（乗車券2,010円＋自由席1,200円）", "Uwajima → Matsuyama by limited express ¥3,210 (¥2,010 + ¥1,200)")],
            tip=T("時刻と運賃は乗換案内で2026年12月3日（木）・5日（土）のダイヤを確かめました。道後温泉本館の時間は四国のページ（2026年11月20日に公式サイトで確認）から。",
                  "Times and fares from a route planner for 3 and 5 December 2026. Dogo Onsen hours as checked on its website on 20 November 2026."),
            time=(ARR, "宇和島18:46 → 松山20:18", "Uwajima 18:46 → Matsuyama 20:18")),
    ),
)


def spot(C, no, sid):
    b, o = S[sid], C["spots"][sid]
    name = o.get("name", b["name"])
    kind = o.get("kind", b["kind"])
    body = o.get("body", b["body"])
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for i, l in enumerate(("ja", "en")):
        parts = [name[l]] + ([pre[l]] if pre else []) + [body[l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": name, "kind": kind, "blurb": o.get("blurb", b["blurb"])}
    caution = o.get("caution", b.get("caution"))
    if caution:
        out["caution"] = caution
    info = {"rows": o.get("rows", b["rows"]), "cash": b.get("cash", False), "tip": o.get("tip", b["tip"]), "checked": CHECKED}
    if b.get("verified") is False:
        info["verified"] = False
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [JR])),
               notices=(o["notices_only"] if "notices_only" in o else o.get("notices", []) + b.get("notices", []))
               + ([N_DIA] if sid in ("matsuyama", "uwajima", "kubokawa", "kochi") else []),
               info=info, photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


S["kadoya"]["notices"] = [N_KADOYA_THU, N_NEWYEAR]
S["tensha"]["notices"] = [N_TENSHA_WINTER, N_NEWYEAR]
S["kure"]["notices"] = [N_KURE_WED, N_NEWYEAR]

for C in (LATE, EARLY, WEST):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks if k in N]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = ns(*C["picks"])
    auto = {str(N[k]): {"always": True} for k in C["order"] if k not in C["picks"]}
    default = ns(*C["default"])
    if C is LATE:
        sections = [
            {"first": 1, "last": N["uwajima"], "area": T("松山 → 宇和島", "Matsuyama → Uwajima"),
             "title": T("特急宇和海で、南の港町へ", "The Uwakai express to a southern port town")},
            {"first": N["castle"], "last": N["uoko"], "area": T("宇和島", "Uwajima"),
             "title": T("山の上の天守と、宇和島鯛めし", "A hilltop keep and Uwajima sea bream rice")},
            {"first": N["yodo"], "last": N["river"], "area": T("予土線", "Yodo Line"),
             "title": T("四万十川に沿って", "Along the Shimanto")},
            {"first": N["kubokawa"], "last": N["kochi"], "area": T("窪川 → 高知", "Kubokawa → Kochi"),
             "title": T("特急に乗りかえて、夜は高知", "A limited express to Kochi for the evening")},
        ]
        hints = [
            h("tensha", {"any": ns("tensha"), "andAny": ns("castle")},
              "城と両方の日は、先に天赦園（駅から歩いて25分、10:55〜11:25）。南の上り立ち門から城山に上って天守（11:50ごろ）、北へ下りて、かどやは12:30ごろ。13:20には駅へ。",
              "With the castle as well: Tenshaen first (25 minutes from the station, 10:55–11:25), then up from Noboritachi Gate to the keep (about 11:50), down the north side to Kadoya around 12:30, and back at the station by 13:20."),
            h("tensha", {"any": ns("tensha"), "none": ns("castle")},
              "天赦園だけの日は、となりの伊達博物館（火曜休み）も。かどやへは歩いて20分ほど。",
              "Without the castle, add the Date Museum next door (closed Tuesdays). Kadoya is about 20 minutes’ walk."),
            h("kadoya", {"any": ns("tensha"), "andAny": ns("castle")},
              "天赦園と城の両方に行った日は、ここは12:30ごろから。13:15には店を出て駅へ。",
              "If you did both the garden and the castle, you’ll arrive around 12:30: leave by 13:15 for the station."),
            h("kochi", {"any": ns("iwamotoji")},
              "岩本寺に寄った日は、窪川17:19発の特急あしずり14号で高知18:29着。",
              "With Iwamoto-ji, take the 17:19 Ashizuri 14 from Kubokawa, arriving Kochi 18:29."),
        ]
        note = "「松山→高知、9時ごろ出発」。松山9:07→宇和島10:30。宇和島城→かどや 本店→宇和島13:27→江川崎14:35→窪川15:34→15:56→高知17:04。"
        focus = {"first": N["uwajima"], "last": N["kubokawa"]}
    elif C is EARLY:
        sections = [
            {"first": 1, "last": N["uoko"], "area": T("松山 → 宇和島", "Matsuyama → Uwajima"),
             "title": T("朝の特急で宇和島へ", "An early express to Uwajima")},
            {"first": N["yodo"], "last": N["river"], "area": T("予土線", "Yodo Line"),
             "title": T("しまんトロッコの列車で四万十川へ", "The Torocco train along the Shimanto")},
            {"first": N["kubokawa"], "last": N["kochi"], "area": T("窪川 → 久礼 → 高知", "Kubokawa → Kure → Kochi"),
             "title": T("鰹の港町でお昼、夕方は高知", "Lunch in a bonito port, Kochi by evening")},
        ]
        hints = [
            h("castle", {"any": ns("castle")},
              "9:34の列車に乗り遅れると、次の窪川行きは13:27。石段は急なので、時間が足りなければ途中で引き返して。",
              "Miss the 9:34 and the next train to Kubokawa is 13:27. The steps are steep: turn back early if time runs short."),
            h("castle", {"any": ns("castle"), "andAny": ns("uoko")},
              "お刺身と白ごはんも買う日は、城山は北の登城口のあたりまでにして、9:00にはフジ宇和島店へ（天守の前まで上がると、9:34に間に合いません）。",
              "If you’re also buying sashimi and rice, go only as far as the north entrance and be at Fuji Uwajima by 9:00 (climbing to the keep won’t leave time for the 9:34)."),
            h("iwamotoji", {"any": ns("iwamotoji"), "andAny": ns("kure")},
              "岩本寺と久礼の両方の日は、窪川13:56の特急で土佐久礼14:11着。市場は15時ごろ閉まる店が多いので急いで。高知へは土佐久礼16:11発→17:04着。",
              "With both the temple and Kure: the 13:56 express reaches Tosa-Kure at 14:11. Many market shops close around 15:00, so hurry. Then Tosa-Kure 16:11 → Kochi 17:04."),
            h("kure", {"any": ns("iwamotoji"), "andAny": ns("kure")},
              "岩本寺に寄った日は、ここは14:15〜15:00ごろ。帰りは土佐久礼16:11発の特急で高知17:04着。",
              "After Iwamoto-ji you’ll be here about 14:15–15:00. Return on the 16:11 express, arriving Kochi 17:04."),
            h("kochi", {"any": ns("iwamotoji"), "andAny": ns("kure")},
              "岩本寺と久礼の両方に行った日は、高知17:04着。",
              "With both the temple and Kure, you reach Kochi at 17:04."),
            h("kochi", {"any": ns("iwamotoji"), "none": ns("kure")},
              "岩本寺だけの日は、窪川13:56発の特急あしずり10号で高知15:05着。お昼は宇和島で買ったものを。",
              "With only the temple, take the 13:56 Ashizuri 10 from Kubokawa to Kochi (15:05). Bring lunch from Uwajima."),
        ]
        note = "「松山→高知、朝6:49発」。松山6:49→宇和島8:14→宇和島9:34（しまんトロッコ2号の列車）→江川崎10:45→窪川12:11→12:33→土佐久礼13:01→久礼大正町市場→14:12→高知15:05。"
        focus = {"first": N["uwajima"], "last": N["kure"]}
    else:
        sections = [
            {"first": 1, "last": N["kure"], "area": T("高知 → 久礼", "Kochi → Kure"),
             "title": T("特急で鰹の港町へ、早めのお昼", "An express to a bonito port for an early lunch")},
            {"first": N["kubokawa"], "last": N["yodo"], "area": T("予土線", "Yodo Line"),
             "title": T("しまんトロッコの列車で四万十川へ", "The Torocco train along the Shimanto")},
            {"first": N["uwajima"], "last": N["kadoya"], "area": T("宇和島", "Uwajima"),
             "title": T("夕方の城と、宇和島鯛めしの晩ごはん", "The castle at dusk and a sea bream dinner")},
            {"first": N["matsuyama"], "last": N["matsuyama"], "area": T("宇和島 → 松山", "Uwajima → Matsuyama"),
             "title": T("特急宇和海で松山へ（宇和島に泊まる案も）", "The Uwakai express to Matsuyama (or stay in Uwajima)")},
        ]
        hints = [
            h("matsuyama", {"none": ns("kadoya", "uoko")},
              "宇和島で晩ごはんを食べない日は、宇和島16:46発の特急宇和海24号で松山18:18着。",
              "Skipping dinner in Uwajima? The 16:46 Uwakai 24 reaches Matsuyama at 18:18."),
        ]
        note = "「高知→松山、9時半ごろ出発」。高知9:51→土佐久礼10:39→久礼大正町市場→12:41→窪川12:57→13:15（しまんトロッコ1号の列車）→江川崎（27分停車）→宇和島16:08→宇和島城→かどや 本店→18:46→松山20:18。"
        focus = {"first": N["kure"], "last": N["kadoya"]}
    data = {
        "id": ID, "course": C["course"],
        "_note": "四万十川と宇和島（松山⇔高知を予土線で移る日。shimanto/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（2026-09-12 宇和島・予土線・窪川・松山駅、2025-09-12 高知駅・久礼）と Wikimedia Commons（宇和島城・天赦園・かどやの鯛めし・岩本寺・土佐昭和の三つの橋。一覧は scripts/shimanto_web_photos.json）。"
                 + "info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。このファイルは scripts/build_shimanto_data.py で作る（直接直さない）。",
        "sections": sections, "focus": focus,
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。駅と列車のスポットは自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
