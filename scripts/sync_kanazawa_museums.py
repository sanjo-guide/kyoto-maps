#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を kanazawa-museums/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_kanazawa_museums.py   （データを直したときは、先に python3 scripts/build_kanazawa_museums_data.py）
- 共通の差分（写真のクレジット・要確認の一文・data.focus など）は scripts/sync_higashiyama.py にあり、
  ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースが1つだけの形にする：一覧の上のコースのボタンの段と「回り方」の見出しを消し、データはいつも data/routes/kanazawa-museums.json を読む
  （「選んで回る」はなし。data に plan がないので回り方のボタンも出ない）
- 「行った」印の保存キーは kyoto-maps-kanazawa-museums-visited-late など（sync_higashiyama の形のまま）
- 2026-11-29 オーナーの希望（金沢市内を何枚ものマップに）で作った新しいマップ
- kanazawa-museums/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='kanazawa-museums', i18n='KANAZAWA_MUSEUMS_I18N', count=8, data_v=1, bump=101,
    head='金沢 本多の森と美術館（雨の日にも。石浦神社・国立工芸館・県立美術館・歴史博物館・成巽閣・県立図書館）',
    title='金沢 本多の森と美術館（雨の日にも）｜国立工芸館・石川県立美術館・歴史博物館・成巽閣 Kanazawa Museums MAP',
    desc='兼六園の南、本多の森に集まる美術館と博物館を回る金沢の1日。朱色の鳥居の石浦神社、国立工芸館、石川県立美術館とカフェ、赤レンガの歴史博物館、成巽閣、午後は県立図書館の円形の閲覧室で。建物の中が多いので雨や雪の日にも。休館日・料金・バスつき。A day among the museums of Honda-no-mori south of Kenrokuen: Ishiura Shrine, the National Crafts Museum, the prefectural art museum and its café, the red-brick history museum, Seisonkaku and an afternoon in the round reading room of the prefectural library. Mostly indoors, so good on rainy days.',
    main='金沢 本多の森と美術館', alt='Kanazawa: Honda-no-mori museums', sub='金沢 Kanazawa MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def patch(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


patch(f'{R}/kanazawa-museums/js/app.js', [
    ("""   Data: ../data/routes/kanazawa-museums.json と kanazawa-museums-early.json（コースで読み分ける。写真は ../images/kanazawa-museums/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py の説明を参照""",
     """   Data: ../data/routes/kanazawa-museums.json（コースは1つ。写真は ../images/kanazawa-museums/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py と scripts/sync_kanazawa_museums.py の説明を参照"""),
    ("(location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE)", "'late'"),
])
s = open(f'{R}/kanazawa-museums/index.html', encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m and s.count(m.group(0)) == 1
s = s.replace(m.group(0), '')
a = '    <p class="sw-label" data-t="swMode">回り方</p>\n'
assert s.count(a) == 1
s = s.replace(a, '')
open(f'{R}/kanazawa-museums/index.html', 'w', encoding='utf-8').write(s)
print('patched kanazawa-museums (one course)')
