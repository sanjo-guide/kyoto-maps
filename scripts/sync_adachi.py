#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を adachi/ に写し、足立美術館（松江から1日）用の差分をかけ直す。

使い方: python3 scripts/sync_adachi.py   （データを直したときは、先に python3 scripts/build_adachi_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ：late＝9時台に出て安来でゆっくり（data/routes/adachi.json。温泉か安来節、夕方は松江で宍道湖の夕日）、
  early＝朝の足立美術館と午後の松江（adachi-early.json）。どちらも scripts/build_adachi_data.py が作る。最初は late で開く。?course=early でも開ける
- ボタンの文言は adachi/js/i18n.js の courseLate・courseEarly。ボタンは late を先（左）に
- 「行った」印・選んだ場所の保存キーはコースごとに kyoto-maps-adachi-…-late / -early
- adachi/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='adachi', i18n='ADACHI_I18N', count=6, data_v=1, bump=101,
    head='足立美術館（松江から1日）',
    title='足立美術館｜松江から1日 日本一の庭・さぎの湯温泉・安来節 Adachi Museum MAP',
    desc='松江から電車と無料シャトルバスで足立美術館へ。窓の額縁ごしに見る日本一の庭、館内の喫茶室でお昼、美術館の前のさぎの湯温泉か土日祝の安来節。夕方は松江に戻って宍道湖の夕日。朝の美術館と午後の松江城・堀川めぐりを1日で回るコースも。シャトルバスとJRの時刻つき。A day from Matsue to the Adachi Museum of Art by train and free shuttle: Japan’s top-ranked garden framed by the windows, lunch in the museum café, a soak at Saginoyu Onsen or a weekend Yasugi-bushi show, and sunset over Lake Shinji, with a course that adds Matsue Castle and the moat boats in the afternoon.',
    main='足立美術館', alt='Adachi Museum of Art', sub='松江から1日 Adachi MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/adachi/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照", "違いは scripts/sync_adachi.py と scripts/sync_higashiyama.py の説明を参照"),
])
fix(f'{R}/adachi/index.html', [(
    '    <p class="sw-label" data-t="swCourse">出発時間</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="出発時間">\n'
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '    <p class="sw-label" data-t="swCourse">1日の過ごし方</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="1日の過ごし方">\n'
    '      <button type="button" data-course="late" data-t="courseLate">安来でゆっくり\n温泉か安来節</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">朝に美術館\n午後は松江</button>\n')])
print('adachi: course buttons applied')
