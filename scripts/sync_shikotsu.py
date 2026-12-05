#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を shikotsu/ に写し、支笏湖と千歳用の差分をかけ直す。

使い方: python3 scripts/sync_shikotsu.py   （データを直したときは、先に python3 scripts/build_shikotsu_data.py）
- 共通の差分（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）は
  scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、このマップだけの差分をかける（形は scripts/sync_otaru.py と scripts/sync_yoichi.py と同じ）:
  - コースは3つ（scripts/build_shikotsu_data.py が作る）。ボタンは横に3つ
      late    （札幌から日帰り・9時台に出る）            = data/routes/shikotsu.json
      airport （飛行機の日・空港に荷物を預けて）          = data/routes/shikotsu-airport.json
      hyoto   （千歳・支笏湖氷濤まつりの日）              = data/routes/shikotsu-hyoto.json
    ?course=airport などでも開ける。ボタンの文言は shikotsu/js/i18n.js の courseLate・courseAirport・courseHyoto
  - コースを選んだことがない人には、日付で最初のコースを決める：1月30日〜2月23日は hyoto、ほかは late
    （2027年のまつりの期間。次の年の期間が発表されたら HYOTO_FROM / HYOTO_TO と build の notices を直す）
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-shikotsu-visited-late など）
- shikotsu/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
- 置き換え先が見つからないと途中で止まる（そのときはこのスクリプトを直す）
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HYOTO_FROM, HYOTO_TO = 130, 223   # 月×100＋日（2027年の氷濤まつり 1/30〜2/23）
CFG = dict(
    id='shikotsu', i18n='SHIKOTSU_I18N', count=8, data_v=1, bump=101,
    head='支笏湖と千歳（札幌から日帰り・飛行機の日）',
    title='支笏湖と千歳｜札幌から日帰り・飛行機の日 支笏湖ブルーと氷濤まつり Lake Shikotsu MAP',
    desc='札幌から日帰りの支笏湖と千歳。千歳水族館で川の中のサケを見て、1日4往復のバスで支笏湖へ。山線鉄橋と支笏湖ブルー、ビジターセンター、湖畔の日帰り温泉。新千歳空港に荷物を預けて寄る「飛行機の日」のコースと、千歳・支笏湖氷濤まつり（2027年1月30日〜2月23日）の夜までのコースつき。バスの時刻、冬の歩き方、タトゥーや支払いの注意も。A day out from Sapporo to Lake Shikotsu and Chitose: salmon in the river at Chitose Aquarium, the bus to the lake, the red Yamasen Bridge and the clear blue water, the visitor centre and a lakeside hot spring, with a flight-day course that stores your bags at New Chitose Airport and an evening course for the 2027 ice festival.',
    main='支笏湖と千歳', alt='Lake Shikotsu & Chitose', sub='札幌から日帰り Lake Shikotsu MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})

s = ''


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)


# app.js
APP = f'{R}/shikotsu/js/app.js'
s = open(APP, encoding='utf-8').read()
rep("shikotsu.json と shikotsu-early.json（コースで読み分ける。",
    "shikotsu.json・shikotsu-airport.json・shikotsu-hyoto.json（コースで読み分ける。")
rep("違いは scripts/sync_higashiyama.py の説明を参照",
    "違いは scripts/sync_shikotsu.py と scripts/sync_higashiyama.py の説明を参照")
rep("""  // コース: early（早朝に出発）か late（9〜10時に出発）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=early でも開ける
""", """  // コース: late（札幌から日帰り）・airport（飛行機の日）・hyoto（氷濤まつりの日）。
  // コースごとにデータファイルが別で、スポットの番号も変わる。一覧の上のボタン（data-course）で切り替える。?course=airport でも開ける
""")
rep("""  var course = { id: (location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE) };
  if (course.id !== 'early') course.id = 'late';
  course.file = 'shikotsu' + (course.id === 'early' ? '-early' : '') + '.json';
""", f"""  var COURSE_FILES = {{ late: 'shikotsu.json', airport: 'shikotsu-airport.json', hyoto: 'shikotsu-hyoto.json' }};
  var course = {{ id: (location.search.match(/[?&]course=(late|airport|hyoto)/) || [])[1] || load(KEY_COURSE) }};
  // コースを選んだことがない人には、日付で最初のコースを決める（1月30日〜2月23日は氷濤まつりのコース。scripts/sync_shikotsu.py）
  if (!course.id) {{
    var today = new Date(), md = (today.getMonth() + 1) * 100 + today.getDate();
    course.id = md >= {HYOTO_FROM} && md <= {HYOTO_TO} ? 'hyoto' : 'late';
  }}
  if (!COURSE_FILES.hasOwnProperty(course.id)) course.id = 'late';
  course.file = COURSE_FILES[course.id];
""")
open(APP, 'w', encoding='utf-8').write(s)

# index.html（ボタンを3つに）
PAGE = f'{R}/shikotsu/index.html'
s = open(PAGE, encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m
rep(m.group(0),
    '    <p class="sw-label" data-t="swCourse">コース</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="コース">\n'
    '      <button type="button" data-course="late" data-t="courseLate">札幌から日帰り\n9時台に出る</button>\n'
    '      <button type="button" data-course="airport" data-t="courseAirport">飛行機の日\n空港に荷物を預けて</button>\n'
    '      <button type="button" data-course="hyoto" data-t="courseHyoto">氷濤まつりの日\n1/30〜2/23</button>\n'
    '    </div>\n')
open(PAGE, 'w', encoding='utf-8').write(s)

# css（ボタンは横に3つ、2行）
CSS = f'{R}/shikotsu/css/style.css'
open(CSS, 'a', encoding='utf-8').write("""/* 支笏湖と千歳: コースのボタンは横に3つ、2行 */
.coursesw { grid-template-columns: 1fr 1fr 1fr; }
.coursesw button { min-height: 52px; font-size: 12px; white-space: pre-line; }
.coursesw button + button { border-left: 1px solid var(--ink); }
""")
print('patched shikotsu (3 courses, festival default by date)')
