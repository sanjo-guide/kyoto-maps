#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を hiroshima-peace/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_hiroshima_peace.py   （データを直したときは、先に python3 scripts/build_hiroshima_peace_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ：「9時ごろに出発」（data/routes/hiroshima-peace.json：資料館は夕方の予約制の時間）と
  「朝7:30の資料館から」（hiroshima-peace-early.json：開館の予約制の時間）。どちらも scripts/build_hiroshima_peace_data.py が作る。
  最初は「9時ごろに出発」で開く。?course=early でも開ける
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-hiroshima-peace-visited-late など）
- hiroshima-peace/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='hiroshima-peace', i18n='HIROSHIMA_PEACE_I18N', count=10, data_v=1, bump=101,
    head='広島 平和記念公園と原爆ドーム（広島駅から）',
    title='広島 平和記念公園と原爆ドーム｜平和記念資料館・おりづるタワー・袋町の被爆建物・本通・お好み焼き Hiroshima Peace Park MAP',
    desc='広島駅や八丁堀のホテルから路面電車で、原爆ドームと平和記念公園の1日。原爆の子の像、慰霊碑、追悼平和祈念館、袋町の被爆建物、お好み焼きのお昼、本通、おりづるタワーの屋上。混む平和記念資料館は、朝7:30か夕方の予約制の時間に（WEBチケットの取り方つき）。A day at the Atomic Bomb Dome and the Peace Memorial Park from Hiroshima Station by streetcar: the Children’s Monument, the Cenotaph, the Memorial Hall, A-bombed buildings in Fukuromachi, okonomiyaki, Hondori and the Orizuru Tower roof, with the busy Peace Memorial Museum in its quieter booked morning or evening slot.',
    main='広島 平和記念公園と原爆ドーム', alt='Hiroshima: Peace Park &amp; the Dome', sub='広島 Hiroshima MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/hiroshima-peace/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_hiroshima_peace.py と scripts/sync_higashiyama.py の説明を参照"),
])
# ボタンは「9時ごろに出発」を先（左）に
fix(f'{R}/hiroshima-peace/index.html', [(
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '      <button type="button" data-course="late" data-t="courseLate">9時ごろに出発\n資料館は夕方に</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">朝7:30の\n資料館から</button>\n')])
print('hiroshima-peace: course buttons applied')
