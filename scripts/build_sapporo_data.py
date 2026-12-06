#!/usr/bin/env python3
"""札幌の街なかで1日（札幌駅〜大通〜すすきののホテルから）のデータを書き出す。コースは2つ。

使い方: python3 scripts/build_sapporo_data.py   （そのあと python3 scripts/sync_sapporo.py）
- data/routes/sapporo.json … 9〜10時発（9:15に出る。最初に開く）10か所
    赤れんが庁舎→時計台（10:30の巻き上げ実演）→大通公園を西へ→札幌市資料館→（地下鉄）場外市場でお昼→狸小路→
    中島公園と豊平館→テレビ塔で日の入り・大通のイルミネーション→すすきの。北海道大学は選んだ日だけ（2番）
- data/routes/sapporo-early.json … 朝いちばん（7:00に出る）10か所
    場外市場で朝ごはん→北海道大学→赤れんが庁舎→時計台→狸小路でお昼（二条市場は選んだ日だけ）→中島公園と豊平館→
    テレビ塔で日の入り→すすきの
  どちらも最初から「選んで回る」で、時間割どおりの場所が選ばれている（defaultPicks）。
- 2026-11-29 に札幌市内を4つのマップに分けた（オーナーの決まり：大きな街はエリアごとに別のマップ。
  メモ big-cities-several-maps）。このマップは街の真ん中を歩く1日。ほかは
    sapporo-maruyama（北海道神宮・円山動物園・大倉山・藻岩山の夜景）、
    sapporo-moerenuma（モエレ沼公園・サッポロファクトリー・サッポロビール博物館とジンギスカン）、
    sapporo-kaitaku（北海道開拓の村と北海道博物館）。
  前にこのマップにあったビール博物館と藻岩山はそちらへ移した。前の3つめのコース（?course=maruyama）は
  sapporo-maruyama/ へ転送する（scripts/sync_sapporo.py）
- このファイルの前半（T・gm・link・row・notice・q・cc・spot と、冬・ICカード・日の入り・イルミネーション・雪まつりの
  お知らせ）は、ほかの札幌のマップの build スクリプトも import して使う。直したら、ほかの3つも build し直す
- 起点は札幌駅〜大通〜すすきののホテル。夜はすすきので21時ごろまで
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
- 冬（12〜3月）と雪のない季節の両方で使える。季節で変わるところは notices（from / to）と rows（until / from）で出す
- 写真は Wikimedia Commons（一覧とクレジットは scripts/sapporo_web_photos.json、ファイルは -w<番号>）と、
  オーナーの写真（images/sapporo/<スポットのid>-<番号>.jpg。2026-12-05 から。どこに入れるかは下の OWN）
- 行っていない場所なので文章は中立に。店名は、公式サイトで時間を確かめたところだけ
"""
import json, os, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKED = "2026-11-29"
DEP = ("おすすめ出発時間", "Recommended departure time")
VIS = ("おすすめ訪問時間", "Recommended visit time")


def T(ja, en):
    return {"ja": ja, "en": en}


def gm(ja, en, lat, lng, qq):
    return {"label": T(ja, en), "lat": lat, "lng": lng,
            "url": "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(qq)}


def link(kind, ja, en, url_ja, url_en=None):
    return {"kind": kind, "label": T(ja, en), "url": {"ja": url_ja, "en": url_en or url_ja}}


def row(kind, ja, en, until=None, start=None):
    return {"kind": kind, "text": T(ja, en), "until": until, "from": start}


def notice(hja, hen, ja, en, url=None, start=None, to=None):
    d = {"head": T(hja, hen), "text": T(ja, en), "from": start, "to": to}
    if url:
        d["url"] = url
    return d


def q(f, t, day, hm):
    """確かめた乗換案内（Yahoo!路線情報）の検索結果のURL。day は '2026/12/03' の形"""
    h, m = hm.split(":")
    y, mon, d = day.split("/")
    p = dict(to=t, y=y, m=mon, d=d, hh=h, m1=m[0], m2=m[1], type=1, ticket="ic",
             expkind=1, shin=1, ex=1, lb=1, al=0, hb=1, sr=0, s=0, userpass=0, ws=3)
    p["from"] = f
    return "https://transit.yahoo.co.jp/search/result?" + urllib.parse.urlencode(p)


def cc(x):
    """Wikimedia Commons の写真。"""
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


# オーナーの写真（images/<マップ>/<スポットのid>-<番号>.jpg）を入れるスポットと、Commons の写真（-w<番号>）との並び。
# "w3" は Commons の <id>-w3.jpg、"1" はオーナーの <id>-1.jpg。ここにないスポットは Commons の写真だけ。
# 2026-12-05：オーナーが 2026-12-01・03 に撮った写真（札幌駅南口の夜、駅前通のイルミネーション、狸小路）。
# 紹介ページの写真の番号（i18n.js の [id, 番号]）がずれないように、odori と tanukikoji は前の並びを崩さず足している
OWN = {
    "eki": ["1", "w3", "w2", "2", "3", "w1"],
    "odori": ["w1", "w2", "w3", "w4", "w5", "w6", "1", "2"],
    "tanukikoji": ["w1", "1", "w2", "2", "w3", "w4"],
    "susukino": ["w1", "1", "2", "3", "w2", "w3", "w4", "w5"],   # 1〜3＝瑠玖＆魚平（2026-12-01）
}


def web_photos(name):
    """scripts/<name> のクレジット一覧を読み、スポットの id → 写真の並びを返す関数を作る（OWN のスポットはオーナーの写真も入れる）"""
    web = json.load(open(f"{R}/scripts/{name}", encoding="utf-8"))

    def f(sid):
        ws = {x["file"]: cc(x) for x in web.get(sid, [])}
        if sid not in OWN:
            return list(ws.values())
        out = []
        for k in OWN[sid]:
            if k.startswith("w"):
                if f"{sid}-{k}.jpg" in ws:
                    out.append(ws[f"{sid}-{k}.jpg"])
            else:
                out.append(f"{sid}-{k}.jpg")
        return out
    return f


def spot(no, b, img):
    """スポット1つ分のデータ。img は写真のフォルダ（あるかどうかを確かめる）"""
    label, tja, ten = b["time"]
    text = {}
    for l in ("ja", "en"):
        parts = [b["name"][l], b["body"][l]]
        parts.append(f"{label[0]}：{tja}" if l == "ja" else f"{label[1]}: {ten}")
        text[l] = "\n\n".join(parts)
    out = {"no": no, "id": b["id"], "name": b["name"], "kind": b["kind"], "blurb": b["blurb"]}
    if b.get("caution"):
        out["caution"] = b["caution"]
    info = {"rows": b["rows"], "cash": False, "tip": b["tip"], "checked": CHECKED}
    if b.get("verified") is False:
        info["verified"] = False
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b["links"], notices=b["notices"],
               info=info, photos=b["photos"])
    assert out["photos"], b["id"]
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{img}/{f}"), f
    return out


U = dict(
    akarenga="https://www.hokkaido-redbrick.jp/",
    akarenga_guide="https://www.hokkaido-redbrick.jp/information/",
    akarenga_illum="https://www.hokkaido-redbrick.jp/2026/11/18/788/",
    tokeidai="https://sapporoshi-tokeidai.jp/",
    tokeidai_guide="https://sapporoshi-tokeidai.jp/inspect/guide.php",
    tokeidai_en="https://sapporoshi-tokeidai.jp/english/",
    tv="https://www.tv-tower.co.jp/",
    tv_price="https://www.tv-tower.co.jp/pricetime.html",
    illum="https://www.sapporo.travel/event/winter/white_illumination/",
    illum_pdf="https://www.sapporo.travel/cms/wp-content/uploads/2026/10/2026-%E3%81%95%E3%81%A3%E3%81%BD%E3%82%8D%E3%83%9B%E3%83%AF%E3%82%A4%E3%83%88%E3%82%A4%E3%83%AB%E3%83%9F%E3%83%8D%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E5%85%AC%E5%BC%8F%E3%82%AC%E3%82%A4%E3%83%89%E3%83%96%E3%83%83%E3%82%AF.pdf",
    snowfes="https://www.snowfes.com/",
    ruku="https://r.gnavi.co.jp/ha12200/", ruku_hp="https://www.hotpepper.jp/strJ000028091/",
    nijo="https://nijomarket.com/",
    nijo_about="https://nijomarket.com/about",
    nijo_en="https://nijomarket.com/en/top_en/",
    tanuki="https://www.tanukikoji.or.jp/",
    hokudai="https://www.hokudai.ac.jp/introduction/campus/campusmap/",
    hokudai_m="https://www.museum.hokudai.ac.jp/",
    shiryokan="https://www.s-shiryokan.jp/aboutus/",
    hoheikan="https://www.s-hoheikan.jp/",
    nakajima="https://www.sapporo-park.or.jp/nakajima/",
    jogai="https://www.sapporo.travel/spot/facility/sapporo_central_wholesale_market/",
    jogai_official="https://www.jyogaishijyo.com/", jogai_shops="https://www.jyogaishijyo.com/?page_id=12", jogai_faq="https://www.jyogaishijyo.com/?page_id=22",
    ippo="https://www.instagram.com/ippoippo_coffee/", ippo_post="https://www.instagram.com/p/DgePskNut5T/",
    jogai_meshiya="https://www.jyogaishijyo.com/?page_id=225", jogai_kikusui="https://www.jyogaishijyo.com/?page_id=239", jogai_umeedo="https://www.jyogaishijyo.com/?page_id=219",
    sun12="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s0012.html",
    sun1="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s0001.html",
    sun2="https://eco.mtk.nao.ac.jp/koyomi/dni/2027/s0002.html",
    subway="https://www.city.sapporo.jp/st/josyaken/ryokin/ryoukin.html",
    donichika="https://www.city.sapporo.jp/st/josyaken/doni-chika/donichika.html",
    fare_en="https://www.city.sapporo.jp/st/s107/77494.html",
    ticket="https://www.city.sapporo.jp/st/josyaken/ticket_h.html",
)

# どの札幌のマップでも使う出典（地下鉄の運賃と1日乗車券、日の入り）
SOURCES_COMMON = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("札幌市交通局 乗車料金", U["subway"],
     "地下鉄単独料金 大人 210円・250円・290円・330円・360円・380円（1区〜6区）。市電（路面電車）単独料金 大人230円・小児120円。地下鉄と市電を乗り継ぐ場合 大人360円・400円・440円・480円"),
    ("札幌市交通局 ドニチカキップ", U["donichika"],
     "土曜・日曜・祝日と年末年始（12月29日〜1月3日）に地下鉄全線が乗り放題。大人520円・こども260円。支払いは現金のみ。販売は地下鉄駅券売機・各地下鉄駅事務室・各定期券発売所。路面電車には乗れず、市電・バスへの乗継割引は適用されない"),
    ("札幌市交通局 乗車券発売所及び取扱券種", U["ticket"],
     "地下鉄専用1日乗車券・ドニチカキップは地下鉄駅券売機、地下鉄駅事務室、各定期券発売所で購入できる（券売機での地下鉄専用1日乗車券の発売は平日のみ）。地下鉄専用1日乗車券は大人830円・こども420円"),
    ("札幌の日の出・日の入り（国立天文台 暦計算室。札幌 北緯43.0667° 東経141.35°）2026年12月", U["sun12"],
     "日の入り 12月1日16:01、11日16:00、21日16:03、31日16:09ごろ。日の出 12月1日6:46、21日7:02"),
    ("同 2027年1月", U["sun1"], "日の入り 1月1日16:10、11日16:20、21日16:32"),
    ("同 2027年2月", U["sun2"], "日の入り 2月1日16:46、11日17:00、21日17:13、28日17:22。日の出 2月28日6:13"),
]]

# ───────── どの札幌のマップでも使うお知らせ（notices） ─────────
N_WINTER = notice(
    "冬は、歩道が凍ります", "In winter the pavements turn to ice",
    "12月から3月の札幌は、雪が踏み固められて歩道がつるつるになります。靴の底に溝のある冬用の靴か、滑り止め（駅やコンビニで買えます）を。歩幅を小さく、靴の裏全体を地面につけて歩くと転びにくいです。横断歩道の前と、建物の出入口のあたりがいちばんすべります。\n\n"
    "さっぽろ地下街とチカホ（札幌駅前通地下歩行空間）が札幌駅から大通・すすきのまでつながっているので、寒い日はできるだけ地下を歩くと楽です。",
    "From December to March the snow on Sapporo’s pavements gets packed down into ice. Wear winter boots with a deep tread, or buy a pair of clip-on grips (sold at stations and convenience stores). Take short steps and put the whole sole down at once. The worst patches are at crossings and in front of building entrances.\n\n"
    "An underground walkway runs from Sapporo Station through Odori to Susukino, so on cold days stay below ground as much as you can.",
    None, start="2026-11-20", to="2027-03-31")
N_DARK = notice(
    "冬は16時前後に日が暮れます", "In winter the sun sets around 16:00",
    "札幌の日の入りは、12月が16:00〜16:09、1月11日で16:20、2月11日で17:00、2月28日で17:22（国立天文台）。12月がいちばん早く、そこから少しずつ遅くなります。外を歩く場所は、明るいうちに回る順番にしてあります。\n\n"
    "1月・2月は、時間割の「日の入り」のところを20分〜1時間遅らせてください。",
    "Sunset in Sapporo falls between 16:00 and 16:09 through December, reaching 16:20 on 11 January, 17:00 on 11 February and 17:22 on 28 February (National Astronomical Observatory of Japan). December is the earliest, and it draws out from there. The outdoor parts of this route come while it is still light.\n\n"
    "In January and February, push the “sunset” parts of the timetable back by 20 minutes to an hour.",
    U["sun12"], start="2026-11-20", to="2027-02-20")
N_IC = notice(
    "地下鉄・市電・バスは Suica などのICカードで乗れます", "Suica and other IC cards work on the subway, tram and buses",
    "札幌市営地下鉄と市電、市内の路線バスは、Kitaca・Suica・PASMO・ICOCA などの全国相互利用のICカードで乗れます。残高が足りないときは改札のそばの機械で足せます。\n\n"
    "1日に地下鉄を3回以上乗るなら1日乗車券が得です。土日祝と12月29日〜1月3日は「ドニチカキップ」大人520円（現金のみ）、平日は「地下鉄専用1日乗車券」大人830円。どちらも地下鉄だけで、市電とバスには使えません。",
    "The Sapporo subway and tram and the city’s buses all take Kitaca, Suica, PASMO, ICOCA and the other nationally interoperable IC cards. Top up at the machines beside the ticket gates.\n\n"
    "If you will use the subway three times or more in a day, a day pass is cheaper: the Donichika Kippu on weekends, holidays and 29 Dec – 3 Jan (¥520, cash only), or the Subway 1-Day Card on weekdays (¥830). Both cover the subway only, not the tram or the buses.",
    U["donichika"])
N_ILLUM = notice(
    "さっぽろホワイトイルミネーション（11月20日〜3月14日）", "Sapporo White Illumination (20 November – 14 March)",
    "大通会場は12月25日まで、点灯は16:30〜22:00（12月23日〜25日は24時まで）。札幌駅から南へ伸びる駅前通は11月20日から2月11日まで、赤れんが庁舎の前の札幌北3条広場（アカプラ）は3月14日まで光っています。どこも無料です。赤れんが庁舎の建物と前庭のライトアップは、庁舎の催しで2月28日までです。\n\n"
    "大通西2丁目では、11月20日から12月25日まで「ミュンヘン・クリスマス市 in Sapporo」（11:00〜21:00）。ホットワインとソーセージの小屋が並びます。",
    "The Odori Park section runs until 25 December, lit from 16:30 to 22:00 (until midnight on 23–25 December). Ekimae-dori, the avenue running south from Sapporo Station, is lit from 20 November to 11 February, and Akapura, the square in front of the Red Brick Office, until 14 March. All free. The floodlighting of the Red Brick Office building and its front garden is the building’s own event and runs until 28 February.\n\n"
    "At Odori Nishi 2-chome, the Munich Christmas Market in Sapporo runs from 20 November to 25 December, 11:00–21:00, with huts selling mulled wine and sausages.",
    U["illum"], to="2027-03-14")
N_SNOWFES = notice(
    "さっぽろ雪まつりは2027年2月4日〜11日", "Sapporo Snow Festival: 4–11 February 2027",
    "大通会場（雪像）・すすきの会場（氷像）・つどーむ会場は、どれも2027年2月4日（木）から2月11日（木・祝）まで。この週は市内のホテルが早くうまり、大通公園とすすきのはとても混みます。",
    "The Odori site (snow sculptures), the Susukino site (ice sculptures) and the Tsudome site all run from Thu 4 to Thu 11 February 2027. Hotels in the city fill up early that week, and Odori Park and Susukino get very crowded.",
    U["snowfes"], start="2026-12-15", to="2027-02-11")
L_SUBWAY = link("info", "札幌市交通局 乗車料金", "Sapporo subway and tram fares (city website)", U["subway"], U["fare_en"])
L_DONICHIKA = link("info", "ドニチカキップ・1日乗車券", "Day passes for the subway", U["donichika"], U["fare_en"])


def susukino_spot(photos, time, ja_first, en_first):
    """すすきの（晩ごはん）。どの札幌のマップでも最後に使う。最初の段落だけマップごとに変える"""
    return dict(
        id="susukino", name=T("すすきの（晩ごはん）", "Susukino (dinner)"),
        kind=T("繁華街・晩ごはん", "Nightlife district & dinner"),
        blurb=T("おすすめは狸小路6丁目の海鮮居酒屋「瑠玖＆魚平」。味噌ラーメンやジンギスカンも。", "Our pick: the seafood izakaya Ruku & Uohei on Tanukikoji. Miso ramen and grilled lamb nearby too."),
        caution=T("現金だけの店があります", "Some places take cash only"),
        lat=43.05533, lng=141.35322,
        body=T(
            ja_first + "\n\n"
            "大通の南、南4条から南7条あたりに広がる繁華街です。交差点のニッカウヰスキーの看板が目印で、夜はこの一帯が明るくなります。\n\n"
            "札幌の味噌ラーメンは、この近くの「元祖さっぽろラーメン横丁」（南5条西3丁目）に17軒ほどが並んでいます。路地の幅は人がすれ違うくらいで、どの店も数席から十数席。ジンギスカン（羊肉の焼き肉）、スープカレー、海鮮、北海道の日本酒とワインも、この一帯にそろいます。\n\n"
            "晩ごはんのおすすめは、狸小路（たぬきこうじ）6丁目の西の角にある海鮮居酒屋「瑠玖＆魚平（るっくアンドうおへい）」です。札幌にしかない店で、市場から入れる刺身を大きめに切って出します。その日の刺身から3点を選ぶ盛り合わせ（1,680円）に、生ほっけのフライ（950円）や活つぶ貝焼き（850円）など北海道の魚を足して、ひとり2,500円前後。1〜2階のテーブル席で気軽に食べられます。英語と中国語のメニューがあり、カード・PayPayが使えます。お酒を頼むとお通し350円。夜は混むので、ネット予約（ぐるなび・ホットペッパー）か電話（011-261-5188）で席を取っておくと確実です。すすきの交差点から歩いて8分ほど。\n\n"
            "ラーメン横丁は入口から見て、空いている店に入るのがふつうです。横丁の店は公式サイトがないところが多く、時間はそれぞれの店で確かめてください。\n\n"
            "地下鉄南北線「すすきの」駅から札幌駅（さっぽろ駅）までは4分・210円、終電は0時すぎまであります。大通までは歩いて10分ほど。冬は地下街を通って帰れます。\n\n"
            "2月4日〜11日の雪まつりのときは、駅前通に氷像が並ぶ「すすきの会場」になり、とても混みます。",
            en_first + "\n\n"
            "The nightlife district spreads south of Odori, roughly between Minami 4-jo and Minami 7-jo. The Nikka whisky sign at the crossing is the landmark, and the whole area lights up after dark.\n\n"
            "Sapporo’s miso ramen has its own lane here: Ganso Sapporo Ramen Yokocho at Minami 5-jo Nishi 3-chome, with some seventeen shops. The alley is barely wide enough for two people to pass, and each shop seats a handful. Jingisukan (grilled lamb), soup curry, seafood and Hokkaido sake and wine are all in these blocks.\n\n"
            "For dinner, we recommend Ruku & Uohei, a seafood izakaya on the west corner of Tanukikoji 6-chome. It is a Sapporo-only place that cuts its market-fresh sashimi in generous slices. Pick three kinds from the day’s sashimi (¥1,680), add Hokkaido fish such as fried fresh hokke (¥950) or grilled whelk (¥850), and expect around ¥2,500 a head. The table seats on the first two floors are casual. There are English and Chinese menus, and cards and PayPay are accepted. If you order alcohol there is a ¥350 table charge (otoshi). Evenings get busy, so book online (Gurunavi or Hot Pepper) or by phone (011-261-5188). About eight minutes’ walk from the Susukino crossing.\n\n"
            "In the ramen alley, people simply look in and take whichever shop has a seat. Most of those shops have no website, so check their hours on the spot.\n\n"
            "From Susukino station on the Namboku subway line, Sapporo Station is 4 minutes and ¥210, with the last trains after midnight. Odori is about a ten-minute walk, or underground in winter.\n\n"
            "During the Snow Festival, 4–11 February, the Ekimae-dori avenue here becomes the Susukino site, lined with ice sculptures, and gets very crowded."),
        gmaps=[gm("すすきの交差点", "Susukino crossing", 43.05533, 141.35322, "すすきの交差点"),
               gm("居酒屋 瑠玖＆魚平", "Ruku & Uohei (izakaya)", 43.05685, 141.34835, "居酒屋 瑠玖＆魚平 札幌"),
               gm("元祖さっぽろラーメン横丁", "Ganso Sapporo Ramen Yokocho", 43.05472, 141.35250, "元祖さっぽろラーメン横丁")],
        links=[link("info", "瑠玖＆魚平（店のページ・予約）", "Ruku & Uohei (shop page, booking; Japanese)", U["ruku"]), L_SUBWAY, link("info", "さっぽろ雪まつり すすきの会場", "Snow Festival, Susukino site", U["snowfes"])],
        notices=[N_SNOWFES, N_IC],
        rows=[row("train", "すすきの 21:36 → さっぽろ 21:40（地下鉄南北線、4分・210円）", "Susukino 21:36 → Sapporo 21:40 (Namboku line, 4 min, ¥210)"),
              row("walk", "大通まで徒歩約10分（冬は地下街が使えます）", "About 10 minutes’ walk to Odori, or underground in winter"),
              row("hours", "瑠玖＆魚平：平日16:00〜22:30、土日祝11:30〜22:30（L.O.21:45）。12月31日〜1月3日休み（1月4日は16:00から）", "Ruku & Uohei: weekdays 16:00–22:30, weekends and holidays 11:30–22:30 (last orders 21:45). Closed 31 Dec–3 Jan (opens 16:00 on 4 Jan)"),
              row("pay", "瑠玖＆魚平はカード・PayPay可（お酒を頼むとお通し350円）。横丁の小さな店は現金だけのことがあります", "Ruku & Uohei takes cards and PayPay (¥350 table charge with alcohol). The small shops in the ramen alley may take cash only"),
              row("season", "すすきの会場（氷像）2027年2月4日〜11日", "Susukino site (ice sculptures): 4–11 February 2027", until="2027-02-11")],
        tip=T("地下鉄の時刻と運賃は乗換案内（2026年12月3日）、雪まつりの日程は公式サイト、瑠玖＆魚平の時間・休み・支払い・料理の値段は店が載せているぐるなび・ホットペッパーのページと店頭のメニュー（2026年12月）で確認しました。",
              "Subway times and fares are from a route planner for 3 December 2026, the Snow Festival dates from its official site, and Ruku & Uohei’s hours, closing days, payment and prices from the shop’s own Gurunavi and Hot Pepper pages and its menu (December 2026)."),
        time=time, photos=photos)


# ───────── ここから下は、このマップ（街なか）だけで使う ─────────
IMG = f"{R}/images/sapporo"
W = None  # build() の前に web_photos で読む

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("北海道庁旧本庁舎（赤れんが庁舎） 公式サイト", U["akarenga"],
     "開館時間 8:45〜21:00（最終入館20:30）。11月15日・12月29日〜1月3日は休館。入館料 一般300円、大学生・高校生200円、中学生以下無料、1階の店舗のみの利用は無料。団体（20名以上）一般270円。オプション：八角塔観覧1,200円（小学生以上）。2025年7月25日にリニューアル再開館。赤れんがイルミネーション 2026年11月20日〜2027年2月28日。八角塔観覧は12月の催行時間変更のお知らせあり"),
    ("札幌市時計台 観覧案内", U["tokeidai_guide"],
     "開館時間 8時45分〜17時10分（入館は17時まで）。休館日 1月1日〜1月3日。観覧料 大人350円、大学生150円、小中学生・高校生無料、団体（20人以上）300円。キャッシュレス決済可。冷房設備なし、暖房はあるが真冬は快適な室温にならない。コインロッカーなし（大きな荷物は1階事務室前に置ける）。館内は原則飲食禁止"),
    ("札幌市時計台 トップページのお知らせ", U["tokeidai"],
     "1日1回10:30〜 時計の巻き上げ実演と説明。夜間開館日は8:45〜20:00。毎月16日は札幌市民無料の日。年末臨時開館 12/29・30は8:45〜17:10（入館17時まで）、12/31は8:45〜20:10（入館19時半まで）と23:00〜翌1:00（無料開館）"),
    ("さっぽろテレビ塔 展望台入場料金・営業時間", U["tv_price"],
     "営業時間 9:00〜22:00（展望最終入場21:50）。休業日（設備点検日）2027年1月1日 終日休業。展望台入場料金 一般 大人（高校生以上）1,200円、小学生・中学生600円、幼児（小学生未満）無料。団体（15名以上）900円／500円。札幌市民料金 800円／400円"),
    ("さっぽろテレビ塔 トップページ", U["tv"],
     "本日のライトアップ 16:00〜24:00。2026年12月23日〜25日は営業時間延長のお知らせ。時計台との共通入場券の案内あり（金額はこのページには出ていない）"),
    ("2026 さっぽろホワイトイルミネーション 公式ガイドブック（札幌市の観光サイト）", U["illum_pdf"],
     "開催期間 2026年11月20日〜2027年3月14日。大通会場は12月25日（金）まで、点灯16:30〜22:00（12月23日〜25日は24時まで）。駅前通会場は2月11日まで、赤れんがエリア会場・札幌北3条広場（アカプラ）会場は3月14日まで。入場無料。ミュンヘン・クリスマス市 in Sapporo は大通公園（大通西2丁目）、2026年11月20日〜12月25日、11:00〜21:00"),
    ("居酒屋 瑠玖＆魚平（ぐるなび・店の掲載ページ）", U["ruku"],
     "札幌市中央区南2条西6丁目（狸小路6丁目西角）、電話011-261-5188。土日祝11:30〜22:30、平日ランチ11:30〜14:30・ディナー16:00〜22:30（L.O.21:45）。定休日なし、12/31〜1/3休み・1/4は16:00から。平均2,500円（ランチ1,000円）、チャージ350円。VISA・JCB・PayPay・Alipay・WeChat Pay。英語・中国語メニュー、全面禁煙、210席。名物は市場直送の大きな切り身の刺身（2026-12-06確認）"),
    ("居酒屋 瑠玖＆魚平（ホットペッパー・店の掲載ページ）", U["ruku_hp"],
     "同じ時間・休み。カードは VISA・マスター・アメックス・ダイナース・JCB、QRは PayPay・d払いなど。お酒を頼むとお通し350円。活つぶ貝焼き850円（2026/10/30更新）。口コミ4.4（1,035件）"),
    ("居酒屋 瑠玖＆魚平（店頭・店内のメニュー、Toshi の写真 2026-12-01）", U["ruku"],
     "本日のお刺身 3点で1,680円、生ほっけフライ950円"),
    ("第77回さっぽろ雪まつり 公式サイト", U["snowfes"],
     "2027年の開催期間は大通会場・つどーむ会場・すすきの会場いずれも2027年2月4日（木）〜2月11日（木・祝）。詳しい情報は順次更新予定"),
    ("札幌二条市場 店舗情報（公式）", U["nijo_about"],
     "営業時間（店舗により異なります）朝7時頃〜夜17時頃、年中無休。所在地 中央区南3条東1〜2丁目。狸小路商店街（1丁目）から徒歩約1分。「125年以上の歴史を持つ、札幌市民の台所」「朝は8時から夕方6時ころまで」という紹介文もある"),
    ("札幌狸小路商店街 商店街の歴史（公式）", U["tanuki"] + "about/",
     "北海道で最古の商店街の一つ。2026年で153年（明治6年〜）。7ブロック総延長約900m・店舗数約200軒の全蓋アーケード。1丁目から6丁目の現在のアーケードは二代目（1982年完成）で、交差する路上も覆うロングアーケード。2014年に商店街区内は許可車両以外24時間車両通行禁止に"),
    ("豊平館 公式サイト（利用案内）", U["hoheikan"],
     "開館時間 9:00〜17:00（入館は16:30まで）。毎月第4金曜日・他期間は9:00〜20:00（入館は19:30まで）。12月の夜間開館日は12月25日（金）。休館日 毎月第2火曜日（祝休日の場合は直後の平日）、年末年始（12月29日〜1月3日）。観覧料 一般350円、高校生・大学生150円、中学生以下無料、年間パスポート700円。クレジットカード・交通系IC・QRコードなどのキャッシュレス決済可。開拓使直営の洋風ホテルとして1880（明治13）年11月に建築、現存する木造ホテルとしては我が国最古。1958（昭和33）年に中島公園内に移築。1964（昭和39）年 国の重要文化財。外壁の群青色はウルトラマリン・ブルー"),
    ("北海道大学総合博物館 公式サイト", U["hokudai_m"],
     "開館時間 10:00〜17:00。休館日 月曜（祝日は開館し、翌平日は休館）。入館料 無料。約300万点の標本・資料を保管し、一部を公開"),
    ("札幌市資料館（旧札幌控訴院庁舎） 入館案内・アクセス", U["shiryokan"],
     "開館時間 9:00〜19:00。休館日 月曜日（祝日にあたる場合は翌平日）、年末年始（12月29日〜1月3日）。入館料 無料。おおば比呂司記念室は11月1日〜3月31日が9:00〜18:00（最終入室17:40）"),
    ("札幌市中央卸売市場 場外市場（札幌市の観光サイト）", U["jogai"],
     "営業時間 6:00〜15:00、大型店舗は6:00〜17:00。無休。鮮魚店・青果店・乾物店など約60店舗。問い合わせは場外市場商店街振興組合 011-621-7044"),
    ("札幌場外市場 公式サイト よくある質問", U["jogai_faq"],
     "お店は早朝6時から17時まで、15時以降徐々に閉めはじめる。年中無休（営業時間・休日は各店舗により異なる）。カード払いできる店とできない店がある。メニューは日本語のお店がほとんど。食堂は15時くらいで閉じるところが多い。即日配送で全国へ（2026-12-06確認）"),
    ("札幌場外市場 公式サイト 定食めし屋", U["jogai_meshiya"],
     "北11条西22丁目1-26、011-615-5354。7:00〜15:00、水曜休み。海鮮四品丼（7:00〜11:00）2,000円、海鮮丼2,000円、ハーブ豚の豚丼定食1,100円、塩ラーメン900円。食べログ（2026/04更新）では7:00〜13:00・カード等不可・12席"),
    ("札幌場外市場 公式サイト 鮨処菊水＆お食事菊水食堂", U["jogai_kikusui"],
     "北11条西23丁目1-1、011-644-1350。お食事処は朝7:30より、鮨処は朝10:00より。営業時間 11:00〜14:00（同じページ内で書き方が違う）、水曜休み。日替り定食680円、ほっけ焼定食・刺身定食。松にぎり（生10ヶ）2,000円、水生ちらし1,500円"),
    ("札幌場外市場 公式サイト うめぇ堂・なまらうめぇ堂", U["jogai_umeedo"],
     "北11条西22-1-26 根室かに市場内、011-640-2333。7:00〜16:00、無休。根室の食材の海鮮日替丼（カニの鉄砲汁付）、三色丼など。店頭で選んだカニ・ホタテ・ホッケを焼き物・刺身に"),
    ("ippo ippo 公式Instagram（プロフィールと2026年12月2日の投稿）", U["ippo_post"],
     "市場の中の自家焙煎コーヒースタンド。Drip/Cafe Latte/Matcha Latte など。7:30-15:00、木曜休（冬期水曜は7:30-12:00、12月も毎週水曜7:30-12:00＝焙煎のため）。〜9:30 朝コーヒー。年末年始 12/31・1/1・1/2 休み。休みの日はほぼ毎回 takanna_coffee が同じ場所で間借り営業（12/31〜1/2はなし）。所在地 北11条西22丁目1-26（Googleマップ）、ラーメン店とくいちの隣。評判は Google の口コミで確認（2026-12-06）"),
    ("西11丁目 → 二十四軒 昼", q("西11丁目", "二十四軒", "2026/12/08", "12:05"), "平日12:09→12:16、12:16→12:23（7分、250円）。土曜（12/12）は12:08→12:16、12:15→12:23"),
    ("二十四軒 → 西11丁目 昼", q("二十四軒", "西11丁目", "2026/12/08", "13:35"), "平日13:40→13:47、13:47→13:54。土曜は13:39→13:46、13:46→13:53"),
    ("中島公園 → 大通 夕方", q("中島公園", "大通", "2026/12/08", "15:30"), "15:31→15:35、15:38→15:42（4分、210円）。土曜は15:38→15:41"),
    ("大通 → 二十四軒 平日の朝", q("大通", "二十四軒", "2026/12/03", "07:10"),
     "7:13→7:22（9分、250円）、7:17→7:26"),
    ("西11丁目 → バスセンター前 平日", q("西11丁目", "バスセンター前", "2026/12/03", "12:05"),
     "地下鉄東西線で2駅（大通の次）。札幌市交通局の運賃表では210円の区間"),
    ("中島公園 → 大通 平日", q("中島公園", "大通", "2026/12/03", "15:25"),
     "地下鉄南北線で2駅（すすきのの次）。210円"),
    ("すすきの → 札幌 夜", q("すすきの", "札幌", "2026/12/03", "21:30"),
     "地下鉄 すすきの21:36→さっぽろ21:40（4分、210円）。前は JR札幌駅までの乗り換え・歩きを含む21:47着を書いていたので直した（2026-12-06）"),
    ("赤れんがイルミネーション2026-2027（公式のお知らせ）", U["akarenga_illum"],
     "期間 2026年11月20日（金）〜2027年2月28日（日）。点灯時間 16:30〜22:00（期間中、日没時間等に合わせて点灯時刻を変更する場合あり）。イルミネーションの観覧は無料"),
    ("北海道庁旧本庁舎 施設案内（公式）", U["akarenga_guide"],
     "八角塔展望バルコニー 1,200円（小学生以上）。これまで非公開だった八角塔のバルコニーから街を一望できる。煉瓦造・地下1階、地上2階建て、八角塔屋付"),
]] + SOURCES_COMMON

# ───────── このマップのお知らせ ─────────
N_AKARENGA_CLOSED = notice(
    "年末年始（12月29日〜1月3日）は休館", "Closed 29 December – 3 January",
    "赤れんが庁舎は12月29日から1月3日まで休みです。1階の店舗も入れません。公式サイトには、ほかに11月15日も休館日として出ています。",
    "The Red Brick Office is closed from 29 December to 3 January, shops included. The official site also lists 15 November as a closing day.",
    U["akarenga"], start="2026-12-15", to="2027-01-03")
N_AKARENGA_ILLUM = notice(
    "赤れんがイルミネーション（11月20日〜2月28日）", "Red Brick illumination (20 November – 28 February)",
    "点灯は16:30から22:00まで（観覧は無料）。庁舎と前庭がライトアップされます。建物は21時まで開いているので、晩ごはんのあとにもう一度来るのも気持ちのよい場所です。期間中は「AKARENGA YUKIGUNI FANTASY」として庁舎の中でも催しがあります。",
    "The lights are on from 16:30 to 22:00 and free to see. The building and its front garden are both lit; the building itself stays open until 21:00, so it is a pleasant place to come back to after dinner, and there are events inside during the season.",
    U["akarenga_illum"], to="2027-02-28")
N_TOKEIDAI_NY = notice(
    "1月1日〜3日は休館（大晦日は夜も開きます）", "Closed 1–3 January (open late on New Year’s Eve)",
    "時計台の休館日は1月1日〜3日だけです。12月29日・30日は8:45〜17:10（入館17時まで）、12月31日は8:45〜20:10（入館19時半まで）に加えて、23:00から翌1:00まで無料で開きます。",
    "The Clock Tower closes only on 1–3 January. On 29 and 30 December it is open 8:45–17:10 (last entry 17:00); on 31 December 8:45–20:10 (last entry 19:30), and again free of charge from 23:00 to 1:00.",
    U["tokeidai"], start="2026-12-15", to="2027-01-03")
N_TOKEIDAI_COLD = notice(
    "中は寒いままです（冷房も強い暖房もありません）", "The inside is cold (little heating, and no air conditioning)",
    "重要文化財なので、明治時代の姿のまま使われています。暖房はありますが、真冬に快適な室温にはならないと公式サイトに書かれています。上着は着たまま見てください。コインロッカーはありません（大きな荷物は1階の事務室前に置けます）。",
    "As a designated Important Cultural Property the building is kept close to its 1878 state. There is heating, but the official site says it does not reach a comfortable temperature in midwinter, so keep your coat on. There are no lockers, though large bags can be left by the office on the ground floor.",
    U["tokeidai_guide"])
N_TV_NY = notice(
    "テレビ塔は2027年1月1日が終日休業", "The TV Tower is closed all day on 1 January 2027",
    "設備点検のため、1月1日はテレ地下グルメコートも含めて全館休業です。",
    "The whole building, the basement food court included, closes for maintenance on 1 January.",
    U["tv_price"], start="2026-12-15", to="2027-01-01")
N_MON = notice(
    "月曜と第2火曜に休む施設があります", "Some places close on Mondays, and one on the second Tuesday",
    "北海道大学総合博物館と札幌市資料館は月曜が休み（祝日のときは翌平日）。豊平館は毎月の第2火曜日が休館です（祝休日のときは直後の平日。2026年12月は8日）。赤れんが庁舎・時計台・テレビ塔は月曜も開いています。",
    "The Hokkaido University Museum and the Sapporo City Archive Museum close on Mondays (the next weekday if Monday is a holiday). Hoheikan closes on the second Tuesday of each month (8 December in 2026). The Red Brick Office, the Clock Tower and the TV Tower are open on Mondays.",
    None)
N_JOGAI_CHECK = notice(
    "店ごとに時間が違います", "Opening hours vary from shop to shop",
    "市場の公式サイトでは、6:00〜17:00・年中無休で、15時ごろから少しずつ閉まります。食堂の時間は店ごとに違い、14時ごろに閉める店もあります。お昼は13時半ごろまでに入るのが確実です。",
    "Per the market’s official site it is open 06:00–17:00 every day and starts closing from about 15:00. Each diner keeps its own hours and some close around 14:00, so for lunch get in by about 13:30.",
    U["jogai_faq"])
N_HOHEIKAN = notice(
    "毎月第2火曜日と、12月29日〜1月3日は休館", "Closed on the second Tuesday of the month and 29 December – 3 January",
    "豊平館は第2火曜日が休み（祝休日のときは直後の平日）。2026年12月は8日です。毎月第4金曜日などは20:00まで開いています（12月は25日）。中島公園そのものは、いつでも歩けます。",
    "Hoheikan closes on the second Tuesday of each month (the next weekday if that is a holiday) — 8 December in 2026. On the fourth Friday of the month and a few other days it stays open until 20:00 (25 December in December). The park itself is always open.",
    U["hoheikan"])


def spots(c):
    """c は 'late'（9:15発）か 'early'（7:00発）"""
    E = c == "early"

    S_EKI = dict(
        id="eki", name=T("札幌駅・大通（出発）", "Sapporo Station / Odori (start)"),
        kind=T("駅・地下街", "Station & underground walkway"),
        blurb=T("7:00に出発。地下鉄東西線で二十四軒へ、朝の市場へ。", "Leave at 7:00: the Tozai subway line to Nijuyonken and the morning market.") if E else
              T("9:15に出発。まずは歩いて赤れんが庁舎へ。", "Leave at 9:15 and walk to the Red Brick Office."),
        caution=T("地下鉄の始発は5時台。市電とバスはもう少し遅い", "The first subway is just after 05:00; the tram and buses start later"),
        lat=43.06846, lng=141.35076,
        body=T(
            ("札幌駅・大通・すすきののどのホテルからでも、このコースは始められます。7:00にホテルを出て、大通駅から地下鉄東西線で二十四軒（にじゅうよんけん）へ（7:13発→7:22着、250円）。\n\n"
             "札幌駅・大通・すすきのは地下街（さっぽろ地下街とチカホ）でつながっています。冬の朝は外に出ずに地下から地下鉄に乗れるので、ホテルを出るときから地下を歩くのが楽です。\n\n"
             "地下鉄・市電・市内のバスは Suica・Kitaca・PASMO・ICOCA などで乗れます。このコースで地下鉄に乗るのは3〜4回で、ほかは歩きます。"
             if E else
             "札幌駅・大通・すすきののどのホテルからでも、このコースは始められます。9:15にホテルを出れば、最初の赤れんが庁舎まで歩いて10〜20分です。この日はほとんど歩きで、地下鉄に乗るのは2〜3回です。\n\n"
             "札幌の街は碁盤の目で、「北3条西6丁目」のような住所がそのまま地図になっています。札幌駅から大通までは南へ約1km、大通からすすきのまでは約500m。この区間は地下街（さっぽろ地下街とチカホ）でつながっているので、冬や雨の日は地下を歩けます。\n\n"
             "地下鉄・市電・市内のバスは Suica・Kitaca・PASMO・ICOCA などで乗れます。地下鉄に3回以上乗る日なら1日乗車券（平日830円／土日祝520円）が得です。"),
            ("This course works from any hotel around Sapporo Station, Odori or Susukino. Leave at 7:00 and take the Tozai subway line from Odori to Nijuyonken (7:13 → 7:22, ¥250).\n\n"
             "Sapporo Station, Odori and Susukino are joined by an underground walkway. On a winter morning you can reach the subway without stepping outside, so start underground as you leave the hotel.\n\n"
             "The subway, tram and city buses all take Suica, Kitaca, PASMO, ICOCA and similar cards. You ride the subway three or four times on this course and walk the rest."
             if E else
             "This course works from any hotel around Sapporo Station, Odori or Susukino. Leave at 9:15 and the first stop, the Red Brick Office, is a 10–20 minute walk away. Most of the day is on foot, with two or three short subway rides.\n\n"
             "Sapporo is laid out on a grid, and addresses like “Kita 3 Nishi 6” are a map in themselves. It is about 1 km south from Sapporo Station to Odori and another 500 m to Susukino, all linked by an underground walkway you can use in snow or rain.\n\n"
             "The subway, tram and city buses all take Suica, Kitaca, PASMO, ICOCA and similar cards. If you ride the subway three times or more, a day pass (¥830 on weekdays, ¥520 at weekends) is cheaper.")),
        gmaps=[gm("JR札幌駅", "JR Sapporo Station", 43.06846, 141.35076, "JR札幌駅"),
               gm("大通駅", "Odori Station", 43.05990, 141.35270, "札幌市営地下鉄 大通駅")],
        links=[L_SUBWAY, L_DONICHIKA],
        notices=[N_IC, N_WINTER, N_DARK, N_MON],
        rows=[row("train", "大通 7:13 → 二十四軒 7:22（地下鉄東西線、9分・250円）。次は7:17 → 7:26", "Odori 7:13 → Nijuyonken 7:22 (Tozai line, 9 min, ¥250); next 7:17 → 7:26") if E else
              row("walk", "札幌駅から赤れんが庁舎まで歩いて約10分、大通からは約10分、すすきのからは約20分", "About 10 minutes’ walk to the Red Brick Office from Sapporo Station or Odori, about 20 from Susukino"),
              row("fee", "地下鉄 210〜380円、市電230円、地下鉄と市電の乗り継ぎ360円から", "Subway ¥210–380, tram ¥230, subway-to-tram transfer from ¥360"),
              row("fee", "地下鉄専用1日乗車券 大人830円（平日）。ドニチカキップ 大人520円（土日祝と12月29日〜1月3日、現金のみ）", "Subway 1-Day Card ¥830 (weekdays); Donichika Kippu ¥520 (weekends, holidays and 29 Dec – 3 Jan, cash only)"),
              row("pay", "Kitaca・Suica・PASMO・ICOCA などのICカードが地下鉄・市電・市内のバスで使えます", "Kitaca, Suica, PASMO, ICOCA and other IC cards work on the subway, tram and city buses")],
        tip=T("運賃と1日乗車券は札幌市交通局の公式ページ、地下鉄の時刻は乗換案内（2026年12月3日・5日のダイヤ）で確認しました。",
              "Fares and day passes from the Sapporo transport bureau’s official pages; subway times checked in a route planner for 3 and 5 December 2026."),
        time=(DEP, "7:00（朝の市場に合わせる日）", "7:00 (to catch the morning market)") if E else (DEP, "9:15（ホテルを出る時間）", "9:15 (leave your hotel)"),
        photos=W("eki"))

    # 場外市場の食堂（2026-12-06 場外市場の公式サイトの「お店の紹介」で時間と献立を確認。評判は食べログで確認し、ページには数字を書かない）
    J_MESHIYA = ("・定食めし屋：道産・国産の食材にこだわる、12席の小さな食堂。海鮮丼2,000円、朝7:00〜11:00だけの海鮮四品丼2,000円、ハーブ豚の豚丼定食1,100円、塩ラーメン900円。水曜休み。閉店は市場の公式サイトでは15:00、ほかの案内では13:00とあるので、昼に行くなら電話で（011-615-5354）。カードは使えないという案内があります。",
                 "• Teishoku Meshiya: a tiny 12-seat diner that sticks to Hokkaido and Japanese ingredients. Seafood bowl ¥2,000, a four-topping seafood bowl served only 7:00–11:00 (¥2,000), herb-fed pork bowl set ¥1,100, salt ramen ¥900. Closed Wednesdays. The market’s site says it closes at 15:00, other listings say 13:00, so phone ahead for a midday visit (011-615-5354). It is listed as not taking cards.")
    J_KIKUSUI = ("・お食事処 菊水・鮨処 菊水：日替り定食680円、ほっけ焼定食、刺身定食など、市場の食堂らしい手ごろな定食がそろいます。となりの鮨処では握り（松10貫2,000円）やちらし（1,500円から）も。公式サイトの案内では、お食事処は朝7:30から、鮨処は10:00から、閉店は14:00ごろ。水曜休み（電話 011-644-1350）。",
                 "• Kikusui (diner and sushi counter): set meals at market prices — the daily set at ¥680, grilled hokke or sashimi sets — and, next door, nigiri (ten pieces ¥2,000) and chirashi from ¥1,500. Per the market’s site the diner opens at 7:30 and the sushi counter at 10:00, closing around 14:00; closed Wednesdays (011-644-1350).")
    J_UMEEDO = ("・うめぇ堂：根室の食材を中心にした海鮮丼の店。カニ・キングサーモン・ウニ・イクラをたっぷりのせた日替丼（カニの鉄砲汁つき）がおすすめです。店先で選んだカニやホタテ、ほっけを焼いたり刺身にしたりもしてくれます。7:00〜16:00、無休（011-640-2333）。",
                "• Umeedo: seafood bowls built on produce from Nemuro. Try the daily bowl piled with crab, king salmon, sea urchin and salmon roe, served with crab miso soup. They will also grill or slice the crab, scallops or hokke you pick at the counter. 7:00–16:00, open every day (011-640-2333).")
    # 市場の中のコーヒースタンド（2026-12-06 店の公式Instagramで時間と休みを確認。評判は Google の口コミで確認し、ページには数字を書かない）
    J_IPPO = ("・ippo ippo（イッポ イッポ）：市場の中の小さなコーヒースタンド。豆を自分の店で焙煎していて、好みの味を伝えるとドリップの豆を選んでくれます。カフェラテや抹茶ラテも。ラーメン店「とくいち」の隣にあります。持ち帰りのスタンドで、店の前に椅子が少し置いてあります。7:30〜15:00、木曜休み。冬の水曜は焙煎のため12:00まで（2026年12月も毎週水曜）。12/31〜1/2は休み。9:30までは「朝コーヒー」があります。木曜は、同じ場所で別のコーヒー屋（takanna coffee）が開くことが多いです。",
              "• ippo ippo: a tiny coffee stand inside the market that roasts its own beans. Tell them how you like your coffee and they will pick a bean for your pour-over; there are café lattes and matcha lattes too. It is next to the ramen shop Tokuichi. Takeaway only, with a few chairs out front. 7:30–15:00, closed Thursdays; in winter it closes at 12:00 on Wednesdays to roast (every Wednesday in December 2026 as well). Closed 31 Dec–2 Jan. There is a “morning coffee” offer until 9:30. On Thursdays another coffee stand, takanna coffee, often opens in the same spot.")
    S_JOGAI = dict(
        id="jogai", name=T("札幌市中央卸売市場 場外市場（じょうがいしじょう）", "Sapporo Central Wholesale Market Curb Market"),
        kind=T("市場・朝ごはん", "Market & breakfast") if E else T("市場・お昼", "Market & lunch"),
        blurb=T("朝6時から。市場の食堂で海鮮丼の朝ごはん。", "Open from 06:00: a seafood bowl at a market diner to start the day.") if E else
              T("お昼は市場の食堂で。隣の中央卸売市場から仕入れる店が約60軒。", "Lunch at a market diner, among some sixty stalls stocked from the wholesale market next door."),
        caution=T("昼すぎに閉める店があります", "Some shops close in the early afternoon") if E else
                T("食堂は14〜15時ごろから閉まりはじめます", "The diners start closing around 14:00–15:00"),
        lat=43.07033, lng=141.31750,
        body=T(
            "札幌市中央卸売市場のすぐ隣に、鮮魚・青果・乾物などの店が約60軒並ぶ市場です。どの店も隣の市場から毎日仕入れていて、カニ・ウニ・イクラ・ホタテが氷の上に並びます。観光客だけでなく地元の人も買いに来る市場で、市場の中に食堂がいくつもあります。年中無休で、朝6時から17時まで（15時ごろから少しずつ閉まります）。\n\n"
            + ("二十四軒（にじゅうよんけん）駅の7番出口から歩いて8分ほど。地下鉄の出口を出て、北西へまっすぐです。食堂は朝7時ごろから開く店が多く、7:30に着けば席が選べます。\n\n"
               "朝ごはんにおすすめの食堂（市場の公式サイトで時間と献立を確かめた店）：\n" + J_MESHIYA[0] + "\n" + J_KIKUSUI[0] + "\n" + J_UMEEDO[0] + "\n\n"
               if E else
               "資料館から歩いて5分の地下鉄東西線「西11丁目」駅から、二十四軒（にじゅうよんけん）駅まで7分（平日12:09発→12:16着、土曜は12:08発、250円）。7番出口を出て北西へまっすぐ8分ほど歩き、12:25ごろに着きます。\n\n"
               "お昼におすすめの食堂（市場の公式サイトで時間と献立を確かめた店）：\n" + J_KIKUSUI[0] + "\n" + J_UMEEDO[0] + "\n" + J_MESHIYA[0] + "\n\n")
            + ("朝ごはんのあとのコーヒーは、市場の中のスタンドで：\n" if E else "食べたあとのコーヒーは、市場の中のスタンドで（13:30ごろに市場を出られるように）：\n") + J_IPPO[0] + "\n\n"
            + "食堂のメニューは、ほとんどが日本語だけです（市場の公式サイトのよくある質問）。カードが使える店と使えない店があるので、現金も用意しておきましょう。買った魚は店から国内に送ってもらえます。\n\n"
            + ("食べ終わったら、二十四軒駅から地下鉄で大通へ戻り、南北線に乗り換えて「北12条」へ。北海道大学の正門までは歩いて10分ほどです。"
               if E else
               "食べ終わったら二十四軒駅へ戻り、13:40発（土曜は13:39発）で西11丁目へ（13:47着）。狸小路の西の端（7丁目）まで歩いて7分ほどです。"),
            "About sixty shops — fishmongers, greengrocers, dried-goods sellers — right next to Sapporo’s central wholesale market, which stocks them fresh every day: crab, sea urchin, salmon roe and scallops laid out on ice. Locals shop here as well as visitors, and there are several diners inside the market. It is open every day, 06:00–17:00 (shops start closing from about 15:00).\n\n"
            + ("It is about an eight-minute walk from Exit 7 of Nijuyonken subway station: out of the exit and straight to the north-west. Most diners open around 07:00; arrive at 07:30 and you can pick your table.\n\n"
               "Diners we recommend for breakfast (hours and menus checked on the market’s official site):\n" + J_MESHIYA[1] + "\n" + J_KIKUSUI[1] + "\n" + J_UMEEDO[1] + "\n\n"
               if E else
               "From Nishi 11-chome station on the Tozai line, five minutes’ walk from the Archive Museum, it is seven minutes to Nijuyonken (weekdays 12:09 → 12:16, Saturdays 12:08; ¥250). From Exit 7 walk about eight minutes straight to the north-west and you arrive at about 12:25.\n\n"
               "Diners we recommend for lunch (hours and menus checked on the market’s official site):\n" + J_KIKUSUI[1] + "\n" + J_UMEEDO[1] + "\n" + J_MESHIYA[1] + "\n\n")
            + ("For coffee after breakfast, there is a stand inside the market:\n" if E else "For coffee after lunch, there is a stand inside the market (leave the market by about 13:30):\n") + J_IPPO[1] + "\n\n"
            + "Menus in the diners are almost all in Japanese only (the market’s own FAQ says so). Some shops take cards and some do not, so carry cash. Shops will ship what you buy anywhere in Japan.\n\n"
            + ("Afterwards, ride the subway from Nijuyonken back to Odori and change to the Namboku line for Kita 12-jo; the university’s main gate is about ten minutes’ walk from there."
               if E else
               "Afterwards walk back to Nijuyonken and take the 13:40 (Saturdays 13:39) to Nishi 11-chome (13:47). The western end of Tanukikoji (7-chome) is about seven minutes’ walk from there.")),
        gmaps=[gm("場外市場", "Curb Market", 43.07033, 141.31750, "札幌市中央卸売市場 場外市場"),
               gm("ippo ippo（コーヒー）", "ippo ippo (coffee)", 43.07051, 141.32025, "ippo ippo 札幌市中央区北11条西22丁目1-26"),
               gm("地下鉄 二十四軒駅", "Nijuyonken Station", 43.07048, 141.32851, "札幌市営地下鉄 二十四軒駅")],
        links=[link("official", "札幌場外市場 公式サイト", "Sapporo Curb Market official site (Japanese)", U["jogai_official"]),
               link("info", "お店の紹介（食堂の時間と献立）", "Shops (diners’ hours and menus; Japanese)", U["jogai_shops"]),
               link("info", "場外市場（札幌市の観光サイト）", "Curb Market (Sapporo’s official tourism site)", U["jogai"]),
               link("info", "ippo ippo（公式Instagram）", "ippo ippo (official Instagram)", U["ippo"]), L_SUBWAY],
        notices=[N_JOGAI_CHECK, N_WINTER],
        rows=[row("hours", "市場は6:00〜17:00、年中無休（15時ごろから閉めはじめる店が多い）", "Market 06:00–17:00, open every day (many shops start closing around 15:00)"),
              row("hours", "食堂：めし屋7:00〜（水曜休み）、菊水7:30〜14:00ごろ（水曜休み）、うめぇ堂7:00〜16:00（無休）", "Diners: Meshiya from 7:00 (closed Wed), Kikusui 7:30 to about 14:00 (closed Wed), Umeedo 7:00–16:00 (open daily)"),
              row("hours", "コーヒーの ippo ippo：7:30〜15:00、木曜休み（冬の水曜は12:00まで）", "ippo ippo (coffee): 7:30–15:00, closed Thursdays (closes 12:00 on winter Wednesdays)"),
              row("walk", "地下鉄東西線「二十四軒」駅から徒歩約8分", "About 8 minutes’ walk from Nijuyonken Station (Tozai line)")]
             + ([] if E else [row("train", "西11丁目 12:09 → 二十四軒 12:16（平日。土曜は12:08発）。帰りは二十四軒 13:40 → 西11丁目 13:47（土曜は13:39発）。7分・250円", "Nishi 11-chome 12:09 → Nijuyonken 12:16 (weekdays; 12:08 on Saturdays). Back: Nijuyonken 13:40 → Nishi 11-chome 13:47 (13:39 on Saturdays). 7 min, ¥250")])
             + [row("pay", "カードが使えない店があります（めし屋は現金だけの案内）", "Some shops take cash only (Meshiya is listed as cash only)")],
        tip=T("市場と食堂の時間・献立・値段は場外市場の公式サイト（お店の紹介・よくある質問）、ippo ippo の時間と休みは店の公式Instagram、地下鉄の時刻は乗換案内（2026年12月8日・12日のダイヤ）で、2026年12月6日に確認しました。めし屋の閉店時間は案内によって違います。",
              "Market and diner hours, menus and prices are from the Curb Market’s official site (shop pages and FAQ), ippo ippo’s hours from its official Instagram, and subway times from a route planner for 8 and 12 December 2026, all checked on 6 December 2026. Meshiya’s closing time differs between listings."),
        time=(VIS, "7:30〜8:40（朝ごはん）", "7:30–8:40 (breakfast)") if E else (VIS, "12:25〜13:30（お昼）", "12:25–13:30 (lunch)"),
        verified=True, photos=W("jogai"))
    S_HOKUDAI = dict(
        id="hokudai", name=T("北海道大学（ほっかいどうだいがく） 札幌キャンパス", "Hokkaido University, Sapporo campus"),
        kind=T("大学の構内・並木道", "University campus & tree-lined avenues"),
        blurb=T("札幌駅のすぐ北。ポプラ並木と、無料の総合博物館。", "Just north of Sapporo Station: the poplar avenue and a free museum."),
        caution=T("総合博物館は月曜休館（10:00〜17:00）", "The university museum is closed on Mondays (10:00–17:00)"),
        lat=43.07262, lng=141.34718,
        body=T(
            "1876年の札幌農学校から続く大学で、構内は南北に1.7kmあります。札幌駅の北口から正門まで歩いて10分ほど。だれでも歩いて入れます。\n\n"
            "見どころは、幅の広い道の両側に伸びるイチョウ並木（北13条通。10月下旬から11月上旬が黄色）と、奥のポプラ並木、そして無料の総合博物館です。博物館は1929年の理学部の建物で、恐竜のニッポノサウルスの骨格やマンモスの標本、札幌農学校以来の標本が並びます。開館は10:00〜17:00、月曜休館。\n\n"
            "冬は構内が雪原になり、並木道が雪で縁取られます。除雪された道は歩けますが、脇に入ると膝まで沈むので、道から出ないこと。\n\n"
            + ("このコースでは9:20ごろに正門。構内を北へ歩いてポプラ並木まで行き、10:00に博物館が開いたら入って、10:50ごろに南へ戻ります。クラーク博士の胸像は構内の中ほど（農学部の前）です。赤れんが庁舎までは歩いて20分ほど。"
               if E else
               "北大を選んだ日は、9:15にホテルを出て9:30ごろに正門へ。ポプラ並木まで歩いて、10:00に博物館が開いたら入り、10:50ごろに南へ。赤れんが庁舎は11:10ごろになり、時計台の10:30の巻き上げ実演には間に合いません。"),
            "The university grew out of the Sapporo Agricultural College of 1876, and its campus runs 1.7 km from north to south. The main gate is about a ten-minute walk from the north exit of Sapporo Station, and anyone may walk in.\n\n"
            "The things to see are the ginkgo avenue along Kita 13-jo (golden from late October into early November), the poplar avenue further in, and the free university museum. The museum occupies the 1929 science building and holds the skeleton of the dinosaur Nipponosaurus, mammoth material and specimens collected since the Agricultural College days. It is open 10:00–17:00 and closed on Mondays.\n\n"
            "In winter the campus turns into a snowfield with the avenues outlined in white. The cleared paths are easy to walk, but step off them and you sink to the knee, so stay on the path.\n\n"
            + ("On this course you reach the main gate at about 9:20. Walk north to the poplar avenue, go into the museum when it opens at 10:00, and head back south at around 10:50. The bust of Dr Clark stands midway along, in front of the agriculture building. The Red Brick Office is a twenty-minute walk away."
               if E else
               "If you choose the university, leave at 9:15 and reach the main gate at about 9:30. Walk to the poplar avenue, go into the museum when it opens at 10:00 and head south at about 10:50. You then reach the Red Brick Office at about 11:10, too late for the 10:30 winding of the Clock Tower.")),
        gmaps=[gm("北海道大学 正門", "Hokkaido University Main Gate", 43.07262, 141.34718, "北海道大学 正門"),
               gm("総合博物館", "Hokkaido University Museum", 43.07666, 141.34316, "北海道大学総合博物館"),
               gm("ポプラ並木", "Poplar Avenue", 43.07693, 141.33972, "北海道大学 ポプラ並木")],
        links=[link("official", "北海道大学 キャンパスガイド", "Hokkaido University campus guide", U["hokudai"]),
               link("official", "北海道大学総合博物館", "Hokkaido University Museum", U["hokudai_m"])],
        notices=[N_MON, N_WINTER],
        rows=[row("hours", "構内はいつでも歩けます。総合博物館は10:00〜17:00", "The campus is open to walk through; the museum is open 10:00–17:00"),
              row("closed", "総合博物館は月曜休館（祝日は開館し、翌平日が休館）", "The museum closes on Mondays (open on public holidays, closed the next weekday instead)"),
              row("fee", "構内・総合博物館とも無料", "Both the campus and the museum are free"),
              row("walk", "札幌駅北口から正門まで徒歩約10分。正門からポプラ並木まで徒歩約20分", "About 10 minutes from the station’s north exit to the main gate, and 20 more to the poplar avenue")],
        tip=T("総合博物館の時間と休館日、入館料は公式サイトで確認しました。イチョウ並木の色づく時期は年によって前後します。",
              "The museum’s hours, closing days and free admission are from its official site. When the ginkgo avenue turns gold varies from year to year."),
        time=(VIS, "9:20〜10:50（博物館は10:00開館）", "9:20–10:50 (the museum opens at 10:00)") if E else
             (VIS, "9:30〜10:50（選んだ日だけ。博物館は10:00開館）", "9:30–10:50 (only if chosen; the museum opens at 10:00)"),
        photos=W("hokudai"))

    S_AKARENGA = dict(
        id="akarenga", name=T("北海道庁旧本庁舎（赤れんが庁舎）", "Former Hokkaido Government Office (the Red Brick Office)"),
        kind=T("重要文化財・展示", "Important Cultural Property & exhibitions"),
        blurb=T("1888年の赤れんが。5年の改修を終えて2025年に再開館。", "An 1888 red brick building, reopened in 2025 after five years of restoration."),
        caution=T("12月29日〜1月3日と11月15日は休館", "Closed 29 Dec – 3 Jan and on 15 November"),
        lat=43.06424, lng=141.34754,
        body=T(
            "1888年（明治21年）に建った、北海道庁の最初の本庁舎。アメリカ風のネオ・バロック様式で、約250万個のれんがを積んでいます。1969年に国の重要文化財になりました。\n\n"
            "2019年から5年あまりの大規模改修に入っていて、2025年7月25日に再開館しました。中は北海道の歴史とこれからをあつかう展示に作り替えられ、八角塔（屋根の上の塔）に登る観覧（1,200円・小学生以上）も始まっています。\n\n"
            "入館料は一般300円。開館は8:45から21:00まで（最終入館20:30）で、朝いちばんでも、夜のついでにでも入れる長さです。1階の店舗だけなら無料で入れます。\n\n"
            "前庭の池に建物が映るところが、写真でよく見る眺めです。冬は雪の中に赤いれんがが立って、11月20日から2月28日まではライトアップされます。",
            "Built in 1888 as Hokkaido’s first prefectural office, in an American neo-baroque style, from some 2.5 million bricks. It was designated an Important Cultural Property in 1969.\n\n"
            "After more than five years of major restoration from 2019 it reopened on 25 July 2025, with new exhibitions on Hokkaido’s past and future and a paid tour up into the octagonal tower on the roof (¥1,200, primary school age and up).\n\n"
            "Admission is ¥300. It is open from 8:45 all the way to 21:00 (last entry 20:30), so it fits first thing in the morning or on the way back in the evening. The shops on the ground floor are free to enter.\n\n"
            "The classic view is the building reflected in the pond in the front garden. In winter the red brick stands in the snow, and from 20 November to 28 February it is floodlit."),
        gmaps=[gm("赤れんが庁舎", "Red Brick Office", 43.06424, 141.34754, "北海道庁旧本庁舎")],
        links=[link("official", "赤れんが庁舎 公式サイト", "Red Brick Office official site", U["akarenga"], U["akarenga"] + "en/"),
               link("info", "施設案内（八角塔観覧など）", "Facilities and the octagonal tower tour", U["akarenga_guide"])],
        notices=[N_AKARENGA_ILLUM, N_AKARENGA_CLOSED, N_WINTER],
        rows=[row("hours", "8:45〜21:00（最終入館20:30）", "8:45–21:00 (last entry 20:30)"),
              row("closed", "11月15日、12月29日〜1月3日", "15 November and 29 December – 3 January"),
              row("fee", "一般300円、大学生・高校生200円、中学生以下無料。1階の店舗だけなら無料", "Adults ¥300, university and high school students ¥200, junior high and younger free; the ground-floor shops are free"),
              row("fee", "八角塔観覧 1,200円（小学生以上）。12月は催行時間が変わります", "Octagonal tower tour ¥1,200 (primary school age and up); times change in December"),
              row("walk", "札幌駅から徒歩約10分、大通から徒歩約10分", "About 10 minutes’ walk from Sapporo Station or from Odori")],
        tip=T("時間・休館日・料金は公式サイトで確認しました。八角塔観覧は12月の催行時間変更のお知らせが出ているので、登りたい人は公式サイトを見てください。",
              "Hours, closing days and prices are from the official site. A notice says the octagonal tower tour runs at different times in December, so check the site if you want to go up."),
        time=(VIS, "11:10〜11:55", "11:10–11:55") if E else (VIS, "9:30〜10:15", "9:30–10:15"),
        photos=W("akarenga"))

    S_TOKEIDAI = dict(
        id="tokeidai", name=T("札幌市時計台（さっぽろしとけいだい）", "Sapporo Clock Tower"),
        kind=T("重要文化財・展示", "Important Cultural Property & exhibition"),
        blurb=T("1878年の演武場。10:30に時計を手で巻く実演。", "An 1878 drill hall; the clock is wound by hand at 10:30."),
        caution=T("1月1日〜3日は休館。中は寒いです", "Closed 1–3 January. The inside is cold"),
        lat=43.06268, lng=141.35367,
        body=T(
            "1878年（明治11年）に札幌農学校の演武場として建てられた建物で、2026年10月16日で創建148年になりました。屋根の時計は重りで動く塔時計で、いまも動いています。\n\n"
            "1日1回、10:30から時計の巻き上げの実演と説明があります。重りを人の手で巻き上げる様子を見られるのはこの時間だけです。\n\n"
            "ビルに囲まれた場所に建っているので、「思っていたより小さい」と言われます。正面からだと背景にビルが入るので、少し斜めから、または夜のライトアップで撮る人が多いです。中は2階が演武場の広間で、椅子に座って見られます。\n\n"
            "観覧料は大人350円、小中学生と高校生は無料。重要文化財なので明治時代のままに使われていて、冷房がなく、暖房も真冬は効ききれません。上着を着たまま見てください。",
            "Built in 1878 as the drill hall of the Sapporo Agricultural College, it turned 148 years old in October 2026. The clock in the roof is a weight-driven tower clock, still running.\n\n"
            "Once a day, at 10:30, a staff member winds the clock and explains how it works. That is the only time you can watch the weights being raised by hand.\n\n"
            "Hemmed in by office buildings, it strikes many visitors as smaller than expected. Straight on, the towers behind get in the frame, so most people shoot it from an angle, or at night when it is lit. Inside, the upstairs hall is the old drill hall, with chairs to sit in.\n\n"
            "Admission is ¥350 for adults and free for school students up to high school. As an Important Cultural Property it is kept as it was in Meiji times: there is no air conditioning, and the heating cannot keep up in midwinter, so keep your coat on."),
        gmaps=[gm("札幌市時計台", "Sapporo Clock Tower", 43.06268, 141.35367, "札幌市時計台")],
        links=[link("official", "札幌市時計台 公式サイト", "Sapporo Clock Tower official site", U["tokeidai"], U["tokeidai_en"]),
               link("info", "観覧案内（料金・注意）", "Visitor information (fees and notes)", U["tokeidai_guide"])],
        notices=[N_TOKEIDAI_COLD, N_TOKEIDAI_NY],
        rows=[row("hours", "8:45〜17:10（入館は17:00まで）。1日1回10:30から時計の巻き上げ実演", "8:45–17:10 (last entry 17:00); the clock is wound at 10:30, once a day"),
              row("closed", "1月1日〜3日", "1–3 January"),
              row("fee", "大人350円、大学生150円、小中学生・高校生は無料", "Adults ¥350, university students ¥150, school students up to high school free"),
              row("pay", "クレジットカード・交通系ICカード・QRコード決済が使えます", "Credit cards, transport IC cards and QR payments accepted"),
              row("walk", "赤れんが庁舎から徒歩約8分、大通公園から徒歩約5分", "About 8 minutes’ walk from the Red Brick Office, 5 from Odori Park")],
        tip=T("時間・休館日・料金は公式サイトの観覧案内で確認しました。毎月16日は札幌市民が無料です。",
              "Hours, closing days and fees are from the official visitor information page. Sapporo residents get in free on the 16th of each month."),
        time=(VIS, "12:05〜12:35", "12:05–12:35") if E else (VIS, "10:25〜11:00（10:30の実演に合わせる）", "10:25–11:00 (in time for the 10:30 winding)"),
        photos=W("tokeidai"))

    S_SHIRYOKAN = dict(
        id="shiryokan", name=T("札幌市資料館（旧札幌控訴院）", "Sapporo City Archive Museum (the former Court of Appeals)"),
        kind=T("重要文化財・無料の展示", "Important Cultural Property, free exhibition"),
        blurb=T("大通公園を西の端まで歩いた先。無料で、刑事法廷が残っています。", "At the far west end of Odori Park: free, with the old criminal courtroom kept intact."),
        caution=T("月曜休館（祝日のときは翌平日）", "Closed on Mondays (the next weekday if Monday is a holiday)"),
        lat=43.05853, lng=141.33747,
        body=T(
            "大通公園を西の端（西13丁目）まで歩いた先に建つ、1926年の軟石の建物です。もとは控訴院（いまの高等裁判所）で、国の重要文化財。中に当時の刑事法廷がそのまま残っていて、無料で見られます。法服を貸し出していて、着て座ることもできます。\n\n"
            "開館は9:00〜19:00、入館無料、月曜休館（祝日のときは翌平日）。年末年始は12月29日〜1月3日が休みです。\n\n"
            "時計台から大通公園に出て、公園の中を西へ20分ほど。噴水、花壇（夏）、雪像の会場（2月）と、丁目ごとに景色が変わります。冬は除雪された真ん中の道を歩きます。\n\n"
            "お昼は場外市場へ。資料館から歩いて5分の地下鉄東西線「西11丁目」駅から、二十四軒駅まで7分です（12:09発。土曜は12:08発）。",
            "At the far west end of Odori Park (Nishi 13-chome) stands this 1926 building of local soft stone. It was the Court of Appeals — today’s High Court — and is an Important Cultural Property. The old criminal courtroom survives inside and can be seen free of charge; judges’ robes are lent out, and you may sit in them.\n\n"
            "Open 9:00–19:00, free, closed on Mondays (the next weekday if Monday is a public holiday) and from 29 December to 3 January.\n\n"
            "From the Clock Tower, step into Odori Park and walk about twenty minutes west through it: fountains, flower beds in summer and the snow sculpture site in February change from block to block. In winter keep to the cleared path down the middle.\n\n"
            "Lunch is at the Curb Market: from Nishi 11-chome on the Tozai line, five minutes’ walk away, it is seven minutes to Nijuyonken (12:09; 12:08 on Saturdays)."),
        gmaps=[gm("札幌市資料館", "Sapporo City Archive Museum", 43.05853, 141.33747, "札幌市資料館"),
               gm("地下鉄 西11丁目駅", "Nishi 11-chome Station", 43.05872, 141.34139, "札幌市営地下鉄 西11丁目駅")],
        links=[link("official", "札幌市資料館 入館案内", "Sapporo City Archive Museum (visitor information)", U["shiryokan"])],
        notices=[N_MON],
        rows=[row("hours", "9:00〜19:00", "9:00–19:00"),
              row("closed", "月曜日（祝日にあたる場合は翌平日）、12月29日〜1月3日", "Mondays (the next weekday if Monday is a holiday) and 29 December – 3 January"),
              row("fee", "入館無料", "Free"),
              row("walk", "時計台から大通公園を西へ徒歩約20分。地下鉄東西線「西11丁目」駅から徒歩約5分", "About 20 minutes’ walk west through Odori Park from the Clock Tower; 5 minutes from Nishi 11-chome Station"),
              row("train", "西11丁目 12:09 → 二十四軒 12:16（地下鉄東西線、7分・250円。土曜は12:08発）", "Nishi 11-chome 12:09 → Nijuyonken 12:16 (Tozai line, 7 min, ¥250; 12:08 on Saturdays)")],
        tip=T("開館時間・休館日・入館無料は公式サイトの入館案内で確認しました。刑事法廷展示室の個別の見学時間は公式サイトに書かれていません。",
              "Hours, closing days and free admission are from the official visitor information. The site does not give separate hours for the courtroom room itself."),
        time=(VIS, "11:25〜12:00", "11:25–12:00"),
        photos=W("shiryokan"))

    S_NIJO = dict(
        id="nijo", name=T("二条市場（にじょういちば）", "Nijo Market"),
        kind=T("市場・お昼", "Market & lunch"),
        blurb=T("お昼はここか、狸小路。海鮮丼の食堂が並びます。", "Lunch here or in Tanukikoji: a row of seafood-bowl restaurants.") if E else
              T("街なかで海鮮丼のお昼。狸小路から徒歩1分。", "A seafood-bowl lunch in the centre of town, a minute from Tanukikoji."),
        caution=T("店によって時間が違います（だいたい7時〜17時）", "Hours vary by shop (roughly 07:00–17:00)"),
        lat=43.05694, lng=141.35736,
        body=T(
            "創成川の東側、南3条東1〜2丁目のアーケードに並ぶ市場です。明治のはじめ、石狩浜の漁師が石狩川をさかのぼってこのあたりで魚を売ったのが始まりといわれ、125年以上「札幌市民の台所」と呼ばれてきました。\n\n"
            "カニ・ウニ・イクラ・ホタテが氷の上に並び、その場で食べられる店と、海鮮丼の食堂、土産物店が軒を連ねています。公式の店舗情報では、営業時間は店によって違い、だいたい朝7時ごろから夜17時ごろまで、年中無休です。\n\n"
            "大通公園からは歩いて10分ほど、狸小路商店街の1丁目からは徒歩1分。地下鉄なら「バスセンター前」駅が近いです。\n\n"
            + ("朝に場外市場で海鮮丼を食べた日は、ここは通り抜けるだけにして、お昼は狸小路のラーメンかスープカレーにする手もあります。"
               if E else
               "お昼は12時台が混みます。少し待つのがいやなら、資料館を外して11:45に着く回り方もあります（下の「あなたのルートでは」）。値段は店によって違い、現金だけの店もあります。"),
            "A market under an arcade on the east side of Sosei River, at Minami 3-jo Higashi 1–2 chome. The story goes that fishermen from the Ishikari coast came up the river in early Meiji times and sold their catch here; for more than 125 years it has been called “Sapporo’s kitchen”.\n\n"
            "Crab, sea urchin, salmon roe and scallops lie on the ice, with stalls that will serve them on the spot, restaurants doing seafood rice bowls, and souvenir shops. The market’s own shop listing says hours vary by shop, roughly 07:00 to 17:00, open every day.\n\n"
            "It is about ten minutes’ walk from Odori Park and one minute from 1-chome of the Tanukikoji arcade; the nearest subway station is Bus Center-mae.\n\n"
            + ("If you had a seafood bowl at the Curb Market this morning, you could just walk through here and have ramen or soup curry in Tanukikoji for lunch."
               if E else
               "Noon is the busy hour. If you would rather not queue, drop the Archive Museum and arrive at about 11:45 (see “On your route” below). Prices differ from shop to shop, and some take cash only.")),
        gmaps=[gm("二条市場", "Nijo Market", 43.05694, 141.35736, "札幌二条市場")],
        links=[link("official", "札幌二条市場 公式サイト", "Nijo Market official site", U["nijo"], U["nijo_en"]),
               link("info", "店舗情報・営業時間", "Shops and hours", U["nijo_about"])],
        notices=[N_WINTER],
        rows=[row("hours", "だいたい7:00〜17:00（店によって違います）、年中無休", "Roughly 7:00–17:00 (varies by shop), open every day"),
              row("pay", "現金だけの店があります", "Some shops take cash only"),
              row("walk", "地下鉄東西線「バスセンター前」駅から徒歩約5分、狸小路1丁目から徒歩約1分", "About 5 minutes’ walk from Bus Center-mae Station, 1 minute from Tanukikoji 1-chome")],
        tip=T("営業時間と場所は公式サイトの店舗情報で確認しました。店ごとの時間と値段は公式には出ていません。",
              "The hours and location are from the market’s official shop listing. Individual shops’ hours and prices are not published officially."),
        time=(VIS, "12:50〜13:50（お昼。選んだ日だけ）", "12:50–13:50 (lunch; only if chosen)") if E else (VIS, "12:20〜13:20（お昼）", "12:20–13:20 (lunch)"),
        photos=W("nijo"))

    S_TANUKI = dict(
        id="tanukikoji", name=T("狸小路商店街（たぬきこうじしょうてんがい）", "Tanukikoji shopping arcade"),
        kind=T("アーケード商店街", "Covered shopping street"),
        blurb=T("お昼はここで。ラーメン、スープカレー、海鮮。", "Lunch here: ramen, soup curry, seafood.") if E else
              T("約900mの全蓋アーケード。雨も雪も関係なし。", "900 m of fully roofed arcade: rain and snow do not matter."),
        caution=T("店ごとに定休日が違います", "Each shop has its own closing day"),
        lat=43.05638, lng=141.35322,
        body=T(
            "明治6年（1873年）から「狸小路」と呼ばれてきた、北海道でいちばん古い商店街のひとつ。2026年で153年になりました。7ブロック・総延長約900mの全蓋（ぜんがい）アーケードに、約200軒が並びます。屋根が交差する道路の上まで続いているので、雪の日も雨の日もぬれずに歩けます。\n\n"
            + ("このコースでは、ここでお昼にします。味噌ラーメン、スープカレー（札幌で生まれた料理）、海鮮、ジンギスカンなど、たいていのものがこの一帯にあります。昼どきは混むので、12時前か13時すぎが入りやすいです。\n\n"
               if E else
               "場外市場から地下鉄で西11丁目に戻ったら、西の端の7丁目から東へ歩いて抜けます。土産物、ドラッグストア、古着、食べ物の店が並んでいて、寒い日や雪の日の「歩ける場所」としても役に立ちます。6丁目の西の角には、晩ごはんにおすすめの海鮮居酒屋「瑠玖＆魚平」（最後の番号で紹介）。東の端の1丁目を出てすぐが二条市場で、カニや干物の店を通りがかりに見ていくこともできます（だいたい17時ごろまで）。\n\n")
            + "東の端は二条市場のすぐそば、西の端は地下鉄東西線「西11丁目」駅のあたり。南へ1本入るとすすきので、中島公園までは南へ歩いて15分ほど（地下鉄なら「すすきの」から1駅）です。\n\n"
            "店ごとに定休日と時間が違います。このマップでは個別の店名は挙げていません（公式サイトで時間を確かめられた店だけを載せる方針のため）。",
            "One of Hokkaido’s oldest shopping streets, known as Tanukikoji since 1873 — 153 years old in 2026. Seven blocks, about 900 m in all, are fully roofed over, with some two hundred shops. The roof carries on over the cross streets, so you stay dry through snow and rain.\n\n"
            + ("This is where this course stops for lunch. Miso ramen, soup curry (a Sapporo invention), seafood, grilled lamb: most of it is somewhere in these blocks. It fills up at noon, so before 12:00 or after 13:00 is easier.\n\n"
               if E else
               "Back from the Curb Market by subway at Nishi 11-chome, walk it from the western end (7-chome) eastwards: souvenirs, drugstores, vintage clothing and food side by side, and on a cold or snowy day simply somewhere you can walk. On the west corner of 6-chome is Ruku & Uohei, the seafood izakaya we recommend for dinner (see the last stop). Just past 1-chome at the eastern end is Nijo Market, where you can browse the crab and dried-fish stalls on the way (until about 17:00).\n\n")
            + "The eastern end is right by Nijo Market and the western end near Nishi 11-chome subway station. One street south is Susukino, and Nakajima Park is a fifteen-minute walk further south (or one stop on the subway from Susukino).\n\n"
            "Each shop keeps its own hours and closing days. This map does not name individual restaurants here, since it only names places whose hours could be checked on an official site."),
        gmaps=[gm("狸小路3丁目", "Tanukikoji 3-chome", 43.05638, 141.35322, "狸小路商店街 3丁目"),
               gm("狸小路1丁目（二条市場側）", "Tanukikoji 1-chome (Nijo Market end)", 43.05650, 141.35700, "狸小路商店街 1丁目")],
        links=[link("official", "札幌狸小路商店街 公式サイト", "Tanukikoji shopping arcade official site", U["tanuki"]),
               link("info", "商店街の歴史", "The arcade’s history", U["tanuki"] + "about/")],
        notices=[],
        rows=[row("hours", "商店街そのものはいつでも歩けます。店の時間は店ごとに違います", "The arcade itself is always open to walk through; shop hours vary"),
              row("walk", "7ブロック・総延長約900m、約200軒。許可車両以外は24時間 車両通行禁止です", "Seven blocks, about 900 m, some 200 shops. Closed to vehicles around the clock apart from permit holders"),
              row("walk", "二条市場から徒歩約1分、大通公園から徒歩約5分、すすきのから徒歩約3分", "About 1 minute from Nijo Market, 5 from Odori Park, 3 from Susukino"),
              row("pay", "小さな店は現金だけのところがあります", "Smaller shops may take cash only")],
        tip=T("商店街の長さ・店舗数・歴史は公式サイトで確認しました。個別の店の時間は公式に一覧がないので、このマップでは店名を挙げていません。",
              "The arcade’s length, number of shops and history are from its official site. There is no official list of individual shops’ hours, so none are named here."),
        time=(VIS, "12:50〜13:50（お昼）", "12:50–13:50 (lunch)") if E else (VIS, "13:55〜14:35", "13:55–14:35"),
        photos=W("tanukikoji"))

    S_NAKAJIMA = dict(
        id="nakajima", name=T("中島公園（なかじまこうえん）と豊平館（ほうへいかん）", "Nakajima Park & Hoheikan"),
        kind=T("公園・重要文化財", "Park & Important Cultural Property"),
        blurb=T("池のある公園と、1880年の白と群青の洋館ホテル。", "A park with a pond, and an 1880 hotel in white and ultramarine."),
        caution=T("豊平館は毎月第2火曜日と12月29日〜1月3日が休館", "Hoheikan is closed on the 2nd Tuesday of the month and 29 Dec – 3 Jan"),
        lat=43.04629, lng=141.35258,
        body=T(
            "すすきのの南に広がる、池と並木の公園です。地下鉄南北線「中島公園」駅の出口がすぐ目の前で、すすきのからは1駅、歩いても15分ほど。秋は池のまわりが紅葉し、冬は雪の公園になります。\n\n"
            "公園の中に建つ豊平館は、開拓使が直営の洋風ホテルとして1880年（明治13年）に建てたもので、木造のホテルとしては国内でいちばん古い建物です。白い壁を縁どる群青色は「ウルトラマリン・ブルー」と呼ばれる色。明治・大正・昭和の3代の天皇が訪れました。もとは大通の近く（北1条西1丁目）にあり、1958年にここへ移されています。国の重要文化財。\n\n"
            "中は2階の広間とシャンデリア、天井の漆喰の飾り（紅葉や牡丹の模様）が見どころです。観覧料は一般350円、開館は9:00〜17:00（入館16:30まで）。毎月第2火曜日が休館（2026年12月は8日）で、第4金曜日などは20:00まで開いています。\n\n"
            "見終わったら、地下鉄南北線で「中島公園」から「大通」まで2駅（210円）。日の入りの前にテレビ塔へ向かいます。",
            "A park of ponds and tree-lined paths just south of Susukino. Exit Nakajima-koen station on the Namboku subway line and you are at the gate: one stop from Susukino, or about fifteen minutes on foot. The trees round the pond turn in autumn, and in winter it is a park of snow.\n\n"
            "In the park stands Hoheikan, built in 1880 by the Hokkaido Development Commission as a Western-style hotel it ran itself — the oldest surviving wooden hotel building in Japan. The blue that edges its white walls is known as ultramarine. Three emperors, of the Meiji, Taisho and Showa eras, stayed or visited here. It first stood near Odori (Kita 1 Nishi 1) and was moved here in 1958. It is an Important Cultural Property.\n\n"
            "Inside, look for the upstairs hall with its chandeliers and the plaster ceiling roses moulded with maple leaves and peonies. Admission is ¥350; it is open 9:00–17:00 (last entry 16:30), closed on the second Tuesday of each month (8 December in 2026), and open until 20:00 on the fourth Friday and a few other days.\n\n"
            "Afterwards ride the Namboku line two stops from Nakajima-koen to Odori (¥210) and head for the TV Tower before sunset."),
        gmaps=[gm("豊平館", "Hoheikan", 43.04629, 141.35258, "豊平館 札幌"),
               gm("地下鉄 中島公園駅", "Nakajima-koen Station", 43.04833, 141.35512, "札幌市営地下鉄 中島公園駅")],
        links=[link("official", "豊平館 公式サイト", "Hoheikan official site", U["hoheikan"]),
               link("official", "中島公園（公園の案内）", "Nakajima Park (park information)", U["nakajima"])],
        notices=[N_HOHEIKAN, N_WINTER],
        rows=[row("hours", "豊平館 9:00〜17:00（入館16:30まで）。第4金曜日などは20:00まで（12月は25日）", "Hoheikan 9:00–17:00 (last entry 16:30); until 20:00 on the fourth Friday and some other days (25 Dec in December)"),
              row("closed", "豊平館は毎月第2火曜日（祝休日は直後の平日）、12月29日〜1月3日", "Hoheikan: second Tuesday of each month (next weekday if a holiday), 29 Dec – 3 Jan"),
              row("fee", "豊平館 一般350円、高校生・大学生150円、中学生以下無料。公園は無料", "Hoheikan: adults ¥350, high school and university students ¥150, junior high and younger free. The park is free"),
              row("pay", "豊平館はクレジットカード・交通系IC・QRコード決済が使えます", "Hoheikan accepts credit cards, transport IC cards and QR payments"),
              row("walk", "地下鉄南北線「中島公園」駅からすぐ。すすきのから徒歩約15分", "Right by Nakajima-koen Station (Namboku line); about 15 minutes’ walk from Susukino"),
              row("train", "中島公園 → 大通（地下鉄南北線、2駅・210円）", "Nakajima-koen → Odori (Namboku line, two stops, ¥210)")],
        tip=T("豊平館の時間・休館日・料金・歴史は公式サイトで確認しました。",
              "Hoheikan’s hours, closing days, prices and history are from its official site."),
        time=(VIS, "14:35〜15:30", "14:35–15:30") if E else (VIS, "14:50〜15:35", "14:50–15:35"),
        photos=W("nakajima"))

    S_ODORI = dict(
        id="odori", name=T("大通公園（おおどおりこうえん）・さっぽろテレビ塔", "Odori Park & the Sapporo TV Tower"),
        kind=T("公園・展望台", "Park & observatory"),
        blurb=T("90mの展望台で日の入り。冬は公園のイルミネーションへ。", "Sunset from a 90 m observatory, then the park’s winter lights."),
        caution=T("テレビ塔は2027年1月1日が終日休業", "The TV Tower closes all day on 1 January 2027"),
        lat=43.06100, lng=141.35650,
        body=T(
            "1.5kmの細長い公園が、街を東西に貫いています。東の端に立つのがさっぽろテレビ塔（1957年）。展望台は地上90mで、エレベーターで60秒。9:00から22:00まで開いています（展望最終入場21:50）。入場は大人1,200円、小中学生600円。\n\n"
            "このマップでは、日の入りの少し前に上がります。12月の日の入りは16時ごろ。西へまっすぐ伸びる公園の向こうに空の色が変わっていき、街の明かりが一つずつ点いていくのを、ガラス越しに暖かいところで見られます。1月は20分ほど、2月は1時間ほど遅く着く回り方に。夏は日の入りが19時ごろなので、晩ごはんのあとに上がるほうが夜景になります。\n\n"
            "下りたら公園へ。11月20日から12月25日までは「さっぽろホワイトイルミネーション」の大通会場（16:30〜22:00）で、西2丁目には「ミュンヘン・クリスマス市 in Sapporo」（11:00〜21:00）の小屋が並びます。ホットワインのカップは中身とは別に代金がかかり、返すと戻る仕組みの店が多いです。公園の西側を南北に横切る駅前通の並木も、大通会場と同じ11月20日から光っていて、こちらは2月11日まで。赤れんが庁舎の前の北3条広場（アカプラ）は3月14日までです。2月4日〜11日は雪まつりの雪像が並びます。\n\n"
            "地下では「チカホ」（札幌駅前通地下歩行空間）が札幌駅まで、さっぽろ地下街がすすきのまで続いています。時計台との共通入場券もあります（金額は公式サイトで確かめてください）。",
            "A ribbon of park 1.5 km long cuts the city from east to west, with the Sapporo TV Tower (1957) at its eastern end. The observatory is 90 m up, 60 seconds by lift, and open 9:00–22:00 (last entry 21:50). Adults ¥1,200, school students ¥600.\n\n"
            "This map has you go up shortly before sunset, which in December is around 16:00. The sky changes colour beyond the long straight park and the city lights come on one by one, all seen from behind glass in the warm. In January arrive about 20 minutes later, in February about an hour later. In summer the sun sets around 19:00, so go up after dinner for the night view.\n\n"
            "Then step down into the park. From 20 November to 25 December it is the Odori site of the Sapporo White Illumination (16:30–22:00), and the huts of the Munich Christmas Market fill Nishi 2-chome (11:00–21:00). Mulled wine usually comes with a deposit on the cup, refunded when you bring it back. The trees along Ekimae-dori, the avenue that crosses the park’s western end on its way south from the station, are lit from the same day, 20 November, and stay lit until 11 February; Akapura, the square in front of the Red Brick Office, until 14 March. From 4 to 11 February the snow sculptures of the Snow Festival stand in the park.\n\n"
            "Underground, the Chi-Ka-Ho walkway runs to Sapporo Station and the Aurora Town arcade to Susukino. There is also a combined ticket with the Clock Tower; check the price on the official pages."),
        gmaps=[gm("さっぽろテレビ塔", "Sapporo TV Tower", 43.06100, 141.35650, "さっぽろテレビ塔"),
               gm("大通公園 西2丁目", "Odori Park, Nishi 2-chome", 43.06000, 141.35360, "大通公園 西2丁目")],
        links=[link("official", "さっぽろテレビ塔 公式サイト", "Sapporo TV Tower official site", U["tv"], U["tv"] + "en/"),
               link("info", "展望台の料金・営業時間", "Observatory fees and hours", U["tv_price"]),
               link("info", "さっぽろホワイトイルミネーション", "Sapporo White Illumination", U["illum"]),
               link("info", "さっぽろ雪まつり", "Sapporo Snow Festival", U["snowfes"])],
        notices=[N_ILLUM, N_DARK, N_SNOWFES, N_TV_NY],
        rows=[row("hours", "テレビ塔 9:00〜22:00（展望最終入場21:50）", "TV Tower 9:00–22:00 (last entry to the observatory 21:50)"),
              row("fee", "展望台 大人（高校生以上）1,200円、小中学生600円、幼児無料", "Observatory: adults (high school and up) ¥1,200, school students ¥600, pre-school free"),
              row("closed", "テレビ塔は2027年1月1日 終日休業（設備点検）", "The TV Tower is closed all day on 1 January 2027 for maintenance"),
              row("season", "ホワイトイルミネーション 大通会場は11月20日〜12月25日、16:30〜22:00。入場無料", "White Illumination, Odori site: 20 Nov – 25 Dec, 16:30–22:00, free", until="2026-12-25"),
              row("season", "ミュンヘン・クリスマス市（大通西2丁目）11月20日〜12月25日 11:00〜21:00", "Munich Christmas Market (Odori Nishi 2-chome): 20 Nov – 25 Dec, 11:00–21:00", until="2026-12-25"),
              row("season", "さっぽろ雪まつり 2027年2月4日〜11日（大通・すすきの・つどーむ）", "Sapporo Snow Festival: 4–11 February 2027 (Odori, Susukino and Tsudome)", until="2027-02-11"),
              row("walk", "地下鉄「大通」駅からすぐ。すすきのまで歩いて約10分", "Right by Odori Station; about 10 minutes’ walk to Susukino")],
        tip=T("テレビ塔の時間・料金・休業日は公式サイト、イルミネーションと雪まつりの日程は札幌市の観光サイトの公式ガイドブックと雪まつり公式サイト、日の入りは国立天文台で確認しました。",
              "The TV Tower’s hours, prices and closing day are from its official site; the illumination and Snow Festival dates from the city’s official guidebook and the festival’s own site; sunset times from the National Astronomical Observatory."),
        time=(VIS, "15:45〜17:30（日の入りとイルミネーション）", "15:45–17:30 (sunset and the illumination)") if E else
             (VIS, "15:50〜17:30（日の入りとイルミネーション）", "15:50–17:30 (sunset and the illumination)"),
        photos=W("odori"))

    S_SUSUKINO = susukino_spot(
        W("susukino"), (VIS, "17:45〜21:00（晩ごはん）", "17:45–21:00 (dinner)"),
        "大通公園から南へ歩いて10分ほど。この日の最後は、すすきので晩ごはんです。藻岩山の夜景は「円山・大倉山と藻岩山の夜景」のマップ、ジンギスカンを明治の赤れんがのビール園で食べるなら「モエレ沼公園とサッポロビール」のマップにあります。",
        "Susukino is about ten minutes’ walk south of Odori Park, and dinner here ends the day. The night view from Mt. Moiwa is on the “Maruyama, Okurayama and the Mt. Moiwa night view” map, and grilled lamb in a Meiji red-brick beer hall on the “Moerenuma Park and Sapporo Beer” map.")

    if c == "late":
        return [S_EKI, S_HOKUDAI, S_AKARENGA, S_TOKEIDAI, S_SHIRYOKAN, S_JOGAI, S_TANUKI, S_NAKAJIMA, S_ODORI, S_SUSUKINO]
    return [S_EKI, S_JOGAI, S_HOKUDAI, S_AKARENGA, S_TOKEIDAI, S_NIJO, S_TANUKI, S_NAKAJIMA, S_ODORI, S_SUSUKINO]


def build(c):
    S = spots(c)
    N = {s["id"]: i for i, s in enumerate(S, 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}

    if c == "late":
        default = ns("akarenga", "tokeidai", "shiryokan", "jogai", "tanukikoji", "nakajima", "odori")
        hints = [
            h("hokudai", {"any": ns("hokudai")},
              "北大を入れる日は、9:15に出て北大の正門へ（札幌駅北口から徒歩10分）。ポプラ並木と総合博物館（10:00開館・月曜休館）を見て、赤れんが庁舎は11:10ごろ。時計台の10:30の巻き上げ実演には間に合いません。資料館を外して、時計台のあと大通駅から地下鉄東西線で二十四軒へ行けば、場外市場のお昼は12:45ごろです。",
              "With the university, leave at 9:15 for its main gate (10 minutes from the station’s north exit). See the poplar avenue and the museum (opens 10:00, closed Mondays) and reach the Red Brick Office at about 11:10 — too late for the Clock Tower’s 10:30 winding. Drop the Archive Museum and take the Tozai line from Odori to Nijuyonken after the Clock Tower, and lunch at the Curb Market is at about 12:45."),
            h("hokudai", {"any": ns("hokudai"), "andAny": ns("shiryokan")},
              "北大と資料館の両方を入れると、場外市場に着くのが13:30ごろになり、食堂が閉まりはじめる時間にかかります。どちらか1つにするのがおすすめです。",
              "With both the university and the Archive Museum you reach the Curb Market at about 13:30, just as the diners start closing. Choose one of the two."),
            h("shiryokan", {"none": ns("shiryokan")},
              "資料館に寄らない日は、時計台のあと大通駅から地下鉄東西線で二十四軒へ（約10分）。場外市場に11:30ごろ着いて、12時台の混む前にお昼にできます。午後は狸小路と中島公園をゆっくり回れます。",
              "Without the Archive Museum, take the Tozai line from Odori to Nijuyonken after the Clock Tower (about 10 minutes). You reach the Curb Market at about 11:30, ahead of the noon crowd, and can take the afternoon in Tanukikoji and Nakajima Park slowly."),
            h("jogai", {"none": ns("jogai")},
              "場外市場に行かない日は、資料館のあと西11丁目から地下鉄東西線で2駅の「バスセンター前」へ。街なかの二条市場（だいたい7時〜17時）で海鮮丼のお昼にして、狸小路を東から西へ歩けます。",
              "Without the Curb Market, ride the Tozai line two stops from Nishi 11-chome to Bus Center-mae after the Archive Museum, have a seafood-bowl lunch at Nijo Market in the city centre (roughly 07:00–17:00), and walk Tanukikoji from east to west."),
            h("nakajima", {"none": ns("nakajima")},
              "中島公園に行かない日は、午後に1時間ほど空きます。赤れんが庁舎の八角塔観覧（1,200円）に戻るか、二条市場をゆっくり見て、16時前にテレビ塔へ。",
              "Without Nakajima Park you gain about an hour in the afternoon: go back for the Red Brick Office’s tower tour (¥1,200), or take your time in Nijo Market, and be at the TV Tower before 16:00."),
            h("odori", {"none": ns("odori")},
              "テレビ塔に上がらない日も、大通公園のイルミネーション（12月25日まで、16:30〜22:00）は歩いて見られます。山の上から夜景を見るなら「円山・大倉山と藻岩山の夜景」のマップへ。",
              "Even without the TV Tower you can walk through the Odori illumination (until 25 December, 16:30–22:00). For a night view from a mountain top, see the “Maruyama, Okurayama and Mt. Moiwa” map."),
        ]
        sections = [
            {"first": 1, "last": 5, "area": T("午前（街の真ん中から西へ）", "Morning · centre and west"),
             "title": T("赤れんが庁舎、時計台の巻き上げ実演、大通公園を資料館まで", "The Red Brick Office, the Clock Tower’s winding, and Odori Park to the Archive Museum")},
            {"first": 6, "last": 8, "area": T("お昼と午後", "Lunch & afternoon"),
             "title": T("場外市場の食堂でお昼、狸小路、中島公園と豊平館", "Lunch at a Curb Market diner, Tanukikoji, Nakajima Park and Hoheikan")},
            {"first": 9, "last": 10, "area": T("夕方と夜", "Dusk & evening"),
             "title": T("テレビ塔で日の入り、大通のイルミネーション、すすきの", "Sunset from the TV Tower, the Odori lights, and Susukino")},
        ]
        focus = {"first": 1, "last": 10}
        note = ("9〜10時発（9:15にホテルを出る）。赤れんが庁舎→時計台→大通公園を西へ→札幌市資料館→（地下鉄）場外市場でお昼→狸小路→"
                "中島公園と豊平館→テレビ塔で日の入り→すすきの。北海道大学は選んだ日だけ。2026-12-06 にお昼を二条市場から場外市場に替えた（二条市場は狸小路の中で案内）。")
    else:
        default = ns("jogai", "hokudai", "akarenga", "tokeidai", "tanukikoji", "nakajima", "odori")
        hints = [
            h("nijo", {"any": ns("nijo"), "andAny": ns("jogai")},
              "朝に場外市場、昼に二条市場だと、海鮮が2回続きます。二条市場は通り抜けるだけにして、お昼は狸小路のラーメンかスープカレーにする手もあります。",
              "The Curb Market in the morning and Nijo Market at midday means seafood twice. You could just walk through Nijo Market and have ramen or soup curry in Tanukikoji instead."),
            h("hokudai", {"none": ns("hokudai")},
              "北大に行かない日は、7:00に出る必要がありません。9:15に出る「9〜10時発」のコースのほうが向いています（上のボタンで切り替えられます）。",
              "Without the university there is no need to leave at 07:00: the 9:15 course suits you better (switch with the buttons above)."),
            h("jogai", {"none": ns("jogai")},
              "場外市場に行かない日は、北大の構内を朝8時から歩けます。雪の朝の構内は人が少なく、ポプラ並木まで静かです。博物館は10:00開館です。",
              "Without the Curb Market you can be walking the university campus from 08:00. On a snowy morning it is almost empty all the way to the poplar avenue; the museum opens at 10:00."),
            h("tokeidai", {"any": ns("tokeidai")},
              "このコースでは、時計台の10:30の巻き上げ実演は見られません。見たい人は「9〜10時発」のコースへ。",
              "This course misses the Clock Tower’s 10:30 winding. If you want to see it, switch to the 9:15 course."),
        ]
        sections = [
            {"first": 1, "last": 3, "area": T("朝（市場と北大）", "Morning · market & university"),
             "title": T("6時から開く市場で朝ごはん、雪のキャンパス", "Breakfast at a market open from 06:00, then a snowy campus")},
            {"first": 4, "last": 7, "area": T("昼（街の真ん中）", "Midday · city centre"),
             "title": T("赤れんが庁舎、時計台、狸小路でお昼", "The Red Brick Office, the Clock Tower, lunch in Tanukikoji")},
            {"first": 8, "last": 10, "area": T("午後と夜", "Afternoon & evening"),
             "title": T("中島公園と豊平館、テレビ塔で日の入り、すすきの", "Nakajima Park and Hoheikan, sunset from the TV Tower, Susukino")},
        ]
        focus = {"first": 1, "last": 10}
        note = ("朝いちばん（7:00にホテルを出る）。場外市場で朝ごはん→北海道大学→赤れんが庁舎→時計台→狸小路でお昼→"
                "中島公園と豊平館→テレビ塔で日の入り→すすきの。二条市場は選んだ日だけ。")

    data = {
        "id": "sapporo", "course": c,
        "_note": "札幌の街なかで1日（sapporo/ のページ専用。形は eizan-line.json と同じ）。" + note
                 + "写真は Wikimedia Commons（一覧は scripts/sapporo_web_photos.json）と、オーナーの写真（<id>-<番号>.jpg、2026-12-05 から）。info.checked と sources.checked は確認した日、"
                   "sources.saw はそのページで見た内容、info.verified=false は公式サイトで確認できなかった情報がある（要確認）。"
                   "このファイルは scripts/build_sapporo_data.py で作る（直接直さない）。",
        "sections": sections,
        "focus": focus,
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。出発の駅と、晩ごはんのすすきのはいつも入る。",
                 "defaultMode": "pick",
                 "picks": [N[s["id"]] for s in S if s["id"] not in ("eki", "susukino")],
                 "defaultPicks": default,
                 "auto": {str(N["eki"]): {"always": True}, str(N["susukino"]): {"always": True}},
                 "hints": hints},
        "photoBase": "../images/sapporo/", "sources": SOURCES,
        "spots": [spot(i, s, IMG) for i, s in enumerate(S, 1)],
    }
    name = {"late": "sapporo.json", "early": "sapporo-early.json"}[c]
    with open(f"{R}/data/routes/{name}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", name, [(s["no"], s["id"], len(s["photos"])) for s in data["spots"]])


if __name__ == "__main__":
    W = web_photos("sapporo_web_photos.json")
    build("late")
    build("early")
