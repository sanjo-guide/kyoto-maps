#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を naoshima/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_naoshima.py   （データを直したときは、先に python3 scripts/build_naoshima_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ：「9:20の高速船で」（data/routes/naoshima.json：本村から、夜は銭湯と19:45の高速船）と
  「8:12のフェリーで」（naoshima-early.json：地中美術館10:00から、17:00のフェリー）。内部の名前は late／early。
  どちらも scripts/build_naoshima_data.py が作る。最初は「9:20の高速船で」で開く。?course=early でも開ける
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-naoshima-visited-late など）
- naoshima/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='naoshima', i18n='NAOSHIMA_I18N', count=7, data_v=1, bump=101,
    head='直島の1日（高松から船で）',
    title='直島の1日｜高松から船で 地中美術館・家プロジェクト・ベネッセハウス Naoshima MAP',
    desc='高松駅のまわりに泊まって、船で直島へ渡る1日。地中美術館の予約、町営バスとシャトルバスの乗り継ぎ、本村の家プロジェクト、直島新美術館、ベネッセハウス ミュージアム、帰りの船の前に直島銭湯。9:20の高速船のコースと8:12のフェリーのコース、船とバスの時刻つき。A day on Naoshima from Takamatsu: booking Chichu, the town bus and museum shuttle, the Art House Project, the new museum, Benesse House and the bathhouse by the port, with boat and bus times.',
    main='直島の1日', alt='A day on Naoshima', sub='高松から船で Naoshima MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/naoshima/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_naoshima.py と scripts/sync_higashiyama.py の説明を参照"),
])
# ボタンは「9:20の高速船で」を先（左）に
fix(f'{R}/naoshima/index.html', [(
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '      <button type="button" data-course="late" data-t="courseLate">9:20の高速船で\n夜は銭湯</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">8:12のフェリーで\n地中美術館から</button>\n')])
print('naoshima: course buttons applied')
