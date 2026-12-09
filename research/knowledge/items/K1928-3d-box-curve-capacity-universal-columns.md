---
id: K1928
title: 3D箱の曲線q=4容量の2全称列 capacity(2,2,m)=12 ∀m≥8・capacity(2,3,m)=min(m+7,18) ∀m≥5（K_circ証人44件の曲線安全監査全通過・埋め込み単調性）+ census-free確定7箱 + 構成的bounds
kind: theorem
status: proved
topics: [curve-4, 3d-box, capacity, universal-column, kirc-equality, witness, embedding]
aliases: [curve capacity universal columns, capacity 2 2 m column, capacity 2 3 m column, kirc witness curve audit]
relations:
- type: depends_on
  target: K1744
  note: 定理Aの上界 K_circ(2,2,m)=12 ∀m≥8（全称証明・スライス上界+埋め込み）
- type: depends_on
  target: K1755
  note: 定理Bの上界 K_circ(2,3,m)=min(m+7,18) ∀m≥5 の第1証明（行対和予算定理）
- type: depends_on
  target: K1756
  note: 同上界の独立第2証明（スライス・ペアリング法）
- type: depends_on
  target: K1743
  note: (2,3,8)=15・(2,3,9)=16・(2,3,10)=17・(2,4,5)=14・(3,3,6)=16・(3,4,4)=15 のK_circ厳密値（完全B&B・ペアリング排除）
- type: depends_on
  target: K1922
  note: m=5,6のcensus容量12/13・容量一致15箱の出発点
- type: depends_on
  target: K1927
  note: census-free確定経路の確立・(2,2,10)/(2,3,7)/(3,3,5)の証人・同一TS検証スタック
evidence:
- path: research/experiments/k1928-kcirc-witness-curve-audit-20261209/README.md
  note: 実験キットの説明（定理・確定・bounds・監査・開示）
- path: research/experiments/k1928-kcirc-witness-curve-audit-20261209/kirc_witness_curve_audit.json
  note: 44証人の監査データ（元index配列・変換座標・役割・検査結果）
- path: research/experiments/k1928-kcirc-witness-curve-audit-20261209/verify_kirc_witness_curve.py
  note: Python整数厳密の独立検証器（bash障害中につき未実行・開示済み）
- path: research/log/2026-12-09-s11-lane-kcirc-witness-audit.md
  note: セッションログ
---

## 主張

1. **全称列定理A**: 曲線q=4ゲーム（4共円 or 4共線禁止）の3D箱容量
   **capacity(2,2,m) = 12 ∀m≥8**。
2. **全称列定理B**: **capacity(2,3,m) = min(m+7,18) ∀m≥5**。
3. **census-free確定（新規7箱）**: capacity(2,3,8)=15・(2,3,9)=16・(2,3,10)=17・
   (2,3,11)=18・(2,4,5)=14・(3,3,6)=16・(3,4,4)=15。
4. **構成的bounds**: capacity(3,3,7)≥18・(3,3,8)≥19・(2,4,m)≥m+10 (m=6..14)・
   (2,5,5)≥16・(2,5,6)≥18・(2,5,7)≥19・(2,5,8)≥20。
5. **監査**: dimensional-circle-kyouen-20261206 のK_circ証人44件はすべて
   curve-safe（collinear4=0・cocircular4=0）。

## 証明

**上界**: 曲線安全集合は4共円組も含まないため共円安全でもあり、禁族の包含
関係から capacity ≤ K_circ が常に成立。各箱のK_circは
- (2,2,m)=12 ∀m≥8 [K1744 全称証明]
- (2,3,m)=min(m+7,18) ∀m≥5 [K1755 第1証明 + K1756 独立第2証明]
- (2,3,8)=15・(2,3,9)=16・(2,3,10)=17 [K1743 完全B&B・ペアリング法の有限完全排除]
- (2,4,5)=14 [K1743 bb3 nodes 5,035,212]・(3,3,6)=16 [K1743 シード付き完全B&B]・
  (3,4,4)=15 [K1743・greedy 15点が最適]

**下界（埋め込み補題）**: S ⊆ (a,b,c) がcurve-safeなら、(a,b,c) を含む任意の
箱でもcurve-safe（禁止組は4点の幾何のみで決まる）。検証済みcurve-safe証人:
- 定理A: cap_2_2_8 の12点が全m≥8に埋め込み。
- 定理B: m=5,6 はcensus容量 12/13 [K1922]。m=7 は K1927証人 + cap_2_3_7（14点）。
  m=8,9,10 は seed_2_3_8（15）・greedy_2_3_9（16）・greedy_2_3_10（17）。
  m≥11 は greedy_2_3_11 の18点が全m≥11に埋め込み（pairwitness_2_3_11・
  greedy_2_3_12 でもm=11,12を直接確認）。
- 確定7箱: cap_2_4_5（14）・seed_3_3_6（16）・seed_3_4_4_g15（15）ほか
  (2,3,8..11)は上記のとおり。

**証人検証**: 44件すべて本レーンのTS整数厳密述語（boxlib.js移植・公表quads数
15箱と較正一致・K1927キットと同一スタック）で collinear4=0・cocircular4=0 を
確認。多くの証人はrepo側 witness_check.py（Fraction厳密・共線も禁止扱い・
負の対照で7点直線をreject）で round4/5 にsafe確認済みであり、二重に独立確認。
座標・index規約（index = x + a·y + a·b·z）は kirc_witness_curve_audit.json。

## 系

- 容量=K_circ一致は2全称列+census-free 7箱に拡張（K1922の15箱→無限族）。
  共線禁止の追加は監査対象の全箱・全列で容量を下げない。反例はいまだ不在。
- **(2,2,m) 曲線容量列は完全確定**: m=2..7 = 5,6,8,9,10,11（census）・
  m≥8 = 12（全称）。
- **(2,3,m) 曲線容量列は完全確定**: m=3,4 = 8,10（census）・
  m≥5 = min(m+7,18)（全称）。
- K1743の実験資産（cap/seed/greedy証人）は曲線ゲームの容量確定にそのまま
  使えることが確定した（census不要）。

## エピステミック状態

- 定理A・Bは全称証明（引用上界はいずれも証明済み定理・下界は有限個の機械
  検証済み証人+埋め込み補題。m=5,6の下界のみcensus由来）。
- census-free確定7箱の上界はK1743の有限完全列挙（B&B）。
- boundsは構成的（上界との一致は未証明）。
- check.py/build.py未実行（repo checkoutなし）。パソコン到達不可
  （scheduled task実行）。bash DB障害（2026-12-09T05:03Z〜）のためNode/Python
  は未実行（全計算はrun_typescriptサンドボックスのTS実装）。
  verify_kirc_witness_curve.py は同梱したが未実行（開示済み）。
- 11×11標準盤・19 rootsは全時点UNKNOWN・本結果はverdictを消費しない。
- K1928はAGENTS.md慣例の仮番号。
