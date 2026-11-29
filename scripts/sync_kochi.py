#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を kochi/ に写し、高知市の1日用の差分をかけ直す。

使い方: python3 scripts/sync_kochi.py   （データを直したときは、先に python3 scripts/build_kochi_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースの名前だけこのマップ用に書き換える（形は scripts/sync_hakodate.py と同じ）：
    city ＝ 高知市内で1日（data/routes/kochi.json。何も選んでいなければこれ）
    kure ＝ 久礼の市場でお昼（data/routes/kochi-kure.json）
  ?course=kure でも開ける。ボタンの文言は kochi/js/i18n.js の courseCity・courseKure、紹介ページは introFor.city・introFor.kure
- 「行った」印・選んだ場所の保存キーはコースごとに kyoto-maps-kochi-…-city / -kure
- kochi/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='kochi', i18n='KOCHI_I18N', count=7, data_v=1, bump=101,
    head='高知市の1日（高知に泊まって回る）',
    title='高知で1日｜高知城・ひろめ市場・桂浜・藁焼きの鰹（久礼の市場のコースも） Kochi MAP',
    desc='高知のホテルから回る1日。路面電車で高知城、日曜は日曜市、お昼はひろめ市場、MY遊バスで桂浜と夕方の五台山、夜は明神丸の藁焼きの鰹。特急で鰹の港町・久礼の市場へ行くコースも。電車・バスの時刻、ICカードが使えないこと、休みの日つき。A day in Kochi from a hotel in town: the streetcar to Kochi Castle (and the Sunday market), lunch at Hirome Market, the MY-YU Bus to Katsurahama and an evening lookout on Mt Godai, then straw-seared bonito at Myojinmaru; or a limited express to the bonito port of Kure for lunch. Times, closing days and why to carry cash.',
    main='高知で1日', alt='A day in Kochi', sub='高知城・ひろめ市場・桂浜 Kochi MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})

s = ''


def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:80], s.count(a))
    s = s.replace(a, b)


# app.js（コースの名前を early / late から city / kure に）
APP = f'{R}/kochi/js/app.js'
s = open(APP, encoding='utf-8').read()
rep("kochi.json と kochi-early.json（コースで読み分ける。", "kochi.json と kochi-kure.json（コースで読み分ける。")
rep("違いは scripts/sync_higashiyama.py の説明を参照", "違いは scripts/sync_kochi.py と scripts/sync_higashiyama.py の説明を参照")
rep("""  // コース: early（早朝に出発）か late（9〜10時に出発）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=early でも開ける
""", """  // コース: city（高知市内で1日）か kure（久礼の市場でお昼）。コースごとにデータファイルが別で、スポットの番号も変わる。
  // 一覧の上のボタン（data-course）で切り替える。?course=kure でも開ける
""")
rep("""  var course = { id: (location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE) };
  if (course.id !== 'early') course.id = 'late';
  course.file = 'kochi' + (course.id === 'early' ? '-early' : '') + '.json';
""", """  var COURSE_FILES = { city: 'kochi.json', kure: 'kochi-kure.json' };
  var course = { id: (location.search.match(/[?&]course=(city|kure)/) || [])[1] || load(KEY_COURSE) };
  if (!COURSE_FILES.hasOwnProperty(course.id)) course.id = 'city';
  course.file = COURSE_FILES[course.id];
""")
# ?course= つきのアドレスから切り替えても、選んだほうで読み直す
rep("    history.replaceState(null, '', location.pathname + '#list');", "    history.replaceState(null, '', location.pathname + '?course=' + c + '#list');")
open(APP, 'w', encoding='utf-8').write(s)

# index.html（ボタンの文言）
PAGE = f'{R}/kochi/index.html'
s = open(PAGE, encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m
rep(m.group(0),
    '    <p class="sw-label" data-t="swCourse">コース</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="コース">\n'
    '      <button type="button" data-course="city" data-t="courseCity">高知市内で1日\n高知城・桂浜</button>\n'
    '      <button type="button" data-course="kure" data-t="courseKure">久礼の市場で\nお昼</button>\n'
    '    </div>\n')
open(PAGE, 'w', encoding='utf-8').write(s)
print('patched kochi (course: city / kure)')
