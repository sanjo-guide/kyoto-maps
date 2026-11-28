#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を aso/ に写し、阿蘇（福岡から日帰り・1泊2日）用の差分をかけ直す。

使い方: python3 scripts/sync_aso.py   （データを直したときは、先に python3 scripts/build_aso_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースの名前だけこのマップ用に書き換える（形は scripts/sync_okayama.py と同じ）。旅の形で分けている：
    day  ＝ 福岡から日帰り（data/routes/aso.json。何も選んでいなければこれ）
    stay ＝ 阿蘇に1泊、2日目に南阿蘇（data/routes/aso-stay.json）
  ?course=stay でも開ける。ボタンの文言は aso/js/i18n.js の courseDay・courseStay、紹介ページは introFor.day・introFor.stay
- 「行った」印・選んだ場所の保存キーはコースごとに kyoto-maps-aso-…-day / -stay
- aso/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='aso', i18n='ASO_I18N', count=12, data_v=1, bump=101,
    head='阿蘇（福岡から日帰り・阿蘇に1泊）',
    title='阿蘇｜草千里・中岳・阿蘇神社と南阿蘇（福岡から電車とバスで） Aso MAP',
    desc='車なしで回る阿蘇の時間割。福岡から日帰りで、阿蘇神社の門前町でお昼、バスで米塚と阿蘇山上、草千里の草原、帰りに阿蘇駅の温泉。1泊すれば2日目に白川水源、苔の参道の上色見熊野座神社、南阿蘇鉄道。火口の規制の見方、冬のバス、ICカードが使えない区間、タトゥーの決まりまで。A car-free timetable for Aso from Fukuoka: lunch by Aso Shrine, the bus past Komezuka to the summit and the Kusasenri grassland, a bath by Aso Station; or stay a night and add the Shirakawa spring, the mossy Kamishikimi shrine and the Minamiaso Railway. Crater status, winter buses, IC-card limits and tattoo rules.',
    main='阿蘇', alt='Aso', sub='草千里・阿蘇山と南阿蘇 Aso MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def patch(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


# コースの名前を early / late から day / stay に
patch(f'{R}/aso/js/app.js', [
    ("""   Data: ../data/routes/aso.json と aso-early.json（コースで読み分ける。写真は ../images/aso/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py の説明を参照""",
     """   Data: ../data/routes/aso.json と aso-stay.json（コースで読み分ける。写真は ../images/aso/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py と scripts/sync_aso.py の説明を参照"""),
    ("""  // コース: early（早朝に出発）か late（9〜10時に出発）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=early でも開ける""",
     """  // コース: day（福岡から日帰り）か stay（阿蘇に1泊）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=stay でも開ける"""),
    ("(location.search.match(/[?&]course=(early|late)/) || [])[1]", "(location.search.match(/[?&]course=(day|stay)/) || [])[1]"),
    ("  if (course.id !== 'early') course.id = 'late';", "  if (course.id !== 'stay') course.id = 'day';"),
    ("  course.file = 'aso' + (course.id === 'early' ? '-early' : '') + '.json';", "  course.file = 'aso' + (course.id === 'stay' ? '-stay' : '') + '.json';"),
    # ?course= つきのアドレスから切り替えても、選んだほうで読み直す
    ("    history.replaceState(null, '', location.pathname + '#list');", "    history.replaceState(null, '', location.pathname + '?course=' + c + '#list');"),
])
patch(f'{R}/aso/index.html', [
    ('    <p class="sw-label" data-t="swCourse">出発時間</p>\n'
     '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="出発時間">\n'
     '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
     '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
     '    <p class="sw-label" data-t="swCourse">旅の形</p>\n'
     '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="旅の形">\n'
     '      <button type="button" data-course="day" data-t="courseDay">福岡から日帰り</button>\n'
     '      <button type="button" data-course="stay" data-t="courseStay">阿蘇に1泊</button>\n'),
])
print('patched aso (course: day / stay)')
