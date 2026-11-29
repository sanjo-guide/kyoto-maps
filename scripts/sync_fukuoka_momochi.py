#!/usr/bin/env python3
"""ルート型のテンプレート（eizan-line/）の index.html・css・app.js を fukuoka-momochi/ に写し、このマップ用の差分をかけ直す。

使い方: python3 scripts/sync_fukuoka_momochi.py   （データを直したときは、先に python3 scripts/build_fukuoka_momochi_data.py）
- 2026-11-30 に福岡市内の1日（fukuoka-city）から分けたマップ。コースは1つ
- 差分のかけ方は scripts/sync_fukuoka_city.py の single_course()（中で scripts/sync_higashiyama.py を実行し、コースのボタンの段を消す）
- 「選んで回る」は data の plan（最初から「選んで回る」で開き、時間割どおりの場所が選んである）
- fukuoka-momochi/js/i18n.js はこのマップ専用なので触らない。テンプレートに新しい文言キーが増えたら、i18n.js に手で足す
- このマップだけ更新したときは、data_v（データ）と bump（css・js）の数字を上げる
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sync_fukuoka_city import single_course

single_course(dict(
    id='fukuoka-momochi', i18n='FUKUOKA_MOMOCHI_I18N', count=7, data_v=1, bump=101,
    head='福岡 ももちと西新の1日（西新の商店街・紅葉八幡宮・元寇防塁・福岡市博物館・BOSS E・ZO・ももち浜・福岡タワーの夕日）',
    title='福岡 ももちと西新｜紅葉八幡宮・元寇防塁・福岡市博物館・BOSS E・ZO・ももち浜・福岡タワー Fukuoka Momochi MAP',
    desc='地下鉄で西新へ出て回る福岡の海辺の1日。西新の商店街、紅葉八幡宮、元寇防塁、金印の福岡市博物館、ドーム前の BOSS E・ZO でお昼と王貞治ベースボールミュージアム・チームラボ、ももち浜を歩いて福岡タワーから博多湾の夕日。A day by the sea in Fukuoka: Nishijin’s shopping streets, Momiji Hachimangu, the Mongol-invasion wall, the Gold Seal museum, lunch and attractions at BOSS E・ZO by the dome, Momochi beach and sunset from Fukuoka Tower.',
    main='福岡 ももちと西新', alt='Fukuoka: Momochi &amp; Nishijin', sub='ももち Fukuoka MAP'))
