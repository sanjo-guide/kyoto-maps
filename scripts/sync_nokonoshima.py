#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を nokonoshima/ に写し、このマップ用の差分をかけ直す。

使い方: python3 scripts/sync_nokonoshima.py   （データを直したときは、先に python3 scripts/build_nokonoshima_data.py）
- 2026-11-30 に fukuoka-city の「能古島へ渡る」コースを分けたマップ。fukuoka-city/?course=early はここへ転送される。コースは1つ
- 差分のかけ方は scripts/sync_fukuoka_city.py の single_course()（中で scripts/sync_higashiyama.py を実行し、コースのボタンの段を消す）
- 「選んで回る」は data の plan（最初から「選んで回る」で開き、時間割どおりの場所が選んである）
- nokonoshima/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sync_fukuoka_city import single_course

single_course(dict(
    id='nokonoshima', i18n='NOKONOSHIMA_I18N', count=5, data_v=1, bump=101,
    head='福岡 能古島の1日（愛宕神社・小戸公園・姪浜のフェリー・能古島の港・のこのしまアイランドパーク）',
    title='福岡 能古島｜愛宕神社・小戸公園・フェリーで10分の島の花畑 Nokonoshima MAP',
    desc='博多湾に浮かぶ能古島へ渡る福岡の1日。朝は愛宕神社の丘から街と島を見下ろし、小戸公園の海辺から、姪浜のフェリーで10分。島の港を歩いて、のこのしまアイランドパークの花畑で海を見ながらお昼、帰りは17時の船。フェリーと島のバスの時刻つき。A day on Nokonoshima in Hakata Bay: the view from Atago Shrine, Odo Park by the sea, a 10-minute ferry, the island port and lunch among the flower fields of Nokonoshima Island Park, with ferry and island-bus times.',
    main='福岡 能古島', alt='Nokonoshima, Fukuoka', sub='能古島 Nokonoshima MAP'))
