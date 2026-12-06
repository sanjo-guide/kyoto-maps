#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を sapporo/ に写し、札幌（街なか）用の差分をかけ直す。

使い方: python3 scripts/sync_sapporo.py   （データを直したときは、先に python3 scripts/build_sapporo_data.py）
- 共通の差分（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）は
  scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ：「9〜10時発」（late = data/routes/sapporo.json、最初に開く）と「朝いちばん」（early = sapporo-early.json）。
  ?course=early でも開ける。ボタンの文言は sapporo/js/i18n.js の courseLate・courseEarly
- 2026-11-29 に札幌市内を4つのマップに分けた。前の3つめのコース（?course=maruyama）は ../sapporo-maruyama/ へ転送する。
  回る場所と番号が変わったので、「行った」印と選んだ場所の保存キーの末尾に -b を付けた（keyv）
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-sapporo-visited-late-b など）
- sapporo/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
- 置き換え先が見つからないと途中で止まる（そのときはこのスクリプトを直す）
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='sapporo', i18n='SAPPORO_I18N', count=10, data_v=7, bump=105, keyv='-c',
    head='札幌の街なか（時計台・赤れんが庁舎・大通公園・場外市場・中島公園）',
    title='札幌の街なかで1日｜時計台・赤れんが庁舎・大通公園・場外市場 Central Sapporo MAP',
    desc='札幌駅〜大通〜すすきののホテルから歩いて回る1日。赤れんが庁舎、時計台の10:30の巻き上げ実演、大通公園を西の端の資料館まで、地下鉄で場外市場の食堂のお昼、狸小路、中島公園の豊平館、テレビ塔で日の入りとイルミネーション、夜はすすきの。朝7時に出て場外市場の朝ごはんと北海道大学を回るコースも。冬の歩き方、ICカード、イルミネーションと雪まつりの日程つき。A walking day in central Sapporo from a hotel by the station, Odori or Susukino: the Red Brick Office, the Clock Tower’s 10:30 winding, Odori Park to the Archive Museum, lunch at a Curb Market diner, Tanukikoji, Hoheikan in Nakajima Park, sunset and the illuminations from the TV Tower, and Susukino at night, with an early course for breakfast at the Curb Market and Hokkaido University.',
    main='札幌の街なか', alt='Central Sapporo', sub='札幌 Sapporo City MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/sapporo/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_sapporo.py と scripts/sync_higashiyama.py の説明を参照"),
    # 前の3つめのコース（円山と白い恋人パーク）は、別のマップになった
    ("""  var KEY_COURSE = 'kyoto-maps-sapporo-course';
""", """  var KEY_COURSE = 'kyoto-maps-sapporo-course';
  // 2026-11-29: 前の「円山と白い恋人パーク」のコースは sapporo-maruyama のマップになった
  if (/[?&]course=maruyama/.test(location.search)) { location.replace('../sapporo-maruyama/'); return; }
"""),
])
# ボタンは「9〜10時発」を先（左）に
fix(f'{R}/sapporo/index.html', [(
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時発</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">朝いちばん\n7:00発</button>\n')])
print('sapporo: course buttons and the maruyama redirect applied')
