#!/usr/bin/env python3
"""札幌 北海道開拓の村と北海道博物館（札幌駅〜大通〜すすきののホテルから1日）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_sapporo_kaitaku_data.py   （そのあと python3 scripts/sync_sapporo_kaitaku.py）
- data/routes/sapporo-kaitaku.json … 9:15に出る。4か所
    地下鉄東西線で新さっぽろ→JR北海道バス［新22］で北海道開拓の村（村の食堂でお昼）→同じバスで北海道博物館→
    新さっぽろから地下鉄で街へ戻って、すすきので晩ごはん
- 2026-11-29 に札幌市内を4つのマップに分けたうちの1つ（街の東の森、厚別区）。新しく作った
- 共通の部品は scripts/build_sapporo_data.py から import
- 冬（10月〜4月）は開拓の村も博物館も月曜休み。夏（5〜9月）の開拓の村は無休で、博物館だけ月曜休み
- 写真は Wikimedia Commons と、出発（eki）だけオーナーの写真（2026-12-05 から。並びは build_sapporo_data.py の OWN）。一覧とクレジットは scripts/sapporo_kaitaku_web_photos.json（images/sapporo-kaitaku/）
- 行っていない場所なので文章は中立に。店名は、公式サイトで時間を確かめたところ（開拓の村食堂）だけ
"""
import json
from build_sapporo_data import (R, CHECKED, DEP, VIS, T, gm, link, row, notice, q, web_photos, spot, susukino_spot,
                                SOURCES_COMMON, N_WINTER, N_DARK, N_IC, N_ILLUM, L_SUBWAY, L_DONICHIKA)

ID = "sapporo-kaitaku"
IMG = f"{R}/images/{ID}"
W = web_photos("sapporo_kaitaku_web_photos.json")

U = dict(
    kaitaku="https://www.kaitaku.or.jp/",
    kaitaku_guide="https://www.kaitaku.or.jp/userguide/",
    kaitaku_food="https://www.kaitaku.or.jp/restaurant/",
    kaitaku_faq="https://www.kaitaku.or.jp/faq/",
    kaitaku_basha="https://www.kaitaku.or.jp/kaitaku_wp/wp-content/uploads/2026/04/2026%E5%8C%97%E6%B5%B7%E9%81%93%E9%96%8B%E6%8B%93%E3%81%AE%E6%9D%91%E9%A6%AC%E8%BB%8A%E9%89%84%E9%81%93%E9%81%8B%E8%A1%8C%E6%99%82%E5%88%BB%E8%A1%A8.pdf",
    hm="https://www.hm.pref.hokkaido.lg.jp/",
    hm_guide="https://www.hm.pref.hokkaido.lg.jp/guide",
    hm_access="https://www.hm.pref.hokkaido.lg.jp/guide/access/",
    hm_bus="https://www.hm.pref.hokkaido.lg.jp/wp-content/uploads/2025/05/20241201access_bus_schedule.pdf",
    hm_en="https://www.hm.pref.hokkaido.lg.jp/en",
    select="http://www.sapporoselect.jp/courseB.php",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("北海道開拓の村 ご利用案内", U["kaitaku_guide"],
     "5月〜9月 9:00〜17:00（入場16:30まで）無休。10月〜4月 9:00〜16:30（入場16:00まで）、休館日 月曜日（祝日・振替休日の場合は翌日）、12/29〜1/3休館、さっぽろ雪まつり期間の月曜日は開館。入場料 一般1,000円（道民割・団体800円）、大学生・高校生1,000円（800円）、年間パスポート1,800円。中学生以下、65歳以上は無料。入場券購入時は各種キャッシュレス可。北海道博物館との共通入場券 一般1,400円、大学生・高校生1,000円。新札幌バスターミナル北レーン10番乗場からジェイ・アール北海道バス「開拓の村」行（約20分）終点下車。ガイドツアー・英語による解説は見学の1週間前までに連絡。スマートフォンアプリ「ポケット学芸員」"),
    ("北海道開拓の村 よくある質問", U["kaitaku_faq"],
     "村内を夏は馬車鉄道、冬は馬そりがはしる。敷地54.2ha、展示建造物52棟、最低でも2時間以上の滞在をすすめる。入口近くに「開拓の村食堂」（約200席、予約可 011-897-2321）。食堂ではクレジットカード可、売店は不可。入口の建物（旧札幌停車場）に無料のコインロッカー、大きな荷物は入場券売り場で預かる。新札幌からのバスは1時間に2本程度、バス代は大人240円。タクシーは約10分・約2,000円"),
    ("北海道開拓の村 お食事（開拓の村食堂）", U["kaitaku_food"],
     "喫茶 10月〜4月 10時〜16時30分、5月〜9月 10時〜17時（LOは終了30分前）。食事 10月〜4月 平日11時〜15時・土日祝10時〜15時、5月〜9月 平日11時〜15時30分・土日祝10時〜15時30分。屯田兵定食1,300円、やん衆定食1,000円、にしんそば1,100円、いももち2個430円、さっぽろ味噌ラーメン900円 など"),
    ("北海道開拓の村 馬車鉄道 運行時刻表（2026年度、PDF）", U["kaitaku_basha"],
     "運行日 4月11日（土）〜11月末まで毎日（休館日除く）。荒天時・積雪時は予告なしに運休あり。乗車料金250円（3歳以上）、2歳以下無料、支払いは現金のみ。定員1便10名。市街地群・旧札幌停車場前〜農村群・ソーケシュオマベツ駅逓所前の約500mを約5分。トップページには「馬車鉄道は11/28をもって今シーズンの運行を終了しました」"),
    ("北海道博物館 開館時間・料金", U["hm_guide"],
     "5月〜9月 9:30〜17:00、10月〜4月 9:30〜16:30。閉館時間の30分前までに入る。休館日 毎週月曜日（祝日・振替休日の場合は直後の平日）、年末年始（12月29日〜1月3日）、臨時休館あり。総合展示室 一般800円（団体・道民割600円）、大学生・高校生300円（200円）。高校生は土曜日・こどもの日・文化の日は無料。中学生以下、65歳以上は無料。キャッシュレス可。北海道博物館＋北海道開拓の村 共通チケット 一般1,400円、大学生・高校生1,000円。さっぽろセレクト Aコース3,000円・Bコース2,100円"),
    ("北海道博物館 フロアガイド", "https://www.hm.pref.hokkaido.lg.jp/guide/floor/",
     "「北東アジアのなかの北海道」「自然と人とのかかわり」をコンセプトに、北海道の自然・歴史・文化を5つのテーマで紹介。2階の交流ゾーンに北海道開拓の様子を描いた壁画。「アイヌ文化を学びたい方へ」の案内あり。ナウマンゾウの骨格とアイヌの家（チセ）の再現は、Wikimedia Commons の写真の説明（2023年撮影、北海道博物館）による"),
    ("さっぽろセレクト（2015年4月18日開館の記述）", "http://www.sapporoselect.jp/courseA.php",
     "北海道博物館は北海道の自然・歴史・文化を楽しく学べる総合博物館として2015年4月18日にオープン。北海道開拓の村は市街地群、農村群、山村群、漁村群の4つのエリア、旧札幌停車場、旧小樽新聞社、商家、民家などの建物を再現"),
    ("北海道博物館 アクセス", U["hm_access"],
     "地下鉄新さっぽろ駅・JR新札幌駅からバスターミナル・のりば10（北レーン）ジェイ・アール北海道バス新22「開拓の村行き」に乗車し「北海道博物館」で下車、乗車時間は約15分。JR森林公園駅からは同じバスで約5分（徒歩なら20〜25分）"),
    ("北海道博物館 バス時刻表（2024年12月1日改正、PDF）", U["hm_bus"],
     "［新22］開拓の村行き（平日・土日・祝日共通）新札幌 8:24・9:15・10:00・10:30 …15:00（30分おき）、新札幌10:00→北海道博物館10:14→開拓の村。［新22］新札幌行き 開拓の村 9:45・10:30・11:00 …16:30（30分おき）、17:10、17:40。開拓の村13:30→北海道博物館13:32、15:30→15:32"),
    ("さっぽろセレクト Bコース（公式）", U["select"],
     "もいわ山ロープウェイを除く6施設（テレビ塔展望台・大倉山展望台リフト・北海道博物館・羊ヶ丘展望台・北海道開拓の村・札幌オリンピックミュージアム）から3カ所で2,100円（通常大人3,200円が2,100円の例）"),
    ("大通 → 開拓の村 平日", q("大通", "開拓の村", "2026/12/03", "09:15"),
     "9:31→10:24（53分、570円）：大通9:31→新さっぽろ9:53（東西線）、新札幌駅10:00→開拓の村10:22（JR北海道バス 新22）"),
    ("開拓の村 → 北海道博物館 平日・土曜", q("開拓の村", "北海道博物館", "2026/12/03", "12:45"),
     "開拓の村13:00→北海道博物館13:04（新22 新札幌駅行、240円）。14:00→14:04も。土曜（12月5日）も同じ"),
    ("北海道博物館 → 新札幌駅 平日・土曜", q("北海道博物館", "新札幌駅", "2026/12/03", "15:20"),
     "北海道博物館15:32→新札幌駅15:52（新22、240円）。土曜は15:32→15:53"),
    ("新さっぽろ → すすきの 土曜", q("新さっぽろ", "すすきの", "2026/12/05", "16:10"),
     "16:13→16:40（東西線で大通16:39、南北線に乗り換え、27分、330円）。16:20→16:47も"),
]] + SOURCES_COMMON

N_MON = notice(
    "冬（10月〜4月）は月曜がどちらも休み", "In winter (October – April) both are closed on Mondays",
    "開拓の村は10月〜4月が月曜休み（祝日・振替休日のときは翌日。さっぽろ雪まつりの期間の月曜は開村）、5月〜9月は無休。北海道博物館は一年中、月曜休み（祝日のときは直後の平日）です。どちらも12月29日〜1月3日は休み。\n\n"
    "冬に月曜しか空かない人は、このマップの代わりに「札幌の街なか」か「円山・大倉山と藻岩山の夜景」のマップを。",
    "The Historical Village closes on Mondays from October to April (the next day if Monday is a holiday; it opens on the Mondays of the Snow Festival) and is open every day from May to September. The Hokkaido Museum closes on Mondays all year round (the next weekday if Monday is a holiday). Both close 29 December – 3 January.\n\n"
    "If Monday is your only free day in winter, use the “central Sapporo” or the “Maruyama, Okurayama and Mt. Moiwa” map instead.",
    U["kaitaku_guide"])
N_TICKET = notice(
    "2か所なら共通入場券が安い（1,400円）", "A joint ticket for both costs ¥1,400",
    "開拓の村（一般1,000円）と北海道博物館（一般800円）の両方に入るなら、共通入場券（一般1,400円、大学生・高校生1,000円）が400円安くなります。どちらの入口でも買えます。中学生以下と65歳以上は、どちらも無料です。キャッシュレス決済が使えます。",
    "If you visit both the Historical Village (¥1,000) and the Hokkaido Museum (¥800), the joint ticket (¥1,400; ¥1,000 for university and high school students) saves ¥400. It is sold at either entrance. Under-16s and over-65s get into both free. Cashless payment is accepted.",
    U["hm_guide"])
N_BUS = notice(
    "バスは30分おき。新札幌バスターミナルの10番から", "Buses every 30 minutes from stand 10 at Shin-Sapporo",
    "地下鉄東西線の終点「新さっぽろ」駅（JR新札幌駅とつながっています）のバスターミナル、北レーンの10番のりばから、JR北海道バス［新22］「開拓の村」行き。北海道博物館まで約15分、開拓の村（終点）まで約20分、240円。新札幌駅を出るのは10:00・10:30・11:00…と30分おき（平日・土日祝とも）。\n\n"
    "帰りの［新22］新札幌行きは、開拓の村が毎時00分・30分（16:30、17:10、17:40まで）、北海道博物館がその2分後です。",
    "From the bus terminal at Shin-Sapporo, the eastern end of the Tozai subway line (connected to JR Shin-Sapporo Station), JR Hokkaido Bus route Shin 22 for “Kaitaku-no-mura” leaves from stand 10 in the north lane. It takes about 15 minutes to the Hokkaido Museum and 20 to the village at the end of the line; ¥240. Departures from Shin-Sapporo are every half-hour — 10:00, 10:30, 11:00 and so on, every day.\n\n"
    "Coming back, Shin 22 buses for Shin-Sapporo leave the village on the hour and half-hour (last ones 16:30, 17:10, 17:40) and the museum two minutes later.",
    U["hm_access"])
N_SLEIGH = notice(
    "夏は馬車鉄道、冬は馬そり", "A horse-drawn tram in summer, a horse sleigh in winter",
    "村の通りを、夏（4月11日〜11月末）は馬が引く鉄道馬車が約500m、5分ほどで走ります（3歳以上250円、現金のみ、1便10名まで）。2026年の運行は11月28日で終わりました。\n\n"
    "冬は馬そりが走ります。運行する日と料金は、公式サイトのお知らせで確かめてください（要確認）。",
    "In summer (11 April to the end of November) a horse-drawn tram runs along the village street for about 500 m, a five-minute ride (¥250 from age 3, cash only, ten people per trip). The 2026 season ended on 28 November.\n\n"
    "In winter a horse-drawn sleigh runs instead; check the days and the fare in the notices on the official site.",
    U["kaitaku"])


def spots():
    S_EKI = dict(
        id="eki", name=T("札幌駅・大通（出発）", "Sapporo Station / Odori (start)"),
        kind=T("駅・地下鉄", "Station & subway"),
        blurb=T("9:15に出発。地下鉄東西線で終点の新さっぽろへ。", "Leave at 9:15 for Shin-Sapporo at the end of the Tozai line."),
        caution=T("冬（10月〜4月）は月曜がどちらも休み", "In winter (Oct–Apr) both places close on Mondays"),
        lat=43.05990, lng=141.35270,
        body=T(
            "札幌駅・大通・すすきののどのホテルからでも始められます。9:15にホテルを出て、大通駅から地下鉄東西線の新さっぽろ行きで終点へ（9:31発→9:53着、22分）。新さっぽろ駅のバスターミナル10番のりばから、10:00のJR北海道バス［新22］で開拓の村へ（10:22着）。地下鉄とバスで570円です。\n\n"
            "この日は、札幌の東の野幌（のっぽろ）森林公園の中にある、2つの施設で過ごします。明治・大正の建物を移した野外博物館の「北海道開拓の村」と、北海道の自然・歴史・アイヌの文化をまとめて見られる「北海道博物館」。どちらも北海道の成り立ちが分かる場所で、2つは同じバスで4分です。\n\n"
            "地下鉄・バスは Suica・Kitaca・PASMO・ICOCA などで乗れます。",
            "This works from any hotel around Sapporo Station, Odori or Susukino. Leave at 9:15 and ride the Tozai line from Odori to the end of the line at Shin-Sapporo (9:31 → 9:53, 22 minutes). From stand 10 of the bus terminal there, the 10:00 JR Hokkaido Bus Shin 22 runs to the Historical Village (arriving 10:22). The subway and bus together come to ¥570.\n\n"
            "Today is spent at two places inside Nopporo Forest Park, east of the city: the Historical Village of Hokkaido, an open-air museum of Meiji and Taisho buildings, and the Hokkaido Museum, which covers the island’s nature, history and Ainu culture. Between them they tell how Hokkaido came to be, and they are four minutes apart on the same bus.\n\n"
            "The subway and buses take Suica, Kitaca, PASMO, ICOCA and similar cards."),
        gmaps=[gm("大通駅", "Odori Station", 43.05990, 141.35270, "札幌市営地下鉄 大通駅"),
               gm("新さっぽろ駅 バスターミナル", "Shin-Sapporo bus terminal", 43.03887, 141.47263, "新札幌バスターミナル")],
        links=[L_SUBWAY, link("timetable", "開拓の村・北海道博物館行きのバス時刻表（PDF）", "Bus timetable to the village and museum (PDF)", U["hm_bus"])],
        notices=[N_MON, N_BUS, N_IC, N_WINTER],
        rows=[row("train", "大通 9:31 → 新さっぽろ 9:53（地下鉄東西線、22分）", "Odori 9:31 → Shin-Sapporo 9:53 (Tozai line, 22 min)"),
              row("bus", "新札幌駅（バスターミナル10番）10:00 → 開拓の村 10:22（JR北海道バス［新22］、240円）。30分おき", "Shin-Sapporo (stand 10) 10:00 → Kaitaku-no-mura 10:22 (JR Hokkaido Bus Shin 22, ¥240); every 30 minutes"),
              row("fee", "大通から開拓の村まで地下鉄とバスで570円", "Odori to the village by subway and bus: ¥570"),
              row("pay", "Kitaca・Suica・PASMO・ICOCA などのICカードが地下鉄・市内のバスで使えます", "Kitaca, Suica, PASMO, ICOCA and other IC cards work on the subway and city buses")],
        tip=T("地下鉄とバスの時刻は乗換案内（2026年12月3日・5日）と北海道博物館の公式サイトの時刻表PDFで確認しました。",
              "Subway and bus times are from a route planner for 3 and 5 December 2026 and the timetable PDF on the Hokkaido Museum’s official site."),
        time=(DEP, "9:15（ホテルを出る時間）", "9:15 (leave your hotel)"),
        photos=W("eki"))

    S_KAITAKU = dict(
        id="kaitaku", name=T("北海道開拓の村（ほっかいどうかいたくのむら）", "Historical Village of Hokkaido"),
        kind=T("野外博物館・お昼", "Open-air museum & lunch"),
        blurb=T("明治・大正の建物52棟が並ぶ村。冬は雪の通りを歩く。", "Fifty-two Meiji and Taisho buildings; in winter, a village of snowy streets."),
        caution=T("冬（10月〜4月）は月曜休み。9:00〜16:30（入場16:00まで）", "Winter (Oct–Apr): closed Mondays; 9:00–16:30, last entry 16:00"),
        lat=43.04579, lng=141.49799,
        body=T(
            "北海道各地から、明治・大正の建物を移して建て直した野外博物館です。54.2haの村の中に52棟。市街地、農村、山村、漁村の4つの地区に分かれていて、駅、新聞社、商家、民家などに入って、中の暮らしを見られます。入口の建物は、旧札幌停車場（札幌駅）を再現したものです。\n\n"
            "冬は通りも屋根も雪に埋まり、雪かきされた道を歩いて回ります。建物の中は寒いので、上着は着たまま。夏（4月11日〜11月末）は馬が引く鉄道馬車、冬は馬そりが走ります（冬の運行日は要確認）。\n\n"
            "公式には「最低でも2時間以上」の滞在がすすめられています。このマップでは10:25に入って、12:00ごろに入口近くの「開拓の村食堂」でお昼（冬の食事は平日11:00〜15:00、土日祝10:00〜15:00。にしんそば1,100円、屯田兵定食1,300円、いももち2個430円など）。午後にもう少し回って、13:30の［新22］で北海道博物館へ。\n\n"
            "入場料は一般1,000円（中学生以下と65歳以上は無料）。北海道博物館との共通入場券なら2か所で1,400円です。入口の旧札幌停車場に無料のコインロッカーがあります。英語のガイドは1週間前までに申し込みが必要なので、ふつうはスマートフォンのアプリ「ポケット学芸員」を使います。",
            "An open-air museum of Meiji and Taisho buildings brought here from all over Hokkaido and rebuilt: fifty-two of them across 54.2 hectares, in four districts — town, farming village, mountain village and fishing village. You can go inside the station, the newspaper office, merchants’ houses and homes to see how people lived. The entrance building is a reconstruction of the old Sapporo Station.\n\n"
            "In winter the streets and roofs are buried in snow and you walk the cleared paths between the buildings. It is cold inside them too, so keep your coat on. From 11 April to the end of November a horse-drawn tram runs along the main street; in winter it is a horse sleigh (check the winter days).\n\n"
            "The village itself recommends at least two hours. On this map you go in at 10:25 and have lunch at about 12:00 at the Kaitaku-no-mura Shokudo near the entrance (winter meal hours 11:00–15:00 on weekdays, 10:00–15:00 at weekends and holidays; herring soba ¥1,100, the “tondenhei” set ¥1,300, two potato cakes ¥430 and so on). See a little more after lunch, then take the 13:30 Shin 22 bus to the Hokkaido Museum.\n\n"
            "Admission is ¥1,000 (free for under-16s and over-65s), or ¥1,400 for a joint ticket with the Hokkaido Museum. There are free lockers in the entrance building. An English guide must be booked a week ahead, so most visitors use the smartphone app “Pocket Curator” instead."),
        gmaps=[gm("北海道開拓の村 入口（旧札幌停車場）", "Historical Village of Hokkaido, entrance", 43.04579, 141.49799, "北海道開拓の村")],
        links=[link("official", "北海道開拓の村 公式サイト", "Historical Village of Hokkaido official site", U["kaitaku"], U["kaitaku"] + "en/"),
               link("info", "ご利用案内（時間・料金・アクセス）", "Hours, fees and access", U["kaitaku_guide"]),
               link("info", "開拓の村食堂", "The village restaurant", U["kaitaku_food"]),
               link("info", "よくある質問", "FAQ", U["kaitaku_faq"])],
        notices=[N_MON, N_TICKET, N_SLEIGH, N_WINTER],
        rows=[row("hours", "10月〜4月 9:00〜16:30（入場16:00まで）。5月〜9月 9:00〜17:00（入場16:30まで）", "Oct–Apr 9:00–16:30 (last entry 16:00); May–Sep 9:00–17:00 (last entry 16:30)"),
              row("closed", "10月〜4月は月曜（祝日のときは翌日。雪まつり期間の月曜は開村）、12月29日〜1月3日。5月〜9月は無休", "Oct–Apr: Mondays (next day if a holiday; open on Snow Festival Mondays) and 29 Dec – 3 Jan. May–Sep: open daily"),
              row("fee", "一般・大学生・高校生1,000円、中学生以下と65歳以上は無料。北海道博物館との共通券 一般1,400円", "Adults and students ¥1,000; under-16s and over-65s free. Joint ticket with the Hokkaido Museum ¥1,400"),
              row("hours", "開拓の村食堂（冬）食事 平日11:00〜15:00・土日祝10:00〜15:00、喫茶 10:00〜16:30", "Village restaurant (winter): meals 11:00–15:00 weekdays, 10:00–15:00 weekends and holidays; café 10:00–16:30"),
              row("pay", "入場券と食堂はキャッシュレス可。売店はクレジットカード不可。馬車鉄道は現金のみ", "Tickets and the restaurant take cashless payment; the shop takes no credit cards; the horse tram is cash only"),
              row("bus", "開拓の村 13:30 → 北海道博物館 13:32（［新22］新札幌行き、240円）。毎時00分・30分", "Kaitaku-no-mura 13:30 → Hokkaido Museum 13:32 (Shin 22 for Shin-Sapporo, ¥240); on the hour and half-hour")],
        tip=T("時間・休み・料金・食堂・馬車鉄道は公式サイトとその時刻表PDF、バスの時刻は北海道博物館の時刻表PDF（2024年12月1日改正）と乗換案内（2026年12月）で確認しました。冬の馬そりの運行日と料金は確認できていません。",
              "Hours, closing days, prices, the restaurant and the horse tram are from the official site and its timetable PDF; bus times from the Hokkaido Museum’s timetable PDF (revised 1 December 2024) and a route planner (December 2026). The winter sleigh days and fare could not be confirmed."),
        time=(VIS, "10:25〜13:30（12:00ごろ村の食堂でお昼）", "10:25–13:30 (lunch at the village restaurant around 12:00)"),
        photos=W("kaitaku"))

    S_HM = dict(
        id="hm", name=T("北海道博物館（ほっかいどうはくぶつかん）", "Hokkaido Museum"),
        kind=T("博物館", "Museum"),
        blurb=T("ナウマンゾウから、アイヌの暮らし、開拓の時代まで。", "From Naumann elephants to Ainu life and the settlement era."),
        caution=T("月曜休館（10月〜4月は16:30閉館、入館16:00まで）", "Closed Mondays (Oct–Apr closes 16:30, last entry 16:00)"),
        lat=43.05314, lng=141.49658,
        body=T(
            "北海道の自然・歴史・文化を、「北東アジアのなかの北海道」「自然と人とのかかわり」という考え方で、5つのテーマにまとめて見せる総合博物館です。2015年4月に開館しました。ナウマンゾウの骨格から、アイヌの人びとの暮らしと再現された家（チセ）、開拓の時代までが一つの館の中にあり、開拓の村で見た建物の背景がここで分かります。公式サイトには「アイヌ文化を学びたい方へ」の案内もあります。\n\n"
            "総合展示は一般800円、大学生・高校生300円、中学生以下と65歳以上は無料（開拓の村との共通券なら2か所で1,400円）。開館は10月〜4月が9:30〜16:30、5月〜9月が9:30〜17:00で、入館は閉館の30分前まで。月曜休館（祝日のときは直後の平日）、12月29日〜1月3日も休みです。公式サイトには英語のページがあります。\n\n"
            "開拓の村から［新22］で2分（歩くと森の中を20分ほど）。2時間ほど見たら、15:32の［新22］で新さっぽろへ戻ります（15:52着）。",
            "A museum that presents Hokkaido’s nature, history and culture under five themes, framed as “Hokkaido within north-east Asia” and “people and nature”; it opened in April 2015. From the skeleton of a Naumann elephant to the life of the Ainu people, with a reconstructed Ainu house (chise), and on to the settlement era, it puts the buildings you saw in the village into context. The official site has a guide for visitors who want to learn about Ainu culture.\n\n"
            "The main exhibition costs ¥800 for adults and ¥300 for university and high school students, and is free for under-16s and over-65s (or ¥1,400 for both places with the village). It is open 9:30–16:30 from October to April and 9:30–17:00 from May to September, with last entry 30 minutes before closing; closed on Mondays (the next weekday if Monday is a holiday) and from 29 December to 3 January. The official site has English pages.\n\n"
            "It is two minutes from the village on the Shin 22 bus (or about twenty minutes’ walk through the forest). After about two hours, take the 15:32 Shin 22 back to Shin-Sapporo (arriving 15:52)."),
        gmaps=[gm("北海道博物館", "Hokkaido Museum", 43.05314, 141.49658, "北海道博物館")],
        links=[link("official", "北海道博物館 公式サイト", "Hokkaido Museum official site", U["hm"], U["hm_en"]),
               link("info", "開館時間・料金", "Hours and prices", U["hm_guide"]),
               link("info", "アクセス", "Getting there", U["hm_access"])],
        notices=[N_MON, N_TICKET, N_BUS],
        rows=[row("hours", "10月〜4月 9:30〜16:30、5月〜9月 9:30〜17:00（入館は閉館30分前まで）", "Oct–Apr 9:30–16:30, May–Sep 9:30–17:00 (last entry 30 minutes before closing)"),
              row("closed", "毎週月曜日（祝日・振替休日のときは直後の平日）、12月29日〜1月3日。臨時休館あり", "Mondays (next weekday if a holiday), 29 Dec – 3 Jan, and occasional extra days"),
              row("fee", "総合展示 一般800円、大学生・高校生300円、中学生以下・65歳以上は無料。開拓の村との共通券 一般1,400円", "Main exhibition: adults ¥800, students ¥300, under-16s and over-65s free. Joint ticket with the village ¥1,400"),
              row("pay", "キャッシュレス決済が使えます", "Cashless payment accepted"),
              row("bus", "帰り：北海道博物館 15:32 → 新札幌駅 15:52（［新22］、240円）。新さっぽろ 16:13 → 大通 16:39（地下鉄東西線）", "Back: Hokkaido Museum 15:32 → Shin-Sapporo 15:52 (Shin 22, ¥240); Shin-Sapporo 16:13 → Odori 16:39 (Tozai line)")],
        tip=T("開館時間・休館日・料金・アクセスは公式サイト、バスと地下鉄の時刻は時刻表PDFと乗換案内（2026年12月3日・5日）で確認しました。",
              "Hours, closing days, prices and access are from the official site; bus and subway times from the timetable PDF and a route planner for 3 and 5 December 2026."),
        time=(VIS, "13:35〜15:30", "13:35–15:30"),
        photos=W("hm"))

    S_SUSUKINO = susukino_spot(
        W("susukino"), (VIS, "17:00〜21:00（晩ごはん）", "17:00–21:00 (dinner)"),
        "新さっぽろから地下鉄で大通へ戻ると16:40ごろ。12月25日までなら大通公園のイルミネーション（16:30〜22:00）を歩いてから、すすきので晩ごはんです。",
        "Back at Odori by subway at about 16:40: until 25 December you can walk through the Odori Park illumination (16:30–22:00) before dinner in Susukino.")
    S_SUSUKINO["notices"] = [N_ILLUM] + S_SUSUKINO["notices"]

    return [S_EKI, S_KAITAKU, S_HM, S_SUSUKINO]


def build():
    S = spots()
    N = {s["id"]: i for i, s in enumerate(S, 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    hints = [
        h("hm", {"none": ns("hm")},
          "北海道博物館に行かない日は、開拓の村を閉村近くまでゆっくり回れます（10月〜4月は入場16:00まで、16:30閉村）。帰りの［新22］は16:30・17:10・17:40発です。",
          "Without the museum you can stay in the village until near closing (last entry 16:00, closes 16:30 from October to April). The last Shin 22 buses back leave at 16:30, 17:10 and 17:40."),
        h("kaitaku", {"none": ns("kaitaku")},
          "開拓の村に行かない日は、博物館だけなら半日です。新札幌10:00のバスで10:14に着いて、お昼すぎには街へ戻れます。",
          "Without the village, the museum alone is half a day: the 10:00 bus from Shin-Sapporo arrives at 10:14 and you are back in town by early afternoon."),
    ]
    sections = [
        {"first": 1, "last": 3, "area": T("野幌森林公園（東の森）", "Nopporo Forest Park · east"),
         "title": T("明治の村を歩いて、博物館で北海道の成り立ちを見る", "Walk a Meiji village, then see how Hokkaido came to be")},
        {"first": 4, "last": 4, "area": T("夜", "Evening"),
         "title": T("街へ戻って、すすきので晩ごはん", "Back to town for dinner in Susukino")},
    ]
    data = {
        "id": ID, "course": "late",
        "_note": "札幌 北海道開拓の村と北海道博物館（sapporo-kaitaku/ のページ専用。形は eizan-line.json と同じ）。9:15にホテルを出る。"
                 "開拓の村（村の食堂でお昼）→北海道博物館→すすきの。"
                 "写真は Wikimedia Commons と、出発（eki）だけオーナーの写真（一覧は scripts/sapporo_kaitaku_web_photos.json）。info.checked と sources.checked は確認した日、"
                 "sources.saw はそのページで見た内容、info.verified=false は公式サイトで確認できなかった情報がある（要確認）。"
                 "このファイルは scripts/build_sapporo_kaitaku_data.py で作る（直接直さない）。",
        "sections": sections,
        "focus": {"first": 2, "last": 3},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。出発の駅と、晩ごはんのすすきのはいつも入る。",
                 "defaultMode": "pick",
                 "picks": [N[s["id"]] for s in S if s["id"] not in ("eki", "susukino")],
                 "defaultPicks": ns("kaitaku", "hm"),
                 "auto": {str(N["eki"]): {"always": True}, str(N["susukino"]): {"always": True}},
                 "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(i, s, IMG) for i, s in enumerate(S, 1)],
    }
    with open(f"{R}/data/routes/{ID}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", f"{ID}.json", [(s["no"], s["id"], len(s["photos"])) for s in data["spots"]])


if __name__ == "__main__":
    build()
