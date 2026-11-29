#!/usr/bin/env python3
"""福岡 ももちと西新の1日（fukuoka-momochi）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_fukuoka_momochi_data.py   （そのあと python3 scripts/sync_fukuoka_momochi.py）
- data/routes/fukuoka-momochi.json … 地下鉄で西新9:48→西新中央商店街→紅葉八幡宮→元寇防塁→福岡市博物館→BOSS E・ZO とドーム（お昼）→ももち浜→福岡タワー（夕日）（7か所）
- 2026-11-30 に福岡市内の1日（fukuoka-city）から分けたマップ。共通の部品（T・gm・row・build など）は scripts/build_fukuoka_city_data.py にある
- 早朝のコースは作っていない（ひどく混む場所がなく、夕日の時刻に合わせる1日のため）
- 文章は中立に（オーナーの体験の話は書かない）。文章・料金・時刻・出典はこのファイルの中（データを直接直さない）
- 写真：nishijin-1・2 はオーナーの写真（2023年8月、Nikon）、tower-1 もオーナーの写真。<id>-w<番号>.jpg は Wikimedia Commons（scripts/fukuoka_momochi_web_photos.json）
- BOSS E・ZO の営業時間は日によって違う（公式の /schedule/ が読む api-data/schedule.json）。12月3日（木）と5日（土）の時間を書いている
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_fukuoka_city_data import T, gm, link, row, notice, q, web_photos, own, sources, build, SUN, SUN_SOURCES, SUBWAY_SOURCES, DEP, VIS, D1, D2

MID = "fukuoka-momochi"
W, w = web_photos(MID)
PHOTOS = {
    "nishijin": own("nishijin", 1, 2),
    "momiji": W("momiji"),
    "genko": W("genko"),
    "museum": W("museum"),
    "ezo": [w("dome", 3), w("dome", 4), w("dome", 1), w("dome", 2), w("dome", 5)],
    "beach": W("beach"),
    "tower": [w("tower", 1), w("tower", 2), w("tower", 4), w("tower", 3)] + own("tower", 1),
}

U = dict(
    nishijin="https://www.crossroadfukuoka.jp/spot/10753", sawara_map="https://www.city.fukuoka.lg.jp/sawaraku/c-shinko/documents/yokatokomidokoro_map.pdf",
    houraku="https://www.crossroadfukuoka.jp/spot/10657",
    momiji="https://momijihachimangu.or.jp/", momiji_keidai="https://momijihachimangu.or.jp/keidai/", momiji_hist="https://momijihachimangu.or.jp/history/",
    momiji_acc="https://momijihachimangu.or.jp/access/", momiji_leaves="https://momijihachimangu.or.jp/202611282666/",
    genko="https://bunkazai.city.fukuoka.lg.jp/cultural_properties/detail/36",
    museum="https://museum.city.fukuoka.jp/", museum_info="https://museum.city.fukuoka.jp/about/information.html", museum_renew="https://museum.city.fukuoka.jp/topics/renewal/",
    ezo="https://e-zofukuoka.com/", ezo_sch="https://e-zofukuoka.com/schedule/", ezo_price="https://e-zofukuoka.com/ticket/price/",
    ezo_food="https://e-zofukuoka.com/the-foodhall/", ezo_zekkei="https://e-zofukuoka.com/zekkei-brothers/", ezo_tsuri="https://e-zofukuoka.com/news/info/2026112838724/",
    ezo_how="https://e-zofukuoka.com/ticket/how/", dometour="https://dometour.softbankhawks.co.jp/course/",
    dome_events="https://www.softbankhawks.co.jp/stadium/event_schedule/2026/", markis="https://www.mec-markis.jp/fukuoka-momochi/open/",
    marizon="https://www.marizon-kankyo.jp/", marizon_faq="https://www.marizon-kankyo.jp/faq/",
    tower="https://www.fukuokatower.co.jp/charge/", tower_access="https://www.fukuokatower.co.jp/access/",
)
SOURCES = sources([
    ("天神→西新（地下鉄） 平日", q("天神", "西新", D1, "09:40"), "9:40→9:48（姪浜行）、9:43→9:51、260円"),
    ("天神→西新（地下鉄） 土曜", q("天神", "西新", D2, "09:40"), "9:41→9:48（筑前前原行）、9:51→9:58、260円"),
    ("博多→西新（地下鉄） 平日", q("博多", "西新", D1, "09:30"), "9:31→9:44、9:37→9:51、260円"),
    ("博多→西新（地下鉄） 土曜", q("博多", "西新", D2, "09:30"), "9:35→9:48、9:45→9:58、260円"),
    ("西新商店街（クロスロードふくおか）", U["nishijin"], "近郊で採れた新鮮な魚介類や野菜を、商店街の中央にリヤカーを並べて販売する「リヤカー部隊」が有名。出店の曜日・時間は公式のページでは確かめられず（要確認）"),
    ("早良区 よかとこみどころマップ（令和7年3月）", U["sawara_map"], "サザエさん商店街通り：西新中央商店街など5つの商店街をつなぐ通り。紅葉八幡宮は地下鉄藤崎駅から徒歩7分。元寇防塁は全長 今津〜香椎浜 約20km、西新駅・藤崎駅から徒歩10分。シーサイドももち海浜公園は東西1.4kmの砂浜、博多湾に沈む夕日"),
    ("蜂楽饅頭 福岡西新店（クロスロードふくおか）", U["houraku"], "10:00〜18:00（売り切れ次第閉店）、店内飲食 10:00〜16:30、火曜休（祝日の場合は前後いずれか休み）。西新駅から徒歩約3分。1955年に熊本県水俣市に創業"),
    ("紅葉八幡宮 境内", U["momiji_keidai"], "大鳥居は寛文6年（1666）に藩主光之が奉納した鳥居を再建、高さ7.5mほど。御神門をくぐって見返ると福岡タワーを正面に。鳥居の所に家士をおいたのが西新町の発祥と伝わる"),
    ("紅葉八幡宮 由緒", U["momiji_hist"], "文明14年（1482）創建。寛文6年（1666）百道松原へ。大正2年（1913）高取へ"),
    ("紅葉八幡宮 アクセス", U["momiji_acc"], "藤崎駅4番出口から徒歩7分、西新駅4番出口から徒歩14分。参拝時間の掲載なし"),
    ("紅葉八幡宮 紅葉の便り（2026-11-28）", U["momiji_leaves"], "本殿周りは見頃を迎えました"),
    ("元寇防塁（福岡市の文化財）", U["genko"], "国指定史跡。早良区西新七丁目。西新地区の防塁は昭和44年度の発掘調査後に整備され、見学できる。基部幅3.4mで石を積み上げる。文永の役（1274年）で元軍は百道浜に上陸。西南学院大学で検出された防塁は1号館内に移築復元・公開。時間・料金の記載なし"),
    ("福岡市博物館", U["museum"], "9:30〜17:30（入館17:00まで）。※現在レストランの営業は終了。金印は2026年11月21日から当面レプリカ展示"),
    ("福岡市博物館 観覧料・休館日", U["museum_info"], "常設展示 一般200円。月曜休館（祝休日なら翌平日）、年末年始12/28〜1/4。カード・電子マネー・QR決済可"),
    ("福岡市博物館 リニューアル", U["museum_renew"], "休館の予定は入札中止で未定。博物館ガーデン（令和8年10月18日オープン）5:00〜22:00、ガーデンテラス 開館日の9:30〜17:30"),
    ("BOSS E・ZO FUKUOKA 営業時間", U["ezo_sch"], "王貞治ベースボールミュージアム・チームラボフォレスト 12/3（木）11:00〜19:00、12/5（土）10:00〜19:00（最終入場18:30）。絶景3兄弟 11:00〜18:00／10:00〜18:00（最終入場17:45）。試合・コンサートの日は時間が変わることがある"),
    ("BOSS E・ZO FUKUOKA 料金", U["ezo_price"], "王貞治ベースボールミュージアム 16歳以上1,800円。チームラボフォレスト 16歳以上 レギュラー2,400円／ピーク2,700円。すべZO 当面1,200円。つりZO 1,800円／2,500円（13〜64歳）。のぼZO クライミング900円／1,000円。12/26〜31はピーク"),
    ("BOSS E・ZO つりZO 運休", U["ezo_tsuri"], "12月7日（月）〜12月11日（金）定期点検のため終日運休を予定（2026-11-28掲載）"),
    ("BOSS E・ZO The FOODHALL", U["ezo_food"], "3階。12/3（木）多くの店 11:00〜21:00、12/5（土）11:00〜22:00。ラストオーダーは閉店1時間前"),
    ("BOSS E・ZO チケット", U["ezo_how"], "3Fチケットブース：現金・クレジット・Alipay+・WeChatPay"),
    ("ドームツアー", U["dometour"], "ドーム満喫コース おとな1,800円、60分、受付はBOSS E・ZO 3F。実施日は公式で"),
    ("みずほPayPayドーム イベント日程", U["dome_events"], "2026年12月4日〜6日 コンサート"),
    ("MARK IS 福岡ももち 営業時間", U["markis"], "ショップ・フードコート 10:00〜21:00、レストラン 11:00〜22:00"),
    ("シーサイドももち海浜公園（指定管理者）", U["marizon"], "海水浴は例年7月上旬〜9月初旬、百道浜地区東側のみ。それ以外は膝下までの水遊び程度"),
    ("福岡タワー 料金・営業時間", U["tower"], "9:30〜22:00（最終入館21:30）、大人1,000円。休館日 2027年6月28日・29日。現金・クレジットカード・QRコード決済"),
    ("福岡タワー アクセス", U["tower_access"], "帰りは天神方面 302・W2・W1ほか、博多方面 312・306・139"),
    ("福岡タワー南口→天神 平日", q("福岡タワー", "天神", D1, "17:40"), "西鉄バス302 17:41→天神ワンビル前18:02、18:06→18:27、260円"),
    ("福岡タワー南口→天神 土曜", q("福岡タワー", "天神", D2, "17:40"), "302 17:47→18:08、18:19→18:40、260円"),
    ("福岡タワー→キャナルシティ博多 平日", q("福岡タワー", "キャナルシティ博多", D1, "17:40"), "福岡タワー南口17:52（西鉄バス312 博多駅行）→祇園町18:12、260円"),
    ("福岡タワー→キャナルシティ博多 土曜", q("福岡タワー", "キャナルシティ博多", D2, "17:40"), "福岡タワー南口17:46（西鉄バス306 博多駅行）→祇園町18:12、260円"),
] + SUBWAY_SOURCES + SUN_SOURCES)

N_KININ = notice(
    "金印は当面レプリカの展示", "The Gold Seal is shown as a replica for now",
    "国宝の金印「漢委奴国王」は、展示ケースの調整のため、2026年11月21日から当面のあいだレプリカが展示されています。本物に戻る日は博物館のサイトで。",
    "Because the display case is being adjusted, the national-treasure Gold Seal has been replaced by a replica since 21 November 2026, for the time being. Check the museum’s website for when the original returns.",
    U["museum"], to="2027-03-31")
N_DOME = notice(
    "ドームで試合やコンサートがある日", "Game or concert days at the dome",
    "みずほPayPayドームで試合やコンサートがある日は、まわりの道とバスが混み、BOSS E・ZO の営業時間が変わることもあります。日程はドームの公式サイトで（2026年12月4日〜6日はコンサート）。",
    "On game and concert days around the dome, streets and buses get crowded and BOSS E・ZO may change its hours. See the dome’s event schedule (concerts on 4–6 December 2026).",
    U["dome_events"])
N_TSURI = notice(
    "つりZOは12月7日〜11日運休", "TsuriZO closed 7–11 December",
    "屋上のつりZO（吊り下がって進むアトラクション）は、定期点検のため2026年12月7日（月）〜11日（金）は終日運休の予定です。",
    "The rooftop TsuriZO ride is planned to be closed all day from Monday 7 to Friday 11 December 2026 for inspection.",
    U["ezo_tsuri"], start="2026-11-28", to="2026-12-11")
N_MOMIJI = notice(
    "紅葉は11月下旬が見ごろ", "Autumn leaves at their best in late November",
    "神社のお知らせでは、2026年11月28日に本殿まわりのもみじが見ごろになりました。ライトアップ（11月21日〜29日）は終わっています。",
    "The shrine reported the maples around the main hall at their best on 28 November 2026. The evening illumination (21–29 November) has ended.",
    U["momiji_leaves"], start="2026-11-20", to="2026-12-10")
N_TOWER_OFF = notice(
    "6月28日・29日は福岡タワーが休館", "Fukuoka Tower closed 28–29 June",
    "2027年6月28日（月）・29日（火）は休館日です。", "The tower is closed on Monday 28 and Tuesday 29 June 2027.",
    U["tower"], start="2027-06-01", to="2027-06-29")

S = dict(
    nishijin=dict(
        name=T("西新（にしじん）の商店街", "Nishijin shopping streets"), kind=T("駅・商店街", "Station / shopping street"),
        blurb=T("西新駅の上にのびる昔からの商店街。午後は、リヤカーで野菜や魚を売る「リヤカー部隊」が並ぶことも。",
                "Old shopping streets above Nishijin Station. In the afternoon, vendors may line up selling vegetables and fish from handcarts."),
        lat=33.58373, lng=130.35946,
        body=T("天神から地下鉄で8分の西新。駅の南側に、西新中央商店街など5つの商店街をつなぐ「サザエさん商店街通り」がのびています（早良区のマップ）。近郊でとれた野菜や魚介をリヤカーに積んで道の真ん中で売る「リヤカー部隊」が知られていますが、出る曜日と時間は公式のページでは確かめられませんでした（要確認。午後のことが多いようです）。\n\n"
               "・駅から歩いて3分ほどの「蜂楽饅頭（ほうらくまんじゅう）」は、1955年に熊本県水俣市で始まったおやつの店（10:00〜18:00、売り切れ次第終わり、火曜休み）。",
               "Nishijin is eight minutes from Tenjin by subway. South of the station, the “Sazae-san shopping street” links five shopping streets, including Nishijin Chuo (ward map). The neighbourhood is known for its “rear-car brigade”, vendors selling local vegetables and seafood from handcarts in the middle of the street; their days and hours could not be confirmed officially (please check; mostly afternoons, it seems).\n\n"
               "• Three minutes from the station, Houraku Manju is a sweet-snack shop founded in Minamata, Kumamoto, in 1955 (10:00–18:00 or until sold out, closed Tuesdays)."),
        gmaps=[gm("地下鉄 西新駅", "Nishijin Station", 33.58373, 130.35946, "西新駅 福岡"),
               gm("西新中央商店街", "Nishijin Chuo shopping street", 33.5826, 130.3577, "西新中央商店街"),
               gm("蜂楽饅頭 西新店", "Houraku Manju Nishijin", 33.5822, 130.3596, "蜂楽饅頭 西新店")],
        links=[link("info", "西新商店街（福岡県の観光サイト）", "Nishijin shopping street (Fukuoka tourism site)", U["nishijin"]),
               link("info", "早良区 よかとこみどころマップ", "Sawara ward sightseeing map (PDF, Japanese)", U["sawara_map"])],
        rows=[row("fee", "地下鉄 天神・博多〜西新 260円", "Subway Tenjin or Hakata to Nishijin ¥260"),
              row("hours", "蜂楽饅頭 10:00〜18:00（売り切れ次第終了）、火曜休み", "Houraku Manju 10:00–18:00 (until sold out), closed Tuesdays")],
        tip=T("商店街は福岡県の観光サイトと早良区のマップ、蜂楽饅頭は福岡県の観光サイト、運賃は乗換案内（2026年12月3日・5日）で確認しました。",
              "Shopping streets from the prefecture’s tourism site and the ward map; Houraku from the tourism site; fares from a route planner for 3 and 5 December 2026.")),

    momiji=dict(
        name=T("紅葉八幡宮（もみじはちまんぐう）", "Momiji Hachimangu Shrine"), kind=T("神社", "Shrine"),
        blurb=T("高さ7.5mの大鳥居。御神門をくぐって振り返ると、正面に福岡タワー。", "A 7.5-metre stone torii. Turn round inside the gate and Fukuoka Tower stands straight ahead."),
        lat=33.57846, lng=130.35129,
        body=T("1482年に建てられ、江戸時代は福岡藩・黒田家の守り神とされた八幡宮です（神社の公式サイト）。1666年に藩主が百道（ももち）の松原へ移し、大正2年（1913年）に今の高取の丘へ。県内でも大きな、高さ7.5mほどの石の大鳥居は、1666年に藩主が奉納した鳥居を再建したもの。鳥居の場所に藩主が見張りの家来を置いたのが、西新の町の始まりと伝わります。\n\n"
               "御神門をくぐって振り返ると、正面に福岡タワーが見えます。名前のとおり秋はもみじがきれいで、山の上の一部は公園になっています。参拝時間は公式に書かれていません。",
               "Founded in 1482, this Hachiman shrine was the guardian of the Kuroda lords of Fukuoka in the Edo period (shrine website). A lord moved it to the pine groves of Momochi in 1666, and it came to this hill in Takatori in 1913. The stone torii, about 7.5 m tall and one of the largest in the prefecture, rebuilds one given by the lord in 1666; the guard post he set at the torii is said to be how Nishijin town began.\n\n"
               "Walk through the inner gate and look back: Fukuoka Tower stands right in front of you. As the name says, the maples are lovely in autumn, and part of the hilltop is a park. Visiting hours are not published."),
        gmaps=[gm("紅葉八幡宮", "Momiji Hachimangu", 33.57846, 130.35129, "紅葉八幡宮")],
        links=[link("official", "紅葉八幡宮（公式）", "Momiji Hachimangu (official, Japanese)", U["momiji"]),
               link("official", "境内のご案内", "Shrine grounds (Japanese)", U["momiji_keidai"])],
        rows=[row("fee", "無料", "Free")],
        tip=T("由緒・境内・行き方は紅葉八幡宮の公式サイト、料金は福岡県の観光サイトで確認しました。", "History, grounds and access from the shrine’s official site; fee from the prefecture’s tourism site.")),

    genko=dict(
        name=T("元寇防塁（げんこうぼうるい）西新地区", "Genko Borui defensive wall (Nishijin)"), kind=T("史跡", "Historic site"),
        blurb=T("13世紀、モンゴル軍に備えて海岸に築いた石の防塁。発掘されたまま見学できます。",
                "A 13th-century stone wall built along the shore against the Mongol invasions, shown as excavated."),
        lat=33.584167, lng=130.352833,
        body=T("1274年の文永の役では、元（モンゴル）の軍がこの百道浜に上陸し、まわり一帯が戦場になりました。その後、博多湾の海岸に今津から香椎浜まで約20kmにわたって築かれたのが元寇防塁です。1281年の弘安の役では、この防塁が上陸を断念させたといわれます（福岡市の文化財のページ・早良区のマップ）。\n\n"
               "西新地区の防塁は、1969年度の発掘調査のあと整えられ、見学できます。砂の上に粘土を敷いて、幅3.4mの石を積み上げた造り。近くの西南学院大学で見つかった防塁は、大学の1号館の中に移して公開されています（見学の時間は要確認）。国の史跡です。",
               "In 1274 the Mongol (Yuan) army landed on this very beach, Momochi, and the area became a battlefield. Afterwards a stone wall was built along about 20 km of the Hakata Bay shore, from Imazu to Kashiihama; in 1281 it is said to have kept the second invasion from landing (Fukuoka City cultural property page, ward map).\n\n"
               "The Nishijin section was excavated in 1969 and laid out so you can see it: stones piled 3.4 m wide on a clay base over the sand. A section found at nearby Seinan Gakuin University was moved into the university’s Building 1 and is on display (viewing hours: please check). It is a National Historic Site."),
        gmaps=[gm("元寇防塁（西新地区）", "Genko Borui (Nishijin)", 33.584167, 130.352833, "元寇防塁 西新")],
        links=[link("official", "元寇防塁（福岡市の文化財）", "Genko Borui (Fukuoka City cultural properties, Japanese)", U["genko"])],
        rows=[row("fee", "見学の時間・料金は公式のページに記載なし（屋外の史跡）", "No hours or fee listed (outdoor historic site)")],
        tip=T("福岡市の文化財のページと早良区のマップで確認しました。", "From Fukuoka City’s cultural property page and the ward map.")),

    museum=dict(
        name=T("福岡市博物館", "Fukuoka City Museum"), kind=T("博物館", "Museum"),
        caution=T("月曜休館。館内のレストランは営業していません", "Closed Mondays. The museum restaurant is closed"),
        blurb=T("国宝の金印「漢委奴国王」と、福岡・博多の歴史の常設展示。", "Home of the national-treasure Gold Seal and a permanent exhibition on Fukuoka’s history."),
        lat=33.58973, lng=130.35307,
        body=T("常設展示（一般200円）では、福岡・博多の歴史を時代を追って見られます。いちばんの目玉は国宝の金印「漢委奴国王（かんのわのなのこくおう）」ですが、展示ケースの調整のため、2026年11月21日から当面はレプリカの展示です。\n\n"
               "正面の大きな水盤に建物と空が映ります。2026年10月にできた「博物館ガーデン」には、開館日の9:30〜17:30に使える休憩所もあります。館内のレストランは今は営業していないので、お昼は次のBOSS E・ZOで。\n\n"
               "9:30〜17:30（入館は17:00まで）、月曜休館（祝休日なら翌平日）、12月28日〜1月4日休み。カード・電子マネー・QRコード決済も使えます。",
               "The permanent exhibition (¥200) walks you through the history of Fukuoka and Hakata. Its star is the national-treasure Gold Seal, but because the display case is being adjusted, a replica has been shown since 21 November 2026, for the time being.\n\n"
               "The building is reflected in a large pool at the front. The new Museum Garden (opened October 2026) has a rest area open 9:30–17:30 on museum days. The museum restaurant is not operating, so have lunch at BOSS E・ZO next.\n\n"
               "Open 9:30–17:30 (last entry 17:00), closed Mondays (or the next weekday after a holiday) and 28 Dec–4 Jan. Cards, e-money and QR payment accepted."),
        gmaps=[gm("福岡市博物館", "Fukuoka City Museum", 33.58973, 130.35307, "福岡市博物館")],
        links=[link("official", "福岡市博物館", "Fukuoka City Museum (official)", U["museum"])],
        rows=[row("hours", "9:30〜17:30（入館17:00まで）、月曜休館（祝休日なら翌平日）", "9:30–17:30 (last entry 17:00); closed Mondays, or the next weekday after a holiday"),
              row("fee", "常設展示 一般200円（特別展は別料金）", "Permanent exhibition ¥200 (special exhibitions extra)")],
        tip=T("福岡市博物館の公式サイトで確認しました。", "Checked on the museum’s official website.")),

    ezo=dict(
        name=T("BOSS E・ZO FUKUOKA とみずほPayPayドーム", "BOSS E・ZO FUKUOKA and Mizuho PayPay Dome"), kind=T("お昼・遊ぶ", "Lunch / attractions"),
        caution=T("営業時間は日によって違います。試合やコンサートの日は混みます", "Hours change by day. Busy on game and concert days"),
        blurb=T("ドームの前のエンタメビル。3階のフードホールでお昼、王貞治ベースボールミュージアムやチームラボ、屋上の絶景3兄弟。",
                "The entertainment building by the dome: lunch in the 3rd-floor food hall, the Sadaharu Oh Baseball Museum, teamLab and the rooftop rides."),
        lat=33.59504, lng=130.36377,
        body=T("みずほPayPayドームの目の前、ドームのデッキから3階につながるビルです。3階の「The FOODHALL」には、ラーメン・うどん・とんかつ・寿司などの店が並びます（2026年12月3日（木）は多くの店が11:00〜21:00、5日（土）は11:00〜22:00。ラストオーダーは閉店1時間前）。\n\n"
               "・王貞治ベースボールミュージアム（16歳以上1,800円）。\n"
               "・チームラボフォレスト福岡（16歳以上2,400円、年末などは2,700円）：サンダルやヒールでは入れない場所があり、ベビーカーも不可。\n"
               "・屋上の「絶景3兄弟」：すべり台の「すべZO」（いまは1,200円）、吊り下がって進む「つりZO」（13〜64歳、1,800円）、壁を登る「のぼZO」（900円）。天気で止まることがあります。\n"
               "・時間は日によって違います（12月3日（木）は11:00〜19:00、5日（土）は10:00〜19:00、屋上は18:00まで）。その日の時間は公式サイトの営業時間のページで。チケットは3階で現金・カードなど。\n\n"
               "ドームの中を歩く「ドームツアー」（おとな1,800円、60分）もあります。実施日は公式サイトで。",
               "Right in front of Mizuho PayPay Dome, connected to the dome’s deck on the 3rd floor. The FOODHALL on the 3rd floor has ramen, udon, tonkatsu, sushi and more (on Thursday 3 December 2026 most shops 11:00–21:00, Saturday 5 December 11:00–22:00; last orders an hour before closing).\n\n"
               "• Sadaharu Oh Baseball Museum (16+ ¥1,800).\n"
               "• teamLab Forest Fukuoka (16+ ¥2,400; ¥2,700 at peak times such as year-end): sandals and heels are refused in some areas, and no pushchairs.\n"
               "• Rooftop rides: the SuberZO slide (¥1,200 for now), the hanging TsuriZO (ages 13–64, ¥1,800) and the climbing NoboZO (¥900). They stop in bad weather.\n"
               "• Hours change by day (11:00–19:00 on Thursday 3 December, 10:00–19:00 on Saturday 5 December; rooftop until 18:00). Check the official schedule page for your day. Tickets on the 3rd floor, cash or card.\n\n"
               "There is also a Dome Tour inside the stadium (adults ¥1,800, 60 minutes); dates on the official site."),
        gmaps=[gm("BOSS E・ZO FUKUOKA", "BOSS E・ZO FUKUOKA", 33.59504, 130.36377, "BOSS E・ZO FUKUOKA"),
               gm("MARK IS 福岡ももち", "MARK IS Fukuoka Momochi", 33.5936, 130.3610, "MARK IS 福岡ももち")],
        links=[link("official", "BOSS E・ZO 営業時間", "BOSS E・ZO opening hours", U["ezo_sch"], "https://e-zofukuoka.com/en/schedule/"),
               link("official", "BOSS E・ZO 料金", "BOSS E・ZO prices", U["ezo_price"]),
               link("official", "ドームツアー", "Dome Tour (Japanese)", U["dometour"])],
        rows=[row("hours", "ミュージアム・チームラボ 12/3（木）11:00〜19:00、12/5（土）10:00〜19:00（日によって違う）", "Museum and teamLab: 11:00–19:00 Thu 3 Dec, 10:00–19:00 Sat 5 Dec (varies by day)"),
              row("fee", "王貞治ベースボールミュージアム1,800円、チームラボ2,400円（ピーク2,700円）、すべZO1,200円、つりZO1,800円、のぼZO900円", "Oh Museum ¥1,800, teamLab ¥2,400 (peak ¥2,700), SuberZO ¥1,200, TsuriZO ¥1,800, NoboZO ¥900")],
        tip=T("時間・料金・フードホールはBOSS E・ZO FUKUOKAの公式サイト（営業時間のページと料金のページ）、ドームツアーはソフトバンクホークスの公式サイトで確認しました。",
              "Hours, prices and the food hall from BOSS E・ZO’s official site; the Dome Tour from the SoftBank Hawks site.")),

    beach=dict(
        name=T("ももち浜（シーサイドももち海浜公園）", "Momochi beach (Seaside Momochi)"), kind=T("海辺", "Seaside"),
        blurb=T("福岡タワーの前に広がる砂浜。海の上に建つマリゾンの桟橋も。", "A sandy beach in front of Fukuoka Tower, with the Marizon pier standing out over the sea."),
        lat=33.5915, lng=130.3535,
        body=T("東西に1.4kmの砂浜が続く人工の海浜公園で、博多湾に沈む夕日もきれいです（早良区のマップ）。真ん中の、海に突き出た建物が「マリゾン」。浜を歩いてから福岡タワーへ上がると、夕日の時間にちょうど合います。\n\n"
               "泳げるのは夏（例年7月上旬〜9月初旬、東側のみ）。ほかの季節は、波打ちぎわで膝下までの水遊びくらいです。冬は海風が冷たいので、上着を1枚。",
               "A man-made beach of 1.4 km, with sunsets over Hakata Bay (ward map). The building standing out on the water in the middle is Marizon. Walk the sand, then go up Fukuoka Tower in time for sunset.\n\n"
               "Swimming is for summer only (usually early July to early September, east end only); at other times you can paddle up to your knees. The sea wind is cold in winter, so bring a layer."),
        gmaps=[gm("シーサイドももち海浜公園 中央プラザ", "Seaside Momochi central plaza", 33.5915, 130.3535, "シーサイドももち海浜公園")],
        links=[link("official", "シーサイドももち海浜公園", "Seaside Momochi beach park (Japanese)", U["marizon"])],
        rows=[row("fee", "無料", "Free")],
        tip=T("浜のことは早良区のマップと、公園の管理者（マリゾン・博多湾環境整備共同事業体）の公式サイトで確認しました。",
              "From the ward map and the park operator’s official website.")),

    tower=dict(
        name=T("福岡タワー", "Fukuoka Tower"), kind=T("展望タワー・夕日", "Observation tower / sunset"),
        blurb=T("海辺のタワーから、博多湾に沈む夕日と街の灯り。", "From the seaside tower, the sun sets over Hakata Bay and the city lights come on."),
        lat=33.59327, lng=130.35149,
        body=T("博多湾に面した、福岡でいちばん高いタワーです。展望室からは、海と能古島、街の向こうの山並みまで見渡せます。夕日の30分ほど前に上がると、明るい景色と夕焼けと夜景を続けて見られます。\n\n"
               "晩ごはんは、BOSS E・ZO の The FOODHALL（平日は21:00まで、土曜は22:00まで）か、となりの MARK IS 福岡ももち（レストランは11:00〜22:00）で。屋台に行くなら、福岡タワー南口のバス停から西鉄バス302番で天神へ（20分ほど、260円）、306・312番の博多駅行きで祇園町へ（中洲の屋台・キャナルシティへ）。",
               "The tallest tower in Fukuoka, right on Hakata Bay. From the observation deck you see the sea, Nokonoshima Island and the hills beyond the city. Go up about half an hour before sunset to see daylight, the sunset and the night view in one go.\n\n"
               "For dinner, try The FOODHALL at BOSS E・ZO (until 21:00 on weekdays, 22:00 on Saturdays) or MARK IS Fukuoka Momochi next door (restaurants 11:00–22:00). For yatai, take Nishitetsu bus 302 from the Fukuoka Tower Minamiguchi stop to Tenjin (about 20 minutes, ¥260), or 306 / 312 towards Hakata Station to Gionmachi (for the Nakasu yatai and Canal City)."),
        gmaps=[gm("福岡タワー", "Fukuoka Tower", 33.59327, 130.35149, "福岡タワー"),
               gm("福岡タワー南口バス停", "Fukuoka Tower Minamiguchi bus stop", 33.59171, 130.35165, "福岡タワー南口 バス停")],
        links=[link("official", "福岡タワー 料金・営業時間", "Fukuoka Tower hours and prices (official)", U["tower"]),
               link("timetable", "福岡タワー アクセス（バス）", "Fukuoka Tower access by bus (Japanese)", U["tower_access"])],
        rows=[row("hours", "9:30〜22:00（最終入館21:30）", "9:30–22:00 (last entry 21:30)"),
              row("fee", "大人1,000円（現金・クレジットカード・QRコード決済）", "Adults ¥1,000 (cash, credit card, QR payment)"),
              row("bus", "福岡タワー南口→天神 302番：平日17:41・18:06、土曜17:47・18:19（260円）", "Tower Minamiguchi → Tenjin, bus 302: weekdays 17:41, 18:06; Saturdays 17:47, 18:19 (¥260)"),
              SUN],
        tip=T("料金と時間は福岡タワーの公式サイト、日の入りは国立天文台（福岡）、バスは乗換案内（2026年12月3日・5日）、晩ごはんの店の時間はBOSS E・ZOとMARK ISの公式サイトで確認しました。",
              "Prices and hours from the tower’s official site; sunsets from the National Astronomical Observatory; buses from a route planner for 3 and 5 December 2026; restaurant hours from BOSS E・ZO and MARK IS.")),
)

C = dict(
    file="fukuoka-momochi.json", course="late",
    order=["nishijin", "momiji", "genko", "museum", "ezo", "beach", "tower"],
    spots=dict(
        nishijin=dict(
            pre=T("昔の城下町の西の入口・西新の商店街から、1482年からの八幡宮、モンゴル軍に備えた石の防塁、金印の博物館へ。お昼はドームの前のフードホール。午後は野球の博物館や屋上の遊び、海辺の砂浜を歩いて、最後は福岡タワーから博多湾の夕日。\n\n"
                  "天神から地下鉄空港線で西新へ（平日9:40→9:48、土曜9:41→9:48、260円）。博多駅からは平日9:31→9:44、土曜9:35→9:48。",
                  "From Nishijin’s shopping streets at the old western entrance to the castle town, to a shrine founded in 1482, a stone wall built against the Mongols and the museum of the Gold Seal. Lunch in the food hall by the dome; in the afternoon, the baseball museum or the rooftop rides, a walk on the beach, and finally sunset over Hakata Bay from Fukuoka Tower.\n\n"
                  "From Tenjin, the Kuko subway line to Nishijin (weekdays 9:40 → 9:48, Saturdays 9:41 → 9:48, ¥260). From Hakata: weekdays 9:31 → 9:44, Saturdays 9:35 → 9:48."),
            caution=T("月曜は福岡市博物館が休み", "Fukuoka City Museum closed Mondays"),
            notices=[N_DOME],
            time=(DEP, "9:40（天神）", "9:40 (Tenjin)")),
        momiji=dict(pre=T("商店街を南西へ歩いて15分ほど（西新駅4番出口から14分）。", "About 15 minutes’ walk south-west through the shopping streets (14 minutes from Nishijin Station exit 4)."),
                    notices=[N_MOMIJI], time=(VIS, "10:35〜11:05", "10:35–11:05")),
        genko=dict(pre=T("北へ歩いて10分ほど。", "About ten minutes’ walk north."), time=(VIS, "11:15〜11:30", "11:15–11:30")),
        museum=dict(pre=T("防塁から北へ歩いて10分ほど。", "About ten minutes’ walk north of the wall."), notices=[N_KININ], time=(VIS, "11:40〜13:05", "11:40–13:05")),
        ezo=dict(pre=T("博物館から東へ歩いて15分ほど。バスなら博物館南口から301番（平日13:05→みずほPayPayドーム13:10、210円）。",
                       "About 15 minutes’ walk east from the museum, or bus 301 from Hakubutsukan-minamiguchi (weekdays 13:05 → Mizuho PayPay Dome 13:10, ¥210)."),
                 notices=[N_TSURI, N_DOME], time=(VIS, "13:20〜15:45（お昼を含む）", "13:20–15:45 (including lunch)")),
        beach=dict(pre=T("ドームの西側から海辺へ出て、浜沿いを福岡タワーの方へ歩いて15分ほど。", "From the west side of the dome down to the shore, then about 15 minutes along the beach towards Fukuoka Tower."),
                   time=(VIS, "16:00〜16:35", "16:00–16:35")),
        tower=dict(pre=T("12月なら16:40に上がると、17:10ごろの日の入りに間に合います。春から秋は日の入りが遅いので、浜でゆっくりしてから上がってください。",
                         "In December, going up at 16:40 catches the sunset around 17:10. From spring to autumn the sun sets later, so spend longer on the beach first."),
                   notices=[N_TOWER_OFF], time=(VIS, "16:40〜17:45（12月の日の入りは17:10ごろ）", "16:40–17:45 (December sunset around 17:10)")),
    ),
)


def sections(N):
    return [{"first": 1, "last": N["genko"], "area": T("西新", "Nishijin"), "title": T("商店街と八幡宮、元寇の防塁", "Shopping streets, a shrine and the Mongol-invasion wall")},
            {"first": N["museum"], "last": N["ezo"], "area": T("ももち・地行浜", "Momochi / Jigyohama"), "title": T("金印の博物館と、ドームの前でお昼", "The Gold Seal museum and lunch by the dome")},
            {"first": N["beach"], "last": N["tower"], "area": T("ももち浜", "Momochi beach"), "title": T("砂浜を歩いて、タワーから夕日", "The beach, then sunset from the tower")}]


def hints(N, h, ns):
    return [
        h("ezo", {"none": ns("museum")},
          "博物館に寄らない日（月曜など）は、防塁から歩いてドームの方へ。早めのお昼にして、屋上の絶景3兄弟（12月3日は11:00から）へ。",
          "Not visiting the museum (closed Mondays)? Walk from the wall towards the dome, have an early lunch and try the rooftop rides (from 11:00 on 3 December)."),
        h("beach", {"none": ns("ezo")},
          "BOSS E・ZO に寄らない日は、MARK IS 福岡ももちのレストラン（11:00〜22:00）でお昼にして、浜でゆっくり。",
          "Skipping BOSS E・ZO? Have lunch at the MARK IS restaurants (11:00–22:00) and take your time on the beach."),
    ]


build(MID, "build_fukuoka_momochi_data.py", C, S, PHOTOS, SOURCES, sections, hints, fixed=("nishijin", "tower"),
      note="福岡 ももちと西新の1日（fukuoka-momochi/ のページ専用。形は eizan-line.json と同じ）。天神9:40→西新→紅葉八幡宮→元寇防塁→福岡市博物館→BOSS E・ZO（お昼）→ももち浜→福岡タワー（夕日）。",
      photo_note="写真は images/fukuoka-momochi/（nishijin-1・2 と tower-1 はオーナーの写真、<id>-w<n>.jpg は Wikimedia Commons、一覧は scripts/fukuoka_momochi_web_photos.json）。")
