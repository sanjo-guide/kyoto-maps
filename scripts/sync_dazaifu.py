#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を dazaifu/ に写し、太宰府と柳川用の差分をかけ直す。

使い方: python3 scripts/sync_dazaifu.py   （データを直したときは、先に python3 scripts/build_dazaifu_data.py）
- 共通の差分（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）は
  scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ（scripts/build_dazaifu_data.py が作る）。名前は東山と同じ early / late:
    late  （9〜10時に出る。柳川が先、午後に太宰府）= data/routes/dazaifu.json（何も選んでいなければこれ）
    early （6時台に出る。開門したての太宰府天満宮が先、午後に柳川）= data/routes/dazaifu-early.json
  ?course=early でも開ける。ボタンの文言は dazaifu/js/i18n.js の courseEarly・courseLate（2行）
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-dazaifu-visited-late など）
- dazaifu/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='dazaifu', i18n='DAZAIFU_I18N', count=10, data_v=1, bump=101,
    head='太宰府と柳川（福岡から日帰り）',
    title='太宰府と柳川｜福岡から日帰り 天満宮・九州国立博物館・川下り・うなぎ Dazaifu &amp; Yanagawa MAP',
    desc='福岡から日帰りの太宰府と柳川。開門したての太宰府天満宮から回る6時台のコースと、柳川の川下りとうなぎのせいろ蒸しを先にして夕方の天満宮へ行く9〜10時のコース。西鉄の「太宰府・柳川観光きっぷ」の使い方、九州国立博物館、御花、北原白秋生家、天神での晩ごはんまで。A day trip from Fukuoka to Dazaifu and Yanagawa: an early course starting at Dazaifu Tenmangu as the gates open, or a 9–10 am course with the Yanagawa canal boat and steamed eel first and the shrine in the late afternoon, with the Nishitetsu sightseeing ticket, the Kyushu National Museum and dinner back in Tenjin.',
    main='太宰府と柳川', alt='Dazaifu &amp; Yanagawa', sub='福岡から日帰り Dazaifu MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/dazaifu/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_dazaifu.py と scripts/sync_higashiyama.py の説明を参照"),
])
open(f'{R}/dazaifu/css/style.css', 'a', encoding='utf-8').write("""/* 太宰府と柳川: コースのボタンは2行 */
.coursesw button { min-height: 52px; font-size: 12.5px; white-space: pre-line; }
""")
print('dazaifu: synced')
