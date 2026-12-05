#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を yukimatsuri/ に写し、さっぽろ雪まつり用の差分をかけ直す。

使い方: python3 scripts/sync_yukimatsuri.py   （データを直したときは、先に python3 scripts/build_yukimatsuri_data.py）
- 共通の差分（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）は
  scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、雪まつりだけの差分をかける（形は scripts/sync_otaru.py と同じ）:
  - コースは2つ（scripts/build_yukimatsuri_data.py が作る）
      day   （朝から：昼の大通→つどーむ→テレビ塔で日の入り→夜の大通→すすきの。最初に開く）= data/routes/yukimatsuri.json
      night （夕方から：テレビ塔で日の入り→夜の大通→すすきの）                       = data/routes/yukimatsuri-night.json
    ?course=night などでも開ける。ボタンの文言は yukimatsuri/js/i18n.js の courseDay・courseNight
  - data.focus に skip（地図を開いたときに映さない番号。朝からのコースのつどーむ）を書ける
- 季節限定のマップ。会期の前後の表示は、データの notices（from / to）と rows（until）で切り替わる（build の説明を参照）
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-yukimatsuri-visited-day など）
- yukimatsuri/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
- 置き換え先が見つからないと途中で止まる（そのときはこのスクリプトを直す）
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='yukimatsuri', i18n='YUKIMATSURI_I18N', count=9, data_v=1, bump=101,
    head='さっぽろ雪まつり（大通・すすきの・つどーむ）',
    title='さっぽろ雪まつり｜大通の雪像・プロジェクションマッピング・すすきのの氷像 Sapporo Snow Festival MAP',
    desc='2027年2月4日〜11日のさっぽろ雪まつりを、札幌駅〜大通〜すすきののホテルから1日で。昼の大通会場の大雪像と国際雪像コンクール、つどーむの雪の滑り台、テレビ塔から見る日の入り、夜のプロジェクションマッピング、すすきのの氷像と晩ごはん。夕方から回るコースも。寒さと足もと、荷物の預け先、地下鉄とシャトルバスの時刻つき。The Sapporo Snow Festival (4–11 February 2027) in one day from a hotel by Sapporo Station, Odori or Susukino: the giant sculptures and the international contest by day, the snow slides at Tsudome, sunset from the TV Tower, projection mapping after dark, and the Susukino ice sculptures with dinner, plus a late-afternoon course, cold-weather tips, bag drops and subway and shuttle times.',
    main='さっぽろ雪まつり', alt='Sapporo Snow Festival', sub='札幌 Snow Festival MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})

s = ''


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)


# app.js
APP = f'{R}/yukimatsuri/js/app.js'
s = open(APP, encoding='utf-8').read()
rep("yukimatsuri.json と yukimatsuri-early.json（コースで読み分ける。",
    "yukimatsuri.json と yukimatsuri-night.json（コースで読み分ける。")
rep("違いは scripts/sync_higashiyama.py の説明を参照",
    "違いは scripts/sync_yukimatsuri.py と scripts/sync_higashiyama.py の説明を参照")
rep("""  // コース: early（早朝に出発）か late（9〜10時に出発）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=early でも開ける
""", """  // コース: day（朝から）・night（夕方から）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=night でも開ける
""")
rep("""  var course = { id: (location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE) };
  if (course.id !== 'early') course.id = 'late';
  course.file = 'yukimatsuri' + (course.id === 'early' ? '-early' : '') + '.json';
""", """  var COURSE_FILES = { day: 'yukimatsuri.json', night: 'yukimatsuri-night.json' };
  var course = { id: (location.search.match(/[?&]course=(day|night)/) || [])[1] || load(KEY_COURSE) };
  if (!COURSE_FILES.hasOwnProperty(course.id)) course.id = 'day';
  course.file = COURSE_FILES[course.id];
""")
# 地図を開いたときに映さない番号（data.focus.skip。朝からのコースのつどーむ）
rep("""    if (f) r = r.filter(function (x) { return x.no >= f.first && x.no <= f.last; });""",
    """    if (f) r = r.filter(function (x) { return x.no >= f.first && x.no <= f.last && !(f.skip && f.skip.indexOf(x.no) >= 0); });""")
open(APP, 'w', encoding='utf-8').write(s)

# index.html（コースのボタンを「朝から」「夕方から」に）
PAGE = f'{R}/yukimatsuri/index.html'
s = open(PAGE, encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m
rep(m.group(0),
    '    <p class="sw-label" data-t="swCourse">コース</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="コース">\n'
    '      <button type="button" data-course="day" data-t="courseDay">朝から\n雪像・つどーむ・夜</button>\n'
    '      <button type="button" data-course="night" data-t="courseNight">夕方から\n夜のライトアップ</button>\n'
    '    </div>\n')
open(PAGE, 'w', encoding='utf-8').write(s)
print('patched yukimatsuri (2 courses: day / night)')
