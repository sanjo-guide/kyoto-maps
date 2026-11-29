#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を fukui/ に写し、福井（金沢から日帰り）用の差分をかけ直す。

使い方: python3 scripts/sync_fukui.py   （データを直したときは、先に python3 scripts/build_fukui_data.py）
- 差分は東山マップと同じ（コースの切り替え・最初から「選んで回る」・defaultPicks・写真のクレジット・data.focus など）。
  中身は scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- コースは2つ（early / late はコース切り替えの仕組みの名前を借りているだけ。どちらも金沢9:05発）：
    late  ＝東尋坊と三国・あわら温泉（data/routes/fukui.json。最初はこちらで開く）
    early ＝丸岡城と永平寺・福井（data/routes/fukui-early.json）
  どちらも scripts/build_fukui_data.py が作る。?course=early でも開ける
- このマップだけの差分：一覧の上のボタンの文言と順番（「東尋坊・三国・あわら温泉」を先に）
- 「行った」印・選んだ場所の保存キーはコースごと（kyoto-maps-fukui-visited-late など）
- fukui/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='fukui', i18n='FUKUI_I18N', count=7, data_v=1, bump=101,
    head='福井（金沢から日帰り）',
    title='福井｜金沢から日帰り 東尋坊・あわら温泉、丸岡城・永平寺 Fukui MAP',
    desc='金沢から新幹線で26分の芦原温泉からバスで。海のコースは朱色の橋の雄島、東尋坊の断崖、北前船の港町・三国、夕方はあわら温泉の足湯と総湯。お城とお寺のコースは現存天守の丸岡城、杉の森の永平寺、福井の大名の庭とソースカツ丼。バスの時刻、フリーきっぷ、休みの曜日、タトゥーのことまで。A day trip from Kanazawa to Fukui by Shinkansen and bus: Oshima’s red bridge, the Tojinbo cliffs, old Mikuni and the Awara hot springs; or Maruoka Castle, Eiheiji temple in the cedars, a feudal garden and sauce katsu-don in Fukui. Bus times, passes, closing days and tattoo notes.',
    main='福井', alt='Fukui', sub='金沢から日帰り Fukui MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})


def fix(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:80], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


fix(f'{R}/fukui/js/app.js', [
    ("違いは scripts/sync_higashiyama.py の説明を参照",
     "違いは scripts/sync_fukui.py と scripts/sync_higashiyama.py の説明を参照"),
])
fix(f'{R}/fukui/index.html', [(
    '    <p class="sw-label" data-t="swCourse">出発時間</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="出発時間">\n'
    '      <button type="button" data-course="early" data-t="courseEarly">早朝に出発</button>\n'
    '      <button type="button" data-course="late" data-t="courseLate">9〜10時に出発</button>\n',
    '    <p class="sw-label" data-t="swCourse">コース</p>\n'
    '    <div class="modesw coursesw" role="group" data-t-aria="courseAria" aria-label="コース">\n'
    '      <button type="button" data-course="late" data-t="courseLate">東尋坊・三国\nあわら温泉</button>\n'
    '      <button type="button" data-course="early" data-t="courseEarly">丸岡城・永平寺\n福井</button>\n')])
print('fukui: course buttons applied')
