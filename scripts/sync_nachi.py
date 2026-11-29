#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を nachi/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_nachi.py   （データを直したときは、先に python3 scripts/build_nachi_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ：「早めに出発」（data/routes/nachi-early.json：7:35のバスで朝の大門坂）と「9時ごろに出発」（nachi.json）。
  どちらも scripts/build_nachi_data.py が作る。最初は「9時ごろに出発」で開く。?course=early でも開ける
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-nachi-visited-late など）
- nachi/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
  （i18n.js には、情報の行の「支払い」(pay) の見出しを足してある）
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='nachi', i18n='NACHI_I18N', count=8, data_v=1, bump=1,
    head='那智山と勝浦（紀伊勝浦に泊まって1日）',
    title='那智山と勝浦｜紀伊勝浦に泊まって 大門坂・熊野那智大社・那智の滝・まぐろと忘帰洞 Nachi & Katsuura MAP',
    desc='紀伊勝浦に泊まって、那智山と勝浦の港町を1日で。大門坂の杉並木を上って熊野那智大社・青岸渡寺の三重塔・那智の滝へ、昼は市場で生まぐろ、午後はホテル浦島の洞窟風呂「忘帰洞」、夜は駅のまわりで。9時ごろ出発と朝の大門坂のコース、バスの時刻つき。A day from a hotel in Kii-Katsuura: the cedar-lined Daimonzaka steps, Kumano Nachi Taisha, the pagoda and Nachi Falls, fresh tuna at the harbour and the Bokido sea-cave bath, with bus times and an early-morning course.',
    main='那智山と勝浦', alt='Mt. Nachi &amp; Katsuura', sub='紀伊勝浦に泊まって Nachi MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/nachi/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_nachi.py と scripts/sync_higashiyama.py の説明を参照"),
])
# ボタンは「9時ごろに出発」を先（左）に
fix(f'{R}/nachi/index.html', [(
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '      <button type="button" data-course="late" data-t="courseLate">9時ごろに出発</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">早めに出発\n朝の大門坂</button>\n')])
print('nachi: course buttons applied')
