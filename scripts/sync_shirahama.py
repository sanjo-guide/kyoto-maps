#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を shirahama/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_shirahama.py   （データを直したときは、先に python3 scripts/build_shirahama_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ：「海と温泉をめぐる」（data/routes/shirahama.json、内部の名前は late）と「アドベンチャーワールドの日」（shirahama-early.json、early）。
  どちらも scripts/build_shirahama_data.py が作る。最初は「海と温泉をめぐる」で開く。?course=early でも開ける
- 「行った」印・回り方・選んだ場所の保存キーはコースごと（kyoto-maps-shirahama-visited-late など）
- shirahama/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='shirahama', i18n='SHIRAHAMA_I18N', count=8, data_v=1, bump=100,
    head='白浜の1日（白浜温泉に泊まって）',
    title='白浜の1日｜三段壁・千畳敷・崎の湯・円月島の夕日、アドベンチャーワールド Shirahama MAP',
    desc='白浜温泉に泊まって回る1日。朝の白良浜から、三段壁の洞窟、千畳敷、海辺の露天風呂・崎の湯、京都大学白浜水族館と南方熊楠記念館、円月島の夕日、夜は長生の湯とラーメン。アドベンチャーワールドの日のコースも。明光バスの時刻とタトゥーの情報つき。A day in Shirahama Onsen: the white beach, Sandanbeki cave, Senjojiki, the seaside Saki-no-yu bath, sunset at Engetsu Island and a hot spring with ramen, plus an Adventure World course, with bus times and tattoo notes.',
    main='白浜の1日', alt='A day in Shirahama', sub='白浜温泉に泊まって Shirahama MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/shirahama/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_shirahama.py と scripts/sync_higashiyama.py の説明を参照"),
])
# ボタンは「海と温泉をめぐる」を先（左）に
fix(f'{R}/shirahama/index.html', [(
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '      <button type="button" data-course="late" data-t="courseLate">海と温泉をめぐる</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">アドベンチャー\nワールドの日</button>\n')])
print('shirahama: course buttons applied')
