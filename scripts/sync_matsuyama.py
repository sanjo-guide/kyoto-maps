#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を matsuyama/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_matsuyama.py   （データを直したときは、先に python3 scripts/build_matsuyama_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ：「9時ごろに出発」（data/routes/matsuyama.json）と「朝6時の本館から」（matsuyama-early.json）。
  どちらも scripts/build_matsuyama_data.py が作る。最初は「9時ごろに出発」で開く。?course=early でも開ける
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-matsuyama-visited-late など）
- matsuyama/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='matsuyama', i18n='MATSUYAMA_I18N', count=12, data_v=2, bump=101,
    head='松山・道後の1日',
    title='松山・道後の1日｜松山城・道後温泉本館・坊っちゃん列車 Matsuyama & Dogo MAP',
    desc='リフトで上る松山城の天守、ロープウェイ乗り場の前の宇和島鯛めし、みかんジュースの飲み比べ、萬翠荘。午後は路面電車で道後へ、伊佐爾波神社と石手寺を歩いて、夕方に道後温泉本館。朝6時の刻太鼓で本館に入るコースも。時刻・料金・最終の路面電車・タトゥーの情報つき。A day in Matsuyama and Dogo: the castle by chairlift, sea-bream rice by the ropeway, mandarin juice tasting and a French-style villa, then the streetcar to Dogo for its shrine, a pilgrimage temple and the Meiji-era Dogo Onsen Honkan. Or start at the 6 a.m. drum with the first bath. With times, fees, the last tram and tattoo notes.',
    main='松山・道後の1日', alt='Matsuyama & Dogo', sub='松山・道後 Matsuyama MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/matsuyama/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_matsuyama.py と scripts/sync_higashiyama.py の説明を参照"),
])
# ボタンは「9時ごろに出発」を先（左）に
fix(f'{R}/matsuyama/index.html', [(
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '      <button type="button" data-course="late" data-t="courseLate">9時ごろに出発</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">朝6時の本館から</button>\n')])
print('matsuyama: course buttons applied')
