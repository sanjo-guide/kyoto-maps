#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を izumo/ に写し、出雲大社と稲佐の浜（松江から一畑電車で1日）用の差分をかけ直す。

使い方: python3 scripts/sync_izumo.py   （データを直したときは、先に python3 scripts/build_izumo_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースの名前をこのマップ用に書き換える（形は scripts/sync_aso.py と同じ）。日の入りの時刻で分けている：
    winter ＝ 10〜2月（data/routes/izumo.json。稲佐の浜の夕日で終わる）
    summer ＝ 3〜9月（data/routes/izumo-summer.json。昼の稲佐の浜から松江に戻り、宍道湖の夕日）
  コースを選んだことがない人には、日付で最初のコースを決める（SUMMER_FROM〜SUMMER_TO は summer。形は scripts/sync_hieizan.py と同じ）。
  境目は matsue-city と同じ（県立美術館の閉館が3〜9月は日没後30分になり、レイクラインの夕日の便も切り替わる月）。
  ?course=summer でも開ける。ボタンの文言は izumo/js/i18n.js の courseWinter・courseSummer、紹介ページは introFor.winter・introFor.summer
- 「行った」印・選んだ場所の保存キーはコースごとに kyoto-maps-izumo-…-winter / -summer
- izumo/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = 'izumo'
SUMMER_FROM, SUMMER_TO = 301, 930   # 月×100＋日

CFG = dict(
    id=ID, i18n='IZUMO_I18N', count=9, data_v=1, bump=101,
    head='出雲大社と稲佐の浜（松江から1日）',
    title='出雲大社と稲佐の浜｜松江から一畑電車で1日 Izumo MAP',
    desc='松江から一畑電車の急行で出雲大社へ。大しめ縄の神楽殿と素鵞社、割子そばとぜんざい、古代出雲歴史博物館の宇豆柱、修理を終えた旧大社駅、稲佐の浜の夕日。冬（10〜2月）は浜の夕日で終わり、夏（3〜9月）は松江に戻って宍道湖の夕日へ。電車の時刻・最終・きっぷ・足湯の案内つき。A day from Matsue to Izumo Taisha by the Ichibata train: the giant rope, warigo soba and zenzai, the Uzubashira pillar at the Museum of Ancient Izumo, the restored old Taisha Station and sunset at Inasa Beach, with winter and summer timetables, last trains and tickets.',
    main='出雲大社と稲佐の浜', alt='Izumo Taisha & Inasa Beach', sub='松江から1日 Izumo MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def patch(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


patch(f'{R}/{ID}/js/app.js', [
    (f"""   Data: ../data/routes/{ID}.json と {ID}-early.json（コースで読み分ける。写真は ../images/{ID}/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py の説明を参照""",
     f"""   Data: ../data/routes/{ID}.json と {ID}-summer.json（コースで読み分ける。写真は ../images/{ID}/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py と scripts/sync_izumo.py の説明を参照"""),
    ("""  // コース: early（早朝に出発）か late（9〜10時に出発）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=early でも開ける""",
     """  // コース: winter（10〜2月）か summer（3〜9月）。日の入りの時刻で時間割が変わる。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=summer でも開ける"""),
    ("(location.search.match(/[?&]course=(early|late)/) || [])[1]", "(location.search.match(/[?&]course=(winter|summer)/) || [])[1]"),
    ("  if (course.id !== 'early') course.id = 'late';",
     f"""  // コースを選んだことがない人には、日付で最初のコースを決める（3月1日〜9月30日は summer。scripts/sync_izumo.py）
  if (course.id !== 'winter' && course.id !== 'summer') {{
    var today = new Date(), md = (today.getMonth() + 1) * 100 + today.getDate();
    course.id = md >= {SUMMER_FROM} && md <= {SUMMER_TO} ? 'summer' : 'winter';
  }}"""),
    (f"  course.file = '{ID}' + (course.id === 'early' ? '-early' : '') + '.json';", f"  course.file = '{ID}' + (course.id === 'summer' ? '-summer' : '') + '.json';"),
    ("    history.replaceState(null, '', location.pathname + '#list');", "    history.replaceState(null, '', location.pathname + '?course=' + c + '#list');"),
])
patch(f'{R}/{ID}/index.html', [
    ('    <p class="sw-label" data-t="swCourse">出発時間</p>\n'
     '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="出発時間">\n'
     '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
     '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
     '    <p class="sw-label" data-t="swCourse">季節（日の入り）</p>\n'
     '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="季節（日の入り）">\n'
     '      <button type="button" data-course="winter" data-t="courseWinter">10〜2月\n日の入り17時ごろ</button>\n'
     '      <button type="button" data-course="summer" data-t="courseSummer">3〜9月\n日の入り18〜19時台</button>\n'),
])
print(f'patched {ID} (course: winter / summer, default by date)')
