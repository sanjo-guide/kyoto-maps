#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を takamatsu/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_takamatsu.py   （データを直したときは、先に python3 scripts/build_takamatsu_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ：「9時ごろに出発」（data/routes/takamatsu.json：どの曜日でも）と「屋島で夕日と夜景」（takamatsu-early.json：金・土・祝前日）。
  内部の名前は late／early。どちらも scripts/build_takamatsu_data.py が作る。最初は「9時ごろに出発」で開く。?course=early でも開ける
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-takamatsu-visited-late など）
- takamatsu/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='takamatsu', i18n='TAKAMATSU_I18N', count=9, data_v=3, bump=102, keyv='-b',   # keyv: 2026-11-29 めりけんや→うどんバカ一代で番号が変わった
    head='高松の1日（高松駅のまわりから）',
    title='高松の1日｜栗林公園・玉藻公園・屋島・さぬきうどん Takamatsu MAP',
    desc='高松駅のまわりに泊まって回る1日。海の水を引いたお堀の玉藻公園、ことでんでうどんバカ一代の釜バターうどんと栗林公園、屋島のふもとの四国村と山上の展望台、夜は瓦町で骨付鳥と29階の夜景、赤く光る灯台まで。金・土・祝前日は屋島の夕日と夜景のコースも。電車とバスの時刻つき。A day in Takamatsu from a hotel by the station: the seawater moats of Tamamo Park, kama-butter udon at Udon Baka Ichidai, Ritsurin Garden, Shikoku-mura and the Yashima summit, roast chicken in Kawaramachi and the night view, with a sunset course for Fridays and Saturdays.',
    main='高松の1日', alt='A day in Takamatsu', sub='高松 Takamatsu MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/takamatsu/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_takamatsu.py と scripts/sync_higashiyama.py の説明を参照"),
])
# ボタンは「9時ごろに出発」を先（左）に
fix(f'{R}/takamatsu/index.html', [(
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '      <button type="button" data-course="late" data-t="courseLate">9時ごろに出発</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">屋島で夕日と夜景\n金・土・祝前日</button>\n')])
print('takamatsu: course buttons applied')
