---
id: K1894
title: K_circ(2,7,22) ≥ 40（40点 witness・三重検査 PASS）とセル狭窄 {40,41} — cap 41 [K1755 min(m+3b−2,6b)]・T=41 SA 8M iteration 4 run 全陰性（ヒューリスティック）・40点 witness は B(2,7,22) で極大（addable=0・k=1 完全検査）・T=41 の必要条件プロファイルは (13,1,0) の 1 つのみ（Sum2 40/41・14 行中 13 行 3 点詰め・b=7 列で最もタイトな k=0 セル）・派生: (2,22,7) ≥ 40 [K1858 反射対称]・(2,8,22)/(2,9,22)/(2,10,22) ≥ 40 [K1857 cross-b 埋め込み・catalog-free 検査 safe]
kind: result
status: proved
topics: [circle-4, 3d-box, capacity, witness, b7-row, simulated-annealing, maximality, transpose-symmetry, cross-b-embedding]
aliases: [2722 40cap witness, b7 row m22 cell, 40-point safe set]
relations:
- type: depends_on
  target: K1755
  note: 上界 K_circ(2,b,m) ≤ min(m+3b−2, 6b)。(2,7,22) では cap = min(22+19, 42) = 41
- type: related
  target: K1893
  note: b=7 列の前セル (2,7,21) ∈ {39,40}。本項目はその m+1 セル。m=21 の 39点 witness の id 保存埋め込みで ≥ 39 だったところを 40点 witness で更新
- type: related
  target: K1892
  note: b=7 列 (2,7,20) ∈ {38,39}。b=7 列の m=20..22 は本レーンで連続確定
- type: related
  target: K1858
  note: 反射 τ(x,y,z) = (x,z,y) による transpose 対称 K_circ(2,b,m) = K_circ(2,m,b)。40点 witness の transpose で (2,22,7) ≥ 40（実際は等号）
- type: related
  target: K1857
  note: cross-b 埋め込み単調性。(2,8,22)/(2,9,22)/(2,10,22) ≥ 40
- type: related
  target: K1877
  note: T=41 (= 3b+m−2, k=0) の feasible プロファイルは (13,1,0) の 1 つのみ（本項目の独立導出）
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_22_40cap_s777.json
  role: data
  note: 40点 witness（box [2,7,22]・seed 777・cold start・iter 512,974・anneal_2bm_any2.js・サンドボックスリセット後に stdout の id 列から再構成し全検査やり直しで同一結果）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_2722_40.json
  role: verifier
  note: 三重検査 PASS（catalog-free Fraction C(40,4)=91,390 組 0 違反・catalog 交差 contained=0〔478,263 quads〕・構造 プロファイル (12,2,0,0)・Sum2 38 distinct・max 41 = 2m−3）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_22_7_40_transposed.json
  role: data
  note: transpose witness（(2,22,7) ≥ 40・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_22_40_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,8,22) ≥ 40・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_9_22_40_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,9,22) ≥ 40・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_10_22_40_embed.json
  role: data
  note: cross-b 埋め込み witness（(2,10,22) ≥ 40・catalog-free 検査 safe）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/scan_addable_2722_40cap.json
  role: verifier
  note: 40点 witness の k=1 addable scan（pool=1 maximal=1・addable=0 = 41点はこの witness の 1点拡張では不可）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/sa_negative_2722.json
  role: data
  note: T=41 SA 陰性サマリ（4 run 8M iteration・ヒューリスティック・非証明）+ T=41/T=40 必要条件プロファイルの独立導出 + 再構成の provenance note
- path: research/log/2026-12-08-dimcirc-round34c-2722-40cap-witness.md
  role: log
  note: 発見経緯（カタログ生成・T=41 4 run 陰性→T=40 発見→サンドボックスリセット→再構成と全検査やり直し→派生・出版手順）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量研究における b=7 列の未着手セル
  m=22 の下界確定。b=7 列は m=15..17 が予算等号（34/35/36）・m=18
  {36,37}（並走 SA lane 所有）・m=19 {37,38}・m=20 {38,39}（K1892）・
  m=21 {39,40}（K1893）に続き、m=22 は本項目が初の個別結果。40点
  witness と cap 41 [K1755] によりセルは {40,41} に狭窄。特筆すべきは
  T=41 の必要条件プロファイルが (13,1,0) の 1 つのみ（Sum2 40/41・14 行中
  13 行が 3 点詰め）という b=7 列で最もタイトな構造で、SA 8M iteration
  では未発見（m=18..21 と同じ cap−1 予想の傍証・ヒューリスティック）。
  witness・上界・極大性の整合は厳密（三重検査 + k=1 完全 addable scan）。
  11×11 空盤・19 roots には影響しない。
---

## 結果

**K_circ(2,7,22) ≥ 40**。よって cap 41 [K1755: min(m+3b−2, 6b) =
min(22+19, 42) = 41] と合わせて **K_circ(2,7,22) ∈ {40, 41}**。

### Witness

- 40点集合 1本（B(2,7,22)・point id 列は artifact JSON 参照）・
  anneal_2bm_any2.js（published 必要条件パターン生成 SA・git blob sha1
  42fb1073 で main と byte-exact）・cold start・seed 777 で iter
  512,974（wall 約 34 秒）で発見。
- **provenance**: 発見直後にサンドボックスがリセットされたため、
  witness は SA stdout の id 列から再構成し、カタログ再生成を含む
  全検査（catalog-free・catalog 交差・構造・極大性）をやり直して
  同一結果を確認した（sa_negative_2722.json の provenance_note）。
- **三重検査 PASS (wcheck_2722_40.json)**:
  1. catalog-free Fraction 検査: C(40,4) = 91,390 組全列挙・0 違反。
  2. catalog 交差: cat_2_7_22.json（308点・478,263 quads・ローカル生成。
     box_catalog.js は (2,7,10)=140/56,225・(2,7,19)=266/316,278 の
     既刊値で較正済み）で contained = 0。
  3. 構造: プロファイル (n3,n2,n1,n0) = (12,2,0,0)（14 行全部使用）・
     Sum2 38 個全部 distinct・max 41 = 2m−3（Sum2 予算は 41 中 38 使用）。

### 極大性 (addable scan・k=1 完全検査)

- **40点 witness は B(2,7,22) で極大**（addable = 0）。41点集合は
  この既知 witness の 1点拡張では得られない。

### T=41 SA 陰性（ヒューリスティック・非証明）

anneal_2bm_any2.js による T=41 探索 4 run・計 8M iteration
（12345 2M best=4・777 2M best=2・31337 2M best=5・121212 2M best=3）
すべて不発。T=41 の必要条件プロファイルは行対和の counting から
**(13,1,0) 型の 1 つのみ**（Sum2 40/41・14 行中 13 行が 3 点詰め・
残り 1 行に 2 点）。b=7 列の k=0 セルで初の単一プロファイル。
**K_circ(2,7,22) = 40 予想の傍証**（m=18..21 と同じ cap−1 パターン。
ただし (2,7,16)/(2,8,12) の「2M 不発 → 4M 発見」教訓により断定しない）。

### 派生結果（すべて catalog-free 検査 safe・91,390 quads 0 違反）

- **(2,22,7) ≥ 40**: 反射 τ(x,y,z) = (x,z,y)（K1858）による transpose
  witness。実際は等号で (2,22,7) = K_circ(2,7,22) ∈ {40,41}。
- **(2,8,22) ≥ 40** [K1857 cross-b 埋め込み]: セルは {40..44}
  （cap = min(22+3·8−2, 48) = min(44, 48) = 44）。
- **(2,9,22) ≥ 40**: セルは {40..47}（cap = min(22+3·9−2, 54) = min(47, 54) = 47）。
- **(2,10,22) ≥ 40**: セルは {40..50}（cap = min(22+3·10−2, 60) = min(50, 60) = 50）。

## エピステミック状態

- 下界 40 は witness + 三重検査で厳密。上界 41 は K1755 で厳密。
  セル {40,41} は確定事実。
- T=41 SA 陰性はヒューリスティック（非存在証明ではない）。
- 極大性主張は k=1 完全 scan による厳密な「この witness の 1点拡張
  不可」であり、41点不存在の主張ではない。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。
- b=7 列の現況: m=7 = 23・m=9 = 27・m=10 {28,29}・m=11..13
  {cap−1, cap}（SA 陰性）・m=14 {32,33}・m=15..17 予算等号 34/35/36・
  m=18 {36,37}・m=19 {37,38}・m=20 {38,39}・m=21 {39,40}・
  **m=22 {40,41}（本項目）**。
