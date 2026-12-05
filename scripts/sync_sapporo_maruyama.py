#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を sapporo-maruyama/ に写し、差分をかけ直す。
（同じ形で sapporo-moerenuma・sapporo-kaitaku にも使う。scripts/sync_sapporo_moerenuma.py などが CFG を渡してこのファイルを実行する）

使い方: python3 scripts/sync_sapporo_maruyama.py   （データを直したときは、先に python3 scripts/build_sapporo_maruyama_data.py）
- 差分は scripts/sync_higashiyama.py と同じ（最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・
  data.focus・紹介ページの写真を [スポットの id, 番号] で指定 など）。そのあと、コースが1つなので
  コースのボタンの段を消して、いつも <id>.json を読むようにする（保存キーの末尾は -late のまま）
- <id>/js/i18n.js はマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、CFG の data_v（データ）と bump（css・js）の数字を上げる
- 置き換え先が見つからないと途中で止まる（そのときはこのスクリプトを直す）
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARUYAMA = dict(
    id='sapporo-maruyama', i18n='SAPPORO_MARUYAMA_I18N', count=7, data_v=3, bump=102,
    head='札幌 円山・大倉山と藻岩山の夜景',
    title='札幌 円山・大倉山と藻岩山の夜景｜北海道神宮・円山動物園・ジャンプ台 Sapporo Maruyama MAP',
    desc='札幌駅〜大通〜すすきののホテルから1日。雪の参道の北海道神宮、円山動物園でお昼、オリンピックのジャンプ台の上から街を見下ろす大倉山、日の入りに合わせて藻岩山の夜景、夜はすすきの。白い恋人パークのイルミネーションも選べる。バスの時刻、冬の閉門・閉園、さっぽろセレクトの共通券つき。A day in west and south Sapporo from a hotel by the station, Odori or Susukino: Hokkaido Jingu in the snow, lunch at Maruyama Zoo, the city seen from the top of the Olympic ski jump at Okurayama, the night view from Mt. Moiwa at sunset and dinner in Susukino, with Shiroi Koibito Park as an option, bus times and winter hours.',
    main='円山・大倉山と藻岩山', alt='Maruyama, Okurayama & Mt. Moiwa', sub='札幌 Sapporo Maruyama MAP')

C = globals().get('CFG') or MARUYAMA
ID = C['id']
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': C})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        n = s.count(a) if isinstance(a, str) else len(a.findall(s))
        assert n == 1, (path, str(a)[:80], n)
        s = s.replace(a, b) if isinstance(a, str) else a.sub(b, s)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/{ID}/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     f"違いは scripts/sync_{ID.replace('-', '_')}.py と scripts/sync_higashiyama.py の説明を参照"),
    ("  if (course.id !== 'early') course.id = 'late';\n",
     "  course.id = 'late';   // このマップはコースが1つ（ボタンなし。保存キーの末尾は -late のまま）\n"),
])
fix(f'{R}/{ID}/index.html', [
    (re.compile(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', re.S), ''),
])
print(f'{ID}: one course (course buttons removed)')
