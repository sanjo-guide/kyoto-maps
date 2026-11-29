#!/usr/bin/env python3
"""札幌 円山・大倉山と藻岩山の夜景（札幌駅〜大通〜すすきののホテルから1日）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_sapporo_maruyama_data.py   （そのあと python3 scripts/sync_sapporo_maruyama.py）
- data/routes/sapporo-maruyama.json … 9:15に出る。7か所
    北海道神宮→円山動物園（園内でお昼）→くらまる号で大倉山ジャンプ競技場（リフトとオリンピックミュージアム）→
    循環円11で藻岩山の夜景→市電ですすきの。白い恋人パークは、大倉山の代わりに選べる（選んだ日だけ）
- 2026-11-29 に札幌市内を4つのマップに分けたうちの1つ（街の西と南の山）。前は sapporo の3つめのコース
  「円山と白い恋人パーク」（同じ data/routes/sapporo-maruyama.json の名前）だった。藻岩山は sapporo の定番コースから移した
- 共通の部品（T・gm・row・notice・spot、冬・ICカード・日の入りのお知らせ、すすきの）は scripts/build_sapporo_data.py から import
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 冬（12〜3月）と雪のない季節の両方で使える。季節で変わるところは notices（from / to）と rows（until / from）で出す
- 写真はすべて Wikimedia Commons。一覧とクレジットは scripts/sapporo_maruyama_web_photos.json（images/sapporo-maruyama/）
- 行っていない場所なので文章は中立に
"""
import json, os
from build_sapporo_data import (R, CHECKED, DEP, VIS, T, gm, link, row, notice, q, web_photos, spot, susukino_spot,
                                SOURCES_COMMON, N_WINTER, N_DARK, N_IC, L_SUBWAY, L_DONICHIKA)

ID = "sapporo-maruyama"
IMG = f"{R}/images/{ID}"
W = web_photos("sapporo_maruyama_web_photos.json")

U = dict(
    jingu_access="http://www.hokkaidojingu.or.jp/access.html",   # https は証明書の期限が切れていて開けない（2026-11-29 確認）
    jingu="http://www.hokkaidojingu.or.jp/",
    zoo="https://www.city.sapporo.jp/zoo/",
    zoo_time="https://www.city.sapporo.jp/zoo/s077/166519.html",
    zoo_fee="https://www.city.sapporo.jp/zoo/s077/76124.html",
    zoo_lunch="https://www.city.sapporo.jp/zoo/info/shokai/lunch-spot.html",
    okura="https://okurayama-jump.jp/",
    okura_guide="https://okurayama-jump.jp/guide/",
    okura_fee="https://okurayama-jump.jp/guide/fee/",
    okura_bus="https://okurayama-jump.jp/access/bus/",
    okura_status="https://okurayama-jump.jp/status/",
    okura_info="https://okurayama-jump.jp/information/",
    select="http://www.sapporoselect.jp/courseA.php",
    shiroi="https://www.shiroikoibitopark.jp/",
    shiroi_illum="https://www.shiroikoibitopark.jp/illumination/",
    shiroi_access="https://www.shiroikoibitopark.jp/park-guide/access.html",
    shiroi_en="https://www.shiroikoibitopark.jp/en/",
    moiwa="https://mt-moiwa.jp/",
    moiwa_guide="https://mt-moiwa.jp/guide/",
    moiwa_bus="https://mt-moiwa.jp/access/bus/",
    moiwa_tram="https://mt-moiwa.jp/access/shuttlebus-tram/",
    moiwa_winter="https://mt-moiwa.jp/2026/11/21/%e5%86%ac%e6%9c%9f%e9%96%9312%ef%bd%9e3%e6%9c%88%e3%81%ae%e5%96%b6%e6%a5%ad%e6%99%82%e9%96%93%e3%81%ab%e3%81%a4%e3%81%84%e3%81%a6/",
    moiwa_cam="https://mt-moiwa.jp/live-camera/",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("北海道神宮 交通境内案内（開門・閉門の時刻表）", U["jingu_access"],
     "開門・閉門 通年：1月8日〜1月31日 7:00〜16:00、2月1日〜2月末日 7:00〜16:00、3月1日〜3月31日 7:00〜17:00、4月1日〜10月31日 6:00〜17:00、11月1日〜12月30日 7:00〜16:00。正月期間：大晦日 7:00〜18:00、元旦 0:00〜19:00、1月2日〜3日 6:00〜18:00、1月4日〜7日 6:00〜16:00。地下鉄東西線円山公園駅下車 徒歩15分。参拝料の記載はない。https は証明書の期限が切れていて開けず、http で確認した"),
    ("北海道神宮 開閉門時間に関するお知らせ（2022年10月28日、画像）", U["jingu"] + "news/pdf/R41028_heimon.jpg",
     "11月1日〜2月28日の開閉門時間は開門 午前7時、閉門 午後4時。各月の1日は開門時間が1時間早くなる。正月期間は除く"),
    ("札幌市円山動物園 開園時間・休園日", U["zoo_time"],
     "夏期（3月1日〜10月31日）9時30分〜16時30分（最終入園16時）。冬期（11月1日〜2月末日）9時30分〜16時（最終入園15時30分）。休園日 毎月第2・第4水曜日（8月のみ第1・第4水曜日。祝日の場合は翌日）、4月は第2水曜日を含むその週の月曜〜金曜、11月は第2水曜日を含むその週の月曜〜金曜、12月29日〜31日"),
    ("札幌市円山動物園 入園料について", U["zoo_fee"],
     "大人800円、高校生400円（半額減免。生徒手帳等の提示が必要）、中学生以下無料、団体（30名以上）720円、年間パスポート（高校生以上）2,000円。2026年3月2日から入園券の電子チケットの取扱いを開始"),
    ("札幌市円山動物園 ランチスポット（園内の食堂）", U["zoo_lunch"],
     "園内の食堂の案内あり。営業時間は確認できなかった（要確認）"),
    ("大倉山ジャンプ競技場 営業時間", U["okura_guide"],
     "ジャンプ大会・公式練習日は営業時間が異なる。大倉山展望台リフト（券売は営業終了30分前まで）：夏期（4月22日〜10月31日）8:30〜18:00、夜間延長（7月1日〜9月30日）18:00〜20:30、冬期（11月1日〜4月5日）9:00〜17:00。ジャンプ大会及び公式練習日はリフトを利用できない。悪天候で運休の場合あり。札幌オリンピックミュージアム（入館は営業終了30分前まで）：夏期（4月22日〜10月31日）9:00〜18:00、冬期（11月1日〜4月21日）9:30〜17:00、月に1回程度メンテナンスで休館の場合あり。展望ラウンジ カフェ・セレステ 冬期 9:30〜16:30"),
    ("大倉山ジャンプ競技場 料金", U["okura_fee"],
     "セット券（リフト＋札幌オリンピックミュージアム、高校生以上）1,370円（通常1,670円）。リフト往復 大人（中学生以上）1,000円、小人500円、幼児は保護者1名につき1名無料。札幌オリンピックミュージアム入館料 大人（高校生以上）670円、中学生以下無料"),
    ("大倉山ジャンプ競技場 バスでのアクセス", U["okura_bus"],
     "地下鉄東西線 円山公園駅下車、円山バスターミナル直結。ジェイ・アール北海道バス 大倉山線「くらまる号」（4番のりば発）乗車15分、バス停「大倉山ジャンプ競技場」。運賃 大人240円・小人120円。夜間無料シャトルバス（7/1〜9/30）は2026年度の運行終了"),
    ("大倉山ジャンプ競技場 お知らせ（2026年11月29日・25日）", U["okura_info"],
     "2026年12月5日（土）は大倉山冬花火2026のため、リフト・オリンピックミュージアムとも9:00〜15:00（14:30券売終了）。12月31日〜1月3日は年末年始休業"),
    ("さっぽろセレクト Aコース（公式）", U["select"],
     "「札幌もいわ山ロープウェイ」と下記の施設より2カ所選んで3,000円（例：もいわ山ロープウェイ＋テレビ塔展望台＋大倉山展望台リフトで通常大人4,300円が3,000円）。選べる施設：さっぽろテレビ塔展望台、大倉山展望台リフト、北海道博物館、さっぽろ羊ヶ丘展望台、北海道開拓の村、札幌オリンピックミュージアム。発売所は各施設と北海道さっぽろ観光案内所（JR札幌駅構内）。詳細は各施設に確認"),
    ("白い恋人パーク イルミネーション期間の営業時間のお知らせ（2026年9月）と公式サイト", U["shiroi_illum"],
     "イルミネーション期間 2026年12月1日（火）〜2027年3月31日（水）。白い恋人パーク営業時間 10:00〜19:00、イルミネーション点灯 16:00〜19:00（無料）。チケットセンター10:00〜16:30受付、チョコレートラウンジ・工場など10:00〜17:30、チュダーハウス10:00〜18:30。有料エリア 大人（16歳以上）1,200円、団体（20名以上）900円、3歳以下無料。定休日は年中無休"),
    ("札幌もいわ山ロープウェイ 営業時間・料金", U["moiwa_guide"],
     "夏期（4月〜11月）ロープウェイ 10:30〜22:00（上り最終21:30）、ミニケーブルカー 10:30〜21:50（上り最終21:40）。冬期（12月〜3月）ロープウェイ 11:00〜22:00（上り最終21:30）、ミニケーブルカー 11:10〜21:50（上り最終21:40）。大晦日（12月31日）と元日（1月1日）は休業。休業日 2027年3月29日（月）〜4月28日（水）年次整備点検。運行間隔15分。セット料金（ロープウェイ＋ミニケーブルカー）往復 大人2,100円・小人1,050円、片道 大人1,050円。ロープウェイのみ往復 大人1,400円。上り最終便は21:30、21:25頃までにチケット購入を。レストラン ザ ジュエルズ 冬期ディナー17:00〜21:00（LO19:30）"),
    ("札幌もいわ山ロープウェイ 冬期間（12〜3月）の営業時間について（2026年11月21日）", U["moiwa_winter"],
     "2026年12月から2027年3月まで、ロープウェイの営業時間を11:00〜22:00（上り最終21:30）に変更。2027年3月29日（月）〜4月28日（水）は整備点検のため全館休業"),
    ("札幌もいわ山ロープウェイ 地下鉄／バスで", U["moiwa_bus"],
     "地下鉄東西線 円山公園駅2番出口→JR北海道バス ロープウェイ線［循環円11］乗車15分→バス停「もいわ山ロープウェイ」（ロープウェイ乗り場直結）。運賃 大人240円・小人120円。［循環円10］［循環円12］は「もいわ山ロープウェイ」に止まらない"),
    ("札幌もいわ山ロープウェイ 市電／無料シャトルバスで", U["moiwa_tram"],
     "市電「ロープウェイ入口」下車 徒歩1分の無料シャトルバス乗り場から〈ロープウェイ山麓駅〉まで15分間隔で無料シャトルバス。運行時間は平日17:17〜、土日祝10:17〜（冬期10:47〜）。シャトルバス乗り場からは徒歩約10分（約0.5km）でも山麓駅に着く"),
    ("札幌もいわ山ロープウェイ トップページ（日没と夜景の時刻）", U["moiwa"],
     "2026年11月29日 日没16:02、夜景16:22。山頂展望台ライブカメラあり"),
    ("大通 → 円山公園 平日の朝", q("大通", "円山公園", "2026/12/03", "09:20"),
     "9:26→9:31（5分、210円）、9:32→9:37、9:39→9:44。土曜（12月5日）も9:26・9:33・9:40発"),
    ("円山動物園正門 → 大倉山ジャンプ競技場 平日・土曜", q("円山動物園正門", "大倉山ジャンプ競技場", "2026/12/03", "13:00"),
     "13:20→13:33（くらまる号、13分、240円）、14:20→14:33、15:20→15:33。土曜（12月5日）も同じ時刻"),
    ("大倉山ジャンプ競技場 → 円山公園駅前 平日・土曜", q("大倉山ジャンプ競技場", "円山公園駅前", "2026/12/03", "15:00"),
     "15:32→15:51（くらまる号、19分、240円）。15:03発は宮の森2条15丁目まで歩いて円14。土曜も同じ"),
    ("円山公園駅前 → もいわ山ロープウェイ 平日（循環円11だけを抜き出した）", q("円山公園駅前", "もいわ山ロープウェイ", "2026/12/03", "15:30"),
     "循環円11：15:10→15:26、16:10→16:26、16:55→17:11、17:10→17:26（16分、240円）。15:35・15:50・16:00発は循環円10・12で、南19条西16丁目から歩く"),
    ("円山公園駅前 → もいわ山ロープウェイ 土曜（循環円11）", q("円山公園駅前", "もいわ山ロープウェイ", "2026/12/05", "15:30"),
     "循環円11：15:00→15:16、15:55→16:11、16:10→16:26、16:55→17:11、17:10→17:26"),
    ("もいわ山ロープウェイ → すすきの 平日の夜", q("もいわ山ロープウェイ", "すすきの", "2026/12/03", "18:00"),
     "18:00→18:33、18:05→18:38、18:10→18:43（市電内回り、33分、230円）。19:00・19:01発も"),
    ("円山公園 → 宮の沢 土曜", q("円山公園", "宮の沢", "2026/12/05", "13:25"),
     "13:29→13:39（10分、250円）、13:36→13:46、13:43→13:53"),
    ("宮の沢 → 円山公園 平日", q("宮の沢", "円山公園", "2026/12/03", "16:30"),
     "16:36→16:46（10分、250円）、16:42→16:52、16:49→16:59"),
]] + SOURCES_COMMON

N_JINGU_GATE = notice(
    "冬（11月〜2月）は16:00に閉門", "In winter (November – February) the gates close at 16:00",
    "北海道神宮の開門・閉門は、11月1日〜2月末が7:00〜16:00、3月が7:00〜17:00、4月〜10月が6:00〜17:00（公式の交通境内案内）。毎月1日は開門が1時間早くなります。年末年始は時間が変わり、元日は0:00から19:00まで開いています。",
    "Hokkaido Jingu opens and closes 7:00–16:00 from 1 November to the end of February, 7:00–17:00 in March and 6:00–17:00 from April to October (the shrine’s own access page). On the 1st of each month the gates open an hour earlier. New Year is different: on 1 January the shrine is open from midnight to 19:00.",
    U["jingu_access"])
N_JINGU_NY = notice(
    "初詣（1月1日〜3日）はとても混みます", "New Year visits (1–3 January) are extremely crowded",
    "北海道神宮は札幌でいちばん初詣の人が集まる神社です。元日は0:00〜19:00、2日・3日は6:00〜18:00に開門。円山公園駅から長い列になるので、この3日間は時間に余裕をもってください。",
    "Hokkaido Jingu draws more New Year visitors than anywhere else in Sapporo. On 1 January it is open from midnight to 19:00, on the 2nd and 3rd from 6:00 to 18:00. Expect long queues from Maruyama-koen Station on these three days.",
    U["jingu_access"], start="2026-12-20", to="2027-01-03")
N_ZOO_CLOSED = notice(
    "第2・第4水曜日は休園（12月29日〜31日も）", "Closed on the 2nd and 4th Wednesday of the month (and 29–31 December)",
    "円山動物園は毎月の第2・第4水曜日が休園（祝日の場合は翌日）。2026年12月は9日と23日です。11月と4月は、第2水曜を含むその週の月曜から金曜まで休みます。12月29日〜31日も休園。休みの日は、北海道神宮のあと円山公園駅のまわりでお昼にして、くらまる号で大倉山へ。",
    "Maruyama Zoo closes on the second and fourth Wednesday of each month (the next day if that is a public holiday) — 9 and 23 December in 2026. In November and April it closes for the whole week, Monday to Friday, containing the second Wednesday. It also closes 29–31 December. On those days, have lunch near Maruyama-koen Station after the shrine and take the Kuramaru bus to Okurayama.",
    U["zoo_time"])
N_ZOO_WINTER = notice(
    "冬（11月〜2月）は16:00閉園", "Winter closing time (November – February): 16:00",
    "冬期（11月1日〜2月末日）は9:30〜16:00で、最終入園は15:30。3月からは16:30まで（最終入園16:00）。雪の日はホッキョクグマやユキヒョウがよく動く季節です。",
    "From 1 November to the end of February the zoo is open 9:30–16:00, with last entry at 15:30; from March it closes at 16:30 (last entry 16:00). Snowy days are when the polar bears and snow leopards are most active.",
    U["zoo_time"], start="2026-10-20", to="2027-02-28")
N_OKURA_EVENT = notice(
    "ジャンプ大会と公式練習の日は、リフトに乗れません", "No lift rides on competition and official practice days",
    "大倉山ではジャンプの大会と公式練習がある日は、展望台リフトが動きません（オリンピックミュージアムは開いています）。悪天候で止まる日もあります。行く日の朝に、公式サイトの「運行状況」を見てください。\n\n"
    "2026年12月5日（土）は「大倉山冬花火」のため、リフトとミュージアムは15:00まで（券売は14:30まで）。12月31日〜1月3日は休業です。",
    "When there is a ski-jump competition or official practice, the lift to the viewing lounge does not run (the Olympic Museum stays open). It can also stop in bad weather, so check the “operating status” page on the official site on the morning you go.\n\n"
    "On Saturday 5 December 2026 the lift and museum close at 15:00 (tickets until 14:30) for a fireworks event, and everything is closed from 31 December to 3 January.",
    U["okura_status"])
N_SELECT = notice(
    "藻岩山と大倉山は「さっぽろセレクト」で安くなります", "The Sapporo Select ticket makes Mt. Moiwa and Okurayama cheaper",
    "「さっぽろセレクト」Aコース（3,000円）は、藻岩山のロープウェイ（もーりすカー付き）に、ほかの施設を2か所足せるきっぷです。この日なら大倉山のリフトと札幌オリンピックミュージアムを選べば、別々に買う3,770円より770円安くなります。発売所は各施設と、JR札幌駅の中の北海道さっぽろ観光案内所。使える期間などの条件は、買うときに確かめてください（要確認）。",
    "The Sapporo Select “Course A” ticket (¥3,000) covers the Mt. Moiwa ropeway and cable car plus any two other places on its list. Choose the Okurayama lift and the Sapporo Olympic Museum and it costs ¥770 less than buying the three separately (¥3,770). It is sold at each of the places and at the tourist information centre inside JR Sapporo Station. Check the conditions, such as how long it is valid, when you buy it.",
    U["select"])
N_SHIROI_ILLUM = notice(
    "イルミネーション期間は19:00まで（点灯は16:00）", "Open until 19:00 during the illumination season (lit from 16:00)",
    "2026年12月1日〜2027年3月31日は、パークの営業が10:00〜19:00になり、16:00から19:00までイルミネーションが点きます。イルミネーションは無料のエリアで見られます。\n\n"
    "有料エリア（工場の見学路・チョコレートラウンジなど）は時間が別で、チケットセンターの受付が16:30まで、工場などは17:30まで。先に有料エリアを見て、暗くなってから外のイルミネーションへ、という順番になります。",
    "From 1 December 2026 to 31 March 2027 the park is open 10:00–19:00 and the lights are on from 16:00 to 19:00, in the free part of the park.\n\n"
    "The paid area (the factory walkway, the chocolate lounge and so on) keeps different hours: the ticket desk closes at 16:30 and the factory at 17:30. So see the paid area first, then step outside for the lights once it is dark.",
    U["shiroi_illum"], start="2026-12-01", to="2027-03-31")
N_MOIWA_WINTER = notice(
    "冬（12月〜3月）は11:00から", "Winter hours (December – March): from 11:00",
    "ロープウェイは11:00〜22:00（上り最終21:30）、山頂行きのミニケーブルカーは11:10〜21:50（上り最終21:40）。夏（4月〜11月）は30分早い10:30からです。12月31日と1月1日は休業。\n\n"
    "上りの最終は21:30ですが、21:25ごろまでにチケットを買い終えてくださいと公式に書かれています。",
    "The ropeway runs 11:00–22:00 (last ride up 21:30) and the cable car to the summit 11:10–21:50 (last ride up 21:40). From April to November both start 30 minutes earlier, at 10:30. Closed on 31 December and 1 January.\n\n"
    "The last ride up is at 21:30, but the operator asks you to finish buying tickets by about 21:25.",
    U["moiwa_winter"], to="2027-03-28")
N_MOIWA_SHUT = notice(
    "2027年3月29日〜4月28日は全館休業", "Closed 29 March – 28 April 2027",
    "年次の整備点検で、ロープウェイもミニケーブルカーも山頂の施設も休みです。この期間は、夜景を大通公園のテレビ塔の展望台（22:00まで）で見てください（「札幌の街なか」のマップ）。",
    "The ropeway, the cable car and the summit buildings all close for annual maintenance. During that time, see the night view from the TV Tower observatory at Odori Park instead (open until 22:00; on the “central Sapporo” map).",
    U["moiwa_guide"], start="2027-02-28", to="2027-04-28")
N_MOIWA_BUS = notice(
    "円山公園駅から乗るのは［循環円11］だけ", "From Maruyama-koen, only bus Junkan En 11 goes to the ropeway",
    "地下鉄東西線「円山公園」駅の円山バスターミナルから、JR北海道バス ロープウェイ線［循環円11］で15〜16分・240円。終点の「もいわ山ロープウェイ」はロープウェイ乗り場に直結です。円山公園駅前の発車は、平日が15:10・16:10・16:55・17:10、土曜が15:00・15:55・16:10・16:55・17:10など（2026年12月のダイヤ）。同じ乗り場から出る［循環円10］［循環円12］は、ロープウェイには止まりません。\n\n"
    "帰りは、山麓駅から無料シャトルバス（平日17:17から、土日祝は冬10:47から、15分おき）で市電の「ロープウェイ入口」へ出て、市電ですすきのまで約30分・230円。",
    "From the Maruyama bus terminal at Maruyama-koen Station (Tozai line), JR Hokkaido Bus “Ropeway Line” Junkan En 11 runs to the ropeway in 15–16 minutes for ¥240, stopping right at the base station. Departures from Maruyama-koen-ekimae include 15:10, 16:10, 16:55 and 17:10 on weekdays and 15:00, 15:55, 16:10, 16:55 and 17:10 on Saturdays (December 2026 timetable). Junkan En 10 and 12 leave from the same terminal but do not stop at the ropeway.\n\n"
    "Coming back, take the free shuttle from the base station (from 17:17 on weekdays, from 10:47 at weekends in winter, every 15 minutes) to the Ropeway Iriguchi tram stop, then the tram to Susukino: about 30 minutes, ¥230.",
    U["moiwa_bus"])
N_MOIWA_WEATHER = notice(
    "霧や雪だと、何も見えない日があります", "On foggy or snowy days you may see nothing",
    "藻岩山は標高531m。雲の中に入ってしまう日があります。公式サイトに山頂展望台のライブカメラがあるので、出る前に見てください。夜景だけが目的なら、晴れた日に合わせるのがいちばんです。",
    "Mt. Moiwa is 531 m high and sometimes sits inside the cloud. The official site has a live camera at the summit observatory: check it before you set out. If the night view is the whole point, go on a clear evening.",
    U["moiwa_cam"])


def spots():
    S_EKI = dict(
        id="eki", name=T("札幌駅・大通（出発）", "Sapporo Station / Odori (start)"),
        kind=T("駅・地下鉄", "Station & subway"),
        blurb=T("9:15に出発。地下鉄東西線で5分、円山公園へ。", "Leave at 9:15: five minutes on the Tozai line to Maruyama-koen."),
        caution=T("この日はバスに3回乗ります。ICカードが便利です", "You ride a bus three times today: an IC card makes it easy"),
        lat=43.05990, lng=141.35270,
        body=T(
            "札幌駅・大通・すすきののどのホテルからでも始められます。9:15にホテルを出て、大通駅から地下鉄東西線の宮の沢行きで「円山公園」へ（9:26・9:32・9:39発など、5分・210円）。札幌駅からなら南北線で大通へ出て乗り換えです。\n\n"
            "この日は、街の西の円山（まるやま）と大倉山（おおくらやま）、南の藻岩山（もいわやま）と、山のふもとを回ります。円山公園駅にある円山バスターミナルが、大倉山行きと藻岩山行きのバスの乗り場です。\n\n"
            "地下鉄・市電・バスは Suica・Kitaca・PASMO・ICOCA などで乗れます。バスと市電には地下鉄の1日乗車券が使えないので、この日はICカードのままがおすすめです。藻岩山と大倉山の入場は「さっぽろセレクト」というきっぷで安くなります（大倉山のスポットに説明）。",
            "This works from any hotel around Sapporo Station, Odori or Susukino. Leave at 9:15 and take the Tozai line towards Miyanosawa from Odori to Maruyama-koen (9:26, 9:32, 9:39 and so on; 5 minutes, ¥210). From Sapporo Station, ride the Namboku line to Odori and change.\n\n"
            "Today you go round the foot of the hills: Maruyama and Okurayama to the west of the city, Mt. Moiwa to the south. The Maruyama bus terminal at Maruyama-koen Station is where the buses to Okurayama and Mt. Moiwa leave from.\n\n"
            "The subway, tram and buses all take Suica, Kitaca, PASMO, ICOCA and similar cards. The subway day pass does not cover buses or trams, so an IC card is the easier choice today. The Mt. Moiwa and Okurayama tickets come cheaper with the “Sapporo Select” pass (explained under Okurayama)."),
        gmaps=[gm("大通駅", "Odori Station", 43.05990, 141.35270, "札幌市営地下鉄 大通駅"),
               gm("地下鉄 円山公園駅", "Maruyama-koen Station", 43.05528, 141.31861, "札幌市営地下鉄 円山公園駅")],
        links=[L_SUBWAY, L_DONICHIKA],
        notices=[N_IC, N_WINTER, N_DARK, N_SELECT],
        rows=[row("train", "大通 9:26 → 円山公園 9:31（地下鉄東西線、5分・210円）。9:32・9:39発も", "Odori 9:26 → Maruyama-koen 9:31 (Tozai line, 5 min, ¥210); also 9:32 and 9:39"),
              row("fee", "この日の乗り物：地下鉄210円、バス240円×3、市電230円（ICカードで）", "Today’s fares: subway ¥210, bus ¥240 × 3, tram ¥230 (by IC card)"),
              row("pay", "Kitaca・Suica・PASMO・ICOCA などのICカードが地下鉄・市電・市内のバスで使えます", "Kitaca, Suica, PASMO, ICOCA and other IC cards work on the subway, tram and city buses")],
        tip=T("地下鉄とバスの時刻は乗換案内（2026年12月3日・5日のダイヤ）、運賃は札幌市交通局と各施設の公式ページで確認しました。",
              "Subway and bus times are from a route planner for 3 and 5 December 2026; fares from the transport bureau’s and each place’s official pages."),
        time=(DEP, "9:15（ホテルを出る時間）", "9:15 (leave your hotel)"),
        photos=W("eki"))

    S_JINGU = dict(
        id="jingu", name=T("北海道神宮（ほっかいどうじんぐう）・円山公園", "Hokkaido Jingu shrine & Maruyama Park"),
        kind=T("神社・公園", "Shrine & park"),
        blurb=T("円山のふもとの森の中。冬は雪の参道。", "In the woods at the foot of Mt. Maruyama; a snowy approach in winter."),
        caution=T("冬（11月〜2月）は7:00〜16:00", "Winter gate hours (Nov–Feb): 7:00–16:00"),
        lat=43.05430, lng=141.30736,
        body=T(
            "1869年に開拓の守り神としてまつられた神社で、円山（まるやま）のふもとの森の中にあります。円山公園駅から、円山公園の木立を抜けて歩いて15分ほど。\n\n"
            "鳥居をくぐると参道が森の中をまっすぐ伸びていて、冬は雪をかぶった木々が続きます。境内には約1,400本の桜と梅があり、4月末から5月初めに同時に咲きます（札幌の桜はゴールデンウィークごろ）。隣の円山公園では、エゾリスを見かけることがあります。\n\n"
            "開門・閉門の時刻は季節で変わり、11月〜2月は7:00〜16:00、3月は7:00〜17:00、4月〜10月は6:00〜17:00です（毎月1日は1時間早く開門）。境内に入るのに料金はかかりません。\n\n"
            "参拝のあとは、境内の裏手から円山動物園の正門まで歩いて10分ほどです。",
            "A shrine founded in 1869 to watch over the settlement of Hokkaido, set in the woods at the foot of Mt. Maruyama. It is about fifteen minutes’ walk from Maruyama-koen Station, through the trees of Maruyama Park.\n\n"
            "Past the torii gate the approach runs straight through the forest, lined in winter with snow-laden trees. The grounds hold some 1,400 cherry and plum trees, which bloom together in late April and early May — Sapporo’s cherry blossom comes around the start of May. In Maruyama Park next door you may spot a Hokkaido squirrel.\n\n"
            "The gate hours follow the seasons: 7:00–16:00 from November to February, 7:00–17:00 in March and 6:00–17:00 from April to October (an hour earlier on the 1st of each month). There is no charge to enter the grounds.\n\n"
            "Afterwards it is about ten minutes on foot to the zoo’s main gate."),
        gmaps=[gm("北海道神宮", "Hokkaido Jingu", 43.05430, 141.30736, "北海道神宮"),
               gm("円山公園", "Maruyama Park", 43.05389, 141.31306, "円山公園 札幌")],
        links=[link("official", "北海道神宮 交通・境内のご案内（開門・閉門の時刻）", "Hokkaido Jingu: access and gate hours (Japanese)", U["jingu_access"])],
        notices=[N_JINGU_GATE, N_JINGU_NY, N_WINTER],
        rows=[row("hours", "開門・閉門 11月〜2月 7:00〜16:00、3月 7:00〜17:00、4月〜10月 6:00〜17:00（毎月1日は1時間早く開門）", "Gates: Nov–Feb 7:00–16:00, March 7:00–17:00, Apr–Oct 6:00–17:00 (opening an hour earlier on the 1st of each month)"),
              row("fee", "境内に入るのは無料（公式サイトに参拝料の記載はありません）", "Free to enter (the shrine lists no admission fee)"),
              row("walk", "地下鉄東西線「円山公園」駅から徒歩約15分（円山公園を抜けます）", "About 15 minutes’ walk from Maruyama-koen Station, through Maruyama Park"),
              row("season", "桜と梅は4月末〜5月初め", "Cherry and plum blossom: late April to early May")],
        tip=T("開門・閉門の時刻は、公式サイトの交通境内案内の表で確認しました（年末年始は別の時刻）。",
              "Gate hours are from the table on the shrine’s official access page (New Year hours differ)."),
        time=(VIS, "9:50〜10:35", "9:50–10:35"),
        photos=W("jingu"))

    S_ZOO = dict(
        id="zoo", name=T("札幌市円山動物園（まるやまどうぶつえん）", "Sapporo Maruyama Zoo"),
        kind=T("動物園・お昼", "Zoo & lunch"),
        blurb=T("ホッキョクグマもユキヒョウも、雪の日がいちばん元気。", "Polar bears and snow leopards are at their liveliest in the snow."),
        caution=T("第2・第4水曜は休園。冬（11〜2月）は16:00閉園", "Closed on the 2nd and 4th Wednesday; winter closing is 16:00"),
        lat=43.05333, lng=141.30278,
        body=T(
            "1951年に開いた、北海道神宮の隣の森の中の動物園です。ホッキョクグマ館は水中が見えるトンネルがあり、ゾウ舎は屋内のプールでゾウが泳ぐところを見られます。ユキヒョウ、レッサーパンダ、エゾシカやエゾヒグマなど北海道の動物も揃っています。\n\n"
            "冬が見どころの動物園です。雪が降るとホッキョクグマもユキヒョウもよく動きます。冬期（11月1日〜2月末）は9:30〜16:00で、最終入園は15:30。\n\n"
            "休園日に気をつけてください。毎月第2・第4水曜日が休み（祝日のときは翌日。2026年12月は9日と23日）、11月と4月は第2水曜を含むその週の月〜金が休み、12月29日〜31日も休園です。\n\n"
            "入園料は大人800円、中学生以下は無料。お昼は園内の食堂で（札幌市の動物園のページに食堂の案内があります。営業時間は公式に出ていないので要確認）。坂のある園内なので、冬は滑りにくい靴で。13:20に正門前のバス停から「くらまる号」に乗るので、13:10ごろに正門へ戻ります。",
            "A zoo in the woods next to Hokkaido Jingu, opened in 1951. The polar bear house has an underwater tunnel, and the elephant house lets you watch the elephants swim in an indoor pool. Snow leopards, red pandas, and Hokkaido animals such as sika deer and brown bears are all here.\n\n"
            "Winter is the season: when snow falls the polar bears and snow leopards come alive. From 1 November to the end of February the zoo is open 9:30–16:00, with last entry at 15:30.\n\n"
            "Watch the closing days: the second and fourth Wednesday of each month (the next day if that is a holiday; 9 and 23 December in 2026), the whole Monday-to-Friday week containing the second Wednesday in November and April, and 29–31 December.\n\n"
            "Admission is ¥800 for adults and free for junior high school students and younger. Have lunch at the café inside (the zoo’s pages list it, but not its hours, so please check). The grounds are hilly, so wear shoes that grip in winter. The Kuramaru bus leaves from in front of the main gate at 13:20, so be back at the gate by about 13:10."),
        gmaps=[gm("円山動物園 正門", "Maruyama Zoo Main Gate", 43.05333, 141.30278, "札幌市円山動物園 正門")],
        links=[link("official", "札幌市円山動物園 公式サイト", "Sapporo Maruyama Zoo official site", U["zoo"]),
               link("info", "開園時間・休園日", "Hours and closing days", U["zoo_time"]),
               link("info", "入園料について", "Admission", U["zoo_fee"]),
               link("info", "園内で食べる場所", "Where to eat inside the zoo", U["zoo_lunch"])],
        notices=[N_ZOO_CLOSED, N_ZOO_WINTER, N_WINTER],
        rows=[row("hours", "冬期（11月1日〜2月末日）9:30〜16:00（最終入園15:30）", "Winter (1 Nov – end of Feb): 9:30–16:00 (last entry 15:30)", until="2027-02-28"),
              row("hours", "夏期（3月1日〜10月31日）9:30〜16:30（最終入園16:00）", "Summer (1 Mar – 31 Oct): 9:30–16:30 (last entry 16:00)"),
              row("closed", "毎月第2・第4水曜日（祝日の場合は翌日）、11月と4月は第2水曜を含む週の月〜金、12月29日〜31日", "2nd and 4th Wednesday each month (next day if a holiday); the Mon–Fri week with the 2nd Wednesday in November and April; 29–31 December"),
              row("fee", "大人800円、高校生400円（学生証が必要）、中学生以下無料", "Adults ¥800, high school students ¥400 with ID, junior high and younger free"),
              row("pay", "電子チケットがあります（2026年3月から）", "Electronic tickets are available (since March 2026)"),
              row("hours", "園内の食堂の営業時間は公式に出ていません（要確認）", "The café’s hours inside the zoo are not published (please check)"),
              row("bus", "正門前「円山動物園正門」13:20 → 大倉山ジャンプ競技場 13:33（くらまる号、240円）。14:20・15:20発も", "Maruyama Zoo Main Gate 13:20 → Okurayama Ski Jump Stadium 13:33 (Kuramaru bus, ¥240); also 14:20 and 15:20")],
        tip=T("開園時間・休園日・入園料は札幌市の公式ページ、バスの時刻は乗換案内（2026年12月3日・5日）で確認しました。動物の展示は入れ替わることがあります。",
              "Hours, closing days and admission are from the city’s official pages; bus times from a route planner for 3 and 5 December 2026. Which animals are on show can change."),
        time=(VIS, "10:45〜13:10（園内でお昼）", "10:45–13:10 (lunch inside)"),
        photos=W("zoo"))

    S_OKURA = dict(
        id="okurayama", name=T("大倉山（おおくらやま）ジャンプ競技場・札幌オリンピックミュージアム", "Okurayama Ski Jump Stadium & Sapporo Olympic Museum"),
        kind=T("展望台・ミュージアム", "Viewpoint & museum"),
        blurb=T("ジャンプ台のスタート地点から、札幌の街を見下ろす。", "Look down on Sapporo from the top of an Olympic ski jump."),
        caution=T("大会・公式練習の日はリフトに乗れません", "No lift on competition and official practice days"),
        lat=43.05151, lng=141.28987,
        body=T(
            "1972年の札幌オリンピックで、ジャンプ90m級（いまのラージヒル）の舞台になったジャンプ台です。2人乗りのリフトでジャンプ台の横を上がると、標高307mの展望ラウンジ。スタート地点の高さから見下ろすと、急な斜面の先に札幌の街と石狩平野が広がり、晴れた日は石狩湾まで見えます。\n\n"
            "ふもとの札幌オリンピックミュージアムでは、スキーやスケートの歴史と、冬季オリンピックの名場面をシアターで見られます。リフト往復1,000円、ミュージアム670円で、両方のセット券は1,370円（高校生以上）。冬（11月〜4月はじめ）のリフトは9:00〜17:00、ミュージアムは9:30〜17:00で、どちらも券売・入館は30分前まで。\n\n"
            "ジャンプの大会と公式練習の日はリフトが動きません。雪の季節は大会が多いので、行く日の朝に公式サイトの「運行状況」を見てください。リフトは屋根のない椅子なので、冬は手袋と帽子を。山頂のカフェ（冬は9:30〜16:30）で温まれます。\n\n"
            "帰りは15:32の「くらまる号」で円山公園駅前へ（15:51着）。藻岩山行きのバスは同じ円山バスターミナルから出ます。",
            "This is the jump used for the 90 m (now large hill) event at the 1972 Sapporo Winter Olympics. A two-seater chairlift runs up beside the jump to a viewing lounge 307 m above sea level. From the height of the start gate you look down the steep landing slope to the city and the Ishikari plain, and on a clear day to Ishikari Bay.\n\n"
            "At the bottom, the Sapporo Olympic Museum covers the history of skiing and skating and shows highlights of the Winter Games in its theatre. The lift is ¥1,000 return and the museum ¥670, or ¥1,370 for both (ages 16 and up). In winter (November to early April) the lift runs 9:00–17:00 and the museum is open 9:30–17:00, with tickets and entry until 30 minutes before closing.\n\n"
            "The lift does not run on competition or official practice days, and in the snow season there are plenty of those, so check the “operating status” page on the official site that morning. The lift is an open chair, so bring gloves and a hat in winter; the café at the top (9:30–16:30 in winter) is the place to warm up.\n\n"
            "Head back on the 15:32 Kuramaru bus to Maruyama-koen-ekimae (arriving 15:51). The bus to Mt. Moiwa leaves from the same Maruyama bus terminal."),
        gmaps=[gm("大倉山ジャンプ競技場", "Okurayama Ski Jump Stadium", 43.05151, 141.28987, "大倉山ジャンプ競技場"),
               gm("大倉山展望台", "Okurayama viewing lounge", 43.05076, 141.28586, "大倉山展望台")],
        links=[link("official", "大倉山ジャンプ競技場 公式サイト", "Okurayama Ski Jump Stadium official site", U["okura"], U["okura"] + "en/"),
               link("info", "営業時間", "Opening hours", U["okura_guide"]),
               link("info", "料金", "Prices", U["okura_fee"]),
               link("info", "運行状況（リフト）", "Lift operating status", U["okura_status"]),
               link("info", "さっぽろセレクト（共通券）", "Sapporo Select (combined ticket)", U["select"])],
        notices=[N_OKURA_EVENT, N_SELECT, N_WINTER],
        rows=[row("hours", "冬期 リフト 9:00〜17:00（11月1日〜4月5日）、ミュージアム 9:30〜17:00（11月1日〜4月21日）。券売・入館は30分前まで", "Winter: lift 9:00–17:00 (1 Nov – 5 Apr), museum 9:30–17:00 (1 Nov – 21 Apr); tickets and entry until 30 minutes before closing", until="2027-04-21"),
              row("hours", "夏期 リフト 8:30〜18:00、ミュージアム 9:00〜18:00（4月22日〜10月31日）", "Summer: lift 8:30–18:00, museum 9:00–18:00 (22 Apr – 31 Oct)"),
              row("closed", "12月31日〜1月3日。ジャンプ大会と公式練習の日はリフト運休。2026年12月5日は15:00まで", "31 Dec – 3 Jan; no lift on competition and practice days; closes at 15:00 on 5 Dec 2026"),
              row("fee", "リフト往復 大人（中学生以上）1,000円・小人500円。ミュージアム 大人（高校生以上）670円、中学生以下無料。セット券1,370円", "Lift return: ¥1,000 (13+), ¥500 children. Museum: ¥670 (16+), free for younger. Both: ¥1,370"),
              row("bus", "帰り：大倉山ジャンプ競技場 15:32 → 円山公園駅前 15:51（くらまる号、240円）", "Back: Okurayama Ski Jump Stadium 15:32 → Maruyama-koen-ekimae 15:51 (Kuramaru bus, ¥240)")],
        tip=T("時間・料金・大会日の運休・年末年始は公式サイト、バスの時刻は乗換案内（2026年12月3日・5日）で確認しました。",
              "Hours, prices, competition-day closures and the New Year closure are from the official site; bus times from a route planner for 3 and 5 December 2026."),
        time=(VIS, "13:35〜15:30", "13:35–15:30"),
        photos=W("okurayama"))

    S_SHIROI = dict(
        id="shiroi", name=T("白い恋人パーク", "Shiroi Koibito Park"),
        kind=T("お菓子の工場・庭", "Chocolate factory & gardens"),
        blurb=T("大倉山の代わりに。冬は16:00からイルミネーション。", "Instead of Okurayama; lit up from 16:00 in winter."),
        caution=T("有料エリアの受付は16:30まで", "The ticket desk for the paid area closes at 16:30"),
        lat=43.08869, lng=141.27168,
        body=T(
            "北海道の土産でよく知られたクッキー「白い恋人」を作る石屋製菓が、工場のまわりに作った施設です。地下鉄東西線の終点「宮の沢」駅の出口1から歩いて7分。円山公園駅からは10分・250円です。\n\n"
            "外のエリア（中庭のローズガーデン、からくり時計塔）は無料で、有料エリア（大人1,200円）では工場の製造ラインを見学路から見られます。\n\n"
            "2026年12月1日から2027年3月31日は「スイートイルミネーション」の期間で、パークの営業が10:00〜19:00、点灯は16:00〜19:00（無料のエリア）。英国風の建物とレンガの街並みが雪と光に包まれるのが、この時期の見どころです。\n\n"
            "選んだ日は、動物園を13:10に出て円山公園駅へ歩き、13:36ごろの地下鉄で宮の沢へ。14:00に着いて先に有料エリア、暗くなったら外のイルミネーション。16:40ごろの地下鉄で円山公園へ戻り、16:55の［循環円11］で藻岩山へ向かいます。",
            "Ishiya, the maker of the Shiroi Koibito cookies that are Hokkaido’s best-known souvenir, built this around its factory. It is a seven-minute walk from Exit 1 of Miyanosawa, the western terminus of the Tozai subway line, 10 minutes and ¥250 from Maruyama-koen.\n\n"
            "The outdoor part — the rose garden courtyard and the chiming clock tower — is free; in the paid area (¥1,200 for adults) a walkway looks down on the production lines.\n\n"
            "From 1 December 2026 to 31 March 2027 the Sweet Illumination is on: the park is open 10:00–19:00 and the lights are on from 16:00 to 19:00, in the free part of the park. The English-style buildings and brick streets under snow and lights are the point of the season.\n\n"
            "If you choose it, leave the zoo at 13:10, walk to Maruyama-koen Station and catch a train at about 13:36 to Miyanosawa. Arrive at 14:00, do the paid area first and step out for the lights once it is dark. Take a train back to Maruyama-koen at about 16:40 and the 16:55 Junkan En 11 bus to Mt. Moiwa."),
        gmaps=[gm("白い恋人パーク", "Shiroi Koibito Park", 43.08869, 141.27168, "白い恋人パーク"),
               gm("地下鉄 宮の沢駅", "Miyanosawa Station", 43.08950, 141.27797, "札幌市営地下鉄 宮の沢駅")],
        links=[link("official", "白い恋人パーク 公式サイト", "Shiroi Koibito Park official site", U["shiroi"], U["shiroi_en"]),
               link("info", "スイートイルミネーション", "Sweet Illumination", U["shiroi_illum"]),
               link("info", "アクセス", "Getting there", U["shiroi_access"])],
        notices=[N_SHIROI_ILLUM, N_WINTER],
        rows=[row("hours", "イルミネーション期間（2026年12月1日〜2027年3月31日）10:00〜19:00、点灯16:00〜19:00", "Illumination season (1 Dec 2026 – 31 Mar 2027): 10:00–19:00, lit 16:00–19:00", until="2027-03-31"),
              row("hours", "有料エリア：チケットセンター受付10:00〜16:30、工場など10:00〜17:30", "Paid area: ticket desk 10:00–16:30, factory 10:00–17:30", until="2027-03-31"),
              row("fee", "有料エリア 大人（16歳以上）1,200円、3歳以下無料。イルミネーションと中庭は無料", "Paid area: adults (16+) ¥1,200, under-4s free. The illumination and courtyard are free"),
              row("closed", "年中無休", "Open every day"),
              row("train", "円山公園 13:36 → 宮の沢 13:46（地下鉄東西線、10分・250円）。帰り 宮の沢 16:42 → 円山公園 16:52", "Maruyama-koen 13:36 → Miyanosawa 13:46 (Tozai line, 10 min, ¥250); back Miyanosawa 16:42 → Maruyama-koen 16:52")],
        tip=T("イルミネーションの期間と時間、有料エリアの時間と料金は公式サイト、地下鉄の時刻は乗換案内（2026年12月3日・5日）で確認しました。",
              "The illumination dates and times and the paid area’s hours and prices are from the official site; subway times from a route planner for 3 and 5 December 2026."),
        time=(VIS, "14:00〜16:35（大倉山の代わりに選んだ日）", "14:00–16:35 (if chosen instead of Okurayama)"),
        photos=W("shiroi"))

    S_MOIWA = dict(
        id="moiwa", name=T("藻岩山（もいわやま）の夜景", "The night view from Mt. Moiwa"),
        kind=T("ロープウェイ・展望台", "Ropeway & observatory"),
        blurb=T("標高531m。日の入りのあと、街の光が石狩湾まで広がります。", "531 m up: after sunset the city’s lights spread to the bay."),
        caution=T("冬（12〜3月）は11:00から。12月31日・1月1日は休業", "Winter hours (Dec–Mar) start at 11:00; closed 31 Dec and 1 Jan"),
        lat=43.02224, lng=141.32245,
        body=T(
            "札幌の街のすぐ南にある標高531mの山。ロープウェイで中腹駅まで、そこから「もーりすカー」というミニケーブルカーで山頂駅へ。展望台からは、碁盤の目の光が石狩湾まで広がって見えます。\n\n"
            "このマップでは、円山公園駅前16:10発の［循環円11］で16:26に山麓駅へ。12月の日の入りは16時ごろなので、山頂に着くころには空の色が残っていて、そこから夜景に変わっていきます。公式サイトのトップには、その日の日没と夜景の時刻が出ています（2026年11月29日は日没16:02、夜景16:22）。1月・2月は日の入りが遅くなるので、16:55か17:10のバスでも間に合います。山頂は街より風が強く、体感温度がずっと低いので、手袋と帽子を。\n\n"
            "料金はロープウェイとミニケーブルカーのセット往復で大人2,100円（ロープウェイだけの往復は1,400円）。「さっぽろセレクト」なら大倉山とあわせて安くなります。山頂にレストラン「ザ ジュエルズ」があり、冬のディナーは17:00〜21:00（LO19:30）。\n\n"
            "帰りは山麓駅から無料シャトルバスで市電の「ロープウェイ入口」へ出て、市電ですすきのへ（18:10ごろの市電で18:43ごろ着、33分・230円）。",
            "A 531 m hill immediately south of the city. A ropeway takes you to the mid-station and a little cable car called the Morris Car on to the summit, where the grid of lights spreads out to Ishikari Bay.\n\n"
            "On this map you take the 16:10 Junkan En 11 bus from Maruyama-koen-ekimae, reaching the base station at 16:26. Sunset in December is around 16:00, so there is still colour in the sky when you reach the top, and you watch it turn into the night view. The front page of the official site gives the day’s sunset and “night view” times (16:02 and 16:22 on 29 November 2026). In January and February the sun sets later, so the 16:55 or 17:10 bus works too. The summit is windier than the city and feels far colder: bring gloves and a hat.\n\n"
            "A return ticket for the ropeway and cable car together is ¥2,100 for adults (¥1,400 for the ropeway alone). The Sapporo Select ticket makes it cheaper together with Okurayama. The summit restaurant, The Jewels, serves dinner 17:00–21:00 in winter (last orders 19:30).\n\n"
            "To come back, take the free shuttle from the base station to the Ropeway Iriguchi tram stop and the tram to Susukino (a tram at about 18:10 arrives around 18:43; 33 minutes, ¥230)."),
        gmaps=[gm("もいわ山ロープウェイ 山麓駅", "Mt. Moiwa Ropeway base station", 43.03628, 141.33400, "札幌もいわ山ロープウェイ 山麓駅"),
               gm("藻岩山 山頂展望台", "Mt. Moiwa summit observatory", 43.02224, 141.32245, "藻岩山 山頂展望台")],
        links=[link("official", "札幌もいわ山ロープウェイ 公式サイト", "Mt. Moiwa Ropeway official site (the site switches language itself)", U["moiwa"]),
               link("info", "営業時間・料金", "Hours and fares", U["moiwa_guide"]),
               link("info", "地下鉄／バスでの行き方", "By subway and bus", U["moiwa_bus"]),
               link("info", "山頂展望台ライブカメラ", "Summit live camera", U["moiwa_cam"])],
        notices=[N_MOIWA_BUS, N_MOIWA_WINTER, N_MOIWA_WEATHER, N_MOIWA_SHUT, N_DARK],
        rows=[row("hours", "冬（12月〜3月）ロープウェイ 11:00〜22:00（上り最終21:30）、ミニケーブルカー 11:10〜21:50", "Winter (Dec–Mar): ropeway 11:00–22:00 (last up 21:30), cable car 11:10–21:50", until="2027-03-28"),
              row("hours", "夏（4月〜11月）ロープウェイ 10:30〜22:00（上り最終21:30）、ミニケーブルカー 10:30〜21:50", "Summer (Apr–Nov): ropeway 10:30–22:00 (last up 21:30), cable car 10:30–21:50"),
              row("closed", "12月31日・1月1日は休業。2027年3月29日〜4月28日は整備点検で全館休業", "Closed 31 December and 1 January; closed for maintenance 29 March – 28 April 2027"),
              row("fee", "ロープウェイ＋ミニケーブルカー 往復 大人2,100円・小人1,050円。ロープウェイのみ往復 大人1,400円", "Ropeway + cable car return: adults ¥2,100, children ¥1,050. Ropeway only, return: adults ¥1,400"),
              row("bus", "円山公園駅前 16:10 → もいわ山ロープウェイ 16:26（循環円11、240円）。平日は15:10・16:55・17:10発も、土曜は15:00・15:55・16:55・17:10発も", "Maruyama-koen-ekimae 16:10 → Mt. Moiwa Ropeway 16:26 (Junkan En 11, ¥240); also 15:10, 16:55, 17:10 on weekdays and 15:00, 15:55, 16:55, 17:10 on Saturdays"),
              row("train", "帰り：山麓駅から無料シャトルバスで市電「ロープウェイ入口」へ。18:10ごろの市電ですすきの18:43ごろ（33分・230円）", "Back: free shuttle to the Ropeway Iriguchi tram stop, then a tram at about 18:10 to Susukino (about 18:43; 33 min, ¥230)"),
              row("pay", "交通系ICカード・クレジットカードが使えます", "Transport IC cards and credit cards accepted")],
        tip=T("営業時間・料金・冬期の変更・休業期間・行き方は公式サイトで確認しました。バスと市電の時刻は乗換案内（2026年12月3日・5日）です。",
              "Hours, fares, the winter change, the maintenance closure and the access are from the official site. Bus and tram times are from a route planner for 3 and 5 December 2026."),
        time=(VIS, "16:26〜18:00（日の入りから夜景へ）", "16:26–18:00 (from sunset into the night view)"),
        photos=W("moiwa"))

    S_SUSUKINO = susukino_spot(
        W("susukino"), (VIS, "18:40〜21:00（晩ごはん）", "18:40–21:00 (dinner)"),
        "藻岩山から市電で30分あまり。この日の最後は、すすきので晩ごはんです。",
        "Susukino is just over thirty minutes from Mt. Moiwa by tram, and dinner here ends the day.")

    return [S_EKI, S_JINGU, S_ZOO, S_OKURA, S_SHIROI, S_MOIWA, S_SUSUKINO]


def build():
    S = spots()
    N = {s["id"]: i for i, s in enumerate(S, 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    hints = [
        h("shiroi", {"any": ns("shiroi"), "andAny": ns("okurayama")},
          "大倉山（西の山の上）と白い恋人パーク（地下鉄の終点の宮の沢）は、どちらも2時間ほどかかります。両方入れると藻岩山に着くのが18時すぎになるので、どちらか1つにしてください。",
          "Okurayama and Shiroi Koibito Park each take about two hours. With both, you would reach Mt. Moiwa after 18:00, so choose one."),
        h("shiroi", {"any": ns("shiroi"), "none": ns("okurayama")},
          "白い恋人パークを選んだ日は、動物園を13:10に出て円山公園駅へ（徒歩15分）、13:36ごろの地下鉄で宮の沢へ。16:40ごろの地下鉄で戻って、16:55の［循環円11］で藻岩山へ（17:11着）。山頂で夜景を見て、すすきのは19:30ごろです。",
          "With Shiroi Koibito Park, leave the zoo at 13:10, walk to Maruyama-koen Station (15 minutes) and take a train at about 13:36 to Miyanosawa. Come back on a train at about 16:40 and take the 16:55 Junkan En 11 bus to Mt. Moiwa (arriving 17:11). After the night view you reach Susukino at about 19:30."),
        h("zoo", {"none": ns("zoo")},
          "動物園に行かない日は、北海道神宮のあと円山公園駅のまわりで早めのお昼にして、円山バスターミナル4番のりばから「くらまる号」で大倉山へ（毎時15分ごろ発、17分）。大倉山で時間に余裕ができます。",
          "Without the zoo, have an early lunch around Maruyama-koen Station after the shrine and take the Kuramaru bus from stand 4 of the Maruyama bus terminal to Okurayama (around a quarter past each hour, 17 minutes). You gain time at Okurayama."),
        h("okurayama", {"any": ns("okurayama")},
          "大倉山はジャンプの大会と公式練習の日はリフトに乗れません（ミュージアムは開いています）。行く日の朝に、公式サイトの「運行状況」を見てください。",
          "There is no lift at Okurayama on competition and official practice days (the museum stays open). Check the “operating status” page on the official site that morning."),
        h("moiwa", {"none": ns("moiwa")},
          "藻岩山に行かない日は、円山公園駅から地下鉄で大通へ戻って、テレビ塔の展望台（22:00まで）か大通公園のイルミネーション（12月25日まで）へ。「札幌の街なか」のマップにあります。",
          "Without Mt. Moiwa, ride the subway back to Odori for the TV Tower observatory (open to 22:00) or the Odori illumination (until 25 December), both on the “central Sapporo” map."),
    ]
    sections = [
        {"first": 1, "last": 3, "area": T("円山（午前）", "Maruyama · morning"),
         "title": T("森の中の神宮と、雪の動物園でお昼", "A shrine in the woods, and lunch at the zoo in the snow")},
        {"first": 4, "last": 5, "area": T("午後に1つ", "One for the afternoon"),
         "title": T("大倉山のジャンプ台か、白い恋人パーク", "The Okurayama ski jump, or Shiroi Koibito Park")},
        {"first": 6, "last": 7, "area": T("日の入りと夜", "Sunset & evening"),
         "title": T("藻岩山の夜景と、すすきの", "The night view from Mt. Moiwa, and Susukino")},
    ]
    data = {
        "id": ID, "course": "late",
        "_note": "札幌 円山・大倉山と藻岩山の夜景（sapporo-maruyama/ のページ専用。形は eizan-line.json と同じ）。9:15にホテルを出る。"
                 "北海道神宮→円山動物園→大倉山→藻岩山の夜景→すすきの。白い恋人パークは大倉山の代わりに選ぶ場所。"
                 "写真はすべて Wikimedia Commons（一覧は scripts/sapporo_maruyama_web_photos.json）。info.checked と sources.checked は確認した日、"
                 "sources.saw はそのページで見た内容、info.verified=false は公式サイトで確認できなかった情報がある（要確認）。"
                 "このファイルは scripts/build_sapporo_maruyama_data.py で作る（直接直さない）。",
        "sections": sections,
        "focus": {"first": 1, "last": 6},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。出発の駅と、晩ごはんのすすきのはいつも入る。",
                 "defaultMode": "pick",
                 "picks": [N[s["id"]] for s in S if s["id"] not in ("eki", "susukino")],
                 "defaultPicks": ns("jingu", "zoo", "okurayama", "moiwa"),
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
