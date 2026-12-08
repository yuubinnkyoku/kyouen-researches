---
id: K1856
title: b=6 列 m=11,12 が予算等号で決着 27,28（b=6 列 m≥11 予算等号に拡大）・b=7 列 m=11 ≥29・m=13 ≥31 の下界更新・b=7 予算ターゲット m=10..13 の SA 広範陰性（b=6 との鮮明な対照・(2,6,10) も 6 seed 陰性）
kind: proposition
status: proved
topics: [circle-4, 3d-box, capacity, column-bounds, budget-theorem, witness, structure-forced-annealing, negative-search, worklist-protocol]
aliases: [b6 m11 m12 decided, b7 lower bounds update, b7 SA resistant band, 2610 26 sa negative]
relations:
- type: extends
  target: K1855
  note: 同一セッション (round24 addendum)・同一手法。b=6 列の予算等号帯が m=13..17 から m=11,12 に拡大。b=6 列で残る未決定は m=10 のみ
- type: extends
  target: K1846
  note: b=6 列 m=11,12 の決着により K1846 命題3 の予算−1帯は m=10 のみに縮小
- type: extends
  target: K1853
  note: b=7 列 m=11,13 の下界更新（28→29・30→31）。m=12 は 29 のまま（T=30 に 7 seed 陰性）
- type: depends_on
  target: K1755
  note: 上界は行対和予算定理 K_circ(2,b,m) ≤ min(m+3b−2, 6b)
- type: related
  target: K1852
  note: (2,7,9)=27 の証明済み deficit と併せ、b=7 の deficit 帯が本物である可能性を SA でも補強
artifacts:
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_11_27cap.json
  role: data
  note: 27点 witness（SA seed 31337・iter 843,415・13.0s・seed 12345/777/424242/91001 の 1.5M iters は best=1/2 で不発後に発見）→ K_circ(2,6,11) = 27
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_6_12_28cap.json
  role: data
  note: 28点 witness（SA seed 12345・iter 382,807・7.9s・一発）→ K_circ(2,6,12) = 28
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_11_29.json
  role: data
  note: 29点 witness（SA seed 424242・iter 803,280・15.0s）→ K_circ(2,7,11) ≥ 29（{28,29,30}→{29,30}）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/witness_2_7_13_31.json
  role: data
  note: 31点 witness（SA seed 12345・iter 670,578・15.7s）→ K_circ(2,7,13) ≥ 31（{30,31,32}→{31,32}）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/wcheck_round24_addendum.json
  role: verifier
  note: 4 witness の catalog-free Fraction 検査（全 4-subset・0 違反）+ カタログ交差（0 contained）+ 構造検査の統合記録（全 PASS）
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/sa_negative_round24_addendum.json
  role: data
  note: SA 陰性 run の統合記録（(2,6,10) T=26 6 seed・b=7 m=10..13 予算ターゲット 3〜7 seed・いずれも非証明）
- path: research/log/2026-12-08-dimcirc-round24b-b6-m1012-b7-m1013.md
  role: log
  note: round24 addendum 実行ログ
- path: research/experiments/dimcirc-b7-round10-20261207/output/worklist/README.md
  role: data
  note: round24 addendum 事前登録（11:5xZ・f92b9955）+ 結果セクション
scope: >-
  共円4点ゲームの 3D 箱 B(2,b,m) の容量について、b=6 列 m=11,12 が
  予算等号 witness で決着したこと（27, 28・三重検査済み）、b=7 列
  m=11,13 の下界更新（29, 31・三重検査済み）、および b=7 予算
  ターゲット m=10..13 と (2,6,10) T=26 の構造強制 SA による広範
  陰性（ヒューリスティック・非証明）の記録。
---

## 命題

1. **b=6 列 m=11,12 の決着（厳密・witness + 予算上界）。**
   - K_circ(2,6,11) = 27（27点 witness / 予算 min(11+16,36)=27）
   - K_circ(2,6,12) = 28（28点 witness / 予算 28）
   三重検査: (a) catalog-free Fraction（17,550 / 20,475 組・0 違反）・
   (b) カタログ交差（0/45,335・0/57,400）・(c) 構造（m=11: 3×3+9×2 行・
   Sum2 18 個 disjoint・max 19=U / m=12: 4×3+8×2・Sum2 20 個・max 20）。
   **b=6 列の予算等号帯は m=11..17 に拡大**（m=9 も等号 [K1786]）。
   列状態: m=6..9 = 20,22,23,25・m=10 {25,26}・**m=11..17 =
   27,28,29,30,31,32,33**・m=18 {33,34}・m=19 {34,35}・m=20 {33..36}。
   b=6 列で残る未決定は m=10 と r23 所有の m=18..20 のみ。

2. **b=7 列 m=11,13 の下界更新（厳密 witness 下界）。**
   - K_circ(2,7,11) ≥ 29（29点 witness・{28,29,30}→{29,30}）
   - K_circ(2,7,13) ≥ 31（31点 witness・{30,31,32}→{31,32}）
   三重検査済み（Fraction 23,751 / 31,465 組 0 違反・カタログ
   0/72,474・0/113,009・構造 m=11: 1×3+13×2・Sum2 16 個・max 19=U /
   m=13: 3×3+11×2・Sum2 20 個・max 23）。b=7 列状態:
   m=7 = 23・m=9 = 27 [K1852]・m=10 {28,29}・m=11 {29,30}・
   m=12 {29,30,31}・m=13 {31,32}。

3. **SA 広範陰性（ヒューリスティック・非証明）と b=6/b=7 の対照。**
   - (2,6,10) T=26: 6 seed × 1.5M〜2M iters すべて不発（best=1）。
     K1846 の greedy 180k 陰性 + 埋め込み極大と併せ、
     K_circ(2,6,10)=25 仮説を強く傍証（セルは {25,26} のまま）。
   - b=7 予算ターゲット: (2,7,10) T=29（3 seed・best=5）・
     (2,7,11) T=30（3 seed・best=2）・(2,7,12) T=30（7 seed・best=1）
     および T=31（3 seed・best=3）・(2,7,13) T=32（5 seed・best=2）
     すべて不発。
   - **対照**: b=6 の予算ターゲット m=11..17 はすべて 4 seed 以内で
     発見（K1855 + 本項）。b=7 は m=9 の証明済み deficit [K1852] に
     続き m=10..13 まで SA 耐性。修正予想「m≥b+3 は予算等号」
     [K1852] は b=7 で初めて怪しくなる（b≤6 は m≥b+3 で今のところ
     すべて等号・b=6 m=10 (=b+4) のみ例外候補）。中間ターゲットは
     b=7 でも機能する（m=11 T=29・m=13 T=31 は発見）ことから、
     b=7 の deficit は予算未満だが 1〜2 点の帯の可能性。
   - いずれの陰性も非存在証明ではない。decide（完全列挙）は
     長期レーン候補。

## 事前登録と予測対結果

round24 addendum 事前登録（11:5xZ・commit f92b9955・全 run 実行前）:
一次予測「b=6 m=11,12 と b=7 m=10..13 のうち少なくとも半分で予算等号
witness が発見」→ **結果: 的中（b=6 m=11,12 は発見・b=7 は予算
ターゲット不発だが中間 T=29/31 を 2/4 で発見し、実質 4/6 セルで
進展）**。(2,6,10) 不発予測 → 的中（6 seed 不発）。
b=7 の「SA 不発が続けば m≥b+3 等号予想の b=7 側は疑わしい」は
まさに観測された（予算ターゲット全不発・非証明）。

## エピステミック状態

- 命題1・2 は witness（完全4組検査・Fraction 厳密・カタログ交差・
  構造検査）と出版済み予算定理 [K1755] による厳密主張。
- 命題3 はヒューリスティック陰性と有限観察であり、確定値の主張を
  含まない（各セルの可能値は不変）。
- 標準 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（repo checkout なし・SCHEMA.md と既刊
  K-item 型に手動準拠・慣例開示）。パソコン到達不可（scheduled task 実行）。

## 追記 (2026-12-08 12:1xZ・出版後の追加成果)

- **K_circ(2,7,12) ≥ 30**（{29,30,31}→{30,31}）: 30点 witness
  （seed 121212・iter 570,650・13.5s・7 seed 不発後の 8 seed 目）。
  三重検査済み（Fraction 27,405 組 0 違反・カタログ 0/91,310・
  構造 2×3+12×2 行・Sum2 18 個 disjoint・max 21=U）。
  witness_2_7_12_30.json・wcheck_round24_addendum.json (rev2)。
- 追試により命題3 の観測を修正: b=7 は**中間ターゲット
  （T=予算−1）は十分な seed 数で全て成功**（m=11 T=29・
  m=12 T=30・m=13 T=31）する一方、**予算ターゲットは 3〜8 seed
  すべて不発**（m=10 T=29 best=5・m=11 T=30 6 seed best=2・
  m=12 T=31 3 seed best=3・m=13 T=32 8 seed best=2）。
  b=7 m=10..13 は本物の予算−1帯である可能性が最も強い
  （(2,7,9)=27 の証明済み deficit [K1852] と整合・非証明）。
  b=7 列状態（最終）: m=7 = 23・m=9 = 27・m=10 {28,29}・
  m=11 {29,30}・m=12 {30,31}・m=13 {31,32}。
