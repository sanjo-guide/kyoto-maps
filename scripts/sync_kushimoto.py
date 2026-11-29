#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を kushimoto/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_kushimoto.py   （データを直したときは、先に python3 scripts/build_kushimoto_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ：「白浜から」（data/routes/kushimoto.json、内部の名前は late）と「紀伊勝浦から」（kushimoto-early.json、early）。
  どちらも scripts/build_kushimoto_data.py が作る。最初は「白浜から」で開く。?course=early でも開ける
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-kushimoto-visited-late など）
- kushimoto/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='kushimoto', i18n='KUSHIMOTO_I18N', count=6, data_v=1, bump=100,
    head='串本・潮岬の1日（白浜か紀伊勝浦から）',
    title='串本・潮岬の1日｜橋杭岩・潮岬・紀伊大島（トルコ記念館・樫野埼灯台）白浜か紀伊勝浦から Kushimoto MAP',
    desc='本州最南端の町・串本を、電車とバスで回る1日。海に並ぶ橋杭岩、潮岬の灯台と夕日、紀伊大島のトルコ記念館と樫野埼灯台、名物のかつお茶漬け。白浜から・紀伊勝浦からの2つのコース、JRと町のバスの時刻つき。A day in Kushimoto at the southern tip of Honshu by train and bus: the Hashikui-iwa rocks, Shionomisaki lighthouse and sunset, the Turkish Memorial and Kashinozaki lighthouse on Kii-Oshima, and katsuo-chazuke, with courses from Shirahama and from Kii-Katsuura.',
    main='串本・潮岬の1日', alt='A day in Kushimoto', sub='白浜か紀伊勝浦から Kushimoto MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/kushimoto/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_kushimoto.py と scripts/sync_higashiyama.py の説明を参照"),
])
# ボタンは「白浜から」を先（左）に
fix(f'{R}/kushimoto/index.html', [(
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '      <button type="button" data-course="late" data-t="courseLate">白浜から</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">紀伊勝浦から</button>\n')])
print('kushimoto: course buttons applied')
