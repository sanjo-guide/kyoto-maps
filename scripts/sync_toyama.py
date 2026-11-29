#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を toyama/ に写し、富山（金沢から日帰り）用の差分をかけ直す。

使い方: python3 scripts/sync_toyama.py   （データを直したときは、先に python3 scripts/build_toyama_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ（early / late はコース切り替えの仕組みの名前を借りているだけ。どちらも金沢9:17発）：
    late  ＝路面電車で岩瀬へ（一年中。data/routes/toyama.json）
    early ＝運河の船で岩瀬へ（富岩水上ラインの運航期間だけ。data/routes/toyama-early.json）
  どちらも scripts/build_toyama_data.py が作る。?course=early でも開ける
- このマップだけの差分（sync_higashiyama.py を実行したあとにかける）:
  - 一覧の上のボタンは「路面電車で岩瀬へ」を先（左）に
  - コースを選んだことがない人には、日付で最初のコースを決める：船の運航期間（BOAT_FROM〜BOAT_TO）は船のコース、それ以外は路面電車のコース
    （2026年の運航期間 3/20〜11/23 から。2027年の期間が発表されたら BOAT_FROM / BOAT_TO と build の notices を直す）
- 「行った」印・選んだ場所の保存キーはコースごと（kyoto-maps-toyama-visited-late など）
- toyama/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOAT_FROM, BOAT_TO = 320, 1123   # 月×100＋日（富岩水上ラインの2026年の運航期間）

CFG = dict(
    id='toyama', i18n='TOYAMA_I18N', count=10, data_v=1, bump=101,
    head='富山（金沢から日帰り）',
    title='富山｜金沢から日帰り ガラス美術館・岩瀬・環水公園と寿司 Toyama MAP',
    desc='金沢から新幹線で22分の富山。木の吹き抜けのガラス美術館、お堀の富山城、路面電車で北前船の港町・岩瀬へ行って、蔵のビールと満寿泉の唎酒、夕方は運河の環水公園、晩ごはんは駅のまわりの寿司。3月下旬〜11月は運河の船で岩瀬へ行くコースも。電車の時刻、1日フリーきっぷ、休みの曜日つき。A day trip from Kanazawa to Toyama: the timber-lined Glass Art Museum, the castle by the moat, the tram to the old port of Iwase for craft beer and sake tasting, dusk at Kansui Park and sushi by the station, with a canal-boat course from late March to November.',
    main='富山', alt='Toyama', sub='金沢から日帰り Toyama MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/toyama/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_toyama.py と scripts/sync_higashiyama.py の説明を参照"),
    ("  if (course.id !== 'early') course.id = 'late';",
     f"""  // コースを選んだことがない人には、日付で最初のコースを決める（運河の船が動いている期間は船のコース。scripts/sync_toyama.py）
  if (!course.id) {{
    var today = new Date(), md = (today.getMonth() + 1) * 100 + today.getDate();
    course.id = md >= {BOAT_FROM} && md <= {BOAT_TO} ? 'early' : 'late';
  }}
  if (course.id !== 'early') course.id = 'late';"""),
])
fix(f'{R}/toyama/index.html', [(
    '    <p class="sw-label" data-t="swCourse">出発時間</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="出発時間">\n'
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '    <p class="sw-label" data-t="swCourse">岩瀬への行き方</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="岩瀬への行き方">\n'
    '      <button type="button" data-course="late" data-t="courseLate">路面電車で岩瀬へ\n一年中</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">運河の船で岩瀬へ\n3月下旬〜11月</button>\n')])
print('toyama: boat-season default and course buttons applied')
