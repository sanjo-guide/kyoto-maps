#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を kaga-onsen/ に写し、加賀温泉郷用の差分をかけ直す。

使い方: python3 scripts/sync_kaga_onsen.py   （データを直したときは、先に python3 scripts/build_kaga_onsen_data.py）
- 差分は東山マップと同じ（コースの切り替え・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースの名前だけこのマップ用に書き換える（形は scripts/sync_aso.py と同じ）：
    yamanaka ＝ 山中温泉と山代温泉（data/routes/kaga-onsen.json。何も選んでいなければこれ）
    natadera ＝ 那谷寺まで（data/routes/kaga-onsen-natadera.json）
  ?course=natadera でも開ける。ボタンの文言は kaga-onsen/js/i18n.js の courseYamanaka・courseNatadera、紹介ページは introFor.yamanaka・introFor.natadera
- 「選んで回る」はなし（data に plan がないので、回り方のボタンと見出しは出さない）
- 「行った」印の保存キーはコースごとに kyoto-maps-kaga-onsen-…-yamanaka / -natadera
- kaga-onsen/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='kaga-onsen', i18n='KAGA_ONSEN_I18N', count=7, data_v=3, bump=101,
    head='加賀温泉郷の1日（金沢から。山中温泉と山代温泉／那谷寺まで）',
    title='加賀温泉郷の1日｜山中温泉・山代温泉・那谷寺（金沢から電車とバスで） Kaga Onsen MAP',
    desc='金沢駅のまわりのホテルから日帰りで加賀温泉郷へ。山中温泉の鶴仙渓をこおろぎ橋からあやとりはしまで歩き、ゆげ街道でコロッケ、総湯の菊の湯。午後は山代温泉の古総湯と湯の曲輪。キャン・バスで那谷寺まで回るコースも。電車とバスの時刻、払い方、お風呂の時間と料金つき。A day trip from Kanazawa to the Kaga hot springs: the Kakusenkei gorge walk and the Kiku-no-yu bath in Yamanaka, the rebuilt Meiji bathhouse in Yamashiro, and a course that adds Natadera Temple by CANBUS. Train and bus times, payment and bath fees.',
    main='加賀温泉郷の1日', alt='Kaga Onsen', sub='山中温泉・山代温泉 Kaga Onsen MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def patch(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


# コースの名前を early / late から yamanaka / natadera に
patch(f'{R}/kaga-onsen/js/app.js', [
    ("""   Data: ../data/routes/kaga-onsen.json と kaga-onsen-early.json（コースで読み分ける。写真は ../images/kaga-onsen/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py の説明を参照""",
     """   Data: ../data/routes/kaga-onsen.json と kaga-onsen-natadera.json（コースで読み分ける。写真は ../images/kaga-onsen/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py と scripts/sync_kaga_onsen.py の説明を参照"""),
    ("""  // コース: early（早朝に出発）か late（9〜10時に出発）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=early でも開ける""",
     """  // コース: yamanaka（山中温泉と山代温泉）か natadera（那谷寺まで）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=natadera でも開ける"""),
    ("(location.search.match(/[?&]course=(early|late)/) || [])[1]", "(location.search.match(/[?&]course=(yamanaka|natadera)/) || [])[1]"),
    ("  if (course.id !== 'early') course.id = 'late';", "  if (course.id !== 'natadera') course.id = 'yamanaka';"),
    ("  course.file = 'kaga-onsen' + (course.id === 'early' ? '-early' : '') + '.json';", "  course.file = 'kaga-onsen' + (course.id === 'natadera' ? '-natadera' : '') + '.json';"),
])
patch(f'{R}/kaga-onsen/index.html', [
    ('    <p class="sw-label" data-t="swCourse">出発時間</p>\n'
     '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="出発時間">\n'
     '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
     '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
     '    <p class="sw-label" data-t="swCourse">コース</p>\n'
     '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="コース">\n'
     '      <button type="button" data-course="yamanaka" data-t="courseYamanaka">9時半に出発\n山中温泉と山代温泉</button>\n'
     '      <button type="button" data-course="natadera" data-t="courseNatadera">8時半に出発\n那谷寺まで</button>\n'),
    # 「選んで回る」がないので、回り方の見出しも出さない
    ('    <p class="sw-label" data-t="swMode">回り方</p>\n', ''),
])
open(f'{R}/kaga-onsen/css/style.css', 'a', encoding='utf-8').write("""/* 加賀温泉郷: コースのボタンは2行の文字 */
.coursesw button { min-height: 52px; font-size: 13px; }
""")
print('patched kaga-onsen (course: yamanaka / natadera)')
