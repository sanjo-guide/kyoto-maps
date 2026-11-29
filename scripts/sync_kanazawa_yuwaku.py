#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を kanazawa-yuwaku/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_kanazawa_yuwaku.py   （データを直したときは、先に python3 scripts/build_kanazawa_yuwaku_data.py）
- 共通の差分（写真のクレジット・要確認の一文・data.focus など）は scripts/sync_higashiyama.py にあり、
  ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースが1つだけの形にする：一覧の上のコースのボタンの段と「回り方」の見出しを消し、データはいつも data/routes/kanazawa-yuwaku.json を読む
  （「選んで回る」はなし。data に plan がないので回り方のボタンも出ない）
- 「行った」印の保存キーは kyoto-maps-kanazawa-yuwaku-visited-late など（sync_higashiyama の形のまま）
- 2026-11-29 オーナーの希望（金沢市内を何枚ものマップに）で作った新しいマップ（湯涌温泉。写真は Wikimedia Commons と、一部オーナーの写真）
- kanazawa-yuwaku/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='kanazawa-yuwaku', i18n='KANAZAWA_YUWAKU_I18N', count=9, data_v=2, bump=102,
    head='湯涌温泉（金沢駅から。近江町市場で朝ごはん、バスで湯涌へ。江戸村・夢二館・玉泉湖・白鷺の湯、帰りに県立図書館と酒楽）',
    title='湯涌温泉｜金沢湯涌江戸村・夢二館・玉泉湖・総湯 白鷺の湯・石川県立図書館・酒楽 Yuwaku Onsen MAP',
    desc='金沢駅から北鉄バスで50分の山あいの温泉、湯涌温泉へ。朝は近江町市場で食べて、江戸時代の民家を移した江戸村、竹久夢二の記念館、氷室小屋のある玉泉湖を歩き、総湯 白鷺の湯で温まります。帰りのバスを県立図書館の近くで降りて、円形の閲覧室の石川県立図書館と、地元の人が集う酒楽で晩ごはん。バスは1日に数本なので時刻に注意。火曜は江戸村と夢二館、月曜は図書館が休み。A day trip from Kanazawa Station to Yuwaku Onsen: breakfast at Omicho Market, Edo-period houses, the Takehisa Yumeji museum, a pond with a snow hut and the village bathhouse, then on the way back the round reading room of the prefectural library and dinner at a local fish restaurant.',
    main='湯涌温泉', alt='Yuwaku Onsen', sub='金沢 Kanazawa MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def patch(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


patch(f'{R}/kanazawa-yuwaku/js/app.js', [
    ("""   Data: ../data/routes/kanazawa-yuwaku.json と kanazawa-yuwaku-early.json（コースで読み分ける。写真は ../images/kanazawa-yuwaku/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py の説明を参照""",
     """   Data: ../data/routes/kanazawa-yuwaku.json（コースは1つ。写真は ../images/kanazawa-yuwaku/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py と scripts/sync_kanazawa_yuwaku.py の説明を参照"""),
    ("(location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE)", "'late'"),
])
s = open(f'{R}/kanazawa-yuwaku/index.html', encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m and s.count(m.group(0)) == 1
s = s.replace(m.group(0), '')
a = '    <p class="sw-label" data-t="swMode">回り方</p>\n'
assert s.count(a) == 1
s = s.replace(a, '')
open(f'{R}/kanazawa-yuwaku/index.html', 'w', encoding='utf-8').write(s)
print('patched kanazawa-yuwaku (one course)')
