#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を matsue-city/ に写し、松江の城下町と宍道湖の夕日用の差分をかけ直す。

使い方: python3 scripts/sync_matsue_city.py   （データを直したときは、先に python3 scripts/build_matsue_city_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースの名前をこのマップ用に書き換える（形は scripts/sync_aso.py と同じ）。日の入りの時刻で分けている：
    winter ＝ 10〜2月（data/routes/matsue-city.json。日の入り16:55〜18:00）
    summer ＝ 3〜9月（data/routes/matsue-city-summer.json。日の入り18:00〜19:30）
  コースを選んだことがない人には、日付で最初のコースを決める（SUMMER_FROM〜SUMMER_TO は summer。形は scripts/sync_hieizan.py と同じ）。
  境目は、堀川めぐりの夏時間（3〜9月）・県立美術館の閉館（3〜9月は日没後30分）・レイクラインの夕日の便が切り替わる月に合わせた。
  ?course=summer でも開ける。ボタンの文言は matsue-city/js/i18n.js の courseWinter・courseSummer、紹介ページは introFor.winter・introFor.summer
- 「行った」印・選んだ場所の保存キーはコースごとに kyoto-maps-matsue-city-…-winter / -summer
- matsue-city/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = 'matsue-city'
SUMMER_FROM, SUMMER_TO = 301, 930   # 月×100＋日

CFG = dict(
    id=ID, i18n='MATSUE_CITY_I18N', count=9, data_v=1, bump=101,
    head='松江 城下町と宍道湖の夕日',
    title='松江｜国宝の天守・堀川めぐり・塩見縄手と宍道湖の夕日 Matsue MAP',
    desc='松江駅のホテルから1日。国宝の松江城の天守、こたつ船も出るお堀の遊覧船、武家屋敷と小泉八雲の旧居、茶室のお抹茶、京店を歩いて、宍道湖の夕日まで。日の入りの時刻に合わせた冬（10〜2月）と夏（3〜9月）の時間割、夕日のバスの時刻つき。A day in Matsue from a hotel by the station: the National Treasure castle keep, the moat boats, the samurai street and Lafcadio Hearn’s house, matcha in a tea house, and sunset over Lake Shinji, with winter and summer timetables set by the sunset and the sunset bus times.',
    main='松江 城下町と宍道湖の夕日', alt='Matsue: castle town & Lake Shinji', sub='松江 Matsue MAP')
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
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py と scripts/sync_matsue_city.py の説明を参照"""),
    ("""  // コース: early（早朝に出発）か late（9〜10時に出発）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=early でも開ける""",
     """  // コース: winter（10〜2月）か summer（3〜9月）。日の入りの時刻で時間割が変わる。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=summer でも開ける"""),
    ("(location.search.match(/[?&]course=(early|late)/) || [])[1]", "(location.search.match(/[?&]course=(winter|summer)/) || [])[1]"),
    ("  if (course.id !== 'early') course.id = 'late';",
     f"""  // コースを選んだことがない人には、日付で最初のコースを決める（3月1日〜9月30日は summer。scripts/sync_matsue_city.py）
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
