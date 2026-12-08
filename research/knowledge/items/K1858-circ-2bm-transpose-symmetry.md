---
id: K1858
title: 3D 箱の転置対称性 K_circ(2,b,m) = K_circ(2,m,b)（鏡映 τ(x,y,z)=(x,z,y)）とその即時帰結 K_circ(2,8,5)=21・K_circ(2,8,6)=23・K_circ(2,9,7)=27 の決定・K_circ(2,8,7)=K_circ(2,7,8)・K_circ(2,9,8)=K_circ(2,8,9) の同一視・K_circ(2,12,8) ≥ 32（τ 像）
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, symmetry, transpose, column-exact, witness, cross-column-identification]
aliases: [transpose symmetry 2bm, b m swap lemma, K circ 2 b m equals K circ 2 m b]
relations:
- type: depends_on
  target: K1757
  note: K_circ(2,5,8)=21（予算タイプ完全決定法・T=21 で 176解・上界は予算定理 21）が転置で K_circ(2,8,5)=21 を即座に与える
- type: depends_on
  target: K1786
  note: K_circ(2,6,8)=23 decide が転置で K_circ(2,8,6)=23 を与える
- type: depends_on
  target: K1852
  note: K_circ(2,7,9)=27 の証明が転置で K_circ(2,9,7)=27 を与える
- type: related
  target: K1787
  note: K_circ(2,7,8) ∈ {24,25,26}（T26_278 decide 進行中）は転置で K_circ(2,8,7) と同一セル。decide 完走時に両セル同時決定
- type: related
  target: K1857
  note: 同セッション (round25) の b=8 列初期化。K_circ(2,8,9) ∈ {27..31} と r26 の K_circ(2,9,8) ∈ {25..31} は同一セルで、転置 witness により r26 側の下界が 25 → 27 に更新される
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/scripts/transpose_2bm.js
  role: code
  note: 鏡映 τ を witness JSON に適用して B(2,m,b) 側の witness を生成するツール（id 変換つき・出力は witness_check.py で独立検証）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_5_21_transposed.json
  role: data
  note: (2,5,8)=21 witness [K1757] の τ 像（B(2,8,5)・21点・catalog-free 5,985 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_8_6_23_transposed.json
  role: data
  note: (2,6,8)=23 witness [K1786] の τ 像（B(2,8,6)・23点・8,855 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_9_7_27_transposed.json
  role: data
  note: (2,7,9)=27 witness-01 [K1852] の τ 像（B(2,9,7)・27点・17,550 組 0 違反）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_9_8_27_transposed.json
  role: data
  note: (2,8,9) 埋め込み 27点 witness の τ 像（B(2,9,8)・27点・17,550 組 0 違反・r26 セルの下界 25 → 27)
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_12_8_32_transposed.json
  role: data
  note: (2,8,12) ≥ 32 SA 発見 witness #1 [K1857] の τ 像（B(2,12,8)・32点・35,960 組 0 違反）→ K_circ(2,12,8) ≥ 32
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_12_8_32b_transposed.json
  role: data
  note: (2,8,12) ≥ 32 SA 発見 witness #2 [K1857] の τ 像（B(2,12,8)・32点・35,960 組 0 違反・#1 と独立な点集合）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_transpose_b8.json
  role: verifier
  note: τ 像 witness 6 件（21/23/27/27/32/32 点）の catalog-free Fraction 検査統合記録（全 safe・0 違反）
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) = {0,1}×[0,b)×[0,m) の容量について、
  鏡映 τ(x,y,z) = (x,z,y)（平面 y=z に関する反射・R³ の等長変換）が
  B(2,b,m) を B(2,m,b) の上に全単射で写し、共線性・共円性（したがって
  禁止 quad と safe 性）を保存することから
  **K_circ(2,b,m) = K_circ(2,m,b)** が成り立つことの証明と、既刊の
  列決定 (2,5,8)=21 [K1757]・(2,6,8)=23 [K1786]・(2,7,9)=27 [K1852]
  の転置による新セル決定 (2,8,5)=21・(2,8,6)=23・(2,9,7)=27、
  および未決セルの同一視 (2,8,7)=(2,7,8)・(2,9,8)=(2,8,9)・新下界 K_circ(2,12,8) ≥ 32。
---

## 命題

1. **転置対称性（proved）**。τ(x,y,z) = (x,z,y) は平面 y=z に
   関する反射で R³ の等長変換である。等長変換は共線性と共円性を
   保存する（4 点が共線 ⟺ 像が共線・4 点が共円 ⟺ 像が共円）。
   τ は B(2,b,m) = {0,1}×[0,b)×[0,m) を
   B(2,m,b) = {0,1}×[0,m)×[0,b) の上に全単射で写す。
   よって safe 集合は τ で一対一に対応し、
   **K_circ(2,b,m) = K_circ(2,m,b)**。
   既刊の対称性枠組み (symmetry_orbits.js: x 反転・y 反射) は
   単一箱内の等長変換のみを扱っており、異なる箱の間を結ぶこの
   対称性は本 item で初めて明示化・適用された（repo 検索で
   "B(2,m,b)"・b↔m 置換の言及なし・2026-12-08 時点）。
2. **即時決定セル（proved・既刊 decide の像）**。
   - **K_circ(2,8,5) = 21**（K_circ(2,5,8)=21 [K1757] による。
     τ 像 witness 21 点を catalog-free 検査 5,985 組 0 違反で確認）
   - **K_circ(2,8,6) = 23**（K_circ(2,6,8)=23 [K1786] による。
     τ 像 23 点・8,855 組 0 違反）
   - **K_circ(2,9,7) = 27**（K_circ(2,7,9)=27 [K1852] による。
     τ 像 27 点・17,550 組 0 違反）
   上界は転置で移り、下界 witness は τ 像で機械検証済み。
   特筆: (2,8,5) の行ベース cap（K1755 全分支公式）は 23 だが
   真値は 21。転置先 B(2,5,8) の行条件（= 元の箱の列条件）が
   より強く束縛するためで、**行ベース予算定理は m < b のセルで
   最適でない**ことを示す具体例。
3. **未決セルの同一視**。
   - K_circ(2,8,7) = K_circ(2,7,8) ∈ {24,25,26}
     （T26_278 decide の完走で両セルが同時に決定）
   - K_circ(2,9,8) = K_circ(2,8,9) ∈ {27,31}
     （r26 の b=9 m=8 セルと r25 の b=8 m=9 セルは同一問題。
     r26 の下界 25 [round22b 25点埋め込み] は転置 witness により
     **27 に更新**される。両レーンの探索努力は共有可能）
   - **K_circ(2,12,8) ≥ 32**（round25 の (2,8,12) ≥ 32 SA 発見
     witness [K1857] の τ 像・catalog-free 35,960 組 0 違反。
     b=12 列の新セル）

## 手法

- transpose_2bm.js: witness JSON の id 列（id = x + 2(y + b·z)）を
  (x,y,z) に復号し、τ を適用、B(2,m,b) の id に再符号化。
- 全 τ 像は witness_check.py（catalog-free・Fraction・箱非依存の
  幾何）で全 4-subset 検査し 0 違反を確認（wcheck_transpose_b8.json）。
- 上界の移動は補題の証明による（計算不要）。

## エピステミック状態

- 命題1 は等長変換の性質による証明付き補題（機械検証は下界側のみ
  対象・上界は証明で移動）。
- 命題2 の 3 セルは既刊の証明済み値の像であり、それぞれの元セルの
  decide 証明（予算タイプ完全決定法・T 完走）に依存する厳密な値。
- 命題3 はセルの同一視（両側の未決定状態を明示）。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（repo checkout なし・SCHEMA.md と既刊
  K-item 型に手動準拠・慣例開示）。パソコン到達不可
  （scheduled task 実行）。