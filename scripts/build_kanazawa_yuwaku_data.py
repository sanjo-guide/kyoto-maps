#!/usr/bin/env python3
"""湯涌温泉（金沢駅のまわりのホテルから）のデータを書き出す。コースは1つ（平日と土日祝の時刻を両方書いてある）。

使い方: python3 scripts/build_kanazawa_yuwaku_data.py   （そのあと python3 scripts/sync_kanazawa_yuwaku.py）
- data/routes/kanazawa-yuwaku.json … 金沢駅 → 近江町市場で朝ごはん → 武蔵ヶ辻・近江町市場 11:33（土日祝 10:33）の北鉄バス 12湯涌線 →
  金沢湯涌江戸村 → 温泉街と湯涌稲荷神社 → 金沢湯涌夢二館 → 玉泉湖と氷室小屋 → 総湯 白鷺の湯（足湯）→ 15:57（土日祝 15:30）の帰りのバスを
  「崎浦・県立図書館口」で降りて石川県立図書館 → 歩いて酒楽で晩ごはん → 天徳院前からバスで金沢駅
- 2026-11-30 オーナーの案（「湯涌温泉の帰りに酒楽に寄れるんじゃないですか？県立図書館もバスの通り道のはず」）で、最後を魚がし食堂から図書館と酒楽に変えた。
  湯涌線が崎浦・県立図書館口を通ることは乗換案内で確認（平日・土曜・日曜）。月曜と図書館の休館中（2026-12-21〜2027-01-25）は、バスをそのまま金沢駅まで乗る案内
- 2026-11-29 オーナーの希望（金沢市内を京都のように何枚ものマップに）で作った。オーナーは湯涌に行っていないので、写真は全部 Wikimedia Commons、文章は中立に
- 湯涌には、公式に時間を確かめられた食事の店が見つからなかった。だから近江町市場でしっかり食べてから行く形にしてある
- 火曜は江戸村と夢二館が休み（祝日なら翌平日）、毎月第3木曜は白鷺の湯と足湯が休み。白鷺の湯のタトゥーの扱いは公式に書かれていない（要確認）
- 江戸村は「写真等の掲載」に事前の許可が必要な施設（公式のご利用案内）。そのため江戸村の写真は、運営する金沢市が Commons に出している写真（2014年2月）と、
  通りから撮った入口の写真（663highland、2013年11月）だけにしている。夢二館も外観だけ
- バスは乗換案内の2026年12月3日（木）・5日（土）のダイヤと、湯涌温泉観光協会の時刻表（令和8年3月15日現在）
- 写真：Wikimedia Commons（<id>-w<n>.jpg、一覧は scripts/kanazawa_yuwaku_web_photos.json）。金沢駅は kanazawa-port、近江町市場・県立図書館・酒楽は kanazawa-city と同じオーナーの写真
- 近江町市場・県立図書館の文章は scripts/build_kanazawa_city_data.py の S をそのまま使う（2026-11-30 の決まり「体験の話は書かない」に合わせて中立の言い方に直した文）。
  酒楽はオーナーの文（kanazawa/js/data.js と同じ）をそのまま使い、そのあとの行き方・帰りのバスだけこのファイルで書いている
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
"""
import json, os, sys, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "scripts"))
import build_kanazawa_city_data as K  # noqa: E402

IMG = f"{R}/images/kanazawa-yuwaku"
CHECKED = "2026-11-29"
DEP = ("おすすめ出発時間", "Recommended departure time")
VIS = ("おすすめ訪問時間", "Recommended visit time")
T, gm, link, row, q = K.T, K.gm, K.link, K.row, K.q


def cc(x):
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/kanazawa_yuwaku_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
EW, ON = W("edomura"), W("onsengai")
PHOTOS = dict(
    kanazawa=own("kanazawa", 3),
    omicho=own("omicho", 7),
    edomura=[EW[0], EW[3], EW[2], EW[4], EW[1]],
    onsengai=[ON[0], ON[1], ON[2], ON[4], ON[5]],
    yumeji=W("yumeji"),
    gyokusen=W("gyokusen"),
    shirasagi=W("shirasagi") + [ON[3]],
    library=own("library", 9),
    syuraku=own("syuraku", 7),
)

D1, D2, D3 = "2026-12-03", "2026-12-05", "2026-12-06"
STOP_M, STOP_Y = "武蔵ケ辻・近江町市場/北陸鉄道バス", "湯涌温泉/北陸鉄道バス"
STOP_L, STOP_T = "崎浦・県立図書館口/北陸鉄道バス", "天徳院前/北陸鉄道バス"
U = dict(
    yw="https://www.yuwaku.gr.jp/", yw_spa="https://www.yuwaku.gr.jp/spa/", yw_spot="https://www.yuwaku.gr.jp/spot/",
    yw_access="https://www.yuwaku.gr.jp/access/", yw_en="https://yuwaku.gr.jp/en/",
    edomura="https://www.kanazawa-museum.jp/edomura/", edomura_g="https://www.kanazawa-museum.jp/edomura/guide/index.html",
    yumeji="https://www.kanazawa-museum.jp/yumeji/", yumeji_g="https://www.kanazawa-museum.jp/yumeji/guide/index.html",
    vk="https://visitkanazawa.jp/en/accommodations/detail_10255.html",
    touch="https://www.hokutetsu.co.jp/touch/", ic="https://www.hokutetsu.co.jp/tourism-bus/kyotsu/",
    city="../kanazawa-city/", west="../kanazawa-west/", museums="../kanazawa-museums/",
)
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("武蔵ヶ辻・近江町市場→湯涌温泉 平日", q(STOP_M, STOP_Y, D1, "11:00"), "11:33（3番のりば、北鉄バス 12湯涌線 湯涌温泉行）→12:20、630円。金沢駅東口6番は11:28発"),
    ("武蔵ヶ辻・近江町市場→湯涌温泉 土曜", q(STOP_M, STOP_Y, D2, "10:00"), "10:33→11:15、次は12:33→13:20、630円。金沢駅東口6番は10:28発"),
    ("湯涌温泉→金沢駅 平日", q(STOP_Y, "金沢", D1, "12:00"), "12:30→13:29、15:57→16:59、19:45→20:51（このほかはなし）"),
    ("湯涌温泉→金沢駅 土曜", q(STOP_Y, "金沢", D2, "11:00"), "11:30→12:29、13:30→14:29、15:30→16:30、16:47→17:42、18:14→19:13"),
    ("湯涌温泉観光協会 アクセス", U["yw_access"], "金沢駅東口6番乗り場から北陸鉄道バス、片道630円（今後、価格変更の可能性あり）。時刻表は令和8年3月15日現在"),
    ("湯涌温泉観光協会 ゆわくの湯", U["yw_spa"], "総湯 白鷺の湯 7:00〜22:00、毎月第3木曜休み（臨時休業はお知らせ欄）、大人（中学生以上）490円・中人（小学生）130円。白鷺の足湯 9:00〜21:00、第3木曜休み。"
     "養老2年（718年）白鷺の伝説、加賀藩の藩主も常用、竹久夢二と彦乃。泉質 ナトリウム-塩化物・硫酸塩泉。薬師寺の境内に夢二の歌碑。タトゥー・タオルの記載なし"),
    ("湯涌温泉観光協会 ゆわくの名所", U["yw_spot"], "金沢湯涌江戸村：加賀藩を中心とした民家を移築、2010年9月に8棟で開設、2013年9月に紙漉き農家。金沢湯涌夢二館：2000年4月開館、夢二は湯涌を「心の故郷」と記した"),
    ("湯涌温泉観光協会 お知らせ（2026-11-04）", "https://yuwaku.gr.jp/information/14225/", "白鷺の湯 臨時休業 2026年11月17〜19日（メンテナンス）"),
    ("金沢湯涌江戸村 ご利用案内（公式）", U["edomura_g"], "9:00〜17:30（入園17:00まで）、毎週火曜休み（火曜が休日なら翌平日）、12/29〜1/3休み。一般310円、65歳以上210円、高校生以下無料。"
     "1DAYパスポートなど共通観覧券あり。写真等の掲載・三脚の使用は事前許可が必要"),
    ("金沢湯涌江戸村（公式トップ）", U["edomura"], "江戸時代に建てられた本物の住宅を移築。いずれの住宅も中に入って見学・撮影できる"),
    ("金沢湯涌夢二館 ご利用案内（公式）", U["yumeji_g"], "9:00〜17:30（入館17:00まで）、毎週火曜休み（休日なら直後の平日）、12/29〜1/3休み。一般・大学生310円、65歳以上210円、高校生以下無料。"
     "特別展は料金が異なる場合あり。共通観覧券 1DAYパスポート520円"),
    ("湯涌温泉（VISIT KANAZAWA）", U["vk"], "金沢の奥座敷。総湯 白鷺の湯。玉泉湖は周囲500mの人造湖で遊歩道あり、湖畔の氷室小屋に毎年1月に雪を詰め、6月30日に氷室開き。アニメ『花咲くいろは』の舞台のモデル"),
    ("全国共通交通系ICカード（北陸鉄道）", U["ic"], "Suicaなどが使えるのは城下まち金沢周遊バスと金沢ライトアップバスだけ"),
    ("タッチ決済（北陸鉄道）", U["touch"], "路線バス（金沢地区）でクレジットカード等のタッチ決済が使える"),
]] + [dict(what=a, url=b, saw=c, checked="2026-11-30") for a, b, c in [
    ("湯涌温泉→崎浦・県立図書館口 平日", q(STOP_Y, STOP_L, D1, "15:00"), "15:57→16:22（12湯涌線 金沢駅行、小立野一丁目の次）、510円。次は19:45→20:20"),
    ("湯涌温泉→崎浦・県立図書館口 土曜", q(STOP_Y, STOP_L, D2, "15:00"), "15:30→15:55、16:47→17:07、18:14→18:39、510円"),
    ("湯涌温泉→崎浦・県立図書館口 日曜", q(STOP_Y, STOP_L, D3, "15:00"), "15:30→15:50、16:47→17:07、18:14→18:34、510円"),
    ("天徳院前→金沢駅 平日の夜", q(STOP_T, "金沢", D1, "19:45"), "19:57（11錦町B線→東口20:27）、20:22（12湯涌線→20:51）、21:12（10錦町粟崎線→西口21:44）、21:17（12湯涌線→21:46）。270円。20:07の70錦町粟崎線は学期休み期間運休"),
    ("天徳院前→金沢駅 土曜・日曜の夜", q(STOP_T, "金沢", D2, "19:45"), "19:57（→西口20:31）、20:28（→東口20:53）、20:37（→西口21:11）、20:57（→21:23）、21:17（→21:51）。270円。12/6日曜も同じ"),
    ("歩く道のり", "", "崎浦・県立図書館口→図書館 約400m、図書館→酒楽 約1.1km、酒楽→天徳院前 約200m（地図の道のりからの目安）"),
]] + [s for s in K.SOURCES if "近江町" in s["what"] or s["what"] in ("石川県立図書館", "石川県立図書館（VISIT KANAZAWA）")]

BUS = link("info", "北鉄バスのタッチ決済", "Contactless payment on Hokutetsu buses", U["touch"])
YW = link("info", "湯涌温泉観光協会", "Yuwaku Onsen Tourist Association (Japanese)", U["yw"], U["yw_en"])
N_NEWYEAR = {"head": T("年末年始（12月29日〜1月3日）", "New Year (29 Dec–3 Jan)"),
             "text": T("江戸村と夢二館は12月29日〜1月3日が休みです（公式サイト）。年末年始のバスの時刻と白鷺の湯の営業は、北陸鉄道と湯涌温泉観光協会で確かめてください。",
                       "Edomura and the Yumeji museum close from 29 December to 3 January (official sites). Check New Year bus times and the bathhouse’s hours with Hokutetsu and the Yuwaku tourist association."),
             "url": U["yw"], "from": "2026-12-15", "to": "2027-01-03"}
N_LIB = K.notice("図書館は2026年12月21日〜2027年1月25日 休館", "Library closed 21 Dec 2026–25 Jan 2027",
                 "石川県立図書館はこの期間、全館休館です（公式サイト）。この間は、帰りのバスをそのまま金沢駅まで乗り（平日16:59着、土日祝は16:47発で17:42着）、晩ごはんは駅の魚がし食堂（Rinto店）へ。",
                 "The Ishikawa Prefectural Library is closed during this period (official site). Stay on the bus to Kanazawa Station instead (arr. 16:59 on weekdays; at weekends take the 16:47, arr. 17:42) and have dinner at Uogashi Shokudo (Rinto branch) in the station.",
                 K.U["library"], start="2026-11-30", to="2027-01-25")

S = dict(
    kanazawa=dict(
        name=T("金沢駅（出発）", "Kanazawa Station (start)"), kind=T("駅・バス乗り場", "Station and bus stop"),
        blurb=T("湯涌温泉へのバスは1日に数本。朝は近江町市場で食べてから、市場の前のバス停で乗ります。",
                "Only a few buses a day go to Yuwaku Onsen. Eat at Omicho Market first, then board at the stop outside the market."),
        lat=36.57779, lng=136.6491,
        body=T("・湯涌温泉へは北鉄バス 12湯涌線（終点「湯涌温泉」まで、金沢駅から50分ほど、630円）。金沢駅の乗り場は東口6番。このマップでは、途中の「武蔵ヶ辻・近江町市場」3番のりばから乗ります（湯涌温泉観光協会・乗換案内）。\n"
               "・本数が少ないので、行きと帰りの時刻を先に確かめてください。このマップの時刻は乗換案内の2026年12月3日（木）と5日（土）のダイヤです。\n"
               "・払い方：現金か、クレジットカードのタッチ決済（北鉄のICaも可）。Suicaなどの交通系ICカードは、ふつうの路線バスでは使えません（北陸鉄道）。\n"
               "・火曜は江戸村と夢二館が休み（祝日なら次の平日）、毎月第3木曜は白鷺の湯が休みです。\n"
               "・写真は東口の鼓門。",
               "• Hokutetsu bus line 12 (Yuwaku line) runs to the end of the line, Yuwaku Onsen: about 50 minutes and ¥630 from Kanazawa Station, where it leaves from East Exit stop 6. On this map you board it on the way, at Musashigatsuji / Omicho Market stop 3 (Yuwaku tourist association, route planner).\n"
               "• Buses are few, so check the times there and back first. Times on this map are from a route planner for Thu 3 and Sat 5 December 2026.\n"
               "• Payment: cash or a contactless credit card (or Hokutetsu’s ICa). Suica and other transport IC cards don’t work on ordinary route buses (Hokutetsu).\n"
               "• Edomura and the Yumeji museum close on Tuesdays (the next weekday if a holiday); the bathhouse closes on the third Thursday of each month.\n"
               "• Photos: the Tsuzumi-mon gate on the East side."),
        gmaps=[gm("鼓門（金沢駅東口）", "Tsuzumi-mon (East Exit)", 36.57779, 136.6491, "鼓門 金沢駅")],
        links=[BUS, YW, link("info", "金沢 ひがし茶屋街と兼六園のマップ", "Kanazawa: teahouses & Kenrokuen map", U["city"])],
        rows=[row("bus", "金沢駅・武蔵ヶ辻→湯涌温泉 630円", "Kanazawa Station / Musashigatsuji → Yuwaku Onsen ¥630")],
        tip=T("バスの時刻と運賃は乗換案内（2026年12月3日・5日）と湯涌温泉観光協会、払い方は北陸鉄道の公式サイトで確かめました。",
              "Bus times and fares from a route planner (3 and 5 Dec 2026) and the Yuwaku tourist association; payment from Hokutetsu.")),

    omicho=K.S["omicho"],

    edomura=dict(
        name=T("金沢湯涌江戸村（かなざわゆわくえどむら）", "Kanazawa Yuwaku Edo Village"), kind=T("江戸時代の民家の野外博物館（310円）", "Open-air museum of Edo-period houses (¥310)"),
        caution=T("火曜休み（祝日なら次の平日）。入園17:00まで", "Closed Tuesdays (next weekday if a holiday). Last entry 17:00"),
        blurb=T("加賀藩の農家や商家、武士の家を移してきた野外博物館。どの家も中に入って見学できます。",
                "An open-air museum of farmhouses, merchant houses and a samurai house moved here from around the old Kaga domain. You can go inside every house."),
        lat=36.49066, lng=136.75661,
        body=T("・江戸時代の加賀藩を中心とした民家を移して公開している野外博物館。2010年に農家・武士住宅・商家・宿場問屋・武家門など8棟で開き、2013年に紙漉き農家が加わりました（湯涌温泉観光協会）。どの住宅も、中に入って見学できます（公式サイト）。\n"
               "・9:00〜17:30（入園は17:00まで）。火曜休み（火曜が祝日なら次の平日）、12月29日〜1月3日休み。一般310円、65歳以上210円、高校生以下無料（公式サイト）。\n"
               "・夢二館にも入るなら、金沢市の文化施設の共通観覧券「1DAYパスポート」（520円）が少しお得です（両館の公式サイト）。\n"
               "・バスの終点「湯涌温泉」から北へ歩いて5分ほど。\n"
               "・写真は Wikimedia Commons（入口 2013年11月、雪の日 2014年2月）。",
               "• An open-air museum of houses from the Edo-period Kaga domain and around. It opened in 2010 with eight buildings, among them farmhouses, a samurai house, merchant houses, a post-town wholesaler’s house and a samurai gate; a papermaker’s farmhouse was added in 2013 (Yuwaku tourist association). You can go inside every house (official site).\n"
               "• 9:00–17:30 (last entry 17:00). Closed Tuesdays (the next weekday if Tuesday is a holiday) and 29 Dec–3 Jan. Adults ¥310, 65 and over ¥210, high-school age and under free (official site).\n"
               "• If you also visit the Yumeji museum, Kanazawa’s shared “1DAY Passport” for city cultural facilities (¥520) saves a little (both official sites).\n"
               "• About 5 minutes’ walk north of the Yuwaku Onsen bus stop.\n"
               "• Photos from Wikimedia Commons (the entrance, November 2013; snow, February 2014)."),
        gmaps=[gm("金沢湯涌江戸村", "Kanazawa Yuwaku Edo Village", 36.49066, 136.75661, "金沢湯涌江戸村")],
        links=[link("official", "金沢湯涌江戸村（ご利用案内）", "Kanazawa Yuwaku Edo Village (official, Japanese)", U["edomura_g"]),
               link("info", "金沢湯涌江戸村（公式トップ）", "Edo Village top page (Japanese)", U["edomura"])],
        rows=[row("hours", "9:00〜17:30（入園17:00まで）", "9:00–17:30 (last entry 17:00)"),
              row("fee", "一般310円、65歳以上210円、高校生以下無料", "Adults ¥310; 65+ ¥210; high-school age and under free"),
              row("closed", "火曜（祝日なら次の平日）、12月29日〜1月3日", "Tuesdays (next weekday if a holiday); 29 Dec–3 Jan")],
        tip=T("時間・料金・休みは金沢湯涌江戸村の公式サイト、建物のことは湯涌温泉観光協会で確かめました。",
              "Hours, fees and closing days from the village’s website; the buildings from the Yuwaku tourist association.")),

    onsengai=dict(
        name=T("湯涌温泉の温泉街と湯涌稲荷神社", "Yuwaku Onsen village and Inari Shrine"), kind=T("山あいの温泉街（自由に歩ける）", "Hot-spring village in the hills (free)"),
        blurb=T("開湯1300年といわれる「金沢の奥座敷」。短い通りに湯宿が並び、夢二館の横には朱色の鳥居が続く稲荷神社。",
                "Kanazawa’s quiet hot-spring retreat, said to be 1,300 years old: a short street of inns, and a row of red torii beside the Yumeji museum."),
        lat=36.48700, lng=136.75650,
        body=T("・養老2年（718年）、傷を癒す白鷺を見た農夫が見つけたと伝わる温泉。加賀藩の藩主も使い、「金沢の奥座敷」と呼ばれてきました。大正の詩人画家・竹久夢二が恋人の彦乃と過ごした湯としても知られます（湯涌温泉観光協会）。\n"
               "・アニメ『花咲くいろは』の舞台のモデルになった町としても知られています（VISIT KANAZAWA）。\n"
               "・江戸村から湯宿の並ぶ通りを南へ歩いて5分ほどで、夢二館と総湯 白鷺の湯の広場。夢二館のすぐ横に、朱色の鳥居が並ぶ湯涌稲荷神社があります。\n"
               "・冬は雪が積もります。滑りにくい靴で。\n"
               "・写真は Wikimedia Commons（2013年11月、2014年2月）。",
               "• Legend says a farmer found the spring in 718 after seeing a white heron healing its wounds in the water. The lords of Kaga bathed here, and it became known as Kanazawa’s quiet retreat in the hills. The Taisho-era poet and painter Takehisa Yumeji stayed here with his love, Hikono (Yuwaku tourist association).\n"
               "• The village is also known as a model for the setting of the anime “Hanasaku Iroha” (VISIT KANAZAWA).\n"
               "• From Edomura, walk about 5 minutes south along the street of inns to the square with the Yumeji museum and the Shirasagi bathhouse. Right beside the museum, a row of red torii leads to Yuwaku Inari Shrine.\n"
               "• Snow settles here in winter: wear shoes with grip.\n"
               "• Photos from Wikimedia Commons (November 2013 and February 2014)."),
        gmaps=[gm("湯涌温泉（温泉街）", "Yuwaku Onsen", 36.48700, 136.75650, "湯涌温泉 金沢"),
               gm("湯涌稲荷神社", "Yuwaku Inari Shrine", 36.48591, 136.75822, "湯涌稲荷神社")],
        links=[YW, link("info", "湯涌温泉（VISIT KANAZAWA）", "Yuwaku Onsen (VISIT KANAZAWA)", U["vk"])],
        rows=[row("fee", "無料（自由に歩ける）", "Free to walk around")],
        tip=T("温泉の歴史は湯涌温泉観光協会、町の紹介はVISIT KANAZAWAで確かめました。",
              "History from the Yuwaku tourist association; background from VISIT KANAZAWA.")),

    yumeji=dict(
        name=T("金沢湯涌夢二館（かなざわゆわくゆめじかん）", "Kanazawa Yuwaku Yumeji-kan Museum"), kind=T("竹久夢二の記念館（310円）", "Takehisa Yumeji museum (¥310)"),
        caution=T("火曜休み（祝日なら次の平日）。入館17:00まで", "Closed Tuesdays (next weekday if a holiday). Last entry 17:00"),
        blurb=T("大正の詩人画家・竹久夢二の記念館。夢二が「心の故郷」と書いた湯涌の、総湯のとなりに建っています。",
                "A museum of the Taisho-era poet and painter Takehisa Yumeji, next to the bathhouse in the village he called the home of his heart."),
        lat=36.48593, lng=136.75746,
        body=T("・竹久夢二（1884〜1934年）は大正時代を代表する詩人画家。美人画やデザイン、子どもの絵で知られます。夢二は湯涌を「心の故郷」と書き、ここに画室を建てたいと語っていました。館は2000年4月に開きました（湯涌温泉観光協会）。\n"
               "・9:00〜17:30（入館は17:00まで）。火曜休み（祝日なら次の平日）、12月29日〜1月3日休み。一般・大学生310円、65歳以上210円、高校生以下無料。特別展のときは料金が変わることがあります（公式サイト）。\n"
               "・近くの薬師寺の境内に、夢二が湯涌で詠んだ歌の碑があります。「湯涌なる山ふところの小春日に眼閉ぢ死なむときみのいふなり」（湯涌温泉観光協会）。\n"
               "・写真は Wikimedia Commons（外観、2013年11月と2014年2月）。",
               "• Takehisa Yumeji (1884–1934) was a leading poet and painter of the Taisho era, known for his paintings of women, his designs and his pictures for children. He called Yuwaku the home of his heart and dreamed of building a studio here. The museum opened in April 2000 (Yuwaku tourist association).\n"
               "• 9:00–17:30 (last entry 17:00). Closed Tuesdays (the next weekday if a holiday) and 29 Dec–3 Jan. Adults and university students ¥310, 65 and over ¥210, high-school age and under free; special exhibitions may cost more (official site).\n"
               "• In the grounds of nearby Yakushi-ji temple stands a stone carved with a poem Yumeji wrote at Yuwaku (Yuwaku tourist association).\n"
               "• Photos from Wikimedia Commons (outside, November 2013 and February 2014)."),
        gmaps=[gm("金沢湯涌夢二館", "Kanazawa Yuwaku Yumeji-kan Museum", 36.48593, 136.75746, "金沢湯涌夢二館")],
        links=[link("official", "金沢湯涌夢二館（ご利用案内）", "Yumeji-kan Museum (official, Japanese)", U["yumeji_g"]),
               link("info", "金沢湯涌夢二館（公式トップ）", "Yumeji-kan top page (Japanese)", U["yumeji"])],
        rows=[row("hours", "9:00〜17:30（入館17:00まで）", "9:00–17:30 (last entry 17:00)"),
              row("fee", "一般・大学生310円、65歳以上210円、高校生以下無料", "Adults ¥310; 65+ ¥210; high-school age and under free"),
              row("closed", "火曜（祝日なら次の平日）、12月29日〜1月3日", "Tuesdays (next weekday if a holiday); 29 Dec–3 Jan")],
        tip=T("時間・料金・休みは金沢湯涌夢二館の公式サイト、夢二と湯涌の話は湯涌温泉観光協会で確かめました。",
              "Hours, fees and closing days from the museum’s website; Yumeji and Yuwaku from the Yuwaku tourist association.")),

    gyokusen=dict(
        name=T("玉泉湖（ぎょくせんこ）と氷室小屋", "Gyokusen-ko pond and the Himuro snow hut"), kind=T("温泉街の奥の湖（無料）", "Pond above the village (free)"),
        blurb=T("温泉街の奥の、周り500mほどの小さな湖。ほとりの氷室小屋には、冬の雪を夏まで貯えます。",
                "A small pond, about 500 m around, at the back of the village. The thatched hut on its shore stores winter snow until summer."),
        lat=36.48353, lng=136.75758,
        body=T("・周りに遊歩道がある、ひと回り500mほどの人造湖（VISIT KANAZAWA）。\n"
               "・江戸時代、加賀藩は冬の雪を「氷室」に貯えて、夏に将軍家へ献上していました。湯涌ではそのならわしを今も続けていて、毎年1月に氷室小屋へ雪を詰め、6月30日の「氷室開き」で取り出します（VISIT KANAZAWA）。\n"
               "・白鷺の湯の広場から南へ歩いて5分ほど。冬は雪で足元が悪いことがあります。\n"
               "・写真は Wikimedia Commons（湖 2016年10月・2014年2月、氷室小屋 2023年7月・2014年2月）。",
               "• A man-made pond about 500 m around, with a walking path (VISIT KANAZAWA).\n"
               "• In the Edo period the Kaga domain packed winter snow into icehouses (himuro) and sent it to the shogun in summer. Yuwaku keeps the custom: snow goes into the hut every January and is taken out at the Himuro-biraki on 30 June (VISIT KANAZAWA).\n"
               "• About 5 minutes’ walk south of the bathhouse square. In winter the path can be snowy.\n"
               "• Photos from Wikimedia Commons (the pond, October 2016 and February 2014; the hut, July 2023 and February 2014)."),
        gmaps=[gm("玉泉湖（湯涌）", "Gyokusen-ko (Yuwaku)", 36.48353, 136.75758, "玉泉湖 湯涌")],
        links=[link("info", "湯涌温泉（VISIT KANAZAWA）", "Yuwaku Onsen (VISIT KANAZAWA)", U["vk"])],
        rows=[row("fee", "無料", "Free")],
        tip=T("湖と氷室のことはVISIT KANAZAWAで確かめました。", "The pond and the snow hut from VISIT KANAZAWA.")),

    shirasagi=dict(
        name=T("総湯 白鷺の湯（そうゆ しらさぎのゆ）と白鷺の足湯", "Shirasagi-no-yu public bath and footbath"), kind=T("共同浴場（490円）・足湯（無料）", "Public bath (¥490), free footbath"),
        caution=T("毎月第3木曜休み。タトゥーの扱いは要確認", "Closed on the third Thursday of each month. Tattoo policy: check first"),
        blurb=T("温泉街の広場に面した総湯（共同浴場）。前には無料の白鷺の足湯があります。",
                "The village’s public bathhouse on the main square, with a free footbath in front."),
        lat=36.48543, lng=136.75755,
        body=T("・7:00〜22:00、毎月第3木曜休み（臨時休業は湯涌温泉観光協会のお知らせで案内）。大人（中学生以上）490円、小学生130円（湯涌温泉観光協会）。\n"
               "・泉質はナトリウム-塩化物・硫酸塩泉（同）。\n"
               "・白鷺の足湯は無料、9:00〜21:00、毎月第3木曜休み（同）。\n"
               "・タトゥーの扱いは公式に書かれていないので要確認です。タオルの貸し出しや販売も公式に書かれていないので、持って行くと安心です。\n"
               "・帰りのバスは、終点「湯涌温泉」から（ここから北へ歩いて5分ほど）。\n"
               "・写真は Wikimedia Commons（建物 2013年11月・2014年2月、足湯 2014年2月）。",
               "• 7:00–22:00, closed on the third Thursday of each month (extra closures are posted by the Yuwaku tourist association). Adults (junior-high age and over) ¥490, primary-school children ¥130 (Yuwaku tourist association).\n"
               "• The water is a sodium chloride–sulfate spring (same source).\n"
               "• The Shirasagi footbath is free, 9:00–21:00, closed on the third Thursday (same source).\n"
               "• The tattoo policy isn’t stated officially: check first. Towel rental or sales aren’t mentioned either, so bring one to be safe.\n"
               "• The bus back leaves from the Yuwaku Onsen stop, about 5 minutes’ walk north.\n"
               "• Photos from Wikimedia Commons (the building, November 2013 and February 2014; the footbath, February 2014)."),
        gmaps=[gm("総湯 白鷺の湯", "Shirasagi-no-yu", 36.48543, 136.75755, "湯涌温泉 総湯 白鷺の湯")],
        links=[link("official", "ゆわくの湯（白鷺の湯・足湯）", "Shirasagi-no-yu (official, Japanese)", U["yw_spa"]), YW, BUS],
        rows=[row("hours", "7:00〜22:00（足湯9:00〜21:00）", "7:00–22:00 (footbath 9:00–21:00)"),
              row("fee", "大人490円、小学生130円（足湯は無料）", "Adults ¥490; children ¥130 (footbath free)"),
              row("closed", "毎月第3木曜", "Third Thursday of each month"),
              row("bus", "湯涌温泉→崎浦・県立図書館口・金沢駅：平日15:57・19:45、土日祝15:30・16:47・18:14", "To the library stop and Kanazawa Station: weekdays 15:57, 19:45; weekends 15:30, 16:47, 18:14")],
        tip=T("時間・料金・休みは湯涌温泉観光協会の公式サイト、帰りのバスは乗換案内（2026年12月3日・5日）で確かめました。",
              "Hours, fees and closing days from the Yuwaku tourist association; buses from a route planner (3 and 5 Dec 2026).")),

    # 図書館の文は kanazawa-city と同じ。錦町B線での行き方の行だけ外す（このマップは湯涌線の帰りに寄るため）
    library=dict(K.S["library"], body=T(*["\n".join(x for x in K.S["library"]["body"][l].split("\n") if not x.startswith(("・行き方", "• Getting there")))
                                         for l in ("ja", "en")]),
                 rows=[r for r in K.S["library"]["rows"] if r["kind"] != "bus"]
                      + [row("bus", "湯涌温泉→崎浦・県立図書館口 510円（平日15:57→16:22、土日祝15:30→15:50〜15:55）",
                             "Yuwaku Onsen → Sakiura / Kenritsu Toshokan-guchi ¥510 (weekdays 15:57→16:22; weekends 15:30→15:50–15:55)")]),

    syuraku=dict(K.S["syuraku"], body=T(
        K.S["syuraku"]["body"]["ja"].split("\n\n")[0] + "\n\n"
        "・営業時間と定休日は、公式サイトなどで確かめられませんでした（要確認）。開いていなかったときは、バスで金沢駅に戻って魚がし食堂（Rinto店、21:00まで）へ。\n"
        "・帰りは、店から歩いて3分の「天徳院前」から金沢駅行き（駅まで25〜35分、270円）。平日は19:57・20:22・21:12・21:17、土日祝は19:57・20:28・20:37・20:57・21:17発など（乗換案内、2026年12月）。",
        K.S["syuraku"]["body"]["en"].split("\n\n")[0] + "\n\n"
        "• Opening hours and closing days could not be confirmed (please check). If it’s closed, take the bus back to Kanazawa Station for Uogashi Shokudo (Rinto branch, open until 21:00).\n"
        "• Buses for Kanazawa Station leave from Tentokuin-mae, 3 minutes’ walk away (25–35 minutes to the station, ¥270): weekdays 19:57, 20:22, 21:12, 21:17; weekends and holidays 19:57, 20:28, 20:37, 20:57, 21:17, among others (route planner, December 2026).")),
)

COURSE = dict(
    file="kanazawa-yuwaku.json", course="late",
    order=["kanazawa", "omicho", "edomura", "onsengai", "yumeji", "gyokusen", "shirasagi", "library", "syuraku"],
    sections=[("kanazawa", "omicho", T("金沢駅 → 近江町市場", "Kanazawa Station → Omicho"), T("市場で朝ごはん、湯涌行きのバスへ", "Breakfast at the market, then the bus to Yuwaku")),
              ("edomura", "shirasagi", T("湯涌温泉", "Yuwaku Onsen"), T("江戸村・夢二館・玉泉湖、白鷺の湯", "Edo houses, Yumeji, the pond and the bathhouse")),
              ("library", "syuraku", T("帰り道の小立野", "Kodatsuno, on the way back"), T("図書館に寄って、地元の店で晩ごはん", "The library, then dinner where the locals go"))],
    spots=dict(
        kanazawa=dict(pre=T("平日は9:45ごろ、土日祝は9:00ごろにホテルを出ます。近江町市場までは歩いて15分。",
                            "Leave the hotel around 9:45 on weekdays, 9:00 at weekends. Omicho Market is 15 minutes’ walk."),
                      time=(DEP, "平日9:45ごろ・土日祝9:00ごろ", "About 9:45 weekdays, 9:00 weekends")),
        omicho=dict(pre=T("湯涌では、公式に時間を確かめられた食事の店が見つかりませんでした。ここでしっかり食べて、パン（PETRA BAKE&COFFEE、8:00〜16:00）などを持って行くと安心です。"
                          "平日は11:33、土日祝は10:33に、市場の前の「武蔵ヶ辻・近江町市場」3番のりばから12湯涌線へ（湯涌温泉まで42〜47分、630円）。",
                          "We couldn’t find a place to eat in Yuwaku with officially confirmed hours, so eat well here and take some bread along (PETRA BAKE&COFFEE, 8:00–16:00). "
                          "Board the line 12 bus at Musashigatsuji / Omicho Market stop 3, right outside the market: 11:33 on weekdays, 10:33 at weekends (42–47 minutes to Yuwaku Onsen, ¥630)."),
                    time=(VIS, "平日10:00〜11:25・土日祝9:15〜10:25", "10:00–11:25 weekdays; 9:15–10:25 weekends")),
        edomura=dict(pre=T("平日は12:20、土日祝は11:15に終点「湯涌温泉」に着きます。北へ歩いて5分。家の中をゆっくり見て回ります。",
                           "The bus reaches Yuwaku Onsen at 12:20 on weekdays, 11:15 at weekends. Walk 5 minutes north and take your time inside the houses."),
                     time=(VIS, "平日12:25〜13:35・土日祝11:20〜12:40", "12:25–13:35 weekdays; 11:20–12:40 weekends")),
        onsengai=dict(pre=T("江戸村から、湯宿の並ぶ通りを南へ。夢二館の横の稲荷神社の鳥居をくぐって。",
                            "From Edomura, walk south along the street of inns, and through the torii of the shrine beside the Yumeji museum."),
                      time=(VIS, "平日13:35〜13:50・土日祝12:40〜13:00", "13:35–13:50 weekdays; 12:40–13:00 weekends")),
        yumeji=dict(pre=T("温泉街の奥の広場に面しています。", "On the square at the end of the village street."),
                    time=(VIS, "平日13:50〜14:30・土日祝13:00〜13:45", "13:50–14:30 weekdays; 13:00–13:45 weekends")),
        gyokusen=dict(pre=T("白鷺の湯の広場から南へ歩いて5分ほど。湖をひと回りして、氷室小屋へ。",
                            "About 5 minutes’ walk south of the square. Walk round the pond to the snow hut."),
                      time=(VIS, "平日14:35〜14:55・土日祝13:50〜14:20", "14:35–14:55 weekdays; 13:50–14:20 weekends")),
        shirasagi=dict(pre=T("お湯に入ったら、平日は15:57、土日祝は15:30の金沢駅行きのバスへ（次は平日19:45、土日祝16:47）。帰りは県立図書館の近くの「崎浦・県立図書館口」で降ります（25分ほど、510円）。",
                             "After your bath, catch the bus for Kanazawa Station: 15:57 on weekdays, 15:30 at weekends (the next ones are 19:45 on weekdays, 16:47 at weekends). Get off near the prefectural library at Sakiura / Kenritsu Toshokan-guchi (about 25 minutes, ¥510)."),
                       time=(VIS, "平日15:00〜15:50・土日祝14:25〜15:20", "15:00–15:50 weekdays; 14:25–15:20 weekends")),
        library=dict(pre=T("「崎浦・県立図書館口」に平日16:22、土日祝15:50〜15:55に着きます。歩いて5分ほど。閉館は平日19:00、土日祝18:00。"
                           "月曜（祝日なら翌平日）と2026年12月21日〜2027年1月25日は図書館が休みです。その日はバスをそのまま金沢駅まで乗り（平日16:59着。土日祝は16:47のバスで17:42着）、晩ごはんは駅の魚がし食堂（Rinto店）へ。",
                           "The bus reaches Sakiura / Kenritsu Toshokan-guchi at 16:22 on weekdays and 15:50–15:55 at weekends; the library is about 5 minutes’ walk. It closes at 19:00 on weekdays and 18:00 at weekends. "
                           "The library is closed on Mondays (the next weekday if Monday is a holiday) and from 21 Dec 2026 to 25 Jan 2027. On those days stay on the bus to Kanazawa Station (arr. 16:59 on weekdays; at weekends take the 16:47, arr. 17:42) and have dinner at Uogashi Shokudo (Rinto branch) in the station."),
                     notices=[N_LIB],
                     time=(VIS, "平日16:30〜18:30・土日祝16:00〜17:45", "16:30–18:30 weekdays; 16:00–17:45 weekends")),
        syuraku=dict(pre=T("図書館から歩いて15分ほど（約1km）。晩ごはんのあとは、店のすぐ近くの「天徳院前」からバスで金沢駅へ。",
                           "About 15 minutes’ walk (1 km) from the library. After dinner, take the bus to Kanazawa Station from Tentokuin-mae, just by the restaurant."),
                     time=(VIS, "平日18:45〜・土日祝18:00〜", "From 18:45 weekdays; from 18:00 weekends")),
    ),
)
NOTICES = dict(kanazawa=[N_NEWYEAR], edomura=[N_NEWYEAR], yumeji=[N_NEWYEAR])


def spot(no, sid):
    b, o = S[sid], COURSE["spots"][sid]
    (label, tja, ten), pre = o["time"], o.get("pre")
    text = {}
    for l in ("ja", "en"):
        parts = [b["name"][l]] + ([pre[l]] if pre else []) + [b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": sid, "name": b["name"], "kind": b["kind"], "blurb": b["blurb"]}
    if b.get("caution"):
        out["caution"] = b["caution"]
    info = {"rows": b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED}
    if b.get("verified") is False:
        info["verified"] = False
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b.get("links", [BUS]), notices=NOTICES.get(sid, []) + o.get("notices", []), info=info, photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


N = {k: i for i, k in enumerate(COURSE["order"], 1)}
data = {
    "id": "kanazawa-yuwaku", "course": "late",
    "_note": "湯涌温泉（金沢駅のまわりのホテルから。kanazawa-yuwaku/ のページ専用。形は eizan-line.json と同じ）。1コース（平日と土日祝の時刻を両方書いてある）。"
             "写真は Wikimedia Commons（一覧は scripts/kanazawa_yuwaku_web_photos.json）と、金沢駅・近江町市場・県立図書館・酒楽はオーナーの写真。帰りは湯涌線を崎浦・県立図書館口で降りて、図書館と酒楽へ（2026-11-30 オーナーの案）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
             "このファイルは scripts/build_kanazawa_yuwaku_data.py で作る（直接直さない）。",
    "sections": [{"first": N[a], "last": N[b], "area": area, "title": title} for a, b, area, title in COURSE["sections"]],
    "focus": {"first": N["edomura"], "last": N["shirasagi"]},
    "photoBase": "../images/kanazawa-yuwaku/", "sources": SOURCES,
    "spots": [spot(i, k) for i, k in enumerate(COURSE["order"], 1)],
}
with open(f"{R}/data/routes/kanazawa-yuwaku.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote kanazawa-yuwaku.json", [(s["no"], s["id"]) for s in data["spots"]])
