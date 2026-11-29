#!/usr/bin/env python3
"""広島 平和記念公園と原爆ドーム（広島駅〜八丁堀のホテルから）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_hiroshima_peace_data.py   （そのあと python3 scripts/sync_hiroshima_peace.py）
- data/routes/hiroshima-peace.json        … late ＝9時ごろに出発。路面電車で原爆ドーム→平和記念公園（原爆の子の像・慰霊碑・追悼平和祈念館）→
                                             袋町の被爆建物→次郎吉でお昼→本通→おりづるタワー→資料館は夕方の予約制の時間（12〜2月16:30、3〜11月17:30）→晩ごはんはお好み焼き
- data/routes/hiroshima-peace-early.json  … early＝資料館の開館7:30に合わせる（予約制の時間）。資料館→公園→原爆ドーム→おりづるタワー→次郎吉→袋町→本通、午後は自由
  （どちらも「選んで回る」で開く。広島駅の電停は自動で入る。晩ごはんは、ひこ（駅前ひろば）が最初から選ばれていて、がんすけは選んだときだけ）
- 平和記念資料館は「日中はたいへん混雑するので、7:30〜8:30と閉館前の予約制の時間帯をお勧め」と公式サイトが案内している。そのため、朝と夕方の2コース
- 起点は広島駅〜八丁堀のあたりのホテル（各地の1日ルートの指示 2026-11-29）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 路面電車の時刻は乗換案内の2026年12月3日（木）・5日（土）のダイヤ
- 写真：オーナーの写真は images/hiroshima-peace/<スポットのid>-<番号>.jpg（広島のページ hiroshima/img と写真アプリから。2023-08・2026-02）。
  おりづるタワーの展望台・袋町の被爆建物は Wikimedia Commons（<スポットのid>-w<番号>.jpg。一覧は scripts/hiroshima_peace_web_photos.json）。
  文章は広島のページ（hiroshima/js/data.js）をもとにしている。体験の話（行った・食べた）は書かず、おすすめとして中立に書く（2026-11-30 オーナーの決まり）
- 次郎吉とがんすけは公式サイトがなく、時間は要確認（info.verified=false）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/hiroshima-peace"
CHECKED = "2026-11-30"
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
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/hiroshima_peace_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    start=own("start", 4),
    dome=own("dome", 8),
    park=own("park", 5),
    museum=own("museum", 4),
    orizuru=W("orizuru")[:2] + own("orizuru", 1) + W("orizuru")[2:],
    fukuro=W("fukuro"),
    jirokichi=own("jirokichi", 2),
    hondori=own("hondori", 6),
    gansuke=own("gansuke", 4),
    hiko=own("hiko", 6),
)

D1, D2 = "2026-12-03", "2026-12-05"     # 乗換案内で確かめた日：木曜・土曜
HPM = "https://hpmmuseum.jp/modules/info/index.php?action=PageView&page_id="
U = dict(
    hpm="https://hpmmuseum.jp/", hpm_info=HPM + "2", hpm_web=HPM + "475", hpm_access=HPM + "116", hpm_guide=HPM + "6",
    hpm_en="https://hpmmuseum.jp/?lang=eng",
    city_hpm="https://www.city.hiroshima.lg.jp/living/kosodate/1021253/1025902/1025903/1023226.html",
    hall="https://www.hiro-tsuitokinenkan.go.jp/", hall_en="https://www.hiro-tsuitokinenkan.go.jp/en/",
    rest="https://www.city.hiroshima.lg.jp/kikaku/houki/reiki_int/reiki_honbun/r500RG00000346.html",
    orizuru="https://www.orizurutower.jp/", orizuru_hours="https://www.orizurutower.jp/opening-hours/",
    orizuru_fee="https://www.orizurutower.jp/user-guide/ticket/", orizuru_close="https://www.orizurutower.jp/news/2394/",
    orizuru_dec="https://www.orizurutower.jp/news/2388/",
    boj="https://www.city.hiroshima.lg.jp/tourism-culture/history/1026883/1026889/1020544.html",
    boj_hist="https://www.city.hiroshima.lg.jp/soshiki/46/11385.html",
    fukusho="https://dive-hiroshima.com/explore/1706/",
    hiko="https://ekimae-hiroba.jp/omise/%e3%81%b2%e3%81%93-hiko/", hiroba="https://ekimae-hiroba.jp/",
    jirokichi_retty="https://retty.me/restaurant/100001185209/",
    hiroden_ic="https://www.hiroden.co.jp/topics/2026/pdf/0604-mobirydays/20260701-use.pdf",
    hiroden="https://www.hiroden.co.jp/",
    heritage="https://www.aqua-net-h.co.jp/heritage/",
    dream="https://www.city.hiroshima.lg.jp/tourism-culture/tourism/1021448/1053617.html",
    aug6="https://www.city.hiroshima.lg.jp/shisei/kouhou/1004010/1045546/1050818/1052232.html",
    castle_map="../hiroshima-castle/", miyajima_map="../miyajima/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("広島駅→原爆ドーム前（路面電車）平日 9時", q("広島駅〔広島電鉄〕", "原爆ドーム前", D1, "09:00"), "9:02（6号線）→9:17、9:04（2号線）→9:19、9:12→9:27。15分、IC 240円。八丁堀は9:09"),
    ("広島駅→原爆ドーム前 土曜 9時", q("広島駅〔広島電鉄〕", "原爆ドーム前", D2, "09:00"), "9:01→9:16、9:09→9:24、9:13→9:28"),
    ("広島駅→原爆ドーム前 平日 7時", q("広島駅〔広島電鉄〕", "原爆ドーム前", D1, "07:00"), "7:08（2号線）→7:23、7:13（6号線）→7:28"),
    ("広島駅→原爆ドーム前 土曜 7時", q("広島駅〔広島電鉄〕", "原爆ドーム前", D2, "07:00"), "7:00→7:15、7:05→7:20、7:10→7:25"),
    ("原爆ドーム前→広島駅 平日 18時", q("原爆ドーム前", "広島駅〔広島電鉄〕", D1, "18:00"), "18:00→18:16、18:04→18:20、18:09→18:25（土曜 18:01・18:05・18:10発）"),
    ("原爆ドーム前→広島駅 最終のころ（平日）", q("原爆ドーム前", "広島駅〔広島電鉄〕", D1, "22:45"), "22:46→23:01 が直通の最後"),
    ("広島電鉄 交通系ICカードの使い方（2026年7月1日から）", U["hiroden_ic"], "MOBIRY DAYS の読み取り機に乗るときと降りるときの2回タッチ。ICOCA・Suica など。車内でチャージできない。残額不足は現金などで全額"),
    ("平和記念資料館 トップ", U["hpm"], "日中は館内がたいへん混雑するので、7:30〜8:30と閉館前の予約制の時間帯の来館を勧める。12〜2月は7:30〜8:30・16:30〜18:00、券売機は8:30〜16:30。展示入替の臨時休館 2027年2月15日〜20日"),
    ("平和記念資料館 開館情報", U["hpm_info"], "3〜7月・9〜11月 7:30〜19:00、8月 7:30〜20:00、12〜2月 7:30〜18:00。予約が必要な時間 7:30〜8:30、12〜2月16:30〜17:30（3〜7月・9〜11月17:30〜18:30）。休み 12/30・31。大人200円、高校生100円、中学生以下無料、65歳以上100円。キャッシュレス可。大きな荷物はロッカー（東館1階）。フラッシュなしなら撮影可（三脚・自撮り棒不可）"),
    ("平和記念資料館 WEBチケット", U["hpm_web"], "90日前の0時から。国内はアソビュー、海外はKlook。予約時間の上限300人、当日は券売機・窓口で売らない。西側入口の事前購入者レーンから"),
    ("平和記念資料館 ガイド", U["hpm_guide"], "音声ガイド 1台500円、東館1階、総解説約70分、15言語"),
    ("平和記念資料館（広島市）", U["city_hpm"], "2026年1月23日更新。開館時間・休館日は資料館のサイトと同じ"),
    ("2026年8月6日の資料館", U["aug6"], "平和記念式典の日は9:45開館（予定）、21時閉館"),
    ("国立広島原爆死没者追悼平和祈念館", U["hall"], "本日の開館時間 8:30-18:00（11月30日に表示）"),
    ("レストハウス（広島市の規則）", U["rest"], "3/1〜11/30 8:30〜18:00、12/1〜2月末 8:30〜17:00"),
    ("おりづるタワー 営業時間", U["orizuru_hours"], "展望台・物産館 10:00〜18:00、展望台の当日券と入場は閉館30分前まで"),
    ("おりづるタワー 2026年12月の営業時間", U["orizuru_dec"], "12月は毎日 展望台10:00〜18:00（最終発券17:30）"),
    ("おりづるタワー 料金", U["orizuru_fee"], "大人2,200円、中・高生1,400円、小学生900円、幼児（4歳以上）600円"),
    ("おりづるタワー 休館", U["orizuru_close"], "2027年1月12日（火）・13日（水）全館休業（メンテナンス）"),
    ("旧日本銀行広島支店（広島市）", U["boj"], "2026年9月12日更新。10:00〜17:00（地下1階展示室10:30〜16:30）、休み12/29〜1/3（地下1階は月曜休み、祝休日なら翌平日）。無料"),
    ("旧日本銀行広島支店の沿革（広島市）", U["boj_hist"], "昭和11年新築、爆心地から380m、2日後の8日に支払い業務を再開"),
    ("袋町小学校平和資料館（Dive! Hiroshima）", U["fukusho"], "爆心地から460m。焼けた壁にチョークで書かれた伝言。9:00〜17:00、休み12/28〜1/4、無料"),
    ("ひこ（駅前ひろば）", U["hiko"], "10:30〜23:00（ナイター時は24:00）、22席。広島産カキ焼き、つけ麺も"),
    ("駅前ひろば", U["hiroba"], "広島市南区松原町10-1 広島フルフォーカスビル6F、朝10時〜夜23時、年中無休"),
    ("次郎吉（Retty）", U["jirokichi_retty"], "11:00〜14:30（L.O.14:00）・17:00〜23:00、月曜休み（公式サイトなし）"),
    ("ひろしま世界遺産航路", U["heritage"], "平和公園発 8:30〜17:10（宮島まで45分）、宮島発の最終17:30。大人片道2,400円。潮位で欠航・ルート変更あり"),
    ("ひろしまドリミネーション2026（広島市）", U["dream"], "2026年度は12月4日（金）〜2027年1月24日（日）、メイン会場は平和大通り"),
]]

TRAM = link("official", "広島電鉄", "Hiroden (Hiroshima Electric Railway)", U["hiroden"], "https://www.hiroden.co.jp/en/")
HPM_L = link("official", "広島平和記念資料館（開館情報）", "Peace Memorial Museum (hours)", U["hpm_info"], U["hpm_en"])
HPM_W = link("official", "WEBチケット（予約の時間・買い方）", "Web tickets (booked times)", U["hpm_web"], U["hpm_en"])

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_HPM_FEB = notice(
    "2月15〜20日は資料館が休館", "Museum closed 15–20 February",
    "展示の入れ替えのため、2027年2月15日（月）〜20日（土）は臨時休館です。この日は、資料館の代わりに追悼平和祈念館（無料）と袋町の被爆建物をゆっくり。",
    "The Peace Memorial Museum is closed from Monday 15 to Saturday 20 February 2027 to change exhibits. On those days spend longer at the Peace Memorial Hall (free) and the A-bombed buildings in Fukuromachi.",
    U["hpm"], start="2027-01-15", to="2027-02-20")
N_NEWYEAR = notice(
    "年末年始の休み", "New Year closures",
    "資料館は12月30・31日、旧日本銀行広島支店は12月29日〜1月3日、袋町小学校平和資料館は12月28日〜1月4日が休みです。",
    "The museum closes 30–31 December, the former Bank of Japan building 29 December – 3 January, and the Fukuromachi school museum 28 December – 4 January.",
    start="2026-12-15", to="2027-01-04")
N_DREAM = notice(
    "12月4日〜1月24日はドリミネーション", "Dreamination, 4 Dec – 24 Jan",
    "資料館の南の平和大通りが、冬のイルミネーション「ひろしまドリミネーション」の会場です（2026年度は12月4日〜2027年1月24日）。点灯の時間は公式サイトで。",
    "Peace Boulevard, just south of the museum, hosts the Hiroshima Dreamination winter lights (4 December 2026 – 24 January 2027). Check the official site for lighting hours.",
    U["dream"], start="2026-11-25", to="2027-01-24")
N_AUG6 = notice(
    "8月6日は平和記念式典", "6 August: Peace Memorial Ceremony",
    "式典の日は、資料館の開館・閉館の時間が変わります（2026年は9:45開館・21:00閉館）。前の週に資料館の公式サイトで確かめてください。",
    "On the day of the ceremony the museum keeps different hours (in 2026: 9:45–21:00). Check the museum’s website the week before.",
    U["hpm"], start="2027-07-15", to="2027-08-06")
N_ORIZURU = notice(
    "1月12・13日はおりづるタワーが休館", "Orizuru Tower closed 12–13 January",
    "メンテナンスのため、2027年1月12日（火）・13日（水）は全館休業です（公式サイト）。",
    "Closed for maintenance on Tuesday 12 and Wednesday 13 January 2027 (official website).",
    U["orizuru_close"], start="2026-12-20", to="2027-01-13")

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    start=dict(
        name=T("広島駅（路面電車で出発）", "Hiroshima Station (by streetcar)"), kind=T("路面電車の電停（駅ビル2階）", "Streetcar stop (station building, 2nd floor)"),
        blurb=T("2025年8月から、路面電車が駅ビルの2階に入るようになりました。原爆ドーム前まで15分、240円。",
                "Since August 2025 the streetcars run right into the station building’s second floor. Genbaku Dome-mae is 15 minutes away, ¥240."),
        lat=34.39766, lng=132.47525,
        body=T("・原爆ドーム前へは、2号線（広電宮島口行き）か6号線（江波行き）。どちらも広島駅が始発で、数分おきに出ます。15分ほど、どこまで乗っても240円。\n"
               "・八丁堀のあたりのホテルからなら、八丁堀の電停から同じ電車で8分ほど。歩いても原爆ドームまで20分ほどです。\n"
               "・交通系ICカード（ICOCA・Suica など）は、乗るときと降りるときの2回、MOBIRY DAYS の読み取り機にタッチします（2026年7月1日から）。電車の中ではチャージできないので、先に駅の券売機で。現金でも払えます。\n"
               "・路面電車は広島電鉄なので、JRのきっぷやジャパンレールパスでは乗れません。",
               "• For Genbaku Dome-mae take line 2 (for Hiroden-miyajima-guchi) or line 6 (for Eba). Both start at Hiroshima Station and leave every few minutes: about 15 minutes, ¥240 for any distance.\n"
               "• From a hotel around Hatchobori, the same trams take about 8 minutes from Hatchobori stop; walking to the Dome takes about 20 minutes.\n"
               "• With an IC card (ICOCA, Suica and others), tap the MOBIRY DAYS reader twice: when you get on and when you get off (since 1 July 2026). You can’t top up on board, so charge it at a station machine first. Cash also works.\n"
               "• The streetcars are run by Hiroden, not JR, so JR tickets and the Japan Rail Pass are not valid."),
        gmaps=[gm("広島駅 電停（駅ビル2階）", "Hiroshima Station streetcar stop (2F)", 34.39766, 132.47525, "広島電鉄 広島駅 電停")],
        links=[TRAM, link("info", "交通系ICカードの使い方（PDF）", "How to use IC cards (PDF, Japanese)", U["hiroden_ic"])],
        rows=[row("fee", "240円（ICカード可）", "¥240 (IC cards OK)"),
              row("train", "広島駅→原爆ドーム前 15分（2号線・6号線、数分おき）", "Hiroshima Sta. → Genbaku Dome-mae 15 min (lines 2 and 6, every few minutes)")],
        tip=T("時刻は乗換案内で2026年12月3日（木）・5日（土）のダイヤ、ICカードの使い方は広島電鉄のお知らせで確かめました。",
              "Times from a route planner for 3 and 5 December 2026; IC card use from Hiroden’s notice.")),

    dome=dict(
        name=T("原爆ドーム", "Atomic Bomb Dome"), kind=T("世界遺産・被爆建物（外から見学・無料）", "World Heritage Site, A-bombed building (outside, free)"),
        blurb=T("1945年8月6日、爆心地のすぐ近くで被爆し、骨組みが残った建物。川の向こう岸から見ると、ドームと元安川、街が重なります。",
                "On 6 August 1945 this building stood almost beneath the bomb, and only its frame survived. From the far bank the dome, the Motoyasu River and the city line up together."),
        lat=34.39551, lng=132.45358,
        body=T("・もとは「広島県産業奨励館」という、ドームのある洋風の建物でした。世界遺産に登録されています。\n"
               "・柵の中には入れませんが、外からはいつでも見られます。ぐるりと一周して、元安川（もとやすがわ）の向こう岸からも。\n"
               "・元安橋のたもとから、宮島へ直接行く高速船「ひろしま世界遺産航路」が出ています（平和公園発 8:30〜17:10、45分、片道2,400円。潮の高さで欠航やルート変更あり）。",
               "• It was once the Hiroshima Prefectural Industrial Promotion Hall, a Western-style building with a dome. It is a World Heritage Site.\n"
               "• You can’t go inside the fence, but you can see it from outside at any time. Walk all the way round, and look from the far bank of the Motoyasu River too.\n"
               "• From the foot of Motoyasu Bridge, the World Heritage Sea Route fast boat runs straight to Miyajima (from the Peace Park 8:30–17:10, 45 minutes, ¥2,400 one way; sailings change or are cancelled at some tide levels)."),
        gmaps=[gm("原爆ドーム", "Atomic Bomb Dome", 34.39551, 132.45358, "原爆ドーム")],
        links=[link("info", "ひろしま世界遺産航路（宮島への高速船）", "World Heritage Sea Route (boat to Miyajima)", U["heritage"])],
        rows=[row("hours", "外からいつでも", "Outside, any time"), row("fee", "無料", "Free")],
        tip=T("船の時刻と運賃はアクアネット広島の公式サイトで確かめました。写真は2023年8月と2026年2月。",
              "Boat times and fares from Aqua Net Hiroshima’s website. Photos from August 2023 and February 2026.")),

    park=dict(
        name=T("平和記念公園（原爆の子の像・慰霊碑・追悼平和祈念館）", "Peace Memorial Park (Children’s Monument, Cenotaph, Memorial Hall)"),
        kind=T("公園と慰霊碑（無料）", "Park and memorials (free)"),
        blurb=T("慰霊碑のアーチの向こうに、平和の灯と原爆ドームが一直線に見えます。原爆の子の像には、世界中から届いた折り鶴。",
                "Through the arch of the Cenotaph, the Flame of Peace and the Dome line up. Paper cranes from all over the world surround the Children’s Peace Monument."),
        lat=34.39200, lng=132.45260,
        body=T("・原爆ドームから相生橋（あいおいばし）の方へ渡ると、原爆の子の像。日本中・世界中から届いた折り鶴がささげられています。\n"
               "・公園のまん中の原爆死没者慰霊碑。資料館の側から見ると、アーチの中に平和の灯と原爆ドームが一直線に並びます。\n"
               "・慰霊碑の東の国立広島原爆死没者追悼平和祈念館（入館無料）は、地下に下りていく静かな建物。被爆体験記や亡くなった人の遺影を見られます。8:30から（閉館は季節で変わるので、公式サイトのトップで）。\n"
               "・元安橋のそばのレストハウスは、もとは呉服店で、被爆した建物。観光案内所になっています（8:30〜18:00、12〜2月は17:00まで）。\n"
               "・公園の中は禁煙です。",
               "• Cross towards Aioi Bridge from the Dome to reach the Children’s Peace Monument, surrounded by paper cranes sent from all over Japan and the world.\n"
               "• The Cenotaph stands at the centre. From the museum side, the Flame of Peace and the Dome line up inside its arch.\n"
               "• East of the Cenotaph, the Hiroshima National Peace Memorial Hall for the Atomic Bomb Victims (free) is a quiet building that leads you underground, with survivors’ accounts and portraits of the dead. Opens 8:30 (closing time varies by season; see the top of its website).\n"
               "• The Rest House by Motoyasu Bridge, once a kimono shop, survived the bombing and is now a tourist information centre (8:30–18:00; until 17:00 from December to February).\n"
               "• No smoking anywhere in the park."),
        gmaps=[gm("原爆の子の像", "Children’s Peace Monument", 34.39414, 132.45276, "原爆の子の像"),
               gm("原爆死没者慰霊碑", "Cenotaph", 34.39205, 132.45257, "原爆死没者慰霊碑"),
               gm("国立広島原爆死没者追悼平和祈念館", "Peace Memorial Hall", 34.39311, 132.45344, "国立広島原爆死没者追悼平和祈念館")],
        links=[link("official", "国立広島原爆死没者追悼平和祈念館", "Peace Memorial Hall for the Atomic Bomb Victims", U["hall"], U["hall_en"])],
        rows=[row("fee", "公園・祈念館とも無料", "Park and Memorial Hall free"),
              row("hours", "祈念館 8:30〜（閉館は季節で変わる）、レストハウス 8:30〜18:00（12〜2月17:00）", "Memorial Hall from 8:30 (closing varies); Rest House 8:30–18:00 (17:00 Dec–Feb)")],
        tip=T("祈念館の時間は公式サイト、レストハウスの時間は広島市の規則で確かめました。写真は2023年8月と2026年2月。",
              "Memorial Hall hours from its website; Rest House hours from Hiroshima City’s regulations. Photos from August 2023 and February 2026.")),

    museum=dict(
        name=T("広島平和記念資料館", "Hiroshima Peace Memorial Museum"), kind=T("資料館（大人200円・予約の時間あり）", "Museum (¥200; booked time slots)"),
        caution=T("朝7:30〜8:30と閉館前の1時間は、WEBチケットだけで入館（当日券なし）", "7:30–8:30 and the last hour before final entry: web tickets only, none sold on the day"),
        blurb=T("遺品や写真、証言で、あの日に何が起きたのかを伝える資料館。日中はたいへん混むので、朝と夕方の予約制の時間に来るよう、資料館自身が勧めています。",
                "Belongings, photographs and testimony tell what happened that day. It is very crowded in the daytime, and the museum itself recommends coming in its booked morning and evening slots."),
        lat=34.39155, lng=132.45310,
        body=T("・本館と東館。被爆した人たちの遺品や写真で、あの日のことを伝えます。つらい展示もあります。1時間半〜2時間は見ておくと安心です（短く見る人向けに「約30分で見学できる本館見学のご案内」もあります）。\n"
               "・開館は7:30。閉館は12〜2月が18:00、3〜7月と9〜11月が19:00、8月が20:00。入館は閉館30分前まで。休みは12月30・31日と、展示の入れ替え（2027年2月15〜20日）。\n"
               "・予約制の時間：7:30〜8:30と、12〜2月は16:30〜17:30（3〜7月・9〜11月は17:30〜18:30、8月は18:30〜19:30）に入るには、WEBチケットが必要です。当日券は売っていません。各時間300人まで、90日前の0時から予約（日本語はアソビュー、海外向けはKlook）。\n"
               "・ほかの時間も、WEBで買っておけば券売機の列に並ばずに入れます。ただ、館内が混んでいると入館まで待つことがあります。\n"
               "・大人200円、高校生100円、中学生以下無料、65歳以上100円（年齢の分かるものを見せる）。キャッシュレスも可。\n"
               "・音声ガイド（15言語、約70分）は1台500円、東館1階で。\n"
               "・大きな荷物は持ち込めないので、東館1階のコインロッカーへ。写真はフラッシュなしなら撮れます（三脚・自撮り棒は不可）。",
               "• Two buildings, the Main Building and the East Building. Belongings and photographs of the people caught in the bombing tell what happened; some exhibits are hard to look at. Allow 1.5–2 hours (there is also a leaflet for a 30-minute visit to the Main Building).\n"
               "• Opens 7:30. Closes 18:00 in December–February, 19:00 in March–July and September–November, 20:00 in August; last entry 30 minutes before. Closed 30–31 December and while exhibits are changed (15–20 February 2027).\n"
               "• Booked slots: to enter 7:30–8:30, or 16:30–17:30 in December–February (17:30–18:30 in March–July and September–November, 18:30–19:30 in August), you need a web ticket; none are sold on the day. Each slot takes up to 300 people, bookable from midnight 90 days ahead (Asoview in Japanese, Klook for overseas visitors).\n"
               "• At other times a web ticket still lets you skip the ticket-machine queue, though you may wait to enter if the halls are full.\n"
               "• Adults ¥200, high school ¥100, junior high and under free, 65 and over ¥100 (show ID). Cashless payment accepted.\n"
               "• Audio guides (15 languages, about 70 minutes) cost ¥500, East Building 1F.\n"
               "• Large bags are not allowed in; use the coin lockers on East Building 1F. Photos without flash are fine (no tripods or selfie sticks)."),
        gmaps=[gm("広島平和記念資料館（東館の入口）", "Peace Memorial Museum (East Building)", 34.39155, 132.45310, "広島平和記念資料館")],
        links=[HPM_L, HPM_W, link("info", "音声ガイド", "Audio guide (Japanese)", U["hpm_guide"])],
        rows=[row("hours", "7:30〜18:00（12〜2月）、7:30〜19:00（3〜7月・9〜11月）、7:30〜20:00（8月）。入館は30分前まで",
                  "7:30–18:00 (Dec–Feb), 7:30–19:00 (Mar–Jul, Sep–Nov), 7:30–20:00 (Aug); last entry 30 min before"),
              row("fee", "大人200円、高校生100円、中学生以下無料", "Adults ¥200, high school ¥100, junior high and under free"),
              row("closed", "12月30・31日、2027年2月15〜20日", "30–31 Dec; 15–20 Feb 2027")],
        tip=T("時間・料金・予約の決まりは資料館の公式サイト（開館情報・WEBチケットのページ）で確かめました。写真は2023年8月と2026年2月（展示の折り鶴は資料館の中）。",
              "Hours, fees and booking rules from the museum’s website. Photos from August 2023 and February 2026 (the paper cranes are inside the museum).")),

    orizuru=dict(
        name=T("おりづるタワー", "Hiroshima Orizuru Tower"), kind=T("展望台（大人2,200円）", "Observation deck (¥2,200)"),
        blurb=T("原爆ドームのすぐ東。屋上の展望台「ひろしまの丘」から、ドームと平和記念公園、元安川を上から見下ろせます。",
                "Just east of the Dome. From the rooftop deck you look straight down on the Dome, the Peace Park and the Motoyasu River."),
        lat=34.39567, lng=132.45469,
        body=T("・屋上展望台は10:00〜18:00（当日券と入場は17:30まで）。大人2,200円、中高生1,400円、小学生900円、幼児（4歳以上）600円。\n"
               "・屋上へは、木に囲まれたスロープ「散歩坂」を歩いて上がれます。\n"
               "・1階には広島のおみやげの店とカフェがあります。\n"
               "・2027年1月12・13日は全館休業。",
               "• The rooftop deck is open 10:00–18:00 (same-day tickets and entry until 17:30). Adults ¥2,200, junior high and high school ¥1,400, elementary ¥900, children 4+ ¥600.\n"
               "• You can walk up to the roof on the wood-lined spiral slope.\n"
               "• The ground floor has a Hiroshima souvenir shop and a café.\n"
               "• Closed 12–13 January 2027."),
        gmaps=[gm("おりづるタワー", "Hiroshima Orizuru Tower", 34.39567, 132.45469, "おりづるタワー")],
        links=[link("official", "おりづるタワー（営業時間）", "Orizuru Tower (hours)", U["orizuru_hours"]),
               link("official", "料金", "Ticket prices", U["orizuru_fee"])],
        rows=[row("hours", "10:00〜18:00（入場17:30まで）", "10:00–18:00 (entry until 17:30)"),
              row("fee", "大人2,200円、中高生1,400円、小学生900円", "Adults ¥2,200, secondary ¥1,400, elementary ¥900")],
        tip=T("時間・料金・休館はおりづるタワーの公式サイトで確かめました。展望台の写真は Wikimedia Commons、建物の写真は2023年8月。",
              "Hours, fees and closures from the tower’s website. Deck photos from Wikimedia Commons; the building photo from August 2023.")),

    fukuro=dict(
        name=T("袋町の被爆建物（旧日本銀行広島支店・袋町小学校平和資料館）", "A-bombed buildings in Fukuromachi (old Bank of Japan, school museum)"),
        kind=T("被爆建物（どちらも無料）", "A-bombed buildings (both free)"),
        blurb=T("爆心地から380mで被爆しながら残った銀行と、焼けた壁に安否を尋ねる伝言が残る小学校。どちらも無料で、2つで30分ほど。",
                "A bank that survived 380 m from the hypocentre, and a school whose burnt walls still carry messages asking after the missing. Both free; about 30 minutes for the two."),
        lat=34.39144, lng=132.45673,
        body=T("・旧日本銀行広島支店（1936年）：爆心地から380m。頑丈なつくりで外観はほぼ当時のまま。被爆の2日後には、ここで銀行の支払い業務が始まりました。10:00〜17:00、無料（地下1階の展示室は10:30〜16:30、月曜休み）。12月29日〜1月3日は休み。\n"
               "・袋町小学校平和資料館：爆心地から460m。ただ一つ残った鉄筋の西校舎の壁に、家族の安否を尋ねるチョークの伝言が残っています。9:00〜17:00、無料、12月28日〜1月4日は休み。\n"
               "・2つは歩いて2分。本通の南の端からも近い場所です。",
               "• Former Bank of Japan Hiroshima Branch (1936): 380 m from the hypocentre, its solid frame kept the outside nearly as it was. Two days after the bombing, the bank was paying out here again. 10:00–17:00, free (basement gallery 10:30–16:30, closed Mondays). Closed 29 December – 3 January.\n"
               "• Fukuromachi Elementary School Peace Museum: 460 m from the hypocentre. On the walls of the one concrete building that survived, chalk messages asking after family members remain. 9:00–17:00, free; closed 28 December – 4 January.\n"
               "• The two are 2 minutes apart, close to the south end of Hondori."),
        gmaps=[gm("旧日本銀行広島支店", "Former Bank of Japan Hiroshima Branch", 34.39144, 132.45673, "旧日本銀行広島支店"),
               gm("袋町小学校平和資料館", "Fukuromachi Elementary School Peace Museum", 34.39099, 132.45789, "袋町小学校平和資料館")],
        links=[link("official", "旧日本銀行広島支店（広島市）", "Former Bank of Japan building (Hiroshima City)", U["boj"]),
               link("info", "袋町小学校平和資料館（Dive! Hiroshima）", "Fukuromachi school museum (Dive! Hiroshima)", U["fukusho"], "https://dive-hiroshima.com/en/")],
        rows=[row("hours", "旧日銀 10:00〜17:00、袋町小学校 9:00〜17:00", "Bank 10:00–17:00; school 9:00–17:00"),
              row("fee", "どちらも無料", "Both free"),
              row("closed", "旧日銀 12/29〜1/3、袋町小学校 12/28〜1/4", "Bank 29 Dec–3 Jan; school 28 Dec–4 Jan")],
        tip=T("旧日銀は広島市のページ（2026年9月12日更新）、袋町小学校は広島県の観光公式サイト Dive! Hiroshima で確かめました。写真は Wikimedia Commons。",
              "Bank details from Hiroshima City (updated 12 Sep 2026); the school from the prefecture’s official tourism site, Dive! Hiroshima. Photos from Wikimedia Commons.")),

    jirokichi=dict(
        name=T("お昼：次郎吉（中町・お好み焼き）", "Lunch: Jirokichi (okonomiyaki, Nakamachi)"), kind=T("お好み焼き・鉄板焼き", "Okonomiyaki and teppanyaki"),
        caution=T("時間は要確認（Rettyでは月曜休み）", "Hours unconfirmed (Retty lists Mondays closed)"),
        blurb=T("中町の鉄板焼きの店。おすすめは店名の「次郎吉」。肉玉そばに、イカ天とネギがのった一枚です。",
                "A teppanyaki place in Nakamachi. Try the house special, the “Jirokichi”: a pork, egg and noodle okonomiyaki topped with squid-tempura bits and green onion."),
        lat=34.38960, lng=132.45992,
        body=T("・目の前の鉄板で、キャベツと豚肉、そば、卵を重ねて焼く広島のお好み焼き。カープのポスターが貼られた、いかにも広島らしい店です。\n"
               "・公式サイトがありません。グルメサイトのRettyでは、11:00〜14:30（ラストオーダー14:00）・17:00〜23:00、月曜休み。行く前にGoogleマップで確かめてください。\n"
               "・月曜や休みの日は、広島駅の「駅前ひろば」（10時から）か、本通のまわりのお好み焼き屋さんで。",
               "• Hiroshima-style okonomiyaki grilled in layers in front of you: cabbage, pork, noodles and egg. Carp baseball posters on the walls make it feel very Hiroshima.\n"
               "• There is no official website. The restaurant site Retty lists 11:00–14:30 (last order 14:00) and 17:00–23:00, closed Mondays. Check Google Maps before you go.\n"
               "• On Mondays or closing days, eat at Ekimae Hiroba by Hiroshima Station (from 10:00) or another okonomiyaki shop around Hondori."),
        gmaps=[gm("お好み焼き 次郎吉（中町）", "Jirokichi (Nakamachi)", 34.38960, 132.45992, "お好み焼き鉄板焼き 次郎吉 中町")],
        links=[link("info", "Retty（時間・休みの目安）", "Retty listing (Japanese)", U["jirokichi_retty"])],
        rows=[row("hours", "11:00〜14:30・17:00〜23:00（Retty、要確認）", "11:00–14:30, 17:00–23:00 (Retty; please check)"),
              row("closed", "月曜（Retty、要確認）", "Mondays (Retty; please check)")],
        verified=False,
        tip=T("時間と休みは公式の案内がなく、Rettyの掲載情報です。写真は2023年8月。", "No official hours; times from Retty. Photos from August 2023.")),

    hondori=dict(
        name=T("本通商店街", "Hondori shopping arcade"), kind=T("屋根つきの商店街", "Covered shopping arcade"),
        blurb=T("紙屋町と八丁堀のあいだにのびるアーケード。おみやげ、カフェ、古い建物。雨の日でも歩きやすい道です。",
                "The covered arcade between Kamiyacho and Hatchobori: souvenirs, cafés and the odd old building, easy walking even in the rain."),
        lat=34.39284, lng=132.45866,
        body=T("・西の端は原爆ドームから歩いて5分ほど、東の端は八丁堀。端から端まで歩いて10分ほどです。\n"
               "・もみじ饅頭などの広島のおみやげ、カープのグッズ、カフェ、ドラッグストアが並びます。\n"
               "・路面電車の「本通」電停のすぐそば。疲れたら、電車で広島駅へ戻れます。",
               "• The west end is about 5 minutes’ walk from the Dome and the east end is at Hatchobori; end to end takes about 10 minutes.\n"
               "• Shops sell Hiroshima souvenirs such as momiji-manju cakes, Carp baseball goods, and there are cafés and drugstores.\n"
               "• The Hondori streetcar stop is right by it, so you can ride back to the station when your feet are tired."),
        gmaps=[gm("本通商店街", "Hondori shopping arcade", 34.39284, 132.45866, "広島本通商店街")],
        links=[TRAM],
        rows=[row("hours", "店ごとに違う", "Varies by shop")],
        tip=T("写真は2023年8月と2026年2月。", "Photos from August 2023 and February 2026.")),

    gansuke=dict(
        name=T("晩ごはん：がんすけ（袋町・お好み焼き）", "Dinner: Gansuke (okonomiyaki, Fukuromachi)"), kind=T("お好み焼き（夜）", "Okonomiyaki (evenings)"),
        caution=T("時間・休みは要確認", "Hours and closing days unconfirmed"),
        blurb=T("本通の近く、袋町の路地の小さなお好み焼き屋さん。鉄板の前のカウンターで、焼きたてを食べられます。",
                "A small okonomiyaki shop in a Fukuromachi lane near Hondori. Sit at the counter and eat straight off the griddle."),
        lat=34.39123, lng=132.45957,
        body=T("・資料館から歩いて15分ほど、本通の南。夜遅くまで開いているお店です。\n"
               "・公式サイトがなく、時間と休みはグルメサイトによって違います。Googleマップで確かめてから行ってください。\n"
               "・閉まっていたら、路面電車で広島駅へ戻って「駅前ひろば」（23時まで）へ。\n"
               "・広島駅へ戻る路面電車は夜も走っています。原爆ドーム前から広島駅への直通は、平日22:46発が最後です。",
               "• About 15 minutes’ walk from the museum, just south of Hondori. It stays open late.\n"
               "• There is no official website and restaurant sites disagree on its hours and closing days, so check Google Maps first.\n"
               "• If it is closed, ride the streetcar back to Hiroshima Station and eat at Ekimae Hiroba (until 23:00).\n"
               "• Streetcars run into the night; the last direct one from Genbaku Dome-mae to Hiroshima Station leaves at 22:46 on weekdays."),
        gmaps=[gm("お好み焼き がんすけ（袋町）", "Gansuke (Fukuromachi)", 34.39123, 132.45957, "お好み焼き がんすけ 袋町")],
        links=[TRAM],
        rows=[row("hours", "要確認（夜遅くまで）", "Please check (open late)")],
        verified=False,
        tip=T("公式の案内がなく、時間は確かめられませんでした。写真は2023年8月の夜。", "No official information; hours unconfirmed. Photos from an August 2023 evening.")),

    hiko=dict(
        name=T("晩ごはん：ひこ（広島駅前 お好み物語 駅前ひろば）", "Dinner: Hiko (Ekimae Hiroba, by Hiroshima Station)"), kind=T("お好み焼き（10:30〜23:00）", "Okonomiyaki (10:30–23:00)"),
        blurb=T("広島駅の南口すぐ、お好み焼きの店が集まる「駅前ひろば」の中の一軒。宿に戻る前に、焼きたてを。",
                "One of the stalls in Ekimae Hiroba, a floor of okonomiyaki shops right by the station’s south exit. Eat hot off the griddle before heading back to your hotel."),
        lat=34.39675, lng=132.47317,
        body=T("・広島駅の南口から歩いて5分ほど、広島フルフォーカスビルの6階。目の前の鉄板で、生地にキャベツと豚肉、そば、卵を重ねて焼いてくれます。\n"
               "・ひこは10:30〜23:00（ナイターの日は24:00まで）、22席。広島産の牡蠣を焼いたメニューや、広島のつけ麺もあります。\n"
               "・駅前ひろばは年中無休、朝10時〜夜23時。ほかにもお好み焼きの店が並んでいるので、混んでいたら隣の店でも。",
               "• About 5 minutes’ walk from the station’s south exit, on the 6th floor of the Full Focus Building. They layer batter, cabbage, pork, noodles and egg on the griddle in front of you.\n"
               "• Hiko is open 10:30–23:00 (until 24:00 on Carp night-game days) with 22 seats. There are grilled Hiroshima oysters and Hiroshima tsukemen noodles too.\n"
               "• Ekimae Hiroba is open every day, 10:00–23:00, with several other okonomiyaki stalls if this one is full."),
        gmaps=[gm("ひろしまお好み物語 駅前ひろば", "Ekimae Hiroba", 34.39675, 132.47317, "ひろしまお好み物語 駅前ひろば")],
        links=[link("official", "ひこ（駅前ひろば）", "Hiko at Ekimae Hiroba (Japanese)", U["hiko"])],
        rows=[row("hours", "10:30〜23:00", "10:30–23:00"), row("closed", "なし（駅前ひろばは年中無休）", "None (open every day)")],
        tip=T("時間は駅前ひろばの公式サイトで確かめました。写真は2023年8月と2026年2月。",
              "Hours from Ekimae Hiroba’s website. Photos from August 2023 and February 2026.")),
)
S["museum"]["notices"] = [N_HPM_FEB, N_NEWYEAR, N_AUG6, N_DREAM]
S["fukuro"]["notices"] = [N_NEWYEAR]
S["orizuru"]["notices"] = [N_ORIZURU]

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
LATE = dict(
    file="hiroshima-peace.json", course="late",
    order=["start", "dome", "park", "fukuro", "jirokichi", "hondori", "orizuru", "museum", "hiko", "gansuke"],
    default=["dome", "park", "fukuro", "jirokichi", "hondori", "orizuru", "museum", "hiko"],
    spots=dict(
        start=dict(
            pre=T("9時ごろ、広島駅2階の電停から2号線か6号線で原爆ドーム前へ（平日9:02・9:04、土日祝9:01・9:09など）。資料館は、空いている夕方の予約制の時間に入ります。WEBチケットは先に取っておいて。",
                  "Around 9, take line 2 or 6 from the station’s 2F stop to Genbaku Dome-mae (weekdays 9:02, 9:04; weekends 9:01, 9:09 and so on). You’ll visit the museum in its quieter booked evening slot, so get your web ticket in advance."),
            time=(DEP, "9:00ごろ（原爆ドーム前まで15分）", "Around 9:00 (15 min to Genbaku Dome-mae)")),
        dome=dict(
            pre=T("原爆ドーム前で降りてすぐ。まわりを一周してから、元安川の岸へ。", "Right by the stop. Walk all the way round, then down to the riverbank."),
            time=(VIS, "9:20〜9:45", "9:20–9:45")),
        park=dict(
            pre=T("原爆の子の像から慰霊碑、追悼平和祈念館へ。祈念館は30分ほど。", "From the Children’s Monument to the Cenotaph and the Memorial Hall; allow about 30 minutes in the hall."),
            time=(VIS, "9:50〜10:50", "9:50–10:50")),
        fukuro=dict(
            pre=T("公園の南の平和大通りを渡って、歩いて15分ほど。旧日銀は10:00から。", "Cross Peace Boulevard south of the park: about 15 minutes’ walk. The bank opens at 10:00."),
            time=(VIS, "11:05〜11:40", "11:05–11:40")),
        jirokichi=dict(
            pre=T("袋町小学校から歩いて5分。月曜は休み（Retty）なので、本通のまわりの店へ。", "Five minutes’ walk from the school. Closed Mondays (per Retty), so eat around Hondori then."),
            time=(VIS, "11:50〜12:50", "11:50–12:50")),
        hondori=dict(
            pre=T("お昼のあとは本通を西へ。おみやげとコーヒーで、ひと休み。", "After lunch, walk Hondori westwards; souvenirs and a coffee break."),
            time=(VIS, "13:00〜14:15", "13:00–14:15")),
        orizuru=dict(
            pre=T("本通の西の端から歩いて7分。屋上から、午前に歩いた公園を見下ろします。", "Seven minutes from the west end of Hondori. From the roof you look down on the park you walked in the morning."),
            time=(VIS, "14:30〜15:45", "14:30–15:45")),
        museum=dict(
            pre=T("12〜2月は16:30から、3〜7月・9〜11月は17:30からの予約制の時間（WEBチケット）。それまではレストハウスや元安川沿いでひと休み。閉館は12〜2月18:00、3〜11月19:00。",
                  "The booked slot starts at 16:30 in December–February and at 17:30 in March–July and September–November (web ticket). Until then, rest at the Rest House or along the river. Closes 18:00 in December–February, 19:00 in March–November."),
            time=(VIS, "16:30〜18:00（3〜11月は17:30〜19:00）", "16:30–18:00 (Mar–Nov 17:30–19:00)")),
        hiko=dict(
            pre=T("原爆ドーム前から路面電車で広島駅へ（18:04発→18:20着など、数分おき）。駅前ひろばは23時まで。", "Streetcar from Genbaku Dome-mae to Hiroshima Station (e.g. 18:04 → 18:20; every few minutes). Ekimae Hiroba is open until 23:00."),
            time=(VIS, "18:30〜19:30（3〜11月は19:30〜）", "18:30–19:30 (Mar–Nov from 19:30)")),
        gansuke=dict(
            pre=T("駅に戻らず街なかで食べるなら。資料館から歩いて15分。時間は要確認。", "If you’d rather eat in town than go back to the station: 15 minutes’ walk from the museum. Hours unconfirmed."),
            time=(VIS, "18:20〜19:30（選んだとき）", "18:20–19:30 (if chosen)")),
    ),
)

EARLY = dict(
    file="hiroshima-peace-early.json", course="early",
    order=["start", "museum", "park", "dome", "orizuru", "jirokichi", "fukuro", "hondori", "hiko", "gansuke"],
    default=["museum", "park", "dome", "orizuru", "jirokichi", "fukuro", "hondori", "hiko"],
    spots=dict(
        start=dict(
            pre=T("資料館の開館7:30に合わせて。平日は広島駅7:08発（原爆ドーム前7:23着）、土日祝は7:05発（7:20着）。7:30〜8:30の入館はWEBチケットだけなので、前もって予約を。朝ごはんは宿か駅で軽く。",
                  "Aim for the museum’s 7:30 opening. Weekdays: the 7:08 from Hiroshima Station (Genbaku Dome-mae 7:23); weekends: the 7:05 (7:20). Entry 7:30–8:30 is by web ticket only, so book ahead. Have a light breakfast at your hotel or the station."),
            time=(DEP, "7:05〜7:10ごろ（原爆ドーム前まで15分）", "Around 7:05–7:10 (15 min to Genbaku Dome-mae)")),
        museum=dict(
            pre=T("電停から公園を抜けて歩いて10分。開館すぐの、まだ静かな館内を。", "Ten minutes’ walk through the park from the stop. See the halls while they are still quiet."),
            time=(VIS, "7:30〜9:30", "7:30–9:30")),
        park=dict(
            pre=T("資料館を出たら、慰霊碑のアーチの中に平和の灯と原爆ドーム。祈念館は8:30から。", "Out of the museum, the Flame of Peace and the Dome line up in the Cenotaph’s arch. The Memorial Hall opens at 8:30."),
            time=(VIS, "9:35〜10:20", "9:35–10:20")),
        dome=dict(
            pre=T("原爆の子の像から相生橋を渡って。", "Cross Aioi Bridge from the Children’s Monument."),
            time=(VIS, "10:20〜10:40", "10:20–10:40")),
        orizuru=dict(
            pre=T("ドームの向かい。10:00から開いています。1階のカフェでひと休みしてから屋上へ。", "Across from the Dome, open from 10:00. Rest in the ground-floor café, then go up."),
            time=(VIS, "10:45〜11:45", "10:45–11:45")),
        jirokichi=dict(
            pre=T("おりづるタワーから歩いて15分ほど（本通を抜けて）。11:00から（Retty）。月曜は休み。", "About 15 minutes’ walk via Hondori. Opens 11:00 (per Retty); closed Mondays."),
            time=(VIS, "12:00〜13:00", "12:00–13:00")),
        fukuro=dict(
            pre=T("次郎吉から歩いて5分。", "Five minutes’ walk from Jirokichi."),
            time=(VIS, "13:05〜13:40", "13:05–13:40")),
        hondori=dict(
            pre=T("袋町から本通へ。おみやげを見て、午後はゆっくり。もっと歩くなら、広島城と縮景園のマップへ。宮島の夕暮れを見るなら、元安橋から15:05の高速船（宮島15:50着）も。",
                  "From Fukuromachi into Hondori for souvenirs and a slow afternoon. For more, use the Hiroshima Castle & Shukkeien map, or catch the 15:05 fast boat from Motoyasu Bridge to Miyajima (arrives 15:50) for sunset there."),
            time=(VIS, "13:45〜15:00", "13:45–15:00")),
        hiko=dict(
            pre=T("晩ごはんは駅前ひろばで（23時まで）。", "Dinner at Ekimae Hiroba (until 23:00)."),
            time=(VIS, "18:00〜", "From 18:00")),
        gansuke=dict(
            pre=T("街なかで食べるなら（時間は要確認）。", "If you’d rather eat in town (hours unconfirmed)."),
            time=(VIS, "18:00〜（選んだとき）", "From 18:00 (if chosen)")),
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
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [TRAM])),
               notices=o.get("notices", []) + b.get("notices", []),
               info={"rows": o.get("rows", []) + b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED},
               photos=PHOTOS[sid])
    if b.get("verified") is False:
        out["info"]["verified"] = False
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


for C in (LATE, EARLY):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    picks = [N[k] for k in C["order"] if k != "start"]
    auto = {str(N["start"]): {"always": True}}
    default = ns(*C["default"])
    if C is LATE:
        sections = [
            {"first": 1, "last": N["park"], "area": T("平和記念公園", "Peace Memorial Park"), "title": T("朝の原爆ドームと平和記念公園", "The Dome and the park in the morning")},
            {"first": N["fukuro"], "last": N["hondori"], "area": T("袋町・本通", "Fukuromachi and Hondori"), "title": T("被爆建物と、お好み焼きのお昼", "A-bombed buildings and an okonomiyaki lunch")},
            {"first": N["orizuru"], "last": N["museum"], "area": T("平和記念公園", "Peace Memorial Park"), "title": T("上から見る公園と、夕方の資料館", "The park from above, then the museum in the evening")},
            {"first": N["hiko"], "last": N["gansuke"], "area": T("晩ごはん", "Dinner"), "title": T("お好み焼きの晩ごはん", "Okonomiyaki for dinner")},
        ]
        note = "「9時ごろに出発」。広島駅→原爆ドーム前9:17→原爆ドーム→公園と祈念館→袋町の被爆建物→次郎吉11:50→本通→おりづるタワー14:30→資料館16:30（3〜11月17:30）の予約制の時間→広島駅のひこ。"
    else:
        sections = [
            {"first": 1, "last": N["dome"], "area": T("平和記念公園", "Peace Memorial Park"), "title": T("開館の7:30に資料館、それから公園とドーム", "The museum at 7:30, then the park and the Dome")},
            {"first": N["orizuru"], "last": N["hondori"], "area": T("おりづるタワー・袋町・本通", "Orizuru Tower, Fukuromachi, Hondori"), "title": T("上から見る公園、お好み焼き、被爆建物", "The park from above, okonomiyaki, A-bombed buildings")},
            {"first": N["hiko"], "last": N["gansuke"], "area": T("晩ごはん", "Dinner"), "title": T("お好み焼きの晩ごはん", "Okonomiyaki for dinner")},
        ]
        note = "「朝7:30の資料館から」。広島駅7:05〜7:10→資料館7:30（WEBチケット）→公園と祈念館→原爆ドーム→おりづるタワー10:45→次郎吉12:00→袋町→本通、午後は自由（広島城と縮景園のマップ・宮島への高速船）→晩ごはんは広島駅のひこ。"
    hints = [
        h("gansuke", {"any": ns("gansuke"), "none": ns("hiko")},
          "がんすけは時間を確かめられていません。閉まっていたら、路面電車で広島駅の駅前ひろばへ（23時まで）。",
          "Gansuke’s hours are unconfirmed. If it is closed, take the streetcar to Ekimae Hiroba at the station (until 23:00)."),
        h("museum", {"any": ns("museum")},
          "予約制の時間のWEBチケットは、当日は売っていません。90日前から予約でき、早く売り切れることもあります。",
          "Tickets for the booked slots are not sold on the day. They go on sale 90 days ahead and can sell out."),
    ]
    data = {
        "id": "hiroshima-peace", "course": C["course"],
        "_note": "広島 平和記念公園と原爆ドーム（hiroshima-peace/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真はオーナーの写真（2023-08・2026-02）と、おりづるタワーの展望台・袋町の被爆建物は Wikimedia Commons（一覧は scripts/hiroshima_peace_web_photos.json）。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_hiroshima_peace_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": 2, "last": N["museum"] if C is LATE else N["hondori"]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。広島駅の電停は自動で入る。晩ごはんはひこが最初から、がんすけは選んだときだけ。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": "../images/hiroshima-peace/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
