#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を shimanto/ に写し、四万十川と宇和島用の差分をかけ直す。

使い方: python3 scripts/sync_shimanto.py   （データを直したときは、先に python3 scripts/build_shimanto_data.py）
- 共通の差分（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）は
  scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、このマップだけの差分をかける（形は scripts/sync_otaru.py と同じ）:
  - コースは3つ（scripts/build_shimanto_data.py が作る）。ボタンは横に3つ
      late  （松山→高知、9時ごろ出発。最初に開く）              = data/routes/shimanto.json
      early （松山→高知、朝6:49発。しまんトロッコ2号の列車）     = data/routes/shimanto-early.json
      west  （高知→松山、9時半ごろ出発。しまんトロッコ1号の列車） = data/routes/shimanto-west.json
    ?course=west などでも開ける。ボタンの文言は shimanto/js/i18n.js の courseLate・courseEarly・courseWest
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-shimanto-visited-late-b など。2026-11-30 に魚浩鮮魚店を足して番号が変わったので末尾に -b）
- shimanto/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
- 置き換え先が見つからないと途中で止まる（そのときはこのスクリプトを直す）
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='shimanto', i18n='SHIMANTO_I18N', count=11, data_v=3, bump=102, keyv='-b',   # keyv: 2026-11-30 に魚浩鮮魚店を足して番号が変わった
    head='四万十川と宇和島（松山⇔高知を予土線で移る日）',
    title='四万十川と宇和島｜松山⇔高知を予土線・しまんトロッコで Shimanto &amp; Uwajima MAP',
    desc='松山から高知へ（または高知から松山へ）移る日を、予土線で四万十川に沿って。宇和島で江戸時代の天守と宇和島鯛めし、予土線の窓から四万十川と沈下橋、鰹の港町・久礼でお昼。しまんトロッコの運転日、1枚で途中下車できる乗車券、トイレのない車両、コインロッカーのある駅まで。A travel day between Matsuyama and Kochi along the Shimanto River on the Yodo Line: Uwajima’s original castle keep and sea bream rice, the river and its low bridges from the train, lunch in the bonito port of Kure, with Torocco running days, a stopover ticket, toilet-less cars and coin lockers.',
    main='四万十川と宇和島', alt='Shimanto &amp; Uwajima', sub='松山⇔高知 予土線の1日 Shimanto MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})

s = ''


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)


# app.js
APP = f'{R}/shimanto/js/app.js'
s = open(APP, encoding='utf-8').read()
rep("shimanto.json と shimanto-early.json（コースで読み分ける。",
    "shimanto.json・shimanto-early.json・shimanto-west.json（コースで読み分ける。")
rep("違いは scripts/sync_higashiyama.py の説明を参照",
    "違いは scripts/sync_shimanto.py と scripts/sync_higashiyama.py の説明を参照")
rep("""  // コース: early（早朝に出発）か late（9〜10時に出発）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=early でも開ける
""", """  // コース: late（松山→高知、9時ごろ）・early（松山→高知、朝6:49）・west（高知→松山、9時半ごろ）。
  // コースごとにデータファイルが別で、スポットの番号も変わる。一覧の上のボタン（data-course）で切り替える。?course=west などでも開ける
""")
rep("""  var course = { id: (location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE) };
  if (course.id !== 'early') course.id = 'late';
  course.file = 'shimanto' + (course.id === 'early' ? '-early' : '') + '.json';
""", """  var COURSE_FILES = { late: 'shimanto.json', early: 'shimanto-early.json', west: 'shimanto-west.json' };
  var course = { id: (location.search.match(/[?&]course=(late|early|west)/) || [])[1] || load(KEY_COURSE) };
  if (!COURSE_FILES.hasOwnProperty(course.id)) course.id = 'late';
  course.file = COURSE_FILES[course.id];
""")
# ?course= つきのアドレスから切り替えても、選んだほうで読み直す
rep("    history.replaceState(null, '', location.pathname + '#list');",
    "    history.replaceState(null, '', location.pathname + '?course=' + c + '#list');")
open(APP, 'w', encoding='utf-8').write(s)

# index.html（ボタンを3つに）
PAGE = f'{R}/shimanto/index.html'
s = open(PAGE, encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m
rep(m.group(0),
    '    <p class="sw-label" data-t="swCourse">向きと出発時間</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="向きと出発時間">\n'
    '      <button type="button" data-course="late" data-t="courseLate">松山→高知\n9時ごろ出発</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">松山→高知\n朝6:49発</button>\n'
    '      <button type="button" data-course="west" data-t="courseWest">高知→松山\n9時半ごろ出発</button>\n'
    '    </div>\n')
open(PAGE, 'w', encoding='utf-8').write(s)

# css（ボタンは横に3つ）
CSS = f'{R}/shimanto/css/style.css'
open(CSS, 'a', encoding='utf-8').write("""/* 四万十: コースのボタンは横に3つ */
.coursesw { grid-template-columns: 1fr 1fr 1fr; }
.coursesw button { min-height: 52px; font-size: 12.5px; }
.coursesw button + button { border-left: 1px solid var(--ink); }
""")
print('patched shimanto (3 courses)')
