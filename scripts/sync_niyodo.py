#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を niyodo/ に写し、仁淀ブルーの1日用の差分をかけ直す。

使い方: python3 scripts/sync_niyodo.py   （データを直したときは、先に python3 scripts/build_niyodo_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースの名前だけこのマップ用に書き換える（形は scripts/sync_hakodate.py と同じ）：
    nikobuchi ＝ にこ淵（毎日。data/routes/niyodo.json。何も選んでいなければこれ）
    nakatsu   ＝ 中津渓谷（月〜土。data/routes/niyodo-nakatsu.json）
  ?course=nakatsu でも開ける。ボタンの文言は niyodo/js/i18n.js の courseNikobuchi・courseNakatsu、紹介ページは introFor.nikobuchi・introFor.nakatsu
- 「行った」印・選んだ場所の保存キーはコースごとに kyoto-maps-niyodo-…-nikobuchi / -nakatsu
- niyodo/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='niyodo', i18n='NIYODO_I18N', count=6, data_v=1, bump=101,
    head='仁淀ブルーの1日（高知から車なしで）',
    title='仁淀ブルーの1日｜にこ淵・中津渓谷を高知から路線バスで Niyodo Blue MAP',
    desc='高知のホテルから車なしで行く仁淀ブルー。路線バスと歩きで青い滝つぼ・にこ淵へ、帰りは土佐和紙の道の駅でお昼と紙すき、伊野の町と仁淀川。もう1つのコースはJRとバスで中津渓谷へ、宿でお昼、雨竜の滝。バスの時刻、運休の日、3か所を回る観光タクシーのことつき。Niyodo Blue without a car, from a Kochi hotel: a local bus and a walk to the blue pool of Nikobuchi, lunch and paper-making at a washi roadside station, and the town of Ino by the river; or JR and a small bus to Nakatsu Gorge and Uryu Falls. Bus times, days without service and the sightseeing taxi for all three spots.',
    main='仁淀ブルーの1日', alt='Niyodo Blue', sub='にこ淵・中津渓谷 Niyodo Blue MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})

s = ''


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)


# app.js（コースの名前を early / late から nikobuchi / nakatsu に）
APP = f'{R}/niyodo/js/app.js'
s = open(APP, encoding='utf-8').read()
rep("niyodo.json と niyodo-early.json（コースで読み分ける。", "niyodo.json と niyodo-nakatsu.json（コースで読み分ける。")
rep("違いは scripts/sync_higashiyama.py の説明を参照", "違いは scripts/sync_niyodo.py と scripts/sync_higashiyama.py の説明を参照")
rep("""  // コース: early（早朝に出発）か late（9〜10時に出発）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=early でも開ける
""", """  // コース: nikobuchi（にこ淵）か nakatsu（中津渓谷）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=nakatsu でも開ける
""")
rep("""  var course = { id: (location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE) };
  if (course.id !== 'early') course.id = 'late';
  course.file = 'niyodo' + (course.id === 'early' ? '-early' : '') + '.json';
""", """  var COURSE_FILES = { nikobuchi: 'niyodo.json', nakatsu: 'niyodo-nakatsu.json' };
  var course = { id: (location.search.match(/[?&]course=(nikobuchi|nakatsu)/) || [])[1] || load(KEY_COURSE) };
  if (!COURSE_FILES.hasOwnProperty(course.id)) course.id = 'nikobuchi';
  course.file = COURSE_FILES[course.id];
""")
# ?course= つきのアドレスから切り替えても、選んだほうで読み直す
rep("    history.replaceState(null, '', location.pathname + '#list');", "    history.replaceState(null, '', location.pathname + '?course=' + c + '#list');")
open(APP, 'w', encoding='utf-8').write(s)

# index.html（ボタンの文言）
PAGE = f'{R}/niyodo/index.html'
s = open(PAGE, encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m
rep(m.group(0),
    '    <p class="sw-label" data-t="swCourse">コース</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="コース">\n'
    '      <button type="button" data-course="nikobuchi" data-t="courseNikobuchi">にこ淵\n毎日</button>\n'
    '      <button type="button" data-course="nakatsu" data-t="courseNakatsu">中津渓谷\n月〜土</button>\n'
    '    </div>\n')
open(PAGE, 'w', encoding='utf-8').write(s)
print('patched niyodo (course: nikobuchi / nakatsu)')
