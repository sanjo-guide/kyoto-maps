#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を itoshima/ に写し、糸島のマップ用の差分をかけ直す。

使い方: python3 scripts/sync_itoshima.py   （データを直したときは、先に python3 scripts/build_itoshima_data.py）
- 共通の差分（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）は
  scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、このマップだけの差分をかける（形は scripts/sync_yoichi.py と同じ）:
  - コースは2つ（scripts/build_itoshima_data.py が作る）。early / late はコース切り替えの仕組みの名前を借りているだけ
      late  （芥屋の大門と二見ヶ浦。最初に開く）= data/routes/itoshima.json
      early （白糸の滝と二見ヶ浦）              = data/routes/itoshima-shiraito.json
    ?course=early でも開ける。ボタンの文言は itoshima/js/i18n.js の courseLate・courseEarly
  - 一覧の上のボタンは「芥屋の大門と二見ヶ浦」を先（左）に
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-itoshima-visited-late など）
- itoshima/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
- 置き換え先が見つからないと途中で止まる（そのときはこのスクリプトを直す）
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='itoshima', i18n='ITOSHIMA_I18N', count=5, data_v=1, bump=101,
    head='糸島の1日（芥屋の大門・白糸の滝・櫻井神社・二見ヶ浦）',
    title='糸島｜福岡から車なしで1日 芥屋の大門・白糸の滝・櫻井神社・二見ヶ浦の夕日 Itoshima MAP',
    desc='博多・天神から電車と路線バスで回る糸島の1日。玄武岩の岬と海の洞窟「芥屋の大門」（遊覧船）、山の白糸の滝とヤマメのお昼、森の中の櫻井神社、白い鳥居と夫婦岩の二見ヶ浦で夕日。昭和バスの時刻、冬の牡蠣小屋、帰りのバスつき。A car-free day in Itoshima from Hakata or Tenjin by train and local bus: the Keya no Oto sea cave and boat, Shiraito Falls with trout for lunch, Sakurai Shrine in the woods, and sunset at the white torii and Meoto-iwa rocks of Futamigaura, with bus times, winter oyster huts and the buses back.',
    main='糸島', alt='Itoshima', sub='福岡から車なしで1日 Itoshima MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/itoshima/js/app.js', [
    ("itoshima.json と itoshima-early.json（コースで読み分ける。",
     "itoshima.json と itoshima-shiraito.json（コースで読み分ける。"),
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_itoshima.py と scripts/sync_higashiyama.py の説明を参照"),
    ("  course.file = 'itoshima' + (course.id === 'early' ? '-early' : '') + '.json';",
     "  course.file = course.id === 'early' ? 'itoshima-shiraito.json' : 'itoshima.json';"),
])
fix(f'{R}/itoshima/index.html', [(
    '    <p class="sw-label" data-t="swCourse">出発時間</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="出発時間">\n'
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '    <p class="sw-label" data-t="swCourse">コース</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="コース">\n'
    '      <button type="button" data-course="late" data-t="courseLate">海の1日\n芥屋の大門と二見ヶ浦</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">山と海の1日\n白糸の滝と二見ヶ浦</button>\n')])
open(f'{R}/itoshima/css/style.css', 'a', encoding='utf-8').write("""/* 糸島: コースのボタンは2行 */
.coursesw button { min-height: 52px; font-size: 12.5px; white-space: pre-line; }
""")
print('itoshima: course file names and button order applied')
