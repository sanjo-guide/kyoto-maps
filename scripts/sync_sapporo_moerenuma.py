#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を sapporo-moerenuma/ に写し、差分をかけ直す。

使い方: python3 scripts/sync_sapporo_moerenuma.py   （データを直したときは、先に python3 scripts/build_sapporo_moerenuma_data.py）
- 差分は scripts/sync_sapporo_maruyama.py と同じ（コースは1つ。中身は sync_higashiyama.py）。ここでは名前と番号だけを渡す
- sapporo-moerenuma/js/i18n.js はこのマップ専用なので触らない
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, runpy

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = dict(
    id='sapporo-moerenuma', i18n='SAPPORO_MOERENUMA_I18N', count=4, data_v=3, bump=102,
    head='札幌 モエレ沼公園とサッポロビール',
    title='札幌 モエレ沼公園とサッポロビール｜イサム・ノグチの公園・ビール博物館・ジンギスカン Sapporo Moerenuma MAP',
    desc='札幌駅〜大通〜すすきののホテルから1日。イサム・ノグチが設計したモエレ沼公園とガラスのピラミッド、サッポロファクトリーでお昼（冬はジャンボクリスマスツリー）、明治の赤れんがのサッポロビール博物館、晩ごはんはとなりのビール園でジンギスカン。バスの時刻と冬の注意つき。A day in east Sapporo from a hotel by the station, Odori or Susukino: Isamu Noguchi’s Moerenuma Park and its Glass Pyramid, lunch at Sapporo Factory, the red-brick Sapporo Beer Museum and a grilled-lamb dinner at the Beer Garten next door, with bus times and winter notes.',
    main='モエレ沼公園とサッポロビール', alt='Moerenuma Park & Sapporo Beer', sub='札幌 Sapporo Moerenuma MAP')
runpy.run_path(os.path.join(R, 'scripts', 'sync_sapporo_maruyama.py'), init_globals={'CFG': CFG})
