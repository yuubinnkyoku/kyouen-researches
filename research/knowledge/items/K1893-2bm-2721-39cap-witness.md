---
id: K1893
title: K_circ(2,7,21) ≥ 39（39点 witness・三重検査 PASS）とセル狭窄 {39,40} — cap 40 [K1755 min(m+3b−2,6b)]・T=40 SA 12M iteration 6 run 全陰性（ヒューリスティック）・39点 witness は B(2,7,21) で極大（addable=0・k=1 完全検査）・T=40 の必要条件プロファイルは (13,0,1)（Sum2 39/39 飽和）と (12,2,0) の 2 つのみ [K1877 k=0 計数と一致]・派生: (2,21,7) ≥ 39 [K1858 反射対称]・(2,8,21)/(2,9,21)/(2,10,21) ≥ 39 [K1857 cross-b 埋め込み・catalog-free 検査 safe]
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, witness, b7-row, simulated-annealing, maximality, transpose-symmetry, cross-b-embedding]
aliases: [2721 39cap witness, b7 row m21 cell, 39-point safe set]
relations:
- type: depends_on
  target: K1755
  note: 上界 K_circ(2,b,m) ≤ min(m+3b−2, 6b)。(2,7,21) では cap = min(40, 42) = 40
- type: related
  target: K1892
  note: b=7 列の前セル (2,7,20) ∈ {38,39}。本項目はその m+1 セル。m=20 の 38点 witness の id 保存埋め込みで ≥ 38 だったところを 39点 witness で更新
- type: related
  target: K1858
  note: 反射 τ(x,y,z) = (x,z,y) による transpose 対称 K_circ(2,b,m) = K_circ(2,m,b)。39点 witness の transpose で (2,21,7) ≥ 39（実際は等号）
- type: related
  target: K1857
  note: cross-b 埋め込み単調性。(2,8,21)/(2,9,21)/(2,10,21) ≥ 39
- type: related
  target: K1877
  note: T=40 (= 3b+m−2, k=0) の feasible プロファイルは (13,0,1) と (12,2,0) の 2 つのみ（本項目の独立導出が K1877 の k=0 計数と一致）
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_21_39cap_s777.json
  role: data
  note: 39点 witness（box [2,7,21]・seed 777・cold start・iter 1,012,030・anneal_2bm_any2.js）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2721_39.json
  role: verifier
  note: 三重検査 PASS（catalog-free Fraction C(39,4)=82,251 組 0 違反・catalog 交差 contained=0〔418,813 quads〕・構造 プロファイル (11,3,0,0)・Sum2 36 distinct・max 39 = 2m−3）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_21_7_39_transposed.json
  role: data
  note: transpose witness（(2,21,7) ≥ 39・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_21_39_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,8,21) ≥ 39・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_9_21_39_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,9,21) ≥ 39・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_10_21_39_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,10,21) ≥ 39・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/scan_addable_2721_39cap.json
  role: verifier
  note: 39点 witness の k=1 addable scan（pool=1 maximal=1・addable=0 = 40点はこの witness の 1点拡張では不可）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/sa_negative_2721.json
  role: data
  note: T=40 SA 陰性サマリ（6 run 12M iteration・ヒューリスティック・非証明）+ T=40/T=39 必要条件プロファイルの独立導出
- path: research/log/2026-12-08-dimcirc-round34b-2721-39cap-witness.md
  role: log
  note: 発見経緯（カタログ生成・T=40 4 run 陰性→T=39 発見→三重検査→派生→T=40 追加 2 run 陰性・出版手順）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における b=7 列の未着手セル
  m=21 の下界確定。b=7 列は m=15..17 が予算等号（34/35/36・K1871/K1876）・
  m=18 {36,37}（並走 SA lane 所有）・m=19 {37,38}（K1886）・m=20 {38,39}
  （K1892）に続き、m=21 は本項目が初の個別結果。39点 witness と cap 40
  [K1755] によりセルは {39,40} に狭窄。T=40 は予算等号セル（3b+m−2・k=0）
  で、feasible プロファイルは (13,0,1)（Sum2 39/39 飽和・14 行中 13 行が
  3 点詰め）と (12,2,0) の 2 つのみという極端なタイトさが特徴。SA 12M
  iteration では未発見（m=18..20 と同じ cap−1 予想の傍証・ヒューリスティック）。
  witness・上界・極大性の整合は厳密（三重検査 + k=1 完全 addable scan）。
  11×11 空盤・19 roots には影響しない。
---

## 結果

**K_circ(2,7,21) ≥ 39**。よって cap 40 [K1755: min(m+3b−2, 6b) =
min(40, 42)] と合わせて **K_circ(2,7,21) ∈ {39, 40}**。

### Witness

- 39点集合 1本（B(2,7,21)・point id 列は artifact JSON 参照）・
  anneal_2bm_any2.js（published 必要条件パターン生成 SA・git blob sha1
  42fb1073 で main と byte-exact）・cold start・seed 777 で iter
  1,012,030（wall 約 60 秒）で発見。
- **三重検査 PASS (wcheck_2721_39.json)**:
  1. catalog-free Fraction 検査: C(39,4) = 82,251 組全列挙・0 違反。
  2. catalog 交差: cat_2_7_21.json（294点・418,813 quads・ローカル生成。
     box_catalog.js は (2,7,10)=140/56,225・(2,7,19)=266/316,278 の
     既刊値で較正済み）で contained = 0。
  3. 構造: プロファイル (n3,n2,n1,n0) = (11,3,0,0)（14 行全部使用）・
     Sum2 36 個全部 distinct・max 39 = 2m−3（Sum2 予算は 39 中 36 使用）。

### 極大性 (addable scan・k=1 完全検査)

- **39点 witness は B(2,7,21) で極大**（addable = 0）。40点集合は
  この既知 witness の 1点拡張では得られない。

### T=40 SA 陰性（ヒューリスティック・非証明）

anneal_2bm_any2.js による T=40 探索 6 run・計 12M iteration
（12345 2M best=3・777 2M best=5・31337 2M best=2・121212 2M best=5・
777 4M best=3・424242 2M best=4）すべて不発。T=40 の必要条件
プロファイルは行対和の counting から (13,0,1) 型（Sum2 39/39 飽和・
14 行中 13 行が 3 点詰め・残り 1 行に 1 点）と (12,2,0) 型（Sum2 38）
の 2 つのみ（K1877 の k=0 計数と一致）。**(13,0,1) は Sum2 予算の
完全飽和を要求し、b=7 列で最もタイトなプロファイル**。
**K_circ(2,7,21) = 39 予想の傍証**（m=18..20 と同じ cap−1 パターン。
ただし (2,7,16)/(2,8,12) の「2M 不発 → 4M 発見」教訓により断定しない）。

### 派生結果（すべて catalog-free 検査 safe・82,251 quads 0 違反）

- **(2,21,7) ≥ 39**: 反射 τ(x,y,z) = (x,z,y)（K1858）による transpose
  witness。実際は等号で (2,21,7) = K_circ(2,7,21) ∈ {39,40}。
- **(2,8,21) ≥ 39** [K1857 cross-b 埋め込み]: セルは {39..43}
  （cap = min(21+3·8−2, 48) = min(43, 48) = 43）。
- **(2,9,21) ≥ 39**: セルは {39..46}（cap = min(21+3·9−2, 54) = min(46, 54) = 46）。
- **(2,10,21) ≥ 39**: セルは {39..49}（cap = min(21+3·10−2, 60) = min(49, 60) = 49）。

## エピステミック状態

- 下界 39 は witness + 三重検査で厳密。上界 40 は K1755 で厳密。
  セル {39,40} は確定事実。
- T=40 SA 陰性はヒューリスティック（非存在証明ではない）。
- 極大性主張は k=1 完全 scan による厳密な「この witness の 1点拡張
  不可」であり、40点不存在の主張ではない。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
- b=7 列の現況: m=7 = 23・m=9 = 27・m=10 {28,29}・m=11..13
  {cap−1, cap}（SA 陰性）・m=14 {32,33}・m=15..17 予算等号 34/35/36・
  m=18 {36,37}・m=19 {37,38}・m=20 {38,39}・**m=21 {39,40}（本項目）**。
