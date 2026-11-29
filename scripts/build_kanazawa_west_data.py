#!/usr/bin/env python3
"""金沢 長町と美術館（金沢駅のまわりのホテルから）のデータを書き出す。コースは1つ。

使い方: python3 scripts/build_kanazawa_west_data.py   （そのあと python3 scripts/sync_kanazawa_west.py）
- data/routes/kanazawa-west.json … 9時半ごろ出発。長町（野村家）→21世紀美術館→鈴木大拙館→妙立寺（電話予約）→にし茶屋街→魚がし食堂（中央市場店）
- 2026-11-29 に kanazawa-city（最初は3コース）の west コースを、別のマップとして分けたもの。
  スポットの文章・料金・出典と時間割（WEST）は scripts/build_kanazawa_city_data.py の中にあり、ここではそれを読み込んで書き出すだけ
  （直すときは build_kanazawa_city_data.py を直して、両方のスクリプトを実行する。データを直接直さない）
- 2つ目のコースは作っていない（同じ場所を順番だけ変えても、別の1日にならないため）
- 写真：images/kanazawa-west/<スポットのid>-<番号>.jpg（すべてオーナーの写真。kanazawa-city と同じ選び方）
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_kanazawa_city_data as K

K.build("kanazawa-west", (K.WEST,), "build_kanazawa_west_data.py")
