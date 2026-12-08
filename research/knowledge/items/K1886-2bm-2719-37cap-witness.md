---
id: K1886
title: K_circ(2,7,19) ≥ 37（37点 witness・三重検査 PASS）とセル狭窄 {37,38} — cap 38 [K1755 min(m+3b−2,6b)]・T=38 SA 15M 6 run 全陰性（best=1..3・ヒューリスティック）・既知 36点 witness 2本と新 37点 witness は B(2,7,19) で極大（addable=0・k=1 完全検査）・派生: (2,19,7) = K_circ(2,7,19) ≥ 37 [K1858 反射対称]・(2,8,19)/(2,9,19)/(2,10,19) ≥ 37 [K1857 cross-b 埋め込み・catalog-free 検査 safe]
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, witness, b7-row, simulated-annealing, maximality, transpose-symmetry, cross-b-embedding]
aliases: [2719 37cap witness, b7 row m19 cell, 37-point safe set]
relations:
- type: depends_on
  target: K1755
  note: 上界 K_circ(2,b,m) ≤ min(m+3b−2, 6b)。(2,7,19) では cap = min(38, 42) = 38
- type: depends_on
  target: K1876
  note: (2,7,17) = 36 の 36点 witness 2本（s121212/s31337）。本項目の addable scan はこれらの B(2,7,19) 埋め込みでも極大であることを示した
- type: related
  target: K1858
  note: 反射 τ(x,y,z) = (x,z,y) による transpose 対称 K_circ(2,b,m) = K_circ(2,m,b)。37点 witness の transpose で (2,19,7) ≥ 37
- type: related
  target: K1857
  note: cross-b 埋め込み単調性。(2,8,19)/(2,9,19)/(2,10,19) ≥ 37
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_19_37cap_s12345.json
  role: data
  note: 37点 witness（box [2,7,19]・seed 12345・cold start・iter 99,140・anneal_2bm_any2.js）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2719_37.json
  role: verifier
  note: 三重検査 PASS（catalog-free Fraction 66,045 quads 0 違反・catalog 交差 contained=0・構造 row_sizes 3×9+2×5 = プロファイル (9,5,0,0)・Sum2 32 distinct・max 35 ≤ 2m−3 = 35）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_19_7_37_transposed.json
  role: data
  note: transpose witness（(2,19,7) ≥ 37・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_19_37_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,8,19) ≥ 37）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_9_19_37_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,9,19) ≥ 37）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_10_19_37_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,10,19) ≥ 37）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2719_family.json
  role: verifier
  note: family 4 witness の catalog-free 検査（各 66,045 quads・0 違反・safe）
- path: research/log/2026-12-08-dimcirc-round33b-2719-37cap-witness.md
  role: log
  note: 発見経緯（addable scan 陰性 → SA 5秒で発見・T=38 15M 陰性・env reset インシデントと復旧の記録）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における b=7 列の
  未着手セル m=19 の下界確定。b=7 列は m=15..17 が予算等号
  （34/35/36・K1871/K1876）・m=9..14 が deficit 帯・m=18 が
  {36,37}（SA laneEC 並走所有）だったが、m=19 は本項目が初の
  個別結果。37点 witness と cap 38 [K1755] により セルは
  {37,38} に狭窄。witness と上界の整合は厳密（三重検査）。
  T=38 の SA 陰性は ヒューリスティックな K=37 傍証（非証明）。
  11×11 空盤・19 roots には影響しない。
---

## 結果

**K_circ(2,7,19) ≥ 37**。よって cap 38 [K1755: min(m+3b−2, 6b) =
min(38, 42)] と合わせて **K_circ(2,7,19) ∈ {37, 38}**。

### Witness

- 37点集合（B(2,7,19)・point id 列は artifact JSON 参照）・
  anneal_2bm_any2.js（published 必要条件パターン生成 SA）・
  cold start・seed 12345・iter 99,140 で発見（wall 約 5 秒）。
- **三重検査 PASS（wcheck_2719_37.json）**:
  1. catalog-free Fraction 検査: C(37,4) = 66,045 組全列挙・
     0 違反（共線 rank ≤ 1 / 共面共円 3×3 minor 全消滅の
     厳密有理数判定・witness_check.py 系統の独立実装）。
  2. catalog 交差: cat_2_7_19.json（266点・316,278 quads・
     再生成で出版済みカタログ数と一致）で contained = 0。
  3. 構造: 行サイズ 3×9 + 2×5（プロファイル (n3,n2,n1,n0) =
     (9,5,0,0)・14 行全部使用）・Sum2 32 個全部 distinct・
     max 35 ≤ 2m−3 = 35・Sum2 予算 0 ≤ 2k+1 = 23
     （k = 37−7−19 = 11）。

### 極大性 (addable scan・k=1 完全検査)

B(2,7,19) 内で以下の 3 witness すべてが極大（addable = 0）:

1. K1876 の 36点 witness s121212（B(2,7,17) 由来・id 保存埋め込み）
2. K1876 の 36点 witness s31337（同上）
3. 本項目の 37点 witness s12345

帰結: 38点集合はこれら既知 witness の 1点拡張では得られない
（addable = 0 は真の極大性を意味する: x 単独で衝突する quad が
あれば x を含む拡張はすべて不可）。

### T=38 SA 陰性（ヒューリスティック・非証明）

anneal_2bm_any2.js による T=38 探索 6 run・計 15M iteration・
すべて不発（best = 残存違反 quad 数）:

| seed | iters | best |
|------|-------|------|
| 12345 | 1M | 3 |
| 777 | 2M | 2 |
| 31337 | 2M | 1 |
| 121212 | 2M | 3 |
| 31337 | 4M | 2 |
| 424242 | 4M | 2 |

T=38 の必要条件プロファイルは行対和の counting から
(11,2,1,0) 型（35 pair-sum が [1,35] を完全被覆）か
(10,4,0,0) 型（34 pair-sum + 1 空き）に限られ、構造が
T=37 (9,5,0,0) よりさらにタイト。best=1 まで到達しているが
未発見。K_circ(2,7,19) = 37 予想の傍証（(2,7,16)/(2,8,12) の
「2M 不発 → 4M 発見」教訓があるため断定しない）。

### 派生結果（すべて catalog-free 検査 safe・66,045 quads 0 違反）

- **(2,19,7) ≥ 37**: 反射 τ(x,y,z) = (x,z,y)（K1858・
  K_circ(2,b,m) = K_circ(2,m,b)）による transpose witness。
  実際は等号で (2,19,7) = K_circ(2,7,19) ∈ {37,38}。
- **(2,8,19) ≥ 37** [K1857 cross-b 埋め込み]: セルは
  {37..41}（cap = min(19+22, 48) = 41）に狭窄。
- **(2,9,19) ≥ 37**: セルは {37..44}（cap = min(44, 54) = 44）。
- **(2,10,19) ≥ 37**: セルは {37..47}（cap = min(47, 60) = 47）。

## エピステミック状態

- 下界 37 は witness + 三重検査で厳密。上界 38 は K1755 で厳密。
  セル {37,38} は確定事実。
- T=38 SA 陰性はヒューリスティック（非存在証明ではない）。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
- b=7 列の現況: m=7 = 23・m=9 = 27・m=10 {28,29}・m=11..13
  {cap−1, cap}（SA 陰性）・m=14 {32,33}・m=15..17 予算等号
  34/35/36・m=18 {36,37}・**m=19 {37,38}（本項目）**。
