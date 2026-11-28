#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を fukuoka-city/ に写し、福岡市内のマップ用の差分をかけ直す。

使い方: python3 scripts/sync_fukuoka_city.py   （データを直したときは、先に python3 scripts/build_fukuoka_city_data.py）
- 共通の差分（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）は
  scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、このマップだけの差分をかける（形は scripts/sync_yoichi.py と同じ）:
  - コースは2つ（scripts/build_fukuoka_city_data.py が作る）。early / late はコース切り替えの仕組みの名前を借りているだけ
      late  （9〜10時に出る：博多旧市街・天神・福岡城・大濠公園・ももち・中洲。最初に開く）= data/routes/fukuoka-city.json
      early （能古島へ渡る：フェリーで島の花畑、午後はももちと中洲）                    = data/routes/fukuoka-city-noko.json
    ?course=early でも開ける。ボタンの文言は fukuoka-city/js/i18n.js の courseLate・courseEarly
  - 一覧の上のボタンは「9〜10時に出る」を先（左）に
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-fukuoka-city-visited-late など）
- fukuoka-city/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
- 置き換え先が見つからないと途中で止まる（そのときはこのスクリプトを直す）
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='fukuoka-city', i18n='FUKUOKA_CITY_I18N', count=10, data_v=1, bump=101,
    head='福岡市内の1日（博多・天神・大濠・ももち・中洲）',
    title='福岡｜博多・天神から1日 寺町・福岡城・大濠公園・福岡タワーの夕日・中洲の屋台 Fukuoka MAP',
    desc='博多駅・天神から1日で回る福岡。朝は博多旧市街の東長寺と櫛田神社、お昼は揚げたての天ぷら、午後は福岡城跡と大濠公園、博物館と福岡タワーの夕日、夜はキャナルシティの噴水と中洲の屋台。フェリーで能古島の花畑へ渡るコースも。地下鉄・バスの時刻、休みの日、屋台の注意つき。A day in Fukuoka from Hakata or Tenjin: the old temple quarter and Kushida Shrine, tempura for lunch, the castle ruins and Ohori Park, the city museum and sunset from Fukuoka Tower, then the Canal City fountains and the Nakasu yatai, with a course by ferry to Nokonoshima Island, transit times, closing days and yatai tips.',
    main='福岡', alt='Fukuoka', sub='博多・天神から1日 Fukuoka MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/fukuoka-city/js/app.js', [
    ("fukuoka-city.json と fukuoka-city-early.json（コースで読み分ける。",
     "fukuoka-city.json と fukuoka-city-noko.json（コースで読み分ける。"),
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_fukuoka_city.py と scripts/sync_higashiyama.py の説明を参照"),
    ("  course.file = 'fukuoka-city' + (course.id === 'early' ? '-early' : '') + '.json';",
     "  course.file = course.id === 'early' ? 'fukuoka-city-noko.json' : 'fukuoka-city.json';"),
])
fix(f'{R}/fukuoka-city/index.html', [(
    '    <p class="sw-label" data-t="swCourse">出発時間</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="出発時間">\n'
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '    <p class="sw-label" data-t="swCourse">コース</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="コース">\n'
    '      <button type="button" data-course="late" data-t="courseLate">街なかの1日\n博多・天神・大濠・ももち</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">能古島へ渡る\n島の花畑と夕日</button>\n')])
open(f'{R}/fukuoka-city/css/style.css', 'a', encoding='utf-8').write("""/* 福岡市内: コースのボタンは2行 */
.coursesw button { min-height: 52px; font-size: 12.5px; white-space: pre-line; }
""")
print('fukuoka-city: course file names and button order applied')
