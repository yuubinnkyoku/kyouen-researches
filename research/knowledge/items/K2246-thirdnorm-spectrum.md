---
id: K2246
title: "第3最小ノルムとスペクトルの最初の3値（d=2..7 完全列挙 + d=2..9 正準先行者解析で機械確定）: 零和 2d 点集合の Σt² スペクトルは 1番目 min=d(d+1)(2d+1)/3（witness {±1,…,±d} のみ・K2244）→ 2番目 min+2d（witness A,B の2組・K2245）→ 3番目は d=2: min+4d+2（witness C のみ）・d=3: min+4d（2組）・d≥4: min+4d−4（2組・witness は A∖{−(d−1),−2}∪{−d,−1} と鏡像）。min+2d と第3最小の間にも値はなし（d=2..7 の全走査で確認）。正準先行者の完全列挙（V6a・d=2..9）: pred(minset)={A,B,C}・pred(A)=pred(B) は4ノルム {min+4d−4, min+4d, min+6d, min+6d+2}（d=3 は3組・d=2 は1組）で第3最小=μ₃ はその最小値と C の最小。一般 d の証明概略（本項では主張せず）: 第3最小集合の正準交換は {minset,A,B} に着地し T∈pred(minset)∪pred(A)∪pred(B) に帰着。ゲームデータ整合: d=3 の G₃(0,40)（K2241・D∞=2）と d=4 の G₄(0,72)（K2243・D∞=2・禁止2組）が第3最小の witness 2組と一致"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-ddim-moment-curve-0735z-20261213/
topics: [geometry, parabola, d-dimensional, number-theory, stabilization-length]
aliases:
- third minimal norm (machine-established d=2..7 by exhaustive enumeration, d=2..9 by canonical-predecessor analysis): d=2 gives min+4d+2 with the unique witness C; d=3 gives min+4d; d>=4 gives min+4d-4, each with exactly two mirror witnesses
- the norm spectrum of zero-sum 2d-point sets starts min, min+2d, then the third value with no gaps in between (verified d=2..7)
- canonical-predecessor analysis (V6a, d=2..9): pred(minset)={A,B,C}; pred(A)=pred(B) has exactly 4 norms {min+4d-4, min+4d, min+6d, min+6d+2} for d>=4 (3 for d=3, 1 for d=2); the third minimum is the min over these and C
- game-data consistency: G3(0,40) (K2241, D_inf=2) and G4(0,72) (K2243, D_inf=2, 2 forbidden sets) match the third-minimum witnesses
relations:
- type: extends
  target: K2245
  note: "第2最小ノルム定理（min と min+2d のギャップ）に続き、スペクトルの第3値を確定。正準交換チェーンと pred(minset)={A,B,C} の構造を共有"
- type: related
  target: K2241
  note: "d=3 の G₃(0,40)（非剛性・D∞=2）の禁止集合が第3最小 witness 2組と一致"
- type: related
  target: K2243
  note: "d=4 の G₄(0,72)（非剛性・D∞=2・禁止2組）が第3最小 witness 2組と一致"
artifacts:
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/scripts/thirdnorm_analysis.py
  role: verifier
  note: "V6a: pred(minset)/pred(A)/pred(B) の完全列挙と μ₃ の確認（d=2..9）"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/thirdnorm_check.log
  role: data
  note: "V6a ログ（ALL PASS・pred(A) のノルムリストつき）"
- path: research/experiments/parabola-ddim-moment-curve-0735z-20261213/output/thirdnorm_scan.log
  role: data
  note: "d=2..7 全走査でスペクトル最初の3値・witness 数を独立確認（全 PASS）"
---

## 対象範囲

2d 個の相異なる整数で Σt=0 の Σt² スペクトル（達成可能ノルム値の集合）の
最初の3値と witness。d=2..7 は枝刈り完全列挙（|t| ≤ ⌊√cap⌋ 全域・
健全な下限枝刈り）で機械確定。d=2..9 は正準先行者解析（V6a）で交叉。

## 結果

| d | 1番目 | 2番目 | 3番目 | 第3最小 witness |
|---|-------|-------|-------|----------------|
| 2 | 10 | 14 (2組) | 20 (1組) | C={±1,±3} |
| 3 | 28 | 34 (2組) | 40 (2組) | {−5,−1,0,1,2,3} と鏡像 |
| 4 | 60 | 68 (2組) | 72 (2組) | {−5,−4,−1,0,1,2,3,4} と鏡像 |
| 5 | 110 | 120 (2組) | 126 (2組) | {−6,−5,−3,−1,0,1,2,3,4,5} と鏡像 |
| 6 | 182 | 194 (2組) | 202 (2組) | {−7,−6,−4,−3,−1,0,…,6} と鏡像 |
| 7 | 280 | 294 (2組) | 304 (2組) | {−8,−7,−5,−4,−3,−1,0,…,7} と鏡像 |

- 第3最小の一般式（d=2..7 で機械確定）: **d=2: min+4d+2（witness C のみ）・
  d=3: min+4d・d≥4: min+4d−4**（いずれも witness は d≥3 で鏡像2組）。
  d≥4 の witness は A∖{−(d−1),−2}∪{−d,−1} とその鏡像 B∖{2,d−1}∪{1,d}。
- min+2d と第3最小の間に達成可能ノルムは存在しない（d=2..7 全走査）。
- **正準先行者解析（V6a・d=2..9）**: pred(minset) = {A,B,C}（K2245 と一致）・
  pred(A) = pred(B) は d≥4 でちょうど4ノルム {min+4d−4, min+4d, min+6d,
  min+6d+2}（d=3 は {min+4d, min+4d+... 40/46/50} の3組・d=2 は
  {min+4d+4? 26} の1組）で、第3最小 μ₃ = min(pred(A)∪pred(B)∪{C} の
  min+2d 超過ノルム) は表の値と全 d で一致。
- ゲームデータ整合: d=3 の G₃(0,40)（K2241・D∞=2）・d=4 の G₄(0,72)
  （K2243・D∞=2・禁止2組）の禁止集合が第3最小 witness と一致。

## 証明概略（一般 d・本項では主張しない）

第3最小ノルムの集合 T の正準交換は、それ未満の達成可能ノルムが
min と min+2d のみであることから {minset, A, B} に着地する。
よって T ∈ pred(minset) ∪ pred(A) ∪ pred(B) に帰着し、pred の完全列挙
（各 pred は対象集合の点対 (x,y) からの有限構成で列挙可能・V6a が
d=2..9 で実施）により μ₃ が決まる。一般 d の pred(A) の手列挙は
場合分け（d=2 は A の中間ブロックが空・d=3 は singleton・d≥4 は一般）を
要し、本項では機械確定 d=2..9 と概略の提示にとどめる。

## 限界

- d=2..7 の完全列挙と d=2..9 の pred 解析による機械確定。
  一般 d の定理は未主張（証明概略つき）。
- 第4最小以降（d=4: 76, 78, 80…・witness 数 2,1,...）は未解析。
  pred の多段化（pred²(A) など）で拡張可能な見込み。
- 11×11 空盤・標準盤には無関係。verdicts 不消費。
