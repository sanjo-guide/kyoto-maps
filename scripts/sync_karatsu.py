#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を karatsu/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_karatsu.py   （データを直したときは、先に python3 scripts/build_karatsu_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ：「早めに出発」（data/routes/karatsu-early.json：朝市・遊覧船・開店すぐの河太郎）と「9時ごろに出発」（karatsu.json）。
  どちらも scripts/build_karatsu_data.py が作る。最初は「9時ごろに出発」で開く。?course=early でも開ける
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-karatsu-visited-late など）
- karatsu/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='karatsu', i18n='KARATSU_I18N', count=14, data_v=2, bump=101,
    head='唐津と呼子（福岡から日帰り）',
    title='唐津と呼子｜福岡から日帰り 呼子の朝市・いかの活き造り・唐津城 Karatsu & Yobuko MAP',
    desc='福岡から日帰りの唐津と呼子。地下鉄からそのまま筑肥線で唐津へ、バスで呼子の朝市といかの活き造り、午後は旧唐津銀行・唐津神社・唐津城、夕方は竹屋のうなぎ。朝市に合わせる早めのコースと9時ごろ出発のコース、電車とバスの時刻つき。A day trip from Fukuoka to Karatsu and Yobuko: the seaside train, Yobuko’s morning market and live squid, the old bank, shrine and castle of Karatsu and an eel dinner, with an early course for the market and train and bus times.',
    main='唐津と呼子', alt='Karatsu & Yobuko', sub='福岡から日帰り Karatsu MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/karatsu/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_karatsu.py と scripts/sync_higashiyama.py の説明を参照"),
])
# ボタンは「9時ごろに出発」を先（左）に
fix(f'{R}/karatsu/index.html', [(
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '      <button type="button" data-course="late" data-t="courseLate">9時ごろに出発</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">早めに出発\n朝市から</button>\n')])
print('karatsu: course buttons applied')
