#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を kanazawa-city/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_kanazawa_city.py   （データを直したときは、先に python3 scripts/build_kanazawa_city_data.py）
- 共通の差分（コースの切り替え・写真のクレジット・要確認の一文・data.focus など）は scripts/sync_higashiyama.py にあり、
  ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、金沢市内だけの差分をかける（形は scripts/sync_kohoku.py と同じ）:
  - コースは3つ（scripts/build_kanazawa_city_data.py が作る）。ボタンは横に3つ
      east （9時半に出発：ひがし茶屋街と兼六園。最初に開く）= data/routes/kanazawa-city.json
      early（朝6時台に出発：早朝の兼六園から）          = data/routes/kanazawa-city-early.json
      west （9時半に出発：長町と美術館）                = data/routes/kanazawa-city-west.json
    ?course=early などでも開ける
  - 「選んで回る」はなし（data に plan がないので、回り方のボタンは出ない）
- 「行った」印・保存キーはコースごと（kyoto-maps-kanazawa-city-visited-east など）
- kanazawa-city/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
- 置き換え先が見つからないと途中で止まる（そのときはこのスクリプトを直す）
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='kanazawa-city', i18n='KANAZAWA_CITY_I18N', count=8, data_v=1, bump=101,
    head='金沢市内の1日（金沢駅から。ひがし茶屋街と兼六園／早朝の兼六園／長町と美術館）',
    title='金沢市内の1日｜ひがし茶屋街・兼六園・長町・21世紀美術館 Kanazawa City MAP',
    desc='金沢駅のまわりのホテルから回る金沢市内の1日。近江町市場で早めのお昼、主計町とひがし茶屋街、兼六園と金沢城、夕暮れの尾山神社。無料の早朝開園に合わせて朝6時台に出るコースと、長町・21世紀美術館・鈴木大拙館・忍者寺・にし茶屋街を回るコースも。バスの払い方、予約、休みつき。A day in Kanazawa from a hotel near the station: Omicho Market, the teahouse districts, Kenrokuen and the castle, Oyama Shrine at dusk; plus a dawn course for the garden’s free early opening and a course for Nagamachi, the 21st Century Museum, the D.T. Suzuki Museum, the Ninja Temple and Nishi Chaya.',
    main='金沢市内の1日', alt='A day in Kanazawa', sub='金沢 Kanazawa City MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})

s = ''


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)


# app.js
APP = f'{R}/kanazawa-city/js/app.js'
s = open(APP, encoding='utf-8').read()
rep("kanazawa-city.json と kanazawa-city-early.json（コースで読み分ける。",
    "kanazawa-city.json・kanazawa-city-early.json・kanazawa-city-west.json（コースで読み分ける。")
rep("違いは scripts/sync_higashiyama.py の説明を参照",
    "違いは scripts/sync_kanazawa_city.py と scripts/sync_higashiyama.py の説明を参照")
rep("""  // コース: early（早朝に出発）か late（9〜10時に出発）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=early でも開ける
""", """  // コース: east（ひがし茶屋街と兼六園）・early（早朝の兼六園から）・west（長町と美術館）。
  // コースごとにデータファイルが別で、スポットの番号も変わる。一覧の上のボタン（data-course）で切り替える。?course=early でも開ける
""")
rep("""  var course = { id: (location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE) };
  if (course.id !== 'early') course.id = 'late';
  course.file = 'kanazawa-city' + (course.id === 'early' ? '-early' : '') + '.json';
""", """  var COURSE_FILES = { east: 'kanazawa-city.json', early: 'kanazawa-city-early.json', west: 'kanazawa-city-west.json' };
  var course = { id: (location.search.match(/[?&]course=(east|early|west)/) || [])[1] || load(KEY_COURSE) };
  if (!COURSE_FILES.hasOwnProperty(course.id)) course.id = 'east';
  course.file = COURSE_FILES[course.id];
""")
open(APP, 'w', encoding='utf-8').write(s)

# index.html（ボタンを3つに）
PAGE = f'{R}/kanazawa-city/index.html'
s = open(PAGE, encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m
rep(m.group(0),
    '    <p class="sw-label" data-t="swCourse">コース</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="コース">\n'
    '      <button type="button" data-course="east" data-t="courseEast">9時半に出発\nひがし茶屋街と兼六園</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">朝6時台に出発\n早朝の兼六園から</button>\n'
    '      <button type="button" data-course="west" data-t="courseWest">9時半に出発\n長町と美術館</button>\n'
    '    </div>\n')
# 「選んで回る」がないので、回り方の見出しも出さない
rep('    <p class="sw-label" data-t="swMode">回り方</p>\n', '')
open(PAGE, 'w', encoding='utf-8').write(s)

# css（3つのボタンは2行の文字で、少し小さめ）
CSS = f'{R}/kanazawa-city/css/style.css'
open(CSS, 'a', encoding='utf-8').write("""/* 金沢市内: コースのボタンは横に3つ */
.coursesw button { min-height: 52px; font-size: 12.5px; }
""")
print('patched kanazawa-city (3 courses)')
