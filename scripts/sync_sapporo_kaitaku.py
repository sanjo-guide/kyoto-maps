#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を sapporo-kaitaku/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_sapporo_kaitaku.py   （データを直したときは、先に python3 scripts/build_sapporo_kaitaku_data.py）
- 差分は scripts/sync_sapporo_maruyama.py と同じ（コースは1つ。中身は sync_higashiyama.py）。ここでは名前と番号だけを渡す
- sapporo-kaitaku/js/i18n.js はこのマップ専用なので触らない
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='sapporo-kaitaku', i18n='SAPPORO_KAITAKU_I18N', count=4, data_v=4, bump=103,
    head='札幌 北海道開拓の村と北海道博物館',
    title='札幌 北海道開拓の村と北海道博物館｜明治の村と北海道の歴史 Historical Village of Hokkaido MAP',
    desc='札幌駅〜大通〜すすきののホテルから1日。明治・大正の建物52棟が並ぶ北海道開拓の村を雪の中で歩いて、村の食堂でお昼。午後は北海道博物館でアイヌの文化と北海道の成り立ち。夜は街へ戻ってすすきの。バスの時刻、冬の月曜休み、共通入場券つき。A day east of Sapporo from a hotel by the station, Odori or Susukino: the Historical Village of Hokkaido, fifty-two Meiji and Taisho buildings in the snow, lunch in the village, the Hokkaido Museum on Ainu culture and the island’s history, and dinner back in Susukino, with bus times, winter Monday closures and the joint ticket.',
    main='北海道開拓の村と北海道博物館', alt='Historical Village & Hokkaido Museum', sub='札幌 Sapporo Kaitaku MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_sapporo_maruyama.py'), init_globals={'CFG': CFG})
