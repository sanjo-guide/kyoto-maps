#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を kanazawa-utatsuyama/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_kanazawa_utatsuyama.py   （データを直したときは、先に python3 scripts/build_kanazawa_utatsuyama_data.py）
- 共通の差分（写真のクレジット・要確認の一文・data.focus など）は scripts/sync_higashiyama.py にあり、
  ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースが1つだけの形にする：一覧の上のコースのボタンの段と「回り方」の見出しを消し、データはいつも data/routes/kanazawa-utatsuyama.json を読む
  （「選んで回る」はなし。data に plan がないので回り方のボタンも出ない）
- 「行った」印の保存キーは kyoto-maps-kanazawa-utatsuyama-visited-late など（sync_higashiyama の形のまま）
- 2026-11-29 オーナーの希望（金沢市内を何枚ものマップに）で作った新しいマップ（卯辰山と東山の寺院群。写真は Wikimedia Commons と、一部オーナーの写真）
- kanazawa-utatsuyama/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='kanazawa-utatsuyama', i18n='KANAZAWA_UTATSUYAMA_I18N', count=9, data_v=1, bump=101,
    head='金沢 卯辰山と東山の寺院群（金沢駅から。蓄音器館・泉鏡花記念館・寺の路地・宝泉寺・卯辰山の望湖台・主計町の夕暮れ）',
    title='金沢 卯辰山と東山の寺院群｜金沢蓄音器館・泉鏡花記念館・宝泉寺・望湖台 Kanazawa: Utatsuyama &amp; the temple lanes MAP',
    desc='近江町市場で朝ごはんのあと、金沢蓄音器館の聴き比べと泉鏡花記念館。浅野川を渡って、ひがし茶屋街の裏の卯辰山山麓寺院群へ。宇多須神社・寿経寺・観音院から宝泉寺、卯辰山の山頂の望湖台まで歩いて、夕暮れの主計町へ。火曜は蓄音器館と鏡花記念館が休み。Breakfast at Omicho Market, the phonograph museum’s listening session and the Izumi Kyoka museum, then the temple lanes behind Higashi Chaya, Hosen-ji and the Bokodai lookout on Mt. Utatsu, ending at dusk in Kazuemachi.',
    main='金沢 卯辰山と東山の寺院群', alt='Kanazawa: Utatsuyama &amp; the temple lanes', sub='金沢 Kanazawa MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def patch(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


patch(f'{R}/kanazawa-utatsuyama/js/app.js', [
    ("""   Data: ../data/routes/kanazawa-utatsuyama.json と kanazawa-utatsuyama-early.json（コースで読み分ける。写真は ../images/kanazawa-utatsuyama/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py の説明を参照""",
     """   Data: ../data/routes/kanazawa-utatsuyama.json（コースは1つ。写真は ../images/kanazawa-utatsuyama/）. Texts: js/i18n.js
   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py と scripts/sync_kanazawa_utatsuyama.py の説明を参照"""),
    ("(location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE)", "'late'"),
])
s = open(f'{R}/kanazawa-utatsuyama/index.html', encoding='utf-8').read()
m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
assert m and s.count(m.group(0)) == 1
s = s.replace(m.group(0), '')
a = '    <p class="sw-label" data-t="swMode">回り方</p>\n'
assert s.count(a) == 1
s = s.replace(a, '')
open(f'{R}/kanazawa-utatsuyama/index.html', 'w', encoding='utf-8').write(s)
print('patched kanazawa-utatsuyama (one course)')
