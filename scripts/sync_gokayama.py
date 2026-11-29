#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を gokayama/ に写し、五箇山・白川郷用の差分をかけ直す。

使い方: python3 scripts/sync_gokayama.py   （データを直したときは、先に python3 scripts/build_gokayama_data.py）
- 共通の差分（コースの切り替え・写真のクレジット・要確認の一文・data.focus など）は scripts/sync_higashiyama.py にあり、
  ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、このマップだけの差分をかける（形は scripts/sync_hakodate.py と同じ）:
  - コースは3つ（scripts/build_gokayama_data.py が作る）。ボタンは横に3つ
      late    （9時ごろに出発・予約なし：白川郷→菅沼→相倉。最初に開く）= data/routes/gokayama.json
      early   （金沢駅西口8:10の予約バスで朝の白川郷→菅沼→相倉）       = data/routes/gokayama-early.json
      nousaku （白川郷に行かない：能作の鋳物体験→相倉）                  = data/routes/gokayama-nousaku.json
    ?course=early などでも開ける。ボタンの文言は gokayama/js/i18n.js の courseLate・courseEarly・courseNousaku
- 「選んで回る」（data.plan）はないので、回り方のボタンは出ない
- 「行った」印・回り方の保存キーはコースごと（kyoto-maps-gokayama-visited-late など）
- gokayama/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
- 置き換え先が見つからないと途中で止まる（そのときはこのスクリプトを直す）
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='gokayama', i18n='GOKAYAMA_I18N', count=7, data_v=1, bump=101,
    head='五箇山（相倉・菅沼）と白川郷（金沢から日帰り）',
    title='五箇山と白川郷｜金沢から日帰り 相倉・菅沼・白川郷の合掌造り Gokayama &amp; Shirakawa-go MAP',
    desc='金沢から日帰りで、合掌造りの3つの集落を1日で。予約のいらない世界遺産バスで白川郷の展望台と集落、人の少ない五箇山の菅沼と相倉へ。朝8:10の予約バスで混む前の白川郷へ行くコースと、高岡の能作で鋳物を作って相倉へ行くコースも。バスの時刻、最終バス、フリーきっぷ、冬の注意つき。A day trip from Kanazawa to all three gassho-zukuri villages: Shirakawa-go’s viewpoint and lanes, then quieter Suganuma and Ainokura in Gokayama on the World Heritage Bus (no booking), with an early course on a booked bus and a slower course via the Nousaku foundry. Bus times, last buses, the free pass and winter tips.',
    main='五箇山と白川郷', alt='Gokayama &amp; Shirakawa-go', sub='金沢から日帰り Gokayama MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})

s = ''


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)


# app.js
APP = f'{R}/gokayama/js/app.js'
s = open(APP, encoding='utf-8').read()
rep("gokayama.json と gokayama-early.json（コースで読み分ける。",
    "gokayama.json・gokayama-early.json・gokayama-nousaku.json（コースで読み分ける。")
rep("違いは scripts/sync_higashiyama.py の説明を参照",
    "違いは scripts/sync_gokayama.py と scripts/sync_higashiyama.py の説明を参照")
rep("""  // コース: early（早朝に出発）か late（9〜10時に出発）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=early でも開ける
""", """  // コース: late（9時ごろ・予約なし）・early（8:10の予約バスで白川郷へ）・nousaku（能作と五箇山）。
  // コースごとにデータファイルが別で、スポットの番号も変わる。一覧の上のボタン（data-course）で切り替える。?course=early でも開ける
""")
rep("""  var course = { id: (location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE) };
  if (course.id !== 'early') course.id = 'late';
  course.file = 'gokayama' + (course.id === 'early' ? '-early' : '') + '.json';
""", """  var COURSE_FILES = { late: 'gokayama.json', early: 'gokayama-early.json', nousaku: 'gokayama-nousaku.json' };
  var course = { id: (location.search.match(/[?&]course=(late|early|nousaku)/) || [])[1] || load(KEY_COURSE) };
  if (!COURSE_FILES.hasOwnProperty(course.id)) course.id = 'late';
  course.file = COURSE_FILES[course.id];
""")
# ?course= つきのアドレスから切り替えても、選んだほうで読み直す
rep("    history.replaceState(null, '', location.pathname + '#list');", "    history.replaceState(null, '', location.pathname + '?course=' + c + '#list');")
# 「選んで回る」がないので、「回り方」の見出しも出さない
rep("    document.querySelector('.modesw:not(.coursesw)').hidden = !(data && data.plan);",
    "    document.querySelector('.modesw:not(.coursesw)').hidden = !(data && data.plan);\n"
    "    var swm = document.querySelector('[data-t=\"swMode\"]'); if (swm) swm.hidden = !(data && data.plan);")
open(APP, 'w', encoding='utf-8').write(s)

# index.html（ボタンを3つに）
PAGE = f'{R}/gokayama/index.html'
s = open(PAGE, encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m
rep(m.group(0),
    '    <p class="sw-label" data-t="swCourse">コース</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="コース">\n'
    '      <button type="button" data-course="late" data-t="courseLate">9時ごろ\n予約なし</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">8:10の\n予約バス</button>\n'
    '      <button type="button" data-course="nousaku" data-t="courseNousaku">能作と相倉\n白川郷なし</button>\n'
    '    </div>\n')
open(PAGE, 'w', encoding='utf-8').write(s)

# css（ボタンは横に3つ）
CSS = f'{R}/gokayama/css/style.css'
open(CSS, 'a', encoding='utf-8').write("""/* 五箇山: コースのボタンは横に3つ */
.coursesw { grid-template-columns: 1fr 1fr 1fr; }
.coursesw button { min-height: 52px; font-size: 12.5px; }
.coursesw button + button { border-left: 1px solid var(--ink); }
""")
print('patched gokayama (3 courses)')
