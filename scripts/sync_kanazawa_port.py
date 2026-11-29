#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を kanazawa-port/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_kanazawa_port.py   （データを直したときは、先に python3 scripts/build_kanazawa_port_data.py）
- 共通の差分（写真のクレジット・要確認の一文・data.focus など）は scripts/sync_higashiyama.py にあり、
  ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースが1つだけの形にする：一覧の上のコースのボタンの段と「回り方」の見出しを消し、データはいつも data/routes/kanazawa-port.json を読む
  （「選んで回る」はなし。data に plan がないので回り方のボタンも出ない）
- 「行った」印の保存キーは kyoto-maps-kanazawa-port-visited-late など（sync_higashiyama の形のまま）
- 2026-11-29 オーナーの希望（金沢市内を何枚ものマップに）で作った新しいマップ
- kanazawa-port/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='kanazawa-port', i18n='KANAZAWA_PORT_I18N', count=7, data_v=1, bump=101,
    head='金沢港と大野の醤油の町（金沢駅から。いきいき魚市・大野・からくり記念館・糀パーク・港の夕暮れ）',
    title='金沢港と大野の醤油の町｜いきいき魚市・大野からくり記念館・ヤマト糀パーク Kanazawa Port &amp; Ono MAP',
    desc='金沢駅西口からバスで30分の金沢港へ。いきいき魚市で早めのお昼、北前船で栄えた大野の醤油蔵の町、からくり記念館、ヤマト・糀パークの無料ツアーと糀のチーズソフト、港で夕暮れを見て、帰りに魚がし食堂の中央市場店。水曜は休みの場所が多いので注意。A slow day at Kanazawa Port: the Ikiiki fish market, the soy-sauce town of Ono, the Karakuri museum, a free brewery tour at Yamato Koji Park, dusk at the cruise terminal and a seafood dinner on the way back.',
    main='金沢港と大野の醤油の町', alt='Kanazawa Port &amp; Ono', sub='金沢 Kanazawa MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def patch(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


patch(f'{R}/kanazawa-port/js/app.js', [
    ("""   Data: ../data/routes/kanazawa-port.json と kanazawa-port-early.json（コースで読み分ける。写真は ../images/kanazawa-port/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py の説明を参照""",
     """   Data: ../data/routes/kanazawa-port.json（コースは1つ。写真は ../images/kanazawa-port/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py と scripts/sync_kanazawa_port.py の説明を参照"""),
    ("(location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE)", "'late'"),
])
s = open(f'{R}/kanazawa-port/index.html', encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m and s.count(m.group(0)) == 1
s = s.replace(m.group(0), '')
a = '    <p class="sw-label" data-t="swMode">回り方</p>\n'
assert s.count(a) == 1
s = s.replace(a, '')
open(f'{R}/kanazawa-port/index.html', 'w', encoding='utf-8').write(s)
print('patched kanazawa-port (one course)')
