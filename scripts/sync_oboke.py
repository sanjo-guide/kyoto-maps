#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を oboke/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_oboke.py   （データを直したときは、先に python3 scripts/build_oboke_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは拠点で2つ：「高知から」（data/routes/oboke.json、内部の名前は late。最初に開く）と
  「高松から」（data/routes/oboke-early.json、内部の名前は early）。どちらも scripts/build_oboke_data.py が作る。?course=early でも開ける
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-oboke-visited-late など）
- oboke/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='oboke', i18n='OBOKE_I18N', count=11, data_v=1, bump=100,
    head='大歩危・小歩危と祖谷（高知・高松から日帰り）',
    title='大歩危・小歩危と祖谷｜高知・高松から日帰り かずら橋・遊覧船・ひの字渓谷 Oboke &amp; Iya MAP',
    desc='高知か高松から、車なしで日帰りする大歩危・小歩危と祖谷。特急南風・しまんとで大歩危へ、1日8本のバスの時刻に合わせて、ひの字渓谷、祖谷のかずら橋と琵琶の滝、祖谷そば、平家屋敷、大歩危峡の遊覧船、妖怪屋敷。祖谷温泉のケーブルカーと小便小僧も選べます。かずら橋の架け替えや冬の休みも。A car-free day trip from Kochi or Takamatsu to the Oboke and Koboke gorges and the Iya Valley, timed to the eight daily buses: Hinoji Gorge, the Kazurabashi vine bridge, Iya soba, the Heike house, the Oboke boat and the yokai museum, with the Iya Onsen cable car and the Peeing Boy as options.',
    main='大歩危・小歩危と祖谷', alt='Oboke &amp; Iya', sub='高知・高松から日帰り Oboke MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/oboke/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_oboke.py と scripts/sync_higashiyama.py の説明を参照"),
    ("  // コース: early（早朝に出発）か late（9〜10時に出発）。",
     "  // コース: late（高知から。oboke.json）か early（高松から。oboke-early.json）。"),
])
# ボタンは「高知から」を先（左）に
fix(f'{R}/oboke/index.html', [(
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '      <button type="button" data-course="late" data-t="courseLate">高知から\n9:13発</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">高松から\n8:25発</button>\n')])
print('oboke: course buttons applied')
