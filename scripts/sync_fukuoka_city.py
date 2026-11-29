#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を fukuoka-city/ に写し、福岡 博多のマップ用の差分をかけ直す。

使い方: python3 scripts/sync_fukuoka_city.py   （データを直したときは、先に python3 scripts/build_fukuoka_city_data.py）
- 共通の差分（最初から「選んで回る」・defaultPicks・写真のクレジット・要確認の一文・data.focus など）は
  scripts/sync_higashiyama.py にあり、ここではこのマップの名前と番号だけを渡して、そのファイルを実行する
- そのあと、コースが1つだけの形にする（形は scripts/sync_kanazawa_west.py と同じ）：一覧の上のコースのボタンの段を消し、
  データはいつも data/routes/fukuoka-city.json を読む
- 2026-11-30 に福岡市内をエリアごとのマップに分けた（博多＝ここ、天神 fukuoka-tenjin、ももち fukuoka-momochi、能古島 nokonoshima、志賀島 shikanoshima）。
  前に配った ?course=early（能古島へ渡るコース）のリンクは ../nokonoshima/ へ転送する。番号が変わったので保存キーは keyv='-b'
- 新しいマップの sync も、このファイルの single_course() を使う（scripts/sync_fukuoka_tenjin.py など）
- fukuoka-city/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
- 置き換え先が見つからないと途中で止まる（そのときはこのスクリプトを直す）
"""
import os, re, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def patch(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)


def single_course(CFG, redirect=None):
    """sync_higashiyama.py を CFG で実行し、コースが1つだけの形にする。redirect は ?course=early を転送する先（../<id>/）"""
    runpy.run_path(os.path.join(R, 'scripts', 'sync_higashiyama.py'), init_globals={'CFG': CFG})
    mid = CFG['id']
    pairs = [
        (f"   Data: ../data/routes/{mid}.json と {mid}-early.json（コースで読み分ける。写真は ../images/{mid}/）. Texts: js/i18n.js\n"
         "   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py の説明を参照",
         f"   Data: ../data/routes/{mid}.json（コースは1つ。写真は ../images/{mid}/）. Texts: js/i18n.js\n"
         f"   eizan-line/js/app.js の複製。違いは scripts/sync_higashiyama.py と scripts/sync_{mid.replace('-', '_')}.py の説明を参照"),
        ("(location.search.match(/[?&]course=(early|late)/) || [])[1] || load(KEY_COURSE)", "'late'"),
    ]
    if redirect:
        pairs.append(("  var course = { id: 'late' };",
                      f"  // 前に配った ?course=early のリンクは、別のマップに分けた {redirect} へ\n"
                      f"  if (/[?&]course=early(&|$)/.test(location.search)) location.replace('{redirect}');\n"
                      "  var course = { id: 'late' };"))
    patch(f'{R}/{mid}/js/app.js', pairs)
    s = open(f'{R}/{mid}/index.html', encoding='utf-8').read()
    m = re.search(r'    <p class="sw-label" data-t="swCourse">.*?    </div>\n', s, re.S)
    assert m and s.count(m.group(0)) == 1
    s = s.replace(m.group(0), '')
    open(f'{R}/{mid}/index.html', 'w', encoding='utf-8').write(s)
    print(f'patched {mid} (one course)')


if __name__ == '__main__':
    CFG = dict(
        id='fukuoka-city', i18n='FUKUOKA_CITY_I18N', count=11, data_v=2, bump=102, keyv='-b',
        head='福岡 博多の1日（住吉神社・楽水園・櫛田神社・旧市街の寺・川端・キャナルシティ・中洲の屋台）',
        title='福岡 博多｜住吉神社・楽水園・櫛田神社・承天寺・東長寺・聖福寺・キャナルシティ・中洲の屋台 Fukuoka Hakata MAP',
        desc='博多駅から歩いて回る福岡・博多の1日。朝は住吉神社とビルの谷間の日本庭園・楽水園、櫛田神社の飾り山笠、お昼は博多一双の豚骨ラーメン、午後は承天寺・東長寺・聖福寺の旧市街と川端通商店街、福岡アジア美術館、夕暮れの那珂川からキャナルシティの噴水ショー、夜は中洲の屋台。休みの日・屋台の決まり・最終の地下鉄つき。A day on foot from Hakata Station: Sumiyoshi Shrine and the Rakusuien garden, Kushida Shrine, tonkotsu ramen, the old temple quarter, the Kawabata arcade and the Asian Art Museum, dusk on the river, the Canal City fountain show and the Nakasu yatai.',
        main='福岡 博多', alt='Fukuoka: Hakata', sub='博多 Fukuoka MAP')
    single_course(CFG, redirect='../nokonoshima/')
