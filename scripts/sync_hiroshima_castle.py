#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を hiroshima-castle/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_hiroshima_castle.py   （データを直したときは、先に python3 scripts/build_hiroshima_castle_data.py）
- 共通の差分（写真のクレジット・要確認の一文・data.focus など）は scripts/sync_higashiyama.py にあり、
  ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースが1つだけの形にする：一覧の上のコースのボタンの段と「回り方」の見出しを消し、データはいつも data/routes/hiroshima-castle.json を読む
  （「選んで回る」はなし。data に plan がないので回り方のボタンも出ない）。scripts/sync_kanazawa_west.py と同じ形
- 「行った」印の保存キーは kyoto-maps-hiroshima-castle-visited-late など（sync_higashiyama の形のまま）
- 2026-11-30 オーナーの希望（大きな町はエリアごとに別のマップに）で作った、広島市内の2つ目のマップ（1つ目は hiroshima-peace）
- hiroshima-castle/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='hiroshima-castle', i18n='HIROSHIMA_CASTLE_I18N', count=7, data_v=1, bump=101,
    head='広島 広島城と縮景園（広島駅から。縮景園・県立美術館・広島城・ひろしま美術館・本通・お好み村）',
    title='広島 広島城と縮景園｜縮景園・広島県立美術館・広島城・ひろしま美術館・お好み村 Hiroshima Castle &amp; Shukkeien MAP',
    desc='広島駅から歩いて回る、広島のもう1日。朝の縮景園と県立美術館、お堀に映る広島城と二の丸、三の丸でお昼、丸い屋根のひろしま美術館、本通を歩いて八丁堀のお好み村で晩ごはん。天守の閉館・月曜休み・料金つき。A second day in Hiroshima on foot from the station: Shukkeien garden and the Prefectural Art Museum, Hiroshima Castle over its moat, lunch at Sannomaru, the Hiroshima Museum of Art, Hondori and okonomiyaki at Okonomimura.',
    main='広島 広島城と縮景園', alt='Hiroshima: the castle &amp; Shukkeien', sub='広島 Hiroshima MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def patch(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


patch(f'{R}/hiroshima-castle/js/app.js', [
    ("""   Data: ../data/routes/hiroshima-castle.json と hiroshima-castle-early.json（コースで読み分ける。写真は ../images/hiroshima-castle/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py の説明を参照""",
     """   Data: ../data/routes/hiroshima-castle.json（コースは1つ。写真は ../images/hiroshima-castle/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py と scripts/sync_hiroshima_castle.py の説明を参照"""),
    ("(location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE)", "'late'"),
])
s = open(f'{R}/hiroshima-castle/index.html', encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m and s.count(m.group(0)) == 1
s = s.replace(m.group(0), '')
a = '    <p class="sw-label" data-t="swMode">回り方</p>\n'
assert s.count(a) == 1
s = s.replace(a, '')
open(f'{R}/hiroshima-castle/index.html', 'w', encoding='utf-8').write(s)
print('patched hiroshima-castle (one course)')
