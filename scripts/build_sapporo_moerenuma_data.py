#!/usr/bin/env python3
"""札幌 モエレ沼公園とサッポロビール（札幌駅〜大通〜すすきののホテルから1日）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_sapporo_moerenuma_data.py   （そのあと python3 scripts/sync_sapporo_moerenuma.py）
- data/routes/sapporo-moerenuma.json … 9:15に出る。4か所
    地下鉄東豊線で環状通東→中央バス［東79］でモエレ沼公園（イサム・ノグチの公園、ガラスのピラミッド）→
    大通で味の三平（味噌ラーメン発祥の店）のお昼→サッポロファクトリー（11月〜12月25日はジャンボクリスマスツリー）→サッポロビール博物館→
    となりのサッポロビール園でジンギスカンの晩ごはん→街へ戻る
- 2026-11-29 に札幌市内を4つのマップに分けたうちの1つ（街の東と北東）。ビール博物館は sapporo の定番コースから、
  モエレ沼公園は sapporo の円山コースから移した
- 共通の部品は scripts/build_sapporo_data.py から import
- モエレ沼公園行きのバスの時刻は、公園の公式サイトの時刻表PDF（2026年4月1日改正）。乗換案内には［東69］［東79］が
  出なかったので、乗車時間は要確認（verified=false）
- 写真は Wikimedia Commons と、出発（eki）だけオーナーの写真（2026-12-05 から。並びは build_sapporo_data.py の OWN）。一覧とクレジットは scripts/sapporo_moerenuma_web_photos.json（images/sapporo-moerenuma/）
- 行っていない場所なので文章は中立に。店名は、公式サイトで時間を確かめたところ（サッポロビール園、味の三平）だけ。
  2026-12-06 オーナーの基準（地元にしかない店）で、お昼をサッポロファクトリー（モールの中）から大通の味の三平に替えた
"""
import json
from build_sapporo_data import (R, CHECKED, DEP, VIS, T, gm, link, row, notice, q, web_photos, spot,
                                SOURCES_COMMON, N_WINTER, N_DARK, N_IC, N_ILLUM, L_SUBWAY, L_DONICHIKA)

ID = "sapporo-moerenuma"
IMG = f"{R}/images/{ID}"
W = web_photos("sapporo_moerenuma_web_photos.json")

U = dict(
    moere="https://moerenumapark.jp/",
    moere_access="https://moerenumapark.jp/access/",
    moere_bus="https://moerenumapark.jp/pdf/bus_time.pdf",
    moere_rest="https://moerenumapark.jp/restaurant_shop/",
    factory="https://sapporofactory.jp/",
    factory_hours="https://sapporofactory.jp/service/",
    sanpei="http://www.ajino-sanpei.com/", sanpei_menu="http://www.ajino-sanpei.com/01.html", sanpei_news="http://www.ajino-sanpei.com/?page_id=37/",
    sanpei_travel="https://www.sapporo.travel/gourmet/shop/shop_130-2/",
    factory_tree="https://sapporofactory.jp/event/detail/679",
    factory_renga="https://sapporofactory.jp/information/detail/3",
    beer="https://www.sapporobeer.jp/brewery/s_museum/",
    beer_guide="https://www.sapporobeer.jp/brewery/s_museum/kengaku/",
    beer_access="https://www.sapporobeer.jp/brewery/s_museum/access/",
    beer_en="https://www.sapporobeer.jp/english/",
    beerpark="https://www.sapporo-bier-garten.jp/",
)

SOURCES = [dict(what=a, url=b, saw=c, checked=CHECKED) for a, b, c in [
    ("味の三平 公式サイト（お知らせ）", U["sanpei_news"], "2026-11-30：12月は毎週月曜と第2・第4火曜が休み（7・8日、21・22日は連休）、12/31〜1/4休み、12/30は16時ごろ閉店。営業時間は11:00〜15:30、17:00〜18:20（2026年10月のお知らせ）。9月から味噌・醤油・塩ラーメン・鉄火麺は1,200円"),
    ("味の三平 公式サイト（お品書き）", U["sanpei_menu"], "札幌市中央区南1条西3丁目 大丸藤井セントラルビル4F、011-231-0377。お品書きの値段は値上げ前（1,000円）のまま"),
    ("味の三平（札幌観光協会 ようこそさっぽろ）", U["sanpei_travel"], "みそラーメン発祥の店。11:00〜15:30、17:00〜18:20。月曜日、第2・第4火曜日休み（時期によって不定休）。地下鉄大通駅徒歩5分"),
    ("環状通東 → 大通 平日", q("環状通東", "大通", "2026/12/08", "12:35"), "12:40→12:48（東豊線 福住行、8分、250円）"),
    ("モエレ沼公園 各施設の営業時間（トップページ）", U["moere"],
     "モエレ沼公園 7:00〜22:00 無休（園内各施設は定休日あり）。東口ゲート 7:00〜22:00（入園は21:00まで）、西口ゲート・南口ゲート 7:00〜19:00。ガラスのピラミッド 9:00〜17:00、休館日 毎週月曜日。ウィンタースポーツ用品レンタル 2027年1月5日〜3月7日 10:00〜16:00 毎週月曜休。海の噴水は2026年度の運転は終了。11月4日より冬季営業期間。2026年12月19日・20日「モエレのホワイトクリスマス2026」"),
    ("モエレ沼公園 アクセス", U["moere_access"],
     "札幌市街地からは地下鉄とバスを乗り継ぐ。例）さっぽろ駅→環状通東駅→バス停「モエレ沼公園東口」。地下鉄東豊線「環状通東駅」から中央バス【東69】「あいの里教育大駅」行き、【東69｜東79】「中沼小学校通」行きで「モエレ沼公園東口」下車。期間限定バス【ビ68】（サッポロビール博物館発）・【東6】・【麻26】は2026年4月25日〜11月3日の土日祝（7月27日〜8月20日は毎日）。バス停「モエレ沼公園東口」からガラスのピラミッドまで徒歩15分"),
    ("モエレ沼公園行きバス時刻表（公式PDF、2026年4月1日改正）", U["moere_bus"],
     "環状通東駅から：平日 東69 9:25・10:20、東79 10:00・11:00（毎時00分、16〜18時は00・30分）。土日祝 東69 9:20・10:20（毎時20分）、東79 9:00・10:00（毎時00分）。モエレ沼公園東口から環状通東駅へ：平日 東69 10:34・11:34・12:34・13:34・14:54・15:54…、東79 毎時14分（8〜18時）。土日祝 東69 毎時34〜35分、東79 毎時14分（8〜17時）。平日の東61（ビ61）は一部が環状通東駅経由サッポロビール博物館行き（モエレ沼公園西口発）。乗車時間は書かれていない"),
    ("モエレ沼公園 レストラン＆ショップ", U["moere_rest"],
     "レストラン ランファン・キ・レーヴは4月1日〜11月初旬の営業で冬季は休業（要予約）。テイクアウトショップ パニエは冬季 2026年1月中旬から3月22日の土日祝だけ（冬季は平日定休）、11:00〜17:00。ガラスのピラミッドのショップはピラミッドと同じ時間"),
    ("サッポロファクトリー 営業時間のご案内", U["factory_hours"],
     "ショッピング 10:00〜20:00、レストラン 11:00〜22:00。一部営業時間が異なる店舗あり"),
    ("サッポロファクトリー ジャンボクリスマスツリー（イベント）", U["factory_tree"],
     "11月3日（火・祝）〜12月25日（金）、アトリウム。開業年の1993年から毎年設置し、今年で34回目。広尾サンタランドから寄贈の高さ約15メートルのトドマツに約5万個のLEDと約1,500個のオーナメント。16時〜22時の毎時00分から約5分間、音楽と光のショータイム"),
    ("サッポロファクトリー レンガ館休館について", U["factory_renga"],
     "2021年10月より耐震工事のため休館しているレンガ館は、オープン時期が未定"),
    ("サッポロビール博物館 公式トップページ", U["beer"],
     "日本で最も歴史のあるビール博物館。1876年の北海道開拓事業から受け継がれるサッポロビールの歴史。サッポロビール博物館とサッポロビール園開拓使館は、明治時代の貴重な建造物として北海道遺産に指定"),
    ("モエレ沼公園について（公式）", "https://moerenumapark.jp/about/",
     "1982（昭和57）年に着工し、2005（平成17）年にグランドオープン。基本設計はイサム・ノグチ、「全体をひとつの彫刻作品とする」というコンセプト。ゴミ処理場の跡地を公園化。ガラスのピラミッドに雪を使った冷房システム"),
    ("サッポロビール博物館 利用案内（自由見学・ガイドツアー）", U["beer_guide"],
     "自由見学：全営業日 11:00〜18:00（最終入館17:30）。所要15〜30分（音声ガイド利用で15〜40分）。見学後のTasting Hall（有料試飲）の利用は最大30分。料金 大人1,000円、中学生〜20歳未満500円、小学生以下無料（道民割 700円／200円）。予約なしで入れる。音声ガイドは日本語・英語・韓国語・中国語（繁体字／簡体字）。順路は3階→2階→1階の一方通行。試飲付きガイドツアー：所要約55分、月曜休止（月曜が祝日の場合は実施し翌火曜が休止）、初回11:30スタート、WEB予約は当日朝9:30まで、ツアーガイドは日本語のみ。料金 大人2,000円（入館料・試飲2杯付き）"),
    ("サッポロビール博物館 アクセス", U["beer_access"],
     "JR函館本線「苗穂駅」北口から徒歩約8分。札幌市営地下鉄東豊線「東区役所前駅」4番出口から徒歩約10分。北海道中央バス［188］サッポロビール園・アリオ線＜直行便＞札幌駅北口2番のりば→「サッポロビール園」下車すぐ。北海道中央バス［環88］サッポロビール園・ファクトリー線（札幌駅南口〜大通公園〜サッポロビール園）"),
    ("サッポロビール園 公式サイト", U["beerpark"],
     "サッポロビール園総合予約センター TEL 0570-098-346。営業時間 11:30〜21:00（L.O.20:40）。定休日 12月31日。ポプラ館は内装リニューアル工事のため2026年10月25日〜2027年1月中旬頃 一時休館。開拓使館は生ビールとジンギスカンのビヤホール。2026年度のビアガーデン営業は終了"),
    ("大通 → 環状通東 平日", q("大通", "環状通東", "2026/12/03", "09:30"),
     "9:32→9:40（地下鉄東豊線、8分、250円）、9:39→9:47、9:46→9:54"),
    ("環状通東 → バスセンター前 平日", q("環状通東", "バスセンター前", "2026/12/03", "12:30"),
     "12:33→12:54（東豊線で大通、東西線に乗り換え、21分、250円）、12:40→13:01、12:48→13:08"),
    ("サッポロファクトリー → サッポロビール園 土曜", q("サッポロファクトリー", "サッポロビール園", "2026/12/05", "14:20"),
     "14:49→15:03（サッポロファクトリーのバス停14:53発、中央バス循環88、240円）。地下鉄なら14:25→15:01（大通で乗り換え、東区役所前から歩く、210円）"),
    ("サッポロビール園 → 札幌 平日・土曜の夜", q("サッポロビール園", "札幌", "2026/12/03", "19:00"),
     "19:09発→札幌駅北口19:24（中央バス188、240円）。平日は19:02発の東19もある"),
]] + SOURCES_COMMON

N_MOERE_BUS = notice(
    "バスは1時間に1〜2本。帰りの時刻を先に見ておく", "Buses run once or twice an hour: check the return times first",
    "地下鉄東豊線「環状通東」駅から、中央バス［東79］「中沼小学校通」行きが毎時00分、［東69］が平日は毎時20分ごろ（土日祝も20分）に出ます。この日は10:00の［東79］に乗ります（平日・土日祝とも）。降りるのは「モエレ沼公園東口」。\n\n"
    "帰りは「モエレ沼公園東口」から、［東79］が毎時14分、［東69］が毎時34分ごろ。12:14の［東79］で環状通東へ戻ります。公園の公式サイトに時刻表のPDF（2026年4月1日改正）があります。乗車時間は時刻表に書かれていません（要確認）。",
    "From Kanjo-dori-higashi Station on the Toho subway line, Chuo Bus route 79 (for Nakanuma Shogakko-dori) leaves on the hour and route 69 at around twenty past. This day takes the 10:00 route 79 (weekdays and weekends alike) to the “Moerenuma-koen Higashiguchi” (East Gate) stop.\n\n"
    "Coming back from the East Gate stop, route 79 leaves at 14 minutes past each hour and route 69 at about 34 past; this day takes the 12:14 route 79 back to Kanjo-dori-higashi. The park’s website has the timetable as a PDF (revised 1 April 2026). It does not give the journey time, so allow some leeway.",
    U["moere_bus"])
N_MOERE_WINTER = notice(
    "冬はレストランが休み。月曜はピラミッドが休館", "No restaurant in winter, and the Pyramid is shut on Mondays",
    "ガラスのピラミッドは9:00〜17:00、毎週月曜日が休館です。中のレストランは11月初旬から冬は休業で、テイクアウトの「パニエ」が開くのも1月中旬〜3月22日の土日祝だけ。お昼は次のサッポロファクトリーでとります。「海の噴水」は冬は動きません。\n\n"
    "冬は一面の雪原で、2027年1月5日〜3月7日はそりなど冬の遊び道具を借りられます（10:00〜16:00、月曜休）。バス停からピラミッドまで雪の上を15分歩くので、溝のある靴で。",
    "The Glass Pyramid is open 9:00–17:00 and closed on Mondays. The restaurant inside closes from early November through the winter, and the take-away counter “Panier” opens only at weekends and holidays from mid-January to 22 March, so lunch is at Sapporo Factory, the next stop. The Sea Fountain does not run in winter.\n\n"
    "In winter the park is one big snowfield; from 5 January to 7 March 2027 you can borrow sledges and other winter gear (10:00–16:00, closed Mondays). It is a fifteen-minute walk on snow from the bus stop to the Pyramid, so wear shoes with a good tread.",
    U["moere"], start="2026-11-04", to="2027-03-31")
N_FACTORY_TREE = notice(
    "ジャンボクリスマスツリー（11月3日〜12月25日）", "The giant Christmas tree (3 November – 25 December)",
    "ガラス屋根のアトリウムに、高さ約15mのトドマツのツリー。約5万個のLEDで飾られ、16時から22時まで毎時00分に約5分間、音楽と光のショーがあります。開業の1993年から毎年立てられていて、2026年で34回目です。",
    "A real Sakhalin fir about 15 m tall stands under the glass roof of the atrium, hung with some 50,000 LEDs. Every hour on the hour from 16:00 to 22:00 there is a five-minute show of music and light. It has gone up every year since the mall opened in 1993; 2026 is the 34th.",
    U["factory_tree"], to="2026-12-25")
N_FACTORY_RENGA = notice(
    "赤れんがの「レンガ館」は休館中", "The red-brick “Renga-kan” building is closed",
    "サッポロファクトリーのレンガ館は、2021年10月から耐震工事で休館していて、再開の時期は決まっていません（公式のお知らせ）。外から建物を見ることはできます。",
    "The Renga-kan, the red-brick building at Sapporo Factory, has been closed for earthquake-proofing work since October 2021, and no reopening date has been set (official notice). You can still see it from outside.",
    U["factory_renga"])
N_BEER_TOUR = notice(
    "ガイドツアーは予約が必要で、月曜は休みです", "The guided tour needs a booking and does not run on Mondays",
    "試飲付きガイドツアー（約55分、大人2,000円・入館料と試飲2杯つき）は、公式のチケットサイトで予約します。当日のWEB予約は朝9:30まで。月曜は休止（月曜が祝日のときは実施し、翌火曜が休止）。ガイドの案内は日本語だけです。\n\n"
    "予約なしの「自由見学」（大人1,000円）には、日本語・英語・韓国語・中国語のスマートフォン用の音声ガイドがあります。英語で見たい人はこちらです。",
    "The tasting tour (about 55 minutes, ¥2,000 including admission and two beers) is booked through the official ticket site, up to 9:30 on the morning of the visit. It does not run on Mondays (if Monday is a public holiday it runs and the Tuesday is skipped), and the guiding is in Japanese only.\n\n"
    "The self-guided visit (¥1,000, no booking) comes with a smartphone audio guide in Japanese, English, Korean and Chinese, which is the better choice if you want it in English.",
    U["beer_guide"])
N_BEERPARK = notice(
    "サッポロビール園は予約がおすすめ。ポプラ館は1月中旬まで休館", "Book the Beer Garten; the Poplar Hall is closed until mid-January",
    "サッポロビール園は11:30〜21:00（ラストオーダー20:40）、12月31日が休み。夕方からは混むので、予約センター（0570-098-346）か公式サイトから予約しておくと安心です。建物のうち「ポプラ館」は内装工事で2027年1月中旬ごろまで休館しています（ほかの館は営業）。",
    "The Sapporo Beer Garten is open 11:30–21:00 (last orders 20:40) and closed on 31 December. It gets busy from late afternoon, so book through the reservation centre (0570-098-346) or the official website. One of its halls, the Poplar Hall, is closed for renovation until around mid-January 2027; the others are open.",
    U["beerpark"], to="2027-01-31")


def spots():
    S_EKI = dict(
        id="eki", name=T("札幌駅・大通（出発）", "Sapporo Station / Odori (start)"),
        kind=T("駅・地下鉄", "Station & subway"),
        blurb=T("9:15に出発。地下鉄東豊線で環状通東へ。", "Leave at 9:15 on the Toho subway line for Kanjo-dori-higashi."),
        caution=T("モエレ沼公園行きのバスは1時間に1〜2本", "Buses to Moerenuma run once or twice an hour"),
        lat=43.05990, lng=141.35270,
        body=T(
            "札幌駅・大通・すすきののどのホテルからでも始められます。9:15にホテルを出て、地下鉄東豊線の栄町行きで「環状通東（かんじょうどおりひがし）」へ（大通9:32発→9:40着、8分・250円。さっぽろ駅からも同じ電車）。駅の上のバスターミナルから、10:00の中央バス［東79］でモエレ沼公園へ向かいます。\n\n"
            "この日は街の東と北東を回ります。午前はイサム・ノグチが設計した公園、午後はガラス屋根のショッピングモールと、明治の赤れんがのビール博物館。晩ごはんは、となりのビール園でジンギスカンです。\n\n"
            "地下鉄・バスは Suica・Kitaca・PASMO・ICOCA などで乗れます。バスに地下鉄の1日乗車券は使えないので、この日はICカードのままがおすすめです。",
            "This works from any hotel around Sapporo Station, Odori or Susukino. Leave at 9:15 and take the Toho subway line towards Sakaemachi to Kanjo-dori-higashi (Odori 9:32 → 9:40, 8 minutes, ¥250; the same train calls at Sapporo). From the bus terminal above the station, the 10:00 Chuo Bus route 79 goes to Moerenuma Park.\n\n"
            "Today covers the east and north-east of the city: in the morning a park designed by Isamu Noguchi, in the afternoon a glass-roofed shopping mall and the Meiji-era red-brick beer museum, and for dinner grilled lamb at the beer hall next door.\n\n"
            "The subway and buses take Suica, Kitaca, PASMO, ICOCA and similar cards. The subway day pass does not cover buses, so an IC card is the easier choice today."),
        gmaps=[gm("大通駅", "Odori Station", 43.05990, 141.35270, "札幌市営地下鉄 大通駅"),
               gm("地下鉄 環状通東駅", "Kanjo-dori-higashi Station", 43.08240, 141.37460, "札幌市営地下鉄 環状通東駅")],
        links=[L_SUBWAY, L_DONICHIKA, link("timetable", "モエレ沼公園行きバス時刻表（PDF）", "Bus timetable to Moerenuma Park (PDF)", U["moere_bus"])],
        notices=[N_IC, N_MOERE_BUS, N_WINTER, N_DARK],
        rows=[row("train", "大通 9:32 → 環状通東 9:40（地下鉄東豊線、8分・250円）。9:39・9:46発も", "Odori 9:32 → Kanjo-dori-higashi 9:40 (Toho line, 8 min, ¥250); also 9:39 and 9:46"),
              row("bus", "環状通東駅 10:00 → モエレ沼公園東口（中央バス［東79］、平日・土日祝とも）", "Kanjo-dori-higashi 10:00 → Moerenuma Park East Gate (Chuo Bus route 79, every day)"),
              row("pay", "Kitaca・Suica・PASMO・ICOCA などのICカードが地下鉄・市内のバスで使えます", "Kitaca, Suica, PASMO, ICOCA and other IC cards work on the subway and city buses")],
        tip=T("地下鉄の時刻は乗換案内（2026年12月3日）、バスの時刻はモエレ沼公園の公式サイトの時刻表PDF（2026年4月1日改正）で確認しました。バスの乗車時間は公式に出ていません。",
              "Subway times are from a route planner for 3 December 2026; bus times from the timetable PDF on Moerenuma Park’s official site (revised 1 April 2026), which does not give journey times."),
        time=(DEP, "9:15（ホテルを出る時間）", "9:15 (leave your hotel)"),
        photos=W("eki"))

    S_MOERE = dict(
        id="moerenuma", name=T("モエレ沼（もえれぬま）公園", "Moerenuma Park"),
        kind=T("公園・ガラスのピラミッド", "Park & the Glass Pyramid"),
        blurb=T("イサム・ノグチが設計した、公園全体が一つの彫刻。", "Isamu Noguchi’s park, designed as one single sculpture."),
        caution=T("ガラスのピラミッドは月曜休館。冬はレストランが休み", "The Glass Pyramid closes on Mondays; no restaurant in winter"),
        lat=43.12255, lng=141.43072,
        body=T(
            "彫刻家イサム・ノグチが「公園全体を一つの彫刻作品に」と設計した、札幌の北東にある大きな公園です。ゴミ処理場の跡地を公園にしたもので、1982年に工事が始まり、2005年にグランドオープンしました。\n\n"
            "ガラスのピラミッド「HIDAMARI」（9:00〜17:00、月曜休館）、人工の山「モエレ山」（標高62m）、「海の噴水」、三角形のプレイマウンテンなどが広い敷地に置かれています。ピラミッドの中は暖かく、ノグチの作品の展示とショップがあります。\n\n"
            "冬は一面の雪原になり、幾何学の形が雪で浮かび上がります。2027年1月5日〜3月7日は、そりなど冬の遊び道具を借りられます（10:00〜16:00、月曜休）。夏は噴水と、浅い水辺「モエレビーチ」がある公園です。\n\n"
            "10:00の［東79］で「モエレ沼公園東口」に着いたら、ピラミッドまで歩いて15分。帰りは12:14の［東79］で環状通東へ戻ります。冬はレストランが休みなので、お昼は街へ戻って、乗り換えの大通で。",
            "A large park in the north-east of Sapporo, designed by the sculptor Isamu Noguchi on the principle that the whole park would be a single sculpture. Built over a former waste site, it was begun in 1982 and fully opened in 2005.\n\n"
            "Spread across the grounds are the Glass Pyramid “Hidamari” (9:00–17:00, closed Mondays), the man-made hill Moere-yama (62 m), the Sea Fountain and the triangular Play Mountain. The Pyramid is warm inside, with an exhibition on Noguchi and a shop.\n\n"
            "In winter it becomes one big snowfield, the geometry picked out in white; from 5 January to 7 March 2027 you can borrow sledges and other winter gear (10:00–16:00, closed Mondays). In summer there are the fountain and the shallow paddling area, Moere Beach.\n\n"
            "From the East Gate stop it is a fifteen-minute walk to the Pyramid. Head back on the 12:14 route 79 to Kanjo-dori-higashi. The restaurant is closed in winter, so lunch is back in town, at Odori, where you change trains."),
        gmaps=[gm("ガラスのピラミッド", "Glass Pyramid", 43.12255, 141.43072, "モエレ沼公園 ガラスのピラミッド"),
               gm("モエレ山", "Moere-yama", 43.12210, 141.42603, "モエレ山"),
               gm("バス停 モエレ沼公園東口", "Moerenuma-koen Higashiguchi bus stop", 43.11654, 141.43206, "モエレ沼公園東口 バス停")],
        links=[link("official", "モエレ沼公園 公式サイト", "Moerenuma Park official site", U["moere"]),
               link("info", "アクセス", "Getting there", U["moere_access"]),
               link("timetable", "バス時刻表（PDF）", "Bus timetable (PDF)", U["moere_bus"])],
        notices=[N_MOERE_WINTER, N_MOERE_BUS, N_WINTER],
        rows=[row("hours", "公園 7:00〜22:00（東口ゲートからの入園は21:00まで）。ガラスのピラミッド 9:00〜17:00", "Park 7:00–22:00 (last entry through the East Gate 21:00); Glass Pyramid 9:00–17:00"),
              row("closed", "ガラスのピラミッドは毎週月曜日休館", "The Glass Pyramid is closed on Mondays"),
              row("fee", "公式サイトに入園料・入館料の記載はありません（公園もピラミッドも料金なしで入れます）", "The official site lists no admission charge for either the park or the Pyramid"),
              row("bus", "帰り：モエレ沼公園東口 12:14 → 環状通東駅（中央バス［東79］。毎時14分、［東69］は毎時34分ごろ）", "Back: East Gate 12:14 → Kanjo-dori-higashi (route 79, at 14 past each hour; route 69 at about 34 past)"),
              row("walk", "バス停「モエレ沼公園東口」からガラスのピラミッドまで徒歩約15分", "About 15 minutes’ walk from the East Gate bus stop to the Glass Pyramid"),
              row("season", "そりなどのレンタル 2027年1月5日〜3月7日 10:00〜16:00（月曜休）。海の噴水は冬は止まります", "Sledge and winter-gear rental 5 Jan – 7 Mar 2027, 10:00–16:00 (closed Mon); the Sea Fountain stops in winter", until="2027-03-07")],
        tip=T("公園と各施設の時間・休館日・冬の営業、バスの時刻は公式サイトとその時刻表PDF（2026年4月1日改正）で確認しました。バスの乗車時間は公式に書かれていないので、到着の時刻は目安です（要確認）。",
              "The park’s and the buildings’ hours, closing days, winter arrangements and the bus times are from the official site and its timetable PDF (revised 1 April 2026). The PDF does not give journey times, so the arrival time here is approximate (please check)."),
        time=(VIS, "10:30ごろ〜12:10（バスの乗車時間は要確認）", "about 10:30–12:10 (bus journey time to be checked)"),
        verified=False, photos=W("moerenuma"))

    S_FACTORY = dict(
        id="factory", name=T("サッポロファクトリー", "Sapporo Factory"),
        kind=T("お昼は大通で・アトリウムとツリー", "Lunch in Odori, then the atrium"),
        blurb=T("お昼は乗り換えの大通で、味噌ラーメン発祥の「味の三平」へ。そのあとガラス屋根のアトリウムと、冬は15mのツリー。", "Lunch in Odori at Aji no Sanpei, where miso ramen began; then the glass-roofed atrium and, in winter, a 15 m tree."),
        caution=T("赤れんがの「レンガ館」は休館中", "The red-brick Renga-kan is closed"),
        lat=43.06417, lng=141.36205,
        body=T(
            "お昼は、モエレ沼公園から戻る途中、乗り換えの大通で。環状通東12:40発の地下鉄東豊線で大通12:48着（250円）。そこから歩いて5分、大丸藤井セントラルビルの4階にある「味の三平（あじのさんぺい）」は、札幌の味噌ラーメンが生まれた店です。おすすめは味噌ラーメン（1,200円）。チャーシューの代わりにひき肉と野菜をたっぷりのせた、昔からの一杯です。営業は11:00〜15:30と17:00〜18:20、月曜と第2・第4火曜が休み（年末年始は12月31日〜1月4日）。支払いの方法は要確認。休みの日は、このあとのサッポロファクトリーのレストラン（11:00〜22:00）でお昼にしてください。\n\n"
            "サッポロファクトリーは、1993年に開業した、ガラス屋根のアトリウムを中心にしたショッピングモールです。大通から東西線で1駅の「バスセンター前」へ（210円）、駅から歩いて5分ほど。お店は10:00〜20:00。寒い日でもアトリウムの中は暖かく、ゆっくり休めます。\n\n"
            "11月3日から12月25日までは、アトリウムに高さ約15mのトドマツのジャンボクリスマスツリーが立ちます。約5万個のLEDで飾られ、16時から22時まで毎時00分に約5分間、音楽と光のショーがあります。\n\n"
            "赤れんがの「レンガ館」は2021年から耐震工事で休館中で、再開は決まっていません。ビール博物館までは北東へ歩いて20分ほど。雪の日は中央バス［環88］（サッポロファクトリー→サッポロビール園）が楽です。",
            "Have lunch on the way back from Moerenuma, at Odori, where you change trains: the Toho line from Kanjo-dori-higashi at 12:40 reaches Odori at 12:48 (¥250). Five minutes’ walk away, on the 4th floor of the Daimaru Fujii Central building, is Aji no Sanpei, the shop where Sapporo miso ramen was born. Order the miso ramen (¥1,200), topped the old way with minced pork and plenty of vegetables instead of sliced pork. Open 11:00–15:30 and 17:00–18:20, closed Mondays and the 2nd and 4th Tuesdays (and 31 December–4 January). Payment methods not confirmed. On its closing days, have lunch at the Sapporo Factory restaurants instead (11:00–22:00).\n\n"
            "Sapporo Factory is a shopping mall built round a glass-roofed atrium, opened in 1993. From Odori it is one stop on the Tozai line to Bus Center-mae (¥210), then about five minutes on foot. Shops are open 10:00–20:00. On a cold day the atrium is a warm place to sit for a while.\n\n"
            "From 3 November to 25 December a real Sakhalin fir about 15 m tall stands in the atrium as a Christmas tree, hung with some 50,000 LEDs, with a five-minute music-and-light show every hour on the hour from 16:00 to 22:00.\n\n"
            "The red-brick Renga-kan has been closed for earthquake-proofing since 2021, with no reopening date. The Beer Museum is about twenty minutes’ walk to the north-east; on a snowy day take Chuo Bus route 88 (Sapporo Factory → Sapporo Beer Garten)."),
        gmaps=[gm("味の三平（大丸藤井セントラル4階）", "Aji no Sanpei (4F, Daimaru Fujii Central)", 43.05896, 141.35361, "味の三平 札幌"),
               gm("サッポロファクトリー", "Sapporo Factory", 43.06417, 141.36205, "サッポロファクトリー"),
               gm("地下鉄 バスセンター前駅", "Bus Center-mae Station", 43.06139, 141.36083, "札幌市営地下鉄 バスセンター前駅")],
        links=[link("official", "味の三平 公式サイト", "Aji no Sanpei (official, Japanese)", U["sanpei"]),
               link("official", "サッポロファクトリー 公式サイト", "Sapporo Factory official site", U["factory"]),
               link("info", "営業時間", "Opening hours", U["factory_hours"]),
               link("info", "ジャンボクリスマスツリー", "The giant Christmas tree", U["factory_tree"])],
        notices=[N_FACTORY_TREE, N_FACTORY_RENGA, N_WINTER],
        rows=[row("hours", "味の三平 11:00〜15:30・17:00〜18:20。月曜と第2・第4火曜休み、12月31日〜1月4日休み", "Aji no Sanpei 11:00–15:30 and 17:00–18:20; closed Mondays, 2nd and 4th Tuesdays, and 31 Dec–4 Jan"),
              row("fee", "味の三平 味噌ラーメン1,200円（支払いの方法は要確認）", "Aji no Sanpei: miso ramen ¥1,200 (payment methods not confirmed)"),
              row("hours", "サッポロファクトリー ショッピング 10:00〜20:00、レストラン 11:00〜22:00（店によって違います）", "Sapporo Factory: shops 10:00–20:00, restaurants 11:00–22:00 (varies by shop)"),
              row("season", "ジャンボクリスマスツリー 11月3日〜12月25日。ショーは16時〜22時の毎時00分から約5分", "Giant Christmas tree 3 Nov – 25 Dec; shows on the hour, 16:00–22:00, about 5 minutes", until="2026-12-25"),
              row("train", "環状通東12:40 → 大通12:48（東豊線、250円）。お昼のあと、大通 → バスセンター前（東西線で1駅、210円）", "Kanjo-dori-higashi 12:40 → Odori 12:48 (Toho line, ¥250). After lunch, Odori → Bus Center-mae (one stop on the Tozai line, ¥210)"),
              row("bus", "ビール博物館へ：サッポロファクトリー 14:53 → 北8条東8丁目 15:00（中央バス［環88］、240円）。歩いても約20分", "To the Beer Museum: Sapporo Factory 14:53 → Kita 8 Higashi 8 at 15:00 (Chuo Bus route 88, ¥240), or about 20 minutes on foot")],
        tip=T("味の三平の時間・休み・値段は店の公式サイト（2026年11月30日と8月のお知らせ、お品書き）、サッポロファクトリーの営業時間・ツリーの期間・レンガ館の休館は公式サイト、地下鉄とバスの時刻は乗換案内（2026年12月3日・5日・8日）で確認しました。",
              "Aji no Sanpei’s hours, closing days and prices are from its official site (notices of 30 November and August 2026, and its menu); Sapporo Factory’s hours, the tree dates and the Renga-kan closure from its official site; subway and bus times from a route planner for 3, 5 and 8 December 2026."),
        time=(VIS, "12:55〜13:40 お昼（大通）、14:00〜14:45 ファクトリー", "12:55–13:40 lunch (Odori), 14:00–14:45 Factory"),
        photos=W("factory"))

    S_BEER = dict(
        id="beer", name=T("サッポロビール博物館とサッポロビール園", "Sapporo Beer Museum & Sapporo Beer Garten"),
        kind=T("博物館・ジンギスカンの晩ごはん", "Museum & a grilled-lamb dinner"),
        blurb=T("明治の赤れんがで歴史と試飲。晩ごはんはとなりでジンギスカン。", "History and tasting in Meiji red brick, then grilled lamb next door."),
        caution=T("博物館 11:00〜18:00（最終入館17:30）。ビール園は予約がおすすめ", "Museum 11:00–18:00 (last entry 17:30); book the Beer Garten"),
        lat=43.07141, lng=141.36900,
        body=T(
            "1876年に開拓使が札幌でビールづくりを始めてからの歴史を見せる博物館です。建物は明治時代の赤れんがで、となりのサッポロビール園 開拓使館とともに北海道遺産に選ばれています。\n\n"
            "見学は2通り。予約なしの「自由見学」は大人1,000円で、3階から1階へ降りながら見る一方通行の順路。所要15〜30分、スマートフォンの音声ガイド（日本語・英語・韓国語・中国語）を聞きながらだと15〜40分。見学のあと1階の Tasting Hall で、工場直送のビールを有料で飲めます（最大30分）。もう一つは「試飲付きガイドツアー」（約55分、大人2,000円、要予約・日本語のみ・月曜休止）。\n\n"
            "晩ごはんは、となりのサッポロビール園でジンギスカン（羊肉の焼き肉）。11:30〜21:00（ラストオーダー20:40）、12月31日休み。夕方から混むので予約がおすすめです。建物のうち「ポプラ館」は2027年1月中旬ごろまで内装工事で休館しています。\n\n"
            "帰りは、ビール園の前のバス停から中央バス［188］で札幌駅北口へ（19:09発→19:24着など、240円）、または地下鉄東豊線「東区役所前」駅まで歩いて10分。大通に戻れば、イルミネーション（12月25日まで）や夜のテレビ塔（22:00まで）にも寄れます。",
            "A museum on the brewing that began in Sapporo in 1876 under the Hokkaido Development Commission. The building is Meiji-era red brick, and together with the neighbouring Kaitakushi-kan hall of the Sapporo Beer Garten it is listed as Hokkaido Heritage.\n\n"
            "There are two ways in. The self-guided visit needs no booking, costs ¥1,000, and follows a one-way route down from the third floor to the first: 15–30 minutes, or 15–40 with the smartphone audio guide (Japanese, English, Korean and Chinese). Afterwards you can buy beer brewed for the site in the ground-floor Tasting Hall, for up to 30 minutes. The other is the tasting tour (about 55 minutes, ¥2,000; booking required, Japanese only, not on Mondays).\n\n"
            "Dinner is jingisukan — grilled lamb — at the Sapporo Beer Garten next door: 11:30–21:00 (last orders 20:40), closed 31 December. It fills up from late afternoon, so book. One of its halls, the Poplar Hall, is closed for renovation until around mid-January 2027.\n\n"
            "To get back, take Chuo Bus route 188 from the stop outside to Sapporo Station North Exit (for example 19:09 → 19:24, ¥240), or walk ten minutes to Higashi-kuyakusho-mae on the Toho subway line. Back at Odori you can still catch the illumination (until 25 December) or the TV Tower at night (open to 22:00)."),
        gmaps=[gm("サッポロビール博物館", "Sapporo Beer Museum", 43.07141, 141.36900, "サッポロビール博物館"),
               gm("サッポロビール園", "Sapporo Beer Garten", 43.07089, 141.36884, "サッポロビール園"),
               gm("地下鉄 東区役所前駅", "Higashi-kuyakusho-mae Station", 43.07611, 141.36167, "札幌市営地下鉄 東区役所前駅")],
        links=[link("official", "サッポロビール博物館 公式サイト", "Sapporo Beer Museum official site", U["beer"], U["beer_en"]),
               link("info", "利用案内（自由見学・ガイドツアー）", "Visitor information (self-guided and guided)", U["beer_guide"]),
               link("info", "アクセス", "Getting there", U["beer_access"]),
               link("official", "サッポロビール園（ジンギスカン・予約）", "Sapporo Beer Garten (grilled lamb, bookings)", U["beerpark"])],
        notices=[N_BEERPARK, N_BEER_TOUR, N_ILLUM],
        rows=[row("hours", "博物館 11:00〜18:00（最終入館17:30）。ビール園 11:30〜21:00（L.O.20:40）", "Museum 11:00–18:00 (last entry 17:30); Beer Garten 11:30–21:00 (last orders 20:40)"),
              row("closed", "ビール園は12月31日休み。ポプラ館は2027年1月中旬ごろまで休館。博物館のガイドツアーは月曜休止", "Beer Garten closed 31 Dec; the Poplar Hall closed until about mid-Jan 2027; no museum tour on Mondays"),
              row("fee", "博物館 自由見学 大人1,000円、中学生〜20歳未満500円、小学生以下無料。試飲付きガイドツアー 大人2,000円", "Museum self-guided: adults ¥1,000, ages 13–19 ¥500, younger free. Tasting tour ¥2,000"),
              row("reserve", "ビール園は予約がおすすめ（予約センター 0570-098-346、公式サイト）。博物館のガイドツアーは要予約（WEBは当日朝9:30まで）", "Book the Beer Garten (0570-098-346 or the website); the museum tour must be booked (online until 9:30 on the day)"),
              row("bus", "帰り：サッポロビール園 19:09 → 札幌駅北口 19:24（中央バス［188］、240円）", "Back: Sapporo Beer Garten 19:09 → Sapporo Station North Exit 19:24 (Chuo Bus route 188, ¥240)"),
              row("walk", "地下鉄東豊線「東区役所前」4番出口から徒歩約10分。JR苗穂駅 北口から徒歩約8分", "About 10 minutes from Exit 4 of Higashi-kuyakusho-mae Station (Toho line); 8 minutes from the north exit of JR Naebo Station"),
              row("pay", "博物館はキャッシュレス決済が使えます", "The museum accepts cashless payment")],
        tip=T("博物館の時間・料金・ツアーの条件・アクセスと、ビール園の時間・休み・ポプラ館の休館は公式サイト、バスの時刻は乗換案内（2026年12月3日・5日）で確認しました。",
              "The museum’s hours, prices, tour conditions and access, and the Beer Garten’s hours, closing day and the Poplar Hall closure, are from the official sites; bus times from a route planner for 3 and 5 December 2026."),
        time=(VIS, "15:00〜19:00（博物館のあと、ビール園で晩ごはん）", "15:00–19:00 (the museum, then dinner at the Beer Garten)"),
        photos=W("beer"))

    return [S_EKI, S_MOERE, S_FACTORY, S_BEER]


def build():
    S = spots()
    N = {s["id"]: i for i, s in enumerate(S, 1)}
    ns = lambda *ks: [N[k] for k in ks]
    h = lambda sid, rule, ja, en: {"spot": N[sid], "rule": rule, "text": T(ja, en)}
    hints = [
        h("moerenuma", {"none": ns("moerenuma")},
          "モエレ沼公園に行かない日は、ゆっくり出て大通の味の三平でお昼から。ビール博物館の試飲付きガイドツアー（約55分・要予約）に入る時間もとれます。",
          "Without Moerenuma Park, start late with lunch at Aji no Sanpei in Odori; there is then time for the museum’s tasting tour (about 55 minutes, booking required)."),
        h("moerenuma", {"any": ns("moerenuma")},
          "月曜はガラスのピラミッドが休館です（公園は歩けます）。冬の月曜は、外の雪原を歩くだけになります。",
          "The Glass Pyramid is closed on Mondays (the park itself is open). On a winter Monday that leaves only the snowfield outside."),
        h("factory", {"none": ns("factory")},
          "サッポロファクトリーに寄らない日は、環状通東から地下鉄東豊線で1駅の「東区役所前」へ。サッポロビール園でジンギスカンのお昼にして（11:30から）、博物館は午後に。",
          "Without Sapporo Factory, ride the Toho line one stop from Kanjo-dori-higashi to Higashi-kuyakusho-mae and have a grilled-lamb lunch at the Beer Garten (from 11:30), then the museum in the afternoon."),
    ]
    sections = [
        {"first": 1, "last": 2, "area": T("午前（北東）", "Morning · north-east"),
         "title": T("イサム・ノグチの公園と、雪原のガラスのピラミッド", "Isamu Noguchi’s park, and the Glass Pyramid in the snow")},
        {"first": 3, "last": 4, "area": T("午後と夜（東）", "Afternoon & evening · east"),
         "title": T("ファクトリーでお昼、赤れんがのビール博物館、ジンギスカン", "Lunch at the Factory, the red-brick Beer Museum, and grilled lamb")},
    ]
    data = {
        "id": ID, "course": "late",
        "_note": "札幌 モエレ沼公園とサッポロビール（sapporo-moerenuma/ のページ専用。形は eizan-line.json と同じ）。9:15にホテルを出る。"
                 "モエレ沼公園→サッポロファクトリーでお昼→サッポロビール博物館→サッポロビール園でジンギスカン。"
                 "写真は Wikimedia Commons と、出発（eki）だけオーナーの写真（一覧は scripts/sapporo_moerenuma_web_photos.json）。info.checked と sources.checked は確認した日、"
                 "sources.saw はそのページで見た内容、info.verified=false は公式サイトで確認できなかった情報がある（要確認）。"
                 "このファイルは scripts/build_sapporo_moerenuma_data.py で作る（直接直さない）。",
        "sections": sections,
        "focus": {"first": 1, "last": 4},
        "plan": {"_note": "defaultPicks は時間割どおりの組み合わせ。出発の駅はいつも入る。",
                 "defaultMode": "pick",
                 "picks": [N[s["id"]] for s in S if s["id"] != "eki"],
                 "defaultPicks": ns("moerenuma", "factory", "beer"),
                 "auto": {str(N["eki"]): {"always": True}},
                 "hints": hints},
        "photoBase": f"../images/{ID}/", "sources": SOURCES,
        "spots": [spot(i, s, IMG) for i, s in enumerate(S, 1)],
    }
    with open(f"{R}/data/routes/{ID}.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    print("wrote", f"{ID}.json", [(s["no"], s["id"], len(s["photos"])) for s in data["spots"]])


if __name__ == "__main__":
    build()
