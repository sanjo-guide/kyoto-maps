#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を kanazawa-west/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_kanazawa_west.py   （データを直したときは、先に python3 scripts/build_kanazawa_west_data.py）
- 共通の差分（写真のクレジット・要確認の一文・data.focus など）は scripts/sync_higashiyama.py にあり、
  ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースが1つだけの形にする：一覧の上のコースのボタンの段と「回り方」の見出しを消し、データはいつも data/routes/kanazawa-west.json を読む
  （「選んで回る」はなし。data に plan がないので回り方のボタンも出ない）
- 「行った」印の保存キーは kyoto-maps-kanazawa-west-visited-late など（sync_higashiyama の形のまま）
- 2026-11-29 に kanazawa-city の3つ目のコース（west）を別のマップに分けたもの
- kanazawa-west/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='kanazawa-west', i18n='KANAZAWA_WEST_I18N', count=8, data_v=2, bump=102,
    head='金沢 長町と美術館（金沢駅から。長町・21世紀美術館・鈴木大拙館・寺町寺院群・妙立寺・にし茶屋街）',
    title='金沢 長町と美術館｜長町武家屋敷・21世紀美術館・鈴木大拙館・忍者寺・にし茶屋街 Kanazawa Nagamachi &amp; Museums MAP',
    desc='金沢駅のまわりのホテルから回る、金沢の西側の1日。長町の武家屋敷の路地と野村家の庭、21世紀美術館、鈴木大拙館の水鏡の庭、犀川を渡ってW坂から寺町寺院群、忍者寺（妙立寺）とにし茶屋街、晩ごはんは魚がし食堂の中央市場店。予約・払い方・休みつき。A day on the west side of Kanazawa from a hotel near the station: the Nagamachi samurai lanes and the Nomura garden, the 21st Century Museum, the D.T. Suzuki Museum, the Ninja Temple and Nishi Chaya, and a seafood dinner at the central market.',
    main='金沢 長町と美術館', alt='Kanazawa: Nagamachi &amp; museums', sub='金沢 Kanazawa MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def patch(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


patch(f'{R}/kanazawa-west/js/app.js', [
    ("""   Data: ../data/routes/kanazawa-west.json と kanazawa-west-early.json（コースで読み分ける。写真は ../images/kanazawa-west/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py の説明を参照""",
     """   Data: ../data/routes/kanazawa-west.json（コースは1つ。写真は ../images/kanazawa-west/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py と scripts/sync_kanazawa_west.py の説明を参照"""),
    ("(location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE)", "'late'"),
])
s = open(f'{R}/kanazawa-west/index.html', encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m and s.count(m.group(0)) == 1
s = s.replace(m.group(0), '')
a = '    <p class="sw-label" data-t="swMode">回り方</p>\n'
assert s.count(a) == 1
s = s.replace(a, '')
open(f'{R}/kanazawa-west/index.html', 'w', encoding='utf-8').write(s)
print('patched kanazawa-west (one course)')
