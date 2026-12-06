#!/usr/bin/env python3
"""洞爺湖（toya）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_toya_data.py   （そのあと python3 scripts/sync_toya.py）
- data/routes/toya.json       … day  ＝札幌から日帰り。8:43の特急北斗で洞爺へ→バスで昭和新山→有珠山ロープウェイ→火山村でお昼→
                                遊覧船→火山科学館→湖畔の足湯で日の入り→日帰り入浴→イルミネーション→晩ごはん→19:47の特急で札幌（最初に開く）
- data/routes/toya-stop.json  … stop ＝札幌〜函館の移動の途中に洞爺で降りて寄る（北斗の途中下車）。洞爺駅のコインロッカーに荷物。
                                函館へは18:48の北斗20号、函館から札幌へ移る日は19:47の北斗19号
- data/routes/toya-stay.json  … stay ＝洞爺湖温泉に1泊。1日目 お昼→ロープウェイ→昭和新山→足湯で日の入り→宿→夜（冬は光のトンネル、夏は花火）、
                                2日目 （夏は西山の火口の散策路）→火山科学館→遊覧船→お昼→15:30の特急で札幌（函館へは14:08）
- 札幌から日帰りもできる（特急で1時間55分＋バス）。ただし洞爺湖温泉からの最終バスが18:50なので、春〜秋の毎晩の花火（20:45〜）は1泊でないと見られない。
  前の「札幌から温泉」マップ（scripts/build_sapporo_onsen_data.py）で洞爺湖を入れなかったのは、温泉めぐりの1日に組み込むと無理があったため。
  このマップは洞爺湖だけで1日（または1泊）にしている
- 起点は札幌駅〜大通〜すすきののホテル（北海道のマップの決まり）。函館のマップ（scripts/build_hakodate_data.py）の札幌から1泊2日のコースと
  同じ北斗6号（札幌8:43）を使う
- 時間割は冬（12〜2月：日の入り16:05ごろ、ロープウェイ9:00〜16:00、遊覧船は毎正時・中島に降りられない、足湯は16:00まで）を基本に組んだ。
  夏の違い（花火・中島・散策路・長い日）は notices（from / to）と本文に書いた
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 時刻：JR は乗換案内の2026年12月8日（火）・12日（土）のダイヤ（平日・土曜とも同じ）。JR北海道は2027年3月にダイヤ改正があるので、そのあと確かめ直す。
  道南バスは公式の時刻表（洞爺湖温泉地区 2026-10-01改正、札幌洞爺湖線 2026-12-01から）。毎日同じ時刻（曜日の区別なし）
- 日の入りは洞爺湖温泉の緯度・経度から計算した目安（国立天文台の一覧に洞爺湖がないため。札幌で計算すると一覧と1分以内で一致）
- タトゥー：日帰り入浴は公式サイトの決まりを書いた。書いていない施設は「要確認」。足湯・手湯は受付がない
- 店名は、洞爺湖温泉観光協会の店の紹介ページと有珠山ロープウェイの公式サイト（と店のサイト）で時間を確かめた店だけ。定休日は書かれていないので要確認（望羊蹄・HLAHAL は店側の案内あり）。
  2026-12-06 に、その土地の店・評判（食べログの点数と口コミの傾向）・値段・時間割の時刻に開いているかで選び直した（点数はページに書かない）
- 写真：札幌駅の1枚（sapporo-1.jpg）はオーナーの写真（images/sapporo/eki-1.jpg と同じもの）。ほかは Wikimedia Commons（一覧は scripts/toya_web_photos.json）。
  あとでオーナーの写真を <スポットのid>-<番号>.jpg で入れるときは、OWN に足す
- 文章は中立に（だれかが行った・食べたとは書かない）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "toya"
IMG = f"{R}/images/{ID}"
CHECKED = "2026-12-06"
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


def q(f, t, day, hm, kind="d"):
    """確かめた乗換案内（Yahoo!路線情報）の検索結果のURL。day は '2026-12-08' の形"""
    h, m = hm.split(":")
    y, mon, d = day.split("-")
    p = {"from": f, "to": t, "y": y, "m": mon, "d": d, "hh": h, "m1": m[0], "m2": m[1], "type": {"d": 1, "l": 2, "a": 4}[kind],
         "ticket": "ic", "expkind": 1, "shin": 1, "ex": 1, "lb": 1, "al": 0, "hb": 1, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/toya_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
# オーナーの写真（先頭に並べる）。sapporo-1.jpg は images/sapporo/eki-1.jpg（2026年12月 札幌駅南口の夜）と同じ写真
OWN = {"sapporo": ["sapporo-1.jpg"]}
SIDS = ("sapporo", "eki", "ropeway", "showa", "kisen", "vc", "ashiyu", "yu", "yoru", "machi", "nishiyama", "yado", "kaeri")
PHOTOS = {k: OWN.get(k, []) + W(k) for k in SIDS}

D1, D2 = "2026-12-08", "2026-12-12"     # 乗換案内で確かめた日：火曜と土曜
U = dict(
    rw="https://usuzan.hokkaido.jp/ja/", rw_en="https://usuzan.hokkaido.jp/en/",
    kisen="https://www.toyakokisen.com/price/", kisen_news="https://www.toyakokisen.com/news/", kisen_en="https://www.toyakokisen.com/en/",
    kisen_winter_img="https://img2.toyako-ch.com/kisen/10187/cf158078c0de50f6fa2e182fb0374d86.jpg",
    fw="https://www.laketoya.com/event/fireworks/", illu="https://www.laketoya.com/event/illumination/",
    wfw="https://www.laketoya.com/event/winterfireworks/",
    bath="https://www.laketoya.com/news/%e6%b4%9e%e7%88%ba%e6%b9%96%e6%b8%a9%e6%b3%89%e6%97%a5%e5%b8%b0%e3%82%8a%e5%85%a5%e6%b5%b4%e4%b8%80%e8%a6%a7%e8%a1%a8/",
    bath_pdf="https://www.laketoya.com/toyawp/wp-content/uploads/2026/04/2ad364799ce75c4b718ab0d1ed427786.pdf",
    knowledge="https://www.laketoya.com/knowledge/", leisure="https://www.laketoya.com/leisure/", rest="https://www.laketoya.com/restaurant/",
    boyotei="http://boyotei.sakura.ne.jp/announce.html", boyotei_about="http://boyotei.sakura.ne.jp/about.html",
    hlahal="https://www.toyamanseikaku.jp/archives/4673",
    lt="https://www.laketoya.com/", lt_en="https://www.laketoya.com/en/",
    doryu="https://www.laketoya.com/news/%e6%b4%9e%e9%be%8d%e3%81%ae%e6%b9%af%e9%96%89%e9%8e%96%e3%81%ab%e3%81%a4%e3%81%84%e3%81%a6/",
    konpira="https://www.toya-usu-geopark.org/trail/konpira", nishiyama="https://www.toya-usu-geopark.org/trail/nishiyama",
    panorama="https://www.toya-usu-geopark.org/trail/panorama",
    vc="http://www.toyako-vc.jp/", vc_about="http://www.toyako-vc.jp/about_tvc01.php/", vc_fee="http://www.toyako-vc.jp/revise.php/",
    vc_en="http://www.toyako-vc.jp/en/",
    hokkai="http://www.hokkaihotel.com/spa/index.html", grand="http://www.grandtoya.com/hotspring/", hanabi="http://www.toya-hanabi.jp/",
    manse="http://www.toyamanseikaku.jp/day/", sunp="http://www.toyasunpalace.co.jp/dayuse/",
    bus_toya="https://www.donanbus.co.jp/cms/wp-content/uploads/2026/09/7_R8.10.1_toya.pdf",
    bus_sap="https://www.donanbus.co.jp/cms/wp-content/uploads/2026/11/R8.12.1_nakayama.pdf",
    bus_faq="https://www.donanbus.co.jp/faq/", bus_kougai="https://www.donanbus.co.jp/kougai/", bus_en="https://www.donanbus.co.jp/en/",
    bus_web="https://travel.willer.co.jp/brand/donanbus/",
    stopover="https://www.jrhokkaido.co.jp/faq/qa0024.html", kitaca="https://www.jrhokkaido.co.jp/kitaca/taioukiki.pdf",
    locker="https://www.jrhokkaido.co.jp/network/locker/locker.pdf",
    railpass="https://www.jrhokkaido.co.jp/global/english/ticket/railpass/index.html",
    jr_info="https://www3.jrhokkaido.co.jp/webunkou/",
    hk_rw="https://334.co.jp/ropeway/price/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("札幌→洞爺 朝 平日", q("札幌", "洞爺", D1, "08:00"), "特急北斗6号 8:43→10:38、6,690円（乗車券3,960円＋指定席2,730円）"),
    ("札幌→洞爺 朝 土曜", q("札幌", "洞爺", D2, "08:00"), "平日と同じ（北斗6号 8:43→10:38）"),
    ("札幌→洞爺 9時台", q("札幌", "洞爺", D1, "09:00"), "北斗8号 9:45→11:38、6,690円"),
    ("函館→洞爺 朝 平日", q("函館", "洞爺", D1, "07:00"), "北斗3号 7:37→9:33、北斗5号 8:56→10:49、6,250円（乗車券3,520円＋指定席2,730円）"),
    ("函館→洞爺 朝 土曜", q("函館", "洞爺", D2, "08:30"), "北斗5号 8:56→10:49"),
    ("洞爺→札幌 昼", q("洞爺", "札幌", D1, "12:30"), "北斗9号 12:38→14:41（土曜も同じ）"),
    ("洞爺→札幌 午後", q("洞爺", "札幌", D1, "15:00"), "北斗13号 15:30→17:30、6,690円（土曜も同じ）"),
    ("洞爺→札幌 16時台", q("洞爺", "札幌", D1, "16:00"), "北斗15号 16:53→18:47"),
    ("洞爺→札幌 夕方 平日", q("洞爺", "札幌", D1, "17:30"), "北斗17号 18:34→20:36、北斗19号 19:47→21:41"),
    ("洞爺→札幌 夕方 土曜", q("洞爺", "札幌", D2, "17:30"), "平日と同じ（18:34→20:36、19:47→21:41）"),
    ("洞爺→札幌 最終", q("洞爺", "札幌", D1, "23:30", "l"), "最終は北斗21号 20:40→22:41"),
    ("洞爺→函館 午後 平日", q("洞爺", "函館", D1, "13:00"), "北斗12号 14:08→16:08、北斗14号 15:21→17:13、北斗16号 16:38→18:30、6,250円"),
    ("洞爺→函館 夕方 平日", q("洞爺", "函館", D1, "17:00"), "北斗18号 17:38→19:29、北斗20号 18:48→20:39"),
    ("洞爺→函館 夕方 土曜", q("洞爺", "函館", D2, "16:00"), "平日と同じ（16:38→18:30、17:38→19:29、18:48→20:39）"),
    ("洞爺→函館 土曜 午後", q("洞爺", "函館", D2, "13:30"), "北斗12号 14:08→16:08"),
    ("洞爺→函館 最終", q("洞爺", "函館", D1, "23:30", "l"), "最終は北斗22号 20:39→22:31"),
    ("札幌→函館 乗車券", q("札幌", "函館", D1, "08:30"), "北斗6号 8:43→12:33、9,770円（乗車券6,600円＋指定席3,170円）"),
    ("JR北海道 途中下車", U["stopover"], "乗車券の区間の営業キロが100キロメートルを超える場合で、経路に沿って利用する場合に途中下車ができる。札幌市内など特定の都区市内発着の乗車券では、その都区市内の駅では途中下車できない"),
    ("Kitaca の使える駅", U["kitaca"], "2026年3月14日現在の駅の一覧に洞爺駅はない（苫小牧はある）"),
    ("洞爺駅のコインロッカー", U["locker"], "洞爺：中5台500円、大14台700円、大2台800円。使用期間は使用開始の日を含めて3日間以内"),
    ("JR北海道の特急は全車指定席・レールパス", U["railpass"], "All seats are reserved on all JR Hokkaido’s limited express trains／パスで普通車指定席に乗れる"),
    ("道南バス 洞爺湖温泉地区の時刻表（2026年10月1日改正）", U["bus_toya"],
     "洞爺駅前→洞爺湖温泉：8:13・8:55・9:55・11:00・11:43・12:10・13:10・13:43・14:25・14:43・15:45・16:38・17:05・17:48・18:55・19:48（約16〜29分）。"
     "洞爺湖温泉→洞爺駅前：7:00・8:00・8:45・9:56・10:56・11:05・11:25・12:01・12:45・13:31・14:55・15:45・16:01・18:05・18:50（最終）。"
     "洞爺湖温泉→昭和新山：9:15・10:13・11:18・12:50・13:28・14:43・17:23（15分）。昭和新山→洞爺湖温泉：9:40・10:40・11:45・13:15・15:05・15:45。"
     "洞爺駅前11:00発は洞爺湖温泉11:18→昭和新山11:33。洞爺駅前9:55発は西山遊歩道10:07→洞爺湖温泉10:13→昭和新山10:28。洞爺湖温泉8:45発は西山遊歩道8:48。"
     "運賃：洞爺駅前〜洞爺湖温泉400円、洞爺湖温泉〜昭和新山400円、洞爺駅前〜昭和新山700円、洞爺湖温泉〜西山遊歩道200円"),
    ("道南バス 札幌洞爺湖線（2026年12月1日から）", U["bus_sap"],
     "札幌駅前7番 7:40・11:30・14:10・16:10発→洞爺湖温泉 10:20・14:10・16:50・19:00着。洞爺湖温泉 7:10・9:50・12:50・17:10発→札幌駅前（北2西3）9:59・12:30・15:30・19:50着。"
     "【予約制】。札幌駅前〜洞爺湖温泉3,700円。2026年12月1日〜2027年3月31日は中山峠バス停の乗降取り扱い休止"),
    ("道南バス よくあるご質問", U["bus_faq"], "現金またはクレジットカードタッチ決済、各種QR決済、QRバスカード。交通系ICカードは対応していない。現金はおつりが出ない（車内に両替器：千円札・500円・100円・50円）。札幌洞爺湖線は始発出発の2時間前までに予約が必要"),
    ("道南バス 都市間バスのWEB予約", U["bus_web"], "道南バスの都市間バスのWEB予約ページ（WILLER）"),
    ("有珠山ロープウェイ", U["rw"],
     "往復 大人（中学生以上）2,000円・小人1,000円。毎時00・15・30・45分の15分間隔（上り最終便は下り最終便の15分前）、片道約6分。"
     "2026年の運行予定：1月1〜11日・2月・3月1〜15日・11月16日〜12月は9:00〜16:00（E）、3月16日〜4月15日9:00〜16:30（D）、4月16日〜9月15日8:15〜17:45（A）、"
     "9月16日〜10月15日8:15〜17:15（B）、10月16日〜11月15日8:15〜16:30（C）、1月12〜31日は運休。ロープウェイ＋洞爺湖展望台 約40分、＋有珠火口原展望台 約60分。"
     "火山村：有珠山食堂 噴火亭10:30〜14:30、Cafe Mt.USU 9:00〜15:30、お山の売店 新山堂9:00〜15:30、火の國屋本舗9:00〜16:00。昭和新山は1943〜45年の山麓噴火で麦畑が押し上げられてできた天然記念物"),
    ("洞爺湖有珠山パノラマルート（外輪山遊歩道）", U["panorama"], "外輪山遊歩道のみ冬期間（11月〜4月）閉鎖"),
    ("洞爺湖汽船 運航時間・料金", U["kisen"], "夏季（4月下旬〜10月末日）8:30〜16:30 30分毎、中島に下船可（下船しない場合約50分、下船して30分後の船に乗り換えると約80分）。"
     "冬季（11月〜4月初旬）9:00〜16:00 60分毎、中島に下船できない、約45分。大人1,800円。WEBチケットも出航10分前までに窓口で紙のチケットに交換。"
     "花火鑑賞船（4月下旬〜10月末日）20:35〜21:20頃、1,900円。中島巡り遊覧船桟橋（駅前桟橋）はホテルグランドトーヤの裏手。花火鑑賞船桟橋（本社前桟橋）は万世閣と乃の風リゾートの間"),
    ("洞爺湖汽船 冬期運航・年末年始（お知らせの画像）", U["kisen_news"], "11月1日〜4月28日は冬期運航：09:00〜16:00 1時間毎、湖上遊覧のみ約45分、中島で下船できない。12月31日9:00〜15:00、1月1〜3日10:00〜15:00、1月4日〜冬期通常運航"),
    ("洞爺湖ロングラン花火大会", U["fw"], "第45回 2026年4月28日〜10月31日 毎夜20:45〜約20分間（20:45〜21:05）、洞爺湖温泉湖畔。雨天決行、風向・風速が不安定な場合中止"),
    ("洞爺湖温泉イルミネーショントンネル", U["illu"], "2026年11月1日〜2027年4月27日、にぎわい広場。約40万球、全長約70m。2月28日までは17:00〜22:00、3月1日からは18:00〜22:00"),
    ("洞爺湖温泉冬花火2026", U["wfw"], "今年は10日間のロングラン開催。打ち上げ20:30〜約8分（荒天時中止）、無料、洞爺湖汽船本社前桟橋（バスターミナルより徒歩10分）"),
    ("洞爺湖温泉 日帰り入浴一覧（R8.4月調べ）", U["bath_pdf"],
     "万世閣レイクサイドテラス 7:00〜10:00・13:00〜21:00 平日1,200円・土日祝1,500円／洞爺湖畔亭 13:00〜19:00 1,200円／ゆとりろ洞爺湖 15:00〜20:00 1,000円／"
     "洞爺観光ホテル 7:00〜9:30 700円・13:00〜21:00 1,000円／北海ホテル 14:00〜21:00 500円／ホテルグランドトーヤ 13:00〜21:00 600円／"
     "洞爺温泉ホテル華美 5:00〜9:00・12:00〜20:00 800円／洞爺サンパレス（土・日・祝・特別期間）10:00〜15:00 2,000円"),
    ("北海ホテル 温泉", U["hokkai"], "大人500円、15:00〜21:00（状況により変更あり）、露天風呂・サウナ"),
    ("ホテルグランドトーヤ 温泉", U["grand"], "日帰り入浴 13:00〜21:00、最終受付20:00。混み入った時や特別日はお断りする場合がある（料金はページの画像で読めず、観光協会の一覧の600円を使った）"),
    ("洞爺温泉ホテル華美", U["hanabi"], "日帰り入浴 5:00〜9:00（最終入場8:30）・12:00〜20:00（最終入場19:30）、おとな800円、タオルセット300円"),
    ("洞爺湖万世閣 日帰り入浴（タトゥー）", U["manse"], "入れ墨（刺青）やタトゥー、疑似シール、ペインティング等をされている方のご入場・ご入浴はお断り"),
    ("洞爺サンパレス 日帰り（タトゥー）", U["sunp"], "入れ墨・タトゥー等、ボディーペイントのある方のご入場はお断り"),
    ("足湯・手湯", U["knowledge"], "手湯10か所・足湯2か所。洞龍の湯：洞爺観光ホテル前の湖畔遊歩道沿い、4/28〜10/31 9:00〜22:00、以降10:00〜16:00。薬師の湯：洞爺山水ホテル和風横・道道2号沿い、4/28〜10/31 9:00〜22:00、以降10:00〜20:00"),
    ("洞龍の湯の一時閉鎖（終了）", U["doryu"], "2026年10月13日〜10月30日 防腐剤塗布工事のため閉鎖（終わっている）"),
    ("とうや湖ぐるっと彫刻公園・散策路", U["leisure"], "湖畔に全58基の彫刻。金比羅火口災害遺構散策路・西山山麓火口散策路とも開放期間4月25日〜10月30日、9:00〜16:00、11月から4月中旬までは閉鎖。洞爺湖温泉バスターミナルから西山山麓火口散策路までバスで3分"),
    ("金比羅山麓ルート", U["konpira"], "2000年の噴火の跡。熱泥流が流れ込んだ公営浴場や公共住宅が砂防施設内にそのまま保存。少し足を延ばすと大きな火口の縁まで"),
    ("西山山麓ルート", U["nishiyama"], "2000年に国道230号を遮るように噴火した跡、枕木を並べた散策路。国道の真ん中にできた巨大な池、階段状のアスファルト、取り残された重機"),
    ("洞爺湖ビジターセンター・火山科学館", U["vc"], "金比羅山麓ルートと西山山麓ルートが10月31日から閉鎖。10月から開館10:00〜16:00。毎週月曜日（祝日の場合は翌平日）休館。年末年始 12月29日（火）〜1月4日（月）休館、1月5日から通常開館"),
    ("ビジターセンターの開館時間", U["vc_about"], "9:00〜17:00（4〜9月）／10:00〜16:00（10〜3月）、休館：12月29日〜1月3日、毎週月曜日（祝日の場合は次の平日）"),
    ("火山科学館の協力金", U["vc_fee"], "令和7年4月1日から 一般大人600円→800円、小人300円→400円。大人は16歳以上"),
    ("洞爺湖温泉の店", U["rest"], "レストラン望羊蹄（羊蹄山を望む、昭和レトロな雰囲気の老舗洋食店）11:00〜14:30・17:00〜19:30、ハンバーグセット1,700円。めしどころ松前屋（旬の魚介を気軽に、地元で人気のお食事処）12:00〜15:00・17:30〜21:00、ホタテ丼1,650円。"
     "和食レストラン仙堂庵（旬の素材と洞爺湖の景色）11:00〜19:00（L.O.18:00、季節により変動）、噴火湾ホタテ茶碗蒸し御膳1,298円。Soup Curry HLAHAL（湖を望む大きな窓）、北の海鮮と野菜1,800円。"
     "でめきん（パラパラチャーハン、盛りがよい）11:00〜14:00（材料がなくなり次第終了）、チャーハン750円。定休日の記載なし（2026-12-06 確認）"),
    ("望羊蹄（店のサイトのお報せ）", U["boyotei"], "営業時間 11:00〜15:30（14:30オーダーストップ）・17:00〜20:30（19:30オーダーストップ）。休業予定 12月2日（水）・9日（水）・16日（水）・21日（月）・31日（木）・1月1日（金）。"
     "来店が少ない場合は19時ごろを目途に閉めることがある。来店予約は土日と12月19日〜1月末は休止。各種クレジットカード可（2026-12-06 確認）"),
    ("望羊蹄について（店のサイト）", U["boyotei_about"], "昭和21年（1946年）7月に小さな喫茶店として開店。裏山の白樺で柱・椅子・テーブルを作った。昭和27年に改装したが、開店当時のテーブル・椅子・天井をできる限り残している"),
    ("SoupCurry HLAHAL 営業時間（洞爺湖万世閣のお知らせ、2026-06-01）", U["hlahal"], "営業時間 11:00〜15:00（L.O.14:00）、定休日なし（2026-12-06 確認）"),
    ("函館山ロープウェイ（立ち寄りのあと函館の夜景へ）", U["hk_rw"], "10月1日〜4月19日 上り最終20:30・下り最終21:00"),
    ("日の入り・日の出（計算）", U["lt"], "洞爺湖温泉（北緯42.566度・東経140.818度）で計算：日の入り 12/1 16:06、12/21 16:06、1/15 16:27、2/15 17:07、3/15 17:42、4/15 18:17、6/21 19:17、9/15 17:49、10/15 16:56、11/15 16:16。日の出 12/21 7:03、1/1 7:06"),
]]

JR = link("timetable", "JR北海道 運行情報", "JR Hokkaido service status", U["jr_info"])
BUS = link("timetable", "道南バス 洞爺湖温泉地区の時刻表（PDF）", "Donan Bus timetable, Lake Toya area (PDF)", U["bus_toya"])
RW = link("official", "有珠山ロープウェイ", "Mt. Usu Ropeway", U["rw"], U["rw_en"])
LT = link("info", "洞爺湖温泉観光協会", "Lake Toya Onsen Tourism Association", U["lt"], U["lt_en"])

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_WINTER = notice(
    "冬は道と階段が凍ります", "Snow and ice in winter",
    "12〜3月は、温泉街の歩道もロープウェイの展望台への道も雪と氷です。底に溝の深い、滑りにくい靴で。雪の日は特急やバスが遅れることがあるので、帰りは1本早めの便も頭に入れておいてください。",
    "From December to March the pavements in town and the paths at the ropeway lookouts are snow and ice. Wear shoes with deep tread. Snow can delay trains and buses, so keep the earlier connection home in mind.",
    start="2026-11-20", to="2027-03-31")
N_YEAREND = notice(
    "年末年始は時間が変わります", "Different hours over New Year",
    "遊覧船は12月31日9:00〜15:00、1月1日〜3日10:00〜15:00。ビジターセンター・火山科学館は12月29日〜1月4日休み。",
    "Lake cruises run 9:00–15:00 on 31 December and 10:00–15:00 from 1 to 3 January. The visitor centre and volcano museum close from 29 December to 4 January.",
    U["kisen_news"], start="2026-12-15", to="2027-01-04")
N_ROPE_JAN = notice(
    "1月に点検で運休する期間があります", "Closed for inspection for part of January",
    "2026年は1月12日〜31日がロープウェイの点検で運休でした。2027年の日程は、公式サイトの運行予定表で確かめてください。運休の日は、昭和新山を麓から見て、温泉街で過ごす時間を長くします。",
    "In 2026 the ropeway was closed for inspection from 12 to 31 January. Check the 2027 dates on the official schedule. On closed days, see Showa-shinzan from the foot of the mountain and spend longer in the lakeside town.",
    U["rw"], start="2026-12-15", to="2027-02-05")
N_KISEN_WINTER = notice(
    "11月〜4月下旬は中島に降りられません", "No landing on Nakajima from November to late April",
    "冬は9:00〜16:00の毎正時に出て、湖をひと回り（約45分）。中島で降りられるのは4月下旬〜10月末です。",
    "In winter boats leave on the hour from 9:00 to 16:00 for a 45-minute loop of the lake. Landing on Nakajima is possible from late April to the end of October.",
    U["kisen_news"], start="2026-11-01", to="2027-04-28")
N_FIREWORKS = notice(
    "4月下旬〜10月末 毎晩の花火", "Fireworks every night, late April to October",
    "洞爺湖ロングラン花火大会。2026年は4月28日〜10月31日の毎晩20:45から約20分、湖の上を移動しながら打ち上げました。2027年の日程は観光協会のサイトで。札幌からの日帰りでは、帰りのバスと電車に間に合いません。",
    "The Lake Toya Long-Run Fireworks. In 2026 they ran every night from 28 April to 31 October, from 20:45 for about 20 minutes, launched from boats moving along the lake. Check the 2027 dates with the tourism association. A day trip from Sapporo cannot stay for them: the last bus and train leave earlier.",
    U["fw"], start="2027-03-15", to="2027-10-31")
N_ILLU = notice(
    "11月〜4月下旬 イルミネーショントンネル", "Illumination tunnel, November to late April",
    "温泉街のにぎわい広場に約40万球、長さ約70mの光のトンネル。2026年11月1日〜2027年4月27日。2月28日までは17:00〜22:00、3月1日からは18:00〜22:00。",
    "A 70-metre tunnel of about 400,000 lights in Nigiwai Square in the town, from 1 November 2026 to 27 April 2027: 17:00–22:00 until 28 February, 18:00–22:00 from 1 March.",
    U["illu"], start="2026-11-01", to="2027-04-27")
N_WINTER_FW = notice(
    "2月に冬花火がある年も", "Winter fireworks in February in some years",
    "2026年は2月に10日間、20:30から約8分の冬花火がありました（洞爺湖汽船の本社前桟橋）。2027年の日程は観光協会のサイトで確かめてください。",
    "In 2026 there were winter fireworks on ten nights in February, from 20:30 for about 8 minutes, at the cruise company’s main pier. Check the tourism association’s site for 2027.",
    U["wfw"], start="2027-01-10", to="2027-02-28")
N_TRAILS = notice(
    "火山の散策路は4月下旬まで閉鎖", "Volcano trails closed until late April",
    "金比羅火口と西山の火口の散策路は、11月から4月中旬まで閉鎖です（開くのは4月25日〜10月30日、9:00〜16:00）。冬は火山科学館で噴火のことを見て、ロープウェイの上から火口原を見ます。",
    "The Konpira and Nishiyama crater trails are closed from November to mid-April (open 25 April–30 October, 9:00–16:00). In winter, learn about the eruptions at the volcano museum and see the crater basin from the ropeway.",
    U["leisure"], start="2026-10-31", to="2027-04-24")
N_VC_MON = notice(
    "月曜は休館", "Closed on Mondays",
    "ビジターセンター・火山科学館は毎週月曜（祝日なら次の平日）が休みです。",
    "The visitor centre and volcano museum close every Monday (the next weekday when Monday is a holiday).",
    U["vc"])
N_TATTOO = notice(
    "タトゥーのある人へ", "If you have tattoos",
    "洞爺湖万世閣と洞爺サンパレスは、公式サイトで入れ墨・タトゥー（タトゥーシールやペイントも）のある人の入浴をお断りしています。ほかのホテルの日帰り入浴は公式サイトに書かれていません（要確認）。入る前に受付で聞いてください。足湯と手湯は受付がありません。",
    "Toyako Manseikaku and Toya Sun Palace state on their official sites that guests with tattoos (including stickers or body paint) may not bathe. The other hotels’ day-bath pages say nothing either way, so ask at the front desk first. The foot baths and hand baths have no front desk.",
    U["manse"])

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    sapporo=dict(
        name=T("札幌駅（JR）", "Sapporo Station (JR)"), kind=T("駅", "Station"),
        blurb=T("特急北斗で洞爺まで1時間55分。全部の席が指定席なので、先にきっぷを取ります。",
                "The Hokuto limited express takes 1 hour 55 minutes to Toya. Every seat is reserved, so get your ticket first."),
        lat=43.06866, lng=141.35079,
        body=T("特急北斗（ほくと）は自由席がありません。乗る前に、みどりの窓口か指定席券売機で指定席を取ってください。札幌→洞爺は片道6,690円（乗車券3,960円＋指定席2,730円）。\n\n"
               "洞爺駅は交通系ICカード（Kitaca・Suicaなど）のエリアの外です。紙のきっぷで乗ります。帰りのきっぷも札幌で買っておくと安心です。\n\n"
               "外国のパスポートで使えるJR北海道レールパスなら、指定席も追加料金なしで取れます（パスでも席の指定は必要）。\n\n"
               "苫小牧（とまこまい）を過ぎると、左の窓に太平洋。雪の日は遅れや運休が出ることがあるので、出る前にJR北海道の運行情報を見てください。\n\n"
               "・高速バスで行くなら：札幌駅前7:40発の道南バス「札幌洞爺湖線」で洞爺湖温泉10:20着、3,700円。予約制（乗る2時間前まで、電話かWEB）。交通系ICカードは使えず、現金（おつりは出ません）・クレジットカードのタッチ決済・QR決済。帰りは洞爺湖温泉17:10発→札幌駅前19:50着。",
               "The Hokuto limited express has no unreserved seats. Reserve a seat at the ticket office or a reserved-seat machine before boarding. Sapporo to Toya is ¥6,690 one way (fare ¥3,960 + reserved seat ¥2,730).\n\n"
               "Toya Station is outside the IC-card area (Kitaca, Suica and others), so you need a paper ticket. Buying your return ticket in Sapporo saves worry later.\n\n"
               "With the JR Hokkaido Rail Pass (for foreign passport holders) reserved seats cost nothing extra, but you still need to get a seat ticket.\n\n"
               "After Tomakomai the Pacific is on the left. Snow can delay or cancel trains: check JR Hokkaido’s service status before you leave.\n\n"
               "· By highway bus: the Donan Bus Sapporo–Toyako line leaves Sapporo-ekimae at 7:40 and reaches Toyako Onsen at 10:20, ¥3,700. Booking is required (by phone or online, up to 2 hours before). No IC cards: cash (no change given), contactless credit card or QR payment. Back: Toyako Onsen 17:10 → Sapporo-ekimae 19:50."),
        gmaps=[gm("JR札幌駅", "JR Sapporo Station", 43.06866, 141.35079, "JR札幌駅")],
        links=[JR, link("info", "JR北海道のレールパス（英語）", "JR Hokkaido rail passes", U["railpass"]),
               link("official", "道南バス 都市間バスの予約", "Donan Bus highway bus booking", U["bus_web"])],
        rows=[row("fee", "札幌→洞爺 6,690円（乗車券3,960円＋指定席2,730円）", "Sapporo → Toya ¥6,690 (fare ¥3,960 + reserved seat ¥2,730)"),
              row("bus", "高速バス 札幌駅前7:40→洞爺湖温泉10:20、3,700円（予約制）", "Highway bus Sapporo-ekimae 7:40 → Toyako Onsen 10:20, ¥3,700 (booking required)")],
        tip=T("特急の時刻と運賃は乗換案内で2026年12月8日（火）・12日（土）のダイヤを確認しました。2027年3月のダイヤ改正のあとは確かめ直してください。高速バスは道南バスの公式の時刻表（2026年12月1日から）とよくある質問で確認しました。",
              "Train times and fares from a route planner for Tuesday 8 and Saturday 12 December 2026; check again after the March 2027 timetable change. Highway bus details from Donan Bus’s official timetable (from 1 December 2026) and FAQ.")),

    eki=dict(
        name=T("洞爺（とうや）駅と道南バス", "Toya Station and the Donan bus"), kind=T("駅・バス", "Station, bus"),
        blurb=T("湖までは駅前から道南バスで約20分。昭和新山まで行く便もあります。",
                "The lake is about 20 minutes by Donan bus from the station. Some buses go on to Showa-shinzan."),
        lat=42.550889, lng=140.763499,
        body=T("・バス：乗り場は駅を出てすぐの「洞爺駅前」。洞爺湖温泉まで約20分・400円、昭和新山まで約35分・700円。\n\n"
               "・支払い：交通系ICカードは使えません。現金（おつりは出ないので、車内の両替機で千円札などを崩します）か、クレジットカードのタッチ決済・QR決済。\n\n"
               "・洞爺駅前→洞爺湖温泉：8:13・8:55・9:55・11:00・11:43・12:10・13:10・13:43・14:25・14:43・15:45・16:38・17:05・17:48・18:55・19:48。\n"
               "・洞爺湖温泉→洞爺駅前：8:00・8:45・9:56・10:56・11:05・11:25・12:01・12:45・13:31・14:55・15:45・16:01・18:05・18:50（最終）。18:50より後の電車に乗るならタクシーです。\n\n"
               "・コインロッカー：駅にあります（中500円・大700円・800円、3日以内）。途中で寄る日は、ここに大きな荷物を入れてから湖へ。\n\n"
               "・冬はバス停も雪です。待つあいだは駅の中で。",
               "· Bus: the stop is Toya-ekimae, just outside the station. About 20 minutes and ¥400 to Toyako Onsen, about 35 minutes and ¥700 to Showa-shinzan.\n\n"
               "· Paying: no IC cards. Cash (no change is given, so break notes in the changer on board), contactless credit card or QR payment.\n\n"
               "· Toya-ekimae → Toyako Onsen: 8:13, 8:55, 9:55, 11:00, 11:43, 12:10, 13:10, 13:43, 14:25, 14:43, 15:45, 16:38, 17:05, 17:48, 18:55, 19:48.\n"
               "· Toyako Onsen → Toya-ekimae: 8:00, 8:45, 9:56, 10:56, 11:05, 11:25, 12:01, 12:45, 13:31, 14:55, 15:45, 16:01, 18:05, 18:50 (last). For later trains, take a taxi.\n\n"
               "· Coin lockers: in the station (¥500 medium, ¥700 and ¥800 large, up to 3 days). On a stopover, leave big bags here before heading to the lake.\n\n"
               "· In winter the bus stop is snowy too: wait inside the station."),
        gmaps=[gm("JR洞爺駅", "JR Toya Station", 42.550889, 140.763499, "JR洞爺駅")],
        links=[BUS, link("info", "道南バス よくあるご質問（支払い）", "Donan Bus FAQ (paying)", U["bus_faq"]), JR],
        rows=[row("fee", "バス 洞爺駅前→洞爺湖温泉400円、→昭和新山700円", "Bus Toya-ekimae → Toyako Onsen ¥400, → Showa-shinzan ¥700"),
              row("bus", "洞爺湖温泉からの最終 18:50発（洞爺駅19:08着）", "Last bus from Toyako Onsen 18:50 (Toya Station 19:08)")],
        tip=T("バスの時刻と運賃は道南バスの公式の時刻表（2026年10月1日改正）、支払い方法は道南バスのよくある質問、ロッカーはJR北海道のコインロッカー設置駅一覧で確認しました。",
              "Bus times and fares from Donan Bus’s official timetable (revised 1 October 2026), payment from its FAQ, lockers from JR Hokkaido’s coin-locker list.")),

    ropeway=dict(
        name=T("有珠山（うすざん）ロープウェイ", "Mt. Usu Ropeway"), kind=T("ロープウェイ・展望台", "Ropeway, lookouts"),
        blurb=T("6分で山の上へ。片側に洞爺湖と昭和新山、反対側に噴火でできた火口原と太平洋。",
                "Six minutes to the top: Lake Toya and Showa-shinzan on one side, the crater basin and the Pacific on the other."),
        lat=42.540281, lng=140.844363,
        body=T("山頂駅のすぐ上が洞爺湖展望台。湖と中島（なかじま）、晴れていれば羊蹄山（ようていざん）まで見えます。そこから歩いて有珠火口原展望台へ行くと、噴火でできた火口原と、その向こうに太平洋。ロープウェイと洞爺湖展望台だけなら約40分、火口原展望台まで行くと約60分が目安です。\n\n"
               "・15分おき（毎時00・15・30・45分）、片道約6分。上りの最終は、下りの最終の15分前。\n"
               "・時間（2026年の運行予定表）：11月中旬〜3月中旬 9:00〜16:00、3月中旬〜4月中旬 9:00〜16:30、4月中旬〜9月中旬 8:15〜17:45、9月中旬〜10月中旬 8:15〜17:15、10月中旬〜11月中旬 8:15〜16:30。\n"
               "・往復2,000円（中学生以上）、小学生1,000円。\n\n"
               "外輪山遊歩道（有珠外輪山展望台まで片道約1.1km）は11月〜4月は閉鎖です。天気で運休や時間の変更があるので、行く日の運行状況を公式サイトで見てください。",
               "The Lake Toya lookout is just above the top station: the lake, Nakajima island and, on a clear day, Mt. Yotei. Walk on to the Usu crater-basin lookout to see the basin left by eruptions and the Pacific beyond. Allow about 40 minutes for the ropeway and the lake lookout, about 60 minutes if you add the crater basin.\n\n"
               "· Every 15 minutes (on the hour, :15, :30, :45), about 6 minutes each way. The last ride up is 15 minutes before the last ride down.\n"
               "· Hours (2026 schedule): mid-November to mid-March 9:00–16:00; mid-March to mid-April 9:00–16:30; mid-April to mid-September 8:15–17:45; mid-September to mid-October 8:15–17:15; mid-October to mid-November 8:15–16:30.\n"
               "· Return ticket ¥2,000 (junior high and older), ¥1,000 for primary pupils.\n\n"
               "The outer-rim trail (about 1.1 km to the rim lookout) is closed from November to April. Weather can stop the ropeway or change its hours: check the official site on the day."),
        gmaps=[gm("有珠山ロープウェイ 山麓駅", "Mt. Usu Ropeway base station", 42.539048, 140.860459, "有珠山ロープウェイ"),
               gm("有珠山ロープウェイ 山頂駅", "Mt. Usu Ropeway top station", 42.540281, 140.844363, "有珠山ロープウェイ 山頂駅")],
        links=[RW, link("info", "洞爺湖有珠山ジオパーク（外輪山の道）", "Toya-Usu Geopark: summit trails", U["panorama"])],
        rows=[row("fee", "往復2,000円", "Return ¥2,000"),
              row("hours", "冬（11月中旬〜3月中旬）9:00〜16:00（上りの最終15:45）", "Winter (mid-Nov to mid-Mar) 9:00–16:00 (last ride up 15:45)", until="2027-03-15"),
              row("hours", "3月中旬〜4月中旬 9:00〜16:30、4月中旬〜9月中旬 8:15〜17:45（2026年の予定表）", "Mid-Mar to mid-Apr 9:00–16:30, mid-Apr to mid-Sep 8:15–17:45 (2026 schedule)", start="2027-03-01")],
        tip=T("時間・運賃・所要時間・火山村の店の時間は有珠山ロープウェイの公式サイト（2026年の運行予定表）で、外輪山遊歩道の冬の閉鎖は洞爺湖有珠山ジオパークのサイトで確認しました。2027年の運行予定は公式サイトで確かめてください。",
              "Hours, fares, timings and the shops at the base from the ropeway’s official site (2026 schedule); the winter closure of the rim trail from the Toya-Usu Geopark site. Check the 2027 schedule on the official site.")),

    showa=dict(
        name=T("昭和新山（しょうわしんざん）と火山村", "Showa-shinzan and the Kazan-mura shops"), kind=T("火山・お昼", "Volcano, lunch"),
        blurb=T("麦畑が持ち上がってできた、赤い溶岩の山。ロープウェイの麓の火山村でお昼とお土産。",
                "A red lava dome that pushed up through a wheat field. Lunch and souvenirs in Kazan-mura at the foot of the ropeway."),
        lat=42.54111, lng=140.86095,
        body=T("1943〜45年の噴火で、麦畑が押し上げられてできた山です（天然記念物）。ロープウェイ山麓駅の前の広場から、正面に見えます。ところどころ白い湯気が上がります。\n\n"
               "・火山村（ロープウェイ山麓駅）：有珠山食堂 噴火亭（10:30〜14:30）、Cafe Mt.USU（9:00〜15:30）、お山の売店 新山堂（9:00〜15:30）、火の國屋本舗（9:00〜16:00）。\n\n"
               "・バス 昭和新山→洞爺湖温泉：9:40・10:40・11:45・13:15・15:05・15:45発、約16分・400円。13:15のあとは15:05まで間があきます。",
               "This mountain rose out of a wheat field in the eruptions of 1943–45 and is a protected natural monument. You see it straight ahead from the square in front of the ropeway base station, with wisps of steam here and there.\n\n"
               "· Kazan-mura (the ropeway base): Usuzan Shokudo Funkatei (10:30–14:30), Cafe Mt.USU (9:00–15:30), the Shinzando kiosk (9:00–15:30) and Hinokuniya Honpo (9:00–16:00).\n\n"
               "· Bus Showa-shinzan → Toyako Onsen: 9:40, 10:40, 11:45, 13:15, 15:05, 15:45; about 16 minutes, ¥400. After 13:15 there is nothing until 15:05."),
        gmaps=[gm("昭和新山", "Showa-shinzan", 42.542553, 140.864352, "昭和新山"),
               gm("昭和新山 バス停（ロープウェイ山麓駅）", "Showa-shinzan bus stop (ropeway base)", 42.539048, 140.860459, "有珠山ロープウェイ")],
        links=[RW, BUS],
        rows=[row("bus", "昭和新山→洞爺湖温泉 9:40・10:40・11:45・13:15・15:05・15:45、400円", "Showa-shinzan → Toyako Onsen 9:40, 10:40, 11:45, 13:15, 15:05, 15:45, ¥400"),
              row("hours", "噴火亭 10:30〜14:30、Cafe Mt.USU 9:00〜15:30", "Funkatei 10:30–14:30, Cafe Mt.USU 9:00–15:30")],
        tip=T("店の時間と昭和新山の成り立ちは有珠山ロープウェイの公式サイト、バスは道南バスの公式の時刻表（2026年10月1日改正）で確認しました。店の休みの日は書かれていません。",
              "Shop hours and the mountain’s history from the ropeway’s official site; buses from Donan Bus’s official timetable (revised 1 October 2026). Shop closing days are not listed.")),

    kisen=dict(
        name=T("洞爺湖汽船（中島めぐりの遊覧船）", "Lake Toya cruise to Nakajima"), kind=T("遊覧船", "Lake cruise"),
        blurb=T("お城のような船で、湖の真ん中の中島をひと回り。冬は約45分、夏は島に降りられます。",
                "A castle-shaped boat around Nakajima in the middle of the lake: 45 minutes in winter, with a landing on the island in summer."),
        lat=42.56646, lng=140.818179,
        body=T("乗り場は、洞爺湖温泉のバスターミナルから歩いて5分ほどの「駅前桟橋」（ホテルグランドトーヤの裏手）。\n\n"
               "・冬（11月1日〜4月28日）：9:00〜16:00の毎正時に出て、湖をひと回り約45分。中島には降りられません。\n"
               "・夏（4月下旬〜10月末）：8:30〜16:30の30分おき。中島で降りて、30分後の船に乗り換えると約80分。島には森の博物館（中島・湖の森博物館）があります。\n"
               "・大人1,800円、小学生900円。WEBで買ったチケットも、出航10分前までに窓口で紙のチケットに交換します。\n\n"
               "花火の季節（4月下旬〜10月末）は、湖の上から花火を見る船も出ます（20:35〜21:20ごろ、1,900円。乗り場は万世閣と乃の風リゾートのあいだの本社前桟橋）。\n\n"
               "冬の湖の上は風が冷たいので、外のデッキに出るなら手袋と帽子を。",
               "The pier is Ekimae Sanbashi, about 5 minutes’ walk from the Toyako Onsen bus terminal (behind Hotel Grand Toya).\n\n"
               "· Winter (1 November–28 April): boats leave on the hour from 9:00 to 16:00 for a 45-minute loop. No landing on Nakajima.\n"
               "· Summer (late April to end of October): every 30 minutes from 8:30 to 16:30. Land on Nakajima and catch the boat 30 minutes later: about 80 minutes in all. The island has a small forest museum.\n"
               "· Adults ¥1,800, primary pupils ¥900. Tickets bought online must be exchanged for paper tickets at the window at least 10 minutes before departure.\n\n"
               "In the fireworks season (late April to end of October) a boat also goes out to watch the fireworks from the water (about 20:35–21:20, ¥1,900, from the main pier between Manseikaku and Nonokaze Resort).\n\n"
               "The wind on the lake is cold in winter: bring gloves and a hat if you go out on deck."),
        gmaps=[gm("洞爺湖汽船 駅前桟橋", "Lake Toya cruise pier (Ekimae Sanbashi)", 42.56646, 140.818179, "洞爺湖汽船")],
        links=[link("official", "洞爺湖汽船（運航時間・料金）", "Toyako Kisen (times, fares)", U["kisen"], U["kisen_en"]),
               link("info", "冬期運航・年末年始のお知らせ", "Winter and New Year sailings (Japanese)", U["kisen_news"])],
        rows=[row("fee", "大人1,800円", "Adults ¥1,800"),
              row("hours", "冬（11/1〜4/28）9:00〜16:00の毎正時、約45分", "Winter (1 Nov–28 Apr) on the hour 9:00–16:00, about 45 min", until="2027-04-28"),
              row("hours", "夏（4月下旬〜10月末）8:30〜16:30の30分おき、中島に降りられる", "Summer (late Apr–end Oct) every 30 min 8:30–16:30, landing on Nakajima", start="2027-04-01")],
        tip=T("時間・料金・乗り場は洞爺湖汽船の公式サイトの「運航時間・料金」と、冬期運航・年末年始のお知らせで確認しました。",
              "Times, fares and piers from Toyako Kisen’s official fares page and its winter and New Year notice.")),

    vc=dict(
        name=T("洞爺湖ビジターセンター・火山科学館", "Toyako Visitor Center and Volcano Science Museum"), kind=T("火山の博物館", "Volcano museum"),
        blurb=T("2000年の噴火では、温泉街のすぐ裏に火口ができました。その日の映像と、裏に残る壊れた建物。",
                "In 2000 craters opened right behind the hot-spring town. Film of the eruption, and the damaged buildings left behind it."),
        lat=42.563891, lng=140.815034,
        body=T("バスターミナルから西へ歩いて3〜4分。ビジターセンターでは洞爺湖のまわりの自然と有珠山の噴火の歴史、火山科学館では噴火の映像や実物の展示が見られます。2000年の噴火では、噴火の予測にしたがって前もって避難し、亡くなった人はいませんでした。\n\n"
               "・開館：10〜3月 10:00〜16:00、4〜9月 9:00〜17:00。月曜休み（祝日なら次の平日）、年末年始（2026年は12月29日〜1月4日）休み。\n"
               "・火山科学館：大人800円、小人400円。\n\n"
               "・金比羅火口災害遺構散策路（4月25日〜10月30日、9:00〜16:00）：裏の山へ上がる散策路。2000年の噴火の熱泥流が流れ込んだ公営浴場や住宅が、そのまま残されています。少し足をのばすと大きな火口の縁まで。冬は閉鎖。",
               "Three or four minutes’ walk west of the bus terminal. The visitor centre covers the lake’s nature and Mt. Usu’s eruptions; the Volcano Science Museum shows film of the eruptions and real objects. In 2000 people evacuated in advance, following the eruption forecast, and no one died.\n\n"
               "· Hours: October–March 10:00–16:00, April–September 9:00–17:00. Closed Mondays (the next weekday if Monday is a holiday) and over New Year (29 December–4 January in 2026–27).\n"
               "· Volcano Science Museum: adults ¥800, children ¥400.\n\n"
               "· Konpira crater disaster-remains trail (25 April–30 October, 9:00–16:00): a path up the hill behind the centre, past a public bath and housing hit by a hot mudflow in 2000 and left as they were. Go a little further to the rim of a large crater. Closed in winter."),
        gmaps=[gm("洞爺湖ビジターセンター", "Toyako Visitor Center", 42.563891, 140.815034, "洞爺湖ビジターセンター")],
        links=[link("official", "洞爺湖ビジターセンター・火山科学館", "Toyako Visitor Center", U["vc"], U["vc_en"]),
               link("info", "金比羅山麓ルート（ジオパーク）", "Konpira trail (Geopark)", U["konpira"])],
        rows=[row("fee", "火山科学館 大人800円", "Volcano Science Museum: adults ¥800"),
              row("hours", "10〜3月 10:00〜16:00、4〜9月 9:00〜17:00", "Oct–Mar 10:00–16:00, Apr–Sep 9:00–17:00"),
              row("closed", "月曜（祝日なら次の平日）、12/29〜1/4", "Mondays (next weekday after a holiday), 29 Dec–4 Jan")],
        tip=T("時間・休み・料金はビジターセンターの公式サイト、散策路の期間は洞爺湖温泉観光協会のレジャーのページとビジターセンターのお知らせ、散策路の中身は洞爺湖有珠山ジオパークのサイト、避難のことは有珠山ロープウェイの公式サイトで確認しました。",
              "Hours, closures and fees from the visitor centre’s site; trail season from the tourism association and the centre’s notice; trail details from the Toya-Usu Geopark; the evacuation from the ropeway’s official site.")),

    ashiyu=dict(
        name=T("湖ぞいの遊歩道と足湯「洞龍の湯」", "Lakeside promenade and Toron-no-yu foot bath"), kind=T("湖・足湯", "Lake, foot bath"),
        blurb=T("湖ぞいの遊歩道に彫刻が並びます。足湯につかって、正面に中島と羊蹄山。",
                "Sculptures line the lakeside promenade. Soak your feet with Nakajima and Mt. Yotei straight ahead."),
        lat=42.566108, lng=140.819607,
        body=T("温泉街の前は湖ぞいの遊歩道。「とうや湖ぐるっと彫刻公園」として、湖のまわりに58の彫刻が置かれています。\n\n"
               "・足湯「洞龍（とうろん）の湯」：洞爺観光ホテルの前の遊歩道ぞい。4月28日〜10月31日は9:00〜22:00、それ以外は10:00〜16:00。タオルの販売機があります。受付はありません。\n"
               "・足湯ポケットパーク「薬師（やくし）の湯」：道道2号ぞい。4月28日〜10月31日は9:00〜22:00、それ以外は10:00〜20:00。\n"
               "・手湯：温泉街のホテルや店の前に10か所。\n\n"
               "・日の入りの目安（洞爺湖温泉の位置で計算）：12月16:05ごろ、1月16:15〜16:45、2月16:50〜17:20、3月17:25〜18:00、6月19:15ごろ、10月17:20〜16:30。",
               "In front of the town runs a lakeside promenade. Fifty-eight sculptures stand around the lake as the Lake Toya Gurutto Sculpture Park.\n\n"
               "· Toron-no-yu foot bath: on the promenade in front of Toya Kanko Hotel. 9:00–22:00 from 28 April to 31 October, 10:00–16:00 the rest of the year. There is a towel vending machine and no front desk.\n"
               "· Yakushi-no-yu foot-bath park: on prefectural road 2. 9:00–22:00 from 28 April to 31 October, otherwise 10:00–20:00.\n"
               "· Hand baths: ten of them outside hotels and shops in town.\n\n"
               "· Sunset (calculated for the town): about 16:05 in December, 16:15–16:45 in January, 16:50–17:20 in February, 17:25–18:00 in March, about 19:15 in June, 17:20 down to 16:30 in October."),
        gmaps=[gm("足湯 洞龍の湯", "Toron-no-yu foot bath", 42.566108, 140.819607, "洞龍の湯"),
               gm("足湯 薬師の湯", "Yakushi-no-yu foot bath", 42.564632, 140.823798, "薬師の湯 洞爺湖温泉")],
        links=[link("info", "洞爺湖温泉の足湯・手湯（観光協会）", "Foot and hand baths (tourism association)", U["knowledge"]), LT],
        rows=[row("hours", "洞龍の湯 11月〜4月27日 10:00〜16:00", "Toron-no-yu Nov–27 Apr 10:00–16:00", until="2027-04-27"),
              row("hours", "洞龍の湯 4月28日〜10月31日 9:00〜22:00", "Toron-no-yu 28 Apr–31 Oct 9:00–22:00", start="2027-04-01")],
        tip=T("足湯・手湯の場所と時間は洞爺湖温泉観光協会の「洞爺湖温泉を知ろう」のページ、彫刻公園はレジャーのページで確認しました。日の入りは計算した目安です。",
              "Foot and hand baths from the tourism association’s guide page, the sculpture park from its leisure page. Sunset times are calculated estimates.")),

    yu=dict(
        name=T("ホテルの日帰り入浴", "Day baths at the hotels"), kind=T("温泉", "Hot spring"),
        blurb=T("日帰りで入れるホテルのお風呂が8か所。いちばん安いところで500円。",
                "Eight hotels let day visitors use their baths, from ¥500."),
        lat=42.565378, lng=140.809859,
        body=T("夕方に入りやすいところ（洞爺湖温泉観光協会の一覧 2026年4月調べと、各ホテルの公式サイト）：\n\n"
               "・北海ホテル：500円、15:00〜21:00。露天風呂・サウナ。タオルは別。いちばん西のはずれで、バスターミナルから歩いて7分ほど。\n"
               "・ホテルグランドトーヤ：600円、13:00〜21:00（最終受付20:00）。遊覧船の乗り場のすぐ前。\n"
               "・洞爺温泉ホテル華美：800円、12:00〜20:00（最終受付19:30）、朝は5:00〜9:00。\n"
               "・洞爺湖万世閣ホテルレイクサイドテラス：平日1,200円・土日祝1,500円、13:00〜21:00。プール・サウナ。\n\n"
               "混む日や特別な日は、日帰りを断られることがあります。\n\n"
               "・タトゥー：洞爺湖万世閣と洞爺サンパレスは、公式サイトで入れ墨・タトゥー（タトゥーシールやペイントも）のある人の入浴をお断りしています。ほかのホテルは公式サイトに書かれていません（要確認）。入る前に受付で聞いてください。断られたら、足湯と手湯であたたまってください。",
               "Easy ones for the late afternoon (from the tourism association’s list of April 2026 and the hotels’ own sites):\n\n"
               "· Hokkai Hotel: ¥500, 15:00–21:00. Outdoor bath and sauna; towels extra. At the far west end of town, about 7 minutes’ walk from the bus terminal.\n"
               "· Hotel Grand Toya: ¥600, 13:00–21:00 (last entry 20:00). Right by the cruise pier.\n"
               "· Toya Onsen Hotel Hanabi: ¥800, 12:00–20:00 (last entry 19:30), and 5:00–9:00 in the morning.\n"
               "· Toyako Manseikaku Hotel Lakeside Terrace: ¥1,200 on weekdays, ¥1,500 at weekends and on holidays, 13:00–21:00, with a pool and sauna.\n\n"
               "On busy or special days hotels may turn day visitors away.\n\n"
               "· Tattoos: Toyako Manseikaku and Toya Sun Palace state on their sites that guests with tattoos (including stickers or paint) may not bathe. The others say nothing on their sites, so ask at the front desk before you pay. If the answer is no, the foot and hand baths will still warm you up."),
        gmaps=[gm("北海ホテル", "Hokkai Hotel", 42.565378, 140.809859, "北海ホテル 洞爺湖"),
               gm("ホテルグランドトーヤ", "Hotel Grand Toya", 42.565643, 140.817844, "ホテルグランドトーヤ")],
        links=[link("info", "日帰り入浴一覧（PDF、観光協会）", "Day-bath list (PDF, tourism association)", U["bath_pdf"]),
               link("official", "北海ホテル 温泉", "Hokkai Hotel baths", U["hokkai"]),
               link("official", "ホテルグランドトーヤ 温泉", "Hotel Grand Toya baths", U["grand"])],
        rows=[row("fee", "500〜1,500円（ホテルによる）", "¥500–1,500 depending on the hotel")],
        tip=T("料金と時間は洞爺湖温泉観光協会の日帰り入浴一覧（2026年4月調べ）と各ホテルの公式サイトで確認しました（北海ホテルの時間は公式サイトの15:00〜を使いました）。タトゥーは公式サイトに書いてあるところだけ書いています。",
              "Prices and hours from the tourism association’s day-bath list (April 2026) and the hotels’ sites (Hokkai Hotel’s own site gives 15:00 as the opening time). Tattoo rules only where the official site states them.")),

    yoru=dict(
        name=T("夜の洞爺湖（光のトンネル・ロングラン花火）", "Lake Toya at night (light tunnel, fireworks)"), kind=T("夜", "Evening"),
        blurb=T("冬は温泉街の広場に光のトンネル。春から秋は、毎晩湖の上に花火が上がります。",
                "A tunnel of lights in the town square in winter; fireworks over the lake every night from spring to autumn."),
        lat=42.5648, lng=140.8182,
        body=T("・冬：洞爺湖温泉イルミネーショントンネル。バスターミナルのそばのにぎわい広場に、約40万球・長さ約70mの光のトンネル。2026年11月1日〜2027年4月27日、2月28日までは17:00〜22:00、3月1日からは18:00〜22:00。\n\n"
               "・春〜秋：洞爺湖ロングラン花火大会。2026年は4月28日〜10月31日の毎晩20:45から約20分、船で湖の上を動きながら打ち上げました。湖ぞいの遊歩道や、宿の湖側の部屋から見られます。雨でも上がりますが、風が不安定な日は中止。20:45は札幌への最終のバス・電車より後なので、見るなら1泊で。\n\n"
               "・冬花火：2026年は2月に10日間、20:30から約8分（洞爺湖汽船の本社前桟橋）。",
               "· Winter: the Toyako Onsen illumination tunnel, about 400,000 lights over 70 metres in Nigiwai Square by the bus terminal. 1 November 2026 to 27 April 2027: 17:00–22:00 until 28 February, 18:00–22:00 from 1 March.\n\n"
               "· Spring to autumn: the Lake Toya Long-Run Fireworks. In 2026 they ran every night from 28 April to 31 October, from 20:45 for about 20 minutes, launched from boats moving along the lake. Watch from the lakeside promenade or a lake-view room. They go ahead in rain but stop in unsteady wind. 20:45 is after the last bus and train to Sapporo, so stay the night to see them.\n\n"
               "· Winter fireworks: in 2026 there were ten nights in February, from 20:30 for about 8 minutes, at the cruise company’s main pier."),
        gmaps=[gm("洞爺湖温泉 にぎわい広場（バスターミナルのそば）", "Nigiwai Square (by the bus terminal)", 42.564434, 140.817699, "洞爺湖温泉バスターミナル")],
        links=[link("official", "イルミネーショントンネル（観光協会）", "Illumination tunnel (tourism association)", U["illu"]),
               link("official", "ロングラン花火大会（観光協会）", "Long-Run Fireworks (tourism association)", U["fw"])],
        rows=[row("hours", "光のトンネル 2月28日まで17:00〜22:00", "Light tunnel 17:00–22:00 until 28 Feb", until="2027-02-28"),
              row("hours", "光のトンネル 3月1日〜4月27日 18:00〜22:00", "Light tunnel 1 Mar–27 Apr 18:00–22:00", start="2027-02-15", until="2027-04-27"),
              row("fee", "無料", "Free")],
        tip=T("日程と時間は洞爺湖温泉観光協会のイベントのページ（イルミネーション・ロングラン花火・冬花火）、花火を見る場所は洞爺湖汽船の案内で確認しました。地図の位置はバスターミナルにしてあります（広場はそのそば）。",
              "Dates and times from the tourism association’s event pages; viewing spots from Toyako Kisen. The map pin is on the bus terminal; the square is next to it.")),

    machi=dict(
        name=T("洞爺湖温泉の町で食べる", "Eating in Toyako Onsen"), kind=T("お昼・晩ごはん", "Lunch, dinner"),
        blurb=T("1946年創業の洋食店のハンバーグか、魚介の食事処のホタテ丼。お昼は湖を見ながら。",
                "Hamburg steak at a Western-style restaurant open since 1946, or a scallop bowl at a seafood diner. Lunch with a lake view."),
        lat=42.565045, lng=140.819057,
        body=T("晩ごはん（洞爺湖温泉観光協会の店の紹介と、店のサイトで時間を確かめた店）：\n\n"
               "・レストラン望羊蹄（ぼうようてい）：1946年に開いた洋食店。開店のころに裏山の白樺で作った椅子やテーブルを、今も残しています。頼むなら名物のハンバーグセット（1,700円）。11:00〜15:30（ラストオーダー14:30）、17:00〜20:30（ラストオーダー19:30）。休みはおもに水曜で、店のサイトの「お報せ」に休業予定が出ます。お客が少ない夜は19時ごろに閉めることがあるので、晩ごはんは早めに。土日と12月19日〜1月末は予約を受けていません。クレジットカードが使えます。\n"
               "・めしどころ松前屋（まつまえや）：旬の魚介を気軽に食べられる食事処。名物はホタテ丼（1,650円）。12:00〜15:00、17:30〜21:00。\n\n"
               "お昼なら：\n\n"
               "・和食レストラン仙堂庵（せんどうあん）：洞爺湖のお菓子「わかさいも」の本店の2階。湖を見ながら、噴火湾ホタテ茶碗蒸し御膳（1,298円）を。11:00〜19:00（ラストオーダー18:00、季節で変わります）。\n"
               "・Soup Curry HLAHAL（ハラハル）：湖を望む大きな窓の、スープカレーの店。名物は北の海鮮と野菜（1,800円）。11:00〜15:00（ラストオーダー14:00）、定休日なし。\n"
               "・でめきん：盛りのいいパラパラのチャーハン（750円）が名物の、町の食堂。11:00〜14:00（材料がなくなりしだい終わり）。\n\n"
               "定休日と支払い方法は、書いていない店は要確認です。泊まる人は、宿の夕食つきで予約するのが楽です。",
               "Dinner (hours checked on the tourism association’s listings and the restaurants’ own sites):\n\n"
               "· Restaurant Boyotei: a Western-style restaurant opened in 1946, still using chairs and tables made from birch on the hill behind it when it opened. Order the signature hamburg steak set (¥1,700). 11:00–15:30 (last order 14:30) and 17:00–20:30 (last order 19:30). It closes mainly on Wednesdays; planned closing days are posted on its website. On quiet nights it may close around 19:00, so eat early. No table bookings at weekends or from 19 December to the end of January. Credit cards accepted.\n"
               "· Meshidokoro Matsumaeya: a casual seafood restaurant. Known for its scallop bowl (¥1,650). 12:00–15:00 and 17:30–21:00.\n\n"
               "For lunch:\n\n"
               "· Sendoan: Japanese food above the main shop of Wakasaimo, the lake’s best-known sweet. Look out over the lake over a set with scallop chawanmushi (¥1,298). 11:00–19:00 (last order 18:00; varies by season).\n"
               "· Soup Curry HLAHAL: soup curry by big windows facing the lake. The signature bowl is seafood and vegetables (¥1,800). 11:00–15:00 (last order 14:00), open every day.\n"
               "· Demekin: a town diner known for generous, fluffy fried rice (¥750). 11:00–14:00 (until ingredients run out).\n\n"
               "Where closing days and payment are not given, they are not confirmed. If you are staying the night, booking a room with dinner is the easy option."),
        gmaps=[gm("レストラン望羊蹄", "Restaurant Boyotei", 42.565045, 140.819057, "望羊蹄 洞爺湖温泉"),
               gm("めしどころ松前屋", "Meshidokoro Matsumaeya", 42.564893, 140.821836, "めしどころ松前屋 洞爺湖"),
               gm("和食レストラン仙堂庵", "Sendoan", 42.5660, 140.8190, "仙堂庵 わかさいも本舗 洞爺湖本店"),
               gm("Soup Curry HLAHAL", "Soup Curry HLAHAL", 42.5650, 140.8170, "SoupCurry HLAHAL 洞爺湖")],
        links=[link("info", "望羊蹄 お報せ（営業時間・休業予定）", "Boyotei: hours and closing days (Japanese)", U["boyotei"]),
               link("info", "洞爺湖温泉の飲食店（観光協会）", "Restaurants (tourism association)", U["rest"]),
               link("official", "Soup Curry HLAHAL 営業時間", "Soup Curry HLAHAL hours (Japanese)", U["hlahal"])],
        rows=[row("hours", "望羊蹄 11:00〜15:30・17:00〜20:30（L.O.19:30、おもに水曜休み）／松前屋 12:00〜15:00・17:30〜21:00", "Boyotei 11:00–15:30, 17:00–20:30 (LO 19:30; closed mainly Wednesdays) / Matsumaeya 12:00–15:00, 17:30–21:00"),
              row("hours", "お昼：仙堂庵 11:00〜（L.O.18:00）／HLAHAL 11:00〜15:00（L.O.14:00）／でめきん 11:00〜14:00", "Lunch: Sendoan from 11:00 (LO 18:00) / HLAHAL 11:00–15:00 (LO 14:00) / Demekin 11:00–14:00")],
        tip=T("店の時間と名物の値段は洞爺湖温泉観光協会の飲食のページ、望羊蹄は店のサイトの「お報せ」、HLAHAL は洞爺湖万世閣のお知らせで、2026年12月6日に確認しました。望羊蹄とHLAHAL のほかは、定休日と支払い方法が書かれていないので要確認です。",
              "Hours and signature-dish prices from the tourism association’s restaurant page; Boyotei from its own website, HLAHAL from Toyako Manseikaku’s notice, checked on 6 December 2026. Apart from Boyotei and HLAHAL, closing days and payment methods are not listed."),
        verified=False),

    nishiyama=dict(
        name=T("西山山麓火口散策路（にしやまさんろく かこう さんさくろ）", "Nishiyama crater trail"), kind=T("火山の散策路", "Volcano trail"),
        blurb=T("2000年の噴火で、国道の真ん中に火口ができました。池になった道路と、段々に割れたアスファルト。",
                "In 2000 a crater opened in the middle of a national highway. The road is now a pond, the asphalt broken into steps."),
        lat=42.560655, lng=140.801813,
        body=T("2000年の噴火で、国道230号をふさぐように火口ができました。枕木を並べた散策路で、道路の真ん中にできた大きな池、階段のように割れたアスファルト、取り残された重機や建物のあいだを歩きます。暮らしのすぐそばで起きた噴火が、そのまま残っています。\n\n"
               "・開放：4月25日〜10月30日、9:00〜16:00（天気で閉まることあり）。11月〜4月中旬は閉鎖。\n"
               "・行き方：洞爺湖温泉から洞爺駅行きのバスで3分、「西山遊歩道」で降ります（200円）。洞爺湖温泉8:45発→西山遊歩道8:48着。帰りは西山遊歩道10:07発のバスで洞爺湖温泉10:13着（そのまま昭和新山10:28着）。",
               "The 2000 eruption opened a crater right across National Route 230. A sleeper-plank path leads past a large pond in the middle of the road, asphalt cracked into steps, and abandoned machinery and buildings: an eruption that happened right among people’s homes, left as it was.\n\n"
               "· Open 25 April–30 October, 9:00–16:00 (may close in bad weather). Closed from November to mid-April.\n"
               "· Getting there: 3 minutes on a bus bound for Toya Station from Toyako Onsen; get off at Nishiyama Yuhodo (¥200). Toyako Onsen 8:45 → Nishiyama Yuhodo 8:48. Back on the 10:07 from Nishiyama Yuhodo to Toyako Onsen 10:13 (it continues to Showa-shinzan, 10:28)."),
        gmaps=[gm("西山山麓火口散策路（北口）", "Nishiyama crater trail (north entrance)", 42.560655, 140.801813, "西山山麓火口散策路")],
        links=[link("info", "西山山麓ルート（ジオパーク）", "Nishiyama trail (Geopark)", U["nishiyama"]), BUS],
        rows=[row("hours", "4月25日〜10月30日 9:00〜16:00（冬は閉鎖）", "25 Apr–30 Oct 9:00–16:00 (closed in winter)"),
              row("bus", "洞爺湖温泉8:45→西山遊歩道8:48／西山遊歩道10:07→洞爺湖温泉10:13", "Toyako Onsen 8:45 → Nishiyama Yuhodo 8:48 / back 10:07 → 10:13")],
        tip=T("期間と時間は洞爺湖温泉観光協会のレジャーのページ、散策路の中身は洞爺湖有珠山ジオパークのサイト、バスは道南バスの公式の時刻表で確認しました。",
              "Season and hours from the tourism association’s leisure page, trail details from the Toya-Usu Geopark, buses from Donan Bus’s official timetable.")),

    yado=dict(
        name=T("洞爺湖温泉に泊まる", "Staying at Toyako Onsen"), kind=T("宿", "Stay"),
        blurb=T("湖ぞいに温泉ホテルが並びます。湖側の部屋なら、夏は部屋から花火。",
                "Hot-spring hotels line the lake. In a lake-view room you can watch the summer fireworks from your window."),
        lat=42.5662, lng=140.8215,
        body=T("・湖側の部屋を選ぶと、朝の湖と、春〜秋の20:45からの花火が部屋から見られます。\n\n"
               "・町のレストランや食堂は、20〜21時ごろに閉まる店がほとんどです（観光協会と店のサイトで時間を確かめた店）。宿の夕食つきで予約するのが楽です。\n\n"
               "・タトゥー：大浴場の決まりは宿ごとに違います。洞爺湖万世閣と洞爺サンパレスは公式サイトでお断りと書いています。気になる人は、部屋に温泉のお風呂がある部屋を選ぶと、気にせず入れます。\n\n"
               "・宿泊料金とは別に、宿泊税と入湯税がかかります（宿の案内）。\n\n"
               "・12〜1月の日の出は7:00ごろ（計算した目安）。",
               "· Choose a lake-view room for the morning lake and, from spring to autumn, the 20:45 fireworks from your window.\n\n"
               "· Most restaurants in town close by 20:00–21:00 (those we checked with the tourism association and their own sites), so booking a room with dinner is easiest.\n\n"
               "· Tattoos: each hotel has its own rule for the large baths. Toyako Manseikaku and Toya Sun Palace say no on their sites. A room with its own hot-spring bath takes the worry away.\n\n"
               "· Accommodation tax and bathing tax are charged on top of the room rate (as the hotels note).\n\n"
               "· Sunrise is around 7:00 in December and January (calculated)."),
        gmaps=[gm("洞爺湖温泉（湖ぞい）", "Toyako Onsen lakeside", 42.5662, 140.8215, "洞爺湖温泉")],
        links=[LT, link("info", "宿の一覧（観光協会）", "Places to stay (tourism association)", "https://www.laketoya.com/stay/")],
        rows=[],
        tip=T("花火を部屋から見られることは洞爺湖汽船の案内、タトゥーは各ホテルの公式サイト、税はホテルグランドトーヤ・洞爺温泉ホテル華美のお知らせで確認しました。",
              "Fireworks from rooms per Toyako Kisen; tattoo rules from the hotels’ sites; taxes from notices on Hotel Grand Toya’s and Hotel Hanabi’s sites.")),

    kaeri=dict(
        name=T("洞爺駅から札幌・函館へ", "From Toya Station to Sapporo or Hakodate"), kind=T("駅", "Station"),
        blurb=T("特急北斗で札幌へ約2時間、函館へ約1時間50分。洞爺湖温泉からの最終バスは18:50発。",
                "About 2 hours to Sapporo and 1 hour 50 minutes to Hakodate on the Hokuto. The last bus from Toyako Onsen is 18:50."),
        lat=42.55095, lng=140.76340,
        body=T("・洞爺→札幌（6,690円）：12:38→14:41、15:30→17:30、16:53→18:47、18:34→20:36、19:47→21:41、最終20:40→22:41。\n"
               "・洞爺→函館（6,250円）：14:08→16:08、15:21→17:13、16:38→18:30、17:38→19:29、18:48→20:39、最終20:39→22:31。\n"
               "・バス 洞爺湖温泉→洞爺駅：12:01・12:45・13:31・14:55・15:45・16:01・18:05・18:50（最終）。約15〜22分。\n\n"
               "時刻は2026年12月のダイヤです。2027年3月のダイヤ改正のあとは確かめ直してください。",
               "· Toya → Sapporo (¥6,690): 12:38 → 14:41, 15:30 → 17:30, 16:53 → 18:47, 18:34 → 20:36, 19:47 → 21:41, last 20:40 → 22:41.\n"
               "· Toya → Hakodate (¥6,250): 14:08 → 16:08, 15:21 → 17:13, 16:38 → 18:30, 17:38 → 19:29, 18:48 → 20:39, last 20:39 → 22:31.\n"
               "· Bus Toyako Onsen → Toya Station: 12:01, 12:45, 13:31, 14:55, 15:45, 16:01, 18:05, 18:50 (last); 15–22 minutes.\n\n"
               "These are December 2026 times. Check again after the March 2027 timetable change."),
        gmaps=[gm("JR洞爺駅", "JR Toya Station", 42.550889, 140.763499, "JR洞爺駅")],
        links=[JR, BUS],
        rows=[row("train", "洞爺→札幌 最終20:40、洞爺→函館 最終20:39", "Last trains: Toya → Sapporo 20:40, Toya → Hakodate 20:39")],
        tip=T("特急の時刻と運賃は乗換案内の2026年12月8日（火）・12日（土）のダイヤ、バスは道南バスの公式の時刻表で確認しました。",
              "Train times and fares from a route planner for 8 and 12 December 2026; buses from Donan Bus’s official timetable.")),
)

# ---------------------------------------------------------------------------
# コースごとの時間割
# ---------------------------------------------------------------------------
DAY = dict(
    file="toya.json", course="day",
    order=["sapporo", "eki", "ropeway", "showa", "kisen", "vc", "ashiyu", "yu", "yoru", "machi", "kaeri"],
    spots=dict(
        sapporo=dict(
            pre=T("札幌8:43発の特急北斗6号で洞爺10:38着（平日・土曜とも）。バスで昭和新山へ直行して、ロープウェイで山の上へ。麓でお昼を食べたら温泉街に下りて、遊覧船、火山科学館、湖ぞいの足湯で日の入りを待ちます。ホテルのお風呂であたたまって、光のトンネル（冬）と晩ごはん。洞爺湖温泉18:50のバスで駅へ、19:47の北斗19号で札幌21:41着です。\n\n"
                  "冬（12〜2月）の日の入りに合わせた時間割です。高速バスで行くなら、洞爺湖温泉11:18発のバスから同じ時間割に合流できます。",
                  "Take the 8:43 Hokuto 6 from Sapporo to Toya, arriving 10:38 (weekdays and Saturdays). A bus takes you straight to Showa-shinzan and the ropeway up Mt. Usu. After lunch at the foot of the mountain, go down to the lakeside town for the cruise, the volcano museum and the foot bath at sunset. Warm up in a hotel bath, see the light tunnel (winter) and have dinner. The 18:50 bus from Toyako Onsen meets the 19:47 Hokuto 19, back in Sapporo at 21:41.\n\n"
                  "This timetable follows winter (December–February) sunsets. If you come by highway bus, join it on the 11:18 bus from Toyako Onsen."),
            notices=[N_WINTER, N_FIREWORKS],
            rows=[row("train", "札幌8:43→洞爺10:38（特急北斗6号）", "Sapporo 8:43 → Toya 10:38 (Hokuto 6)")],
            time=(DEP, "8:43（札幌駅に8:25ごろ）", "8:43 (be at Sapporo Station by about 8:25)")),
        eki=dict(
            pre=T("10:38に着いたら、駅の中で待って、11:00発の道南バスへ。洞爺湖温泉（11:18）を通って昭和新山11:33着、700円です。",
                  "Arriving at 10:38, wait inside the station for the 11:00 Donan bus. It passes Toyako Onsen (11:18) and reaches Showa-shinzan at 11:33; ¥700."),
            rows=[row("bus", "洞爺駅前11:00→昭和新山11:33、700円", "Toya-ekimae 11:00 → Showa-shinzan 11:33, ¥700")],
            time=(VIS, "10:38〜11:00", "10:38–11:00")),
        ropeway=dict(
            pre=T("昭和新山に着いたら、先にロープウェイへ（11:45の便）。洞爺湖展望台と火口原展望台まで行って、12:40ごろ下ります。",
                  "At Showa-shinzan, go up first (the 11:45 car). Take in both the lake lookout and the crater-basin lookout and come down around 12:40."),
            notices=[N_ROPE_JAN],
            time=(VIS, "11:45〜12:40", "11:45–12:40")),
        showa=dict(
            pre=T("麓の火山村でお昼（噴火亭は14:30まで）。食べたら広場で昭和新山を正面に。13:15のバスで温泉街へ（洞爺湖温泉13:31着、400円）。これを逃すと次は15:05です。",
                  "Lunch in Kazan-mura (Funkatei is open until 14:30), then look at Showa-shinzan from the square. Take the 13:15 bus to the lakeside town (Toyako Onsen 13:31, ¥400). Miss it and the next is 15:05."),
            rows=[row("bus", "昭和新山13:15→洞爺湖温泉13:31、400円", "Showa-shinzan 13:15 → Toyako Onsen 13:31, ¥400")],
            time=(VIS, "12:40〜13:15", "12:40–13:15")),
        kisen=dict(
            pre=T("バスターミナルから乗り場まで歩いて5分。冬は毎正時に出るので、14:00の船に（約45分）。",
                  "Five minutes’ walk from the bus terminal to the pier. In winter boats leave on the hour: take the 14:00 (about 45 minutes)."),
            notices=[N_KISEN_WINTER, N_YEAREND],
            time=(VIS, "14:00〜14:45", "14:00–14:45")),
        vc=dict(
            pre=T("船を降りて西へ歩いて約5分。冬は16:00まで。月曜（祝日なら次の平日）は休みなので、その日は湖ぞいをゆっくり歩いてください。",
                  "About 5 minutes’ walk west from the pier. Open until 16:00 in winter. It closes on Mondays (the next weekday after a holiday): on those days, take the lakeside slowly instead."),
            notices=[N_VC_MON, N_TRAILS],
            time=(VIS, "14:55〜15:35", "14:55–15:35")),
        ashiyu=dict(
            pre=T("洞龍の湯は冬は16:00まで。先に足湯、そのあと遊歩道を歩いて日の入り（12月は16:05ごろ）を見ます。",
                  "Toron-no-yu closes at 16:00 in winter, so soak your feet first, then walk the promenade for the sunset (around 16:05 in December)."),
            time=(VIS, "15:40〜16:10", "15:40–16:10")),
        yu=dict(
            pre=T("日が沈んだら、ホテルの日帰り入浴であたたまります。17:20ごろに出ます。",
                  "After sunset, warm up in a hotel day bath. Leave around 17:20."),
            notices=[N_TATTOO],
            time=(VIS, "16:15〜17:20", "16:15–17:20")),
        yoru=dict(
            pre=T("お風呂のあと、バスターミナルのそばの広場へ。冬は17:00から点灯しています（3月からは18:00からなので、晩ごはんのあとに）。",
                  "After the bath, go to the square by the bus terminal. In winter the lights are on from 17:00 (from 18:00 in March, so go after dinner then)."),
            notices=[N_ILLU, N_WINTER_FW, N_FIREWORKS],
            time=(VIS, "17:25〜17:40", "17:25–17:40")),
        machi=dict(
            pre=T("17:45ごろから晩ごはん。18:50のバスに乗るので、18:40には店を出ます。",
                  "Dinner from about 17:45. Leave the restaurant by 18:40 for the 18:50 bus."),
            time=(VIS, "17:45〜18:40", "17:45–18:40")),
        kaeri=dict(
            pre=T("洞爺湖温泉18:50の最終バスで洞爺駅19:08着。19:47の北斗19号で札幌21:41着です。早く帰るなら、18:05のバス→18:34の北斗17号（札幌20:36着）。高速バスで帰るなら洞爺湖温泉17:10発→札幌駅前19:50着（予約制。晩ごはんを外します）。",
                  "The last bus leaves Toyako Onsen at 18:50 and reaches Toya Station at 19:08. The 19:47 Hokuto 19 arrives in Sapporo at 21:41. To get back earlier, take the 18:05 bus and the 18:34 Hokuto 17 (Sapporo 20:36). By highway bus: Toyako Onsen 17:10 → Sapporo-ekimae 19:50 (booking required; skip dinner)."),
            rows=[row("bus", "洞爺湖温泉18:50→洞爺駅19:08（最終）", "Toyako Onsen 18:50 → Toya Station 19:08 (last bus)"),
                  row("train", "洞爺19:47→札幌21:41（特急北斗19号）", "Toya 19:47 → Sapporo 21:41 (Hokuto 19)")],
            time=(DEP, "19:47（バスは洞爺湖温泉18:50発）", "19:47 (bus from Toyako Onsen at 18:50)")),
    ))

STOP = dict(
    file="toya-stop.json", course="stop",
    order=["eki", "ropeway", "showa", "kisen", "vc", "ashiyu", "yu", "yoru", "machi", "kaeri"],
    spots=dict(
        eki=dict(
            pre=T("札幌から函館へ移る日に、洞爺で降りて湖を回ります。札幌8:43の北斗6号で洞爺10:38着（函館から札幌へ移る日は、函館8:56の北斗5号で10:49着）。駅のコインロッカーに大きな荷物を入れて、11:00のバスで昭和新山へ（11:33着、700円）。\n\n"
                  "きっぷ：乗車券は札幌〜函館の1枚で、洞爺で途中下車できます（100kmを超える乗車券。交通系ICカードではできません）。指定席は乗る列車ごとに2本取ります。JR北海道レールパスなら追加料金なしです。",
                  "On the day you move from Sapporo to Hakodate, get off at Toya and see the lake. The 8:43 Hokuto 6 from Sapporo reaches Toya at 10:38 (going from Hakodate to Sapporo, the 8:56 Hokuto 5 arrives at 10:49). Put big bags in a station coin locker and take the 11:00 bus to Showa-shinzan (11:33, ¥700).\n\n"
                  "Tickets: one Sapporo–Hakodate fare ticket lets you break the journey at Toya (fare tickets over 100 km allow stopovers; IC cards do not). Reserve a seat for each of the two trains. With a JR Hokkaido Rail Pass there is nothing extra to pay."),
            notices=[N_WINTER],
            rows=[row("train", "札幌8:43→洞爺10:38（北斗6号）／函館8:56→洞爺10:49（北斗5号）", "Sapporo 8:43 → Toya 10:38 (Hokuto 6) / Hakodate 8:56 → Toya 10:49 (Hokuto 5)"),
                  row("fee", "乗車券 札幌→函館 6,600円、指定席は洞爺の前後で2,730円ずつ", "Fare Sapporo → Hakodate ¥6,600; reserved seats ¥2,730 for each train"),
                  row("bus", "洞爺駅前11:00→昭和新山11:33、700円", "Toya-ekimae 11:00 → Showa-shinzan 11:33, ¥700")],
            links=[link("info", "途中下車のルール（JR北海道）", "Stopover rules (JR Hokkaido, Japanese)", U["stopover"]),
                   link("info", "コインロッカーのある駅（PDF）", "Stations with coin lockers (PDF)", U["locker"]), BUS],
            time=(VIS, "10:38〜11:00", "10:38–11:00")),
        ropeway=dict(
            pre=T("昭和新山に着いたら、先にロープウェイへ（11:45の便）。12:40ごろ下ります。",
                  "At Showa-shinzan, go up first (the 11:45 car) and come down around 12:40."),
            notices=[N_ROPE_JAN],
            time=(VIS, "11:45〜12:40", "11:45–12:40")),
        showa=dict(
            pre=T("麓の火山村でお昼。13:15のバスで温泉街へ（13:31着、400円）。",
                  "Lunch in Kazan-mura, then the 13:15 bus to the lakeside town (13:31, ¥400)."),
            time=(VIS, "12:40〜13:15", "12:40–13:15")),
        kisen=dict(
            pre=T("14:00の船で中島をひと回り（冬、約45分）。", "The 14:00 boat around Nakajima (winter, about 45 minutes)."),
            notices=[N_KISEN_WINTER, N_YEAREND],
            time=(VIS, "14:00〜14:45", "14:00–14:45")),
        vc=dict(
            pre=T("船を降りて西へ5分。月曜は休み。", "Five minutes west of the pier. Closed on Mondays."),
            notices=[N_VC_MON, N_TRAILS],
            time=(VIS, "14:55〜15:35", "14:55–15:35")),
        ashiyu=dict(
            pre=T("足湯は冬は16:00まで。そのあと遊歩道で日の入り（12月は16:05ごろ）。", "The foot bath closes at 16:00 in winter. Then the promenade at sunset (around 16:05 in December)."),
            time=(VIS, "15:40〜16:10", "15:40–16:10")),
        yu=dict(
            pre=T("函館へ向かう日は、16:55までにお風呂を出ます。", "If you are going on to Hakodate, be out of the bath by 16:55."),
            notices=[N_TATTOO],
            time=(VIS, "16:15〜16:55", "16:15–16:55")),
        yoru=dict(
            pre=T("冬は17:00に点灯。見たらそのまま晩ごはんへ。", "In winter the lights come on at 17:00. Then straight on to dinner."),
            notices=[N_ILLU],
            time=(VIS, "17:00〜17:10", "17:00–17:10")),
        machi=dict(
            pre=T("18:05のバスに乗るので、17:55には店を出ます。17:00から開く望羊蹄が合います。",
                  "Leave by 17:55 for the 18:05 bus. Boyotei, open from 17:00, fits best."),
            time=(VIS, "17:10〜17:55", "17:10–17:55")),
        kaeri=dict(
            pre=T("函館へ：洞爺湖温泉18:05のバスで洞爺駅18:19着。ロッカーの荷物を出して、18:48の北斗20号で函館20:39着。\n\n"
                  "札幌へ（函館から来た日）：晩ごはんをゆっくり食べて、18:50の最終バス→19:08着、19:47の北斗19号で札幌21:41着。\n\n"
                  "函館で夜景も見たい日は、お風呂と晩ごはんを外して16:01のバス（洞爺駅16:23着）→16:38の北斗16号で函館18:30着。函館山ロープウェイの上りの最終は、10月〜4月19日は20:30です。",
                  "To Hakodate: the 18:05 bus from Toyako Onsen reaches Toya Station at 18:19. Collect your bags and take the 18:48 Hokuto 20, arriving in Hakodate at 20:39.\n\n"
                  "To Sapporo (coming from Hakodate): take dinner slowly, then the last bus at 18:50 (19:08) and the 19:47 Hokuto 19, arriving in Sapporo at 21:41.\n\n"
                  "Want the Hakodate night view the same evening? Skip the bath and dinner, take the 16:01 bus (Toya Station 16:23) and the 16:38 Hokuto 16, arriving in Hakodate at 18:30. The last ride up Mt. Hakodate is 20:30 from October to 19 April."),
            rows=[row("train", "洞爺18:48→函館20:39（北斗20号）／洞爺19:47→札幌21:41（北斗19号）", "Toya 18:48 → Hakodate 20:39 (Hokuto 20) / Toya 19:47 → Sapporo 21:41 (Hokuto 19)")],
            links=[JR, link("official", "函館山ロープウェイ（営業時間）", "Mt. Hakodate Ropeway (hours)", U["hk_rw"]), BUS],
            time=(DEP, "18:48（函館へ）／19:47（札幌へ）", "18:48 (to Hakodate) / 19:47 (to Sapporo)")),
    ))

STAY = dict(
    file="toya-stay.json", course="stay",
    order=["sapporo", "eki", "machi", "ropeway", "showa", "ashiyu", "yado", "yoru", "nishiyama", "vc", "kisen", "kaeri"],
    spots=dict(
        sapporo=dict(
            pre=T("1泊すると、湖のまわりを急がずに回れて、夜（冬は光のトンネル、春〜秋は毎晩の花火）と静かな朝の湖が加わります。1日目は札幌8:43の北斗6号で洞爺10:38着。お昼を食べてからロープウェイと昭和新山、湖ぞいの足湯で日の入り、宿へ。2日目は火山科学館と遊覧船、お昼のあと15:30の北斗13号で札幌17:30着（函館へ抜けるなら14:08の北斗12号で16:08着）。",
                  "Staying a night lets you take the lake slowly and adds the evening (the light tunnel in winter, fireworks every night from spring to autumn) and a quiet morning on the water. Day 1: the 8:43 Hokuto 6 from Sapporo reaches Toya at 10:38. Lunch, then the ropeway and Showa-shinzan, the lakeside foot bath at sunset, and your hotel. Day 2: the volcano museum and the lake cruise, lunch, then the 15:30 Hokuto 13 to Sapporo, arriving 17:30 (or on to Hakodate by the 14:08 Hokuto 12, arriving 16:08)."),
            notices=[N_WINTER],
            rows=[row("train", "札幌8:43→洞爺10:38（特急北斗6号）", "Sapporo 8:43 → Toya 10:38 (Hokuto 6)")],
            time=(DEP, "1日目 8:43（札幌駅に8:25ごろ）", "Day 1, 8:43 (be at Sapporo Station by about 8:25)")),
        eki=dict(
            pre=T("11:00のバスで洞爺湖温泉11:18着（400円）。", "The 11:00 bus reaches Toyako Onsen at 11:18 (¥400)."),
            rows=[row("bus", "洞爺駅前11:00→洞爺湖温泉11:18、400円", "Toya-ekimae 11:00 → Toyako Onsen 11:18, ¥400")],
            time=(VIS, "1日目 10:38〜11:18", "Day 1, 10:38–11:18")),
        machi=dict(
            pre=T("先に宿に荷物を預けて（チェックイン前に預けられるか、予約のときに確かめてください）、お昼。12:50のバスで昭和新山へ向かいます。2日目の帰る前のお昼にも。",
                  "Leave your bags at the hotel first (check when booking that they will hold them before check-in), then lunch. Catch the 12:50 bus to Showa-shinzan. Come back here for lunch on day 2 as well."),
            time=(VIS, "1日目 11:30〜12:40／2日目 11:50〜12:50", "Day 1, 11:30–12:40 / Day 2, 11:50–12:50")),
        ropeway=dict(
            pre=T("洞爺湖温泉12:50のバスで昭和新山13:05着（400円）。13:15の便で上がって、14:15ごろ下ります。",
                  "The 12:50 bus from Toyako Onsen reaches Showa-shinzan at 13:05 (¥400). Ride up at 13:15 and come down around 14:15."),
            notices=[N_ROPE_JAN],
            rows=[row("bus", "洞爺湖温泉12:50→昭和新山13:05、400円", "Toyako Onsen 12:50 → Showa-shinzan 13:05, ¥400")],
            time=(VIS, "1日目 13:15〜14:15", "Day 1, 13:15–14:15")),
        showa=dict(
            pre=T("広場で昭和新山を正面に。Cafe Mt.USU（15:30まで）でひと休みして、15:05のバスで温泉街へ（15:20着）。",
                  "See Showa-shinzan from the square and rest at Cafe Mt.USU (until 15:30). The 15:05 bus gets you back to town at 15:20."),
            rows=[row("bus", "昭和新山15:05→洞爺湖温泉15:20、400円", "Showa-shinzan 15:05 → Toyako Onsen 15:20, ¥400")],
            time=(VIS, "1日目 14:15〜15:05", "Day 1, 14:15–15:05")),
        ashiyu=dict(
            pre=T("バスを降りたら湖ぞいへ。洞龍の湯は冬は16:00まで。日の入り（12月は16:05ごろ）まで遊歩道を歩きます。",
                  "From the bus, head for the lakeside. Toron-no-yu closes at 16:00 in winter. Walk the promenade until sunset (around 16:05 in December)."),
            time=(VIS, "1日目 15:25〜16:10", "Day 1, 15:25–16:10")),
        yado=dict(
            pre=T("チェックインして温泉。晩ごはんは宿で。", "Check in and soak. Dinner at the hotel."),
            notices=[N_TATTOO],
            time=(VIS, "1日目 16:15〜", "Day 1, from 16:15")),
        yoru=dict(
            pre=T("晩ごはんのあと、冬は光のトンネル（22:00まで）へ。春〜秋は20:45からの花火を、湖ぞいか部屋から。",
                  "After dinner, the light tunnel in winter (until 22:00). From spring to autumn, watch the 20:45 fireworks from the lakeside or your room."),
            notices=[N_ILLU, N_WINTER_FW, N_FIREWORKS],
            time=(VIS, "1日目 19:30〜20:00（春〜秋の花火は20:45〜21:05）", "Day 1, 19:30–20:00 (fireworks 20:45–21:05 from spring to autumn)")),
        nishiyama=dict(
            pre=T("4月25日〜10月30日だけ（冬は閉鎖なので、最初は選ばれていません）。2日目の朝、洞爺湖温泉8:45のバスで西山遊歩道8:48着。9:00に開きます。10:07のバスで洞爺湖温泉（10:13着）へ戻ります。",
                  "Only from 25 April to 30 October (closed in winter, so it is not selected at first). On the morning of day 2, the 8:45 bus from Toyako Onsen reaches Nishiyama Yuhodo at 8:48; the trail opens at 9:00. Return on the 10:07 bus (Toyako Onsen 10:13)."),
            notices=[N_TRAILS],
            time=(VIS, "2日目 8:50〜10:05（4月下旬〜10月）", "Day 2, 8:50–10:05 (late April–October)")),
        vc=dict(
            pre=T("2日目。チェックアウトして宿に荷物を預け、開館（冬は10:00）に合わせて。月曜は休みです。春〜秋は裏の金比羅火口の散策路も歩けます。",
                  "Day 2. Check out, leave your bags at the hotel and arrive as it opens (10:00 in winter). Closed on Mondays. From spring to autumn, walk the Konpira crater trail behind it too."),
            notices=[N_VC_MON],
            time=(VIS, "2日目 10:00〜10:45", "Day 2, 10:00–10:45")),
        kisen=dict(
            pre=T("11:00の船で中島をひと回り（冬、約45分）。春〜秋は30分おきに出るので、中島に降りて森の博物館も（約80分）。",
                  "The 11:00 boat around Nakajima (winter, about 45 minutes). From spring to autumn boats run every 30 minutes: land on Nakajima and see the forest museum (about 80 minutes)."),
            notices=[N_KISEN_WINTER, N_YEAREND],
            time=(VIS, "2日目 11:00〜11:45", "Day 2, 11:00–11:45")),
        kaeri=dict(
            pre=T("お昼（3番の店）のあと、薬師の湯の足湯やお土産でひと休み。宿で荷物を受け取り、洞爺湖温泉14:55のバスで洞爺駅15:09着、15:30の北斗13号で札幌17:30着。\n\n"
                  "函館へ抜けるなら、12:45のバス→洞爺駅13:03着、14:08の北斗12号で函館16:08着。札幌へ高速バスで帰るなら、洞爺湖温泉12:50発→札幌駅前15:30着（予約制）。",
                  "After lunch (stop 3), rest at the Yakushi-no-yu foot bath or shop for souvenirs. Collect your bags, take the 14:55 bus from Toyako Onsen to Toya Station (15:09) and the 15:30 Hokuto 13, arriving in Sapporo at 17:30.\n\n"
                  "Going on to Hakodate: the 12:45 bus reaches the station at 13:03 for the 14:08 Hokuto 12, arriving 16:08. By highway bus to Sapporo: Toyako Onsen 12:50 → Sapporo-ekimae 15:30 (booking required)."),
            rows=[row("bus", "洞爺湖温泉14:55→洞爺駅15:09", "Toyako Onsen 14:55 → Toya Station 15:09"),
                  row("train", "洞爺15:30→札幌17:30（北斗13号）／洞爺14:08→函館16:08（北斗12号）", "Toya 15:30 → Sapporo 17:30 (Hokuto 13) / Toya 14:08 → Hakodate 16:08 (Hokuto 12)")],
            time=(DEP, "2日目 15:30（札幌へ）／14:08（函館へ）", "Day 2, 15:30 (to Sapporo) / 14:08 (to Hakodate)")),
    ))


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
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [BUS])),
               notices=o.get("notices", []),
               info={"rows": o.get("rows", []) + b["rows"], "cash": False, "tip": b["tip"], "checked": CHECKED},
               photos=PHOTOS[sid])
    if b.get("verified") is False:
        out["info"]["verified"] = False
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


for C in (DAY, STOP, STAY):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en, start=None, to=None: {k: v for k, v in {"spot": N[sid], "rule": rule, "text": T(ja, en), "from": start, "to": to}.items() if v is not None}
    fixed = [k for k in ("sapporo", "eki", "kaeri") if k in N]
    picks = [N[k] for k in C["order"] if k not in fixed]
    auto = {str(N[k]): {"always": True} for k in fixed}
    if C is DAY:
        default = picks
        sections = [{"first": 1, "last": N["eki"], "area": T("札幌→洞爺", "Sapporo → Toya"), "title": T("8:43の特急で洞爺へ、バスで昭和新山へ", "The 8:43 express to Toya, then a bus to Showa-shinzan")},
                    {"first": N["ropeway"], "last": N["showa"], "area": T("有珠山・昭和新山", "Mt. Usu · Showa-shinzan"), "title": T("ロープウェイで山の上へ、麓でお昼", "Up the ropeway, lunch at the foot")},
                    {"first": N["kisen"], "last": N["ashiyu"], "area": T("洞爺湖温泉", "Toyako Onsen"), "title": T("遊覧船、火山科学館、足湯で日の入り", "Lake cruise, volcano museum, foot bath at sunset")},
                    {"first": N["yu"], "last": N["kaeri"], "area": T("夜・帰り", "Evening · home"), "title": T("お風呂、光のトンネル、晩ごはん、19:47の特急で札幌へ", "A bath, the light tunnel, dinner, the 19:47 back to Sapporo")}]
        hints = [
            h("ropeway", {"none": ns("ropeway")},
              "ロープウェイに乗らない日（雲・強い風・1月の点検）は、11:00のバスを洞爺湖温泉（11:18）で降りて、先に遊覧船と火山科学館へ。昭和新山へは12:50のバス（13:05着）、帰りは15:05のバスです。",
              "Not riding the ropeway (cloud, strong wind or the January inspection)? Get off the 11:00 bus at Toyako Onsen (11:18) and do the cruise and museum first. For Showa-shinzan take the 12:50 bus (13:05) and come back on the 15:05."),
            h("kaeri", {"none": ns("yu", "machi")},
              "お風呂と晩ごはんを外すなら、16:01のバス（洞爺駅16:23着）→16:53の北斗15号で札幌18:47着。",
              "Skipping the bath and dinner? Take the 16:01 bus (Toya Station 16:23) and the 16:53 Hokuto 15, arriving in Sapporo at 18:47."),
            h("yoru", {"any": ns("yoru")},
              "3月1日からは光のトンネルの点灯が18:00からになります。晩ごはんを先にして、18:40ごろトンネルへ。",
              "From 1 March the light tunnel comes on at 18:00. Have dinner first and see it around 18:40.", start="2027-02-20", to="2027-04-27"),
        ]
        note = "「札幌から日帰り」。札幌8:43→洞爺10:38→バス11:00→昭和新山11:33→ロープウェイ11:45→火山村でお昼→バス13:15→遊覧船14:00→火山科学館→足湯と日の入り→日帰り入浴→光のトンネル→晩ごはん→バス18:50→洞爺19:47→札幌21:41。"
    elif C is STOP:
        default = picks
        sections = [{"first": 1, "last": N["eki"], "area": T("洞爺駅で途中下車", "Stopover at Toya"), "title": T("ロッカーに荷物、11:00のバスで昭和新山へ", "Bags in a locker, the 11:00 bus to Showa-shinzan")},
                    {"first": N["ropeway"], "last": N["showa"], "area": T("有珠山・昭和新山", "Mt. Usu · Showa-shinzan"), "title": T("ロープウェイで山の上へ、麓でお昼", "Up the ropeway, lunch at the foot")},
                    {"first": N["kisen"], "last": N["ashiyu"], "area": T("洞爺湖温泉", "Toyako Onsen"), "title": T("遊覧船、火山科学館、足湯で日の入り", "Lake cruise, volcano museum, foot bath at sunset")},
                    {"first": N["yu"], "last": N["kaeri"], "area": T("夜・函館へ", "Evening · on to Hakodate"), "title": T("お風呂、光のトンネル、晩ごはん、18:48の特急で函館へ", "A bath, the light tunnel, dinner, the 18:48 to Hakodate")}]
        hints = [
            h("ropeway", {"none": ns("ropeway")},
              "ロープウェイに乗らない日は、11:00のバスを洞爺湖温泉（11:18）で降りて、先に遊覧船と火山科学館へ。昭和新山へは12:50のバス（13:05着）、帰りは15:05のバスです。",
              "Not riding the ropeway? Get off the 11:00 bus at Toyako Onsen (11:18) and do the cruise and museum first. For Showa-shinzan take the 12:50 bus (13:05) and come back on the 15:05."),
            h("kaeri", {"none": ns("yu", "yoru", "machi")},
              "夜を外すなら、16:01のバス（洞爺駅16:23着）→16:38の北斗16号で函館18:30着。その夜に函館山の夜景にも間に合います（上りの最終は10月〜4月19日20:30）。",
              "Leaving out the evening? Take the 16:01 bus (Toya Station 16:23) and the 16:38 Hokuto 16, arriving in Hakodate at 18:30, in time for the Mt. Hakodate night view the same evening (last ride up 20:30 from October to 19 April)."),
        ]
        note = "「札幌〜函館の途中に寄る」。札幌8:43→洞爺10:38（函館8:56→10:49）→ロッカー→バス11:00→昭和新山→ロープウェイ→火山村でお昼→バス13:15→遊覧船14:00→火山科学館→足湯と日の入り→日帰り入浴→光のトンネル→晩ごはん→バス18:05→洞爺18:48→函館20:39（札幌へは19:47→21:41）。"
    else:
        default = [n for n in picks if n != N["nishiyama"]]
        sections = [{"first": 1, "last": N["machi"], "area": T("1日目 札幌→洞爺湖温泉", "Day 1 · Sapporo → Toyako Onsen"), "title": T("8:43の特急で洞爺へ、温泉街でお昼", "The 8:43 express to Toya, lunch in town")},
                    {"first": N["ropeway"], "last": N["showa"], "area": T("1日目 有珠山・昭和新山", "Day 1 · Mt. Usu · Showa-shinzan"), "title": T("ロープウェイで山の上へ、麓でひと休み", "Up the ropeway, a break at the foot")},
                    {"first": N["ashiyu"], "last": N["yoru"], "area": T("1日目 湖と温泉の夜", "Day 1 · lake and hot-spring evening"), "title": T("足湯で日の入り、宿の温泉、光のトンネルか花火", "Foot bath at sunset, the hotel bath, lights or fireworks")},
                    {"first": N["nishiyama"], "last": N["kaeri"], "area": T("2日目 噴火の跡と湖", "Day 2 · eruption sites and the lake"), "title": T("火山科学館、遊覧船、お昼、15:30の特急で札幌へ", "Volcano museum, lake cruise, lunch, the 15:30 to Sapporo")}]
        hints = [
            h("nishiyama", {"any": ns("nishiyama")},
              "西山の散策路を入れると、2日目は8:45のバスで出ます。戻ってから火山科学館（夏は9:00から）、遊覧船は11:00か11:30の船に。",
              "With the Nishiyama trail, leave on the 8:45 bus on day 2. Back in town, the volcano museum (from 9:00 in summer) and the 11:00 or 11:30 boat."),
            h("vc", {"none": ns("vc")},
              "火山科学館が休みの月曜は、朝の湖ぞいをゆっくり歩いて、10:00の船に乗ってもかまいません。",
              "On Mondays when the museum is closed, walk the lakeside in the morning and take the 10:00 boat instead."),
            h("kaeri", {"none": ns("kisen")},
              "遊覧船に乗らない日は、12:01のバス（洞爺駅12:23着）→12:38の北斗9号で札幌14:41着、と早く帰れます（お昼は札幌で）。",
              "Not taking the cruise? The 12:01 bus (Toya Station 12:23) and the 12:38 Hokuto 9 get you to Sapporo at 14:41 (lunch in Sapporo)."),
        ]
        note = "「洞爺湖温泉に1泊」。1日目 札幌8:43→洞爺10:38→バス11:00→洞爺湖温泉11:18→お昼→バス12:50→ロープウェイ13:15→昭和新山→バス15:05→足湯と日の入り→宿→光のトンネルか花火。2日目 （夏は西山8:45）→火山科学館10:00→遊覧船11:00→お昼→バス14:55→洞爺15:30→札幌17:30。"
    data = {
        "id": ID, "course": C["course"],
        "_note": "洞爺湖（toya/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真は札幌駅の1枚が Toshi の写真、ほかは Wikimedia Commons（一覧は scripts/toya_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_toya_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 1 if C is STOP else 2, "last": len(C["order"])},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。駅（札幌駅・洞爺駅・帰り）は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
