#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を himi/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_himi.py   （データを直したときは、先に python3 scripts/build_himi_data.py）
- 差分は東山マップと同じ（コースの切り替え・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ：「9時ごろに出発」（data/routes/himi.json）と「6時台に出発・朝の雨晴」（himi-early.json）。
  どちらも scripts/build_himi_data.py が作る。最初は「9時ごろに出発」で開く。?course=early でも開ける
- 「選んで回る」（data.plan）はないので、回り方のボタンと見出しは出さない
- 「行った」印・回り方の保存キーはコースごと（kyoto-maps-himi-visited-late など）
- himi/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='himi', i18n='HIMI_I18N', count=7, data_v=1, bump=101,
    head='氷見（金沢から日帰り）',
    title='氷見｜金沢から日帰り 雨晴海岸・魚市場食堂・総湯 Himi MAP',
    desc='金沢から日帰りの氷見。氷見線で雨晴海岸へ、女岩の向こうに立山連峰。漁港の魚市場食堂でブリ、藤子不二雄Ⓐのまんがロード、ひみ番屋街と総湯の温泉。朝6時台に出て朝の雨晴と魚市場の朝ごはんに合わせるコースも。電車とバスの時刻、最終、タトゥーのこと、冬の寒ぶりつき。A day trip from Kanazawa to Himi: the Himi Line to Amaharashi Coast and the Tateyama range across the bay, yellowtail at the fish market cafeteria, Manga Road, Banya-gai and the Soyu hot spring, with an early course for the morning view and a market breakfast. Train and bus times, last trains, tattoo notes and the winter yellowtail season.',
    main='氷見', alt='Himi', sub='金沢から日帰り Himi MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/himi/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_himi.py と scripts/sync_higashiyama.py の説明を参照"),
    # 「選んで回る」がないので、「回り方」の見出しも出さない
    ("    document.querySelector('.modesw:not(.coursesw)').hidden = !(data && data.plan);",
     "    document.querySelector('.modesw:not(.coursesw)').hidden = !(data && data.plan);\n"
     "    var swm = document.querySelector('[data-t=\"swMode\"]'); if (swm) swm.hidden = !(data && data.plan);"),
])
# ボタンは「9時ごろに出発」を先（左）に
fix(f'{R}/himi/index.html', [(
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '      <button type="button" data-course="late" data-t="courseLate">9時ごろに出発</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">6時台に出発\n朝の雨晴</button>\n')])
print('himi: course buttons applied')
