#!/usr/bin/env python3
"""金沢 卯辰山と東山の寺院群（金沢駅のまわりのホテルから）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_kanazawa_utatsuyama_data.py   （そのあと python3 scripts/sync_kanazawa_utatsuyama.py）
- data/routes/kanazawa-utatsuyama.json … 金沢駅 → 近江町市場で朝ごはん → 金沢蓄音器館（11:00 の聴き比べ）→ 泉鏡花記念館 →
  浅野川を渡って卯辰山山麓寺院群（宇多須神社・寿経寺・観音院）→ 宝泉寺 → 卯辰山（花菖蒲園・望湖台）→ 歩いて下りて主計町と浅野川の夕暮れ →
  バスで金沢駅へ、魚がし食堂で晩ごはん
- 2026-11-29 オーナーが「卯辰山と東山の寺院群」の案を了承。寺院群と卯辰山だけでは半日なので、すぐ近くでほかのマップの主なスポットになっていない
  金沢蓄音器館と泉鏡花記念館を足して1日にした（担当の判断。ひがし茶屋街と兼六園のマップの1コースにしなかった理由は、そのマップの名前と主役が
  兼六園なので、兼六園のないコースは合わないため）
- 火曜は蓄音器館と鏡花記念館が休み（祝日なら次の平日）。寺院群・宝泉寺・卯辰山は無料で、時間の決まりは公式に書かれていない（宝泉寺の夕方は要確認）
- 卯辰山の上り下りはバスがないものとして歩く（宝泉寺から望湖台まで約1.1km、望湖台からひがし茶屋街まで約1.5km）。日が暮れる前に下りる
- 徳田秋聲記念館は、館の外観・内観の撮影と画像の利用に申請が要る（公式）ので、スポットにはせず文章だけで案内
- 写真：オーナーの写真（金沢駅・近江町市場・主計町・魚がし食堂。kanazawa-city と同じ）と Wikimedia Commons（<id>-w<n>.jpg、一覧は scripts/kanazawa_utatsuyama_web_photos.json）
- 文章は 2026-11-30 の決まり「体験の話は書かない」に合わせて中立の言い方。近江町市場・主計町・魚がし食堂の文は scripts/build_kanazawa_city_data.py の S
- 文章・料金・時刻・出典（SOURCES）はこのファイルに書いてある。直したらこのスクリプトを実行し直す（データを直接直さない）
"""
import json, os, sys, urllib.parse

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "scripts"))
import build_kanazawa_city_data as K  # noqa: E402

IMG = f"{R}/images/kanazawa-utatsuyama"
CHECKED = "2026-11-30"
DEP = ("おすすめ出発時間", "Recommended departure time")
VIS = ("おすすめ訪問時間", "Recommended visit time")
T, gm, link, row, q, notice = K.T, K.gm, K.link, K.row, K.q, K.notice


def cc(x):
    return {"file": x["file"], "credit": {"author": x["author"], "license": x["license"],
            "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(x["title"].replace(" ", "_"))}}


WEB = json.load(open(f"{R}/scripts/kanazawa_utatsuyama_web_photos.json", encoding="utf-8"))
W = lambda sid: [cc(x) for x in WEB.get(sid, [])]
own = lambda sid, n: [f"{sid}-{i}.jpg" for i in range(1, n + 1)]
PHOTOS = dict(
    eki=own("eki", 4), omicho=own("omicho", 7),
    chikuonki=W("chikuonki"), kyoka=W("kyoka"), jiin=W("jiin"), hosenji=W("hosenji"), utatsuyama=W("utatsuyama"),
    kazue=own("kazue", 10), uogashi=own("uogashi", 9),
)

D1, D2 = "2026-12-03", "2026-12-05"
KO = "https://kanazawa-kankoukyoukai.or.jp/feature/temples/kokoro/pc/detail.php?ko="
U = dict(
    chikuonki="https://www.kanazawa-museum.jp/chikuonki/", chikuonki_r="https://www.kanazawa-museum.jp/chikuonki/riyou/index.html",
    kyoka="https://www.kanazawa-museum.jp/kyoka/index2.html", kyoka_u="https://www.kanazawa-museum.jp/kyoka/usage/index.html",
    shusei="https://www.kanazawa-museum.jp/shusei/", shusei_a="https://www.kanazawa-museum.jp/shusei/access/index.html",
    kokoro="https://kanazawa-kankoukyoukai.or.jp/course/temples/kokoro/index.html",
    utasu=KO + "6", jukyoji=KO + "3", kannonin=KO + "4", hosenji=KO + "7",
    vk_temples="https://visitkanazawa.jp/en/attractions/detail_10021.html", vk_utasu="https://visitkanazawa.jp/en/attractions/detail_10018.html",
    vk_park="https://visitkanazawa.jp/en/attractions/detail_50020.html",
    nao="https://eco.mtk.nao.ac.jp/koyomi/dni/2026/s1812.html",
    city="../kanazawa-city/", touch="https://www.hokutetsu.co.jp/touch/",
)
SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("金沢蓄音器館（公式トップ）", U["chikuonki"], "蓄音器聴き比べ 毎日3回（11時・14時・16時）、約10台、約30分。自動再演ピアノ 毎週日曜 10:30・13:30・15:30。聴き比べの解説はUDトークで多言語（2026年8月から）。"
     "休館 火曜（休日なら直後の平日）、年末年始12/29〜1/3。10:00〜17:30（入館17:00まで）"),
    ("金沢蓄音器館 ご利用案内（公式）", U["chikuonki_r"], "一般310円、65歳以上210円、高校生以下無料。展示替えなどで休館することがある。バス「尾張町」「橋場町」から歩いて3分"),
    ("泉鏡花記念館 利用案内（公式）", U["kyoka_u"], "9:30〜17:00（入館16:30まで）、火曜休み（休日なら直後の平日）、12/29〜1/3、展示替期間。一般310円。共通観覧券 1日券520円。"
     "鏡花の生家跡に建つ、木造二階建と土蔵三棟を改修した建物。浅野川・主計町茶屋街・ひがし茶屋街と隣接"),
    ("泉鏡花記念館（公式トップ）", U["kyoka"], "企画展「兎絵―泉名月コレクションⅠ―」前期 2026/11/14〜2027/1/4、後期 2027/1/6〜2/21。2026/12/29〜2027/1/3 年末年始休館"),
    ("徳田秋聲記念館 アクセス（公式）", U["shusei_a"], "9:30〜17:00（受付16:30まで）、火曜定休（休日なら直後の平日）、12/29〜1/3、展示替え期間。一般310円。梅ノ橋のたもと。外観・内観の撮影と画像の借用は申請が必要"),
    ("卯辰山山麓寺院群「心の道」（金沢市公式観光サイト 金沢旅物語）", U["kokoro"], "約50の寺社。城の鬼門（北東）。1599年 宇多須神社。坂道・長い階段・迷路のような小路。芭蕉の句碑など"),
    ("宇多須神社（金沢旅物語）", U["utasu"], "初代利家の没後、卯辰八幡宮を建てて利家をまつり藩社とした。境内奥に「利常公酒湯の井戸」。境内は無料"),
    ("寿経寺（金沢旅物語）", U["jukyoji"], "安政5年（1858）、米価の高騰に苦しんだ人々が卯辰山から藩主に訴え、7人が亡くなった。その供養の「七稲地蔵尊」。境内は無料"),
    ("観音院（金沢旅物語）", U["kannonin"], "本尊は十一面観音。元和2年（1616）、三代利常の夫人（徳川秀忠の娘）の願いで造営。明治まで庶民の神事能。境内は無料（建物内は住職在宅時のみ）"),
    ("宝泉寺（金沢旅物語）", U["hosenji"], "本尊の摩利支天は初代利家の守本尊。二代利長の命で、金沢城の鬼門に当たる向山の中腹に建立。ドナルド・キーン氏も当寺からの落陽の光景を絶賛。境内は無料"),
    ("Utatsuyama Temple Area（VISIT KANAZAWA）", U["vk_temples"], "50以上の寺社。ひがし茶屋街からすぐ。最短コース2.6km・約90分で12の寺社。中を見られる寺社もある"),
    ("Utasu jinja Shrine（VISIT KANAZAWA）", U["vk_utasu"], "境内は無料。橋場町のバス停から歩いて8分"),
    ("Utatsuyama Park（VISIT KANAZAWA）", U["vk_park"], "山全体が公園。山頂（141m）の望湖台から、晴れた日は河北潟・日本海・市の中心部。夜景もおすすめ。中腹の花菖蒲園は6月中旬〜7月中旬に花菖蒲とあじさい"),
    ("橋場町→金沢駅 平日・土曜の夕方", q("橋場町/北陸鉄道バス", "金沢", D1, "17:00"), "17:08〜17:12に3本（周遊バス左回り・11錦町B線・12湯涌線）、金沢駅まで18〜25分、220円。土曜は17:00・17:08・17:11など"),
    ("日の入り（金沢）12月", U["nao"], "12/1 16:38"),
]] + [s for s in K.SOURCES if any(k in s["what"] for k in ("近江町", "魚がし", "周遊バス", "タッチ", "交通系"))]

BUS = link("info", "北鉄バスのタッチ決済", "Contactless payment on Hokutetsu buses", U["touch"])
N_NEWYEAR = notice("年末年始（12月29日〜1月3日）", "New Year (29 Dec–3 Jan)",
                   "蓄音器館・泉鏡花記念館・徳田秋聲記念館は12月29日〜1月3日が休みです（公式サイト）。",
                   "The phonograph, Izumi Kyoka and Tokuda Shusei museums close from 29 December to 3 January (official sites).",
                   start="2026-12-15", to="2027-01-03")

S = dict(
    eki=K.S["eki"], omicho=K.S["omicho"], kazue=K.S["kazue"], uogashi=K.S["uogashi"],

    chikuonki=dict(
        name=T("金沢蓄音器館（かなざわちくおんきかん）", "Kanazawa Phonograph Museum"), kind=T("蓄音器の記念館（310円）", "Phonograph museum (¥310)"),
        caution=T("火曜休み（祝日なら次の平日）。聴き比べは11時・14時・16時", "Closed Tuesdays (next weekday if a holiday). Listening sessions at 11:00, 14:00 and 16:00"),
        blurb=T("明治・大正・昭和の蓄音器が並ぶ記念館。1日3回、実際にレコードをかけて音を聴き比べます。",
                "A museum of old gramophones. Three times a day, the staff play records on them so you can hear the difference."),
        lat=36.57127, lng=136.66270,
        body=T("・「蓄音器聴き比べ」は毎日11時・14時・16時の3回。約10台の蓄音器の音色を実際に聴けます（約30分）。日曜は自動再演ピアノの演奏も（10:30・13:30・15:30）（公式サイト）。\n"
               "・聴き比べの解説は、自分のスマートフォンで多言語の自動翻訳を見られます（UDトーク、アプリのダウンロード不要。公式サイト）。\n"
               "・10:00〜17:30（入館は17:00まで）。火曜休み（祝日なら次の平日）、12月29日〜1月3日休み。展示替えで休むこともあります。一般310円、65歳以上210円、高校生以下無料（公式サイト）。\n"
               "・泉鏡花記念館・徳田秋聲記念館にも入るなら、金沢市の文化施設の共通観覧券「1DAYパスポート」（520円）がお得です（泉鏡花記念館の公式サイト）。\n"
               "・近江町市場から歩いて10分ほど。バスなら「尾張町」か「橋場町」から3分。\n"
               "・写真は Wikimedia Commons。",
               "• The listening session runs three times a day, at 11:00, 14:00 and 16:00: you hear about ten gramophones played in turn (about 30 minutes). On Sundays a player piano also performs (10:30, 13:30, 15:30) (official site).\n"
               "• The commentary can be followed as automatic translation on your own phone (UD Talk, no app to download; official site).\n"
               "• 10:00–17:30 (last entry 17:00). Closed Tuesdays (the next weekday if a holiday) and 29 Dec–3 Jan, and sometimes for exhibition changes. Adults ¥310, 65 and over ¥210, high-school age and under free (official site).\n"
               "• If you also visit the Izumi Kyoka and Tokuda Shusei museums, Kanazawa’s shared “1DAY Passport” (¥520) saves money (Izumi Kyoka museum website).\n"
               "• About 10 minutes’ walk from Omicho Market, or 3 minutes from the Owaricho or Hashibacho bus stops.\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("金沢蓄音器館", "Kanazawa Phonograph Museum", 36.57127, 136.66270, "金沢蓄音器館")],
        links=[link("official", "金沢蓄音器館", "Kanazawa Phonograph Museum (official)", U["chikuonki"], "https://www.kanazawa-museum.jp/chikuonki/english/index.html"),
               link("info", "金沢蓄音器館（ご利用案内）", "Hours and fees (Japanese)", U["chikuonki_r"])],
        rows=[row("hours", "10:00〜17:30（入館17:00まで）。聴き比べ 11:00・14:00・16:00", "10:00–17:30 (last entry 17:00). Listening sessions 11:00, 14:00, 16:00"),
              row("fee", "一般310円、65歳以上210円、高校生以下無料", "Adults ¥310; 65+ ¥210; high-school age and under free"),
              row("closed", "火曜（祝日なら次の平日）、12月29日〜1月3日", "Tuesdays (next weekday if a holiday); 29 Dec–3 Jan")],
        tip=T("時間・料金・聴き比べの時刻は金沢蓄音器館の公式サイトで確かめました。", "Hours, fees and session times from the museum’s website.")),

    kyoka=dict(
        name=T("泉鏡花記念館（いずみきょうかきねんかん）", "Izumi Kyoka Memorial Museum"), kind=T("文学館（310円）", "Literary museum (¥310)"),
        caution=T("火曜休み（祝日なら次の平日）。入館16:30まで", "Closed Tuesdays (next weekday if a holiday). Last entry 16:30"),
        blurb=T("金沢生まれの作家・泉鏡花の生家の跡に建つ記念館。古い家と土蔵を直した建物です。",
                "The memorial museum of the Kanazawa-born writer Izumi Kyoka, on the site of his birthplace, in an old house and storehouses."),
        lat=36.57144, lng=136.66313,
        body=T("・明治・大正・昭和にかけて、浪漫と幻想の小説や戯曲を書いた泉鏡花の記念館。『高野聖』『婦系図』『天守物語』などで知られます。鏡花が幼いころを過ごした生家の跡に、木造二階建てと3つの土蔵を直して建てられました（公式サイト）。\n"
               "・企画展「兎絵（うさぎえ）―泉名月コレクションⅠ―」は前期が2027年1月4日まで、後期が1月6日〜2月21日（公式サイト）。\n"
               "・9:30〜17:00（入館は16:30まで）。火曜休み（祝日なら次の平日）、12月29日〜1月3日と展示替えの期間は休み。一般310円、65歳以上210円、高校生以下無料（公式サイト）。\n"
               "・蓄音器館のすぐとなり。浅野川と主計町茶屋街もすぐそばです（公式サイト）。\n"
               "・写真は Wikimedia Commons。",
               "• The museum of Izumi Kyoka, who wrote romantic, fantastical novels and plays from the Meiji to the early Showa era, among them “The Holy Man of Mount Koya” and “The Castle Tower”. It stands on the site of the house where he grew up, in a restored two-storey wooden house and three storehouses (official site).\n"
               "• Current exhibition: rabbit pictures from the Izumi Natsuki collection, first part until 4 January 2027, second part 6 January–21 February (official site).\n"
               "• 9:30–17:00 (last entry 16:30). Closed Tuesdays (the next weekday if a holiday), 29 Dec–3 Jan and during exhibition changes. Adults ¥310, 65 and over ¥210, high-school age and under free (official site).\n"
               "• Right next to the phonograph museum, close to the Asano River and the Kazuemachi teahouse district (official site).\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("泉鏡花記念館", "Izumi Kyoka Memorial Museum", 36.57144, 136.66313, "泉鏡花記念館")],
        links=[link("official", "泉鏡花記念館（利用案内）", "Izumi Kyoka Memorial Museum (official)", U["kyoka_u"], "https://www.kanazawa-museum.jp/kyoka/english/index.html"),
               link("info", "泉鏡花記念館（公式トップ・企画展）", "Current exhibition (Japanese)", U["kyoka"])],
        rows=[row("hours", "9:30〜17:00（入館16:30まで）", "9:30–17:00 (last entry 16:30)"),
              row("fee", "一般310円、65歳以上210円、高校生以下無料", "Adults ¥310; 65+ ¥210; high-school age and under free"),
              row("closed", "火曜（祝日なら次の平日）、12月29日〜1月3日、展示替えの期間", "Tuesdays (next weekday if a holiday); 29 Dec–3 Jan; exhibition changes")],
        tip=T("時間・料金・企画展は泉鏡花記念館の公式サイトで確かめました。", "Hours, fees and the exhibition from the museum’s website.")),

    jiin=dict(
        name=T("卯辰山山麓寺院群（うたつやまさんろくじいんぐん）", "Utatsuyama temple district"), kind=T("寺と神社の町（境内は無料）", "Temple district (grounds free)"),
        blurb=T("ひがし茶屋街のすぐ裏、卯辰山のふもとに約50の寺と神社。坂と石段と細い路地が迷路のように続きます。",
                "Right behind Higashi Chaya, about 50 temples and shrines at the foot of Mt. Utatsu, linked by slopes, stone steps and maze-like lanes."),
        lat=36.57182, lng=136.66837,
        body=T("・加賀藩が、金沢城の鬼門（北東）にあたるこの山すそに寺社を集めたといわれる寺のまち。坂道や長い階段、迷路のような小路が続き、芭蕉の句碑など、金沢ゆかりの人の碑も多くあります（金沢市の公式観光サイト）。いちばん短いコースでも約2.6km・90分ほどで12の寺社を回れます（VISIT KANAZAWA）。\n"
               "・宇多須神社（うたすじんじゃ）：前田利家の没後、利家をまつった藩の神社。境内の奥に「利常公酒湯（ささゆ）の井戸」があります。\n"
               "・寿経寺（じゅきょうじ）：安政5年（1858年）、米の値上がりに苦しんだ人々が卯辰山から藩主に訴え、7人が命を落としました。その供養に、稲穂を抱いた「七稲地蔵」が建てられています。\n"
               "・観音院（かんのんいん）：本尊は十一面観音。明治のころまで、町の人が楽しむ神事能（しんじのう）が行われていた寺です。\n"
               "・どこも境内は無料で入れます。建物の中は住職がいるときだけのところが多いです（金沢市の公式観光サイト）。お参りの人のじゃまにならないように、静かに歩きます。\n"
               "・浅野川の梅ノ橋のたもとには、徳田秋聲記念館（9:30〜17:00、火曜休み、310円。公式サイト）もあります。\n"
               "・写真は Wikimedia Commons（宇多須神社、寿経寺の七稲地蔵のお堂と本堂、寺の間の路地、真成寺の石段）。",
               "• The Kaga domain is said to have gathered temples and shrines on this hillside, which lies in the unlucky north-east direction from the castle. Slopes, long stone stairways and maze-like lanes wind between them, with many memorial stones, including one with a haiku by Basho (Kanazawa city tourism site). Even the shortest course covers 12 temples and shrines in about 2.6 km and 90 minutes (VISIT KANAZAWA).\n"
               "• Utasu Shrine: built after Maeda Toshiie’s death to enshrine him as the domain’s shrine. At the back is the Sasayu well of Lord Toshitsune.\n"
               "• Jukyo-ji: in 1858, people suffering from soaring rice prices appealed to the lord from Mt. Utatsu, and seven of them died. The Jizo statues holding ears of rice were set up in their memory.\n"
               "• Kannon-in: the main image is an eleven-headed Kannon. Until the Meiji era, Noh performed as a Shinto rite here was a popular entertainment for townspeople.\n"
               "• All the grounds are free to enter; the buildings often only when the priest is in (Kanazawa city tourism site). Walk quietly, out of respect for worshippers.\n"
               "• By the Ume-no-hashi bridge over the Asano River is also the Tokuda Shusei Memorial Museum (9:30–17:00, closed Tuesdays, ¥310; official site).\n"
               "• Photos from Wikimedia Commons (Utasu Shrine, Jukyo-ji’s Jizo hall and main hall, a lane between temples, the steps of Shinjo-ji)."),
        gmaps=[gm("宇多須神社", "Utasu Shrine", 36.57305, 136.66814, "宇多須神社 金沢"),
               gm("寿経寺", "Jukyo-ji", 36.57182, 136.66837, "寿経寺 金沢"),
               gm("観音院", "Kannon-in", 36.57109, 136.66950, "観音院 金沢 東山")],
        links=[link("info", "卯辰山山麓寺院群「心の道」（金沢市公式観光サイト）", "Utatsuyama temples (Kanazawa city tourism site)", U["kokoro"], "https://kanazawa-kankoukyoukai.or.jp/course/temples/kokoro/index_en.html"),
               link("info", "卯辰山麓の寺院群（VISIT KANAZAWA）", "Utatsuyama Temple Area (VISIT KANAZAWA)", U["vk_temples"])],
        rows=[row("fee", "境内は無料", "Grounds free")],
        tip=T("寺社のことは金沢市の公式観光サイト「金沢旅物語」とVISIT KANAZAWAで確かめました。", "Temple details from the Kanazawa city tourism site and VISIT KANAZAWA.")),

    hosenji=dict(
        name=T("宝泉寺（ほうせんじ）", "Hosen-ji"), kind=T("寺（境内は無料）", "Temple (grounds free)"),
        caution=T("夕方に境内に入れる時間は要確認", "Evening access to the grounds: check first"),
        blurb=T("卯辰山の中腹の寺。浅野川とひがし茶屋街の屋根を見下ろします。",
                "A temple halfway up Mt. Utatsu, looking down over the Asano River and the roofs of Higashi Chaya."),
        lat=36.57184, lng=136.66943,
        body=T("・本尊の摩利支天（まりしてん）は前田利家の守り本尊。二代利長の命で、金沢城の鬼門にあたる山の中腹に建てられました。日本文学研究家のドナルド・キーンさんも、この寺からの夕日の景色をほめたたえたといいます（金沢市の公式観光サイト）。\n"
               "・境内は無料。建物の中はお参りの人だけです（同）。夕方に境内へ入れる時間は公式に書かれていないので、要確認です。\n"
               "・観音院から坂を上って5〜10分。\n"
               "・写真は Wikimedia Commons。",
               "• The main image, Marishiten, was Maeda Toshiie’s guardian deity. The temple was built on the hillside in the castle’s unlucky north-east direction, on the order of the second lord, Toshinaga. The scholar of Japanese literature Donald Keene is said to have praised the sunset view from here (Kanazawa city tourism site).\n"
               "• The grounds are free; the buildings are for worshippers only (same source). Evening opening hours for the grounds are not stated officially: check first.\n"
               "• 5–10 minutes uphill from Kannon-in.\n"
               "• Photos from Wikimedia Commons."),
        gmaps=[gm("宝泉寺（金沢 子来町）", "Hosen-ji (Kanazawa)", 36.57184, 136.66943, "宝泉寺 金沢 子来町")],
        links=[link("info", "宝泉寺（金沢市公式観光サイト）", "Hosen-ji (Kanazawa city tourism site, Japanese)", U["hosenji"])],
        rows=[row("fee", "境内は無料", "Grounds free")],
        tip=T("お寺のことは金沢市の公式観光サイト「金沢旅物語」で確かめました。", "From the Kanazawa city tourism site.")),

    utatsuyama=dict(
        name=T("卯辰山（うたつやま）公園と望湖台", "Utatsuyama Park and the Bokodai lookout"), kind=T("山の公園（無料）", "Hilltop park (free)"),
        caution=T("上り下りは歩き。暗くなる前に下ります", "Walk up and down; come down before dark"),
        blurb=T("山全体が公園。山頂の望湖台からは、晴れた日に金沢の町と河北潟、日本海まで見えます。",
                "The whole hill is a park. On a clear day the Bokodai lookout at the top shows the city, the Kahoku lagoon and the Sea of Japan."),
        lat=36.57109, lng=136.67810,
        body=T("・浅野川の北東の山で、山全体が公園。山頂（141m）の望湖台からは、晴れた日に河北潟と日本海、金沢の中心部を見渡せます。中腹の花菖蒲園は、6月中旬〜7月中旬に花菖蒲とあじさい（VISIT KANAZAWA）。\n"
               "・宝泉寺から望湖台までは上り坂を1kmあまり、歩いて20〜25分。帰りは望湖台からひがし茶屋街まで下り1.5kmほど、20〜25分です。\n"
               "・冬は日の入りが16時40分ごろ（金沢、12月）。山の道は暗くなるので、明るいうちに下ります。雪の日は足元に気をつけて。\n"
               "・無料。写真は Wikimedia Commons（望湖台と公園からの眺め、花菖蒲園）。",
               "• A hill north-east of the Asano River, all of it parkland. From the Bokodai lookout at the top (141 m) you can see the Kahoku lagoon, the Sea of Japan and central Kanazawa on a clear day. The iris garden halfway up has irises and hydrangeas from mid-June to mid-July (VISIT KANAZAWA).\n"
               "• From Hosen-ji to Bokodai is a little over 1 km uphill, 20–25 minutes on foot. Coming down from Bokodai to Higashi Chaya is about 1.5 km, 20–25 minutes.\n"
               "• Sunset is around 16:40 in December (Kanazawa). The hill paths get dark, so come down while it is light. Mind your footing on snowy days.\n"
               "• Free. Photos from Wikimedia Commons (views from Bokodai and the park, the iris garden)."),
        gmaps=[gm("卯辰山 望湖台", "Utatsuyama Bokodai lookout", 36.57109, 136.67810, "卯辰山 望湖台"),
               gm("卯辰山 花菖蒲園", "Utatsuyama iris garden", 36.57029, 136.67260, "卯辰山 花菖蒲園")],
        links=[link("info", "卯辰山公園（VISIT KANAZAWA）", "Utatsuyama Park (VISIT KANAZAWA)", U["vk_park"])],
        rows=[row("fee", "無料", "Free")],
        tip=T("公園のことはVISIT KANAZAWA、日の入りは国立天文台で確かめました。歩く距離は地図の道のりからの目安です。",
              "Park details from VISIT KANAZAWA; sunset from the National Astronomical Observatory. Walking distances are estimates from the map.")),
)

COURSE = dict(
    order=["eki", "omicho", "chikuonki", "kyoka", "jiin", "hosenji", "utatsuyama", "kazue", "uogashi"],
    sections=[("eki", "omicho", T("金沢駅 → 近江町市場", "Kanazawa Station → Omicho"), T("市場で朝ごはん", "Breakfast at the market")),
              ("chikuonki", "kyoka", T("尾張町", "Owaricho"), T("蓄音器と鏡花の町", "Gramophones and Izumi Kyoka")),
              ("jiin", "utatsuyama", T("卯辰山", "Mt. Utatsu"), T("寺の路地を上って、山の上へ", "Up the temple lanes to the hilltop")),
              ("kazue", "uogashi", T("夕暮れから", "Dusk and dinner"), T("浅野川の夕暮れ、晩ごはんは海鮮", "Dusk by the river, then seafood"))],
    spots=dict(
        eki=dict(pre=T("9時半ごろにホテルを出ます。近江町市場までは歩いて15分。バスなら東口7番のりばの周遊バス右回りで「武蔵ヶ辻・近江町市場」まで、220円。火曜は蓄音器館と泉鏡花記念館が休みなので、ほかの日に。",
                       "Leave the hotel around 9:30. Omicho Market is 15 minutes’ walk, or take the right-loop Loop Bus from East Exit stop 7 to Musashigatsuji / Omicho Market (¥220). The phonograph and Izumi Kyoka museums close on Tuesdays, so pick another day."),
                 time=(DEP, "9:30ごろ", "Around 9:30")),
        omicho=dict(pre=T("市場をひと回りして、10時ごろ早めの朝ごはん（ブランチ）に海鮮丼を。午後は山を歩くので、しっかり食べておきます。",
                          "Walk the market and have an early seafood-bowl brunch around 10:00: the afternoon involves a walk up the hill."),
                    time=(VIS, "9:45〜10:40", "9:45–10:40")),
        chikuonki=dict(pre=T("市場から尾張町の通りを東へ歩いて10分ほど。11:00の「聴き比べ」に合わせて入ります。",
                             "About 10 minutes’ walk east along Owaricho. Go in for the 11:00 listening session."),
                       time=(VIS, "10:50〜11:40", "10:50–11:40")),
        kyoka=dict(pre=T("蓄音器館のすぐとなり。", "Right next door."), notices=[N_NEWYEAR],
                   time=(VIS, "11:45〜12:25", "11:45–12:25")),
        jiin=dict(pre=T("暗がり坂を下りて主計町を抜け、中の橋か梅ノ橋で浅野川を渡ります。ひがし茶屋街の北の宇多須神社まで歩いて10分ほど。そこから寺の路地を、寿経寺、観音院へ。",
                        "Go down the Kuragari-zaka steps through Kazuemachi and cross the Asano River by the Naka-no-hashi or Ume-no-hashi bridge. Utasu Shrine, just north of Higashi Chaya, is about 10 minutes away. Then follow the temple lanes to Jukyo-ji and Kannon-in."),
                  time=(VIS, "12:40〜13:50", "12:40–13:50")),
        hosenji=dict(pre=T("観音院から坂を上って5〜10分。ここからの町の眺めを見てから、卯辰山へ上ります。",
                           "5–10 minutes uphill from Kannon-in. Take in the view over the town, then climb on up Mt. Utatsu."),
                     time=(VIS, "13:55〜14:15", "13:55–14:15")),
        utatsuyama=dict(pre=T("宝泉寺から花菖蒲園のあたりを通って、山頂の望湖台へ（上り20〜25分）。景色を見たら、日が傾く前に、ひがし茶屋街のほうへ下ります（20〜25分）。",
                              "From Hosen-ji, past the iris garden, up to the Bokodai lookout at the top (20–25 minutes uphill). After the view, head down towards Higashi Chaya before the light goes (20–25 minutes)."),
                        time=(VIS, "14:40〜15:20", "14:40–15:20")),
        kazue=dict(pre=T("山を下りたら、ひがし茶屋街でお茶をしてひと休み（志摩の茶室などは「金沢 ひがし茶屋街と兼六園」のマップで紹介）。日の入りのころ（12月は16時40分ごろ）に浅野川を渡って主計町へ。川に明かりが映ります。",
                         "Back down, rest over tea in Higashi Chaya (the Shima tea room and others are in the Kanazawa: teahouses & Kenrokuen map). Around sunset (about 16:40 in December) cross the Asano River to Kazuemachi as the lights come on along the water."),
                   time=(VIS, "15:45〜16:50", "15:45–16:50")),
        uogashi=dict(pre=T("「橋場町」のバス停から金沢駅まで20分ほど、220円（17時ごろは周遊バスや路線バスが数分おきに出ています。乗換案内）。駅の中のRinto店は平日16:30から夜の営業。",
                           "From the Hashibacho stop to Kanazawa Station is about 20 minutes by bus, ¥220 (around 17:00 the Loop Bus and route buses leave every few minutes; route planner). The Rinto branch in the station opens for dinner at 16:30 on weekdays."),
                     time=(VIS, "17:15〜", "From 17:15")),
    ),
)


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
    out.update(lat=b["lat"], lng=b["lng"], text=text, gmaps=b["gmaps"], links=b.get("links", [BUS]), notices=o.get("notices", []), info=info, photos=PHOTOS[sid])
    assert out["photos"], sid
    for p in out["photos"]:
        f = p if isinstance(p, str) else p["file"]
        assert os.path.exists(f"{IMG}/{f}"), f
    return out


N = {k: i for i, k in enumerate(COURSE["order"], 1)}
data = {
    "id": "kanazawa-utatsuyama", "course": "late",
    "_note": "金沢 卯辰山と東山の寺院群（金沢駅のまわりのホテルから。kanazawa-utatsuyama/ のページ専用。形は eizan-line.json と同じ）。1コース。"
             "写真はオーナーの写真（金沢駅・近江町市場・主計町・魚がし食堂）と Wikimedia Commons（一覧は scripts/kanazawa_utatsuyama_web_photos.json）。"
             "info.checked と sources.checked は確認した日、sources.saw はそのページで見た内容。このファイルは scripts/build_kanazawa_utatsuyama_data.py で作る（直接直さない）。",
    "sections": [{"first": N[a], "last": N[b], "area": area, "title": title} for a, b, area, title in COURSE["sections"]],
    "focus": {"first": N["chikuonki"], "last": N["kazue"]},
    "photoBase": "../images/kanazawa-utatsuyama/", "sources": SOURCES,
    "spots": [spot(i, k) for i, k in enumerate(COURSE["order"], 1)],
}
with open(f"{R}/data/routes/kanazawa-utatsuyama.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("wrote kanazawa-utatsuyama.json", [(s["no"], s["id"]) for s in data["spots"]])
