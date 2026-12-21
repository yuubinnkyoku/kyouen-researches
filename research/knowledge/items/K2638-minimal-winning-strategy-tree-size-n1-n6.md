---
id: K2638
title: 最小勝利戦略木のサイズT(空盤)はn=1..6で1, 4, 49, 1132, 2216, 43423（勝者の意思決定ノード数）
kind: computation
status: computed
topics:
- strategy-length
- verification
aliases:
- strategy tree size
- 最小勝利戦略木
- minimal winning strategy tree
relations:
- type: related
  target: K0004
  note: 同じ安全局面集合上の計算。N/P分類（g=0か否か）の層別個数が整合
- type: related
  target: K0014
  note: 4×4は後手必勝なのでT(空盤)=1132は後手側の最小戦略木
- type: related
  target: K0029
  note: 終端局面の石数（最大安全サイズK_n=1,3,5,7,9,11、最小極大サイズs_n）がTの末端に現れる
- type: related
  target: K2637
  note: 3×3の固定ペア戦略は同じ尺度で633ノード。最小49より約13倍大きい
- type: related
  target: K0310
  note: 同じ全局面DPでmisèreの空盤勝敗も再現（4×4だけ先手勝ち）
artifacts:
- path: research/experiments/strategy-tree-size-20261219/README.md
  role: source
  note: 定義・結果表・n=6の層別統計・観察・実装と検証・再現コマンド
- path: research/experiments/strategy-tree-size-20261219/treesize.cpp
  role: solver
  note: 全安全局面を列挙し石数降順でDPするC++実装（Briefから独立作成）
- path: research/experiments/strategy-tree-size-20261219/treesize_ref.cpp
  role: verifier
  note: オーケストレータの独立実装。内側の和を孫局面について文字通り評価
- path: research/experiments/strategy-tree-size-20261219/verify.py
  role: verifier
  note: n≤4の独立Python検証器
- path: research/experiments/strategy-tree-size-20261219/tree_ref.py
  role: verifier
  note: オーケストレータの独立Python（n≤5、空盤から到達可能な局面のみ）
- path: research/experiments/strategy-tree-size-20261219/output/results.json
  role: data
  note: n=1..6の層別統計・T(空盤)・Grundy・misère・検査結果
- path: research/experiments/strategy-tree-size-20261219/output/run.log
  role: log
  note: treesize.cpp の最終実行ログ
- path: research/experiments/strategy-tree-size-20261219/output/treesize_ref.log
  role: log
  note: 独立実装の実行ログ。n=1..6の全層統計がresults.jsonと一致
- path: research/experiments/strategy-tree-size-20261219/output/treesize_rerun.log
  role: log
  note: オーケストレータによる再ビルド・再実行（計時間を除きresults.jsonと一致）
- path: research/experiments/strategy-tree-size-20261219/output/verify_py.log
  role: log
  note: verify.py 4 の結果（OVERALL PASS）
- path: research/experiments/strategy-tree-size-20261219/output/tree_ref_py.log
  role: log
  note: 独立Pythonの結果（n≤5のT(空盤)が一致）
- path: research/experiments/strategy-tree-size-20261219/MANIFEST-sha256.txt
  role: manifest
  note: 実験ディレクトリ内の全ファイルのsha256（自己エントリなし）
scope: 標準q=4・通常プレイの正方形盤B_n（n≤6）。Tは「勝者が着手を選ぶノード」を手順ごとに数えた木サイズで、局面の重複は圧縮しない
evidence: 有限計算。2実装（C++、恒等式使用／C++、文字通り評価）がn≤6の全層統計で一致し、n≤4はPython検証器、n≤5は別のPython実装も一致
---

# 最小勝利戦略木のサイズ T(空盤)

## 定義

安全局面 S について、手番側が勝つ局面を N、負ける局面を P とする（合法手なし = P）。
勝者が勝つための戦略木のサイズを、勝者が着手を選ぶノードの個数で測る（同じ局面でも
手順が違えば別に数える）。

    T(S) = 0                                                    (S は終端)
    T(S) = 1 + min_{勝ち手 p} Σ_{S+p の全合法応手 q} T(S+p+q)     (S が N)
    T(S) = Σ_{全合法手 p} T(S+p)                                 (S が P)

勝ち手 p に対して S+p は P なので内側の和は T(S+p) に等しい。

## 結果

| n | 空盤 | T(空盤) | 全局面中の最大 T |
|---|---|---:|---:|
| 1 | 先手勝ち | 1 | 1 |
| 2 | 先手勝ち | 4 | 4 |
| 3 | 先手勝ち | 49 | 49 |
| 4 | 後手勝ち | 1,132 | 1,132 |
| 5 | 先手勝ち | 2,216 | 2,838 |
| 6 | 先手勝ち | 43,423 | 57,363 |

4×4 は後手勝ちなので T(空盤) は後手の最小戦略木。全層の統計（N/P、勝ち手が1通りの N 局面の
個数、勝ち手数の最大、T の最大）は `output/run.log`・`output/results.json`。

## 観察

- T は n について単調ではない（1,132 → 2,216 → 43,423）。5×5 は全安全局面 151,394 に対し
  最小戦略木は 2,216 ノード。
- 3×3 の固定ペア戦略（中央初手、相手の手に固定の相方で応じる、K2637）を同じ尺度で数えると
  1 + (8 + 8·6 + 8·6·4 + 8·6·4·2) = 633 ノードで、最小の 49 の約13倍。マッチング4対という
  短い記述の戦略は、木としては小さくない。記述の短さと木の小ささは別の量。
- 6×6 の1石局面はすべて P で、T の最大は 57,363（空盤の 43,423 より大きい）。

## 根拠と検証

- `treesize.cpp`：全安全局面を DFS で列挙しハッシュ表に入れ、石数降順で DP。
- `treesize_ref.cpp`（オーケストレータ、定義のみから独立作成）：同じ列挙だが二分探索で
  子を探し、**内側の和を孫局面について文字通り評価**。n = 1..6 の全層統計が完全一致。
- `verify.py`（n ≤ 4）、`tree_ref.py`（n ≤ 5）：Python による別計算も一致。
- 回帰値 F_n・安全局面総数・g(空盤)・空盤の勝敗は既知値と一致。

## 限界

- n ≤ 6。n=7 は安全局面 179,810,350 個でメモリ約 14 GB が必要なため未実施。
- T の定義（勝者の意思決定ノード、手順ごとに数える）は一つの選択である。DAG として圧縮した
  サイズや、証明書としての検証コストは別の量。
