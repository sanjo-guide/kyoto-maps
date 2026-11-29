#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を toyooka/ に写し、このマップ用の差分をかけ直す。

使い方: python3 scripts/sync_toyooka.py   （データを直したときは、先に python3 scripts/build_toyooka_data.py）
- 2026-11-30 に作った「豊岡と出石の1日（豊岡に泊まって）」。コースは1つ（data/routes/toyooka.json）
- 差分のかけ方は scripts/sync_fukuoka_city.py の single_course()（中で scripts/sync_higashiyama.py を実行し、コースのボタンの段を消す）
- 「選んで回る」は data の plan（最初から「選んで回る」で開き、時間割どおりの場所が選んである）
- toyooka/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sync_fukuoka_city import single_course

single_course(dict(
    id='toyooka', i18n='TOYOOKA_I18N', count=11, data_v=1, bump=101,
    head='豊岡と出石の1日（玄武洞・出石皿そば・辰鼓楼・出石城跡・永楽館・カバンストリート・ふれあい公設市場）',
    title='豊岡と出石の1日｜玄武洞・出石皿そば・辰鼓楼・永楽館・カバンストリート Toyooka & Izushi MAP',
    desc='豊岡に泊まって、バスで回る1日。六角形の岩の柱が並ぶ玄武洞、時計台・辰鼓楼の城下町出石で皿そばのお昼、出石城跡の赤い鳥居、明治の芝居小屋・永楽館、夕方はかばんの町のカバンストリート、夜はのれんの並ぶふれあい公設市場。コウノトリの郷公園、夜の城崎温泉、夏の竹野浜も選べます。全但バスの時刻（現金のみ）と休みの曜日つき。A day by bus from Toyooka: the basalt columns of Genbudo, sara-soba lunch in the castle town of Izushi, the clock tower, the castle ruins and the Meiji-era Eirakukan theatre, bag shops on Caban Street and the lantern-lit Fureai market at night, with the stork park, evening baths in Kinosaki and Takeno beach as options.',
    main='豊岡と出石', alt='Toyooka & Izushi', sub='豊岡に泊まって Toyooka MAP'))
