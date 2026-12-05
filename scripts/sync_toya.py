#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を toya/ に写し、洞爺湖用の差分をかけ直す。

使い方: python3 scripts/sync_toya.py   （データを直したときは、先に python3 scripts/build_toya_data.py）
- 共通の差分（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）は
  scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、洞爺湖だけの差分をかける（形は scripts/sync_hakodate.py と同じ）:
  - コースは3つ（scripts/build_toya_data.py が作る）。ボタンは横に3つ
      day  （札幌から日帰り。最初に開く）          = data/routes/toya.json
      stop （札幌〜函館の移動の途中に洞爺で降りる） = data/routes/toya-stop.json
      stay （洞爺湖温泉に1泊）                      = data/routes/toya-stay.json
    ?course=stop などでも開ける。ボタンの文言は toya/js/i18n.js の courseDay・courseStop・courseStay
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-toya-visited-day など）
- toya/js/i18n.js はこのマップ専用なので触らない（直すときは直接直す）。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
- 置き換え先が見つからないと途中で止まる（そのときはこのスクリプトを直す）
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='toya', i18n='TOYA_I18N', count=12, data_v=1, bump=101,
    head='洞爺湖',
    title='洞爺湖｜有珠山ロープウェイ・昭和新山・遊覧船・洞爺湖温泉 Lake Toya MAP',
    desc='札幌から特急で約2時間の洞爺湖。有珠山ロープウェイで山の上へ、昭和新山、中島をめぐる遊覧船、2000年の噴火を伝える火山科学館、湖ぞいの足湯と日の入り、ホテルの日帰り入浴、冬の光のトンネルと春〜秋の毎晩の花火。札幌から日帰り、札幌〜函館の途中に寄る、洞爺湖温泉に1泊の3つのコース。バスの時刻、冬の休み、タトゥーのことつき。Lake Toya, about two hours from Sapporo by express: the Mt. Usu Ropeway, Showa-shinzan, the cruise around Nakajima, the volcano museum, the lakeside foot bath at sunset, hotel day baths, the winter light tunnel and nightly fireworks from spring to autumn. Three courses: a day trip from Sapporo, a stopover between Sapporo and Hakodate, and a night at Toyako Onsen, with bus times, winter closures and tattoo notes.',
    main='洞爺湖', alt='Lake Toya', sub='洞爺湖 Lake Toya MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})

s = ''


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)


# app.js
APP = f'{R}/toya/js/app.js'
s = open(APP, encoding='utf-8').read()
rep("toya.json と toya-early.json（コースで読み分ける。",
    "toya.json・toya-stop.json・toya-stay.json（コースで読み分ける。")
rep("違いは scripts/sync_higashiyama.py の説明を参照",
    "違いは scripts/sync_toya.py と scripts/sync_higashiyama.py の説明を参照")
rep("""  // コース: early（早朝に出発）か late（9〜10時に出発）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=early でも開ける
""", """  // コース: day（札幌から日帰り）・stop（札幌〜函館の途中に寄る）・stay（洞爺湖温泉に1泊）。
  // コースごとにデータファイルが別で、スポットの番号も変わる。一覧の上のボタン（data-course）で切り替える。?course=stop でも開ける
""")
rep("""  var course = { id: (location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE) };
  if (course.id !== 'early') course.id = 'late';
  course.file = 'toya' + (course.id === 'early' ? '-early' : '') + '.json';
""", """  var COURSE_FILES = { day: 'toya.json', stop: 'toya-stop.json', stay: 'toya-stay.json' };
  var course = { id: (location.search.match(/[?&]course=(day|stop|stay)/) || [])[1] || load(KEY_COURSE) };
  if (!COURSE_FILES.hasOwnProperty(course.id)) course.id = 'day';
  course.file = COURSE_FILES[course.id];
""")
open(APP, 'w', encoding='utf-8').write(s)

# index.html（ボタンを3つに）
PAGE = f'{R}/toya/index.html'
s = open(PAGE, encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m
rep(m.group(0),
    '    <p class="sw-label" data-t="swCourse">コース</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="コース">\n'
    '      <button type="button" data-course="day" data-t="courseDay">札幌から\n日帰り</button>\n'
    '      <button type="button" data-course="stop" data-t="courseStop">札幌〜函館の\n途中に寄る</button>\n'
    '      <button type="button" data-course="stay" data-t="courseStay">洞爺湖温泉に\n1泊</button>\n'
    '    </div>\n')
open(PAGE, 'w', encoding='utf-8').write(s)

# css（ボタンは横に3つ）
CSS = f'{R}/toya/css/style.css'
open(CSS, 'a', encoding='utf-8').write("""/* 洞爺湖: コースのボタンは横に3つ */
.coursesw { grid-template-columns: 1fr 1fr 1fr; }
.coursesw button { min-height: 52px; font-size: 12.5px; }
.coursesw button + button { border-left: 1px solid var(--ink); }
""")
print('patched toya (3 courses)')
