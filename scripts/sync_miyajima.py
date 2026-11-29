#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を miyajima/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_miyajima.py   （データを直したときは、先に python3 scripts/build_miyajima_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ：「9時ごろに出発」（data/routes/miyajima.json：昼は神社と弥山、夕方はライトアップの大鳥居）と
  「開門に合わせる」（miyajima-early.json：6:25の電車で7:30の厳島神社へ、昼すぎに広島へ戻る）。
  どちらも scripts/build_miyajima_data.py が作る。最初は「9時ごろに出発」で開く。?course=early でも開ける
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-miyajima-visited-late など）
- miyajima/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='miyajima', i18n='MIYAJIMA_I18N', count=12, data_v=1, bump=101,
    head='宮島の1日（広島から）',
    title='宮島の1日｜厳島神社・大鳥居と潮・弥山とロープウエー・大聖院 Miyajima MAP',
    desc='広島から日帰りの宮島。フェリーで大鳥居を見ながら島へ渡り、厳島神社、潮で変わる大鳥居（潮見表の見方つき）、五重塔と千畳閣、焼き牡蠣のお昼、ロープウエーで弥山、大聖院、町家通り、夕暮れとライトアップの大鳥居、帰りは宮島口のあなごめし。9時ごろ出発と、開門に合わせる朝のコース。A day on Miyajima from Hiroshima: the ferry past the great torii, Itsukushima Shrine, the torii at high and low tide (how to read the tide table), the pagoda and Senjokaku, grilled oysters, the ropeway up Mt. Misen, Daisho-in, Machiya-dori and the lit-up torii at dusk, with an early course for the quiet morning shrine.',
    main='宮島の1日', alt='A day on Miyajima', sub='広島から 宮島 Miyajima MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/miyajima/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_miyajima.py と scripts/sync_higashiyama.py の説明を参照"),
])
# ボタンは「9時ごろに出発」を先（左）に
fix(f'{R}/miyajima/index.html', [(
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '      <button type="button" data-course="late" data-t="courseLate">9時ごろに出発</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">開門に合わせる\n6時台に出発</button>\n')])
print('miyajima: course buttons applied')
