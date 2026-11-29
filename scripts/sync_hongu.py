#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を hongu/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_hongu.py   （データを直したときは、先に python3 scripts/build_hongu_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus・hints の from/to など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ：「早めに出発（熊野古道を歩く）」（data/routes/hongu-early.json：JR7:40→本宮→大日越→湯の峰→速玉大社）と
  「9時半に出発」（hongu.json：速玉大社→本宮→大斎原→湯の峰、冬は川湯の仙人風呂）。どちらも scripts/build_hongu_data.py が作る。
  最初は「9時半に出発」で開く。?course=early でも開ける
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-hongu-visited-late など）
- hongu/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
  （i18n.js には、情報の行の「支払い」(pay) の見出しを足してある）
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='hongu', i18n='HONGU_I18N', count=8, data_v=1, bump=1,
    head='熊野本宮と湯の峰温泉（紀伊勝浦に泊まって1日）',
    title='熊野本宮と湯の峰温泉｜紀伊勝浦に泊まって 熊野本宮大社・大斎原・つぼ湯・熊野速玉大社 Kumano Hongu MAP',
    desc='紀伊勝浦に泊まって、新宮からバスで熊野本宮へ。熊野速玉大社、158段の石段の熊野本宮大社、大斎原の大鳥居、熊野古道の大日越、湯の峰温泉の世界遺産の湯・つぼ湯、冬は川湯の仙人風呂。9時半出発と、熊野古道を歩く早めのコース、バスの時刻つき。A day from a hotel in Kii-Katsuura: Kumano Hayatama Taisha, Kumano Hongu Taisha, the great torii at Oyunohara, the Dainichi-goe trail and the Tsuboyu bath at Yunomine, with bus times.',
    main='熊野本宮と湯の峰温泉', alt='Kumano Hongu &amp; Yunomine Onsen', sub='紀伊勝浦に泊まって Hongu MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/hongu/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_hongu.py と scripts/sync_higashiyama.py の説明を参照"),
])
# ボタンは「9時半に出発」を先（左）に
fix(f'{R}/hongu/index.html', [(
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '      <button type="button" data-course="late" data-t="courseLate">9時半に出発</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">早めに出発\n熊野古道を歩く</button>\n')])
print('hongu: course buttons applied')
