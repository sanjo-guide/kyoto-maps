#!/usr/bin/env python3
"""金沢 ひがし茶屋街と兼六園（金沢駅のまわりのホテルから）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_kanazawa_city_data.py   （そのあと python3 scripts/sync_kanazawa_city.py）
- data/routes/kanazawa-city.json        … east ＝9時半ごろ出発。近江町市場→主計町→ひがし茶屋街→兼六園→金沢城公園→尾山神社→魚がし食堂（Rinto店）
- data/routes/kanazawa-city-early.json  … early＝朝6時台のバスで兼六園の早朝開園へ→金沢城公園→近江町市場で朝ごはん→ひがし茶屋街→（休む）→県立図書館→酒楽
  「選んで回る」はなし（どのコースも全部回る）
- 2026-11-29 オーナーの希望（金沢市内は1日では回りきれないので、京都のように別々のマップに）で、最初の3コースのうち west（長町と美術館）を
  別のマップ kanazawa-west に分けた。その WEST の時間割もこのファイルにあり、scripts/build_kanazawa_west_data.py がこのファイルを読み込んで書き出す
  （スポットの文章・出典はこのファイルの S と SOURCES を2つのマップで共通に使う）
- 起点は金沢駅のまわりのホテル。地域の1日ルートの決まり（2026-11-29 regions_brief）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → コースごとの時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- 写真：images/kanazawa-city/<スポットのid>-<番号>.jpg。金沢のページ（kanazawa/img/）のオーナーの写真を写したもの（2024-09〜2026-03）と、
  金沢駅（鼓門）・尾山神社は写真アプリから新しく選んだもの（2024-09-11・2025-11-09/10・2026-03-02）。kanazawa-city に Commons の写真はなし
- オーナーが行った場所の文章は金沢のページ（kanazawa/js/data.js）の文を元にしている。2026-11-30 のオーナーの決まり「僕の体験の話は書かないでください」で、1人称の体験の文と撮った日の行を外し、中立の「おすすめです」の言い方にした。酒楽の紹介文はオーナーの文そのまま（消さない・変えない）
- 寺町寺院群（kanazawa-west だけ）は 2026-11-30 に追加。写真の一部は Wikimedia Commons（scripts/kanazawa_west_web_photos.json）
- バスの時刻は乗換案内（2026年12月3日（木）・5日（土）・6日（日））と北陸鉄道の公式サイト。北鉄は2026-12-06に一部のダイヤ改正あり（観光の路線は影響なし）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/kanazawa-city"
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
    eki=own("eki", 4), omicho=own("omicho", 7), kazue=own("kazue", 10), higashi=own("higashi", 8),
    kenrokuen=own("kenrokuen", 10), castle=own("castle", 8), oyama=own("oyama", 6), nagamachi=own("nagamachi", 9),
    museum21=own("museum21", 7), suzuki=own("suzuki", 8), myoryuji=own("myoryuji", 8), nishi=own("nishi", 9),
    library=own("library", 9), syuraku=own("syuraku", 7), uogashi=own("uogashi", 9),
)
# 寺町寺院群（kanazawa-west だけ）：オーナーの写真（願念寺）と Wikimedia Commons（一覧は scripts/kanazawa_west_web_photos.json）
_WP = f"{R}/scripts/kanazawa_west_web_photos.json"
_WEB = json.load(open(_WP, encoding="utf-8")) if os.path.exists(_WP) else {}
_TW = [{"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
        "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}
       for x in _WEB.get("teramachi", [])]
# 並び：W坂・松月寺・寺の通り（長久寺）［Commons］→ 願念寺［オーナー］→ 願念寺の裏の路地［Commons］
PHOTOS["teramachi"] = (_TW[:3] + own("teramachi", 2) + _TW[3:]) if len(_TW) == 4 else own("teramachi", 2)

D1, D2, D3 = "2026-12-03", "2026-12-05", "2026-12-06"     # 乗換案内で確かめた日：木曜・土曜・日曜
SN = "https://shiro-niwa.pref.ishikawa.lg.jp"
VK = "https://visitkanazawa.jp/en/attractions/detail_"
HT = "https://www.hokutetsu.co.jp"
K21 = "https://www.kanazawa21.jp/data_list.php?g="
MY = "http://www.myouryuji.or.jp"
OM = "https://ohmicho-ichiba.com/gourmet/"
U = dict(
    kenroku=f"{SN}/kenrokuen-garden/info.html", castle_open=f"{SN}/kanazawa-castle/info/open.php",
    castle_fee=f"{SN}/kanazawa-castle/info/fee.php", castle_night=f"{SN}/kanazawa-castle/about/night.php",
    vk_castle=f"{VK}10060.html", vk_kenroku=f"{VK}10106.html", vk_omicho=f"{VK}10030.html", vk_oyama=f"{VK}50021.html",
    vk_nomura=f"{VK}50073.html", vk_library=f"{VK}52183.html", vk_myoryuji=f"{VK}50022.html", vk_shima=f"{VK}10094.html",
    vk_suzuki=f"{VK}10156.html", vk_nishi=f"{VK}10199.html", vk_kazue=f"{VK}52358.html", vk_higashi=f"{VK}10212.html",
    vk_nagamachi=f"{VK}10195.html", vk_k21=f"{VK}10066.html",
    k21_info=f"{K21}7&d=1", k21_pool=f"{K21}120&d=1", k21_close=f"{K21}61&d=503", k21_ny=f"{K21}61&d=517", k21_top="https://www.kanazawa21.jp/",
    daisetz="https://www.kanazawa-museum.jp/daisetz/access.html", daisetz_news="https://www.kanazawa-museum.jp/daisetz/news.html",
    library="https://www.library.pref.ishikawa.lg.jp/",
    my_res=f"{MY}/reservation/", my_fee=f"{MY}/67.html", my_ny=f"{MY}/44.html", my_faq=f"{MY}/faq/", my_kids=f"{MY}/28.html", my_en=f"{MY}/en.html",
    nomura="https://www.nomurake.com/", nomura_fee="https://www.nomurake.com/letter/2026/10/07/718/",
    shima="http://www.ochaya-shima.com/", shima_info="http://www.ochaya-shima.com/info/info.html",
    omicho="https://ohmicho-ichiba.com/", om_tonariya=f"{OM}shop74002/", om_petra=f"{OM}shop75801/", om_ikiiki=f"{OM}shop70401/",
    oyama="https://www.oyama-jinja.or.jp/",
    uogashi="http://tentoten.co.jp/home.html", hb_rinto="https://www.100bangai.co.jp/shop/detail.php?id=416",
    loop=f"{HT}/tourism-bus/castle-town/", oneday=f"{HT}/ticket/kanazawa-oneday/", ic=f"{HT}/tourism-bus/kyotsu/",
    touch=f"{HT}/touch/", lightup=f"{HT}/tourism-bus/lightup/", daiya=f"{HT}/news/news-13884/", guide=f"{HT}/route-bus/guide/",
    nao_dec="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s1812.html", nao_jun="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s1806.html",
    kanazawa="../kanazawa/", kaga="../kaga-onsen/",
    shizune="https://kanazawa-kankoukyoukai.or.jp/course/temples/shizune/index.html", temples="https://kanazawa-kankoukyoukai.or.jp/course/temples/",
    sz_shogetsu="https://www.kanazawa-kankoukyoukai.or.jp/feature/temples/shizune/pc/detail.php?sz_no=61",
    sz_gannen="https://www.kanazawa-kankoukyoukai.or.jp/feature/temples/shizune/pc/detail.php?sz_no=7",
    vk_teramachi=f"{VK}10182.html", vk_wzaka=f"{VK}52354.html",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("兼六園（石川県の公式サイト）", U["kenroku"], "3/1〜10/15 7:00〜18:00、10/16〜2月末 8:00〜17:00（入園は30分前まで）、年中無休。大人320円・6〜17歳100円。早朝開園（無料、蓮池門口・随身坂口から、有料開園の15分前までに退園）：3月 5:00〜6:45、4〜8月 4:00〜6:45、9/1〜10/15 5:00〜6:45、10/16〜31 5:00〜7:45、11月〜2月末 6:00〜7:45（入園は6:30・7:30まで）"),
    ("金沢城公園 開園時間（石川県の公式サイト）", U["castle_open"], "3/1〜10/15 7:00〜18:00、10/16〜2月末 8:00〜17:00、年中無休。早朝開園：3月5:00、4〜8月4:00、9〜10月5:00、11月〜2月末6:00から"),
    ("金沢城公園 夜間開園・ライトアップ（石川県の公式サイト）", U["castle_night"], "夜間開園は毎週土曜と観桜期などの行楽期、日没〜21:00、無料。石垣と建物のライトアップは毎日、日没〜22:00。玉泉院丸庭園の点灯は冬17:00〜17:30ごろから"),
    ("金沢城公園（VISIT KANAZAWA）", U["vk_castle"], "菱櫓・五十間長屋・橋爪門続櫓 9:00〜16:30（入館16:00まで）。兼六園下・金沢城のバス停から歩いて5分"),
    ("金沢21世紀美術館 来館について", U["k21_info"], "展覧会ゾーン10:00〜18:00（金・土は20:00まで）、交流ゾーン9:00〜22:00。展覧会ゾーンは月曜休み（祝日なら直後の平日）。「今日から明日へ」（2026/10/31〜2027/4/18）一般1,200円。完全閉館 2026/12/29〜2027/1/1。2027/5/6〜2028/3 大規模修繕で休館予定"),
    ("金沢21世紀美術館 スイミング・プール地下部", U["k21_pool"], "地下部は特別展かコレクション展のチケットが必要。当日9:00からWEBか本多通り総合案内の発券機で時間の予約（順番待ち）。電話予約なし。地下は5分以内。月曜は見られない"),
    ("金沢21世紀美術館 休館のお知らせ（2026/6/8）", U["k21_close"], "大規模修繕工事のため令和9年5月6日から令和10年3月まで休館予定"),
    ("金沢21世紀美術館 年末年始（2026/11/20）", U["k21_ny"], "2026/12/29〜2027/1/1 完全閉館、1/2・3 臨時開館（時間短縮）"),
    ("鈴木大拙館 交通案内", U["daisetz"], "9:30〜17:00（入館16:30まで）、月曜休み（休日なら直後の平日）、年末年始。一般310円、高校生以下無料。周遊バス左回り「本多町」から歩いて4分"),
    ("鈴木大拙館 お知らせ", U["daisetz_news"], "年末年始（12/28〜1/4）休館。展示室内は撮影不可、動画撮影不可"),
    ("石川県立図書館", U["library"], "火〜金 9:00〜19:00（文化交流エリア21:00）、土日祝 9:00〜18:00。月曜休み（祝日なら翌平日）。2026/12/21〜2027/1/25 休館。HUM&Go#は閲覧エリアと同じ時間"),
    ("石川県立図書館（VISIT KANAZAWA）", U["vk_library"], "北鉄バス「石川県立図書館」か「崎浦・県立図書館口」から歩いてすぐ"),
    ("妙立寺 予約方法", U["my_res"], "拝観9:00〜16:00、電話予約のみ（1か月前の同日から、受付8:30〜17:00、076-241-0888）。当日も空きがあれば可。約40分の案内。予約時間を過ぎると取り消し。休み 1/1・2・法要日。現金のみ"),
    ("妙立寺 拝観料改定（2026/10/1）", U["my_fee"], "2026/12/1から大人1,300円・小学生1,000円（それまでは大人1,200円・小学生800円）"),
    ("妙立寺 年末年始（2026/11/27）", U["my_ny"], "12/31まで通常。2027/1/1・2は境内からの参拝のみ。1/3 9:00から通常。2027/1/25〜31 堂内修理で休み"),
    ("妙立寺 よくある質問・お知らせ", U["my_faq"], "案内は日本語のみ、堂内での通訳不可、撮影不可。未就学児は入れない（小学生は年齢のわかる証明書）。最寄りのバス停は広小路"),
    ("妙立寺 英語のページ", U["my_en"], "英語が話せれば電話で英語で予約できる（案内は日本語のみ）。平日は1時間ごと、土日祝は30分ごと（2018年8月からの案内）"),
    ("武家屋敷跡 野村家（VISIT KANAZAWA）", U["vk_nomura"], "8:30〜17:30（10〜3月は16:30まで）、休み 12/26〜27・1/1〜2。香林坊のバス停から歩いて5分"),
    ("野村家 入館料改定（2026/10/7）", U["nomura_fee"], "2027/4/1から大人750円（それまで大人550円）"),
    ("志摩 入館料・開館時間（公式）", U["shima_info"], "一般600円。抹茶 生菓子付き1,000円・干菓子付き800円（入館料別）。9:30〜17:30、冬期（12〜2月）9:30〜17:00、無休。手荷物はコインロッカーへ。裸足では入れない"),
    ("近江町市場（VISIT KANAZAWA）", U["vk_omicho"], "9:00〜16:00（店ごとに違う）、年末年始休み。武蔵ヶ辻・近江町市場のバス停から1分"),
    ("近江町市場 能加万菜 と成屋", U["om_tonariya"], "7:00〜15:00（Last call 14:30）、年中無休"),
    ("近江町市場 PETRA BAKE&COFFEE", U["om_petra"], "8:00〜16:00、無休"),
    ("近江町市場 いきいき亭", U["om_ikiiki"], "7:00〜15:00、火曜休み（月曜が祝日なら水曜）"),
    ("尾山神社（VISIT KANAZAWA）", U["vk_oyama"], "神門は日没後から22:00まで点灯。年中無休。南町・尾山神社のバス停から3分"),
    ("魚がし食堂（運営の天とてんの店舗情報）", U["uogashi"], "Rinto店 平日11:00〜15:00（LO14:30）・16:30〜21:00（LO20:30）、土日祝10:45〜21:00（LO20:30）、各種カード・PayPay。中央市場店 昼 平日11:00〜14:30（LO14:00）・土日祝11:00〜15:00（LO14:30）、夜17:00〜21:00（LO20:30）、現金・PayPay、西念4-14-8"),
    ("城下まち金沢周遊バス（北陸鉄道）", U["loop"], "2026/4/1改正。右回り 金沢駅東口7番 8:30〜18:00 15分ごと（武蔵ヶ辻+5分、橋場町+12分、兼六園下+18分、広坂+21分、香林坊+24分、南町・尾山神社+26分）。左回り 8:38〜17:58 20分ごと（香林坊+10分、広小路+15分、本多町+19分、広坂+23分、兼六園下+27分）。1乗車220円、1日フリー乗車券800円（車内では売っていない）"),
    ("全国共通交通系ICカード（北陸鉄道）", U["ic"], "Suicaなど全国共通交通系ICカードが使えるのは城下まち金沢周遊バスと金沢ライトアップバス（路線バス型の車両のときは使えない）"),
    ("タッチ決済（北陸鉄道）", U["touch"], "路線バス（金沢地区、小松・加賀地区）・周遊バスなどでクレジットカード等のタッチ決済が使える"),
    ("金沢市内1日フリー乗車券（北陸鉄道）", U["oneday"], "おとな800円。周遊バスと指定エリアの路線バス。販売は金沢駅東口の北鉄グループ案内所 7:00〜19:00、西口チケットセンター 7:00〜19:30 など。車内では販売なし"),
    ("金沢ライトアップバス（北陸鉄道）", U["lightup"], "毎週土曜 金沢駅東口7番 19:00〜21:40 20分ごと、1乗車300円。2027年1月は全便運休"),
    ("北鉄バス ダイヤ改正（2026/12/6）", U["daiya"], "通学の路線の便の変更（観光で使う周遊バス・橋場町・兼六園下方面の記載なし）"),
    ("金沢駅→兼六園下 早朝 平日", q("金沢", "兼六園下・金沢城", D1, "05:30"), "金沢駅東口6番 6:38（錦町B線 東部車庫行）→兼六園下・金沢城 6:47、220円。次は6:43→6:52"),
    ("金沢駅→兼六園下 早朝 土曜・日曜", q("金沢", "兼六園下・金沢城", D2, "05:30"), "6:48→6:57、次は7:13→7:24（12/6日曜も同じ）"),
    ("金沢駅→橋場町 9時台", q("金沢", "橋場町/北陸鉄道バス", D1, "09:20"), "周遊バス右回り9:30→橋場町9:42、9:45→9:57。湯涌線9:53→10:01。220円"),
    ("金沢駅→香林坊 9時台", q("金沢", "香林坊/北陸鉄道バス", D1, "09:20"), "9:26（東口10番）→9:36 など。220円"),
    ("橋場町→石川県立図書館", q("橋場町/北陸鉄道バス", "県立図書館/北陸鉄道バス", D1, "13:30"), "錦町B線 県立図書館行 13:41→14:03、14:11→14:33、14:46→15:08（兼六園下・金沢城の3分後）。270円"),
    ("石川県立図書館→金沢駅 夕方 平日", q("県立図書館/北陸鉄道バス", "金沢", D1, "17:30"), "17:45→18:25、18:42→19:20。この時間より後の図書館発はなし"),
    ("石引町→金沢駅 夜", q("石引町/北陸鉄道バス", "金沢", D1, "20:00"), "平日20:00→20:27、20:10→20:39。土曜は20:00・20:31・20:40発"),
    ("金沢駅→中央卸売市場", q("金沢", "金沢市中央卸売市場", D1, "17:20"), "西口から歩いて20分。または西口6番 17:31→西念西（3分、250円）から歩いて5分"),
    ("日の出・日の入り（金沢）12月", U["nao_dec"], "12/1 日の出6:46・日の入り16:38"),
    ("日の出・日の入り（金沢）6月", U["nao_jun"], "6/1 日の出4:37・日の入り19:06"),
    ("金沢三寺院群めぐりコース（金沢市公式観光サイト 金沢旅物語）", U["temples"], "寺町寺院群は三寺院群で最大、約70の寺社。妙立寺、国指定天然記念物の大桜の松月寺、六斗の広見、室生犀星ゆかりの雨宝院。毎週土曜の夕方に梵鐘、「残したい日本の音風景100選」"),
    ("松月寺（金沢旅物語）", U["sz_shogetsu"], "大桜（御殿桜）。三代利常から拝領と伝わる。周囲約6m・高さ14m、国の天然記念物。境内・建物内は無料"),
    ("願念寺（金沢旅物語）", U["sz_gannen"], "門前に芭蕉の「塚もうごけ我が泣く声は秋の風」の句碑。弟子・小杉一笑の死を知って詠んだ句。境内のみ（無料）、日により拝観不可"),
    ("Teramachi Temple Area（VISIT KANAZAWA）", U["vk_teramachi"], "約70の寺。大きな寺は大通り沿い、裏通りに小さな寺"),
    ("Ishikiri Slope / “W” Slope（VISIT KANAZAWA）", U["vk_wzaka"], "W字形の階段状の坂。室生犀星が好んだ散歩道。坂の上に石工の町があったので石伐坂"),
]]

BUS_LINK = link("timetable", "城下まち金沢周遊バス（時刻・運賃）", "Kanazawa Loop Bus (times and fares)", U["loop"])
TOUCH_LINK = link("info", "北鉄バスのタッチ決済", "Contactless card payment on Hokutetsu buses", U["touch"])

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_LIGHTUP_JAN = notice(
    "1月はライトアップバスが走りません", "No light-up bus in January",
    "土曜の夜の金沢ライトアップバスは、2027年1月は全便運休です（北陸鉄道）。",
    "The Saturday-evening Kanazawa Light-up Bus does not run at all in January 2027 (Hokutetsu).",
    U["lightup"], start="2026-12-20", to="2027-01-31")
N_K21_NY = notice(
    "12月29日〜1月1日は美術館に入れません", "Museum fully closed 29 Dec–1 Jan",
    "金沢21世紀美術館は2026年12月29日〜2027年1月1日は完全閉館、1月2・3日は時間を短くして開きます。鈴木大拙館は12月28日〜1月4日が休みです。",
    "The 21st Century Museum is completely closed from 29 December 2026 to 1 January 2027 and opens with shorter hours on 2–3 January. The D.T. Suzuki Museum is closed 28 December–4 January.",
    U["k21_ny"], start="2026-12-10", to="2027-01-04")
N_K21_LONG = notice(
    "2027年5月6日から美術館は長い休館", "Museum closed from 6 May 2027",
    "金沢21世紀美術館は大規模な修繕のため、2027年5月6日から2028年3月まで休館の予定です（2026年6月の発表）。",
    "The 21st Century Museum plans to close for major renovation from 6 May 2027 until March 2028 (announced June 2026).",
    U["k21_close"], start="2027-03-01", to="2028-03-31")
N_LIB_CLOSED = notice(
    "図書館は2026年12月21日〜2027年1月25日 休館", "Library closed 21 Dec 2026–25 Jan 2027",
    "石川県立図書館はこの期間、全館休館です（公式サイト）。この間は、午後は鈴木大拙館（月曜休み）や長町の野村家に回すのがおすすめです。",
    "The Ishikawa Prefectural Library is closed during this period (official site). Spend the afternoon at the D.T. Suzuki Museum (closed Mondays) or the Nomura samurai house in Nagamachi instead.",
    U["library"], start="2026-11-29", to="2027-01-25")
N_MY_NY = notice(
    "妙立寺の年末年始と1月の休み", "Myoryuji over New Year and in January",
    "2027年1月1・2日は境内からの参拝だけで、中の案内と予約の電話はお休み。1月3日9:00から通常どおり。1月25〜31日は堂内の修理で休みです（公式サイト）。",
    "On 1–2 January 2027 you can only pray from the grounds; tours and phone bookings are off. Normal from 9:00 on 3 January. Closed 25–31 January for repairs inside (official site).",
    U["my_ny"], start="2026-12-15", to="2027-01-31")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    eki=dict(
        name=T("金沢駅（鼓門）", "Kanazawa Station (Tsuzumi-mon gate)"), kind=T("駅・バス乗り場", "Station and bus terminal"),
        blurb=T("能楽の鼓（つづみ）をかたどった木の門と、ガラスのもてなしドーム。夜はライトアップされます。",
                "A wooden gate shaped like the drums of Noh theatre, under a glass dome. Lit up at night."),
        lat=36.57779, lng=136.6491,
        body=T("・観光のバスは東口（鼓門の側）から出ます。城下まち金沢周遊バスは東口7番のりば。右回りは8:30〜18:00に15分ごと、左回りは8:38〜17:58に20分ごと。1回220円（北陸鉄道）。\n"
               "・払い方に注意：Suica・ICOCAなどの交通系ICカードが使えるのは周遊バスとライトアップバスだけ。ふつうの路線バスは現金か、クレジットカードのタッチ決済です（北陸鉄道）。\n"
               "・金沢市内1日フリー乗車券（800円）は周遊バスと中心部の路線バスに乗り放題。バスの中では売っていないので、東口の北鉄グループ案内所（7:00〜19:00）などで先に買います。\n"
               "・写真は鼓門の昼と夜（ライトアップの色は日によって変わります）。",
               "• Sightseeing buses leave from the East Exit (the Tsuzumi-mon side). The Kanazawa Loop Bus uses stop 7: the right loop every 15 minutes from 8:30 to 18:00, the left loop every 20 minutes from 8:38 to 17:58. ¥220 a ride (Hokutetsu).\n"
               "• Payment: Suica, ICOCA and other transport IC cards work only on the Loop Bus and the Light-up Bus. Ordinary route buses take cash or a contactless credit card (Hokutetsu).\n"
               "• The Kanazawa one-day bus pass (¥800) covers the Loop Bus and route buses in the centre. It is not sold on board: buy it first, e.g. at the Hokutetsu desk at the East Exit (7:00–19:00).\n"
               "• Photos: the gate by day and by night (the lighting colour changes)."),
        gmaps=[gm("鼓門（金沢駅東口）", "Tsuzumi-mon (East Exit)", 36.57779, 136.6491, "鼓門 金沢駅")],
        links=[BUS_LINK, link("info", "金沢市内1日フリー乗車券", "Kanazawa one-day bus pass (Japanese)", U["oneday"]),
               link("info", "交通系ICカードが使えるバス", "Buses that take IC cards (Japanese)", U["ic"])],
        rows=[row("bus", "周遊バス 1回220円。1日フリー乗車券800円", "Loop Bus ¥220 a ride; one-day pass ¥800")],
        tip=T("バスの時刻・運賃・払い方は北陸鉄道の公式サイトで確かめました。", "Bus times, fares and payment from Hokutetsu’s website.")),

    omicho=dict(
        name=T("近江町市場（おうみちょういちば）", "Omicho Market"), kind=T("市場（9時ごろから）", "Market (from about 9:00)"),
        blurb=T("金沢の台所。細い通路に魚、カニ、野菜の店と、海鮮丼の食堂が並びます。",
                "Kanazawa’s kitchen: narrow lanes of fish, crab and vegetable stalls, and small restaurants serving seafood bowls."),
        lat=36.57187, lng=136.65578,
        body=T("金沢といえば海鮮。それをいちばんわかりやすく楽しめるのがここです。特に朝がおすすめ。京都の錦市場と比べると、全体的に値段が少し手頃です。\n\n"
               "・店はだいたい9:00〜16:00（店ごとに違う）。年末年始は休み（VISIT KANAZAWA）。\n"
               "・朝早くから開いている店：能加万菜 と成屋（7:00〜15:00、年中無休）、いきいき亭（7:00〜15:00、火曜休み）、PETRA BAKE&COFFEE（8:00〜16:00、無休）。どれも近江町市場の公式サイトの店舗情報です。\n"
               "・金沢駅から歩いて15分、バスなら「武蔵ヶ辻・近江町市場」で降りてすぐ。",
               "When people think of Kanazawa, they think of seafood, and this is the most straightforward place to enjoy it, especially in the morning. Prices are a little more reasonable overall than at Nishiki Market in Kyoto.\n\n"
               "• Stalls are open roughly 9:00–16:00 (each sets its own hours); closed over New Year (VISIT KANAZAWA).\n"
               "• Open early: Noka Banzai Tonariya (7:00–15:00, open every day), Ikiiki-tei (7:00–15:00, closed Tuesdays) and PETRA BAKE&COFFEE (8:00–16:00, no closing day), per the market’s official shop pages.\n"
               "• 15 minutes’ walk from Kanazawa Station, or get off the bus at Musashigatsuji / Omicho Market."),
        gmaps=[gm("近江町市場", "Omicho Market", 36.57187, 136.65578, "近江町市場 金沢")],
        links=[link("official", "近江町市場（店の一覧と時間）", "Omicho Market (shops and hours, Japanese)", U["omicho"]),
               link("info", "近江町市場（VISIT KANAZAWA）", "Omicho Market (VISIT KANAZAWA)", U["vk_omicho"])],
        rows=[row("hours", "だいたい9:00〜16:00（店ごとに違う）", "About 9:00–16:00 (varies by shop)"),
              row("closed", "年末年始", "New Year holidays")],
        tip=T("市場の時間はVISIT KANAZAWA、朝の店の時間は近江町市場の公式サイトの店舗情報で確かめました。",
              "Market hours from VISIT KANAZAWA; early-opening shops from the market’s official shop pages.")),

    kazue=dict(
        name=T("主計町茶屋街（かずえまちちゃやがい）", "Kazuemachi Chaya District"), kind=T("茶屋街（川沿い）", "Teahouse district by the river"),
        blurb=T("浅野川沿いに茶屋の格子が並ぶ、小さな茶屋街。夕方、明かりが川に映るころがきれいです。",
                "A small teahouse district along the Asano River. Loveliest at dusk, when the lights reflect on the water."),
        lat=36.57228, lng=136.66374,
        body=T("ひがし茶屋街より小さく、より静かでこぢんまりとした雰囲気です。川沿いの景色が美しく、細い路地はまるで迷路のようで、ぶらぶら歩くだけで楽しいです。ひがし茶屋街のすぐ近くなのに人がずっと少なく、落ち着いた空気をゆっくり味わえます。\n\n"
               "・自由に歩けます（無料）。茶屋は今も営業しているので、店の前で騒がないように。\n"
               "・中の橋を渡ると、ひがし茶屋街まで歩いて5分ほど。",
               "This area is smaller than Higashi Chaya District and has a quieter, more intimate feel. The riverside scenery is beautiful, and the narrow side streets feel almost like a maze, which makes it fun just to wander around. Even though it’s very close to Higashi Chaya District, it feels much less crowded.\n\n"
               "• Free to walk around. The teahouses still operate, so keep your voice down outside them.\n"
               "• Cross the Naka-no-hashi bridge and Higashi Chaya is about 5 minutes away."),
        gmaps=[gm("主計町茶屋街", "Kazuemachi Chaya District", 36.57228, 136.66374, "主計町茶屋街")],
        links=[link("info", "主計町茶屋街（VISIT KANAZAWA）", "Kazuemachi (VISIT KANAZAWA)", U["vk_kazue"])],
        rows=[row("fee", "無料（自由に歩ける）", "Free to walk around")],
        tip=T("場所と行き方はVISIT KANAZAWAで確かめました。", "Location and access from VISIT KANAZAWA.")),

    higashi=dict(
        name=T("ひがし茶屋街と志摩（しま）", "Higashi Chaya District and Shima teahouse"), kind=T("茶屋街・お茶屋の建物", "Teahouse district and a historic teahouse"),
        caution=T("志摩は手荷物をロッカーへ。靴下を", "Shima: bags go in lockers; wear socks"),
        blurb=T("格子の茶屋が続く石畳の通り。江戸時代のお茶屋「志摩」の中を見て、茶室で抹茶を。",
                "A stone-paved street of latticed teahouses. Step inside the Edo-period teahouse Shima and have matcha in its tea room."),
        lat=36.57247, lng=136.66716,
        body=T("定番ですが、やっぱり行く価値があります。金沢らしい茶屋街の景色を、いちばん気軽に味わえる場所です。メインの通りはもちろん素敵ですが、そのすぐ裏の細い路地もおすすめ。ぐっと静かで、とても趣があります。\n\n"
               "志摩は、実際にお茶屋の建物の中に入って、静かで洗練された空気を感じられます。特におすすめなのが併設の茶室。手頃な値段で抹茶と和菓子がいただけて、雰囲気も最高です。\n\n"
               "・志摩：一般600円。抹茶は生菓子付き1,000円・干菓子付き800円（入館料とは別）。9:30〜17:30（12〜2月は17:00まで）、無休。文化財を守るため、手荷物はロッカーへ。裸足では入れないので靴下を（公式サイト）。\n"
               "・歩き疲れたら、路地裏の「茶房&BAR ゴーシュ」でひと休み。空いていることが多い店です（営業時間は公式に確かめられず要確認）。",
               "It’s a classic choice, but it really is worth visiting. It’s the easiest place to experience the traditional teahouse-district scenery that Kanazawa is known for. The main street is lovely, and the narrow backstreets just behind it are recommended too: much quieter, with a very charming atmosphere.\n\n"
               "At Shima you can actually go inside a former teahouse and feel its quiet, refined atmosphere. The tea room is especially recommended: matcha and Japanese sweets at a reasonable price, in a wonderful setting.\n\n"
               "• Shima: ¥600. Matcha with a fresh sweet ¥1,000, with a dry sweet ¥800 (on top of admission). 9:30–17:30 (17:00 Dec–Feb), open every day. Bags go in lockers to protect the building, and bare feet are not allowed, so wear socks (official site).\n"
               "• Tired from walking? Sabo & Bar Gosh, tucked away on a backstreet, is often quiet (hours could not be confirmed officially)."),
        gmaps=[gm("志摩", "Shima teahouse", 36.57255, 136.66695, "志摩 ひがし茶屋街 金沢"),
               gm("茶房&BAR ゴーシュ", "Sabo & Bar Gosh", 36.57275, 136.66745, "茶房&BAR ゴーシュ 金沢 東山")],
        links=[link("official", "志摩（公式）", "Shima (official)", U["shima"], "http://www.ochaya-shima.com/english/index.html"),
               link("info", "ひがし茶屋街（VISIT KANAZAWA）", "Higashi Chaya (VISIT KANAZAWA)", U["vk_higashi"])],
        rows=[row("hours", "志摩 9:30〜17:30（12〜2月は17:00まで）、無休", "Shima 9:30–17:30 (17:00 Dec–Feb), open daily"),
              row("fee", "志摩 600円。抹茶 800円・1,000円（別料金）", "Shima ¥600; matcha ¥800 or ¥1,000 extra")],
        tip=T("志摩の料金・時間は志摩の公式サイトで確かめました。ゴーシュの時間は公式に載っていなかったので書いていません。",
              "Shima’s fees and hours from its official site. Gosh’s hours are not published officially, so they are not given.")),

    kenrokuen=dict(
        name=T("兼六園（けんろくえん）", "Kenrokuen Garden"), kind=T("庭園（有料）", "Garden (admission)"),
        blurb=T("霞ヶ池（かすみがいけ）のほとりに2本足の徽軫灯籠（ことじとうろう）。冬は松に雪吊りの縄が張られます。",
                "The two-legged Kotoji lantern beside Kasumigaike Pond. In winter the pines are roped with yukizuri against the snow."),
        lat=36.56243, lng=136.66235,
        body=T("・開園：3月1日〜10月15日は7:00〜18:00、10月16日〜2月末は8:00〜17:00（入園は閉園の30分前まで）。年中無休。大人320円、6〜17歳100円。現金のほか、クレジットカードと電子マネーも使えます（石川県の公式サイト）。\n"
               "・早朝開園（無料）：有料の開園の前に、蓮池門口（れんちもんぐち）と随身坂口（ずいじんざかぐち）から入れます。11月〜2月末は6:00〜7:45（入園7:30まで）、10月16〜31日は5:00〜7:45、3月と9月1日〜10月15日は5:00〜6:45、4〜8月は4:00〜6:45（入園はどれも30分前まで）。有料の開園の15分前までに出ます。\n"
               "・雪吊り（ゆきづり）は冬の景色。桜や紅葉の時期などは夜のライトアップもあります（日程は公式のお知らせで）。\n"
               "・写真は秋の紅葉と、春の梅。",
               "• Hours: 7:00–18:00 from 1 March to 15 October, 8:00–17:00 from 16 October to the end of February (last entry 30 minutes before closing). Open every day. ¥320, ages 6–17 ¥100. Cash, credit cards and e-money (Ishikawa Prefecture).\n"
               "• Free early-morning opening: before paid hours you can enter through the Renchimon and Zuijinzaka gates. November to February 6:00–7:45 (last entry 7:30); 16–31 October 5:00–7:45; March and 1 September–15 October 5:00–6:45; April–August 4:00–6:45 (last entry 30 minutes before the end). You must leave 15 minutes before paid hours begin.\n"
               "• Yukizuri ropes are the winter view. There are evening light-ups in the cherry-blossom and autumn-leaf seasons, among others (dates on the official site).\n"
               "• Photos: autumn leaves and plum blossom."),
        gmaps=[gm("兼六園", "Kenrokuen Garden", 36.56243, 136.66235, "兼六園"),
               gm("兼六園 蓮池門口", "Kenrokuen Renchimon gate", 36.5636, 136.6630, "兼六園 蓮池門口")],
        links=[link("official", "兼六園 ご利用案内（石川県）", "Kenrokuen visitor info (Ishikawa Prefecture, Japanese)", U["kenroku"]),
               link("info", "兼六園（VISIT KANAZAWA）", "Kenrokuen (VISIT KANAZAWA)", U["vk_kenroku"])],
        rows=[row("hours", "3/1〜10/15 7:00〜18:00、10/16〜2月末 8:00〜17:00", "1 Mar–15 Oct 7:00–18:00; 16 Oct–end Feb 8:00–17:00"),
              row("fee", "大人320円（早朝開園は無料）", "¥320 (free during the early-morning opening)")],
        tip=T("時間・料金・早朝開園は石川県の公式サイト（兼六園）で確かめました。", "Hours, fees and the early opening from Ishikawa Prefecture’s Kenrokuen page.")),

    castle=dict(
        name=T("金沢城公園（かなざわじょうこうえん）", "Kanazawa Castle Park"), kind=T("城跡の公園（無料）", "Castle park (free)"),
        blurb=T("白い壁となまり色の瓦の石川門をくぐると、広い芝生の向こうに五十間長屋（ごじっけんながや）と菱櫓（ひしやぐら）。",
                "Through the white-walled Ishikawa-mon gate, the long Gojikken Nagaya storehouse and the Hishi Yagura turret stand across a wide lawn."),
        lat=36.56576, lng=136.65945,
        body=T("・公園は無料、年中無休。3月1日〜10月15日は7:00〜18:00、10月16日〜2月末は8:00〜17:00。早朝も開いていて、11月〜2月末は6:00から（石川県の公式サイト）。\n"
               "・菱櫓・五十間長屋・橋爪門続櫓の中は大人320円、9:00〜16:30（入館は16:00まで）。\n"
               "・西側の玉泉院丸庭園（ぎょくせんいんまるていえん）から鼠多門（ねずみたもん）を抜けると、尾山神社や長町へそのまま歩けます。\n"
               "・夜：石垣と建物は毎日、日没から22:00までライトアップ。毎週土曜と桜の時期などは、公園が21:00まで開きます（無料）。",
               "• The park is free and open every day: 7:00–18:00 from 1 March to 15 October, 8:00–17:00 from 16 October to the end of February. It also opens early, from 6:00 between November and February (Ishikawa Prefecture).\n"
               "• Inside the Hishi Yagura, Gojikken Nagaya and Hashizume-mon turret: ¥320, 9:00–16:30 (last entry 16:00).\n"
               "• From the Gyokusen-inmaru Garden on the west side, go out through the Nezumita-mon gate and you can walk straight on to Oyama Shrine or Nagamachi.\n"
               "• At night the stone walls and buildings are lit every day from sunset to 22:00. On Saturdays and in seasons such as cherry blossom the park stays open until 21:00 (free)."),
        gmaps=[gm("石川門（兼六園側の入口）", "Ishikawa-mon gate (Kenrokuen side)", 36.56539, 136.66145, "石川門 金沢城"),
               gm("玉泉院丸庭園", "Gyokusen-inmaru Garden", 36.56531, 136.65733, "玉泉院丸庭園")],
        links=[link("official", "金沢城公園 開園時間（石川県）", "Kanazawa Castle Park hours (Ishikawa Prefecture, Japanese)", U["castle_open"]),
               link("official", "夜間開園・ライトアップ", "Night opening and light-up (Japanese)", U["castle_night"]),
               link("info", "金沢城公園（VISIT KANAZAWA）", "Kanazawa Castle Park (VISIT KANAZAWA)", U["vk_castle"])],
        rows=[row("hours", "3/1〜10/15 7:00〜18:00、10/16〜2月末 8:00〜17:00（公園は無料）", "1 Mar–15 Oct 7:00–18:00; 16 Oct–end Feb 8:00–17:00 (park free)"),
              row("fee", "菱櫓・五十間長屋 320円（9:00〜16:30、入館16:00まで）", "Hishi Yagura and Gojikken Nagaya ¥320 (9:00–16:30, last entry 16:00)")],
        tip=T("時間・夜間開園は石川県の公式サイト、建物の中の時間はVISIT KANAZAWAで確かめました。",
              "Hours and night opening from Ishikawa Prefecture; the buildings’ hours from VISIT KANAZAWA.")),

    oyama=dict(
        name=T("尾山神社（おやまじんじゃ）", "Oyama Shrine"), kind=T("神社（無料）", "Shrine (free)"),
        blurb=T("和と洋がまざった三層の神門。てっぺんにはステンドグラス。夜は明かりが入ります。",
                "A three-storey gate mixing Japanese and Western styles, with stained glass at the top. Lit up at night."),
        lat=36.56597, lng=136.65548,
        body=T("・加賀藩の祖・前田利家（まえだとしいえ）をまつる神社。神門は明治の初めに建てられ、日没後から22:00まで明かりが入ります。年中無休（VISIT KANAZAWA）。\n"
               "・神門をくぐって奥へ行くと、池と石橋の神苑（しんえん）。静かでほっとする庭です。\n"
               "・金沢城公園の鼠多門から歩いてすぐ。バスなら「南町・尾山神社」から3分。",
               "• The shrine of Maeda Toshiie, founder of the Kaga domain. The gate dates from the early Meiji era and is lit from sunset until 22:00. Open every day (VISIT KANAZAWA).\n"
               "• Go through the gate to the back for the shrine garden, a pond with stone bridges: quiet and calming.\n"
               "• A short walk from the castle park’s Nezumita-mon gate, or 3 minutes from the Minamicho / Oyama Jinja bus stop."),
        gmaps=[gm("尾山神社", "Oyama Shrine", 36.56597, 136.65548, "尾山神社")],
        links=[link("official", "尾山神社", "Oyama Shrine (official)", U["oyama"]),
               link("info", "尾山神社（VISIT KANAZAWA）", "Oyama Shrine (VISIT KANAZAWA)", U["vk_oyama"])],
        rows=[row("fee", "無料。神門は日没〜22:00に点灯", "Free. Gate lit from sunset to 22:00")],
        tip=T("点灯の時間はVISIT KANAZAWAで確かめました。", "Lighting hours from VISIT KANAZAWA.")),

    nagamachi=dict(
        name=T("長町武家屋敷跡（ながまちぶけやしきあと）と野村家", "Nagamachi samurai district and the Nomura house"), kind=T("武家屋敷の町並み", "Samurai-house streets"),
        blurb=T("土塀と用水の流れる石畳の路地。武家屋敷跡 野村家では、手入れの行き届いた庭を縁側から。",
                "Lanes of earthen walls and running canals. At the Nomura house, view a beautifully kept garden from the veranda."),
        lat=36.5639, lng=136.65028,
        body=T("茶屋街とはまた違う、武家の町としての金沢を感じられるエリアです。通りは静かで品があり、いい意味で少し渋い雰囲気。歩くだけで気持ちがいいです。野村家は、中に入ると庭園も建物もとてもきれいに手入れされています。短い時間でも十分満足できます。\n\n"
               "・野村家：8:30〜17:30（10〜3月は16:30まで）、休み 12月26・27日と1月1・2日（VISIT KANAZAWA）。大人550円、2027年4月1日から750円（野村家の公式サイト）。\n"
               "・九谷焼窯元 鏑木商舗（かぶらきしょうほ）では、金沢の茶碗や器などの工芸品をゆっくり見られます。観光地価格のような高すぎる感じがなく、気軽に見て回れます（時間は公式に確かめられず要確認）。\n"
               "・香林坊のバス停から歩いて5分。冬は土塀にこもがけ（わらの覆い）がされます。",
               "This area gives you a different side of Kanazawa from the teahouse districts: the samurai side. The streets are calm, elegant and a little austere in a very nice way, so it feels great just to walk around. Inside the Nomura house, both the garden and the building are beautifully maintained, and it’s satisfying even on a short visit.\n\n"
               "• Nomura house: 8:30–17:30 (16:30 from October to March); closed 26–27 December and 1–2 January (VISIT KANAZAWA). ¥550, ¥750 from 1 April 2027 (Nomura house website).\n"
               "• At the Kutani-ware kiln shop Kaburaki you can browse Kanazawa tea bowls and tableware; it doesn’t feel overpriced in a touristy way (hours could not be confirmed officially).\n"
               "• 5 minutes’ walk from the Korinbo bus stop. In winter the earthen walls are covered with straw mats."),
        gmaps=[gm("武家屋敷跡 野村家", "Nomura samurai house", 36.56365, 136.65015, "武家屋敷跡 野村家 金沢"),
               gm("九谷焼窯元 鏑木商舗", "Kaburaki (Kutani ware)", 36.56330, 136.65080, "九谷焼窯元 鏑木商舗 金沢")],
        links=[link("official", "武家屋敷跡 野村家", "Nomura samurai house (official)", U["nomura"]),
               link("info", "野村家（VISIT KANAZAWA）", "Nomura house (VISIT KANAZAWA)", U["vk_nomura"])],
        rows=[row("hours", "野村家 8:30〜17:30（10〜3月は16:30まで）", "Nomura house 8:30–17:30 (16:30 Oct–Mar)"),
              row("fee", "野村家 大人550円", "Nomura house ¥550", until="2027-03-31"),
              row("fee", "野村家 大人750円", "Nomura house ¥750", start="2027-04-01"),
              row("closed", "12月26・27日、1月1・2日", "26–27 Dec, 1–2 Jan")],
        tip=T("時間・休みはVISIT KANAZAWA、料金は野村家の公式サイト（2026年10月7日のお知らせ）で確かめました。",
              "Hours from VISIT KANAZAWA; fees from the Nomura house website (notice of 7 Oct 2026).")),

    museum21=dict(
        name=T("金沢21世紀美術館", "21st Century Museum of Contemporary Art"), kind=T("美術館（無料ゾーンあり）", "Art museum (free areas too)"),
        caution=T("月曜休み（展覧会ゾーン）。プールの地下は当日9時から予約", "Exhibitions closed Mondays. Pool underground: book from 9:00 on the day"),
        blurb=T("丸いガラスの建物。ぐるっと歩くだけでも気持ちがいい美術館です。",
                "A round glass building that is a pleasure to walk around, even before you look at the art."),
        lat=36.56084, lng=136.65821,
        body=T("金沢の現代的な文化に触れるなら、ここがいちばんです。建物そのものも楽しく、ぐるっと歩いてみるだけでも気持ちのいい場所です。「スイミング・プール」の中に入るのはとても特別な体験で、すごく人気があります。\n\n"
               "・展覧会ゾーン 10:00〜18:00（金・土は20:00まで）、交流ゾーン（無料）9:00〜22:00。展覧会ゾーンは月曜休み（祝日なら直後の平日）。\n"
               "・「今日から明日へ 作品を継承すること」（2027年4月18日まで）一般1,200円。無料の展示もあります。\n"
               "・プールの地下に入るには、展覧会のチケットに加えて、当日9:00からWEBか館内の発券機で時間の予約（順番待ち）が要ります。電話予約はなし。呼ばれたら20分以内に行き、地下は5分以内（公式サイト）。朝9時にスマホで予約してから回ると、待ち時間をほかの場所で使えます。",
               "This is the best place to experience Kanazawa’s contemporary cultural side. Even the building itself is enjoyable, and it’s a nice place to walk around. Going inside The Swimming Pool is a very special experience, and it’s extremely popular.\n\n"
               "• Exhibition zone 10:00–18:00 (20:00 on Fridays and Saturdays); free community zone 9:00–22:00. Exhibitions are closed on Mondays (the next weekday if Monday is a holiday).\n"
               "• Current paid exhibition (until 18 April 2027): ¥1,200. Some exhibitions are free.\n"
               "• To go under the Pool you need an exhibition ticket plus a timed slot booked from 9:00 on the day, online or at the machine in the museum. No phone bookings. Come within 20 minutes of being called; stay underground 5 minutes at most (official site). Book on your phone at 9:00 and spend the wait elsewhere."),
        gmaps=[gm("金沢21世紀美術館", "21st Century Museum", 36.56084, 136.65821, "金沢21世紀美術館")],
        links=[link("official", "金沢21世紀美術館 来館について", "21st Century Museum visitor info (Japanese)", U["k21_info"], "https://www.kanazawa21.jp/en/"),
               link("official", "スイミング・プール地下部の予約", "Swimming Pool booking (Japanese)", U["k21_pool"])],
        rows=[row("hours", "展覧会 10:00〜18:00（金・土20:00まで）、交流ゾーン 9:00〜22:00", "Exhibitions 10:00–18:00 (Fri–Sat 20:00); free zone 9:00–22:00"),
              row("fee", "「今日から明日へ」一般1,200円", "Current exhibition ¥1,200", until="2027-04-18"),
              row("closed", "月曜（展覧会ゾーン）、2026年12月29日〜2027年1月1日", "Mondays (exhibitions); 29 Dec 2026–1 Jan 2027")],
        tip=T("時間・料金・プールの予約・休館は金沢21世紀美術館の公式サイトで確かめました。",
              "Hours, fees, Pool booking and closures from the museum’s official site.")),

    suzuki=dict(
        name=T("鈴木大拙館（すずきだいせつかん）と緑の小径", "D.T. Suzuki Museum and the Green Path"), kind=T("記念館（310円）", "Museum (¥310)"),
        caution=T("月曜休み。展示室は撮影できません", "Closed Mondays. No photos in the exhibition rooms"),
        blurb=T("水面に浮かぶような白い建物。座って、ただ水を眺める場所です。",
                "A white pavilion that seems to float on still water: a place to sit and simply look."),
        lat=36.55772, lng=136.66137,
        body=T("とても静かで雰囲気のある場所で、建築が本当に美しいです。派手な観光地ではありませんが、静かに考えごとをしたいときには最高です。近くの緑の小径を散歩するのも気持ちがいいです。\n\n"
               "・9:30〜17:00（入館は16:30まで）、月曜休み（休日なら直後の平日）。年末年始は12月28日〜1月4日が休み。一般310円、高校生以下無料（公式サイト）。\n"
               "・展示室・学習空間・露地の庭は撮影できません。水鏡の庭のまわり（外部回廊）は大丈夫です。\n"
               "・21世紀美術館から歩いて5分。周遊バスなら左回り「本多町」から4分。",
               "This is a very calm and atmospheric place, and the architecture is really beautiful. It’s not a flashy sightseeing spot, but if you want somewhere quiet and reflective, it’s excellent. A walk along the nearby Green Path is also very pleasant.\n\n"
               "• 9:30–17:00 (last entry 16:30); closed Mondays (the next weekday if Monday is a holiday) and 28 December–4 January. ¥310, free for high-school age and under (official site).\n"
               "• No photos in the exhibition room, study space or tea garden; the corridor around the Water Mirror Garden is fine.\n"
               "• 5 minutes’ walk from the 21st Century Museum, or 4 minutes from the Hondamachi stop on the left-loop bus."),
        gmaps=[gm("鈴木大拙館", "D.T. Suzuki Museum", 36.55772, 136.66137, "鈴木大拙館")],
        links=[link("official", "鈴木大拙館 交通案内・ご利用案内", "D.T. Suzuki Museum access and hours (Japanese)", U["daisetz"], "https://www.kanazawa-museum.jp/daisetz/english/index.html"),
               link("info", "鈴木大拙館（VISIT KANAZAWA）", "D.T. Suzuki Museum (VISIT KANAZAWA)", U["vk_suzuki"])],
        rows=[row("hours", "9:30〜17:00（入館16:30まで）", "9:30–17:00 (last entry 16:30)"),
              row("fee", "一般310円、高校生以下無料", "¥310; free for high-school age and under"),
              row("closed", "月曜、12月28日〜1月4日", "Mondays; 28 Dec–4 Jan")],
        tip=T("時間・料金・休み・撮影の決まりは鈴木大拙館の公式サイトで確かめました。", "Hours, fees, closures and photo rules from the museum’s website.")),

    myoryuji=dict(
        name=T("妙立寺（みょうりゅうじ・忍者寺）", "Myoryuji (the Ninja Temple)"), kind=T("寺（案内つき・予約制）", "Temple (guided tour, booking required)"),
        caution=T("電話予約が必要・現金のみ・案内は日本語だけ・未就学児は入れません", "Phone booking required, cash only, Japanese-only tour, no preschool children"),
        blurb=T("落とし穴、隠し階段、迷路のような部屋。仕掛けだらけのお寺を、案内の人について歩きます。",
                "Trapdoors, hidden stairs and maze-like rooms: you follow a guide through a temple full of tricks."),
        lat=36.55538, lng=136.64903,
        body=T("体験型で楽しめるお寺です。建物にはたくさんの巧妙な仕掛けや隠しからくりがありますが、見せるために作られた観光施設という感じはしません。歴史ある建物のおもしろさを実感できる、金沢らしいユニークな体験です。\n\n"
               "・中の拝観は電話予約（076-241-0888、受付8:30〜17:00、1か月前の同日から）。英語が話せれば英語で予約できます。当日も空きがあれば入れますが、平日でもいっぱいのことが多いそうです。\n"
               "・案内は9:00〜16:00ごろ、日によって1時間ごとか30分ごと。約40分。予約の10分前から受付、時間を過ぎると取り消し。\n"
               "・案内は日本語だけで、中での通訳もできません。撮影も不可。小学校に入る前の子どもは入れません（小学生は年齢のわかる証明書を）。\n"
               "・拝観料は2026年12月1日から大人1,300円・小学生1,000円。支払いは現金のみ。\n"
               "・休み：1月1・2日と法要の日（公式サイト）。バス停「広小路」から歩いて3分。\n"
               "・写真は境内（中は撮影できません）。",
               "This is a fun, experience-based temple visit. There are lots of clever architectural tricks and hidden features, but it doesn’t feel like an attraction built for show. It really lets you appreciate a historic building — a unique experience that feels very Kanazawa.\n\n"
               "• Tours inside need a phone booking (076-241-0888, 8:30–17:00, from the same date one month before). If you speak English you can book in English. Walk-ins only if there is space, and it is often full even on weekdays.\n"
               "• Tours run about 9:00–16:00, hourly or every 30 minutes depending on the day, and take about 40 minutes. Check in from 10 minutes before; if you are late, the booking is cancelled.\n"
               "• The tour is in Japanese only and interpreting inside is not allowed. No photos. Children below primary-school age cannot enter (bring ID showing a primary-school child’s age).\n"
               "• From 1 December 2026: adults ¥1,300, primary-school children ¥1,000. Cash only.\n"
               "• Closed 1–2 January and on memorial-service days (official site). 3 minutes from the Hirokoji bus stop.\n"
               "• Photos: the grounds (no photos inside)."),
        gmaps=[gm("妙立寺（忍者寺）", "Myoryuji", 36.55538, 136.64903, "妙立寺 金沢")],
        links=[link("official", "妙立寺 予約方法", "Myoryuji booking (Japanese)", U["my_res"], U["my_en"]),
               link("official", "妙立寺 よくある質問", "Myoryuji FAQ (Japanese)", U["my_faq"]),
               link("info", "妙立寺（VISIT KANAZAWA）", "Myoryuji (VISIT KANAZAWA)", U["vk_myoryuji"])],
        rows=[row("hours", "案内 9:00〜16:00ごろ（約40分、予約制）", "Tours about 9:00–16:00 (40 min, booking required)"),
              row("fee", "大人1,300円、小学生1,000円（現金のみ）", "Adults ¥1,300, children ¥1,000 (cash only)", start="2026-12-01"),
              row("fee", "大人1,200円、小学生800円（現金のみ）", "Adults ¥1,200, children ¥800 (cash only)", until="2026-11-30"),
              row("closed", "1月1・2日、法要の日", "1–2 Jan; memorial-service days")],
        cash=True,
        tip=T("予約・時間・料金・決まりは妙立寺の公式サイト（予約方法・よくある質問・お知らせ）で確かめました。",
              "Booking, hours, fees and rules from the temple’s website (booking, FAQ and notices).")),

    teramachi=dict(
        name=T("寺町寺院群（てらまちじいんぐん）とW坂", "Teramachi temple district and the W slope"), kind=T("寺のまち（境内は無料）", "Temple district (grounds free)"),
        blurb=T("犀川の南の高台に、約70の寺と神社が集まる寺のまち。W字に折れる坂を上って、寺の通りを妙立寺へ歩きます。",
                "About 70 temples and shrines on the high ground south of the Sai River. Climb the zigzag W slope and walk the temple street to Myoryuji."),
        lat=36.55360, lng=136.65180,
        body=T("・金沢の三つの寺院群でいちばん大きく、約70の寺社が集まります。国の天然記念物の大桜がある松月寺、広場「六斗の広見（ろくとのひろみ）」、室生犀星ゆかりの雨宝院などがあり、毎週土曜の夕方に鳴る寺の鐘は「残したい日本の音風景100選」に選ばれています（金沢市の公式観光サイト）。\n"
               "・W坂（石伐坂・いしきりざか）：W の字のように折れ曲がる階段状の坂。室生犀星が好んで歩いた道です（VISIT KANAZAWA）。\n"
               "・松月寺（しょうげつじ）：三代藩主利常から拝領したと伝わる「大桜」は、周囲約6m・高さ14mの老木で国の天然記念物（金沢市の公式観光サイト）。\n"
               "・願念寺（がんねんじ）：妙立寺のすぐとなり。門前に、芭蕉が弟子の小杉一笑の死を知って詠んだ「塚もうごけ我が泣く声は秋の風」の句碑があります（同）。\n"
               "・境内は無料のところが多く、建物の中は予約や許可が要る寺がほとんどです（同）。静かに歩きます。\n"
               "・写真は、W坂、松月寺、寺の通り（長久寺のあたり）、願念寺、願念寺の裏の路地。1〜3枚目と6枚目は Wikimedia Commons。",
               "• The largest of Kanazawa’s three temple districts, with about 70 temples and shrines. Among them are Shogetsu-ji with its giant cherry tree, a natural monument; the Rokuto-no-hiromi square; and Uho-in, linked with the poet Muro Saisei. The temple bells rung on Saturday evenings are listed among Japan’s 100 soundscapes to preserve (Kanazawa city tourism site).\n"
               "• The W slope (Ishikiri-zaka): a stepped slope that zigzags like the letter W, a favourite walk of Muro Saisei (VISIT KANAZAWA).\n"
               "• Shogetsu-ji: its great cherry tree, said to be a gift from the third lord Toshitsune, is about 6 m round and 14 m tall, a national natural monument (Kanazawa city tourism site).\n"
               "• Gannen-ji: right next to Myoryuji. By its gate stands a stone with Basho’s haiku mourning his pupil Kosugi Issho (same source).\n"
               "• Most temple grounds are free; inside the buildings usually needs a booking or permission (same source). Walk quietly.\n"
               "• Photos: the W slope, Shogetsu-ji, the temple street (around Chokyu-ji), Gannen-ji, and a lane behind Gannen-ji. Photos 1–3 and 6 are from Wikimedia Commons."),
        gmaps=[gm("W坂（石伐坂）", "W slope (Ishikiri-zaka)", 36.55370, 136.65470, "W坂 金沢"),
               gm("松月寺", "Shogetsu-ji", 36.55434, 136.65126, "松月寺 金沢 寺町"),
               gm("願念寺", "Gannen-ji", 36.55550, 136.64865, "願念寺 金沢"),
               gm("Pessoa Coffee Roasters（コーヒースタンド）", "Pessoa Coffee Roasters (coffee stand)", 36.55545, 136.65594, "Pessoa Coffee Roasters 金沢")],
        links=[link("info", "寺町寺院群「静音の小径」（金沢市公式観光サイト）", "Teramachi temples (Kanazawa city tourism site, Japanese)", U["shizune"]),
               link("info", "寺町寺院群（VISIT KANAZAWA）", "Teramachi Temple Area (VISIT KANAZAWA)", U["vk_teramachi"]),
               link("official", "Pessoa Coffee Roasters 公式 Instagram", "Pessoa Coffee Roasters (official Instagram)", "https://www.instagram.com/pessoa_coffee_roasters/")],
        rows=[row("fee", "境内は無料のところが多い", "Most grounds free")],
        tip=T("寺のことは金沢市の公式観光サイト「金沢旅物語」とVISIT KANAZAWAで確かめました。", "Temple details from the Kanazawa city tourism site and VISIT KANAZAWA.")),

    nishi=dict(
        name=T("にし茶屋街と諸江屋 西茶屋菓寮", "Nishi Chaya District and Moroe-ya Karyo"), kind=T("茶屋街（小さい）", "Small teahouse district"),
        blurb=T("赤い格子の茶屋が並ぶ、短い一本の通り。ひがしより人がずっと少ない茶屋街です。",
                "One short street of red-latticed teahouses, with far fewer people than Higashi."),
        lat=36.55674, lng=136.6473,
        body=T("ひがし茶屋街と比べて人がずっと少なく、自分のペースで歩きやすいです。小さなエリアですが、カフェがいくつかあります。混雑が苦手な人には特におすすめです。\n\n"
               "落雁（らくがん）の老舗、諸江屋の西茶屋菓寮は、お店の奥に喫茶スペースがあり、落ち着いた空間で和菓子をいただけます。ひと休みにぴったりです（営業時間は公式に確かめられず要確認）。\n\n"
               "・自由に歩けます（無料）。妙立寺から歩いて5分。\n"
               "・犀川（さいがわ）を渡れば片町・香林坊。夕方の犀川大橋からの川の景色もきれいです。",
               "Compared with Higashi Chaya District, this area has far fewer people, so it’s much easier to walk around at your own pace. It’s small, but there are several cafés. It is especially recommended if you don’t like crowds.\n\n"
               "At Moroe-ya’s Nishi Chaya Karyo, the old rakugan-sweet maker, there’s a café space in the back where you can enjoy traditional sweets in a calm setting — a great place to stop and rest (hours could not be confirmed officially).\n\n"
               "• Free to walk around. 5 minutes’ walk from Myoryuji.\n"
               "• Cross the Sai River and you are in Katamachi and Korinbo. The river view from Saigawa-ohashi bridge is lovely in the evening."),
        gmaps=[gm("にし茶屋街", "Nishi Chaya District", 36.55674, 136.6473, "にし茶屋街 金沢"),
               gm("落雁 諸江屋 西茶屋菓寮", "Moroe-ya Nishi Chaya Karyo", 36.55690, 136.64760, "落雁諸江屋 西茶屋菓寮 味和以")],
        links=[link("info", "にし茶屋街（VISIT KANAZAWA）", "Nishi Chaya (VISIT KANAZAWA)", U["vk_nishi"])],
        rows=[row("fee", "無料（自由に歩ける）", "Free to walk around")],
        tip=T("場所と行き方はVISIT KANAZAWAで確かめました。諸江屋の喫茶の時間は公式に載っていなかったので書いていません。",
              "Location from VISIT KANAZAWA. Moroe-ya’s café hours are not published officially, so they are not given.")),

    library=dict(
        name=T("石川県立図書館とカフェ HUM&Go", "Ishikawa Prefectural Library and HUM&Go café"), kind=T("図書館（無料）とカフェ", "Library (free) and café"),
        caution=T("月曜休み。2026年12月21日〜2027年1月25日は休館", "Closed Mondays, and 21 Dec 2026–25 Jan 2027"),
        blurb=T("円形の大きな閲覧室を、本棚がぐるりと囲む図書館。本を読まなくても、建物だけで来る価値があります。",
                "A great round reading room ringed by bookshelves. Worth coming for the building alone, even if you don’t read."),
        lat=36.54869, lng=136.68037,
        body=T("とにかくおしゃれで、建物を見るだけでも行く価値があります。本をあまり読まない人でも楽しめます。雰囲気が本当に素敵で、強くおすすめの場所です。館内のカフェ HUM&Go は、コーヒーがおいしく、能登のミルクを使ったアイスもおすすめです。\n\n"
               "・火〜金 9:00〜19:00、土日祝 9:00〜18:00。月曜休み（祝日なら翌平日）。HUM&Goも同じ時間です（公式サイト）。\n"
               "・2026年12月21日〜2027年1月25日は休館です。\n"
               "・行き方：北鉄バス 錦町B線「石川県立図書館」行き。金沢駅東口6番から30分ほど、橋場町や兼六園下・金沢城からも乗れます（270円）。帰りの図書館発は、平日は18:42が最後です（乗換案内）。",
               "This place is incredibly stylish, and the building alone is worth seeing. Even if you’re not a big reader, you’ll enjoy it. The atmosphere is wonderful, and it is highly recommended. At HUM&Go, the café inside, the coffee is excellent, and the ice cream made with Noto milk is recommended too.\n\n"
               "• Tue–Fri 9:00–19:00, weekends and holidays 9:00–18:00; closed Mondays (the next weekday if Monday is a holiday). HUM&Go keeps the same hours (official site).\n"
               "• Closed from 21 December 2026 to 25 January 2027.\n"
               "• Getting there: Hokutetsu bus (Nishikimachi B line) for Ishikawa Kenritsu Toshokan, about 30 minutes from stop 6 at Kanazawa Station East Exit; you can also board at Hashibacho or Kenrokuen-shita (¥270). On weekdays the last bus back from the library leaves at 18:42 (route planner)."),
        gmaps=[gm("石川県立図書館", "Ishikawa Prefectural Library", 36.54869, 136.68037, "石川県立図書館")],
        links=[link("official", "石川県立図書館", "Ishikawa Prefectural Library (Japanese)", U["library"]),
               link("info", "石川県立図書館（VISIT KANAZAWA）", "Ishikawa Prefectural Library (VISIT KANAZAWA)", U["vk_library"])],
        rows=[row("hours", "火〜金 9:00〜19:00、土日祝 9:00〜18:00", "Tue–Fri 9:00–19:00; weekends/holidays 9:00–18:00"),
              row("closed", "月曜（祝日なら翌平日）", "Mondays (next weekday if a holiday)"),
              row("bus", "金沢駅東口6番→石川県立図書館 約30分、270円", "Kanazawa Station East stop 6 → library, about 30 min, ¥270")],
        tip=T("時間・休館は石川県立図書館の公式サイト、バスは乗換案内（2026年12月3日・5日）で確かめました。",
              "Hours and closures from the library’s website; buses from a route planner (3 and 5 Dec 2026).")),

    syuraku=dict(
        name=T("酒楽（しゅらく）", "Syuraku"), kind=T("魚のおいしい店（晩ごはん）", "Fish restaurant (dinner)"),
        caution=T("現金のみ・基本は日本語だけ。営業時間は要確認", "Cash only, mostly Japanese only. Hours unconfirmed"),
        blurb=T("石川県立図書館の近くにある、地元の人たちが集うお店です。", "A local favourite near the Ishikawa Prefectural Library."),
        lat=36.5529954, lng=136.6747412,
        body=T("石川県立図書館の近くにある、地元の人たちが集うお店です。\n"
               "とても新鮮でおいしいお魚が、驚くほど手頃な値段で、量もたっぷり。コストパフォーマンスは最高です！\n"
               "注文は、自分で紙に手書きして渡すスタイルです。お店では基本的に日本語のみで、お支払いは現金のみなのでご注意ください。\n"
               "地元の人が知る名店で、金沢に来たからこそ味わえる、本当に素晴らしいお店です。\n\n"
               "・営業時間と定休日は、公式サイトなどで確かめられませんでした（要確認）。開いていなかったときは、バスで金沢駅に戻って魚がし食堂（Rinto店、21:00まで）へ。\n"
               "・帰りは、近くの「石引町」などのバス停から金沢駅行きが夜も出ています（平日20:00・20:10発など、土曜20:00・20:31・20:40発。乗換案内）。",
               "This is a local favorite near the Ishikawa Prefectural Library, where people from the neighborhood gather.\n"
               "The fish is incredibly fresh and delicious, the prices are very reasonable, and the portions are generous. The value for money is outstanding!\n"
               "You order by writing it down by hand yourself. Please note that it's cash only, and the staff generally speak only Japanese.\n"
               "It's a place locals know and love, and a wonderful experience you can only have by coming to Kanazawa.\n\n"
               "• Opening hours and closing days could not be confirmed (please check). If it’s closed, take the bus back to Kanazawa Station for Uogashi Shokudo (Rinto branch, open until 21:00).\n"
               "• Buses for Kanazawa Station run in the evening from nearby stops such as Ishibikimachi (e.g. weekdays 20:00 and 20:10; Saturdays 20:00, 20:31, 20:40; route planner)."),
        gmaps=[gm("酒楽", "Syuraku", 36.5529954, 136.6747412, "酒楽 金沢 石引")],
        links=[link("info", "Googleマップ（酒楽）", "Google Maps (Syuraku)", "https://maps.app.goo.gl/fqSemJz8bwnSRoT88")],
        rows=[row("hours", "要確認（公式の情報なし）", "Please check (no official information)")],
        cash=True, verified=False,
        tip=T("営業時間は公式の情報が見つからず、確かめられていません。帰りのバスは乗換案内（2026年12月3日・5日）で確かめました。",
              "Hours could not be confirmed from any official source. Buses back from a route planner (3 and 5 Dec 2026).")),

    uogashi=dict(
        name=T("魚がし食堂（うおがししょくどう）", "Uogashi Shokudo"), kind=T("海鮮の食堂", "Seafood restaurant"),
        blurb=T("手頃で量が多い海鮮丼と定食。金沢駅の中のRinto店と、少し離れた中央市場店があります。",
                "Affordable, generous seafood bowls and set meals: one branch inside Kanazawa Station (Rinto) and one at the central market."),
        lat=36.57827, lng=136.64776,
        body=T("金沢に来たら、海鮮はぜひ。このお店は手頃で量が多く、満足度がとても高い、おすすめの店です。\n\n"
               "Rinto店（金沢駅）は、アクセスは抜群ですが、1時間ほど待つこともあります。日本の電話番号があれば、受付のときに「離れて待つ」を選ぶと、順番が近づいたら自動で電話がかかってきます。駅のカフェや本屋で待てるので便利です。\n\n"
               "中央市場店は駅から少し離れていてバスに乗る必要がありますが、こちらもとてもおすすめです。Rinto店より待たずに入れることが多く、少し手頃で量も多め。メニューも少し違います。\n\n"
               "・Rinto店：平日 11:00〜15:00（ラストオーダー14:30）・16:30〜21:00（ラストオーダー20:30）、土日祝 10:45〜21:00（ラストオーダー20:30）。カード・PayPay可。\n"
               "・中央市場店：昼 平日11:00〜14:30・土日祝11:00〜15:00、夜17:00〜21:00（ラストオーダー20:30）。支払いは現金かPayPay。金沢駅西口から歩いて20分、または西口6番のバスで「西念西」まで3分（250円）、そこから歩いて5分。\n"
               "・時間は運営する天とてんの公式サイトの店舗情報。",
               "If you come to Kanazawa, seafood is a must. This restaurant is affordable, the portions are generous and it is highly recommended.\n\n"
               "The Rinto branch (Kanazawa Station) has unbeatable access, but the wait can sometimes be around an hour. If you have a Japanese phone number, when you get your queue ticket you can choose to wait away from the restaurant, and they’ll call you when your turn is close — so you can wait in a station café or bookstore.\n\n"
               "The Central Wholesale Market branch is a little farther from the station and needs a bus, but it is highly recommended too: you can usually walk straight in, it is a little cheaper, the portions are a little larger and the menu is slightly different.\n\n"
               "• Rinto: weekdays 11:00–15:00 (last order 14:30) and 16:30–21:00 (last order 20:30); weekends and holidays 10:45–21:00 (last order 20:30). Cards and PayPay.\n"
               "• Central Market: lunch 11:00–14:30 weekdays, 11:00–15:00 weekends and holidays; dinner 17:00–21:00 (last order 20:30). Cash or PayPay only. 20 minutes’ walk from the station’s West Exit, or 3 minutes by bus from West Exit stop 6 to Sainen-nishi (¥250) and 5 minutes on foot.\n"
               "• Hours from the operator Tentoten’s official shop list."),
        gmaps=[gm("魚がし食堂 Rinto店（金沢駅）", "Uogashi Shokudo Rinto (Kanazawa Station)", 36.57827, 136.64776, "魚がし食堂 Rinto店 金沢"),
               gm("魚がし食堂 中央市場店", "Uogashi Shokudo Central Market", 36.58645, 136.63345, "魚がし食堂 中央市場店 金沢")],
        links=[link("official", "魚がし食堂（天とてん 店舗情報）", "Uogashi Shokudo (operator’s shop list, Japanese)", U["uogashi"]),
               link("info", "金沢百番街 魚がし食堂", "Kanazawa Hyakubangai: Uogashi Shokudo (Japanese)", U["hb_rinto"])],
        rows=[row("hours", "Rinto店 平日11:00〜15:00・16:30〜21:00、土日祝10:45〜21:00", "Rinto: weekdays 11:00–15:00 and 16:30–21:00; weekends/holidays 10:45–21:00"),
              row("hours", "中央市場店 昼11:00〜（平日14:30・土日祝15:00まで）、夜17:00〜21:00", "Central Market: lunch from 11:00 (to 14:30 weekdays, 15:00 weekends), dinner 17:00–21:00")],
        tip=T("時間と支払い方法は、運営する天とてんの公式サイトと金沢百番街のページで確かめました。",
              "Hours and payment from the operator Tentoten’s website and the Kanazawa Hyakubangai page.")),
)


# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
EAST = dict(
    file="kanazawa-city.json", course="east",
    order=["eki", "omicho", "kazue", "higashi", "kenrokuen", "castle", "oyama", "uogashi"],
    sections=[("eki", "omicho", T("金沢駅 → 近江町市場", "Kanazawa Station → Omicho"), T("市場で早めのお昼", "An early lunch at the market")),
              ("kazue", "higashi", T("浅野川のほとり", "Along the Asano River"), T("ふたつの茶屋街を歩く", "Two teahouse districts")),
              ("kenrokuen", "oyama", T("兼六園と金沢城", "Kenrokuen and the castle"), T("庭とお城、夕暮れの神門", "Garden, castle and the shrine gate at dusk")),
              ("uogashi", "uogashi", T("金沢駅", "Kanazawa Station"), T("晩ごはんは海鮮", "Seafood for dinner"))],
    spots=dict(
        eki=dict(pre=T("9時半ごろにホテルを出ます。近江町市場までは歩いて15分。バスなら東口7番のりばの周遊バス右回り（9:30・9:45発など）で「武蔵ヶ辻・近江町市場」まで5分、220円。",
                       "Leave the hotel around 9:30. Omicho Market is 15 minutes’ walk; or take the right-loop Loop Bus from East Exit stop 7 (e.g. 9:30, 9:45) to Musashigatsuji / Omicho Market, 5 minutes, ¥220."),
                 time=(DEP, "9:30ごろ", "Around 9:30")),
        omicho=dict(pre=T("市場をひと回りして、10時半ごろ早めのお昼に海鮮丼を。12時前後は食堂に列ができやすいので、早めがおすすめです。",
                          "Walk the market, then have an early seafood-bowl lunch around 10:30: queues build up around noon."),
                    time=(VIS, "9:40〜10:50", "9:40–10:50")),
        kazue=dict(pre=T("市場から尾張町を抜けて、浅野川まで歩いて12分ほど。川沿いを歩いて、暗がり坂などの細い路地へ。",
                         "About 12 minutes’ walk via Owaricho to the Asano River. Stroll the riverside and the narrow lanes such as Kuragari-zaka."),
                   time=(VIS, "11:00〜11:20", "11:00–11:20")),
        higashi=dict(pre=T("中の橋か梅ノ橋を渡ってひがし茶屋街へ。志摩を見て、茶室で抹茶。昼すぎは通りが混むので、裏の路地へ。",
                           "Cross to Higashi Chaya. See Shima and have matcha in its tea room. The main street gets busy after noon, so slip into the backstreets."),
                     time=(VIS, "11:25〜13:20", "11:25–13:20")),
        kenrokuen=dict(pre=T("ひがし茶屋街から兼六園の桂坂口（かつらざかぐち）まで歩いて20分ほど。バスなら橋場町から兼六園下・金沢城まで3分（220円、本数が多い）。冬は16:30が最終入園。",
                             "About 20 minutes on foot to Kenrokuen’s Katsurazaka gate, or 3 minutes by bus from Hashibacho to Kenrokuen-shita (¥220, frequent). In winter the last entry is 16:30."),
                       time=(VIS, "13:45〜15:15", "13:45–15:15")),
        castle=dict(pre=T("桂坂口を出て、橋を渡ると石川門。菱櫓・五十間長屋の中は16:00が最終入館。冬は公園が17:00に閉まります。",
                          "Leave by the Katsurazaka gate and cross the bridge to Ishikawa-mon. Last entry to the turret and storehouse is 16:00; in winter the park closes at 17:00."),
                    time=(VIS, "15:20〜16:25", "15:20–16:25")),
        oyama=dict(pre=T("玉泉院丸庭園から鼠多門を抜けて尾山神社へ。冬は16時40分ごろが日の入りで、神門に明かりが入るころです。",
                         "Through the Gyokusen-inmaru Garden and the Nezumita-mon gate to Oyama Shrine. Sunset in winter is around 16:40, just as the gate lights come on."),
                   time=(VIS, "16:30〜17:00", "16:30–17:00")),
        uogashi=dict(pre=T("「南町・尾山神社」から金沢駅までバスで10分ほど（220円）。Rinto店は平日16:30から夜の営業。土曜の夜は、金沢駅東口7番から金沢ライトアップバス（19:00〜21:40、20分ごと、300円）でもう一度夜の街へ出るのもおすすめです。",
                           "About 10 minutes by bus from Minamicho / Oyama Jinja to Kanazawa Station (¥220). The Rinto branch opens for dinner at 16:30 on weekdays. On Saturday evenings, the Kanazawa Light-up Bus (from East Exit stop 7, 19:00–21:40 every 20 minutes, ¥300) takes you back out to the lit-up sights."),
                     notices=[N_LIGHTUP_JAN],
                     time=(VIS, "17:20〜", "From 17:20")),
    ),
)

EARLY = dict(
    file="kanazawa-city-early.json", course="early",
    order=["eki", "kenrokuen", "castle", "omicho", "kazue", "higashi", "library", "syuraku"],
    sections=[("eki", "castle", T("夜明けの兼六園", "Kenrokuen at dawn"), T("早朝開園の兼六園と、朝の金沢城", "The early-morning garden and the castle park")),
              ("omicho", "higashi", T("近江町市場と茶屋街", "Omicho and the teahouse districts"), T("市場で朝ごはん、人の少ない茶屋街へ", "Breakfast at the market, then the quiet teahouse streets")),
              ("library", "syuraku", T("午後はゆっくり", "A slow afternoon"), T("図書館でひと休みして、地元の店で晩ごはん", "Rest at the library, then dinner where the locals go"))],
    spots=dict(
        eki=dict(pre=T("金沢駅東口6番のりばから、平日6:38・土日祝6:48発の北鉄バス（東部車庫行きなど）で「兼六園下・金沢城」まで9分、220円。路線バスなのでSuicaは使えません。現金かクレジットカードのタッチ決済で。歩くなら駅から30分ほどです。",
                       "From stop 6 at Kanazawa Station East Exit, take the Hokutetsu bus at 6:38 on weekdays or 6:48 at weekends and holidays (e.g. for Tobu Shako) to Kenrokuen-shita / Kanazawa Castle: 9 minutes, ¥220. It is a route bus, so Suica won’t work: pay cash or tap a contactless credit card. On foot it is about 30 minutes."),
                 time=(DEP, "平日6:38・土日祝6:48", "6:38 weekdays, 6:48 weekends")),
        kenrokuen=dict(pre=T("蓮池門口から入ります（バス停から歩いて5分ほど）。11月〜2月末の早朝開園は6:00〜7:45、入園は7:30まで。12月の日の出は6時45分〜7時ごろで、ちょうど池に朝の光が入るころです。7:45までに出ます。\n"
                             "3〜10月は早朝開園が6:45まで（10月16日からは7:45まで）なので、5時半ごろに着くように、歩くかタクシーで。",
                             "Enter by the Renchimon gate (about 5 minutes from the bus stop). From November to February the early opening is 6:00–7:45, last entry 7:30. Sunrise in December is 6:45–7:00, just as the morning light reaches the pond. Leave by 7:45.\n"
                             "From March to October the early opening ends at 6:45 (7:45 from 16 October), so walk or take a taxi to arrive around 5:30."),
                       time=(VIS, "6:50〜7:40（冬）", "6:50–7:40 (winter)")),
        castle=dict(pre=T("石川門から金沢城公園へ。公園も11月〜2月末は6:00から開いています。三の丸広場から河北門（かほくもん）を抜け、黒門口（くろもんぐち）から近江町市場へ歩いて10分ほど。",
                          "Through Ishikawa-mon into the castle park, which also opens at 6:00 from November to February. Cross the Sannomaru lawn, go out by the Kahoku-mon gate and the Kuromon exit, and walk about 10 minutes to Omicho Market."),
                    time=(VIS, "7:45〜8:30", "7:45–8:30")),
        omicho=dict(pre=T("市場で朝ごはん。と成屋といきいき亭は7:00から、PETRA BAKE&COFFEEは8:00から。9時ごろから、ほかの店も開きはじめます。",
                          "Breakfast at the market: Tonariya and Ikiiki-tei open at 7:00, PETRA BAKE&COFFEE at 8:00. The other stalls start opening around 9:00."),
                    time=(VIS, "8:40〜9:45", "8:40–9:45")),
        kazue=dict(pre=T("浅野川まで歩いて12分ほど。朝の主計町は、ほとんど人がいません。",
                         "About 12 minutes’ walk to the Asano River. In the morning Kazuemachi is almost empty."),
                   time=(VIS, "9:55〜10:10", "9:55–10:10")),
        higashi=dict(pre=T("志摩は9:30から。観光の人が増える前の、静かな茶屋街を歩けます。お昼のあとは、いったんホテルに戻って休むのもおすすめです。朝が早かった日は、それくらいがちょうどいいです。",
                           "Shima opens at 9:30, so you get the teahouse streets before the crowds. After lunch, it is a good idea to go back to the hotel for a rest — on an early day, that is just right."),
                     time=(VIS, "10:15〜12:00", "10:15–12:00")),
        library=dict(pre=T("橋場町から北鉄バス 錦町B線の「石川県立図書館」行き（13:41・14:11・14:46発など）で22分、270円。金沢駅東口6番からも出ています（14:38発など、30分ほど）。月曜は図書館も鈴木大拙館も休みなので、月曜の午後は長町の野村家（毎日開館）に回します。",
                           "From Hashibacho take the Nishikimachi B bus for Ishikawa Kenritsu Toshokan (e.g. 13:41, 14:11, 14:46): 22 minutes, ¥270. It also runs from Kanazawa Station East stop 6 (e.g. 14:38, about 30 minutes). The library is closed on Mondays — and so is the D.T. Suzuki Museum — so on a Monday go to the Nomura house in Nagamachi (open daily) instead."),
                     notices=[N_LIB_CLOSED],
                     time=(VIS, "14:30〜17:30", "14:30–17:30")),
        syuraku=dict(pre=T("図書館から歩いて10分ほど。営業時間は確かめられていないので、開いていなかったときは金沢駅の魚がし食堂（Rinto店）へ。",
                           "About 10 minutes’ walk from the library. Its hours are unconfirmed; if it’s closed, head to Uogashi Shokudo (Rinto) at Kanazawa Station."),
                     time=(VIS, "17:45〜", "From 17:45")),
    ),
)

# 西（長町と美術館）は別のマップ kanazawa-west（scripts/build_kanazawa_west_data.py がこの WEST を使って書き出す）
WEST = dict(
    file="kanazawa-west.json", course="west",
    order=["eki", "nagamachi", "museum21", "suzuki", "teramachi", "myoryuji", "nishi", "uogashi"],
    sections=[("eki", "nagamachi", T("金沢駅 → 長町", "Kanazawa Station → Nagamachi"), T("武家屋敷の路地", "The samurai lanes")),
              ("museum21", "suzuki", T("広坂・本多町", "Hirosaka and Hondamachi"), T("美術館と、水の庭の記念館", "The museum and the water-garden pavilion")),
              ("teramachi", "nishi", T("犀川の南", "South of the Sai River"), T("寺町、忍者寺とにし茶屋街", "Teramachi, the Ninja Temple and Nishi Chaya")),
              ("uogashi", "uogashi", T("夜", "Evening"), T("晩ごはんは海鮮", "Seafood for dinner"))],
    spots=dict(
        eki=dict(pre=T("9時半ごろにホテルを出ます。金沢駅東口から「香林坊」まではバスで10分ほど、220円（周遊バス左回りや、多くの路線バスが通ります）。朝9:00になったら、21世紀美術館のプール地下の予約をスマホで。妙立寺は前もって電話で予約しておきます（15:00の回など）。",
                       "Leave the hotel around 9:30. Korinbo is about 10 minutes by bus from the East Exit (¥220; the left-loop Loop Bus and many route buses go there). At 9:00, book the 21st Century Museum’s Pool on your phone. Book Myoryuji by phone in advance (e.g. the 15:00 tour)."),
                 time=(DEP, "9:30ごろ", "Around 9:30")),
        nagamachi=dict(pre=T("香林坊のバス停から歩いて5分。朝の長町は静かです。野村家は8:30から開いています。",
                             "5 minutes’ walk from the Korinbo stop. Nagamachi is quiet in the morning; the Nomura house opens at 8:30."),
                       time=(VIS, "9:50〜11:00", "9:50–11:00")),
        museum21=dict(pre=T("長町から香林坊を抜けて歩いて12分ほど。お昼は美術館のまわりの柿木畠（かきのきばたけ）の通りで。月曜は展覧会ゾーンが休み（建物の無料のところには入れます）。",
                            "About 12 minutes’ walk via Korinbo. Have lunch on the Kakinokibatake lanes around the museum. On Mondays the exhibitions are closed (the free areas of the building are open)."),
                      notices=[N_K21_NY, N_K21_LONG],
                      time=(VIS, "11:15〜13:20", "11:15–13:20")),
        suzuki=dict(pre=T("美術館から歩いて5分。緑の小径を抜けて行きます。月曜は休み。",
                          "5 minutes’ walk from the museum along the Green Path. Closed Mondays."),
                    time=(VIS, "13:25〜14:05", "13:25–14:05")),
        teramachi=dict(pre=T("鈴木大拙館から本多町を下り、桜橋で犀川を渡ります（10分ほど）。W坂を上ると寺町。寺の通りを松月寺の大桜の前まで歩き、願念寺の芭蕉の句碑を見て、となりの妙立寺へ。（コーヒーを1杯飲みたい日は、桜橋の手前の新竪町（しんたてまち）商店街にある自家焙煎のコーヒースタンド「Pessoa Coffee Roasters（ペソア）」がおすすめです。金沢にしかない小さな店で、持ち帰りもできます。公式 Instagram の案内では月〜金10:00〜18:00、土日10:00〜19:00、不定休（2026年12月確認。行く前に Instagram で確かめてください）。寄る日は寺町を短めに。）",
                             "From the D.T. Suzuki Museum, walk down through Hondamachi and cross the Sai River at Sakura-bashi (about 10 minutes). Climb the W slope into Teramachi, walk the temple street past Shogetsu-ji’s great cherry tree, see Basho’s haiku stone at Gannen-ji, and you are next to Myoryuji. (Want a coffee? Just before Sakura-bashi, on the Shintatemachi shopping street, Pessoa Coffee Roasters is a small Kanazawa-only roaster’s coffee stand, and you can take your cup with you. Its official Instagram gives Mon–Fri 10:00–18:00, Sat–Sun 10:00–19:00, irregular closing days (checked December 2026; check Instagram before you go). If you stop, keep Teramachi shorter.)"),
                       time=(VIS, "14:20〜14:50", "14:20–14:50")),
        myoryuji=dict(pre=T("願念寺のとなり。予約の10分前（15:00の回なら14:50）に受付に着くように。",
                            "Next to Gannen-ji. Arrive 10 minutes before your tour (14:50 for the 15:00 tour)."),
                      notices=[N_MY_NY],
                      time=(VIS, "15:00〜15:45（予約の回）", "15:00–15:45 (booked tour)")),
        nishi=dict(pre=T("妙立寺から歩いて5分。諸江屋の奥の喫茶でひと休み。そのあと犀川大橋から夕暮れの川を見て、片町へ。",
                         "5 minutes’ walk from Myoryuji. Rest at the café in the back of Moroe-ya, then watch the river at dusk from Saigawa-ohashi bridge and cross into Katamachi."),
                   time=(VIS, "15:50〜16:40", "15:50–16:40")),
        uogashi=dict(lat=36.58645, lng=136.63345,
                     blurb=T("夜は、駅から少し離れた中央市場店へ。待たずに入れることが多い店です。",
                             "For dinner, the Central Market branch a little way from the station, where you rarely have to wait."),
                     pre=T("中央市場店へは、広小路や片町から金沢駅まで戻り（バス15分ほど、220円）、西口から歩いて20分か、西口6番のバスで西念西まで3分。夜は17:00から。駅で済ませるならRinto店（21:00まで）。",
                           "For the Central Market branch, go back to Kanazawa Station by bus from Hirokoji or Katamachi (about 15 minutes, ¥220), then walk 20 minutes from the West Exit or take the bus from West Exit stop 6 to Sainen-nishi (3 minutes). Dinner from 17:00. Or eat at the station’s Rinto branch (until 21:00)."),
                     time=(VIS, "17:30〜", "From 17:30")),
    ),
)


def spot(C, no, sid, img=IMG):
    b, o = S[sid], C["spots"][sid]
    name = o.get("name", b["name"])
    kind = o.get("kind", b["kind"])
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for l in ("ja", "en"):
        parts = [name[l]] + ([pre[l]] if pre else []) + [b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": name, "kind": kind, "blurb": o.get("blurb", b["blurb"])}
    caution = o.get("caution", b.get("caution"))
    if caution:
        out["caution"] = caution
    info = {"rows": o.get("rows", []) + b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED}
    if b.get("verified") is False:
        info["verified"] = False
    out.update(lat=o.get("lat", b["lat"]), lng=o.get("lng", b["lng"]), text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [BUS_LINK])),
               notices=o.get("notices", []) + b.get("notices", []), info=info, photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{img}/{f}"), f
    return out


S["eki"]["links"] = [BUS_LINK, link("info", "金沢市内1日フリー乗車券", "Kanazawa one-day bus pass (Japanese)", U["oneday"]),
                     link("info", "交通系ICカードが使えるバス", "Buses that take IC cards (Japanese)", U["ic"]), TOUCH_LINK]

NOTES = dict(
    east="「9時半に出発：ひがし茶屋街と兼六園」。金沢駅→近江町市場（早めのお昼）→主計町→ひがし茶屋街（志摩）→兼六園→金沢城公園→尾山神社→魚がし食堂 Rinto店。",
    early="「朝6時台に出発：早朝の兼六園から」。金沢駅6:38（土日祝6:48）→兼六園の早朝開園→金沢城公園→近江町市場で朝ごはん→主計町→ひがし茶屋街→（休む）→石川県立図書館→酒楽。",
    west="1コース。金沢駅→長町（野村家）→21世紀美術館→鈴木大拙館→寺町寺院群（W坂・松月寺・願念寺）→妙立寺（予約）→にし茶屋街→魚がし食堂 中央市場店。",
)
HEADS = {
    "kanazawa-city": "金沢 ひがし茶屋街と兼六園（金沢駅のまわりのホテルから。kanazawa-city/ のページ専用。形は eizan-line.json と同じ）。",
    "kanazawa-west": "金沢 長町と美術館（金沢駅のまわりのホテルから。kanazawa-west/ のページ専用。形は eizan-line.json と同じ）。",
}
# ほかの金沢のマップへのリンク（金沢駅のスポットに出す）
MAP_LINKS = {
    "kanazawa-city": link("info", "金沢 長町と美術館のマップ", "Kanazawa: Nagamachi & museums map", "../kanazawa-west/"),
    "kanazawa-west": link("info", "金沢 ひがし茶屋街と兼六園のマップ", "Kanazawa: teahouses & Kenrokuen map", "../kanazawa-city/"),
}


def build(mid, courses, script):
    img = f"{R}/images/{mid}"
    base_links = S["eki"]["links"]
    S["eki"]["links"] = base_links + [MAP_LINKS[mid]]
    for C in courses:
        N = {k: i for i, k in enumerate(C["order"], 1)}
        sections = [{"first": N[a], "last": N[b], "area": area, "title": title} for a, b, area, title in C["sections"]]
        data = {
            "id": mid, "course": C["course"],
            "_note": HEADS[mid] + NOTES[C["course"]]
                     + ("写真はオーナーの写真（金沢のページの写真と写真アプリ）と、寺町寺院群の一部は Wikimedia Commons（一覧は scripts/kanazawa_west_web_photos.json）。" if mid == "kanazawa-west"
                        else "写真はすべてオーナーの写真（金沢のページの写真と写真アプリ）。")
                     + "info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                     + f"このファイルは scripts/{script} で作る（直接直さない）。",
            "sections": sections,
            "photoBase": f"../images/{mid}/", "sources": SOURCES,
            "spots": [spot(C, i, k, img) for i, k in enumerate(C["order"], 1)],
        }
        with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]])
    S["eki"]["links"] = base_links


if __name__ == "__main__":
    build("kanazawa-city", (EAST, EARLY), "build_kanazawa_city_data.py")
