#!/usr/bin/env python3
"""福岡 志賀島の1日（shikanoshima）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_shikanoshima_data.py   （そのあと python3 scripts/sync_shikanoshima.py）
- data/routes/shikanoshima.json … 博多ふ頭9:40の市営渡船→志賀島10:10→志賀海神社→歩いて潮見公園の展望台→休暇村志賀島（お昼・温泉）と勝馬の海→バスで金印公園→17:00の船で博多ふ頭（冬は船の上で日の入り）（5か所）
- 2026-11-30 に福岡市内を分けたときに新しく作ったマップ。共通の部品（T・gm・row・build など）は scripts/build_fukuoka_city_data.py にある
- 志賀海神社→潮見公園→休暇村の歩きは、福岡市の「志賀島ハイキングコース」の時刻（10:20 神社→11:00 火焔塚→11:25 潮見公園→12:40 休暇村）に合わせた
- 海の中道海浜公園とマリンワールドは入れていない（同じ日に島を歩くと時間が足りないため。別のマップの候補）
- 早朝のコースは作っていない（ひどく混む場所がなく、船とバスの本数に合わせる1日のため）
- 文章は中立に（オーナーの体験の話は書かない）。文章・料金・時刻・出典はこのファイルの中（データを直接直さない）
- 写真：すべて Wikimedia Commons（<id>-w<番号>.jpg、scripts/shikanoshima_web_photos.json）。オーナーの写真はまだない
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_fukuoka_city_data import T, gm, link, row, notice, q, web_photos, sources, build, SUN, SUN_SOURCES, DEP, VIS, D1, D2

MID = "shikanoshima"
W, w = web_photos(MID)
PHOTOS = {
    "bayside": [w("bayside", 1), w("bayside", 3), w("bayside", 2), w("bayside", 4)],
    "shikaumi": [w("shikaumi", 1), w("shikaumi", 2), w("shikaumi", 3), w("shikaumi", 4), w("shikaumi", 5)],
    "shiomi": [w("shiomi", 2), w("shiomi", 1), w("shiomi", 3)],
    "kyuka": [w("katsuma", 1), w("katsuma", 2), w("katsuma", 3), w("katsuma", 4), w("katsuma", 5)],
    "kinin": [w("kinin", 1), w("kinin", 2), w("kinin", 3)],
}

U = dict(
    ferry="https://www.city.fukuoka.lg.jp/kowan/kyakusen/hakata-port/hyo.html", ferry_qa="https://www.city.fukuoka.lg.jp/kowan/kyakusen/hakata-port/qa_1.html",
    ferry_insta="https://www.instagram.com/fukuoka.shieitosen/",
    hiking="https://www.city.fukuoka.lg.jp/jutaku-toshi/chiikikotsu/machi/shikanosimahaikinngu.html",
    bus1="https://www.city.fukuoka.lg.jp/jutaku-toshi/chiikikotsu/machi/documents/shikanoshima2025_hp.pdf",
    shikaumi="http://www.shikaumi-jinja.jp/", shikaumi_cr="https://www.crossroadfukuoka.jp/spot/12517",
    cycle="https://shikashima-cycle.fun/", cycle_rent="https://shikashima-cycle.fun/rent/",
    shiomi="https://www.crossroadfukuoka.jp/spot/12438", course="https://www.crossroadfukuoka.jp/course/shikanoshima",
    qk_fac="https://www.qkamura.or.jp/shikano/facilities/", qk_spa="https://www.qkamura.or.jp/shikano/hotspring/", qk_faq="https://www.qkamura.or.jp/shikano/faq/",
    qk_term="https://www.qkamura.or.jp/term/use.asp", qk_en="https://hotel.qkamura.or.jp/en/faq/",
    katsuma="https://www.crossroadfukuoka.jp/spot/12378",
    kinin="https://yokanavi.com/spots/26826", kinin_cr="https://www.crossroadfukuoka.jp/spot/12490",
)
SOURCES = sources([
    ("天神→博多ふ頭（バス） 平日", q("天神", "博多ふ頭/西鉄バス", D1, "09:00"), "西鉄バス90番 天神ソラリアステージ前 9:07→博多ふ頭9:19、210円"),
    ("天神→博多ふ頭（バス） 土曜", q("天神", "博多ふ頭/西鉄バス", D2, "09:00"), "90番 9:07→9:18、210円"),
    ("博多駅→博多ふ頭（バス） 平日", q("博多駅(Ａ・Ｅ・Ｆ)/西鉄バス", "博多ふ頭/西鉄バス", D1, "08:45"), "99番 8:52→9:09、260円（次の9:27→9:45は9:40の船に間に合わない）"),
    ("博多駅→博多ふ頭（バス） 土曜", q("博多駅(Ａ・Ｅ・Ｆ)/西鉄バス", "博多ふ頭/西鉄バス", D2, "08:45"), "99番 9:02→9:18、260円"),
    ("市営渡船のQ&A", U["ferry_qa"], "博多駅センタービル前（E）のりばから99番、天神（2A）のりばから90番。自転車も乗せられる（予約不要）"),
    ("福岡市営渡船 時刻表・運賃", U["ferry"], "2026年11月19日更新。博多→志賀島30分。月〜土・日祝とも博多9:40→志賀島10:10。志賀島発 月〜土 15:40・17:00・19:20…、日祝 15:30・16:20・16:50・18:10…。博多〜志賀島 大人680円。運航状況は「九州のりもの info.com」が一時利用不可のため、博多旅客待合所 092-291-1084 か市営渡船のInstagram"),
    ("志賀島ハイキングコース（福岡市）", U["hiking"], "更新日2025年4月1日。9:40博多→10:10志賀島港→10:20志賀海神社（20分）→11:00火焔塚→11:25潮見公園（15分）→（60分）→12:40休暇村志賀島。路線バス志賀島島内線（1番）"),
    ("志賀島の路線バス1番（福岡市、2025年3月15日時点）", U["bus1"], "志賀島→金印塚210円、休暇村志賀島280円、勝馬340円。勝馬発（平日）12:54・15:20・16:32…、（土日祝）13:29・15:19・17:29。乗換案内の2026年12月の時刻と一致"),
    ("勝馬→金印塚（バス） 平日", q("勝馬/西鉄バス", "金印塚/西鉄バス", D1, "15:10"), "1番 15:20→15:32"),
    ("勝馬→金印塚（バス） 土曜", q("勝馬/西鉄バス", "金印塚/西鉄バス", D2, "15:10"), "1番 15:19→15:31"),
    ("志賀海神社 公式", U["shikaumi"], "開門6時・閉門5時半（境内の案内図）。「海神の総本社」「龍の都」、博多湾の総鎮守。御潮井で左・右・左と清める。生理中・生後100日以内・妊娠中の方の参拝は極力控えるよう案内。志賀島渡船場より徒歩10分"),
    ("志賀海神社（クロスロードふくおか）", U["shikaumi_cr"], "鹿の角を1万点以上集めた御堂"),
    ("シカシマサイクル 料金", U["cycle_rent"], "クロスバイク・MTB 3,000円／3時間、E-BIKE 4,500円／3時間。ヘルメットと鍵は無料、保証金あり"),
    ("シカシマサイクル 公式", U["cycle"], "営業時間9:00-18:00、定休日不定休。9時〜11時に借り始める人は予約できる"),
    ("潮見公園（クロスロードふくおか）", U["shiomi"], "標高170mで島内で最も高い、360度のパノラマ。西鉄バス「志賀島」から徒歩約35分"),
    ("志賀島の自転車モデルコース（クロスロードふくおか）", U["course"], "潮見公園展望台：晴れた日は博多湾全体、能古島と志賀島の間の船。空気が澄んだ日は小呂島・壱岐・沖ノ島まで"),
    ("休暇村志賀島 施設", U["qk_fac"], "ランチ 11:30〜13:00（日祝は13:30まで）、定休日なし。おさしみ御膳3,100円・天刺定食2,100円・サザエ丼セット1,800円など"),
    ("休暇村志賀島 FAQ", U["qk_faq"], "ランチ 平日・土曜11:30〜13:30（13:00ラストオーダー）、日祝11:30〜14:00（13:30ラストオーダー）。バスタオルはレンタル200円、フェイスタオルは販売200円。カード可、電子マネー・QR決済は不可。島内にコンビニなし"),
    ("休暇村志賀島 温泉", U["qk_spa"], "日帰り入浴 11時〜15時（最終受付14時）、大人750円、毎月第3火曜休み"),
    ("休暇村 利用規則", U["qk_term"], "大浴場：刺青（タトゥー・シール等を含む）の方は入場不可。ただし他のお客様から刺青が見えない状態である場合はこの限りではない。宿泊者以外にも適用"),
    ("休暇村 FAQ（英語）", U["qk_en"], "You can use the public baths and pools if you cover your tattoos with tattoo cover seals."),
    ("勝馬海水浴場（クロスロードふくおか）", U["katsuma"], "島の最北端の海水浴場、水質AA。潮が引くと道が現れ周りの小さな島へ渡れる"),
    ("金印公園（よかなび）", U["kinin"], "天明4年（1784）、志賀島の農民甚兵衛が大石の下から「漢委奴國王」金印を発見したと伝えられる所。西鉄バス（1番）「金印塚」からすぐ"),
    ("金印公園（クロスロードふくおか）", U["kinin_cr"], "金印は福岡市博物館で展示。記念碑は大正11年（1922）"),
    ("博多ふ頭→天神（バス） 平日", q("博多ふ頭/西鉄バス", "天神", D1, "17:30"), "63番 17:38→天神ワンビル前17:50、210円"),
    ("博多ふ頭→天神（バス） 土曜", q("博多ふ頭/西鉄バス", "天神", D2, "17:30"), "63番 17:49→天神ワンビル前18:00"),
    ("博多ふ頭→博多駅（バス） 平日", q("博多ふ頭/西鉄バス", "博多駅", D1, "17:30"), "48-1番 17:39→17:57、260円"),
    ("博多ふ頭→博多駅（バス） 土曜", q("博多ふ頭/西鉄バス", "博多駅", D2, "17:30"), "47番 17:43→18:00、260円"),
] + SUN_SOURCES)

N_FERRY = notice(
    "船の運航状況は電話かInstagramで", "Check the ferry by phone or Instagram",
    "風の強い日は運休することがあります。いつもの運航情報サイト「九州のりもの info.com」が一時使えないため、福岡市は博多旅客待合所（092-291-1084）か市営渡船のInstagramで確かめるよう案内しています。",
    "Ferries can be cancelled in strong wind. The usual status website is temporarily down, so Fukuoka City asks you to call the Hakata terminal (092-291-1084) or check the city ferry’s Instagram.",
    U["ferry"])
N_BATH = notice(
    "毎月第3火曜は休暇村の温泉が休み", "Kyukamura’s bath closes on the third Tuesday",
    "日帰り入浴は毎月第3火曜日がお休みです（2026年12月15日、2027年1月19日など）。",
    "The day bath is closed on the third Tuesday of each month (e.g. 15 December 2026, 19 January 2027).",
    U["qk_spa"])

S = dict(
    bayside=dict(
        name=T("博多ふ頭（ベイサイドプレイス博多）", "Hakata Port (Bayside Place Hakata)"), kind=T("船乗り場・スタート", "Ferry terminal / start"),
        blurb=T("赤い博多ポートタワーの下から、市営渡船で志賀島へ30分。", "From under the red Hakata Port Tower, the city ferry takes 30 minutes to Shikanoshima."),
        lat=33.6045, lng=130.398,
        body=T("志賀島（しかのしま）へは、博多ふ頭第1ターミナルから市営渡船で30分（西戸崎（さいとざき）に寄ります）。片道大人680円。自転車も乗せられます（予約不要）。\n\n"
               "船は朝の9:40のあと昼まで少ないので、この船に乗るのがおすすめです。帰りは志賀島17:00発（日祝は16:50発）。冬は、船の上で博多湾に日が沈みます。\n\n"
               "・天神から：天神ソラリアステージ前のバス停（2A）から西鉄バス90番（平日9:07→9:19、土曜9:07→9:18、210円）。\n"
               "・博多駅から：博多駅センタービル前（E）から99番（平日8:52→9:09、土曜9:02→9:18、260円）。平日は次の便だと船に間に合いません。",
               "Shikanoshima is 30 minutes by city ferry from Hakata Port Terminal 1 (calling at Saitozaki). ¥680 one way. You can bring a bicycle (no booking needed).\n\n"
               "After the 9:40 boat there are few until midday, so this is the one to catch. Back from Shikanoshima at 17:00 (16:50 on Sundays and holidays); in winter the sun sets over Hakata Bay while you are on board.\n\n"
               "• From Tenjin: Nishitetsu bus 90 from the Tenjin Solaria Stage stop (2A) (weekdays 9:07 → 9:19, Saturdays 9:07 → 9:18, ¥210).\n"
               "• From Hakata Station: bus 99 from Hakata Station Center Building (E) (weekdays 8:52 → 9:09, Saturdays 9:02 → 9:18, ¥260). On weekdays the next bus is too late for the boat."),
        gmaps=[gm("博多ふ頭第1ターミナル", "Hakata Port Terminal 1", 33.6045, 130.398, "博多ふ頭第1ターミナル")],
        links=[link("timetable", "福岡市営渡船 時刻表・運賃", "City ferry timetable and fares (Japanese)", U["ferry"]),
               link("info", "市営渡船の運航状況（Instagram）", "City ferry status (Instagram)", U["ferry_insta"])],
        rows=[row("ferry", "博多9:40→志賀島10:10（毎日）。志賀島17:00→博多17:30（日祝は16:50→17:20）", "Hakata 9:40 → Shikanoshima 10:10 (daily). Back 17:00 → 17:30 (Sundays and holidays 16:50 → 17:20)"),
              row("fee", "博多〜志賀島 片道 大人680円", "Hakata–Shikanoshima ¥680 one way")],
        tip=T("船は福岡市のページ（2026年11月19日更新）、バスは乗換案内（2026年12月3日・5日）と市営渡船のQ&Aで確認しました。",
              "Ferry from Fukuoka City (updated 19 November 2026); buses from a route planner for 3 and 5 December 2026 and the city ferry Q&A.")),

    shikaumi=dict(
        name=T("志賀海神社（しかうみじんじゃ）", "Shikaumi Shrine"), kind=T("神社・海の神", "Shrine of the sea gods"),
        blurb=T("「海神の総本社」。小高い丘の上の境内に、1万本を超える鹿の角を納めた御堂。", "“Head shrine of the sea gods”, on a low hill, with a hall holding over 10,000 deer antlers."),
        lat=33.66722, lng=130.31379,
        body=T("神代から「海神の総本社」「龍の都」と呼ばれ、博多湾の総鎮守とされてきた神社です（神社の公式サイト）。船着き場から歩いて10分。石段を上がると、境内からは博多湾と海の中道が見えます。奉納された1万本を超える鹿の角を集めた御堂も（福岡市のページ）。\n\n"
               "お参りの前に、入口の「御潮井（おしおい）」の砂で左・右・左と体を清めるのがこの神社の作法です。神社は、生理中・妊娠中の方と生後100日以内の子どもの参拝はなるべく控えてほしいと案内しています。開門6:00、閉門17:30。\n\n"
               "・自転車で島を回りたい人は、鳥居のそばの「シカシマサイクル」で（9:00〜18:00、不定休。クロスバイク3,000円・電動アシスト4,500円、どちらも3時間。9〜11時に借りる人は予約可）。島を1周すると約12kmです。",
               "Since mythical times this has been called the head shrine of the sea gods and the “capital of dragons”, guardian of Hakata Bay (shrine website). Ten minutes’ walk from the pier and up the stone steps, the grounds look out over Hakata Bay and the Uminonakamichi sandbar. A hall holds more than 10,000 deer antlers offered to the shrine (Fukuoka City).\n\n"
               "Before praying, purify yourself with sand from the O-shioi at the entrance: left, right, left. The shrine asks people who are menstruating or pregnant, and babies under 100 days, to avoid visiting if possible. Gates open 6:00–17:30.\n\n"
               "• To ride round the island instead, Shikashima Cycle by the torii rents bikes (9:00–18:00, irregular closing days; cross bike ¥3,000, e-bike ¥4,500, both for 3 hours; bookable if you start 9–11). The loop is about 12 km."),
        gmaps=[gm("志賀海神社", "Shikaumi Shrine", 33.66722, 130.31379, "志賀海神社"),
               gm("志賀島旅客待合所（船着き場）", "Shikanoshima ferry pier", 33.66169, 130.31376, "志賀島旅客待合所"),
               gm("シカシマサイクル", "Shikashima Cycle", 33.6655, 130.3132, "シカシマサイクル")],
        links=[link("official", "志賀海神社（公式）", "Shikaumi Shrine (official, Japanese)", U["shikaumi"]),
               link("official", "シカシマサイクル 料金", "Shikashima Cycle prices (Japanese)", U["cycle_rent"])],
        rows=[row("hours", "開門 6:00〜17:30", "Gates 6:00–17:30"), row("fee", "境内は無料", "Grounds free")],
        tip=T("由緒と作法と時間は志賀海神社の公式サイト、鹿の角は福岡市と福岡県の観光サイト、自転車はシカシマサイクルの公式サイトで確認しました。",
              "History, customs and hours from the shrine’s website; the antlers from Fukuoka City and the prefecture’s tourism site; bikes from Shikashima Cycle’s website.")),

    shiomi=dict(
        name=T("潮見公園（しおみこうえん）の展望台", "Shiomi Park lookout"), kind=T("島でいちばん高い展望台", "The island’s highest lookout"),
        caution=T("上りと下りの山道が続きます。歩きやすい靴と水を", "Hill paths up and down; wear good shoes and bring water"),
        blurb=T("標高170m、島でいちばん高い場所。博多湾と海の中道、玄界灘の島々まで360度。", "At 170 m, the island’s highest point: a 360-degree view of Hakata Bay, the sandbar and the islands of the Genkai Sea."),
        lat=33.67486, lng=130.30665,
        body=T("島のまん中の山の上にある公園で、展望台からは360度の眺め（福岡県の観光サイト）。晴れた日は博多湾の全体と、能古島との間を行き来する船。空気の澄んだ日は、玄界灘の小呂島（おろのしま）や壱岐まで見えることもあります。\n\n"
               "福岡市の「志賀島ハイキングコース」では、志賀海神社から火焔塚（かえんづか）を経て65分ほどで展望台、そこから60分ほど歩いて北の休暇村志賀島へ下ります。島内にコンビニはないので、飲み物は港で用意しておくと安心です。",
               "A park on the hilltop in the middle of the island, with a 360-degree view from its lookout (prefecture tourism site): on a clear day the whole of Hakata Bay and the boats crossing to Nokonoshima, and on very clear days even Oronoshima and Iki in the Genkai Sea.\n\n"
               "Fukuoka City’s Shikanoshima hiking course takes about 65 minutes from Shikaumi Shrine to the lookout via Kaenzuka, then about 60 minutes down to Kyukamura Shikanoshima in the north. There is no convenience store on the island, so get drinks at the port."),
        gmaps=[gm("潮見公園展望台", "Shiomi Park lookout", 33.67486, 130.30665, "潮見公園展望台 志賀島")],
        links=[link("info", "志賀島ハイキングコース（福岡市）", "Shikanoshima hiking course (Fukuoka City, Japanese)", U["hiking"]),
               link("info", "潮見公園（福岡県の観光サイト）", "Shiomi Park (Fukuoka tourism site)", U["shiomi"])],
        rows=[row("fee", "無料", "Free")],
        tip=T("眺めは福岡県の観光サイト、歩く時間は福岡市のハイキングコースのページ（2025年4月1日更新）で確認しました。",
              "View from the prefecture’s tourism site; walking times from Fukuoka City’s hiking course page (updated 1 April 2025).")),

    kyuka=dict(
        name=T("休暇村志賀島と勝馬（かつま）の海", "Kyukamura Shikanoshima and Katsuma beach"), kind=T("お昼・温泉・海", "Lunch / hot spring / beach"),
        caution=T("タトゥーは見えないように隠せる場合だけ入浴可。ランチのラストオーダーは13:00（日祝13:30）", "Tattoos must be fully covered to bathe. Lunch last order 13:00 (13:30 Sundays and holidays)"),
        blurb=T("海の見える宿でサザエ丼のお昼と温泉。目の前は島の北の端の砂浜、沖に小さな島。", "Lunch of turban-shell rice and a hot-spring bath at a seaside lodge, with the island’s northern beach and an islet in front."),
        lat=33.68321, lng=130.29063,
        body=T("島の北の端にある宿で、日帰りでもお昼と温泉が使えます。\n\n"
               "・お昼（レストラン）：11:30から。ラストオーダーは13:00（日祝は13:30）。サザエ丼セット1,800円、天刺定食2,100円、おさしみ御膳3,100円など。カードは使えますが、電子マネーとQRコード決済は使えません。\n"
               "・日帰り入浴：11:00〜15:00（最終受付14:00）、大人750円。毎月第3火曜日は休み。バスタオルはレンタル200円、フェイスタオルは販売200円なので、持っていくと安く済みます。\n"
               "・タトゥー：大浴場は、ほかのお客さんから見えないように隠せる場合だけ入れます（休暇村の利用規則。英語の案内では、カバーシールで隠せば入れるとしています）。\n\n"
               "宿の前は、島の最北端の勝馬海水浴場。水がきれいで、潮が引くと沖の小さな島まで歩いて渡れる道が現れます（福岡県の観光サイト）。",
               "A lodge at the north end of the island where day visitors can have lunch and a hot-spring bath.\n\n"
               "• Lunch (restaurant): from 11:30, last order 13:00 (13:30 on Sundays and holidays). Sazae-don (turban shell on rice) set ¥1,800, tempura-and-sashimi set ¥2,100, sashimi set ¥3,100 and more. Cards accepted; no e-money or QR payment.\n"
               "• Day bath: 11:00–15:00 (last entry 14:00), adults ¥750. Closed on the third Tuesday of each month. Bath towels are ¥200 to rent and face towels ¥200 to buy, so bring your own.\n"
               "• Tattoos: you may use the bath only if your tattoos cannot be seen by other guests (Kyukamura rules; their English FAQ says covering them with cover seals is fine).\n\n"
               "In front is Katsuma beach at the island’s northern tip, with very clear water; at low tide a path appears out to the islet offshore (prefecture tourism site)."),
        gmaps=[gm("休暇村志賀島", "Kyukamura Shikanoshima", 33.68321, 130.29063, "休暇村志賀島"),
               gm("勝馬海水浴場", "Katsuma beach", 33.6865, 130.2925, "勝馬海水浴場")],
        links=[link("official", "休暇村志賀島 施設とランチ", "Kyukamura Shikanoshima: facilities and lunch (Japanese)", U["qk_fac"], "https://hotel.qkamura.or.jp/en/shikanoshima/"),
               link("official", "休暇村志賀島 温泉", "Kyukamura Shikanoshima: hot spring (Japanese)", U["qk_spa"])],
        notices=[N_BATH],
        rows=[row("hours", "ランチ 11:30〜（ラストオーダー13:00、日祝13:30）。日帰り入浴 11:00〜15:00（最終受付14:00）、第3火曜休み", "Lunch from 11:30 (last order 13:00; 13:30 Sun/holidays). Day bath 11:00–15:00 (last entry 14:00), closed third Tuesday"),
              row("fee", "日帰り入浴 大人750円", "Day bath ¥750")],
        tip=T("ランチ・温泉・支払い・タトゥーの決まりは休暇村の公式サイト（施設・温泉・よくある質問・利用規則）、海水浴場は福岡県の観光サイトで確認しました。",
              "Lunch, bath, payment and tattoo rules from Kyukamura’s official site; the beach from the prefecture’s tourism site.")),

    kinin=dict(
        name=T("金印公園（きんいんこうえん）", "Kinin Park (Gold Seal Park)"), kind=T("史跡・海の眺め", "Historic site / sea view"),
        blurb=T("国宝の金印「漢委奴國王」が見つかったと伝わる場所。海の向こうに能古島と福岡の街。", "Where the national-treasure Gold Seal is said to have been found, looking across the water to Nokonoshima and the city."),
        lat=33.66039, lng=130.30113,
        body=T("1784年（天明4年）、島の農民・甚兵衛が大きな石の下から金印「漢委奴國王（かんのわのなのこくおう）」を見つけたと伝わる場所です（よかなび）。丘の上に記念碑（1922年）があり、階段を上ると博多湾の向こうに能古島と福岡の街が見えます。金印の本物は福岡市博物館にあります。\n\n"
               "公園からは海沿いの道を東へ歩いて20分ほどで、船着き場に戻れます。港のまわりでは、島でとれたサザエやわかめ、干物も売っています（福岡県の観光サイトのモデルコース）。",
               "The spot where, in 1784, a farmer named Jinbei is said to have found the Gold Seal under a large stone (Yokanavi). A monument from 1922 stands on the slope, and from the steps you look across Hakata Bay to Nokonoshima and the city. The real seal is in the Fukuoka City Museum.\n\n"
               "From the park, walk east along the shore road for about 20 minutes back to the pier. Around the port you can buy the island’s turban shells, wakame seaweed and dried fish (prefecture tourism site’s model course)."),
        gmaps=[gm("金印公園", "Kinin Park", 33.66039, 130.30113, "金印公園 志賀島"),
               gm("志賀島旅客待合所（船着き場）", "Shikanoshima ferry pier", 33.66169, 130.31376, "志賀島旅客待合所")],
        links=[link("info", "金印公園（よかなび）", "Kinin Park (Yokanavi)", U["kinin"]),
               link("timetable", "福岡市営渡船 時刻表", "City ferry timetable (Japanese)", U["ferry"])],
        rows=[row("fee", "無料", "Free"),
              row("ferry", "帰りの船 志賀島17:00→博多ふ頭17:30（日祝は16:50→17:20）", "Ferry back: Shikanoshima 17:00 → Hakata Port 17:30 (Sundays and holidays 16:50 → 17:20)"),
              row("bus", "博多ふ頭→天神 63番（平日17:38、土曜17:49）、→博多駅（平日17:39、土曜17:43）", "Hakata Port → Tenjin bus 63 (weekdays 17:38, Saturdays 17:49); → Hakata Station (weekdays 17:39, Saturdays 17:43)"),
              SUN],
        tip=T("金印公園はよかなびと福岡県の観光サイト、船は福岡市のページ、バスは乗換案内（2026年12月3日・5日）、日の入りは国立天文台で確認しました。",
              "The park from Yokanavi and the prefecture’s tourism site; the ferry from Fukuoka City; buses from a route planner for 3 and 5 December 2026; sunsets from the National Astronomical Observatory.")),
)

C = dict(
    file="shikanoshima.json", course="late",
    order=["bayside", "shikaumi", "shiomi", "kyuka", "kinin"],
    spots=dict(
        bayside=dict(
            pre=T("博多湾を船で30分。海の神の神社から山道を上って、島でいちばん高い展望台へ。北の端の宿で海を見ながらお昼と温泉、金印が見つかった浜を歩いて、帰りは夕方の船。冬なら、船の上で博多湾に日が沈みます。\n\n"
                  "9:40の船に乗ります。天神からはバス90番（平日9:07、土曜9:07発）、博多駅からはバス99番（平日8:52、土曜9:02発）で博多ふ頭へ。",
                  "Thirty minutes across Hakata Bay by boat. From the shrine of the sea gods, a hill path up to the island’s highest lookout; lunch and a hot-spring bath with a sea view at the northern tip; the shore where the Gold Seal was found; and the evening boat back. In winter, the sun sets over the bay while you cross.\n\n"
                  "Catch the 9:40 boat: bus 90 from Tenjin (9:07 weekdays and Saturdays) or bus 99 from Hakata Station (8:52 weekdays, 9:02 Saturdays) to Hakata Port."),
            caution=T("第3火曜は休暇村の温泉が休み。風の強い日は船の運航を確認", "Kyukamura’s bath closed third Tuesday. Check the ferry on windy days"),
            notices=[N_FERRY], time=(DEP, "9:40（船）", "9:40 (ferry)")),
        shikaumi=dict(pre=T("志賀島に10:10着。船着き場から北へ歩いて10分ほど。", "Arrive at 10:10; about ten minutes’ walk north from the pier."),
                      time=(VIS, "10:20〜10:50", "10:20–10:50")),
        shiomi=dict(pre=T("神社から山道を上り、火焔塚（11:00ごろ）を経て展望台へ（福岡市のハイキングコースの時刻）。",
                          "Up the hill path from the shrine, past Kaenzuka (around 11:00), to the lookout (times from the city’s hiking course)."),
                    time=(VIS, "11:25〜11:40", "11:25–11:40")),
        kyuka=dict(pre=T("展望台から北へ、60分ほど歩いて下ります。12:40ごろ着いて、まずお昼（ラストオーダー13:00）。そのあと温泉（最終受付14:00）、宿の前の浜へ。",
                         "About 60 minutes’ walk down to the north. Arrive around 12:40 and have lunch first (last order 13:00), then the bath (last entry 14:00) and the beach in front."),
                   time=(VIS, "12:40〜15:15", "12:40–15:15")),
        kinin=dict(pre=T("「勝馬」のバス停から1番の西戸崎行きで「金印塚」へ（平日15:20→15:32、土日祝15:19→15:31）。平日は12:54のあと15:20までバスがありません。公園から船着き場までは歩いて20分ほど。17:00の船（日祝は16:50）で博多ふ頭へ。",
                         "From the Katsuma stop, bus 1 towards Saitozaki to Kinin-zuka (weekdays 15:20 → 15:32, weekends and holidays 15:19 → 15:31). On weekdays there is no bus between 12:54 and 15:20. From the park it is about 20 minutes on foot to the pier; take the 17:00 boat (16:50 on Sundays and holidays) to Hakata Port."),
                   time=(VIS, "15:32〜16:15（船は17:00）", "15:32–16:15 (boat at 17:00)")),
    ),
)


def sections(N):
    return [{"first": 1, "last": N["shikaumi"], "area": T("博多ふ頭・志賀島", "Hakata Port / Shikanoshima"), "title": T("船で30分、海の神の神社へ", "Thirty minutes by boat to the shrine of the sea gods")},
            {"first": N["shiomi"], "last": N["kyuka"], "area": T("島の山と北の端", "The hill and the northern tip"), "title": T("展望台から歩いて下り、海辺でお昼と温泉", "Down from the lookout to lunch and a bath by the sea")},
            {"first": N["kinin"], "last": N["kinin"], "area": T("金印公園", "Kinin Park"), "title": T("金印の浜を歩いて、夕方の船で帰る", "The Gold Seal shore and the evening boat")}]


def hints(N, h, ns):
    return [
        h("kyuka", {"none": ns("shiomi")},
          "山道を歩かない日は、船着き場の前の「志賀島」バス停から1番の勝馬行き（平日11:15→休暇村志賀島11:28、土日祝10:15→10:28、280円）。",
          "Not hiking? From the Shikanoshima stop by the pier, bus 1 towards Katsuma (weekdays 11:15 → Kyukamura 11:28, weekends 10:15 → 10:28, ¥280)."),
        h("kinin", {"none": ns("kyuka")},
          "休暇村に寄らない日は、展望台から船着き場へ下りて（35分ほど）、バスで金印塚へ。島内にコンビニはないので、お昼は港のまわりで。",
          "Skipping Kyukamura? Walk down from the lookout to the pier (about 35 minutes) and take the bus to Kinin-zuka. There is no convenience store on the island, so find lunch around the port."),
    ]


build(MID, "build_shikanoshima_data.py", C, S, PHOTOS, SOURCES, sections, hints, fixed=("bayside", "kinin"),
      note="福岡 志賀島の1日（shikanoshima/ のページ専用。形は eizan-line.json と同じ）。博多ふ頭9:40の船→志賀島10:10→志賀海神社→潮見公園→休暇村志賀島と勝馬の海→バス1番→金印公園→志賀島17:00の船。",
      photo_note="写真は images/shikanoshima/（すべて Wikimedia Commons、一覧は scripts/shikanoshima_web_photos.json。kyuka のスポットは katsuma-w*）。")
