#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を onomichi/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_onomichi.py   （データを直したときは、先に python3 scripts/build_onomichi_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースの名前だけこのマップ用に書き換える（岡山と同じ形）。東山などは early / late（出発時間）だが、尾道は旅の形で分けている：
    late ＝ 広島から日帰り（data/routes/onomichi.json。何も選んでいなければこれ）
    stop ＝ 京都・大阪から広島へ移る途中に立ち寄る（data/routes/onomichi-stop.json）
  ?course=stop でも開ける。ボタンの文言は onomichi/js/i18n.js の courseLate・courseStop、紹介ページは introFor.late・introFor.stop
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-onomichi-visited-late など）
- onomichi/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='onomichi', i18n='ONOMICHI_I18N', count=10, data_v=1, bump=101,
    head='尾道の1日（広島から・広島への途中に）',
    title='尾道の1日｜千光寺・坂の路地・浄土寺と西國寺・尾道ラーメン・夕暮れのPEAK Onomichi MAP',
    desc='坂と路地の町・尾道の1日。海沿いを歩いて国宝の浄土寺、大わらじの西國寺、本通り商店街と尾道ラーメン、天寧寺の三重塔と猫の細道、岩の上の千光寺、山頂の展望台PEAKで夕暮れ、晩ごはんはお好み焼き。広島から日帰りと、京都・大阪から広島へ移る途中に立ち寄るコース（荷物の預け方ときっぷの買い方つき）。A day in Onomichi, the hillside town: Jodo-ji and Saikoku-ji above the sea, the Hondori arcade and Onomichi ramen, the lanes and Cat Alley, Senko-ji on its rocks and sunset from the PEAK deck. A day trip from Hiroshima, or a stopover between Kyoto/Osaka and Hiroshima with luggage and ticket tips.',
    main='尾道の1日', alt='A day in Onomichi', sub='広島から・途中下車 Onomichi MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def patch(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


# コースの名前を early / late から stop / late に
patch(f'{R}/onomichi/js/app.js', [
    ("""   Data: ../data/routes/onomichi.json と onomichi-early.json（コースで読み分ける。写真は ../images/onomichi/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py の説明を参照""",
     """   Data: ../data/routes/onomichi.json と onomichi-stop.json（コースで読み分ける。写真は ../images/onomichi/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py と scripts/sync_onomichi.py の説明を参照"""),
    ("""  // コース: early（早朝に出発）か late（9〜10時に出発）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=early でも開ける""",
     """  // コース: late（広島から日帰り）か stop（京都・大阪から広島へ移る途中に立ち寄る）。コースごとにデータファイルが別。
  // 一覧の上のボタン（data-course）で切り替える。?course=stop でも開ける"""),
    ("(location.search.match(/[?&]course=(early|late)/) || [])[1]", "(location.search.match(/[?&]course=(stop|late)/) || [])[1]"),
    ("  if (course.id !== 'early') course.id = 'late';", "  if (course.id !== 'stop') course.id = 'late';"),
    ("  course.file = 'onomichi' + (course.id === 'early' ? '-early' : '') + '.json';", "  course.file = 'onomichi' + (course.id === 'stop' ? '-stop' : '') + '.json';"),
    # ?course= つきのアドレスから切り替えても、選んだほうで読み直す
    ("    history.replaceState(null, '', location.pathname + '#list');", "    history.replaceState(null, '', location.pathname + '?course=' + c + '#list');"),
])
patch(f'{R}/onomichi/index.html', [
    ('    <p class="sw-label" data-t="swCourse">出発時間</p>\n'
     '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="出発時間">\n'
     '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
     '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
     '    <p class="sw-label" data-t="swCourse">旅の形</p>\n'
     '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="旅の形">\n'
     '      <button type="button" data-course="late" data-t="courseLate">広島から日帰り</button>\n'
     '      <button type="button" data-course="stop" data-t="courseStop">京都・大阪から\n広島への途中に</button>\n'),
])
print('patched onomichi (course: late / stop)')
