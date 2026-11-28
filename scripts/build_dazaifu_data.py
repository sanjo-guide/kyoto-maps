#!/usr/bin/env python3
"""太宰府と柳川（福岡から日帰り）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_dazaifu_data.py   （そのあと python3 scripts/sync_dazaifu.py）
- data/routes/dazaifu.json        … late ＝9〜10時に出る。柳川が先（川下り→うなぎのお昼→御花）、午後に太宰府（博物館→夕方の天満宮）
- data/routes/dazaifu-early.json  … early＝6時台に出る。開門したての太宰府天満宮→朝ごはん→開館の博物館→柳川（川下り→うなぎ→御花→白秋生家）
- 起点は福岡のホテル（博多駅〜天神のあたり）。西鉄の「太宰府・柳川観光きっぷ」はどちらの順でも使える
- 写真は images/dazaifu/<スポットのid>-w<番号>.jpg（Wikimedia Commons。一覧は scripts/dazaifu_web_photos.json）。
  太宰府・柳川にはオーナーの写真がない（写真アプリの索引で太宰府市・柳川市・篠栗町は0枚、2026-11-29 に確認）。
  最後のスポット（天神に戻って晩ごはん）だけ、福岡のページ（fukuoka/img/）のオーナーの写真を写して使っている（kaeri-<番号>.jpg）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- スポットの文章は「名前 → コースごとの時間割（pre）→ 共通の説明（body）→ おすすめの時間」の順に組み立てる
- 西鉄電車の時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ（どちらも同じ時刻）。ダイヤ改正のあとは確かめ直す
- 柳川の川下りの夏のダイヤ（2026年は7/1〜9/15）・水落ち（例年2月中旬）・年末年始は notices。来年の日程が出たら直す
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/dazaifu"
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
         "ticket": "ic", "expkind": 1, "shin": 0, "ex": 1, "lb": 0, "al": 0, "hb": 0, "sr": 0, "s": 0, "userpass": 0, "ws": 3}
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/dazaifu_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
# オーナーの写真が入ったら、ここで W(...) の前にファイル名を足す（例: "tenmangu": ["tenmangu-1.jpg"] + W("tenmangu")）
PHOTOS = {k: W(k) for k in ("tenjin", "sando", "tenmangu", "kyuhaku", "yanagawa", "kawakudari", "unagi", "ohana", "hakushu")}
# 天神の夜：福岡のページのオーナーの写真（fukuoka/img の nakasu-1・nakasu-2・hirao-2・hirao-1 を kaeri-1〜4 として写したもの）
PHOTOS["kaeri"] = ["kaeri-1.jpg", "kaeri-2.jpg", "kaeri-3.jpg", "kaeri-4.jpg"]

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜と土曜
TM = "https://www.dazaifutenmangu.or.jp"
YK = "https://www.yanagawakk.co.jp"
U = dict(
    tm_top=TM + "/", tm_keidai=TM + "/keidaiannai", tm_honden=TM + "/archives/1980", tm_art=TM + "/art", tm_access=TM + "/access", tm_en=TM + "/en/",
    kyuhaku="https://www.kyuhaku.jp/visit/visit_top.html", kyuhaku_top="https://www.kyuhaku.jp/",
    kyuhaku_en="https://www.kyuhaku.jp/en/",
    sbx="https://store.starbucks.co.jp/detail-1058/",
    kasanoya="http://www.kasanoya.com/access.html", kasanoya_mochi="http://www.kasanoya.com/umegaemochi.html",
    kippu="https://www.nishitetsu.jp/train/digitalkippu/", kippu_paymul="https://www.nishitetsu.jp/train/qrkippu/",
    kippu_detail="https://www.ensen24.jp/kippu/1", kippu_en="https://www.nishitetsu.jp/en/",
    nimoca="https://www.nimoca.jp/area/sharing",
    ykk=YK + "/index.html", ykk_faq=YK + "/faq.html", ykk_book=YK + "/reserving.html", ykk_en=YK + "/en/",
    ykk_yearend=YK + "/topics/topics.php?tid=41&is_top=1", rokkyu=YK + "/rokkyu.html",
    moto="https://www.motoyoshiya.jp/access/", moto_menu="https://www.motoyoshiya.jp/menu/", moto_en="https://www.motoyoshiya.jp/english/",
    ohana="https://ohana.co.jp/about/visit/", ohana_dec="https://ohana.co.jp/news/december2026/", ohana_en="https://ohana.co.jp/en/",
    hakushu="https://www.hakushu.or.jp/",
    sagemon="https://www.yanagawa-net.com/news_event_list/6706/", ynet="https://www.yanagawa-net.com/",
    hirao="https://www.hirao-foods.net/open-hour/open-hour-783/", hirao_shop="https://www.hirao-foods.net/shop/",
    yatai="https://www.city.fukuoka.lg.jp/keizai/yatai/charm/yataiQA.html",
    nanzoin="https://nanzoin.net/cautions/", nanzoin_map="https://nanzoin.net/keidai-map/",
    fukuoka="../fukuoka/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=d) for a, b, c, d in [
    ("天神→太宰府 早朝 平日", q("西鉄福岡", "太宰府", D1, "06:20"), "6:30発の特急（大牟田行き）→西鉄二日市6:45着・6:50発→太宰府6:56着、480円（IC）", CHECKED),
    ("天神→太宰府 早朝 土曜", q("西鉄福岡", "太宰府", D2, "06:20"), "6:30発→二日市6:45着・6:51発→太宰府6:57着、480円", CHECKED),
    ("天神→太宰府 朝 平日", q("西鉄福岡", "太宰府", D1, "09:15"), "9:18発の急行 太宰府行き（乗り換えなし）→9:47、9:30発の特急→二日市で乗り換え→9:58", CHECKED),
    ("太宰府→柳川 平日", q("太宰府", "西鉄柳川", D1, "10:50"), "10:53→西鉄二日市10:59着・11:16発の特急→西鉄柳川11:49、780円。次は11:23→12:19、11:53→12:49", CHECKED),
    ("太宰府→柳川 土曜", q("太宰府", "西鉄柳川", D2, "10:50"), "平日と同じ（10:53→11:49、11:23→12:19）", CHECKED),
    ("天神→柳川 平日", q("西鉄福岡", "西鉄柳川", D1, "08:50"), "9:00発の特急→9:49、9:30発の特急→10:19、960円（乗り換えなし）", CHECKED),
    ("天神→柳川 土曜", q("西鉄福岡", "西鉄柳川", D2, "08:50"), "平日と同じ（9:00→9:49、9:30→10:19）", CHECKED),
    ("柳川→太宰府 平日・土曜", q("西鉄柳川", "太宰府", D1, "14:10"), "14:35発の特急→西鉄二日市15:08着・15:20発→太宰府15:26、780円。次は15:05→15:56、15:35→16:26（土曜も同じ）", CHECKED),
    ("柳川→天神 夕方 平日・土曜", q("西鉄柳川", "西鉄福岡", D1, "16:35"), "16:35発の特急→西鉄福岡17:25、17:05→17:55、17:35→18:27（土曜は18:25）、960円", CHECKED),
    ("太宰府→天神 夕方 平日", q("太宰府", "西鉄福岡", D1, "17:45"), "17:49→二日市で急行に乗り換え→西鉄福岡18:18、18:01→18:38、480円", CHECKED),
    ("太宰府→天神 夕方 土曜", q("太宰府", "西鉄福岡", D2, "17:45"), "17:50→18:25、18:03→18:37", CHECKED),
    ("太宰府→天神 夜", q("太宰府", "西鉄福岡", D1, "22:20"), "平日 22:24→23:03、22:51→23:18。土曜 22:24→23:03、23:05→23:41", CHECKED),
    ("柳川→天神 夜", q("西鉄柳川", "西鉄福岡", D1, "21:30"), "21:35→22:25（土曜22:26）、22:05→23:03、22:42→23:41", CHECKED),
    ("博多→西鉄福岡（天神）", q("博多", "西鉄福岡", D1, "09:00"), "地下鉄七隈線 博多9:03→天神南9:07、歩いて西鉄福岡9:12、210円", CHECKED),
    ("太宰府→城戸南蔵院前（篠栗）", q("太宰府", "城戸南蔵院前", D1, "10:50"), "10:53→西鉄紫で降りて歩きJR二日市11:17発→博多11:31着・11:51発の快速→城戸南蔵院前12:17、1,000円（土曜も同じ）。帰りは城戸南蔵院前15:35→博多16:00ほか", CHECKED),
    ("太宰府・柳川観光きっぷ（デジタル券 my route）", U["kippu"], "電車の乗車券とクーポン（川下り乗船を含む）。購入日を含め30日間、利用開始日を含め2日間。福岡（天神）または薬院から乗り始める。太宰府→柳川、柳川→太宰府のどちらの順でも可。太宰府・柳川から天神（薬院）に一度戻ると終了。途中下車は天神・薬院・太宰府・柳川だけ。QRコードは有人改札のリーダーへ。川下りは柳川観光開発の松月乗船場のみ、受付終了15:00。12/1〜2月末ごろは晴れればこたつ船。帰りは無料シャトルバス・路線バス・タクシー", CHECKED),
    ("太宰府・柳川観光きっぷ（Paymul ブラウザ版）", U["kippu_paymul"], "アプリのインストール不要、ブラウザから購入。携帯電話番号またはメールアドレスで登録", CHECKED),
    ("太宰府・柳川観光きっぷ（西鉄のお得きっぷのページ）", U["kippu_detail"], "発売金額（福岡（天神）・薬院から）大人：デジタル券3,620円、紙乗車券3,730円。紙は福岡（天神）駅・薬院駅で発売、発券に時間がかかることあり。Paymul はメールアドレスで登録でき、どの国の人でも購入可。太宰府のクーポン：宝物殿・菅公歴史館が団体料金、柳川のクーポン：北原白秋生家50円引き、六騎100円引き、西鉄タクシー50円引き など", CHECKED),
    ("柳川観光開発（松月乗船場）", U["ykk"], "西鉄柳川駅から徒歩5分、三柱神社の欄干橋のたもと。受付9:30〜15:00、年中無休。乗合船は9:40〜15:10に30分ごと（受付は出発10分前まで）、松月→御花の片道約60分・約3km。大人2,200円（時期により変動）。予約なしでも乗れるが事前予約をすすめる。12〜2月はこたつ（雨の日は椅子の舟のことも）。2月中旬の水落ち（約10日）は40分の周遊コース・大人1,700円。夏季特別ダイヤ（2026年は7/1〜9/15）：午前8:10〜10:40・午後15:40〜19:40。終点（本城町観光駐車場）から西鉄柳川駅へのシャトルバス 12:00・12:30・13:00・14:00・14:30・15:00・15:30・16:00・16:30。御花前からタクシー約1,300円、路線バス220円", CHECKED),
    ("柳川観光開発 よくある質問", U["ykk_faq"], "乗合船（大人2,200円）は9:40〜15:10に30分おき、予約なしで乗れる。少しの雨ならポンチョ、大雨は運航見合わせのことも（きっぷは払い戻しなし）。飲み物・お菓子は持ち込み可。柳川駅の改札を出て右の川下り案内所へ", CHECKED),
    ("柳川観光開発 年末年始（2026-11-27）", U["ykk_yearend"], "2026/12/31〜2027/1/1は受付9:30〜13:00（最終便13:10）、シャトルバスは14:30発まで", CHECKED),
    ("うなぎ処 六騎（柳川観光開発）", U["rokkyu"], "沖端町28。平日11:30〜14:30（OS14:00）、土日祝11:30〜15:30（OS15:00）、不定休。鰻めし（せいろ蒸し）3,500円、上4,200円", CHECKED),
    ("元祖本吉屋 店舗", U["moto"], "本店（旭町69）10:30〜19:30（LO19:00）・月曜休み・クレジットカード可。沖端店（沖端町12）11:00〜15:00（LO14:30）・月曜休み。岩田屋店（天神）10:00〜20:00", CHECKED),
    ("元祖本吉屋 おしながき", U["moto_menu"], "せいろ蒸し（きも吸・香物付）4,800円", CHECKED),
    ("柳川藩主立花邸 御花 ご見学", U["ohana"], "10:00〜16:00。入園料 一般1,200円（松濤園・大広間・立花家史料館）。休館日は各月の営業のお知らせで", CHECKED),
    ("御花 12月営業のお知らせ（2026-11-27）", U["ohana_dec"], "見学10:00〜16:00（12/31は15:00まで）、2027/1/1・1/2は全館休館。大広間貸切営業日（12月）：4・5・6・12・13・19・20・27日。対月館のランチ11:30〜15:00（ラストイン14:00）、うなぎのせいろ蒸し、入館チケットが必要", CHECKED),
    ("北原白秋生家・記念館", U["hakushu"], "沖端町55-1。9:00〜17:00（入館16:30まで）。休館12/29〜1/3。大人1,000円（2026年4月1日から）", CHECKED),
    ("太宰府天満宮 参拝時間", U["tm_top"], "開門：春分の日から6:00、秋分の日から6:30。閉門：4〜5月・9〜11月19:00、6〜8月19:30、12〜3月18:30。臨時参拝時間の案内は2026-11-29の時点でなし", CHECKED),
    ("太宰府天満宮 境内案内", U["tm_keidai"], "心字池の三つの橋は過去・現在・未来。飛梅は御本殿に向かって右。大樟は樹齢1,500年超。天開稲荷社は九州最古のお稲荷さん。仮殿（藤本壮介の設計）は解体中", CHECKED),
    ("太宰府天満宮 御本殿正面参拝の再開（2026-09-19）", U["tm_honden"], "約3年半ぶりに御本殿正面での参拝を再開（令和の大改修のため令和5年春から正面での参拝を控えていた）", CHECKED),
    ("太宰府天満宮 宝物殿", U["tm_art"], "9:00〜16:30（入館16:00まで）、月曜休館（祝日・振替休日は開館）、一般500円。展覧会「美を競う花鳥画」2026/8/7〜12/13", CHECKED),
    ("九州国立博物館 開館時間・観覧料", U["kyuhaku"], "9:30〜17:00（入館16:30まで）、特別展の期間の土曜は19:00まで。休館日：月曜（祝日・振替休日なら翌日）、年末。文化交流展（平常展）一般700円。特別展「卑弥呼の鏡」10/31〜2027/1/11 一般2,000円（平常展も見られる）。太宰府天満宮との共通チケット（宝物殿・菅公歴史館・文化交流展）1,000円", CHECKED),
    ("スターバックス 太宰府天満宮表参道店", U["sbx"], "宰府3-2-43。8:00〜20:00、不定休。隈研吾の設計、木組みの店内", CHECKED),
    ("かさの家（梅ヶ枝餅）", U["kasanoya"], "宰府2-7-24（参道）。9:00〜18:00、年中無休", CHECKED),
    ("かさの家 梅ヶ枝餅", U["kasanoya_mochi"], "梅ヶ枝餅 五個入650円・十個入1,300円（税込み）。毎月25日は「天神さまの日」", CHECKED),
    ("nimoca 全国相互利用", U["nimoca"], "nimoca1枚で Kitaca・PASMO・Suica・manaca・TOICA・PiTaPa・ICOCA・はやかけん・SUGOCA の各エリアの鉄道・バスに乗れる（全国相互利用）", CHECKED),
    ("さげもんめぐり（柳川市観光協会）", U["sagemon"], "第33回 柳川雛祭りさげもんめぐり 2027年2月11日〜4月3日", CHECKED),
    ("ひらお 営業時間", U["hirao"], "天神アクロス店 10:30〜20:00（オーダーストップ20:00、20:30閉店）", CHECKED),
    ("ひらお 店舗", U["hirao_shop"], "天神アクロス店：中央区天神1-1-1 アクロス福岡 地下2階", CHECKED),
    ("福岡市 屋台のQ&A", U["yatai"], "屋台は料金を見やすい場所に表示する決まり（時価の表示は不可）。お通しや注文のしくみは事前に確認して", CHECKED),
    ("南蔵院 ご参拝に際して", U["nanzoin"], "露出の多い服装、刺青・タトゥーの露出は不可。肩・お腹・ひざ上の出る服は入れない（12歳以下は除く）。撮影は許可場所だけ、自撮り棒・三脚不可、歩きながらの飲食不可", CHECKED),
    ("南蔵院 境内地図", U["nanzoin_map"], "釈迦涅槃像 全長41m、体内の参拝は500円（受付9:30〜16:00）。城戸南蔵院前駅から涅槃像まで約10分。駅や周りにコインロッカーなし", CHECKED),
]]

NT = link("timetable", "西鉄 時刻・運賃検索", "Nishitetsu timetables", "https://www.nishitetsu.jp/", "https://www.nishitetsu.jp/en/")

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_YEAREND = notice(
    "年末年始は時間が変わります", "Hours change over New Year",
    "正月三が日は太宰府天満宮への初詣でとても混み、電車も参道も込み合います。大晦日と正月の参拝時間は、神社の「臨時参拝時間」のお知らせで確かめてください（2026年11月29日の時点では未発表）。九州国立博物館は年末が休館。柳川の川下りは12月31日・1月1日は13:10発が最終（シャトルバスは14:30まで）、御花は12月31日は15:00まで・1月1日と2日は休み、北原白秋生家は12月29日〜1月3日が休みです。",
    "Over the first three days of January, crowds come to Dazaifu Tenmangu for New Year prayers and the trains and the approach street get very busy. Check the shrine’s notice for New Year’s Eve and New Year hours (not yet announced as of 29 November 2026). The Kyushu National Museum closes at the end of the year. In Yanagawa, the last boat on 31 December and 1 January is at 13:10 (shuttle bus until 14:30); Ohana closes at 15:00 on 31 December and all day on 1–2 January; the Kitahara Hakushu house closes 29 December–3 January.",
    U["ykk_yearend"], start="2026-12-15", to="2027-01-07")
N_MIZUOCHI = notice(
    "2月中旬の「水落ち」の間は、舟が御花まで行きません", "During the mid-February drain, boats don’t reach Ohana",
    "掘割の水を抜く「水落ち」（例年2月中旬の約10日間）の間は、松月乗船場から出て松月に戻る約40分の周遊コースになります（大人1,700円）。御花へは、柳川駅から路線バスかタクシーで。2027年の日程は柳川観光開発のサイトで確かめてください。",
    "While the canals are drained (about ten days in mid-February), the boats run a 40-minute loop that starts and ends at Shogetsu (¥1,700 for adults). Take a bus or taxi from Yanagawa Station to Ohana. Check the 2027 dates on the boat company’s website.",
    U["ykk"], start="2027-01-20", to="2027-02-28")
N_SUMMER = notice(
    "夏は川下りの時刻が変わることがあります", "Summer boat times may change",
    "2026年は7月1日〜9月15日が夏の特別ダイヤで、舟が出たのは午前8:10〜10:40と午後15:40〜19:40だけでした（昼の時間は運休）。2027年の夏のダイヤは柳川観光開発のサイトで確かめて、柳川に着く時刻を合わせてください。",
    "In 2026 a special summer timetable ran from 1 July to 15 September, with boats only 8:10–10:40 and 15:40–19:40 (none in the middle of the day). Check the boat company’s website for summer 2027 and time your arrival in Yanagawa to match.",
    U["ykk"], start="2027-05-20", to="2027-09-30")
N_SAGEMON = notice(
    "2月11日〜4月3日は「さげもんめぐり」", "Sagemon season, 11 February – 3 April",
    "柳川のひな祭りの飾り「さげもん」を、町のあちこちで見られる期間です（2027年は2月11日〜4月3日、柳川市観光協会）。週末は川下りも混みやすいので、舟は予約しておくと安心です。",
    "Yanagawa’s hanging Hina-doll decorations, sagemon, are shown around town (11 February – 3 April in 2027, according to the Yanagawa tourism association). Boats get busier on weekends, so a booking helps.",
    U["sagemon"], start="2027-01-20", to="2027-04-03")
N_OHANA_DEC = notice(
    "12月は大広間が見られない日があります", "Some December days without the great hall",
    "2026年12月4・5・6・12・13・19・20・27日は、御花の大広間が貸し切りです（御花の12月のお知らせ）。松濤園と立花家史料館は見られます。",
    "On 4, 5, 6, 12, 13, 19, 20 and 27 December 2026, Ohana’s great hall is booked for private use (Ohana’s December notice). The Shotoen garden and the Tachibana museum are open.",
    U["ohana_dec"], to="2026-12-27")
N_KYUHAKU_MON = notice(
    "九州国立博物館は月曜休み", "The Kyushu National Museum is closed on Mondays",
    "祝日・振替休日の月曜は開いて、次の日が休みです。年末にも休館があります。休みの日は「選んで回る」で博物館を外すと、ほかの時間がのびます。",
    "When Monday is a public holiday it opens and closes the next day instead. It also closes at the end of the year. On closing days, untick the museum under “Choose stops” and the rest of the day gets more time.",
    U["kyuhaku"])

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    tenjin=dict(
        name=T("西鉄福岡（天神）駅", "Nishitetsu Fukuoka (Tenjin) Station"), kind=T("駅（スタート）", "Station (start)"),
        blurb=T("太宰府も柳川も、ここから西鉄電車で。電車と川下りがセットの「太宰府・柳川観光きっぷ」もここから使い始めます。",
                "Both Dazaifu and Yanagawa are on the Nishitetsu line from here. The Dazaifu & Yanagawa sightseeing ticket, with trains and the canal boat, starts here too."),
        lat=33.58925, lng=130.39942,
        body=T("・博多駅のあたりからは、地下鉄七隈線で天神南まで4分、歩いて5分ほどで西鉄福岡（天神）駅の改札です（210円）。\n"
               "・ふつうに乗るときの運賃（交通系ICカード）は、天神→太宰府480円、太宰府→柳川780円、柳川→天神960円。nimoca のほか、Suica・ICOCA・SUGOCA など全国で使える交通系ICカードで乗れます。\n\n"
               "「太宰府・柳川観光きっぷ」（西鉄）：天神→太宰府→柳川→天神の電車と、柳川の川下り（柳川観光開発の松月乗船場）の乗船券、割引のクーポンがセット。大人はデジタル券3,620円、紙の券3,730円です。\n"
               "・柳川が先でも太宰府が先でも使えます。使い始めた日から2日間有効。\n"
               "・改札を出られるのは天神（薬院）・太宰府・西鉄柳川の駅だけ。途中で天神に戻ると、そこで終わりです。\n"
               "・デジタル券は、アプリの要らないブラウザ版「Paymul」なら、メールアドレスで登録して外国の人も買えます（クレジットカード）。改札は駅員のいる改札で、QRコードをかざします。紙の券は天神駅・薬院駅の窓口で（発券に時間がかかることがあります）。\n"
               "・川下りの受付は15:00までです。",
               "• From around Hakata Station, take the Nanakuma subway line 4 minutes to Tenjin-minami and walk about 5 minutes to the Nishitetsu Fukuoka (Tenjin) gates (¥210).\n"
               "• Regular fares (IC card): Tenjin → Dazaifu ¥480, Dazaifu → Yanagawa ¥780, Yanagawa → Tenjin ¥960. Besides nimoca, any of Japan’s nationwide transit IC cards (Suica, ICOCA, SUGOCA and so on) works.\n\n"
               "The Dazaifu & Yanagawa Sightseeing Ticket (Nishitetsu) bundles the train from Tenjin to Dazaifu, on to Yanagawa and back, the canal boat ride (Yanagawa Kanko Kaihatsu, Shogetsu landing) and discount coupons. Adults pay ¥3,620 for the digital ticket or ¥3,730 for the paper one.\n"
               "• It works in either order, Yanagawa or Dazaifu first, and is valid for 2 days from first use.\n"
               "• You can only leave the gates at Tenjin (or Yakuin), Dazaifu and Nishitetsu-Yanagawa. Once you come back to Tenjin, the ticket is finished.\n"
               "• The browser version, Paymul, needs no app; you register with an email address, so visitors from any country can buy it (credit card). Use a staffed gate and hold the QR code to the reader. Paper tickets are sold at the Tenjin and Yakuin station windows (issuing can take a while).\n"
               "• Boat check-in closes at 15:00."),
        gmaps=[gm("西鉄福岡（天神）駅", "Nishitetsu Fukuoka (Tenjin) Station", 33.58925, 130.39942, "西鉄福岡（天神）駅")],
        links=[NT, link("official", "太宰府・柳川観光きっぷ（内容と値段）", "Dazaifu & Yanagawa Sightseeing Ticket (Japanese)", U["kippu_detail"]),
               link("official", "ブラウザ版 Paymul の買い方", "Buying the Paymul browser ticket (Japanese)", U["kippu_paymul"])],
        rows=[row("fee", "観光きっぷ 大人 デジタル3,620円・紙3,730円。ふつうの運賃は天神→太宰府480円、太宰府→柳川780円、柳川→天神960円", "Sightseeing ticket (adult): digital ¥3,620, paper ¥3,730. Regular fares: Tenjin → Dazaifu ¥480, Dazaifu → Yanagawa ¥780, Yanagawa → Tenjin ¥960")],
        tip=T("時刻と運賃は乗換案内で2026年12月3日（木）・5日（土）のダイヤを、観光きっぷは西鉄の公式サイトで確認しました。ダイヤ改正のあとは時刻が変わることがあります。",
              "Times and fares from a route planner for 3 and 5 December 2026; the sightseeing ticket from Nishitetsu’s website. Times can change after a timetable revision.")),

    sando=dict(
        name=T("太宰府駅と天満宮の参道", "Dazaifu Station and the shrine approach"), kind=T("駅・参道", "Station and approach street"),
        blurb=T("駅前から鳥居をくぐって天満宮まで、歩いて5分ほどの参道。焼きたての梅ヶ枝餅（うめがえもち）と、木を組んだスターバックスがあります。",
                "From the station, a five-minute walk under stone torii to the shrine, past shops grilling umegae-mochi and a Starbucks built of interlocking timber."),
        lat=33.51960, lng=130.53300,
        body=T("・梅ヶ枝餅は、あんこを包んだもちを型で焼いたお菓子。参道のあちこちの店先で焼いています。かさの家（9:00〜18:00、年中無休）では5個入り650円です。毎月25日は「天神さまの日」で、天満宮で例祭があります。\n"
               "・スターバックスの太宰府天満宮表参道店（8:00〜20:00）は、建築家の隈研吾が設計した店。細い木を組んだ天井と壁が奥まで続きます。朝早く来た日は、ここで朝ごはんにできます。\n"
               "・食べ歩きをしながら、境内に入る前に食べ終えておくと、手を合わせるときに困りません。",
               "• Umegae-mochi are rice cakes filled with sweet bean paste and grilled in a mould; shops all along the street make them. At Kasanoya (9:00–18:00, open every day) a box of five is ¥650. The 25th of every month is the shrine’s monthly festival day.\n"
               "• The Starbucks on the approach (8:00–20:00) was designed by Kuma Kengo; thin timber sticks lock together across the ceiling and walls all the way to the back. On an early morning, it is a good place for breakfast.\n"
               "• Finish your snack before you enter the shrine grounds, so your hands are free for praying."),
        gmaps=[gm("西鉄太宰府駅", "Nishitetsu Dazaifu Station", 33.51849, 130.53116, "西鉄太宰府駅"),
               gm("スターバックス 太宰府天満宮表参道店", "Starbucks Dazaifu Tenmangu Omotesando", 33.51973, 130.53337, "スターバックス 太宰府天満宮表参道店"),
               gm("かさの家", "Kasanoya", 33.51940, 130.53349, "かさの家 太宰府")],
        links=[link("official", "スターバックス 太宰府天満宮表参道店", "Starbucks Dazaifu Tenmangu Omotesando (Japanese)", U["sbx"]),
               link("official", "かさの家（梅ヶ枝餅）", "Kasanoya (Japanese)", U["kasanoya"])],
        rows=[row("hours", "スターバックス 8:00〜20:00（不定休）、かさの家 9:00〜18:00（年中無休）", "Starbucks 8:00–20:00 (occasional closures), Kasanoya 9:00–18:00 (open daily)")],
        tip=T("スターバックスとかさの家の時間は、それぞれの公式サイトで確認しました。",
              "Starbucks and Kasanoya hours from their own websites.")),

    tenmangu=dict(
        name=T("太宰府天満宮（だざいふてんまんぐう）", "Dazaifu Tenmangu Shrine"), kind=T("神社", "Shrine"),
        blurb=T("学問の神様・菅原道真（すがわらのみちざね）のお墓の上に建つ天満宮。2026年9月、大改修を終えた御本殿の正面でのお参りが3年半ぶりに戻りました。",
                "The shrine stands over the grave of Sugawara no Michizane, revered as the god of learning. In September 2026, after a major restoration, people could pray in front of the main hall again for the first time in three and a half years."),
        lat=33.52147, lng=130.53490,
        body=T("・参道の鳥居をくぐり、心字池（しんじいけ）にかかる3つの太鼓橋を渡って、楼門（ろうもん）から御本殿へ。3つの橋は、過去・現在・未来を表しています。御本殿の前に3年間建っていた仮殿（藤本壮介の設計）は、2026年11月の時点で解体の工事中です。\n"
               "・御本殿の右前の梅が、京都から一夜で飛んできたという「飛梅（とびうめ）」。境内には約200種6,000本の梅があり、樹齢1,500年を超える大樟（おおくす）も立っています。\n"
               "・御本殿の裏から坂と石段を上がると、赤い鳥居が続く天開稲荷社（てんかいいなりしゃ）。九州でいちばん古いお稲荷さんといわれます。森の中で、人は多くありません。\n"
               "・宝物殿（9:00〜16:30、入館16:00まで、月曜休み、500円）は、九州国立博物館の平常展との共通券（1,000円）もあります。\n"
               "・参拝時間：開門は春分の日から6:00、秋分の日から6:30。閉門は12〜3月18:30、4〜5月と9〜11月19:00、6〜8月19:30。",
               "• Walk under the torii, over the three arched bridges across Shinji Pond, and through the two-storey Romon gate to the main hall. The three bridges stand for past, present and future. The temporary hall designed by Fujimoto Sou, which stood in front of the main hall for three years, was being dismantled as of November 2026.\n"
               "• The plum tree at the front right of the main hall is Tobiume, said to have flown here from Kyoto in a single night. About 6,000 plum trees of some 200 kinds grow in the grounds, along with a camphor tree more than 1,500 years old.\n"
               "• Behind the main hall, a slope and stone steps lead up to Tenkai Inari, said to be the oldest Inari shrine in Kyushu, its red torii set among the trees. Not many people go up.\n"
               "• The Treasure Hall (9:00–16:30, last entry 16:00, closed Mondays, ¥500) has a ¥1,000 combined ticket with the Kyushu National Museum’s collection galleries.\n"
               "• Gate hours: opens 6:00 from the spring equinox and 6:30 from the autumn equinox. Closes 18:30 (Dec–Mar), 19:00 (Apr–May, Sep–Nov), 19:30 (Jun–Aug)."),
        gmaps=[gm("太宰府天満宮", "Dazaifu Tenmangu", 33.52147, 130.53490, "太宰府天満宮")],
        links=[link("official", "太宰府天満宮", "Dazaifu Tenmangu (official)", U["tm_top"], U["tm_en"]),
               link("official", "御本殿正面参拝の再開（2026年9月19日）", "Front of the main hall reopened, 19 Sep 2026 (Japanese)", U["tm_honden"])],
        rows=[row("hours", "開門6:30（春分の日からは6:00）、閉門18:30（12〜3月）", "Gates 6:30–18:30 in Dec–Mar (6:00 from the spring equinox)"),
              row("fee", "お参りは無料。宝物殿500円（月曜休み）", "Free to visit. Treasure Hall ¥500 (closed Mondays)")],
        tip=T("参拝時間と宝物殿は太宰府天満宮の公式サイトで確認しました（臨時の参拝時間の案内は、2026年11月29日の時点でありません）。",
              "Hours and the Treasure Hall from the shrine’s website (no special opening hours were posted as of 29 Nov 2026).")),

    kyuhaku=dict(
        name=T("九州国立博物館（きゅうしゅうこくりつはくぶつかん）", "Kyushu National Museum"), kind=T("博物館", "Museum"),
        caution=T("月曜休館（祝日なら翌日）。入館は16:30まで", "Closed Mondays (Tuesday after a holiday). Last entry 16:30"),
        blurb=T("天満宮の裏の山に建つ、波打つガラスの大きな博物館。日本とアジアの行き来の歴史を、4階の平常展でたどれます。",
                "A huge building with a wave-shaped glass front in the hills behind the shrine. The fourth-floor galleries trace Japan’s long contact with the rest of Asia."),
        lat=33.51821, lng=130.53846,
        body=T("・天満宮の境内の東の端から、エスカレーターと動く歩道の「虹のトンネル」で入口まで上がれます。\n"
               "・文化交流展（平常展）は一般700円、18歳未満と70歳以上は無料。2026年10月31日〜2027年1月11日は特別展「卑弥呼の鏡」（一般2,000円、平常展も見られます）。\n"
               "・1時間あれば、4階の平常展の主なところを回れます。雨の日の過ごし方にもなります。",
               "• From the east edge of the shrine grounds, an escalator and the ‘Rainbow Tunnel’ moving walkway take you up to the entrance.\n"
               "• The cultural exchange galleries cost ¥700 for adults; under 18 and over 70 are free. From 31 October 2026 to 11 January 2027 there is a special exhibition on ancient bronze mirrors (¥2,000, which also covers the regular galleries).\n"
               "• An hour is enough for the highlights on the fourth floor. A good plan for a rainy day, too."),
        gmaps=[gm("九州国立博物館", "Kyushu National Museum", 33.51821, 130.53846, "九州国立博物館")],
        links=[link("official", "九州国立博物館（開館時間・観覧料）", "Kyushu National Museum (hours and fees)", U["kyuhaku"], U["kyuhaku_en"])],
        rows=[row("hours", "9:30〜17:00（入館16:30まで）", "9:30–17:00 (last entry 16:30)"),
              row("closed", "月曜（祝日・振替休日なら翌日）、年末", "Mondays (the next day after a public holiday), end of the year"),
              row("fee", "文化交流展 一般700円。特別展「卑弥呼の鏡」一般2,000円", "Collection galleries ¥700. Special exhibition ¥2,000", until="2027-01-11"),
              row("fee", "文化交流展 一般700円", "Collection galleries ¥700", start="2027-01-12")],
        tip=T("時間・休館日・観覧料は九州国立博物館の公式サイトで確認しました。年末の休館日は年間スケジュールで確かめてください。",
              "Hours, closing days and fees from the museum’s website. Check its yearly calendar for the year-end closure.")),

    yanagawa=dict(
        name=T("西鉄柳川（やながわ）駅", "Nishitetsu Yanagawa Station"), kind=T("駅", "Station"),
        blurb=T("改札を出てすぐ右に、川下りの案内所があります。松月乗船場までは歩いて5分ほど、送迎のバスもあります。",
                "The boat ride desk is just to the right of the ticket gates. The Shogetsu landing is about five minutes on foot, and a pickup bus runs too."),
        lat=33.16518, lng=130.41923,
        body=T("・観光きっぷの人も、そうでない人も、まず2階の改札を出て右の「川下り案内所」へ。松月乗船場までの道を教えてくれて、送迎のバスにも案内してくれます。\n"
               "・柳川は、町じゅうに掘割（ほりわり）と呼ばれる水路がめぐる、水の町です。\n"
               "・天神へ帰る特急は、夕方は30分ごと（16:35・17:05・17:35発など、所要約50分）。夜は22:42発まであります。",
               "• Ticket holder or not, go out of the gates (2nd floor) and right to the boat ride desk. They will point you to the Shogetsu landing or put you on the pickup bus.\n"
               "• Yanagawa is a town of water, laced with canals called horiwari.\n"
               "• Limited expresses back to Tenjin leave every 30 minutes in the evening (16:35, 17:05, 17:35 …, about 50 minutes). The last ones run until 22:42."),
        gmaps=[gm("西鉄柳川駅", "Nishitetsu Yanagawa Station", 33.16518, 130.41923, "西鉄柳川駅")],
        links=[NT, link("info", "柳川市観光協会", "Yanagawa tourism association", U["ynet"])],
        rows=[row("train", "天神へ 16:35→17:25、17:05→17:55、17:35→18:27（土曜18:25）", "To Tenjin: 16:35 → 17:25, 17:05 → 17:55, 17:35 → 18:27 (Sat 18:25)")],
        tip=T("時刻は乗換案内（2026年12月3日・5日）、案内所のことは柳川観光開発の公式サイトで確認しました。",
              "Times from a route planner (3 and 5 Dec 2026); the boat desk from the boat company’s website.")),

    kawakudari=dict(
        name=T("柳川の川下り（松月乗船場→御花）", "Yanagawa canal boat ride (Shogetsu → Ohana)"), kind=T("舟", "Boat ride"),
        caution=T("受付は15:00まで（最終便15:10）。大雨の日は運休のことも", "Check-in until 15:00 (last boat 15:10). Can stop in heavy rain"),
        blurb=T("船頭さんが竿1本で押す「どんこ舟」で、柳と石垣の掘割を約60分。低い橋の下では、みんなで頭を下げてくぐります。",
                "About an hour in a flat donko boat, pushed along by a boatman with a single pole, between willows and stone banks. Everyone ducks under the low bridges."),
        lat=33.16704, lng=130.41533,
        body=T("・松月乗船場は、三柱神社（みはしらじんじゃ）の朱色の欄干橋のたもと。舟は9:40〜15:10に30分ごとに出ます（受付は出発の10分前まで）。\n"
               "・大人2,200円（時期によって変わることがあります）。観光きっぷの人は、きっぷで乗れます。予約なしでも乗れますが、週末や花の時期は予約しておくと待ち時間が短くなります（公式サイトに英語のページあり）。\n"
               "・12月〜2月は、舟にこたつが入ります（雨の日は椅子の舟のことも）。少しの雨ならポンチョを貸してくれます。日差しの強い日は笠（100円）も。\n"
               "・飲み物とお菓子は持ち込めます。船頭さんは、北原白秋の詩の舟唄を歌いながら進みます。\n"
               "・終点は御花の近く。そこから西鉄柳川駅まで無料のシャトルバスがあります（12:00・12:30・13:00・14:00・14:30・15:00・15:30・16:00・16:30発、どの便に乗ってもよい）。御花前からは路線バス220円、タクシー約1,300円。\n"
               "・2月中旬の約10日間（水落ち）は、御花まで行かない40分のコースになります。",
               "• The Shogetsu landing is at the foot of the vermilion bridge of Mihashira Shrine. Boats leave every 30 minutes from 9:40 to 15:10 (check in 10 minutes before).\n"
               "• Adults ¥2,200 (the price can change by season); the sightseeing ticket covers it. You can turn up without a booking, but on weekends and in flower seasons a booking cuts the wait (the website has an English page).\n"
               "• From December to February the boats carry a kotatsu, a heated table with a quilt (on rainy days you may get a boat with seats instead). In light rain they lend you a poncho, and in strong sun a straw hat (¥100).\n"
               "• Drinks and snacks are fine on board. Along the way the boatman sings boat songs set to Kitahara Hakushu’s poems.\n"
               "• The ride ends near Ohana. A free shuttle bus runs from there to Nishitetsu Yanagawa Station (12:00, 12:30, 13:00, 14:00, 14:30, 15:00, 15:30, 16:00, 16:30; any departure). From the Ohana-mae stop, a local bus is ¥220 and a taxi about ¥1,300.\n"
               "• For about ten days in mid-February, while the canals are drained, the boats run a 40-minute loop that does not reach Ohana."),
        gmaps=[gm("松月乗船場（柳川観光開発）", "Shogetsu boat landing", 33.16704, 130.41533, "松月乗船場 柳川観光開発"),
               gm("本城町観光駐車場（シャトルバスの乗り場）", "Honjomachi car park (shuttle bus stop)", 33.16038, 130.39877, "柳川市営本城町観光駐車場")],
        links=[link("official", "柳川観光開発（時刻・料金・シャトルバス）", "Yanagawa Kanko Kaihatsu (times, fares, shuttle)", U["ykk"], U["ykk_en"]),
               link("official", "川下りの予約", "Boat booking (Japanese)", U["ykk_book"])],
        rows=[row("hours", "受付9:30〜15:00、舟は9:40〜15:10に30分ごと（年中無休）", "Check-in 9:30–15:00; boats every 30 min, 9:40–15:10 (daily)"),
              row("fee", "大人2,200円（観光きっぷで乗れます）", "Adults ¥2,200 (included in the sightseeing ticket)"),
              row("bus", "終点から柳川駅へ無料シャトルバス 12:00〜16:30", "Free shuttle from the end point to Yanagawa Station, 12:00–16:30")],
        tip=T("時刻・料金・シャトルバスは柳川観光開発の公式サイトとよくある質問で確認しました。",
              "Times, fares and the shuttle from the boat company’s website and FAQ.")),

    unagi=dict(
        name=T("うなぎのせいろ蒸し（沖端）", "Steamed eel, seiro-mushi (Okinohata)"), kind=T("お昼", "Lunch"),
        blurb=T("たれをまぶしたご飯にうなぎの蒲焼と錦糸卵をのせて、せいろで蒸した柳川の食べ方。舟を降りた沖端（おきのはた）に店が集まっています。",
                "Rice tossed in eel sauce, topped with grilled eel and shredded egg and steamed in a wooden box: Yanagawa’s way with eel. The restaurants cluster in Okinohata, where the boats land."),
        lat=33.15843, lng=130.39580,
        body=T("舟の終点から歩いて行ける店（どれも公式サイトで時間を確かめた店です）：\n"
               "・うなぎ処 六騎（ろっきゅ）：川下りの柳川観光開発の店。平日11:30〜14:30（注文14:00まで）、土日祝11:30〜15:30（注文15:00まで）、不定休。せいろ蒸し3,500円。観光きっぷのクーポンで100円引き。\n"
               "・元祖本吉屋（もとよしや）沖端店：11:00〜15:00（注文14:30まで）、月曜休み。\n"
               "・元祖本吉屋 本店（旭町）：10:30〜19:30（注文19:00まで）、月曜休み、カード可。せいろ蒸し4,800円。駅寄りにあり、夕方まで開いています。\n"
               "・御花の中の対月館：11:30〜15:00（入店14:00まで）、御花の入園券が要ります。\n"
               "お昼どきの土日は待つことがあります。せいろは熱いので、ふたを開けたら少し置いてから。",
               "Places within walking distance of the boat landing (hours checked on each restaurant’s own website):\n"
               "• Rokkyu, run by the boat company: weekdays 11:30–14:30 (last order 14:00), weekends and holidays 11:30–15:30 (last order 15:00), irregular closing days. Seiro-mushi ¥3,500; ¥100 off with the sightseeing ticket coupon.\n"
               "• Ganso Motoyoshiya, Okinohata branch: 11:00–15:00 (last order 14:30), closed Mondays.\n"
               "• Ganso Motoyoshiya main shop (Asahimachi): 10:30–19:30 (last order 19:00), closed Mondays, cards accepted. Seiro-mushi ¥4,800. It is nearer the station and open into the evening.\n"
               "• Taigetsukan inside Ohana: 11:30–15:00 (last entry 14:00); you need an Ohana ticket.\n"
               "Expect a wait at weekend lunchtimes. The box comes out very hot, so give it a minute after you lift the lid."),
        gmaps=[gm("うなぎ処 六騎", "Rokkyu", 33.15843, 130.39580, "うなぎ処 六騎 柳川 沖端町"),
               gm("元祖本吉屋 沖端店", "Ganso Motoyoshiya (Okinohata)", 33.15845, 130.39703, "元祖本吉屋 沖端店"),
               gm("元祖本吉屋 本店", "Ganso Motoyoshiya (main shop)", 33.16796, 130.41104, "元祖本吉屋 本店")],
        links=[link("official", "うなぎ処 六騎", "Rokkyu (Japanese)", U["rokkyu"]),
               link("official", "元祖本吉屋（店舗と時間）", "Ganso Motoyoshiya (shops and hours)", U["moto"], U["moto_en"])],
        rows=[row("hours", "六騎 11:30〜（平日は注文14:00まで）、本吉屋 沖端店 11:00〜15:00（月曜休み）", "Rokkyu from 11:30 (weekday last order 14:00); Motoyoshiya Okinohata 11:00–15:00 (closed Mon)"),
              row("fee", "せいろ蒸し 六騎3,500円、本吉屋4,800円", "Seiro-mushi: Rokkyu ¥3,500, Motoyoshiya ¥4,800")],
        tip=T("時間と値段は、柳川観光開発（六騎）と元祖本吉屋の公式サイト、御花の12月のお知らせで確認しました。",
              "Hours and prices from the websites of the boat company (Rokkyu), Ganso Motoyoshiya and Ohana’s December notice.")),

    ohana=dict(
        name=T("柳川藩主立花邸 御花（おはな）", "Ohana, the Tachibana lords’ residence"), kind=T("大名屋敷と庭園", "Daimyo residence and garden"),
        blurb=T("柳川藩の殿さまだった立花家の屋敷。池に松の島を浮かべた庭「松濤園（しょうとうえん）」を、大広間の畳から眺めます。",
                "The residence of the Tachibana family, lords of Yanagawa. From the tatami of the great hall you look out over Shotoen, a pond garden of pine-covered islets."),
        lat=33.15801, lng=130.39825,
        body=T("・入園料1,200円で、松濤園、大広間、明治の洋館（西洋館）、立花家史料館を見られます。10:00〜16:00。\n"
               "・大広間から、松の島を浮かべた池の庭をゆっくり眺めるのがいちばんの過ごし方です。\n"
               "・立花家史料館は、展示替えで休みのことがあります。大広間は貸し切りで見られない日があります（お知らせを見てください）。\n"
               "・敷地の中は全部禁煙です。",
               "• A ¥1,200 ticket covers the Shotoen garden, the great hall, the Meiji-era Western-style house and the Tachibana museum. Open 10:00–16:00.\n"
               "• The best thing to do is take your time in the great hall, looking out over the pond and its pine-covered islets.\n"
               "• The Tachibana museum sometimes closes to change exhibitions, and the great hall is sometimes booked for private use (see the notices).\n"
               "• No smoking anywhere on the grounds."),
        gmaps=[gm("柳川藩主立花邸 御花", "Ohana", 33.15801, 130.39825, "柳川藩主立花邸 御花")],
        links=[link("official", "御花 ご見学について", "Ohana: visiting", U["ohana"], U["ohana_en"]),
               link("official", "御花 12月営業のお知らせ", "Ohana December notice (Japanese)", U["ohana_dec"])],
        rows=[row("hours", "10:00〜16:00", "10:00–16:00"),
              row("fee", "一般1,200円", "Adults ¥1,200")],
        tip=T("時間・料金・12月の営業は、御花の公式サイトで確認しました。",
              "Hours, fees and December opening from Ohana’s website.")),

    hakushu=dict(
        name=T("北原白秋（きたはらはくしゅう）生家・記念館", "Kitahara Hakushu birthplace and museum"), kind=T("記念館", "Museum"),
        blurb=T("「この道」「からたちの花」を書いた詩人の生家。なまこ壁の造り酒屋の家と、裏の記念館。",
                "The birthplace of the poet behind the songs ‘Kono Michi’ and ‘Karatachi no Hana’: an old sake brewer’s house with diamond-tiled walls, and a museum behind it."),
        lat=33.15874, lng=130.39414,
        body=T("・御花から歩いて5分ほど。9:00〜17:00（入館16:30まで）、大人1,000円。観光きっぷのクーポンで50円引き。\n"
               "・まわりの沖端の路地には、白秋の歌碑や、からたちの木があります。\n"
               "・説明は日本語が中心です。白秋を知らなければ、生家の建物と沖端の水辺を歩くだけでも十分です。",
               "• About five minutes’ walk from Ohana. 9:00–17:00 (last entry 16:30), adults ¥1,000; ¥50 off with the sightseeing ticket coupon.\n"
               "• Around the lanes of Okinohata you will find stones carved with his poems and a karatachi (trifoliate orange) tree.\n"
               "• Most of the explanations are in Japanese. If the poet is new to you, the old house and the waterside lanes are reason enough."),
        gmaps=[gm("北原白秋生家・記念館", "Kitahara Hakushu birthplace", 33.15874, 130.39414, "北原白秋生家・記念館")],
        links=[link("official", "北原白秋生家・記念館", "Kitahara Hakushu birthplace (Japanese)", U["hakushu"])],
        rows=[row("hours", "9:00〜17:00（入館16:30まで）", "9:00–17:00 (last entry 16:30)"),
              row("closed", "12月29日〜1月3日", "29 Dec – 3 Jan"),
              row("fee", "大人1,000円", "Adults ¥1,000")],
        tip=T("時間・休館日・料金は、北原白秋生家・記念館の公式サイトで確認しました（料金は2026年4月1日から）。",
              "Hours, closing days and fees from the museum’s website (fees from 1 April 2026).")),

    kaeri=dict(
        name=T("天神に戻って晩ごはん", "Back to Tenjin for dinner"), kind=T("晩ごはん・帰り", "Dinner"),
        blurb=T("西鉄福岡（天神）駅に戻ったら、天ぷらの定食か屋台へ。中洲の川沿いまでは歩いて10分ほどです。",
                "Back at Nishitetsu Fukuoka (Tenjin), go for a tempura set meal or the yatai food stalls. The Nakasu riverside is about ten minutes on foot."),
        lat=33.59144, lng=130.40234,
        body=T("・天麩羅処ひらお 天神アクロス店（アクロス福岡の地下2階、駅から歩いて7分ほど）：揚げたてを1品ずつ出してくれる天ぷら定食の店。10:30〜20:00（注文は20:00まで）。福岡のページでも紹介している店です。\n"
               "・屋台：天神の通り沿いや、中洲の那珂川（なかがわ）沿いに、夕方から並びます。18時ごろに開く店が多く、雨の日や休みの日は出ないこともあります。料金の表示と、お通しなどのしくみを、座る前に確かめてください。\n"
               "・福岡のほかのおすすめの店は、福岡のページにあります。",
               "• Tempura Hirao, Tenjin ACROS branch (2nd basement of ACROS Fukuoka, about 7 minutes’ walk): tempura set meals, each piece served hot from the fryer. 10:30–20:00 (last order 20:00). It is also on the Fukuoka page.\n"
               "• Yatai: food stalls line the streets of Tenjin and the Naka River in Nakasu from the evening. Many open around 18:00, and they may not set up in rain or on their days off. Check the prices and how charges like otoshi (a small starter) work before you sit down.\n"
               "• More places to eat are on the Fukuoka page."),
        gmaps=[gm("天麩羅処ひらお 天神アクロス店", "Tempura Hirao (Tenjin ACROS)", 33.59144, 130.40234, "天麩羅処ひらお アクロス福岡店"),
               gm("中洲の屋台（那珂川沿い）", "Nakasu yatai (Naka River)", 33.59050, 130.40520, "中洲 屋台 福岡")],
        links=[link("official", "ひらお 営業時間", "Tempura Hirao hours (Japanese)", U["hirao"]),
               link("info", "福岡市 屋台の利用で気をつけること", "Fukuoka City: tips for the yatai (Japanese)", U["yatai"]),
               link("info", "福岡のおすすめ（このサイト）", "Fukuoka guide (this site)", U["fukuoka"])],
        rows=[row("hours", "ひらお 天神アクロス店 10:30〜20:00（注文20:00まで）", "Hirao (Tenjin ACROS) 10:30–20:00 (last order 20:00)")],
        tip=T("ひらおの時間は公式サイト、屋台の決まりは福岡市のページで確認しました。写真は福岡の中洲とひらおです。",
              "Hirao hours from its website; yatai rules from Fukuoka City. Photos: Nakasu and Hirao in Fukuoka.")),
)

# ---------------------------------------------------------------------------
# コースごとの時間割
# ---------------------------------------------------------------------------
LATE = dict(
    file="dazaifu.json", course="late",
    order=["tenjin", "yanagawa", "kawakudari", "unagi", "ohana", "hakushu", "sando", "kyuhaku", "tenmangu", "kaeri"],
    spots=dict(
        tenjin=dict(
            pre=T("9:30の特急で柳川へ（10:19着、乗り換えなし）。10:40の舟で川下り、沖端でうなぎのお昼、御花の庭。14:35の電車で太宰府へ移り、閉館前の博物館と、人の少なくなった夕方の天満宮を回って、18時すぎに天神へ戻ります。平日も土曜も同じ時刻です。",
                  "Take the 9:30 limited express to Yanagawa (10:19, no change). The 10:40 canal boat, an eel lunch in Okinohata and the Ohana garden; then the 14:35 train to Dazaifu for the museum before it closes and the shrine in the quieter late afternoon, back in Tenjin soon after 18:00. Times are the same on weekdays and Saturdays."),
            notices=[N_YEAREND, N_SUMMER],
            rows=[row("train", "9:30発の特急→西鉄柳川10:19（平日・土曜とも）。早めなら9:00→9:49", "9:30 limited express → Nishitetsu Yanagawa 10:19 (weekdays and Saturdays). Earlier: 9:00 → 9:49")],
            time=(DEP, "9:30（駅に9:15ごろ）", "9:30 (be at the station by about 9:15)")),
        yanagawa=dict(
            pre=T("10:19着。改札を出て右の案内所へ寄ってから、松月乗船場へ歩いて5分ほど（送迎のバスもあります）。",
                  "Arrive 10:19. Stop at the boat desk to the right of the gates, then walk about five minutes to the Shogetsu landing (or take the pickup bus)."),
            time=(MOV, "10:19着", "arrive 10:19")),
        kawakudari=dict(
            pre=T("10:40の舟に（受付は10:30まで）。御花の近くに11:40ごろ着きます。混んでいたら11:10の舟に。",
                  "Take the 10:40 boat (check in by 10:30); you reach the Ohana end around 11:40. If it is full, the 11:10."),
            notices=[N_MIZUOCHI, N_SUMMER, N_SAGEMON],
            time=(VIS, "10:40〜11:40", "10:40–11:40")),
        unagi=dict(
            pre=T("舟を降りたら、混む前にお昼へ。六騎は11:30から、本吉屋の沖端店は11:00からです。",
                  "Off the boat, go straight to lunch before the queues. Rokkyu opens at 11:30, Motoyoshiya’s Okinohata branch at 11:00."),
            time=(VIS, "11:45〜12:40", "11:45–12:40")),
        ohana=dict(
            pre=T("お昼のあと、松濤園と大広間へ。13:50ごろ出て、本城町観光駐車場から14:00のシャトルバスで柳川駅へ（10分ほど）。",
                  "After lunch, the Shotoen garden and the great hall. Leave about 13:50 for the 14:00 shuttle bus from the Honjomachi car park to Yanagawa Station (about 10 minutes)."),
            notices=[N_OHANA_DEC],
            time=(VIS, "12:45〜13:50", "12:45–13:50")),
        hakushu=dict(
            pre=T("このコースでは寄り道（時間割には入れていません）。御花の代わりに行くか、両方なら14:30のシャトルバスで15:05の電車に（太宰府15:56着）。",
                  "Optional on this course (not in the timetable). Go instead of Ohana, or see both and take the 14:30 shuttle to the 15:05 train (Dazaifu 15:56)."),
            time=(VIS, "（寄り道）12:45〜13:30", "(optional) 12:45–13:30")),
        sando=dict(
            pre=T("14:35の特急で二日市へ、乗り換えて太宰府15:26着。参道を抜けて、先に博物館へ。梅ヶ枝餅は帰りに（かさの家は18:00まで）。",
                  "The 14:35 limited express to Futsukaichi, change, and reach Dazaifu at 15:26. Walk up the approach and go to the museum first; save the umegae-mochi for the way back (Kasanoya until 18:00)."),
            time=(MOV, "15:26着、帰りに17:40〜18:00", "arrive 15:26; again 17:40–18:00 on the way back")),
        kyuhaku=dict(
            pre=T("入館は16:30まで。天満宮の境内を通り、エスカレーターと虹のトンネルで上がります。月曜は休みなので、その日は天満宮をゆっくり。",
                  "Last entry 16:30. Go through the shrine grounds and up the escalator and Rainbow Tunnel. It closes on Mondays; on those days, take your time at the shrine instead."),
            notices=[N_KYUHAKU_MON, N_YEAREND],
            time=(VIS, "15:45〜16:45", "15:45–16:45")),
        tenmangu=dict(
            pre=T("博物館から戻って、夕方の境内へ。団体のバスが多いのは昼前後で、夕方は人が減ってくることが多い時間です。12〜3月は18:30に閉門。",
                  "Back from the museum into the shrine grounds in the late afternoon. Tour buses mostly come around midday, and the crowds often thin out towards evening. The gates close at 18:30 from December to March."),
            notices=[N_YEAREND],
            time=(VIS, "16:50〜17:40", "16:50–17:40")),
        kaeri=dict(
            pre=T("太宰府18:01発（土曜18:03発）で二日市乗り換え、西鉄福岡（天神）18:38着（土曜18:37）。そこから晩ごはんへ。",
                  "The 18:01 from Dazaifu (Saturdays 18:03), changing at Futsukaichi, reaches Nishitetsu Fukuoka (Tenjin) at 18:38 (Saturdays 18:37). Then dinner."),
            rows=[row("train", "太宰府18:01→西鉄福岡18:38（土曜18:03→18:37）。遅くまでなら22:24→23:03", "Dazaifu 18:01 → Tenjin 18:38 (Sat 18:03 → 18:37). Latest: 22:24 → 23:03")],
            time=(VIS, "18:45〜21:00", "18:45–21:00")),
    ),
)

EARLY = dict(
    file="dazaifu-early.json", course="early",
    order=["tenjin", "sando", "tenmangu", "kyuhaku", "yanagawa", "kawakudari", "unagi", "ohana", "hakushu", "kaeri"],
    spots=dict(
        tenjin=dict(
            pre=T("6:30の特急に乗り、二日市で乗り換えて太宰府6:56着（土曜6:57）。開門したばかりの天満宮を歩いてから、参道で朝ごはんと焼きたての梅ヶ枝餅。9:30の開館に合わせて博物館に入り、10:53の電車で柳川へ。12:10の舟で川下り、うなぎのお昼、御花と白秋生家を回って、16:35の特急で天神17:25着です。",
                  "Take the 6:30 limited express, change at Futsukaichi and reach Dazaifu at 6:56 (Saturdays 6:57). Walk the shrine just after the gates open, then breakfast and fresh umegae-mochi on the approach. Into the museum at its 9:30 opening, and the 10:53 train to Yanagawa: the 12:10 canal boat, an eel lunch, Ohana and the poet’s house, and the 16:35 limited express back to Tenjin (17:25)."),
            notices=[N_YEAREND, N_SUMMER],
            rows=[row("train", "6:30発の特急→西鉄二日市で乗り換え→太宰府6:56（土曜6:57）", "6:30 limited express → change at Futsukaichi → Dazaifu 6:56 (Sat 6:57)")],
            time=(DEP, "6:30（駅に6:20ごろ）", "6:30 (be at the station by about 6:20)")),
        sando=dict(
            pre=T("6:56着。まだ店の開いていない参道を通って、まず天満宮へ。8:00に戻ってスターバックスで朝ごはん、9:00に開くかさの家で焼きたての梅ヶ枝餅。",
                  "Arrive 6:56. Walk up the still-shuttered approach straight to the shrine. Come back at 8:00 for breakfast at Starbucks, then fresh umegae-mochi when Kasanoya opens at 9:00."),
            time=(VIS, "6:56着、8:00〜9:15（朝ごはんと梅ヶ枝餅）", "arrive 6:56; 8:00–9:15 for breakfast and umegae-mochi")),
        tenmangu=dict(
            pre=T("12〜3月の開門は6:30。7時ごろの境内は、昼と比べてまだ人が少ない時間です。御本殿にお参りしたら、裏の天開稲荷社まで上がってみてください。",
                  "From December to March the gates open at 6:30. Around 7 am there are still far fewer people than at midday. After praying at the main hall, climb up behind it to Tenkai Inari."),
            notices=[N_YEAREND],
            time=(VIS, "7:00〜8:00", "7:00–8:00")),
        kyuhaku=dict(
            pre=T("9:30の開館に合わせて、境内の東の端から虹のトンネルで上がります。10:35には出て、駅へ歩いて15分ほど。月曜は休み（その日は1本早い電車で柳川へ）。",
                  "Go up through the Rainbow Tunnel from the east edge of the shrine for the 9:30 opening. Leave by 10:35; the station is about 15 minutes’ walk. Closed Mondays (on those days, take an earlier train to Yanagawa)."),
            notices=[N_KYUHAKU_MON],
            time=(VIS, "9:30〜10:35", "9:30–10:35")),
        yanagawa=dict(
            pre=T("太宰府10:53発、二日市で特急に乗り換えて（11:16発）、西鉄柳川11:49着。案内所に寄って、松月乗船場へ。",
                  "Leave Dazaifu at 10:53, change at Futsukaichi to the 11:16 limited express, and reach Nishitetsu Yanagawa at 11:49. Stop at the boat desk, then on to the Shogetsu landing."),
            rows=[row("train", "太宰府10:53→西鉄二日市（11:16発の特急）→西鉄柳川11:49（平日・土曜とも）", "Dazaifu 10:53 → Futsukaichi (11:16 limited express) → Nishitetsu Yanagawa 11:49 (weekdays and Saturdays)")],
            time=(MOV, "11:49着", "arrive 11:49")),
        kawakudari=dict(
            pre=T("12:10の舟に（受付は12:00まで）。間に合わなければ12:40の舟で、ほかを30分ずつ遅らせます。",
                  "Take the 12:10 boat (check in by 12:00). If you miss it, the 12:40, and push the rest back by half an hour."),
            notices=[N_MIZUOCHI, N_SUMMER, N_SAGEMON],
            time=(VIS, "12:10〜13:10", "12:10–13:10")),
        unagi=dict(
            pre=T("舟を降りたら、すぐお昼に。六騎は平日は14:00、本吉屋の沖端店は14:30が最後の注文です。",
                  "Straight to lunch off the boat. Last orders: Rokkyu 14:00 on weekdays, Motoyoshiya Okinohata 14:30."),
            time=(VIS, "13:15〜14:10", "13:15–14:10")),
        ohana=dict(
            pre=T("お昼のあと、御花の松濤園と大広間へ（16:00まで）。",
                  "After lunch, Ohana’s Shotoen garden and great hall (open until 16:00)."),
            notices=[N_OHANA_DEC],
            time=(VIS, "14:15〜15:10", "14:15–15:10")),
        hakushu=dict(
            pre=T("御花から歩いて5分。15:50ごろ出て、本城町観光駐車場から16:00のシャトルバスで柳川駅へ。",
                  "Five minutes’ walk from Ohana. Leave about 15:50 for the 16:00 shuttle bus from the Honjomachi car park to Yanagawa Station."),
            time=(VIS, "15:15〜15:50", "15:15–15:50")),
        kaeri=dict(
            pre=T("西鉄柳川16:35発の特急で、西鉄福岡（天神）17:25着（乗り換えなし）。ゆっくりなら16:30のシャトルバスで17:05発（17:55着）。",
                  "The 16:35 limited express from Nishitetsu Yanagawa reaches Nishitetsu Fukuoka (Tenjin) at 17:25, no change. For a slower finish, the 16:30 shuttle and the 17:05 train (17:55)."),
            rows=[row("train", "西鉄柳川16:35→西鉄福岡17:25、17:05→17:55（平日・土曜とも）", "Nishitetsu Yanagawa 16:35 → Tenjin 17:25, 17:05 → 17:55 (weekdays and Saturdays)")],
            time=(VIS, "17:30〜21:00", "17:30–21:00")),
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
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [NT])),
               notices=o.get("notices", []),
               info={"rows": o.get("rows", []) + b["rows"], "cash": False, "tip": b["tip"], "checked": CHECKED},
               photos=photos)
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


YANAGAWA = ("kawakudari", "unagi", "ohana", "hakushu")
for C in (LATE, EARLY):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in C["order"] if k not in ("tenjin", "sando", "yanagawa", "kaeri")]
    auto = {str(N["tenjin"]): {"always": True}, str(N["kaeri"]): {"always": True},
            str(N["sando"]): {"any": ns("tenmangu", "kyuhaku")}, str(N["yanagawa"]): {"any": ns(*YANAGAWA)}}
    nanzoin = h("kaeri", {"any": ns("tenmangu", "kyuhaku"), "none": ns(*YANAGAWA)},
                "柳川に行かない日は、篠栗（ささぐり）の南蔵院（なんぞういん）の涅槃像へ。太宰府10:53発→西鉄紫で降りて歩き、JR二日市→博多で乗り換え→城戸南蔵院前12:17着（1,000円）。全長41mのブロンズの涅槃像で、体内の参拝は500円（受付9:30〜16:00）。肩・お腹・ひざ上の出る服、タトゥーの見える服では入れません。撮影は決められた場所だけです。帰りは城戸南蔵院前から博多まで25分ほど。",
                "Not going to Yanagawa? Try the reclining Buddha at Nanzoin in Sasaguri. Leave Dazaifu at 10:53, get off at Nishitetsu Murasaki and walk to JR Futsukaichi, change at Hakata, and arrive at Kido-Nanzoin-mae at 12:17 (¥1,000). The bronze Buddha is 41 m long; entering it costs ¥500 (9:30–16:00). You cannot enter with bare shoulders, midriff or thighs, or with tattoos showing, and photos are only allowed in marked places. Back to Hakata takes about 25 minutes.")
    if C is LATE:
        default = ns("kawakudari", "unagi", "ohana", "kyuhaku", "tenmangu")
        sections = [{"first": 1, "last": N["tenjin"], "area": T("天神", "Tenjin"), "title": T("9:30の特急で柳川へ", "The 9:30 limited express to Yanagawa")},
                    {"first": N["yanagawa"], "last": N["hakushu"], "area": T("柳川", "Yanagawa"), "title": T("川下り、うなぎのお昼、御花の庭", "Canal boat, eel lunch and the Ohana garden")},
                    {"first": N["sando"], "last": N["tenmangu"], "area": T("太宰府", "Dazaifu"), "title": T("閉館前の博物館と、夕方の天満宮", "The museum before closing, the shrine towards evening")},
                    {"first": N["kaeri"], "last": N["kaeri"], "area": T("天神", "Tenjin"), "title": T("18時すぎに戻って晩ごはん", "Back after 18:00 for dinner")}]
        hints = [
            h("hakushu", {"any": ns("hakushu"), "none": ns("ohana")},
              "御花の代わりに白秋生家へ。お昼のあと12:45〜13:30に回って、14:00のシャトルバスへ。",
              "Instead of Ohana: see the Hakushu house 12:45–13:30 after lunch and catch the 14:00 shuttle."),
            h("hakushu", {"any": ns("hakushu"), "andAny": ns("ohana")},
              "御花と白秋生家の両方なら、14:30のシャトルバスで柳川15:05発の電車に（太宰府15:56着）。博物館は16:30の入館に間に合いますが、見られるのは30分ほどです。",
              "Ohana and the Hakushu house both: take the 14:30 shuttle to the 15:05 train (Dazaifu 15:56). You still make the museum’s 16:30 last entry, but with only about half an hour inside."),
            h("tenmangu", {"any": ns("tenmangu"), "none": ns("kyuhaku")},
              "博物館に行かない日（月曜は休館）は、柳川をゆっくり回って15:05か15:35の電車で太宰府へ。天満宮の宝物殿も月曜は休みです。",
              "Skipping the museum (it closes on Mondays)? Take your time in Yanagawa and catch the 15:05 or 15:35 train to Dazaifu. The shrine’s Treasure Hall is closed on Mondays too."),
            nanzoin,
        ]
        note = "「9〜10時に出る」。天神9:30→柳川10:19。川下り10:40→うなぎのお昼→御花→14:00のシャトルバス→柳川14:35→太宰府15:26→博物館→天満宮→太宰府18:01→天神18:38。白秋生家は寄り道。"
    else:
        default = ns("tenmangu", "kyuhaku", "kawakudari", "unagi", "ohana", "hakushu")
        sections = [{"first": 1, "last": N["tenjin"], "area": T("天神", "Tenjin"), "title": T("6:30の特急で太宰府へ", "The 6:30 limited express to Dazaifu")},
                    {"first": N["sando"], "last": N["kyuhaku"], "area": T("太宰府", "Dazaifu"), "title": T("開門したての天満宮、参道の朝ごはん、開館の博物館", "The shrine at opening, breakfast on the approach, the museum as it opens")},
                    {"first": N["yanagawa"], "last": N["hakushu"], "area": T("柳川", "Yanagawa"), "title": T("川下り、うなぎ、御花と白秋生家", "Canal boat, eel, Ohana and the poet’s house")},
                    {"first": N["kaeri"], "last": N["kaeri"], "area": T("天神", "Tenjin"), "title": T("17時半に戻って晩ごはん", "Back at 17:30 for dinner")}]
        hints = [
            h("yanagawa", {"any": ns(*YANAGAWA), "none": ns("kyuhaku")},
              "博物館に行かない日（月曜は休館）は、太宰府9:53発（柳川10:49着）か10:23発（11:19着）で。舟が11:10か11:40になって、お昼も早めに取れます。",
              "Skipping the museum (it closes on Mondays)? Take the 9:53 (Yanagawa 10:49) or 10:23 (11:19) from Dazaifu. You get an 11:10 or 11:40 boat and an earlier lunch."),
            h("kaeri", {"any": ns("kawakudari", "unagi"), "none": ns("ohana", "hakushu")},
              "御花も白秋生家も外す日は、お昼のあと14:30か15:00のシャトルバスで柳川駅へ。15:05か15:35の特急で、天神に15:55か16:25に着きます。",
              "Skipping Ohana and the Hakushu house? Take the 14:30 or 15:00 shuttle after lunch and the 15:05 or 15:35 limited express, reaching Tenjin at 15:55 or 16:25."),
            nanzoin,
        ]
        note = "「6時台に出る」。天神6:30→太宰府6:56。天満宮7:00→参道で朝ごはん8:00・梅ヶ枝餅9:00→博物館9:30→太宰府10:53→柳川11:49→川下り12:10→うなぎ→御花→白秋生家→16:00のシャトルバス→柳川16:35→天神17:25。"
    data = {
        "id": "dazaifu", "course": C["course"],
        "_note": "太宰府と柳川（福岡から日帰り。dazaifu/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真は Wikimedia Commons（一覧は scripts/dazaifu_web_photos.json）と、最後のスポットだけ福岡のページのオーナーの写真。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_dazaifu_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 2, "last": N["kaeri"] - 1},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。天神・晩ごはんはいつも、太宰府駅と参道・柳川駅は、その町の場所を選ぶと自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": "../images/dazaifu/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
