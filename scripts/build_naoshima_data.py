#!/usr/bin/env python3
"""直島の1日（高松駅のまわりのホテルから船で）のデータを書き出す。コースごとに1ファイル。

使い方: python3 scripts/build_naoshima_data.py   （そのあと python3 scripts/sync_naoshima.py）
- data/routes/naoshima.json        … late ＝「9:20の高速船で」。宮浦港→町営バスで本村（家プロジェクト・ANDO MUSEUM）→直島新美術館でお昼→
                                      地中美術館15:00の回→ベネッセハウス ミュージアム→宮浦港の直島銭湯→19:45の高速船で高松へ
- data/routes/naoshima-early.json  … early＝「8:12のフェリーで」。地中美術館10:00の回→李禹煥美術館・ヴァレーギャラリー→ベネッセハウス
                                      ミュージアム（お昼）→本村→17:00のフェリーで高松へ
  （内部の名前は late／early。どちらも「選んで回る」で開く）
- 起点は高松駅のまわりのホテル（高松港まで歩いて5分）。四国のマップの決まり（2026-11-29）
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 船は四国汽船（高松〜宮浦）の公式の時刻表（毎日同じ）。島の町営バスは直島町観光協会の時刻表（令和7年4月1日改正）、
  美術館エリアの場内シャトルバスはベネッセアートサイト直島の時刻表。美術館の時間・料金・休館はベネッセアートサイト直島の公式サイト（2026-11-29）
- 写真：オーナーは直島に行っていない（写真アプリに直島の写真はない）。高松港の1枚目だけオーナーの写真（2023-08-06、シンボルタワー29階から。
  四国のページの symboltower-1.jpg と同じ）。ほかは Wikimedia Commons（<スポットのid>-w<番号>.jpg、一覧は scripts/naoshima_web_photos.json）。
  ベネッセアートサイト直島は、作品の撮影を「非営利かつ私的利用」に限っているので、作品が主役の写真（草間彌生のかぼちゃなど）は使わず、
  港・海・建物の外観・庭の写真だけにした。赤かぼちゃの写真を載せるかはオーナーの確認待ち（CLAUDE.md）
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = f"{R}/images/naoshima"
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


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/naoshima_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
PHOTOS = dict(
    takamatsuko=["takamatsuko-1.jpg"] + W("takamatsuko"),
    miyanoura=W("miyanoura"),
    chichu=W("chichu"),
    bhm=W("bhm"),
    honmura=W("honmura"),
    newmuseum=W("newmuseum"),
    kaeri=W("kaeri"),
)

B = "https://benesse-artsite.jp"
U = dict(
    kisen="https://shikokukisen.com/takamatsu-miyanoura/", kisen_en="https://shikokukisen.com/en/takamatsu-miyanoura/",
    kisen_info="https://shikokukisen.com/",
    tferry="https://t-ferry.com/schedule/", tferry_fare="https://t-ferry.com/price/", tferry_pier="https://t-ferry.com/access/",
    townbus="https://naoshima.net/wp-content/uploads/2025/03/53574bafe4fd10bb87b9b6f9131569fb.pdf",
    access="https://naoshima.net/ja/access/access_from/", access_en="https://naoshima.net/en/access/access_from/",
    shuttle=f"{B}/stay/FreeBus_timetable_jp.pdf",
    chichu=f"{B}/art/chichu.html", bhm=f"{B}/art/benessehouse-museum.html", lee=f"{B}/art/lee-ufan.html",
    ie=f"{B}/art/arthouse.html", ando=f"{B}/art/ando-museum.html", nnmoa=f"{B}/art/nnmoa.html", sento=f"{B}/art/naoshimasento.html",
    cal=f"{B}/calendar/monthly.html", cafe=f"{B}/stay/benessehouse/restaurant.html", photo=f"{B}/photography.html",
    news_maint=f"{B}/news/20260630-3558.html", news_chichu=f"{B}/news/20260525-3518.html",
    news_nnmoa=f"{B}/news/20261007-3619.html", news_lee=f"{B}/news/20261009-3632.html",
    en=f"{B}/en/", takamatsu="../takamatsu/",
)

# 出典。what＝何を確かめたか、saw＝そのページで見た内容、checked＝確かめた日
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("四国汽船 高松港－宮浦港（直島）", U["kisen"],
     "フェリー 高松発8:12→9:02、10:14→11:04、12:40→13:30、15:35→16:25、18:05→18:55／宮浦発7:00→8:00、9:07→10:07、11:30→12:30、14:20→15:20、17:00→18:00（約50〜60分）。"
     "高速旅客船 高松発7:20→7:50、9:20→9:50、20:30→21:00／宮浦発6:45→7:15、8:40→9:10、19:45→20:15（約30分）。大人 フェリー680円・高速船1,590円。"
     "高速船は窓口のみ・現金のみ。フェリーの切符は出航40分前、高速船は30分前から販売（売り場は別、徒歩3分）。宮浦の切符売り場5:30〜20:25。"
     "往復切符の復路は7日間有効、帰りに高速船に乗るには差額券（大人910円）。乗船予約は受けず先着順。高松港フェリー乗り場のロッカー 特大2・大4・中11・小10、宮浦 大26・中12・小18"),
    ("豊島フェリー 時刻表", U["tferry"], "冬季12/1〜3/19：月・金・土・日・祝 高松9:07→直島本村9:37→豊島家浦9:57、家浦15:10→本村15:30→高松16:00。3/20〜11/30：月・土・日・祝 9:07・10:45発が本村経由、水〜金は10:45発が本村経由。定員70名、予約不可"),
    ("豊島フェリー 運賃表", U["tferry_fare"], "直島本村港－高松港 大人1,450円。現金のみ。当日限り有効"),
    ("豊島フェリー 乗り場案内", U["tferry_pier"], "高松港は県営第2浮桟橋④乗り場。本村は直島港ターミナル北の桟橋、切符は船内販売"),
    ("直島町営バス時刻表（令和7年4月1日改正）", U["townbus"],
     "宮浦港発→農協前（家プロジェクト）→つつじ荘：9:06→9:12→9:20、10:00→10:06→10:14、13:57→14:05→14:13。"
     "つつじ荘発→農協前→宮浦港：11:45→11:51→11:58、15:05→15:11→15:18、15:50→15:56→16:03、16:13→16:19→16:26、17:57→18:05→18:10。"
     "運賃1回100円（小学生50円）、降りるときに運賃箱へ、車内に両替機なし。定員28名。土日祝の午後のつつじ荘〜農協前〜宮浦港の便は非常に混雑"),
    ("ベネッセアートサイト直島 場内無料シャトルバス時刻表", U["shuttle"],
     "つつじ荘発9:25→地中美術館9:32、14:25→14:32。地中美術館発11:35→つつじ荘11:42、14:40→ベネッセハウス ミュージアム下14:44→つつじ荘14:47、16:00→16:04→16:07、17:10→17:14→17:17。定員24名。地中美術館・李禹煥美術館の休館日（月曜）は運休"),
    ("直島町観光協会 島内のアクセス", U["access"], "町営バスは宮浦港〜本村〜つつじ荘。つつじ荘から先の美術館エリアは場内シャトルバスか徒歩。レンタサイクルは宮浦港の向かいと本村に。タクシーは2台だけで予約がおすすめ"),
    ("地中美術館（公式）", U["chichu"], "10:00〜17:00（最終入館16:00）、月曜休館（祝日なら開館し翌日休館）。平日オンライン2,500円・窓口2,800円、土日祝オンライン2,700円・窓口3,000円、15歳以下無料。日時指定の予約制で、オンライン完売時は当日の窓口販売もなし。地中カフェ10:30〜16:45（LO16:30）、館内のためカフェだけの利用は不可。2004年設立、安藤忠雄設計"),
    ("地中美術館 長期メンテナンス休館", U["news_chichu"], "2027年1月12日（火）〜3月19日（金）休館"),
    ("定期メンテナンス休館（2027年1〜3月）", U["news_maint"], "直島新美術館・李禹煥美術館・ANDO MUSEUM・家プロジェクト（きんざ・はいしゃ除く）・ベネッセハウス ミュージアム・ヴァレーギャラリー・杉本博司ギャラリーは2027年1月12日〜18日休館（南瓜を含む屋外作品も見られない）。はいしゃ1/12〜2/22、きんざ1/12〜1/20、直島銭湯1/12〜1/25"),
    ("直島新美術館の臨時休館", U["news_nnmoa"], "2026年11月24日（火）〜12月12日（土）午前中まで休館（一部展示替え）。12/12は直島新美術館＆CAFE休業"),
    ("李禹煥美術館の開館時間変更", U["news_lee"], "2026年12月19日（土）は10:00〜13:00（最終入館12:30）"),
    ("開館カレンダー（2026年11月1日現在）", U["cal"], "家プロジェクト「きんざ」2026年10月13日〜2027年1月1日休館"),
    ("ベネッセハウス ミュージアム（公式）", U["bhm"], "8:00〜21:00（最終入館20:00）、年中無休、オンライン1,300円・窓口1,500円、15歳以下無料。ヴァレーギャラリー9:30〜16:00（最終入館15:30）は同じ入館料に含む。1992年開館、美術館とホテルが一体"),
    ("ベネッセハウス レストラン／カフェ", U["cafe"], "ミュージアムカフェ（ミュージアム2F）10:00〜17:00（LO16:30）、年中無休、予約なし、パニーニ・パスタ・ピザなど"),
    ("李禹煥美術館（公式）", U["lee"], "10:00〜17:00（最終入館16:30）、月曜休館（祝日なら翌日）、オンライン1,200円・窓口1,400円、15歳以下無料"),
    ("家プロジェクト（公式）", U["ie"], "角屋・石橋・はいしゃ10:00〜12:00／13:00〜16:30、護王神社・碁会所10:00〜13:00／14:00〜16:30、南寺10:00〜16:30（最終受付16:05・日時指定予約制）。月曜休館。共通チケット（南寺・きんざ除く5軒）オンライン1,200円・窓口1,400円、ワンサイト600円・700円、南寺600円・700円。1998年の角屋から始まった"),
    ("ANDO MUSEUM（公式）", U["ando"], "10:00〜13:00／14:00〜16:30（最終入館16:00）、月曜休館、オンライン600円・窓口700円。館内にトイレなし（南寺そばの公衆トイレ）"),
    ("直島新美術館（公式）", U["nnmoa"], "2025年春開館、安藤忠雄設計（直島で10番目）。10:00〜16:30（最終入館16:00）、月曜休館、オンライン1,500円・窓口1,700円、15歳以下無料。直島新美術館＆CAFE 10:00〜16:30（LO16:00）、カフェは交通系IC・クレジットカードなども可"),
    ("直島銭湯「I♥湯」（公式）", U["sento"], "大竹伸朗が手がける実際に入浴できる美術施設。13:00〜21:00（最終受付20:30）、月曜休館、660円（15歳以下310円）。土日祝13:00〜15:50は浴室見学会。現金・クレジットカード・電子決済。入浴を遠慮してほしい人の一覧にタトゥーの記載はない"),
    ("アート施設および作品の撮影について", U["photo"], "撮影は非営利かつ私的利用の場合のみ。館内での動画撮影は不可。施設ごとに撮影できる範囲が決まっている"),
]]

KISEN = link("timetable", "四国汽船 高松－宮浦（時刻・運賃・運航状況）", "Shikoku Kisen Takamatsu–Miyanoura (times, fares)", U["kisen"], U["kisen_en"])
CAL = link("official", "開館カレンダー（ベネッセアートサイト直島）", "Opening calendar (Benesse Art Site Naoshima)", U["cal"], "https://benesse-artsite.jp/en/calendar/monthly.html")
SHUTTLE = link("timetable", "場内無料シャトルバス時刻表（PDF）", "Free shuttle bus timetable (PDF, Japanese)", U["shuttle"])
TOWNBUS = link("timetable", "町営バス時刻表（PDF）", "Town bus timetable (PDF, Japanese)", U["townbus"])

# ---------------------------------------------------------------------------
# 何か所かに出すお知らせ
# ---------------------------------------------------------------------------
N_MON = notice(
    "月曜はほとんどの施設が休み", "Most places close on Mondays",
    "地中美術館・李禹煥美術館・家プロジェクト・ANDO MUSEUM・直島新美術館・直島銭湯は月曜休み（祝日なら開いて翌日休み）。美術館エリアの場内シャトルバスも走りません。月曜に開いているのはベネッセハウス ミュージアムなどだけです。",
    "Chichu, the Lee Ufan Museum, the Art House Project, ANDO MUSEUM, the Naoshima New Museum of Art and the bathhouse close on Mondays (if Monday is a holiday they open and close the next day). The free shuttle bus in the museum area doesn’t run either. Benesse House Museum is one of the few places open.",
    U["cal"])
N_JAN = notice(
    "1月12〜18日はほぼ全館休み", "12–18 January: almost everything closed",
    "定期メンテナンスで、2027年1月12日〜18日は直島新美術館・李禹煥美術館・ANDO MUSEUM・家プロジェクト・ベネッセハウス ミュージアム・ヴァレーギャラリーが休館（屋外作品も見られません）。地中美術館は1月12日〜3月19日、直島銭湯は1月12日〜25日が休みです。",
    "For maintenance, the Naoshima New Museum of Art, Lee Ufan Museum, ANDO MUSEUM, Art House Project, Benesse House Museum and Valley Gallery close 12–18 January 2027 (outdoor works can’t be seen either). Chichu closes 12 January–19 March, and the bathhouse 12–25 January.",
    U["news_maint"], start="2026-11-29", to="2027-01-18")
N_CHICHU = notice(
    "2027年1月12日〜3月19日は休館", "Closed 12 January–19 March 2027",
    "地中美術館はメンテナンスのため、2027年1月12日（火）から3月19日（金）まで休館します。この時期は「9:20の高速船で」のコースで、地中美術館を外して回ってください。",
    "Chichu Art Museum closes for maintenance from Tuesday 12 January to Friday 19 March 2027. In that period, use the 9:20 fast-boat course and leave Chichu out.",
    U["news_chichu"], start="2026-11-29", to="2027-03-19")
N_NNMOA = notice(
    "12月12日の午前まで休館", "Closed until the morning of 12 December",
    "直島新美術館は展示替えのため、2026年11月24日〜12月12日（土）の午前中まで休館。12月12日は直島新美術館＆CAFEも休みです。",
    "The Naoshima New Museum of Art is closed for a partial rehang from 24 November until the morning of Saturday 12 December 2026; the café is also closed on 12 December.",
    U["news_nnmoa"], start="2026-11-29", to="2026-12-12")
N_LEE = notice(
    "12月19日は13時まで", "19 December: open until 13:00",
    "李禹煥美術館は2026年12月19日（土）だけ、10:00〜13:00（最終入館12:30）です。",
    "On Saturday 19 December 2026 only, the Lee Ufan Museum is open 10:00–13:00 (last entry 12:30).",
    U["news_lee"], start="2026-12-10", to="2026-12-19")
N_BUSY = notice(
    "土日祝の午後のバスは満員になりやすい", "Weekend afternoon buses fill up",
    "町営バスは定員28名、場内シャトルバスは24名で、乗り切れないと次の便まで待ちます。直島町観光協会によると、土日祝の午後のつつじ荘→本村→宮浦港の便は非常に混みます。帰りの船の前は1本早いバスに。",
    "The town bus holds 28 and the museum shuttle 24; if it’s full you wait for the next one. The Naoshima Tourism Association says weekend and holiday afternoon buses from Tsutsujiso via Honmura to Miyanoura are very crowded, so take the bus before the one you need for your boat.",
    U["townbus"])

# ---------------------------------------------------------------------------
# スポットの共通部分
# ---------------------------------------------------------------------------
S = dict(
    takamatsuko=dict(
        name=T("高松港（出発）", "Takamatsu Port (start)"), kind=T("港（四国汽船のフェリー・高速船）", "Port (Shikoku Kisen ferries and fast boats)"),
        blurb=T("高松駅から歩いて5分。フェリーなら約50分、高速船なら約30分で直島の宮浦港へ。船の予約はできず、先着順です。",
                "Five minutes’ walk from Takamatsu Station. The ferry takes about 50 minutes and the fast boat about 30 to Miyanoura on Naoshima. No reservations: first come, first served."),
        lat=34.35290, lng=134.04860,
        body=T("・時刻は毎日同じです。フェリー（大人680円）は高松発8:12・10:14・12:40・15:35・18:05、宮浦発7:00・9:07・11:30・14:20・17:00（帰りは約60分）。高速旅客船（大人1,590円）は高松発7:20・9:20・20:30、宮浦発6:45・8:40・19:45。\n"
               "・フェリーと高速船は切符売り場が別で、歩いて3分離れています。フェリーは出航40分前、高速船は30分前から売り始め、高速船は窓口だけ・現金のみです。\n"
               "・フェリーの往復切符は、帰りの分が7日間使えます。帰りに高速船に乗るなら、宮浦の切符売り場で差額券（大人910円）を足します。\n"
               "・曜日と季節によっては、豊島フェリーの高速船が高松9:07発で本村の直島港へ直接行きます（9:37着、1,450円、現金のみ、切符は船内で。冬の12月1日〜3月19日は豊島美術館が開いている日だけ）。走る日は豊島フェリーの時刻表で確かめてください。乗り場は高松港の県営第2浮桟橋④。\n"
               "・天気で欠航することがあります。運航状況は四国汽船のサイトに出ます。フェリー乗り場にロッカーがあります（特大2・大4・中11・小10）。\n"
               "・美術館の予約が、この日の段取りのいちばん大事なところです。地中美術館は日時指定のオンライン予約制で、売り切れると当日の窓口販売もありません。行く日が決まったら先に予約して、それに合わせて船を選んでください。\n"
               "・1枚目は高松シンボルタワーの29階から見た高松港（2023年8月）。2枚目はほかの方の写真です。",
               "• The timetable is the same every day. Ferries (¥680) leave Takamatsu at 8:12, 10:14, 12:40, 15:35 and 18:05, and Miyanoura at 7:00, 9:07, 11:30, 14:20 and 17:00 (about 60 min back). Fast boats (¥1,590) leave Takamatsu at 7:20, 9:20 and 20:30, and Miyanoura at 6:45, 8:40 and 19:45.\n"
               "• Ferry and fast-boat tickets are sold at separate offices, three minutes’ walk apart: ferry tickets from 40 minutes before departure, fast-boat tickets from 30 minutes before, at the counter only and cash only.\n"
               "• The return half of a ferry round-trip ticket is valid for 7 days. To come back on the fast boat instead, buy a supplement (¥910) at the Miyanoura ticket office.\n"
               "• On some days, Teshima Ferry’s fast boat leaves Takamatsu at 9:07 straight for Honmura on Naoshima (9:37, ¥1,450, cash only, tickets on board; from 1 Dec to 19 Mar only on days the Teshima Art Museum is open). Check its timetable for which days. It leaves from pier No. 4 of the Prefectural No. 2 Floating Pier.\n"
               "• Boats are cancelled in bad weather; Shikoku Kisen posts the status on its website. There are coin lockers at the ferry terminal.\n"
               "• Your museum booking is what the whole day hangs on. Chichu Art Museum takes timed online bookings only, and when they sell out there are no tickets at the door. Book as soon as you know your date, then choose your boat.\n"
               "• The first photo is Takamatsu Port from the 29th floor of Symbol Tower (August 2023); the second is by another photographer."),
        gmaps=[gm("高松港 フェリーのりば（四国汽船）", "Takamatsu Port ferry terminal (Shikoku Kisen)", 34.35290, 134.04860, "四国汽船 高松港 フェリー乗り場")],
        links=[KISEN, link("timetable", "豊島フェリー 時刻表", "Teshima Ferry timetable (Japanese)", U["tferry"]), CAL],
        notices=[N_MON, N_JAN],
        rows=[row("boat", "フェリー 高松発8:12・10:14・12:40・15:35・18:05（約50分）", "Ferry from Takamatsu 8:12, 10:14, 12:40, 15:35, 18:05 (about 50 min)"),
              row("boat", "高速船 高松発7:20・9:20・20:30（約30分）", "Fast boat from Takamatsu 7:20, 9:20, 20:30 (about 30 min)"),
              row("fee", "フェリー680円、高速船1,590円（高速船は現金のみ）", "Ferry ¥680, fast boat ¥1,590 (fast boat: cash only)")],
        tip=T("船の時刻・運賃は四国汽船と豊島フェリーの公式サイトで確かめました（2026年11月29日）。", "Boat times and fares from the Shikoku Kisen and Teshima Ferry websites (29 November 2026).")),

    miyanoura=dict(
        name=T("宮浦港（みやのうらこう）", "Miyanoura Port"), kind=T("直島の玄関の港・町営バス", "Naoshima’s main port and town bus"),
        blurb=T("船が着く直島の玄関口。ガラスと白い屋根のターミナル「海の駅なおしま」の前から、町営バスが本村と美術館エリアへ向かいます。",
                "Where the boats come in. Town buses leave from in front of the Umi-no-Eki Naoshima terminal, with its glass walls and thin white roof, for Honmura and the museum area."),
        lat=34.45635, lng=133.97414,
        body=T("・町営バスは1回100円（小学生50円）。降りるときに運賃箱へ入れます。車内に両替機はないので、100円玉を用意しておきます。船の時間に合わせて走っていて、宮浦港→本村（農協前）は6分、つつじ荘（美術館エリアの入口）までは14分。\n"
               "・つつじ荘から先の美術館エリアは、無料の場内シャトルバス（定員24名）か歩き。シャトルバスは地中美術館・李禹煥美術館が休みの月曜は走りません。\n"
               "・港の近くの海辺に、草間彌生の「赤かぼちゃ」があります（屋外の作品）。帰りの船を待つあいだに。\n"
               "・坂の多い島です。自転車なら、港の向かいにレンタサイクルの店が並んでいます。タクシーは島に2台だけなので、使うなら予約を。\n"
               "・ターミナルの切符売り場は5:30〜20:25。ロッカー（大26・中12・小18）があります。\n"
               "・写真はほかの方の写真をお借りしています（撮影者とライセンスは各写真に）。",
               "• The town bus costs ¥100 (children ¥50), paid into the fare box as you get off. There is no change machine on board, so have ¥100 coins ready. Buses meet the boats: Miyanoura to Honmura (Nokyo-mae) takes 6 minutes, and to Tsutsujiso, the gateway to the museum area, 14.\n"
               "• Beyond Tsutsujiso, the museum area is covered by a free shuttle bus (24 seats) or on foot. The shuttle doesn’t run on Mondays, when Chichu and the Lee Ufan Museum are closed.\n"
               "• By the water near the port is Yayoi Kusama’s “Red Pumpkin”, an outdoor work. Visit it while you wait for your boat home.\n"
               "• The island is hilly. Bicycle rental shops line the street opposite the port. There are only two taxis on the island, so book ahead if you need one.\n"
               "• The terminal ticket office is open 5:30–20:25, and there are coin lockers.\n"
               "• Photos by other photographers (credited on each photo)."),
        gmaps=[gm("宮浦港（海の駅なおしま）", "Miyanoura Port (Umi-no-Eki Naoshima)", 34.45635, 133.97414, "海の駅なおしま")],
        links=[TOWNBUS, SHUTTLE, link("info", "島内のアクセス（直島町観光協会）", "Getting around the island (Naoshima Tourism Association)", U["access"], U["access_en"])],
        notices=[N_BUSY],
        rows=[row("bus", "町営バス1回100円（小銭で。両替機なし）", "Town bus ¥100 per ride (coins; no change machine)")],
        tip=T("バスは直島町観光協会の町営バス時刻表（令和7年4月1日改正）と、ベネッセアートサイト直島の場内シャトルバス時刻表で確かめました。", "Bus times from the town bus timetable (revised 1 April 2025) and Benesse Art Site’s shuttle timetable.")),

    chichu=dict(
        name=T("地中美術館（ちちゅうびじゅつかん）", "Chichu Art Museum"), kind=T("美術館（日時指定の予約制）", "Art museum (timed booking only)"),
        caution=T("要予約・月曜休み", "Booking required; closed Mon"),
        blurb=T("建物のほとんどが地下に埋められた美術館。モネの「睡蓮」が、自然の光だけの白い部屋に掛かっています。",
                "A museum built almost entirely underground. Monet’s Water Lilies hang in a white room lit only by daylight."),
        lat=34.44780, lng=133.98476,
        body=T("・2004年に開いた、安藤忠雄の設計の美術館。クロード・モネの「睡蓮」5点、ジェームズ・タレル、ウォルター・デ・マリアの作品が恒久展示されていて、どの部屋も天井からの自然光で見ます。晴れの日と曇りの日、朝と夕方で見え方が変わります。\n"
               "・日時指定のオンライン予約制です。オンラインのチケットが売り切れると、当日の窓口販売もありません。\n"
               "・10:00〜17:00（最終入館16:00）。月曜休み（祝日なら開いて翌日休み）。オンラインで平日2,500円・土日祝2,700円（窓口は2,800円・3,000円）、15歳以下無料。\n"
               "・館内の地中カフェ（10:30〜16:45、ラストオーダー16:30）からは瀬戸内海が見えます。入館した人だけ使えます。\n"
               "・金曜・土曜は、日没に合わせてタレルの「オープン・スカイ」を見るナイトプログラムがあります（完全予約制、3,700円）。\n"
               "・美術館の中の撮影は、施設ごとに決まりがあります。入口の案内に従ってください。\n"
               "・写真はほかの方の写真をお借りしています（入口の壁と、モネの庭をもとにした「地中の庭」。撮影者とライセンスは各写真に）。",
               "• Opened in 2004 and designed by Tadao Ando. Five of Claude Monet’s Water Lilies, plus works by James Turrell and Walter De Maria, are permanently installed, and every room is lit by daylight from above, so they look different on a sunny or cloudy day, in the morning or late afternoon.\n"
               "• Timed online booking only. When online tickets sell out, nothing is sold at the door.\n"
               "• 10:00–17:00 (last entry 16:00). Closed Mondays (open on a holiday Monday and closed the next day). Online ¥2,500 on weekdays, ¥2,700 at weekends and holidays (¥2,800 / ¥3,000 at the counter); free for 15 and under.\n"
               "• Chichu Café inside (10:30–16:45, last order 16:30) looks out over the Inland Sea; it’s for museum visitors only.\n"
               "• On Fridays and Saturdays there is a night programme to watch Turrell’s Open Sky at sunset (booking only, ¥3,700).\n"
               "• Each facility has its own photography rules; follow the signs at the entrance.\n"
               "• Photos by other photographers (the entrance wall, and the Chichu Garden modelled on Monet’s garden; credited on each photo)."),
        gmaps=[gm("地中美術館 チケットセンター", "Chichu Art Museum ticket centre", 34.44780, 133.98476, "地中美術館")],
        links=[link("official", "地中美術館（オンラインチケット）", "Chichu Art Museum (online tickets)", U["chichu"], "https://benesse-artsite.jp/en/art/chichu.html"), SHUTTLE, CAL,
               link("info", "撮影について", "Photography rules", U["photo"], "https://benesse-artsite.jp/en/photography.html")],
        notices=[N_CHICHU],
        rows=[row("hours", "10:00〜17:00（最終入館16:00）", "10:00–17:00 (last entry 16:00)"),
              row("fee", "オンライン 平日2,500円・土日祝2,700円", "Online ¥2,500 weekdays, ¥2,700 weekends"),
              row("closed", "月曜（祝日なら翌日）。2027年1月12日〜3月19日", "Mondays (Tue after a holiday). 12 Jan–19 Mar 2027")],
        tip=T("時間・料金・休館はベネッセアートサイト直島の公式サイトで確かめました（2026年11月29日）。", "Hours, fees and closures from Benesse Art Site Naoshima’s website (29 November 2026).")),

    bhm=dict(
        name=T("ベネッセハウス ミュージアムと、李禹煥美術館・ヴァレーギャラリー", "Benesse House Museum, Lee Ufan Museum and Valley Gallery"), kind=T("海辺の美術館・カフェ", "Seaside museums and café"),
        blurb=T("海を見下ろす丘の上の、美術館とホテルがひとつになった建物。浜辺や庭にも作品が置かれ、草間彌生の黄色い「南瓜」もこのあたりの海辺にあります。",
                "A museum and hotel in one building on a hill above the sea. Works are set along the beach and in the gardens too, including Yayoi Kusama’s yellow “Pumpkin” on the shore nearby."),
        lat=34.44524, lng=133.99073,
        body=T("・ベネッセハウス ミュージアムは1992年に開館（安藤忠雄の設計）。8:00〜21:00（最終入館20:00）、年中無休。オンライン1,300円・窓口1,500円、15歳以下無料。同じ券で、谷間に建つ小さなヴァレーギャラリー（9:30〜16:00、最終入館15:30）にも入れます。\n"
               "・お昼は、ミュージアム2階のミュージアムカフェ（10:00〜17:00、ラストオーダー16:30、年中無休、予約なし）。パニーニやパスタ、ピザがあり、窓の外は瀬戸内海です。\n"
               "・李禹煥（リ・ウファン）美術館は、地中美術館から坂を下りた谷にあります。10:00〜17:00（最終入館16:30）、月曜休み、オンライン1,200円・窓口1,400円。\n"
               "・場内の無料シャトルバスは、つつじ荘・ベネッセハウス ミュージアム下・李禹煥美術館とヴァレーギャラリー前・地中美術館を結んでいます（月曜は運休）。\n"
               "・写真はほかの方の写真をお借りしています（撮影者とライセンスは各写真に）。",
               "• Benesse House Museum opened in 1992 (designed by Tadao Ando). 8:00–21:00 (last entry 20:00), open every day. Online ¥1,300, counter ¥1,500, free for 15 and under. The same ticket covers Valley Gallery, a small building in the valley (9:30–16:00, last entry 15:30).\n"
               "• For lunch, the Museum Café on the museum’s 2nd floor (10:00–17:00, last order 16:30, open daily, no bookings) has panini, pasta and pizza, with the Inland Sea outside the windows.\n"
               "• The Lee Ufan Museum sits in the valley below Chichu. 10:00–17:00 (last entry 16:30), closed Mondays, online ¥1,200, counter ¥1,400.\n"
               "• The free shuttle bus links Tsutsujiso, Benesse House Museum, the Lee Ufan Museum / Valley Gallery stop and Chichu (not on Mondays).\n"
               "• Photos by other photographers (credited on each photo)."),
        gmaps=[gm("ベネッセハウス ミュージアム", "Benesse House Museum", 34.44524, 133.99073, "ベネッセハウス ミュージアム"),
               gm("李禹煥美術館", "Lee Ufan Museum", 34.44909, 133.98870, "李禹煥美術館")],
        links=[link("official", "ベネッセハウス ミュージアム", "Benesse House Museum", U["bhm"], "https://benesse-artsite.jp/en/art/benessehouse-museum.html"),
               link("official", "李禹煥美術館", "Lee Ufan Museum", U["lee"], "https://benesse-artsite.jp/en/art/lee-ufan.html"),
               link("official", "ミュージアムカフェ", "Museum Café", U["cafe"]), SHUTTLE],
        notices=[N_LEE],
        rows=[row("hours", "ミュージアム8:00〜21:00、李禹煥美術館10:00〜17:00", "Museum 8:00–21:00; Lee Ufan Museum 10:00–17:00"),
              row("fee", "ミュージアム オンライン1,300円、李禹煥美術館 オンライン1,200円", "Museum ¥1,300 online; Lee Ufan Museum ¥1,200 online"),
              row("closed", "ミュージアムは年中無休、李禹煥美術館は月曜", "Museum: open daily. Lee Ufan Museum: Mondays")],
        tip=T("時間・料金はベネッセアートサイト直島の公式サイトで確かめました。歩く時間は地図の距離からの目安です。", "Hours and fees from Benesse Art Site Naoshima’s website; walking times are estimates from map distances.")),

    honmura=dict(
        name=T("本村（ほんむら）の家プロジェクトとANDO MUSEUM", "Art House Project and ANDO MUSEUM in Honmura"), kind=T("古い家並みの中の作品", "Art in the old village"),
        blurb=T("古い家並みが残る本村の集落で、古い家などを作品にした「家プロジェクト」。地図を手に、路地を歩いて回ります。",
                "In Honmura, an old village of narrow lanes, the Art House Project turns old houses and other buildings into artworks. Walk the lanes with a map."),
        lat=34.46021, lng=133.99747,
        body=T("・家プロジェクトは1998年の「角屋」から始まり、いまは本村のあちこちに作品の家があります。角屋・石橋・はいしゃは10:00〜12:00と13:00〜16:30、護王神社・碁会所は10:00〜13:00と14:00〜16:30。お昼に1時間閉まる家があるので、順番を考えて。\n"
               "・南寺（安藤忠雄の建物）は日時指定の予約制で10:00〜16:30（最終受付16:05）。きんざは2027年1月1日までメンテナンスで休館、はいしゃは2027年1月12日〜2月22日休館。\n"
               "・チケットは、南寺・きんざを除く5軒の共通チケットがオンライン1,200円（窓口1,400円）、1軒だけならオンライン600円。南寺は別にオンライン600円。月曜休み（祝日なら翌日）。\n"
               "・ANDO MUSEUMは、古い民家の中にコンクリートの空間を入れ子にした小さな美術館。10:00〜13:00と14:00〜16:30（最終入館16:00）、オンライン600円・窓口700円。館内にトイレはなく、南寺のそばの公衆トイレを使います。\n"
               "・最寄りのバス停は「農協前（家プロジェクト）」。豊島フェリーで来た日は、本村の直島港に着きます。\n"
               "・写真はほかの方の写真をお借りしています（本村の港と、港のターミナル。撮影者とライセンスは各写真に）。",
               "• The Art House Project began with Kadoya in 1998, and now there are art houses all over Honmura. Kadoya, Ishibashi and Haisha open 10:00–12:00 and 13:00–16:30; Go’o Shrine and Gokaisho 10:00–13:00 and 14:00–16:30. Some close for an hour at lunchtime, so plan your order.\n"
               "• Minamidera (a Tadao Ando building) takes timed bookings, 10:00–16:30 (last entry 16:05). Kinza is closed for maintenance until 1 January 2027, and Haisha from 12 January to 22 February 2027.\n"
               "• A combined ticket for five houses (not Minamidera or Kinza) costs ¥1,200 online (¥1,400 at the counter); a single house is ¥600 online. Minamidera is a separate ¥600 online. Closed Mondays (the next day after a holiday).\n"
               "• ANDO MUSEUM is a small museum with a concrete space set inside an old house. 10:00–13:00 and 14:00–16:30 (last entry 16:00), ¥600 online, ¥700 at the counter. No toilets inside; use the public toilet near Minamidera.\n"
               "• The nearest bus stop is Nokyo-mae (Art House Project). If you came on the Teshima Ferry boat, you land at Naoshima Port in Honmura.\n"
               "• Photos by other photographers (Honmura harbour and its terminal; credited on each photo)."),
        gmaps=[gm("家プロジェクト「角屋」", "Art House Project “Kadoya”", 34.46021, 133.99747, "家プロジェクト 角屋 直島"),
               gm("町営バス 農協前", "Town bus stop Nokyo-mae", 34.46085, 133.99746, "農協前 バス停 直島")],
        links=[link("official", "家プロジェクト（オンラインチケット）", "Art House Project (online tickets)", U["ie"], "https://benesse-artsite.jp/en/art/arthouse.html"),
               link("official", "ANDO MUSEUM", "ANDO MUSEUM", U["ando"], "https://benesse-artsite.jp/en/art/ando-museum.html"), TOWNBUS],
        rows=[row("hours", "家により10:00〜12:00／13:00〜16:30など", "10:00–12:00 / 13:00–16:30 etc., depending on the house"),
              row("fee", "共通チケット オンライン1,200円", "Combined ticket ¥1,200 online"),
              row("closed", "月曜（祝日なら翌日）", "Mondays (next day after a holiday)")],
        tip=T("時間・料金はベネッセアートサイト直島の公式サイトで確かめました。", "Hours and fees from Benesse Art Site Naoshima’s website.")),

    newmuseum=dict(
        name=T("直島新美術館とカフェ", "Naoshima New Museum of Art and café"), kind=T("美術館・カフェ（2025年開館）", "Art museum and café (opened 2025)"),
        blurb=T("2025年春、本村を見下ろす高台に開いた美術館。黒い漆喰の外壁と石積みの塀が、本村の家並みになじむように作られています。",
                "Opened in spring 2025 on a rise above Honmura. Its black plaster walls and stone-built walls were designed to blend with the village houses."),
        lat=34.45793, lng=133.99870,
        body=T("・安藤忠雄の設計で、直島で10番目の安藤建築です。日本とアジアの作家の作品を展示していて、展示替えがあります。\n"
               "・10:00〜16:30（最終入館16:00）、月曜休み（祝日なら翌日）。オンライン1,500円・窓口1,700円、15歳以下無料。\n"
               "・直島新美術館＆CAFE（10:00〜16:30、ラストオーダー16:00）は広いカフェで、瀬戸内のものを使ったランチがあります。カフェでは交通系ICカードやクレジットカードも使えます。\n"
               "・本村のバス停（農協前）から歩いて5分ほど、坂を上ります。\n"
               "・写真はほかの方の写真をお借りしています（撮影者とライセンスは各写真に）。",
               "• Designed by Tadao Ando, it is his tenth building on Naoshima. It shows artists from Japan and elsewhere in Asia, with changing displays.\n"
               "• 10:00–16:30 (last entry 16:00), closed Mondays (the next day after a holiday). Online ¥1,500, counter ¥1,700, free for 15 and under.\n"
               "• The museum café (10:00–16:30, last order 16:00) is spacious and serves lunches made with local Setouchi produce. It takes IC cards and credit cards.\n"
               "• About five minutes’ walk uphill from the Honmura bus stop (Nokyo-mae).\n"
               "• Photos by other photographers (credited on each photo)."),
        gmaps=[gm("直島新美術館", "Naoshima New Museum of Art", 34.45793, 133.99870, "直島新美術館")],
        links=[link("official", "直島新美術館（オンラインチケット）", "Naoshima New Museum of Art (online tickets)", U["nnmoa"], "https://benesse-artsite.jp/en/art/nnmoa.html"), CAL],
        notices=[N_NNMOA],
        rows=[row("hours", "10:00〜16:30（最終入館16:00）、カフェ同じ", "10:00–16:30 (last entry 16:00); café the same"),
              row("fee", "オンライン1,500円", "¥1,500 online"),
              row("closed", "月曜（祝日なら翌日）", "Mondays (next day after a holiday)")],
        tip=T("時間・料金はベネッセアートサイト直島の公式サイトで確かめました。", "Hours and fees from Benesse Art Site Naoshima’s website.")),

    kaeri=dict(
        name=T("宮浦港から高松へ（直島銭湯「I♥湯」）", "Back to Takamatsu from Miyanoura (I♥湯 bathhouse)"), kind=T("港・銭湯", "Port and bathhouse"),
        blurb=T("帰りの船の前に、港のすぐそばの直島銭湯へ。大竹伸朗が手がけた、本当に入浴できる銭湯です。",
                "Before your boat, stop at the bathhouse by the port: a real public bath created by the artist Shinro Ohtake."),
        lat=34.45799, lng=133.97513,
        body=T("・帰りの船は、フェリーが宮浦発14:20・17:00（高松15:20・18:00着）、高速船が19:45（高松20:15着、現金のみ1,590円）。17:00のフェリーを逃すと、その日は19:45の高速船だけです。\n"
               "・直島銭湯「I♥湯」は13:00〜21:00（最終受付20:30）、月曜休み、660円（15歳以下310円）。支払いは現金・クレジットカード・電子決済。土日祝の13:00〜15:50は浴室の見学会の時間です。船の時間の前後は混みます。\n"
               "・公式の「入浴のお願い」にタトゥーについての記載はありません（要確認）。水着では入れません。\n"
               "・高松に戻ったら、晩ごはんは「高松の1日」のマップの瓦町へ（骨付鳥の一鶴は23:00まで）。\n"
               "・写真はほかの方の写真をお借りしています（撮影者とライセンスは各写真に）。",
               "• Boats home: ferries leave Miyanoura at 14:20 and 17:00 (Takamatsu 15:20 / 18:00), and the fast boat at 19:45 (Takamatsu 20:15, ¥1,590, cash only). Miss the 17:00 ferry and the 19:45 fast boat is the only one left that day.\n"
               "• Naoshima Bath “I♥湯” is open 13:00–21:00 (last entry 20:30), closed Mondays, ¥660 (15 and under ¥310). Cash, cards and e-payments accepted. On weekends and holidays, 13:00–15:50 is set aside for viewing the baths. It gets busy around boat times.\n"
               "• The official bathing rules say nothing about tattoos (please check). No swimsuits in the bath.\n"
               "• Back in Takamatsu, head to Kawaramachi for dinner (see the Takamatsu map; Ikkaku is open until 23:00).\n"
               "• Photos by other photographers (credited on each photo)."),
        gmaps=[gm("直島銭湯「I♥湯」", "Naoshima Bath I♥湯", 34.45799, 133.97513, "直島銭湯 I♥湯"),
               gm("宮浦港（海の駅なおしま）", "Miyanoura Port", 34.45635, 133.97414, "海の駅なおしま")],
        links=[KISEN, link("official", "直島銭湯「I♥湯」", "Naoshima Bath I♥湯", U["sento"], "https://benesse-artsite.jp/en/art/naoshimasento.html"),
               link("info", "高松の1日（マップ）", "A day in Takamatsu (map)", U["takamatsu"])],
        rows=[row("boat", "宮浦発 フェリー14:20・17:00、高速船19:45", "From Miyanoura: ferry 14:20, 17:00; fast boat 19:45"),
              row("hours", "直島銭湯13:00〜21:00（月曜休み）", "Bathhouse 13:00–21:00 (closed Mon)"),
              row("fee", "直島銭湯660円", "Bathhouse ¥660")],
        tip=T("船は四国汽船、銭湯はベネッセアートサイト直島の公式サイトで確かめました。", "Boats from Shikoku Kisen; the bathhouse from Benesse Art Site Naoshima.")),
)

# ---------------------------------------------------------------------------
# コース
# ---------------------------------------------------------------------------
EARLY = dict(
    file="naoshima-early.json", course="early",
    order=["takamatsuko", "miyanoura", "chichu", "bhm", "honmura", "newmuseum", "kaeri"],
    default=["chichu", "bhm", "honmura"],
    spots=dict(
        takamatsuko=dict(
            pre=T("フェリーで行って、フェリーで帰る1日（片道680円）。7:50ごろホテルを出て港へ。切符売り場は7:32から。8:12発で宮浦9:02着。地中美術館は10:00の回を予約しておきます。",
                  "Out and back by ferry (¥680 each way). Leave your hotel around 7:50; the ticket office opens at 7:32. The 8:12 ferry reaches Miyanoura at 9:02. Book Chichu for the 10:00 slot."),
            notices=[N_CHICHU],
            time=(DEP, "8:12（高松港）", "8:12 (Takamatsu Port)")),
        miyanoura=dict(
            pre=T("船を降りたら、港の前から9:06の町営バスへ。つつじ荘9:20着、9:25の場内シャトルバスで地中美術館9:32着。赤かぼちゃは帰りの船を待つあいだに。",
                  "Off the boat, take the 9:06 town bus from in front of the port to Tsutsujiso (9:20), then the 9:25 free shuttle to Chichu (9:32). Save the Red Pumpkin for while you wait for the boat home."),
            time=(MOV, "9:06のバス → 地中美術館9:32", "9:06 bus → Chichu 9:32")),
        chichu=dict(
            pre=T("10:00の回で入館。見終わったら、地中カフェでひと休み。",
                  "Go in at the 10:00 slot. Afterwards, rest in Chichu Café."),
            time=(VIS, "10:00〜11:30", "10:00–11:30")),
        bhm=dict(
            pre=T("地中美術館から坂を下りて、李禹煥美術館（歩いて5分ほど）とヴァレーギャラリーへ。そのあとベネッセハウス ミュージアムで、2階のカフェでお昼。帰りはミュージアム下から14:44のシャトルバスでつつじ荘へ（14:47着）、15:05の町営バスで本村へ。",
                  "Walk down from Chichu to the Lee Ufan Museum (about 5 minutes) and Valley Gallery, then on to Benesse House Museum for lunch at the 2nd-floor café. Leave on the 14:44 shuttle from the museum stop to Tsutsujiso (14:47) and the 15:05 town bus to Honmura."),
            time=(VIS, "11:40〜14:40（お昼を含む）", "11:40–14:40 (including lunch)")),
        honmura=dict(
            pre=T("農協前15:11着。角屋・石橋・はいしゃ、護王神社、ANDO MUSEUMなどを16:15ごろまで（ANDO MUSEUMは最終入館16:00）。16:19の町営バスで宮浦港16:26着。土日祝は混むので、15:56のバス（16:03着）も考えて。",
                  "Arrive at Nokyo-mae at 15:11. See Kadoya, Ishibashi, Haisha, Go’o Shrine or ANDO MUSEUM (last entry 16:00) until about 16:15, then take the 16:19 town bus to Miyanoura (16:26). At weekends the bus is crowded, so consider the 15:56 (arrives 16:03)."),
            time=(VIS, "15:11〜16:15", "15:11–16:15")),
        newmuseum=dict(
            pre=T("本村では、家プロジェクトの代わりにこちらにする手もあります（最終入館16:00）。両方は時間が足りません。",
                  "In Honmura you could see this instead of the Art House Project (last entry 16:00); there isn’t time for both."),
            notices=[N_NNMOA],
            time=(VIS, "15:15〜16:10（選んだとき）", "15:15–16:10 (if chosen)")),
        kaeri=dict(
            pre=T("宮浦港16:26着。赤かぼちゃを見て、17:00のフェリーで高松18:00着。銭湯に入っていくなら、19:45の高速船（現金のみ）まで島にいられます。",
                  "Back at Miyanoura at 16:26. See the Red Pumpkin and take the 17:00 ferry (Takamatsu 18:00). To soak at the bathhouse first, you can stay until the 19:45 fast boat (cash only)."),
            time=(DEP, "17:00のフェリー（高松18:00着）", "17:00 ferry (Takamatsu 18:00)")),
    ),
)

LATE = dict(
    file="naoshima.json", course="late",
    order=["takamatsuko", "miyanoura", "honmura", "newmuseum", "chichu", "bhm", "kaeri"],
    default=["honmura", "newmuseum", "chichu", "bhm"],
    spots=dict(
        takamatsuko=dict(
            pre=T("9時ごろホテルを出る1日。高速船の切符は専用の売り場で8:50から、現金のみ（1,590円）。9:20発で宮浦9:50着。地中美術館は15:00の回を予約しておきます。曜日によっては、豊島フェリーの9:07発で本村へ直接行く方法もあります（9:37着、1,450円、走る日は時刻表で）。",
                  "A day that starts around 9. Fast-boat tickets go on sale at their own office at 8:50, cash only (¥1,590). The 9:20 boat reaches Miyanoura at 9:50. Book Chichu for the 15:00 slot. On some days Teshima Ferry’s 9:07 boat goes straight to Honmura instead (9:37, ¥1,450; check its timetable)."),
            time=(DEP, "9:20（高松港）", "9:20 (Takamatsu Port)")),
        miyanoura=dict(
            pre=T("宮浦港から10:00の町営バスで本村の農協前へ（10:06着）。港のそばの赤かぼちゃは、バスを待つこの10分で（冬は帰りのころには暗くなっています）。",
                  "From Miyanoura take the 10:00 town bus to Nokyo-mae in Honmura (10:06). See the Red Pumpkin by the port in the 10 minutes before the bus; in winter it is dark by the time you come back."),
            time=(MOV, "10:00のバス → 本村10:06", "10:00 bus → Honmura 10:06")),
        honmura=dict(
            pre=T("角屋・石橋・はいしゃは12:00から、護王神社・碁会所とANDO MUSEUMは13:00から1時間閉まるので、午前のうちに回ります。南寺は予約した時間に。",
                  "Kadoya, Ishibashi and Haisha close for an hour from 12:00, and Go’o Shrine, Gokaisho and ANDO MUSEUM from 13:00, so see them in the morning. Minamidera at your booked time."),
            time=(VIS, "10:10〜12:30", "10:10–12:30")),
        newmuseum=dict(
            pre=T("本村から坂を上って5分ほど。まずカフェでお昼、それから展示へ。農協前14:05の町営バスに乗れるように出ます。",
                  "Five minutes uphill from the village. Lunch in the café first, then the galleries. Leave in time for the 14:05 town bus from Nokyo-mae."),
            time=(VIS, "12:40〜13:55（お昼を含む）", "12:40–13:55 (including lunch)")),
        chichu=dict(
            pre=T("農協前14:05のバスでつつじ荘14:13着、14:25の場内シャトルバスで地中美術館14:32着。15:00の回で入館します。",
                  "The 14:05 bus from Nokyo-mae reaches Tsutsujiso at 14:13; the 14:25 shuttle gets you to Chichu at 14:32. Go in at your 15:00 slot."),
            time=(VIS, "15:00〜15:55", "15:00–15:55")),
        bhm=dict(
            pre=T("地中美術館16:00発のシャトルバスでミュージアム下へ（16:04着）。ミュージアムは21:00まで開いています。つつじ荘17:57発の町営バスに乗るので、つつじ荘まで歩くなら17:35ごろ出ます（15〜20分。冬は暗いので明かりを）。歩きたくない日は17:14のシャトルバス（その日の最終）でつつじ荘へ。宮浦港18:10着。李禹煥美術館は最終入館16:30なので、このコースでは外しています。",
                  "Take the 16:00 shuttle from Chichu to the museum stop (16:04). The museum is open until 21:00. You need the 17:57 town bus from Tsutsujiso, so leave around 17:35 if you walk there (15–20 min; it’s dark in winter, so bring a light), or ride the 17:14 shuttle, the last of the day. You reach Miyanoura at 18:10. The Lee Ufan Museum’s last entry is 16:30, so it isn’t on this course."),
            time=(VIS, "16:05〜17:35", "16:05–17:35")),
        kaeri=dict(
            pre=T("宮浦港18:10着。港のそばの直島銭湯で温まり、19:45の高速船（現金のみ）で高松20:15着。晩ごはんは高松で。",
                  "Back at Miyanoura at 18:10. Warm up at the bathhouse by the port and take the 19:45 fast boat (cash only) to Takamatsu (20:15). Dinner in Takamatsu."),
            time=(DEP, "19:45の高速船（高松20:15着）", "19:45 fast boat (Takamatsu 20:15)")),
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
    notices = o.get("notices", []) + [n for n in b.get("notices", []) if n not in o.get("notices", [])]
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=o.get("links", b.get("links", [])),
               notices=notices,
               info={"rows": o.get("rows", []) + b["rows"], "cash": b.get("cash", False), "tip": b["tip"], "checked": CHECKED},
               photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


for C in (LATE, EARLY):
    N = {k: i for i, k in enumerate(C["order"], 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    fixed = ("takamatsuko", "miyanoura", "kaeri")
    picks = [N[k] for k in C["order"] if k not in fixed]
    auto = {str(N[k]): {"always": True} for k in fixed}
    default = ns(*C["default"])
    area_go = {"first": 1, "last": N["miyanoura"], "area": T("高松 → 直島", "Takamatsu → Naoshima"), "title": T("船で瀬戸内海を渡って、宮浦港へ", "Across the Inland Sea to Miyanoura")}
    area_art = {"first": N["chichu"], "last": N["bhm"], "area": T("美術館エリア", "Museum area"), "title": T("地下の美術館と、海辺の美術館", "The underground museum and the seaside museum")}
    area_hon = {"first": N["honmura"], "last": N["newmuseum"], "area": T("本村", "Honmura"), "title": T("家並みの中の作品と、新しい美術館", "Art in the old village, and the new museum")}
    area_back = {"first": N["kaeri"], "last": N["kaeri"], "area": T("直島 → 高松", "Naoshima → Takamatsu"), "title": T("銭湯に寄って、船で帰る", "A soak at the bathhouse, then the boat home")}
    if C is LATE:
        sections = [area_go, area_hon, area_art, area_back]
        hints = [
            h("bhm", {"none": ns("chichu")},
              "地中美術館に行かない日（2027年1月12日〜3月19日の休館中など）は、新美術館のあと農協前14:05のバスでつつじ荘へ。海沿いの道を歩いてベネッセハウス ミュージアムへ行き、李禹煥美術館（最終入館16:30）にも寄れます。",
              "Not visiting Chichu (e.g. while it’s closed 12 Jan–19 Mar 2027)? After the new museum, take the 14:05 bus from Nokyo-mae to Tsutsujiso, walk the coast road to Benesse House Museum, and you also have time for the Lee Ufan Museum (last entry 16:30)."),
            h("kaeri", {"none": ns("bhm")},
              "ベネッセハウス ミュージアムに行かない日は、地中美術館16:00発のシャトルバスでつつじ荘16:07、16:13の町営バスで宮浦港16:26着。17:00のフェリー（680円）で帰れます。",
              "Skipping Benesse House Museum? Take the 16:00 shuttle from Chichu to Tsutsujiso (16:07) and the 16:13 town bus to Miyanoura (16:26), in time for the 17:00 ferry (¥680)."),
        ]
        note = "「9:20の高速船で」。高松港9:20→宮浦9:50→町営バス10:00→本村（家プロジェクト・ANDO MUSEUM）→直島新美術館でお昼→農協前14:05→つつじ荘→シャトル14:25→地中美術館15:00→シャトル16:00→ベネッセハウス ミュージアム→シャトル17:14→町営バス17:57→宮浦港18:10→直島銭湯→高速船19:45→高松20:15。"
    else:
        sections = [area_go, area_art, area_hon, area_back]
        hints = [
            h("newmuseum", {"any": ns("honmura")},
              "家プロジェクトと直島新美術館の両方は、この時間では回りきれません。どちらか1つに。",
              "There isn’t time for both the Art House Project and the new museum on this course; choose one."),
            h("honmura", {"none": ns("bhm")},
              "ベネッセハウス ミュージアムに行かない日は、地中美術館11:35発のシャトルバスでつつじ荘へ、11:45の町営バスで本村へ（11:51着）。本村で長く過ごせます。",
              "Skipping Benesse House Museum? Take the 11:35 shuttle from Chichu to Tsutsujiso and the 11:45 town bus to Honmura (11:51) for a long afternoon in the village."),
        ]
        note = "「8:12のフェリーで」。高松港8:12→宮浦9:02→町営バス9:06→つつじ荘→シャトル9:25→地中美術館10:00→李禹煥美術館・ヴァレーギャラリー→ベネッセハウス ミュージアム（カフェでお昼）→シャトル14:44→町営バス15:05→本村15:11→町営バス16:19→宮浦港16:26→フェリー17:00→高松18:00。"
    data = {
        "id": "naoshima", "course": C["course"],
        "_note": "直島の1日（高松駅のまわりのホテルから船で。naoshima/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真は高松港の1枚目だけオーナーの写真、ほかは Wikimedia Commons（一覧は scripts/naoshima_web_photos.json）。作品が主役の写真は使っていない。info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。"
                 + "このファイルは scripts/build_naoshima_data.py で作る（直接直さない）。",
        "sections": sections, "focus": {"first": N["miyanoura"], "last": N["kaeri"]},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。高松港・宮浦港・帰りの船は自動で入る。",
                 "defaultMode": "pick", "picks": picks, "defaultPicks": default, "auto": auto, "hints": hints},
        "photoBase": "../images/naoshima/", "sources": SOURCES,
        "spots": [spot(C, i, k) for i, k in enumerate(C["order"], 1)],
    }
    with open(f"{R}/data/routes/{C['file']}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", C["file"], [(s["no"], s["id"]) for s in data["spots"]], "default", default)
