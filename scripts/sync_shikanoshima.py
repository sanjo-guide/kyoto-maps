#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を shikanoshima/ に写し、このマップ用の差分をかけ直す。

使い方: python3 scripts/sync_shikanoshima.py   （データを直したときは、先に python3 scripts/build_shikanoshima_data.py）
- 2026-11-30 に福岡市内を分けたときに新しく作ったマップ。コースは1つ
- 差分のかけ方は scripts/sync_fukuoka_city.py の single_course()（中で scripts/sync_higashiyama.py を実行し、コースのボタンの段を消す）
- 「選んで回る」は data の plan（最初から「選んで回る」で開き、時間割どおりの場所が選んである）
- shikanoshima/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sync_fukuoka_city import single_course

single_course(dict(
    id='shikanoshima', i18n='SHIKANOSHIMA_I18N', count=5, data_v=1, bump=101,
    head='福岡 志賀島の1日（市営渡船・志賀海神社・潮見公園・休暇村志賀島と勝馬の海・金印公園）',
    title='福岡 志賀島｜志賀海神社・潮見公園・休暇村の温泉・金印公園・夕方の船 Shikanoshima MAP',
    desc='博多ふ頭から船で30分、金印の島・志賀島の1日。海神の総本社・志賀海神社から山道を歩いて潮見公園の展望台、北の端の休暇村志賀島でサザエ丼と温泉、勝馬の海、金印公園。帰りは夕方の船。船とバスの時刻、タトゥーの決まりつき。A day on Shikanoshima, 30 minutes by boat from Hakata Port: Shikaumi Shrine, the hilltop lookout, lunch and a hot spring at Kyukamura, Katsuma beach and Kinin Park, back on the evening boat.',
    main='福岡 志賀島', alt='Shikanoshima, Fukuoka', sub='志賀島 Shikanoshima MAP'))
