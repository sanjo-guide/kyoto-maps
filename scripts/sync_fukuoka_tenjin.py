#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を fukuoka-tenjin/ に写し、このマップ用の差分をかけ直す。

使い方: python3 scripts/sync_fukuoka_tenjin.py   （データを直したときは、先に python3 scripts/build_fukuoka_tenjin_data.py）
- 2026-11-30 に福岡市内の1日（fukuoka-city）から分けたマップ。コースは1つ
- 差分のかけ方は scripts/sync_fukuoka_city.py の single_course()（中で scripts/sync_higashiyama.py を実行し、コースのボタンの段を消す）
- 「選んで回る」は data の plan（最初から「選んで回る」で開き、時間割どおりの場所が選んである）
- fukuoka-tenjin/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sync_fukuoka_city import single_course

single_course(dict(
    id='fukuoka-tenjin', i18n='FUKUOKA_TENJIN_I18N', count=9, data_v=1, bump=101,
    head='福岡 天神と大濠公園の1日（警固神社・明治の洋館・ひらお・福岡城跡・大濠公園・美術館・西公園・天神の屋台）',
    title='福岡 天神と大濠公園｜警固神社・貴賓館・ステップガーデン・ひらお・福岡城跡・大濠公園・福岡市美術館・西公園 Fukuoka Tenjin &amp; Ohori MAP',
    desc='天神から歩きと地下鉄2駅で回る福岡の1日。警固神社と明治の洋館（赤煉瓦文化館・貴賓館）、アクロス福岡のステップガーデンと天ぷらのひらお、福岡城跡と大濠公園、池のほとりの福岡市美術館、夕方は西公園から博多湾、夜は天神の屋台。月曜の休み・屋台の決まりつき。A day in Tenjin and Ohori Park: Kego Shrine, two Meiji buildings, the ACROS Step Garden and tempura at Hirao, the castle ruins, Ohori Park and the art museum, Hakata Bay from Nishi Park at dusk, and the Tenjin yatai.',
    main='福岡 天神と大濠公園', alt='Fukuoka: Tenjin &amp; Ohori Park', sub='天神 Fukuoka MAP'))
