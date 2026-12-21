---
id: K2639
title: Max–Minスコアゲームの空盤の値はn=1..6でV=W=1, 3, 5, 6, 7, 9（先手の有利さなし）、乱数プレイの手番側勝率はn=4で0.302、n=5で0.497、n=6で0.583
kind: computation
status: computed
topics:
- variants
- statistics
- maximal-safe
- maximum-safe
aliases:
- score game
- スコアゲーム
- Max-Min stone count
- random play win probability
relations:
- type: related
  target: K0026
  note: スコアゲームの値は最小極大サイズs_nと最大安全サイズK_nの間に挟まれる (s_n ≤ W_n ≤ V_n ≤ K_n がn≤6で成立)
- type: related
  target: K0029
  note: 最大安全サイズK_n (n≤6で2n−1) がスコアの上界。6×6ではV=W=9 < K_6=11
- type: verifies
  target: K0310
  note: 6×6のmisère空盤が後手勝ちを、全安全局面の全局面計算 (2実装) で再確認
- type: supports
  target: K0004
  note: n≤6のg(空盤) と層別P局面数が全局面計算で再現
- type: related
  target: K2638
  note: 同じ全局面DP。通常プレイの勝敗 (4×4だけ後手勝ち) と整合
artifacts:
- path: research/experiments/score-game-census-20261219/README.md
  role: source
  note: 定義・結果表・1石局面のV/W分布・層別統計・実装と検証・再現コマンド
- path: research/experiments/score-game-census-20261219/census.cpp
  role: solver
  note: 全安全局面を列挙し石数降順で評価するC++実装 (Briefから独立作成)
- path: research/experiments/score-game-census-20261219/score_ref.cpp
  role: verifier
  note: オーケストレータの独立C++実装
- path: research/experiments/score-game-census-20261219/score_ref.py
  role: verifier
  note: オーケストレータの独立Python実装。RをFractionで厳密に計算
- path: research/experiments/score-game-census-20261219/exact_r.py
  role: verifier
  note: n≤5のR(空盤)をFractionで計算するワーカー作成の検証器
- path: research/experiments/score-game-census-20261219/output/results.json
  role: data
  note: n=1..6の層別統計・Grundyヒストグラム・終端分布・V・W・R
- path: research/experiments/score-game-census-20261219/output/run.log
  role: log
  note: census.cpp のワーカー実行ログ
- path: research/experiments/score-game-census-20261219/output/census_rerun.log
  role: log
  note: オーケストレータによる再ビルド・再実行 (計時間を除きresults.jsonと一致)
- path: research/experiments/score-game-census-20261219/output/score_ref_cpp_n6.log
  role: log
  note: 独立C++実装の6×6の結果
- path: research/experiments/score-game-census-20261219/output/score_ref_py_n5.log
  role: log
  note: 独立Python実装の5×5の結果 (R(空盤) の既約分数を含む)
- path: research/experiments/score-game-census-20261219/MANIFEST-sha256.txt
  role: manifest
  note: 実験ディレクトリ内の全ファイルのsha256 (自己エントリなし)
scope: 標準q=4の正方形盤B_n (n≤6)。全安全局面。スコアは最終石数、MAX=空盤の手番側 (V) または MIN=空盤の手番側 (W)。乱数プレイは両者が合法手を一様に選ぶ
evidence: 有限計算。2実装 (C++ 2種) がn≤6の全項目で一致し、n≤5はPython (Fraction) とも一致。R(空盤) の既約分数はn≤5で2つの独立計算が一致
---

# Max–Min スコアゲームと乱数プレイ (n ≤ 6)

## 定義

安全局面 S から合法手を1つずつ追加し、打てなくなった時点の石数 |S| をスコアとする。
MAX はスコアを大きく、MIN は小さくしたい。空盤で MAX が先手の値を V(空盤)、MIN が先手の
値を W(空盤) とすると、k = |S| の偶奇で手番側が決まる:

    V(S) = |S| (終端); k 偶数なら max_p V(S+p)、k 奇数なら min_p V(S+p)
    W(S) = |S| (終端); k 偶数なら min_p W(S+p)、k 奇数なら max_p W(S+p)

乱数プレイの勝率 R(S) = 0 (終端)、それ以外 1 − mean_p R(S+p) (手番側の勝率)。

## 結果

| n | V_n | W_n | R(空盤) | s_n | K_n |
|---|---:|---:|---|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 3 | 3 | 1 | 3 | 3 |
| 3 | 5 | 5 | 1 | 5 | 5 |
| 4 | 6 | 6 | 1827569507/6054048000 ≈ 0.30188 | 5 | 7 |
| 5 | 7 | 7 | 2098233734897851147/4218230592576000000 ≈ 0.49742 | 5 | 9 |
| 6 | 9 | 9 | ≈ 0.58287 | 6 | 11 |

- V_n = W_n が n ≤ 6 のすべてで成立する。先手番は MAX にとって有利ではない (内部局面では
  V ≠ W になり得る: 5×5 の1石局面は V = 7 が25個、W は 7 が21個・8 が4個で、8 になるのは
  MIN が隅を打った場合)。
- n ≤ 3 は全ての極大安全集合が同じサイズなので R = 1。
- 6×6 の V = W = 9 は最大安全サイズ K_6 = 11 より 2 小さい。MIN は MAX の 11 石を阻止できる。

## 根拠と検証

- `census.cpp` (ワーカー) と `score_ref.cpp` (オーケストレータ、定義のみから独立作成) が
  n ≤ 6 の全項目で一致。`score_ref.py`・`exact_r.py` の Fraction による R(空盤) の既約分数が
  n ≤ 5 で一致。
- 交叉チェックが `score_ref.cpp` 初版のバグ (W を子の V から計算) を発見し、修正した。
- g(空盤) = 1,1,1,0,1,1、全安全局面数、misère 空盤 (4×4 だけ先手勝ち) は既知値と一致。

## 限界

- n ≤ 6。n=7 は約 8.6 GB のメモリが必要で未実施。
- V_n = W_n (n ≤ 6) は観察であり、一般的な理由は不明。
- 乱数プレイは「一様ランダム」という特定の非最適プレイヤーに対する値。
