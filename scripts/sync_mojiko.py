#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を mojiko/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_mojiko.py   （データを直したときは、先に python3 scripts/build_mojiko_data.py）
- 共通の差分（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）は
  scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、門司港だけの差分をかける（形は scripts/sync_yoichi.py と同じ）:
  - コースは2つ（scripts/build_mojiko_data.py が作る）。early / late はコース切り替えの仕組みの名前を借りているだけ
      late  （金・土・日・祝：唐戸市場の馬関街と潮風号のある日）= data/routes/mojiko.json
      early （月〜木）= data/routes/mojiko-weekday.json
    ?course=early などでも開ける。ボタンの文言は mojiko/js/i18n.js の courseLate・courseEarly
  - コースを選んだことがない人には、曜日で最初のコースを決める：金・土・日は late、月〜木は early（祝日は判定しないので、ボタンで選ぶ）
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-mojiko-visited-late など）
- mojiko/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='mojiko', i18n='MOJIKO_I18N', count=12, data_v=2, bump=102,
    head='門司港と下関（福岡から日帰り）',
    title='門司港と下関｜福岡から日帰り 唐戸市場・関門海峡・門司港レトロ Mojiko & Shimonoseki MAP',
    desc='福岡から日帰りの門司港と下関。船で関門海峡を渡って唐戸市場の寿司と赤間神宮、門司港レトロの町並みと九州鉄道記念館、トロッコ列車で関門橋の下の和布刈神社、海の下を歩く関門トンネル人道、焼きカレーと展望室の夜景。金土日・祝のコースと月〜木のコース、電車・船・バスの時刻つき。A day trip from Fukuoka to Mojiko and Shimonoseki: the ferry across the Kanmon Strait to Karato Market sushi and Akama Shrine, Mojiko Retro and the railway museum, the trolley to Mekari Shrine under Kanmon Bridge, the undersea footpath, yaki-curry and the night view, with weekend and weekday courses.',
    main='門司港と下関', alt='Mojiko & Shimonoseki', sub='福岡から日帰り Mojiko MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/mojiko/js/app.js', [
    ("mojiko.json と mojiko-early.json（コースで読み分ける。",
     "mojiko.json と mojiko-weekday.json（コースで読み分ける。"),
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_mojiko.py と scripts/sync_higashiyama.py の説明を参照"),
    ("  if (course.id !== 'early') course.id = 'late';\n  course.file = 'mojiko' + (course.id === 'early' ? '-early' : '') + '.json';",
     """  // コースを選んだことがない人には、曜日で最初のコースを決める（金・土・日は馬関街と潮風号のある late、月〜木は early。scripts/sync_mojiko.py）
  if (!course.id) {
    var wd = new Date().getDay();
    course.id = wd === 0 || wd === 5 || wd === 6 ? 'late' : 'early';
  }
  if (course.id !== 'early') course.id = 'late';
  course.file = course.id === 'early' ? 'mojiko-weekday.json' : 'mojiko.json';"""),
])
fix(f'{R}/mojiko/index.html', [(
    '    <p class="sw-label" data-t="swCourse">出発時間</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="出発時間">\n'
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '    <p class="sw-label" data-t="swCourse">行く日</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="行く日">\n'
    '      <button type="button" data-course="late" data-t="courseLate">金・土・日・祝\n市場の寿司と潮風号</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">月〜木\n海の下を歩いて九州へ</button>\n')])
print('mojiko: weekday default, file names and button order applied')
