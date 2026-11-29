"""JRのパスのページ（passes/）の中身。scripts/build_passes_page.py が読む。

- 料金・乗れる範囲は各社の公式サイト、ふつうの運賃は乗換案内（ジョルダン）で、2026-11-29 に確認した
  （運賃は2026年12月の平日＝通常期、おとな、特急・新幹線は指定席）。出典は各パスの sources と、FARES の src
- 料金を確かめ直したら CHECKED_JA / CHECKED_EN も直す
- 1日の例（plans）の金額は FARES の組み合わせから自動で計算する（["キー", 回数]）
"""

CHECKED_JA = "2026年11月29日"
CHECKED_EN = "29 Nov 2026"

# ふつうの運賃（片道・おとな）。src は乗換案内の検索結果のURL
FARES = {
    'kyoto-hiroshima': {"yen": 11940, "route": 'Tokaido/Sanyo Shinkansen NOZOMI 99 direct (08:03-09:39), ordinary reserved',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E4%BA%AC%E9%83%BD&eki2=%E5%BA%83%E5%B3%B6&Dym=202612&Ddd=4&Dhh=8&Dmn1=0&Dmn2=0&Cway=0&Cfp=1&Czu=2&C7=1&C2=0&C3=0&C1=0&C4=5&C5=0&C6=2&S=%E6%A4%9C%E7%B4%A2&Csg=1', "checked": '2026-11-29'},
    'hiroshima-miyajima': {"yen": 620, "route": 'JR Sanyo Line local to Miyajimaguchi + JR West Miyajima Ferry',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E5%BA%83%E5%B3%B6&eki2=%E5%AE%AE%E5%B3%B6%E5%8F%A3&Dym=202612&Ddd=4&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=1&Czu=2&C7=1&C2=0&C3=0&C1=0&C4=5&C5=0&C6=2&S=%E6%A4%9C%E7%B4%A2&Csg=1', "checked": '2026-11-29'},
    'kyoto-kinosaki': {"yen": 5370, "route": 'Ltd exp. KINOSAKI 1 direct (07:32-09:52), ordinary reserved',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E4%BA%AC%E9%83%BD&eki2=%E5%9F%8E%E5%B4%8E%E6%B8%A9%E6%B3%89&Dym=202612&Ddd=4&Dhh=7&Dmn1=3&Dmn2=0&Cway=0&Cfp=1&Czu=2&C7=1&C2=0&C3=0&C1=0&C4=5&C5=0&C6=2&S=%E6%A4%9C%E7%B4%A2&Csg=1', "checked": '2026-11-29'},
    'kyoto-amanohashidate': {"yen": 5000, "route": 'Ltd exp. HASHIDATE 1 (08:38-10:39), ordinary reserved; JR to Fukuchiyama + Kyoto Tango Railway',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E4%BA%AC%E9%83%BD&eki2=%E5%A4%A9%E6%A9%8B%E7%AB%8B&Dym=202612&Ddd=4&Dhh=8&Dmn1=3&Dmn2=0&Cway=0&Cfp=1&Czu=2&C7=1&C2=0&C3=0&C1=0&C4=5&C5=0&C6=2&S=%E6%A4%9C%E7%B4%A2&Csg=1', "checked": '2026-11-29'},
    'kyoto-maizuru': {"yen": 4370, "route": 'Ltd exp. MAIZURU 3 direct (10:25-12:01), ordinary reserved',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E4%BA%AC%E9%83%BD&eki2=%E6%9D%B1%E8%88%9E%E9%B6%B4&Dym=202612&Ddd=4&Dhh=10&Dmn1=2&Dmn2=0&Cway=0&Cfp=1&Czu=2&C7=1&C2=0&C3=0&C1=0&C4=5&C5=0&C6=2&S=%E6%A4%9C%E7%B4%A2&Csg=1', "checked": '2026-11-29'},
    'kyoto-himeji': {"yen": 2210, "route": 'JR Special Rapid (Shinkaisoku) direct',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E4%BA%AC%E9%83%BD&eki2=%E5%A7%AB%E8%B7%AF&Dym=202612&Ddd=4&Dhh=9&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&Czu=2&C7=1&C2=0&C3=0&C1=0&C4=5&C5=0&C6=2&S=%E6%A4%9C%E7%B4%A2&Csg=1', "checked": '2026-11-29'},
    'kyoto-nara': {"yen": 720, "route": 'JR Nara Line (via Uji)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E4%BA%AC%E9%83%BD&eki2=%E5%A5%88%E8%89%AF&Dym=202612&Ddd=4&Dhh=9&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&Czu=2&C7=1&C2=0&C3=0&C1=0&C4=5&C5=0&C6=2&S=%E6%A4%9C%E7%B4%A2&Csg=1', "checked": '2026-11-29'},
    'kyoto-omihachiman': {"yen": 680, "route": 'JR Biwako Line (Special Rapid/Rapid)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E4%BA%AC%E9%83%BD&eki2=%E8%BF%91%E6%B1%9F%E5%85%AB%E5%B9%A1&Dym=202612&Ddd=4&Dhh=9&Dmn1=0&Dmn2=0&Cway=0&Cfp=1&Czu=2&C7=1&C2=0&C3=0&C1=0&C4=5&C5=0&C6=2&S=%E6%A4%9C%E7%B4%A2&Csg=1', "checked": '2026-11-29'},
    'kyoto-sannomiya': {"yen": 1110, "route": 'JR Special Rapid (Shinkaisoku) direct',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E4%BA%AC%E9%83%BD&eki2=%E4%B8%89%E3%83%8E%E5%AE%AE&Dym=202612&Ddd=4&Dhh=9&Dmn1=0&Dmn2=0&Cway=0&Cfp=1&Czu=2&C7=1&C2=0&C3=0&C1=0&C4=5&C5=0&C6=2&S=%E6%A4%9C%E7%B4%A2&Csg=1', "checked": '2026-11-29'},
    'kix-kyoto': {"yen": 3590, "route": 'Ltd exp. HARUKA 14 direct (10:16-11:34), ordinary reserved',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E9%96%A2%E8%A5%BF%E7%A9%BA%E6%B8%AF&eki2=%E4%BA%AC%E9%83%BD&Dym=202612&Ddd=4&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&Czu=2&C7=1&C2=0&C3=0&C1=0&C4=0&C5=0&C6=2&S=%E6%A4%9C%E7%B4%A2&Csg=1', "checked": '2026-11-29'},
    'kyoto-matsue': {"yen": 14020, "route": 'Shinkansen NOZOMI 99 Kyoto-Okayama + ltd exp. YAKUMO 5 (08:03-11:48), ordinary reserved',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E4%BA%AC%E9%83%BD&eki2=%E6%9D%BE%E6%B1%9F&Dym=202612&Ddd=4&Dhh=8&Dmn1=0&Dmn2=0&Cway=0&Cfp=1&Czu=2&C7=1&C2=0&C3=0&C1=0&C4=5&C5=0&C6=2&S=%E6%A4%9C%E7%B4%A2&Csg=1', "checked": '2026-11-29'},
    'kyoto-kanazawa': {"yen": 7720, "route": 'Ltd exp. THUNDERBIRD 9 to Tsuruga + Hokuriku Shinkansen TSURUGI 10 (09:11-11:01), ordinary reserved',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E4%BA%AC%E9%83%BD&eki2=%E9%87%91%E6%B2%A2&Dym=202612&Ddd=4&Dhh=9&Dmn1=0&Dmn2=0&Cway=0&Cfp=1&Czu=2&C7=1&C2=0&C3=0&C1=0&C4=5&C5=0&C6=2&S=%E6%A4%9C%E7%B4%A2&Csg=1', "checked": '2026-11-29'},
    'kanazawa-toyama': {"yen": 3390, "route": 'Hokuriku Shinkansen Kagayaki (all-reserved) (990 + 2,400). Non-JR local IR Ishikawa + Ainokaze Toyama: 1,290',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E9%87%91%E6%B2%A2&eki2=%E5%AF%8C%E5%B1%B1&Dym=202612&Ddd=11&Dhh=9&Dmn1=0&Dmn2=0&Cway=0&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'kanazawa-takayama-bus': {"yen": 4400, "route": 'Nohi/Hokutetsu bus Kanazawa–Shirakawa-go–Takayama (reservation required), 2h15m – NOT JR',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E9%87%91%E6%B2%A2&eki2=%E9%AB%98%E5%B1%B1&Dym=202612&Ddd=11&Dhh=8&Dmn1=0&Dmn2=0&Cway=0&C4=0&Cfp=2&C2=1&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'toyama-takayama': {"yen": 3420, "route": 'Limited Express Hida 8, reserved (1,690 + 1,730)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E5%AF%8C%E5%B1%B1&eki2=%E9%AB%98%E5%B1%B1&Dym=202612&Ddd=11&Dhh=9&Dmn1=3&Dmn2=0&Cway=0&C4=0&Cfp=2&C2=1&C3=1&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'kyoto-toyama': {"yen": 8820, "route": 'Thunderbird + Tsurugi, reserved (4,840 + 3,980) – extra, for the Takayama-Hokuriku loop',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E4%BA%AC%E9%83%BD&eki2=%E5%AF%8C%E5%B1%B1&Dym=202612&Ddd=11&Dhh=9&Dmn1=0&Dmn2=0&Cway=0&C4=0&Cfp=2&C2=1&C3=1&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'tokyo-kanazawa': {"yen": 14600, "route": 'Hokuriku Shinkansen Kagayaki 507, reserved (7,700 + 6,900)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E6%9D%B1%E4%BA%AC&eki2=%E9%87%91%E6%B2%A2&Dym=202612&Ddd=11&Dhh=9&Dmn1=0&Dmn2=0&Cway=0&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'tokyo-hakodate': {"yen": 24530, "route": 'Hayabusa 5 to Shin-Hakodate-Hokuto + Hakodate Liner, reserved (13,200 + 11,330), 4h32m',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E6%9D%B1%E4%BA%AC&eki2=%E5%87%BD%E9%A4%A8&Dym=202612&Ddd=11&Dhh=8&Dmn1=0&Dmn2=0&Cway=0&C4=0&Cfp=2&C2=1&C3=1&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'sapporo-hakodate': {"yen": 9770, "route": 'Ltd. exp. Hokuto, reserved: fare 6,600 + reserved ltd. exp. 3,170',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E6%9C%AD%E5%B9%8C&eki2=%E5%87%BD%E9%A4%A8&Dym=202612&Ddd=10&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'sapporo-noboribetsu': {"yen": 4890, "route": 'Ltd. exp. Hokuto/Suzuran, reserved: fare 2,530 + reserved ltd. exp. 2,360',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E6%9C%AD%E5%B9%8C&eki2=%E7%99%BB%E5%88%A5&Dym=202612&Ddd=10&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'sapporo-otaru': {"yen": 800, "route": 'JR Hakodate line, rapid Airport or local (fare only)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E6%9C%AD%E5%B9%8C&eki2=%E5%B0%8F%E6%A8%BD&Dym=202612&Ddd=10&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'sapporo-zenibako': {"yen": 470, "route": 'JR Hakodate line (fare only)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E6%9C%AD%E5%B9%8C&eki2=%E9%8A%AD%E5%87%BD&Dym=202612&Ddd=10&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'sapporo-asahikawa': {"yen": 5440, "route": 'Ltd. exp. Lilac/Kamui, reserved: fare 3,080 + reserved ltd. exp. 2,360',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E6%9C%AD%E5%B9%8C&eki2=%E6%97%AD%E5%B7%9D&Dym=202612&Ddd=10&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'asahikawa-biei': {"yen": 680, "route": 'JR Furano line local (fare only)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E6%97%AD%E5%B7%9D&eki2=%E7%BE%8E%E7%91%9B&Dym=202612&Ddd=10&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'chitose-sapporo': {"yen": 1230, "route": 'Rapid Airport, non-reserved (fare only)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E6%96%B0%E5%8D%83%E6%AD%B3%E7%A9%BA%E6%B8%AF&eki2=%E6%9C%AD%E5%B9%8C&Dym=202612&Ddd=10&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'hakata-kumamoto': {"yen": 5840, "route": 'Kyushu Shinkansen Sakura/Mizuho, reserved (2,420 + 3,420)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E5%8D%9A%E5%A4%9A&eki2=%E7%86%8A%E6%9C%AC&Dym=202612&Ddd=11&Dhh=9&Dmn1=0&Dmn2=0&Cway=0&C4=0&Cfp=2&C2=1&C3=1&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'hakata-mojiko': {"yen": 1730, "route": 'JR Kagoshima line rapid (fare only, ~1 h 37 min)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E5%8D%9A%E5%A4%9A&eki2=%E9%96%80%E5%8F%B8%E6%B8%AF&Dym=202612&Ddd=11&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'hakata-sasaguri': {"yen": 340, "route": 'JR Fukuhoku Yutaka line (fare only)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E5%8D%9A%E5%A4%9A&eki2=%E7%AF%A0%E6%A0%97&Dym=202612&Ddd=11&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'matsuyama-kochi': {"yen": 10950, "route": 'JR: Ltd. exp. Shiokaze to Tadotsu + Nanpu, both reserved: fare 5,830 + reserved 2,730 + reserved 2,390',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E6%9D%BE%E5%B1%B1%EF%BC%88%E6%84%9B%E5%AA%9B%EF%BC%89&eki2=%E9%AB%98%E7%9F%A5&Dym=202612&Ddd=11&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&C4=0&C2=1&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'kochi-kure': {"yen": 1240, "route": 'JR Dosan line local (fare only)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E9%AB%98%E7%9F%A5&eki2=%E5%9C%9F%E4%BD%90%E4%B9%85%E7%A4%BC&Dym=202612&Ddd=11&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&C4=0&C1=3&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'kochi-ino': {"yen": 330, "route": 'JR Dosan line local (fare only)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E9%AB%98%E7%9F%A5&eki2=%E4%BC%8A%E9%87%8E%EF%BC%88%EF%BC%AA%EF%BC%B2%EF%BC%89&Dym=202612&Ddd=11&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'kyoto-hakata': {"yen": 16780, "route": 'Shinkansen NOZOMI 7 direct (09:02-11:45), ordinary reserved',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E4%BA%AC%E9%83%BD&eki2=%E5%8D%9A%E5%A4%9A&Dym=202612&Ddd=4&Dhh=9&Dmn1=0&Dmn2=0&Cway=0&Cfp=1&Czu=2&C7=1&C2=0&C3=0&C1=0&C4=5&C5=0&C6=2&S=%E6%A4%9C%E7%B4%A2&Csg=1', "checked": '2026-11-29'},
    'kyoto-hakuba': {"yen": 13000, "route": 'Best JR: Nozomi Kyoto→Nagoya + Shinano to Matsumoto + Oito Line local, reserved (fare 7,000 + 3,270 + 2,730), ',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E4%BA%AC%E9%83%BD&eki2=%E7%99%BD%E9%A6%AC&Dym=202612&Ddd=11&Dhh=8&Dmn1=0&Dmn2=0&Cway=0&C4=0&Cfp=2&C2=1&C3=1&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
    'kumamoto-aso': {"yen": 1300, "route": 'JR Hohi line local via Higo-Ozu (fare only)',
        "src": 'https://www.jorudan.co.jp/norikae/cgi/nori.cgi?eki1=%E7%86%8A%E6%9C%AC&eki2=%E9%98%BF%E8%98%87&Dym=202612&Ddd=11&Dhh=10&Dmn1=0&Dmn2=0&Cway=0&Cfp=2&S=%E6%A4%9C%E7%B4%A2', "checked": '2026-11-29'},
}


def T(ja, en):
    return {"ja": ja, "en": en}


TITLE = T("JRのパスで、もっと遠くへ｜Toshi's Maps", "Rail passes: go further for less | Toshi's Maps")
DESC = ("外国からの旅行者向けのJRのパスで、京都・大阪から城崎温泉・天橋立・広島への日帰りまで。どのパスでどのマップへ行けるか、きっぷとの差額つき。"
        "Regional JR passes for visitors: which pass reaches which map, with what you save.")
H1 = T("JRのパスで、もっと遠くへ", "Rail passes: go further for less")
LEAD = T("外国からの旅行者向けに、地域ごとのJRのパスがあります。全国用のJRパスよりずっと安く、京都・大阪に泊まったまま、城崎温泉や天橋立、広島への日帰りまで行けます。"
         "このサイトのマップと組み合わせた使い方の例と、きっぷを1回ずつ買ったときとの差をまとめました。",
         "JR sells regional rail passes to visitors from abroad. They cost far less than the nationwide Japan Rail Pass, and from a hotel in Kyoto or Osaka "
         "they get you to Kinosaki Onsen, Amanohashidate, even Hiroshima and back in a day. Below: which pass reaches which map on this site, "
         "an example plan for each, and what you save against buying every ticket.")

# 上の「行きたい場所から選ぶ」ボタン（文字, 飛び先のパスの id）
PICKER = [
    (T("広島・宮島（日帰りも）", "Hiroshima & Miyajima, even as a day trip"), "kansai-hiroshima"),
    (T("城崎温泉・天橋立・舞鶴", "Kinosaki, Amanohashidate, Maizuru"), "kansai-wide"),
    (T("姫路・奈良・神戸・近江八幡", "Himeji, Nara, Kobe, Omi-Hachiman"), "kansai-area"),
    (T("松江・出雲", "Matsue & Izumo"), "kansai-sanin"),
    (T("金沢・富山", "Kanazawa & Toyama"), "kansai-hokuriku"),
    (T("白川郷・高山", "Shirakawa-go & Takayama"), "takayama-hokuriku"),
    (T("広島から九州・四国へ1週間", "A week to Kyushu or Shikoku"), "g-long"),
    (T("東京から（函館・金沢・白馬）", "From Tokyo: Hakodate, Kanazawa, Hakuba"), "g-tokyo"),
    (T("北海道", "Hokkaido"), "g-hokkaido"),
    (T("九州（福岡から）", "Kyushu, from Fukuoka"), "g-kyushu"),
    (T("四国（松山から）", "Shikoku, from Matsuyama"), "g-shikoku"),
]

# マップのカードの下に付ける一言（パスで行くときの乗り方）。キーはトップページのカードの href
MAP_NOTES = {
    "nara/": T("マップは近鉄。パスならJR奈良線で奈良駅へ", "The map uses Kintetsu; with a pass, ride the JR Nara Line"),
    "kobe/": T("マップは阪急。パスならJRで三ノ宮へ", "The map uses Hankyu; with a pass, take JR to Sannomiya"),
    "uji/": T("マップは京阪。パスならJR奈良線で宇治駅へ", "The map uses Keihan; with a pass, take the JR Nara Line to Uji"),
    "amanohashidate/": T("伊根へのバス・観光船は別料金", "Buses and boats to Ine cost extra"),
    "kinosaki/": T("竹田城跡への播但線もパスで", "The Bantan Line to Takeda is covered too"),
    "hiroshima/": T("市内の路面電車は別料金", "City streetcars cost extra"),
    "hiroshima/#g-miyajima": T("JRの船もパスで（訪問税100円は別）", "The JR ferry is covered (not the ¥100 visitor tax)"),
    "okayama/": T("広島への途中に寄る・泊まる", "A stop or a night on the way to Hiroshima"),
    "matsue/": T("出雲大社への一畑電車は別料金", "The Ichibata line to Izumo Taisha costs extra"),
    "nanki/": T("白浜へ特急くろしお", "Kuroshio express to Shirahama"),
    "kohoku/": T("春のマップ。湖西線でマキノへ", "A spring map: Kosei Line to Makino"),
    "shikoku/#g-takamatsu": T("岡山から快速マリンライナー", "Marine Liner from Okayama"),
    "kanazawa/#g-fukui": T("東尋坊・永平寺へのバスや電車は別", "Buses and trains to Tojinbo or Eiheiji cost extra"),
    "kanazawa/#g-gassho": T("バスもパスで（ほとんど予約制）", "The buses are covered (most need booking)"),
    "sapporo-onsen/": T("登別駅から温泉街のバスは別。定山渓はバスだけ", "The bus up to Noboribetsu Onsen costs extra; Jozankei is bus-only"),
    "biei/": T("青い池へのバスは別料金", "The bus to the Blue Pond costs extra"),
    "daisetsuzan/": T("旭岳・層雲峡へのバスは別料金", "Buses to Asahidake and Sounkyo cost extra"),
    "hakodate/": T("市電は別料金", "Streetcars cost extra"),
    "kumamoto/": T("熊本城への市電は別料金", "The streetcar to the castle costs extra"),
    "mojiko/": T("マップは小倉まで新幹線。パスなら特急ソニックか快速で", "The map takes the Shinkansen to Kokura; with the pass, take the Sonic or a rapid train"),
    "aso/": T("阿蘇の中のバスは別料金", "Buses around Aso cost extra"),
    "shikoku/#g-kochi": T("JRの特急で。高速バスは対象外", "By JR express (highway buses not covered)"),
    "shikoku/": T("道後温泉への路面電車は対象外", "The tram to Dogo Onsen is not covered"),
    "hakuba/": T("夏のマップ。松本から大糸線で", "A summer map: Oito Line from Matsumoto"),
}


def day(ja, en, fares=(), map=None):
    return {"label": None, "text": T(ja, en), "fares": list(fares), "map": map}


def plan(title_ja, title_en, price, days, note=None, price_label=None):
    for i, d in enumerate(days):
        d["label"] = T(f"{i + 1}日目", f"Day {i + 1}")
    return {"title": T(title_ja, title_en), "price": price, "days": days, "note": note, "price_label": price_label}


JRW = T("JR西日本", "JR West")
SRC_W = "JR西日本 / JR West"

PASSES = {}

PASSES["kansai-hiroshima"] = {
    "id": "kansai-hiroshima", "who": JRW,
    "name": T("関西&広島エリアパス", "Kansai-Hiroshima Area Pass"), "name_alt": T("Kansai-Hiroshima Area Pass", "関西&広島エリアパス"),
    "prices": [(5, 17000)],
    "best": T("広島へ1回往復するだけで、パスの値段を超えます（京都〜広島の往復 ¥23,880）。残りの日で、城崎温泉・天橋立・舞鶴・姫路にも。",
              "One round trip to Hiroshima already costs more than the pass (Kyoto–Hiroshima and back: ¥23,880). Spend the other days on Kinosaki, Amanohashidate, Maizuru or Himeji."),
    "maps": ["hiroshima/", "hiroshima/#g-miyajima", "hiroshima/#g-onomichi", "okayama/", "kinosaki/", "amanohashidate/",
             "tango-tajima/#g-maizuru", "himeji/", "nara/", "nanki/"],
    "plans": [plan("5日間の例：京都に泊まって、毎日ちがう方向へ", "5 days from a Kyoto hotel, a different way each day", 17000, [
        day("広島と宮島へ日帰り", "Hiroshima and Miyajima in a day", [("kyoto-hiroshima", 2), ("hiroshima-miyajima", 2)], "hiroshima/"),
        day("城崎温泉で外湯めぐり", "Kinosaki Onsen and its seven bathhouses", [("kyoto-kinosaki", 2)], "kinosaki/"),
        day("天橋立・伊根", "Amanohashidate and Ine", [("kyoto-amanohashidate", 2)], "amanohashidate/"),
        day("姫路城", "Himeji Castle", [("kyoto-himeji", 2)], "himeji/"),
        day("奈良", "Nara", [("kyoto-nara", 2)], "nara/"),
    ], note=T("伊根へのバス・船、宮島の訪問税は数えていません。", "Not counted: buses and boats to Ine, and the Miyajima visitor tax."))],
    "points": [
        T("広島へ日帰りするなら（2026年12月の平日の時刻）：京都6:33の新快速で新大阪へ、7:11ののぞみ101号で広島8:36着。帰りは広島21:03ののぞみ108号で新大阪22:28、京都23:09着。大阪からなら新大阪6:00のみずほ601号で広島7:25着。",
          "Hiroshima as a day trip (weekday times, Dec 2026): Kyoto 6:33 Special Rapid to Shin-Osaka, Nozomi 101 at 7:11, Hiroshima 8:36. Back on Nozomi 108 at 21:03, Shin-Osaka 22:28, Kyoto 23:09. From Osaka, Mizuho 601 leaves Shin-Osaka at 6:00 and reaches Hiroshima at 7:25."),
        T("新幹線は新大阪〜広島。のぞみ・みずほにも乗れます。広島〜博多は入りません。",
          "Shinkansen between Shin-Osaka and Hiroshima, Nozomi and Mizuho included. Hiroshima–Hakata is not."),
        T("宮島へのJRの船にも乗れます（島に入るときの訪問税100円は別）。",
          "The JR ferry to Miyajima is covered (the ¥100 visitor tax is not)."),
        T("天橋立へ行く京都丹後鉄道も、公式の路線図ではパスの範囲に入っています。",
          "The Kyoto Tango Railway to Amanohashidate is inside the pass area on the official route map."),
    ],
    "sources": [(SRC_W, "https://www.westjr.co.jp/travel-information/en/tickets-passes/jrwest-rail-pass/kansai_hiroshima/")],
}

PASSES["kansai-wide"] = {
    "id": "kansai-wide", "who": JRW,
    "name": T("関西ワイドエリアパス", "Kansai WIDE Area Pass"), "name_alt": T("Kansai WIDE Area Pass", "関西ワイドエリアパス"),
    "prices": [(5, 12000)],
    "best": T("広島まで行かないなら、こちら。城崎温泉・天橋立・舞鶴のほか、白浜、岡山、瀬戸大橋を渡って高松まで。",
              "If Hiroshima isn't on your list, take this one. Kinosaki, Amanohashidate and Maizuru, plus Shirahama, Okayama, and across the Seto Ohashi Bridge to Takamatsu."),
    "maps": ["kinosaki/", "amanohashidate/", "tango-tajima/#g-maizuru", "tango-tajima/", "himeji/", "okayama/", "nanki/",
             "shikoku/#g-takamatsu", "nara/", "kohoku/"],
    "plans": [plan("5日間の例：日本海側へ3日、近くへ2日", "5 days: three on the Sea of Japan side, two close by", 12000, [
        day("城崎温泉", "Kinosaki Onsen", [("kyoto-kinosaki", 2)], "kinosaki/"),
        day("天橋立・伊根", "Amanohashidate and Ine", [("kyoto-amanohashidate", 2)], "amanohashidate/"),
        day("舞鶴の赤れんがと吉原入江", "Maizuru: red-brick warehouses and Yoshiwara inlet", [("kyoto-maizuru", 2)], "tango-tajima/#g-maizuru"),
        day("姫路城", "Himeji Castle", [("kyoto-himeji", 2)], "himeji/"),
        day("帰りの日：京都から関西空港へ（はるか）", "Last day: Kyoto to Kansai Airport on the Haruka", [("kix-kyoto", 1)]),
    ])],
    "points": [
        T("新幹線は新大阪〜岡山だけ（のぞみ・みずほもOK）。", "Shinkansen only between Shin-Osaka and Okayama (Nozomi and Mizuho OK)."),
        T("高松へは岡山から快速マリンライナー（JR四国の区間も入ります）。", "To Takamatsu, the Marine Liner from Okayama (the JR Shikoku part is included)."),
        T("京都丹後鉄道（天橋立）も、公式の路線図ではパスの範囲です。", "The Kyoto Tango Railway (Amanohashidate) is inside the area on the official route map."),
        T("指定席は何回でも無料（7回目からは駅の窓口で取ります）。", "Reserved seats are free and unlimited (from the 7th booking, at a station ticket office)."),
    ],
    "sources": [(SRC_W, "https://www.westjr.co.jp/travel-information/en/tickets-passes/jrwest-rail-pass/kansai_wide/")],
}

PASSES["kansai-area"] = {
    "id": "kansai-area", "who": JRW,
    "name": T("WEST QR 関西エリアパス", "WEST QR Kansai Area Pass"), "name_alt": T("WEST QR Kansai Area Pass", "WEST QR 関西エリアパス"),
    "prices": [(1, 2700), (2, 4700), (3, 5500), (4, 6700)],
    "best": T("近くを回る日のための安いパス。1日券でも、京都〜姫路の往復（¥4,420）で元が取れます。関西空港からのはるかにも乗れます。",
              "A cheap pass for days close to base. Even the 1-day pass pays for itself on a Kyoto–Himeji round trip (¥4,420). It also covers the Haruka from Kansai Airport."),
    "maps": ["himeji/", "kobe/", "nara/", "uji/", "omihachiman/"],
    "plans": [plan("3日間の例", "3-day example", 5500, [
        day("関西空港から京都へ（はるか）", "Kansai Airport to Kyoto on the Haruka", [("kix-kyoto", 1)]),
        day("姫路城", "Himeji Castle", [("kyoto-himeji", 2)], "himeji/"),
        day("近江八幡", "Omi-Hachiman", [("kyoto-omihachiman", 2)], "omihachiman/"),
    ])],
    "points": [
        T("スマホに出すQRのきっぷです。海外の旅行会社や旅行予約サイトで買います（日本の駅では買えません）。紙の関西エリアパスは2026年9月30日で販売が終わりました。",
          "A QR ticket on your phone, sold by travel agencies abroad and online booking sites (not at stations in Japan). The paper Kansai Area Pass stopped selling on 30 Sep 2026."),
        T("新幹線と、はるか以外の特急には乗れません。はるかは自由席なら何回でも、指定席は2回まで。",
          "No Shinkansen, and no limited expresses except the Haruka: non-reserved as often as you like, reserved seats twice."),
        T("関西空港から京都へ1回乗るだけなら、外国の人向けのはるかの片道きっぷ（¥2,700）もあります。",
          "If you only need one Haruka ride from the airport, there is also a one-way Haruka ticket for visitors (¥2,700)."),
        T("湖西線（マキノ・永原）が入るかは、公式の路線図で確かめられませんでした（要確認）。",
          "Whether the Kosei Line (Makino, Nagahara) is included is not clear from the official map (check before you go)."),
    ],
    "sources": [(SRC_W, "https://www.westjr.co.jp/global/en/ticket/westqr/kansaiarea/")],
}

PASSES["kansai-sanin"] = {
    "id": "kansai-sanin", "who": JRW,
    "name": T("関西&山陰エリアパス", "Kansai-San'in Area Pass"), "name_alt": T("Kansai-San'in Area Pass", "関西&山陰エリアパス"),
    "prices": [(7, 18000)],
    "best": T("松江・出雲へ。京都〜松江の往復だけで¥28,040なので、それだけで1万円以上安くなります。城崎温泉・天橋立にも。",
              "For Matsue and Izumo. A Kyoto–Matsue round trip alone is ¥28,040, so the pass saves over ¥10,000 on that trip. Kinosaki and Amanohashidate too."),
    "maps": ["matsue/", "kinosaki/", "amanohashidate/", "tango-tajima/", "okayama/", "himeji/"],
    "plans": [plan("7日間のうち5日の例", "5 of the 7 days", 18000, [
        day("京都から松江へ（岡山で特急やくもに乗り換え）", "Kyoto to Matsue (change at Okayama to the Yakumo)", [("kyoto-matsue", 1)], "matsue/"),
        day("足立美術館（安来駅までJR）", "Adachi Museum of Art (JR to Yasugi)", [], "matsue/"),
        day("松江から京都へ", "Matsue back to Kyoto", [("kyoto-matsue", 1)]),
        day("城崎温泉", "Kinosaki Onsen", [("kyoto-kinosaki", 2)], "kinosaki/"),
        day("天橋立・伊根", "Amanohashidate and Ine", [("kyoto-amanohashidate", 2)], "amanohashidate/"),
    ], note=T("松江〜安来の運賃は数えていません。", "The Matsue–Yasugi fare is not counted."))],
    "points": [
        T("新幹線は新大阪〜岡山。岡山から特急やくもで松江へ。", "Shinkansen between Shin-Osaka and Okayama, then the Yakumo express to Matsue."),
        T("出雲大社へ行く一畑電車は別料金です。", "The Ichibata line to Izumo Taisha costs extra."),
        T("白浜（和歌山より先）と高松は入りません。", "Shirahama (beyond Wakayama) and Takamatsu are not included."),
    ],
    "sources": [(SRC_W, "https://www.westjr.co.jp/travel-information/en/tickets-passes/jrwest-rail-pass/kansai_sanin/")],
}

PASSES["kansai-hokuriku"] = {
    "id": "kansai-hokuriku", "who": JRW,
    "name": T("関西&北陸エリアパス", "Kansai-Hokuriku Area Pass"), "name_alt": T("Kansai-Hokuriku Area Pass", "関西&北陸エリアパス"),
    "prices": [(7, 19000)],
    "best": T("金沢へ。京都〜金沢の往復（¥15,440）に、富山・加賀温泉・福井への新幹線も入ります。城崎温泉・天橋立・白浜にも。",
              "For Kanazawa. Besides Kyoto–Kanazawa and back (¥15,440), it covers the Shinkansen to Toyama, Kaga Onsen and Fukui, plus Kinosaki, Amanohashidate and Shirahama."),
    "maps": ["kanazawa/", "kanazawa/#g-toyama", "kanazawa/#g-kaga", "kanazawa/#g-fukui", "kinosaki/", "amanohashidate/", "nanki/"],
    "plans": [plan("7日間のうち5日の例", "5 of the 7 days", 19000, [
        day("京都から金沢へ（敦賀で新幹線に乗り換え）", "Kyoto to Kanazawa (change to the Shinkansen at Tsuruga)", [("kyoto-kanazawa", 1)], "kanazawa/"),
        day("富山へ日帰り", "Toyama for the day", [("kanazawa-toyama", 2)], "kanazawa/#g-toyama"),
        day("金沢から京都へ", "Kanazawa back to Kyoto", [("kyoto-kanazawa", 1)]),
        day("城崎温泉", "Kinosaki Onsen", [("kyoto-kinosaki", 2)], "kinosaki/"),
        day("天橋立・伊根", "Amanohashidate and Ine", [("kyoto-amanohashidate", 2)], "amanohashidate/"),
    ])],
    "points": [
        T("北陸新幹線は敦賀〜上越妙高。京都からはサンダーバードで敦賀へ。", "Hokuriku Shinkansen between Tsuruga and Joetsumyoko; from Kyoto, the Thunderbird to Tsuruga."),
        T("五箇山・白川郷へのバス、宇奈月温泉・黒部峡谷のトロッコ、立山（室堂）は入りません。",
          "Not included: buses to Gokayama and Shirakawa-go, the Unazuki and Kurobe Gorge railways, and Tateyama (Murodo)."),
        T("IRいしかわ鉄道・あいの風とやま鉄道は通り抜けるときだけ（途中の駅で降りると別料金）。",
          "IR Ishikawa and Ainokaze Toyama are covered only when passing through (getting off midway costs extra)."),
        T("金沢に着いてから近くだけを回るなら、北陸エリアパス（4日間¥7,000、自由席だけ）もあります。",
          "Already in Kanazawa and staying nearby? The Hokuriku Area Pass is 4 days for ¥7,000 (non-reserved seats only)."),
    ],
    "sources": [(SRC_W, "https://www.westjr.co.jp/travel-information/en/tickets-passes/jrwest-rail-pass/kansai_hokuriku/"),
                ("北陸エリアパス / Hokuriku Area Pass", "https://www.westjr.co.jp/travel-information/en/tickets-passes/jrwest-rail-pass/hokuriku/")],
}

PASSES["takayama-hokuriku"] = {
    "id": "takayama-hokuriku", "who": T("JR東海・JR西日本", "JR Central & JR West"),
    "name": T("高山・北陸エリア周遊きっぷ", "Takayama-Hokuriku Area Tourist Pass"), "name_alt": T("Takayama-Hokuriku Area Tourist Pass", "高山・北陸エリア周遊きっぷ"),
    "prices": [(5, 19800)],
    "best": T("京都から金沢へ、白川郷を通って高山、富山から京都へ戻るひと回りに。白川郷・五箇山へのバスも入ります。",
              "For a loop: Kyoto to Kanazawa, through Shirakawa-go to Takayama, then Toyama and back to Kyoto. The Shirakawa-go and Gokayama buses are included."),
    "maps": ["kanazawa/", "kanazawa/#g-gassho", "kanazawa/#g-toyama", "kanazawa/#g-kaga", "kanazawa/#g-fukui"],
    "plans": [plan("5日間でひと回り", "The 5-day loop", 19800, [
        day("京都から金沢へ", "Kyoto to Kanazawa", [("kyoto-kanazawa", 1)], "kanazawa/"),
        day("金沢の町", "Kanazawa", [], "kanazawa/#city-h"),
        day("金沢から白川郷を通って高山へ（バス）", "Kanazawa to Takayama via Shirakawa-go (bus)", [("kanazawa-takayama-bus", 1)], "kanazawa/#g-gassho"),
        day("高山から富山へ（特急ひだ）", "Takayama to Toyama (Hida express)", [("toyama-takayama", 1)], "kanazawa/#g-toyama"),
        day("富山から京都へ", "Toyama back to Kyoto", [("kyoto-toyama", 1)]),
    ])],
    "points": [
        T("白川郷・五箇山のバスは、ほとんどが予約制です。", "Most Shirakawa-go and Gokayama buses need a reservation."),
        T("名古屋〜京都は入りません（名古屋から始めると、京都までは別に払います）。", "Nagoya–Kyoto is not included (start from Nagoya and you pay to Kyoto separately)."),
        T("無料の指定席は6回まで。2026年12月25日〜2027年1月5日は特急ひだが全車指定席です。",
          "Up to 6 free seat reservations. From 25 Dec 2026 to 5 Jan 2027 every Hida train is all-reserved."),
        T("宇奈月温泉へ行く富山地方鉄道は入りません。", "The Toyama Chiho Railway to Unazuki Onsen is not included."),
    ],
    "sources": [("JR東海・JR西日本 / Tourist Pass", "https://touristpass.jp/en/takayama_hokuriku/")],
}

PASSES["sanyo-sanin"] = {
    "id": "sanyo-sanin", "who": JRW,
    "name": T("山陽&山陰エリアパス", "Sanyo-San'in Area Pass"), "name_alt": T("Sanyo-San'in Area Pass", "山陽&山陰エリアパス"),
    "prices": [(7, 23000)],
    "best": T("関西から広島・宮島、松江・出雲、博多まで。京都〜博多は片道だけで¥16,780。広島と松江の両方に行くなら、これ。",
              "From Kansai to Hiroshima and Miyajima, Matsue and Izumo, all the way to Hakata. Kyoto–Hakata alone is ¥16,780 one way. The one to get if you want both Hiroshima and Matsue."),
    "maps": ["hiroshima/", "matsue/", "fukuoka/", "okayama/", "kinosaki/", "amanohashidate/"],
    "points": [
        T("新幹線は新大阪〜博多（のぞみ・みずほもOK）。九州新幹線（熊本など）は入りません。",
          "Shinkansen from Shin-Osaka to Hakata (Nozomi and Mizuho OK). Not the Kyushu Shinkansen (Kumamoto etc.)."),
        T("白浜と高松は入りません。", "Shirahama and Takamatsu are not included."),
    ],
    "sources": [(SRC_W, "https://www.westjr.co.jp/travel-information/en/tickets-passes/jrwest-rail-pass/sanyo_sanin/")],
}

PASSES["setouchi"] = {
    "id": "setouchi", "who": JRW,
    "name": T("瀬戸内エリアパス", "Setouchi Area Pass"), "name_alt": T("Setouchi Area Pass", "瀬戸内エリアパス"),
    "prices": [(7, 22000)],
    "best": T("広島・博多に、四国の松山・高松も足すなら。", "Hiroshima and Hakata, plus Matsuyama and Takamatsu in Shikoku."),
    "maps": ["hiroshima/", "okayama/", "shikoku/", "shikoku/#g-takamatsu", "fukuoka/", "himeji/"],
    "points": [
        T("四国は松山・高松まで（高知は入りません）。", "In Shikoku it reaches Matsuyama and Takamatsu, not Kochi."),
        T("城崎温泉・天橋立・松江は入りません。", "Kinosaki, Amanohashidate and Matsue are not included."),
    ],
    "sources": [(SRC_W, "https://www.westjr.co.jp/travel-information/en/tickets-passes/other/setouchi/")],
}

PASSES["ssnk"] = {
    "id": "ssnk", "who": T("JR西日本・JR九州", "JR West & JR Kyushu"),
    "name": T("山陽・山陰・北部九州パス", "Sanyo-San'in Northern Kyushu Pass"), "name_alt": T("Sanyo-San'in Northern Kyushu Pass", "山陽・山陰・北部九州パス"),
    "prices": [(7, 26000)],
    "best": T("山陽・山陰に、九州の熊本まで足すなら。", "Sanyo and San'in, plus northern Kyushu down to Kumamoto."),
    "maps": ["hiroshima/", "matsue/", "kumamoto/", "aso/", "kinosaki/", "amanohashidate/"],
    "points": [
        T("新幹線は新大阪〜博多〜熊本（のぞみ・みずほもOK）。", "Shinkansen from Shin-Osaka through Hakata to Kumamoto (Nozomi and Mizuho OK)."),
    ],
    "sources": [(SRC_W, "https://www.westjr.co.jp/travel-information/en/tickets-passes/other/ssnk/")],
}

PASSES["all-area"] = {
    "id": "all-area", "who": JRW,
    "name": T("JR西日本 全エリアパス", "JR-WEST All Area Pass"), "name_alt": T("JR-WEST All Area Pass", "JR西日本 全エリアパス"),
    "prices": [(7, 26000)],
    "best": T("JR西日本のほぼ全部。金沢・白浜・松江・広島・博多を1週間で。", "Almost all of JR West: Kanazawa, Shirahama, Matsue, Hiroshima and Hakata in one week."),
    "maps": ["kanazawa/", "nanki/", "matsue/", "hiroshima/", "fukuoka/", "kinosaki/"],
    "points": [T("高松（JR四国）は入りません。", "Takamatsu (JR Shikoku) is not included.")],
    "sources": [(SRC_W, "https://www.westjr.co.jp/travel-information/en/tickets-passes/jrwest-rail-pass/all/")],
}

PASSES["east-south-hokkaido"] = {
    "id": "east-south-hokkaido", "who": T("JR東日本・JR北海道", "JR East & JR Hokkaido"),
    "name": T("JR東日本・南北海道レールパス", "JR East-South Hokkaido Rail Pass"), "name_alt": T("JR East-South Hokkaido Rail Pass", "JR東日本・南北海道レールパス"),
    "prices": [(6, 40000)],
    "best": T("東京から新幹線で函館、特急で札幌へ。小樽・登別にも。帰りは札幌から飛行機、という人に。",
              "Tokyo to Hakodate by Shinkansen, then the express to Sapporo, with Otaru and Noboribetsu on the way. Good if you fly home from Sapporo."),
    "maps": ["hakodate/", "otaru/", "sapporo-onsen/", "zenibako/"],
    "plans": [plan("6日間のうち5日の例", "5 of the 6 days", 40000, [
        day("東京から函館へ", "Tokyo to Hakodate", [("tokyo-hakodate", 1)], "hakodate/"),
        day("函館から札幌へ", "Hakodate to Sapporo", [("sapporo-hakodate", 1)]),
        day("登別温泉", "Noboribetsu Onsen", [("sapporo-noboribetsu", 2)], "sapporo-onsen/"),
        day("小樽", "Otaru", [("sapporo-otaru", 2)], "otaru/"),
        day("銭函と朝里", "Zenibako and Asari", [("sapporo-zenibako", 2)], "zenibako/"),
    ])],
    "points": [
        T("旭川・美瑛・富良野は範囲の外です。", "Asahikawa, Biei and Furano are outside the area."),
        T("はやぶさは全席指定。座席を取ってから乗ります（無料）。", "The Hayabusa is all-reserved: get a (free) seat ticket before boarding."),
        T("登別駅から温泉街へのバスと、函館の市電は別料金です。", "The bus up to Noboribetsu Onsen and Hakodate's streetcars cost extra."),
    ],
    "sources": [("JR東日本 / JR East", "https://www.jreast.co.jp/en/multi/pass/easthokkaido.html")],
}

PASSES["arch"] = {
    "id": "arch", "who": T("JR東日本・JR西日本", "JR East & JR West"),
    "name": T("北陸アーチパス", "Hokuriku Arch Pass"), "name_alt": T("Hokuriku Arch Pass", "北陸アーチパス"),
    "prices": [(7, 35000)],
    "best": T("東京から北陸新幹線で金沢へ、そのまま京都・大阪へ抜ける旅に。大糸線で白馬にも寄れます。",
              "Tokyo to Kanazawa on the Hokuriku Shinkansen, then on to Kyoto and Osaka. You can stop at Hakuba on the Oito Line."),
    "maps": ["kanazawa/", "kanazawa/#g-toyama", "hakuba/"],
    "points": [
        T("東京〜金沢（¥14,600）と金沢〜京都（¥7,720）を通り抜けるだけなら、きっぷの方が安くすみます（合わせて¥22,320）。富山や白馬への寄り道、関西での日帰りを重ねる人向けです。",
          "If you only ride Tokyo–Kanazawa (¥14,600) and Kanazawa–Kyoto (¥7,720), tickets are cheaper (¥22,320 together). It pays off when you add side trips to Toyama or Hakuba, or day trips around Kansai."),
        T("東海道新幹線（東京〜名古屋〜京都）は入りません。", "The Tokaido Shinkansen (Tokyo–Nagoya–Kyoto) is not included."),
        T("長野から白馬へのバスは入りません（松本から大糸線で）。", "The Nagano–Hakuba bus is not included (take the Oito Line from Matsumoto)."),
    ],
    "sources": [(SRC_W, "https://www.westjr.co.jp/travel-information/en/tickets-passes/other/hokuriku-arch-pass/")],
}

PASSES["east-pass"] = {
    "id": "east-pass", "who": T("JR東日本", "JR East"),
    "name": T("JR EAST PASS", "JR EAST PASS"), "name_alt": T("JR東日本のパス", "JR East's own pass"),
    "prices": [(5, 35000), (10, 50000)],
    "best": T("東京から長野・白馬や東北へ。このサイトのマップで行けるのは、いまは白馬だけです。",
              "Tokyo out to Nagano, Hakuba or Tohoku. Of the maps on this site, only Hakuba is on its network for now."),
    "maps": ["hakuba/"],
    "points": [
        T("外国のパスポートなら、短期滞在でなくても買えます。", "Any non-Japanese passport holder can buy it, not only short-term visitors."),
        T("長野から白馬へのバスは入りません。松本から大糸線で白馬へ。", "The Nagano–Hakuba bus is not included; take the Oito Line from Matsumoto."),
        T("北陸新幹線は上越妙高まで（金沢は入りません）。北海道新幹線も入りません。",
          "The Hokuriku Shinkansen only to Joetsumyoko (not Kanazawa), and no Hokkaido Shinkansen."),
    ],
    "sources": [("JR東日本 / JR East", "https://www.jreast.co.jp/en/multi/pass/eastpass.html")],
}

JRH = T("JR北海道", "JR Hokkaido")
SRC_H = ("JR北海道 / JR Hokkaido", "https://www.jrhokkaido.co.jp/global/english/ticket/railpass/")
H_PRICE_NOTE = T("先に買った場合の値段。北海道の駅で買うと¥1,000高くなります。", "Price when bought in advance; ¥1,000 more at a station in Hokkaido.")

PASSES["hokkaido-rail"] = {
    "id": "hokkaido-rail", "who": JRH,
    "name": T("北海道レールパス", "Hokkaido Rail Pass"), "name_alt": T("Hokkaido Rail Pass", "北海道レールパス"),
    "prices": [(5, 22000), (7, 28000), (10, 37000)], "price_note": H_PRICE_NOTE,
    "best": T("札幌から函館、旭川・美瑛まで、北海道のJRほぼ全部。余市にも。",
              "Nearly all of JR Hokkaido: from Sapporo to Hakodate, Asahikawa and Biei, and Yoichi too."),
    "maps": ["hakodate/", "otaru/", "yoichi/", "zenibako/", "sapporo-onsen/", "asahikawa/", "biei/", "daisetsuzan/"],
    "plans": [plan("5日間の例：札幌から函館と旭川へ", "5 days: Sapporo to Hakodate and Asahikawa", 22000, [
        day("札幌から函館へ", "Sapporo to Hakodate", [("sapporo-hakodate", 1)], "hakodate/"),
        day("函館から札幌へ", "Hakodate back to Sapporo", [("sapporo-hakodate", 1)]),
        day("札幌から旭川へ", "Sapporo to Asahikawa", [("sapporo-asahikawa", 1)], "asahikawa/"),
        day("美瑛へ往復", "Biei and back", [("asahikawa-biei", 2)], "biei/"),
        day("旭川から札幌へ", "Asahikawa back to Sapporo", [("sapporo-asahikawa", 1)]),
    ])],
    "points": [
        T("2026年3月14日から、JR北海道の特急は全車指定席。乗る前に座席を取ります（無料）。",
          "Since 14 Mar 2026 every JR Hokkaido limited express is all-reserved: book a (free) seat before you ride."),
        T("外国のパスポートなら、日本に住んでいても買えます（2025年4月から）。",
          "Any non-Japanese passport holder can buy it, even if living in Japan (since Apr 2025)."),
        T("バス（登別温泉・定山渓・青い池・旭岳・層雲峡）と、市電・地下鉄は入りません。",
          "Buses (to Noboribetsu Onsen, Jozankei, the Blue Pond, Asahidake, Sounkyo), streetcars and the subway are not included."),
        T("大雪の日は運休や本数が減ることがあります。冬は帰りの列車に余裕を。",
          "Heavy snow can cancel or thin out trains. In winter, leave slack before your last train."),
    ],
    "sources": [SRC_H],
}

PASSES["sapporo-furano"] = {
    "id": "sapporo-furano", "who": JRH,
    "name": T("札幌・富良野エリアパス", "Sapporo-Furano Area Pass"), "name_alt": T("Sapporo-Furano Area Pass", "札幌・富良野エリアパス"),
    "prices": [(4, 11000)], "price_note": H_PRICE_NOTE,
    "best": T("札幌を中心に、小樽と、旭川・美瑛・富良野まで。", "Sapporo, Otaru, and out to Asahikawa, Biei and Furano."),
    "maps": ["otaru/", "zenibako/", "asahikawa/", "biei/", "daisetsuzan/"],
    "plans": [plan("4日間の例", "4-day example", 11000, [
        day("新千歳空港から札幌へ、午後は小樽", "New Chitose Airport to Sapporo, Otaru in the afternoon", [("chitose-sapporo", 1), ("sapporo-otaru", 2)], "otaru/"),
        day("札幌から旭川へ", "Sapporo to Asahikawa", [("sapporo-asahikawa", 1)], "asahikawa/"),
        day("美瑛へ往復", "Biei and back", [("asahikawa-biei", 2)], "biei/"),
        day("旭川から札幌へ", "Asahikawa back to Sapporo", [("sapporo-asahikawa", 1)]),
    ])],
    "points": [
        T("余市は、小樽から先が別料金です。旭川から先の上川（層雲峡）も範囲の外。",
          "Yoichi: pay extra beyond Otaru. Kamikawa (for Sounkyo) is also beyond Asahikawa, outside the area."),
        T("どのバスにも乗れません。", "No buses at all."),
    ],
    "sources": [SRC_H],
}

PASSES["sapporo-noboribetsu"] = {
    "id": "sapporo-noboribetsu", "who": JRH,
    "name": T("札幌・登別エリアパス", "Sapporo-Noboribetsu Area Pass"), "name_alt": T("Sapporo-Noboribetsu Area Pass", "札幌・登別エリアパス"),
    "prices": [(4, 10000)], "price_note": H_PRICE_NOTE,
    "best": T("札幌・小樽と、登別温泉へ。", "Sapporo, Otaru and Noboribetsu Onsen."),
    "maps": ["otaru/", "zenibako/", "sapporo-onsen/"],
    "plans": [plan("4日間の例", "4-day example", 10000, [
        day("新千歳空港から札幌へ", "New Chitose Airport to Sapporo", [("chitose-sapporo", 1)]),
        day("登別温泉", "Noboribetsu Onsen", [("sapporo-noboribetsu", 2)], "sapporo-onsen/"),
        day("小樽", "Otaru", [("sapporo-otaru", 2)], "otaru/"),
        day("銭函と朝里、そのあと空港へ", "Zenibako and Asari, then to the airport", [("sapporo-zenibako", 2), ("chitose-sapporo", 1)], "zenibako/"),
    ])],
    "points": [
        T("登別駅から温泉街へは道南バス（別料金）。", "From Noboribetsu Station to the onsen town is a Donan Bus (extra)."),
        T("定山渓はバスでしか行けないので、このパスは使えません。", "Jozankei is bus-only, so this pass doesn't help there."),
    ],
    "sources": [SRC_H],
}

PASSES["kyushu-north"] = {
    "id": "kyushu-north", "who": T("JR九州", "JR Kyushu"),
    "name": T("JR九州レールパス（北部九州）", "JR Kyushu Rail Pass (Northern Kyushu)"), "name_alt": T("JR Kyushu Rail Pass, Northern Kyushu", "JR九州レールパス 北部九州"),
    "prices": [(3, 15000), (5, 17000)],
    "price_note": T("駅・旅行会社での値段。JR九州の公式サイトで先に買うと¥1,000安くなります。", "Station / travel agency price. ¥1,000 less if booked in advance on JR Kyushu's official site."),
    "best": T("博多から熊本へ新幹線で往復するだけで、ほぼ元が取れます。阿蘇・門司港にも。",
              "A Shinkansen round trip from Hakata to Kumamoto almost covers it on its own. Aso and Mojiko too."),
    "maps": ["kumamoto/", "aso/", "mojiko/"],
    "plans": [plan("3日間の例（公式サイトで先に買った場合）", "3 days (booked in advance online)", 14000, [
        day("熊本城と熊本の町", "Kumamoto Castle and the city", [("hakata-kumamoto", 2)], "kumamoto/"),
        day("門司港と下関", "Mojiko and Shimonoseki", [("hakata-mojiko", 2)], "mojiko/"),
        day("阿蘇（熊本から豊肥本線）", "Aso (Hohi Line from Kumamoto)", [("hakata-kumamoto", 2), ("kumamoto-aso", 2)], "aso/"),
    ])],
    "points": [
        T("博多〜小倉の新幹線は入りません（特急ソニックか快速で）。", "The Hakata–Kokura Shinkansen is not included (take the Sonic express or a rapid train)."),
        T("唐津・糸島へは地下鉄（姪浜まで）が別料金。太宰府・柳川へ行く西鉄、阿蘇の中のバスも入りません。",
          "To Karatsu or Itoshima the subway to Meinohama costs extra. Nishitetsu (Dazaifu, Yanagawa) and the buses around Aso are not included."),
        T("阿蘇の日の運賃は、熊本〜阿蘇の普通列車の分だけ数えています（特急に乗ると、きっぷならもっと高くなります）。",
          "For the Aso day we only counted the local-train fare from Kumamoto (an express costs more on normal tickets)."),
        T("無料の指定席は6回まで。", "Up to 6 free seat reservations."),
    ],
    "sources": [("JR九州 / JR Kyushu", "https://www.jrkyushu.co.jp/english/railpass/railpass.html")],
}

PASSES["all-shikoku"] = {
    "id": "all-shikoku", "who": T("JR四国と四国の鉄道", "JR Shikoku and Shikoku's railways"),
    "name": T("ALL SHIKOKU Rail Pass", "ALL SHIKOKU Rail Pass"), "name_alt": T("オール四国レールパス", "All-Shikoku rail pass"),
    "prices": [(3, 15000), (7, 23000)],
    "price_note": T("2026年12月1日からの値段で、指定席も無料になります（11月30日までに買ったものは3日間¥12,000、指定席は有料）。",
                    "Prices from 1 Dec 2026, now with free reserved seats (passes bought by 30 Nov: 3 days ¥12,000, reserved seats extra)."),
    "best": T("松山から高知・久礼・いの町、高松まで、四国の電車に乗り放題。", "Unlimited trains around Shikoku: Matsuyama to Kochi, Kure, Ino and Takamatsu."),
    "maps": ["shikoku/", "shikoku/#g-kochi", "shikoku/#g-kure", "shikoku/#g-ino", "shikoku/#g-takamatsu"],
    "plans": [plan("3日間の例", "3-day example", 15000, [
        day("松山から高知へ（特急）", "Matsuyama to Kochi by express", [("matsuyama-kochi", 1)], "shikoku/#g-kochi"),
        day("久礼の市場と、いの町", "Kure market and Ino", [("kochi-kure", 2), ("kochi-ino", 2)], "shikoku/#g-kure"),
        day("高知から松山へ", "Kochi back to Matsuyama", [("matsuyama-kochi", 1)]),
    ])],
    "points": [
        T("高知へ行くだけなら、高速バス（約2時間40分・¥4,000、パスの対象外）の方が速くて安いです。JRは多度津で乗り換えて約4時間15分。",
          "If Kochi is the only goal, the highway bus (about 2 h 40 min, ¥4,000, not covered) is faster and cheaper. By JR it takes about 4 h 15 min with a change at Tadotsu."),
        T("道後温泉へ行く伊予鉄の路面電車は、2026年3月7日からパスの対象外です。",
          "Since 7 Mar 2026 the Iyotetsu tram to Dogo Onsen is no longer covered."),
        T("仁淀ブルーへのバスは別料金です。", "Buses to the Niyodo Blue spots cost extra."),
    ],
    "sources": [("JR四国 / JR Shikoku", "https://www.jr-shikoku.co.jp/global/en/news/pdf/20261029_all-shikoku-rail-pass.pdf")],
}

GROUPS = [
    {"id": "g-kansai", "title": T("京都・大阪に泊まって回る", "Based in Kyoto or Osaka"), "en_small": "From Kyoto & Osaka",
     "note": T("京都・大阪のホテルから日帰りで行けるパス。京都から新大阪までは新幹線ではなくJR京都線の新快速（約25分）で行き、新大阪から新幹線に乗ります。",
               "Passes for day trips from a hotel in Kyoto or Osaka. From Kyoto, ride the JR Kyoto Line Special Rapid to Shin-Osaka (about 25 min) and board the Shinkansen there."),
     "passes": ["kansai-hiroshima", "kansai-wide", "kansai-area", "kansai-sanin", "kansai-hokuriku", "takayama-hokuriku"]},
    {"id": "g-long", "title": T("広島・九州・四国まで、1週間かけて", "A week out to Hiroshima, Kyushu or Shikoku"), "en_small": "One week, further west",
     "note": T("7日間のパス。関西から西へ進んで、そのまま福岡や四国から帰る旅にも。", "7-day passes. Head west from Kansai and fly home from Fukuoka or Shikoku if you like."),
     "passes": ["sanyo-sanin", "setouchi", "ssnk", "all-area"]},
    {"id": "g-tokyo", "title": T("東京とつなぐ", "Linking with Tokyo"), "en_small": "From Tokyo",
     "note": T("JR東日本のパスと、JR東日本と一緒に出しているパス。東京から函館・札幌へ、または北陸を通って京都へ。",
               "JR East's pass and the passes it shares with other JR companies: Tokyo to Hakodate and Sapporo, or through Hokuriku to Kyoto."),
     "passes": ["east-south-hokkaido", "arch", "east-pass"]},
    {"id": "g-hokkaido", "title": T("北海道で", "In Hokkaido"), "en_small": "Hokkaido",
     "note": None, "passes": ["hokkaido-rail", "sapporo-furano", "sapporo-noboribetsu"]},
    {"id": "g-kyushu", "title": T("九州で", "In Kyushu"), "en_small": "Kyushu",
     "note": T("関西から九州まで来るなら、上の「山陽・山陰・北部九州パス」も。", "Coming all the way from Kansai? See the Sanyo-San'in Northern Kyushu Pass above."),
     "passes": ["kyushu-north"]},
    {"id": "g-shikoku", "title": T("四国で", "In Shikoku"), "en_small": "Shikoku",
     "note": T("関西・岡山から松山・高松へ行くなら、上の「瀬戸内エリアパス」も。", "Coming from Kansai or Okayama to Matsuyama or Takamatsu? See the Setouchi Area Pass above."),
     "passes": ["all-shikoku"]},
]

TIPS = [
    T("ほとんどのパスは、外国のパスポートで「短期滞在」として入国した人だけが買えます（日本のパスポートの人は使えません）。北海道のパスとJR EAST PASSは、日本に住む外国の人も買えます。",
      "Most passes are only for people who entered Japan on a non-Japanese passport as a Temporary Visitor (Japanese passport holders can't use them). The Hokkaido passes and the JR EAST PASS are also open to foreign residents."),
    T("日にちは続けて使います（0時〜24時）。JR西日本のパスは、受け取ったあとは始まりの日を変えられません。",
      "Days run back to back, midnight to midnight. With JR West passes the start date can't be changed once issued."),
    T("京都〜新大阪の東海道新幹線は、地域のパスでは乗れません（JR東海の区間です）。京都からはJR京都線の新快速で新大阪へ。",
      "No regional pass covers the Tokaido Shinkansen between Kyoto and Shin-Osaka (it belongs to JR Central). From Kyoto, take the JR Kyoto Line Special Rapid to Shin-Osaka."),
    T("私鉄・地下鉄・市バス（京阪・阪急・近鉄・南海・京都市バスなど）には乗れません。このサイトのマップは京阪や阪急で書いたものもあるので、パスで行くときの乗り方をカードの下に書きました。",
      "Private railways, subways and city buses (Keihan, Hankyu, Kintetsu, Nankai, Kyoto City Bus…) are not covered. Some maps on this site use Keihan or Hankyu, so each card notes how to get there by JR."),
    T("買い方：多くはJRの公式の予約サイト（JR-WEST ONLINE TRAIN RESERVATION など）で、使う日の1か月前から予約できます。受け取りは駅の券売機（ICチップつきのパスポート）か窓口で。",
      "Buying: most can be booked on JR's official booking sites (JR-WEST ONLINE TRAIN RESERVATION and others) from one month ahead, then picked up at a station machine (passport with an IC chip) or ticket office."),
    T("全国用のジャパン・レール・パスは7日間¥50,000（公式サイトで買う場合）。のぞみ・みずほには別の料金（京都・新大阪〜広島 ¥4,170）がいります。東京〜京都の往復も入れて広く回る人向けで、京都・大阪を拠点にするなら、地域のパスの方がずっと安くすみます。",
      "The nationwide Japan Rail Pass is ¥50,000 for 7 days (official site). Nozomi and Mizuho need an extra ticket (Kyoto or Shin-Osaka to Hiroshima: ¥4,170). It suits a wide loop including Tokyo–Kyoto and back; based in Kyoto or Osaka, a regional pass is far cheaper."),
    T("きっぷとの比べ方：2026年12月の平日（通常期）、おとな、特急・新幹線は指定席の金額を、乗換案内（ジョルダン）で調べました。春休み・夏休み・年末年始などは少し高くなります。",
      "How we compared: adult fares on a weekday in Dec 2026 (regular season), reserved seats on expresses and Shinkansen, from the Jorudan route planner. Peak seasons cost a little more."),
]
TIPS_SRC = [("ジャパン・レール・パス / Japan Rail Pass", "https://japanrailpass.net/en/purchase/price/")]

FOOT = T("料金・乗れる範囲は2026年11月29日に各社の公式サイトで確かめました。変わることがあるので、買う前に公式サイトを見てください。",
         "Prices and coverage checked on each company's official site on 29 Nov 2026. They can change, so check the official page before you buy.")
