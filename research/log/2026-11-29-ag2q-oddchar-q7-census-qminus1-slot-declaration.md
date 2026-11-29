# 2026-11-29 AG(2,q) 奇数qレーン 宣言: AG(2,7) 全サイズ cap census と サイズ6 (q−1) slot の構造 (K1423 残課題着手)

- 宣言時 HEAD pin: d1b8d49acdcf5a871b5c68875aaf80bdb2dfe392
- 仮K番号: K1427 (main最新で K1426 まで確認済み・統合時に再採番判定)
- 題目: AG(2,7) (q=7, 素体 GF(7)) の全 cap をサイズ1..8 で全列挙し、サイズ別個数・joint (u, 完全) ヒストグラム・完全 cap スペクトラムを確定する。特にサイズ6 (=q−1) slot の完全 cap 全体を列挙し、K1422 定理4が予測する「secant 型円錐曲線切断 (t=2, u=2, 完全) 8,232個」との集合比較で構造判定する。
- 動機: K1423 備考の残課題「サイズq−1 slot の構造と計数、AG(2,7) の全サイズ census によるスペクトラム拡張」の直接着手。m(7)=6 (K1418 データ点) の正体の全数確定。
- 事前登録 (較正・検証で以下を確認予定):
  - サイズ7 cap 51,744 個・joint {u0,不完全:49392, u1,完全:2352} (K1422 出版 dfs7_caps.txt との照合)
  - サイズ8 cap 6,174 個・すべて完全・external 切断 (K1423 perT[0])
  - secant 切断の個数 = perT[2] = (q+1)q³(q−1)/2 = 8,232・それぞれ u=2・完全 (K1422 定理4: 完全⟺q≥2t+2, 7≥6)
  - 完全 cap のサイズは 6..8 のみ (m(7)=6・サイズ<6 に完全なし・サイズ9以上 cap は PG arc 上限 q+1=8 により存在しない)
  - 主判定 (開放): 完全サイズ6 cap の集合と secant 切断 8,232 個の集合が一致するか (完全=secant 切断なら q−1 slot はこれで q=7 有限全数記述、超過があれば新族の発見として分類)
- 方法: Node (census_q7.js, bitmask DFS) で全列挙、Python (verify_q7.py, 独立実装・int % 体・別line集合構成・円錐曲線は2次形式全走査) で検証。K1422/K1423 出版値との較正。
- 実験dir: research/experiments/ag2q-oddchar-q7-full-cap-census-qminus1-slot-20261129/
- 方針: publish-then-execute (kit part A を宣言直後に出版しリセット耐性を確保)。branch/PR は作らない。11×11 空盤・19 roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict 不消費 (本作業は有限幾何 bookkeeping のみ)。
