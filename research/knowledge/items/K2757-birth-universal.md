---
id: K2757
title: "命題 k_birth = K_hi の生側全称化と出生パリティ則 [PROVED]: (1) **STEP-GAP 恒等式** [PROVED・初等] — T_lo(j,k) − T_hi(j,k−1) = C − B′ − A′（C = 4sin((j+2)a+π/4)cos(j(u+a)/2+u/4)sin(x)・B′ = 4cos((j+2)(u+a)/2+π/4)sin((j+2)ε/2)sin((j+1/2)u)・A′ = 2sin(π/4−u−a)sin(ε)・u = π/(4k−3)・a = π/(4k−8)・ε = a−u・x = u/4−jε/2。積和差公式のみの厳密分解）。(2) **STEP-GAP 領域不等式** [PROVED・全称] — k ≥ 4j+5, (j,k) ≠ (0,5) で T_lo(j,k) > T_hi(j,k−1)。因子の有理評価（s₁ ≥ √2/2・c₁ ≥ cos(π/12)・sin x ≥ x(1−x²/6)・c₂ ≤ √2/2・sin y ≤ y）で (★) β(4k−10j−8)/2 > 5(j+2)(j+1/2)π/(4k−3)+5 に帰着（β = cos(π/12)(1−(π/68)²/6) ≥ 1157504401/1199040192）。(★) は k で単調増（LHS↑ RHS↓）で境界 k=4j+5 が最悪、margin(j) = β(3j+6)−5(j+2)(j+1/2)π/(16j+17)−5 は j で厳密増（margin′ ≥ 3β−5(22/7)(53/578) ≈ 1.455 > 0・(16j²+34j+26.5)/(16j+17)² は j 減少で max 53/578 at j=0）⟹ 2点チェック (0,6),(1,9) の BigInt 厳密検証のみで全域成立。(3) **PRE-BIRTH** [PROVED・全称 j ≥ 1] — T_hi(j,4j+4) ≥ (√2/2)(1+w−w²/2−w³/6)+2sin(5π/16)sin(π/28) ≥ 1.03116 > 1（w = π/(8j+6) ≤ π/14・位相単調性 (j+2)w/2 減少/jw/2 増加）⟹ K_hi(j) ≥ 4j+5。(4) **BIRTH-UNIV** [PROVED・全称] — T_lo(j,K_hi(j)) > 1。j=0 は直接認証（T_lo(0,5) = cos(9π/68)+2sin(25π/68)sin(π/34) ≥ 1.07923 > 1・有理 Maclaurin 下界）・j ≥ 1 は PRE-BIRTH × STEP-GAP（at k=K_hi ≥ 4j+5）× K_hi 最小性（T_hi(K_hi−1) ≥ 1）。出生は常に HOLE-EMPTY 型。系: **K_lo′(j) ≥ K_hi(j) [PROVED]**（K2756 gap ∈ {0,1} の下側が昇格）。(5) **BIRTH-MEMBER パリティ則** [PROVED・全称] — k = K_hi で HOLE-EMPTY の下: K_hi 奇数 ⟹ 中心整数 r = (K_hi−1)/2（rw = π/4 ちょうど・妥当域内・除外 r ≠ k−j−2 は k = 2j+3 < 2j+5 で不成立）が常にメンバー ⟹ **k_birth(j) = K_hi(j) 無条件**。K_hi 偶数 ⟹ 全整数で |rw−π/4| ≥ w/2（r = k/2 は妥当・k 偶 ≥ 2j+6）⟹ **k_birth = K_hi ⟺ T_hi(j,K_hi) < cos(w/2)**（同値・両方向）。カバー条件の全称成立は非主張（1−T_hi ~ O(1/k) vs 1−cos(w/2) ~ π²/8k² の frac near-miss で破れうる）。(6) **COMPUTED** — birthscan j ≤ 10⁶: T_lo(K_hi) ≤ 1 違反 0（min margin 5.2e-8 at j=998824）・偶数 K_hi カバー違反 0/500000（min margin 7.96e-13 at j=973784・float horizon k ~ 2.4e7）。census 再現 61/61（K2756 mode 3 B 列と一致・奇数 30 無条件 + 偶数 31 cover 成立）。"
kind: proposition
status: proved
aliases:
- birth-univ
- step-gap
- birth-parity
topics:
- famladder
- conditional-forms
- cond-migration
relations:
- type: extends
  target: K2756
  note: 次課題2「k_birth = K_hi の生側の全称化」をクローズ。BIRTH の生側 COMPUTED→PROVED 昇格・パリティ則で census 60/60 を構造説明（奇数無条件 + 偶数 cover）。K_lo′ ≥ K_hi も昇格
- type: related
  target: K2754
  note: T-GAP（T_lo > T_hi 全称）は STEP-GAP の隣接命題（同一 (j,k) vs 段差 (k,k−1)）。STEP-GAP 恒等式が出生証明には本質（T-GAP 下界 O(1/k²) は不足）
- type: related
  target: K2755
  note: 生涯窓 [K_hi, k_death] の小 k 端の型が HOLE-EMPTY と確定し出生帯の条件付き = W_hi ∩ 妥当域が全称で保証された
- type: related
  target: K2753
  note: PHASE-EXACT の2閾値余弦不等式から WINDOW-HOLE・STEP-GAP への実数解析系譜
- type: depends_on
  target: K2701
  note: 形式宇宙と命名規約（F_j = {+g_{2r}+f_{2k−4−2j}}・ep− 窓と box の定義）
artifacts:
- path: research/experiments/birth-univ-0210z-20261221/README.md
  role: writeup
  note: BIRTH-UNIV・パリティ則の結果概要とエピステミック状態
- path: research/experiments/birth-univ-0210z-20261221/PROOF.md
  role: proof
  note: §1 恒等式・§2 因子評価・§3 単調性還元・§4 PRE-BIRTH・§5 BIRTH-UNIV・§6 パリティ則・§7 エピステミック状態・§8 次課題
- path: research/experiments/birth-univ-0210z-20261221/birth.js
  role: verification-script
  note: mode 0: census再現 / 1: 恒等式grid / 2: 領域float / 3: 有理チェーンBigInt / 4: PRE-BIRTH / 5: birthscan j≤10⁶ / 6: j=0直接認証 / 7: 決定性2回byte一致
- path: research/experiments/birth-univ-0210z-20261221/outputs/birth-results.txt
  role: verification-output
  note: 最終実行の出力（決定的・md5 f65504fa126fd0255e05905b73b89e78・61/61 census・cover 違反 0/500000 を含む）
---

## 概要

K2756 次課題2「k_birth = K_hi の生側の全称化」を完全解決した。
出生の生側 T_lo(j,K_hi) > 1 が全称で PROVED となり、さらに出生メンバーの
存在条件が **偶奇パリティ則** に分解された: K_hi が奇数なら中心整数が
常にメンバーで k_birth = K_hi は無条件に全称成立。偶数なら
T_hi(K_hi) < cos(w/2) と同値。K2756 の census 60/60 はこの則の
「奇数 30 無条件 + 偶数 31 cover 成立」として説明される。

## 証明の骨格

1. **STEP-GAP 恒等式**（PROOF.md §1）: T_lo(j,k) − T_hi(j,k−1) を
   積和差公式で C − B′ − A′ に厳密分解。出生証明に必要なのはこの
   「段差比較」（k と k−1 の T_lo vs T_hi）であり、K2754 T-GAP
   （同一 k で T_lo > T_hi・差 O(1/k²)）の下界では強さが足りなかった。
   段差は O(1/k) で、STEP-GAP が本質的な改良。
2. **有理チェーン**（§2-3）: k ≥ 4j+5 で C > B′+A′ を有理定数のみで
   証明。単調性評価（k 単調・j 単調・margin′ ≥ 1.455 > 0）により
   全域が 2 点 (0,6),(1,9) の BigInt 厳密チェックに帰着。
   (0,5) のみ恒等式の評価チェーンから外れるため直接認証。
3. **PRE-BIRTH**（§4）: T_hi(j,4j+4) ≥ 1.03116 > 1（有理下界）で
   K_hi ≥ 4j+5 を確保し、STEP-GAP の適用域を保証。
4. **BIRTH-UNIV**（§5）: T_lo(K_hi) > T_hi(K_hi−1) ≥ 1。
5. **パリティ則**（§6）: W_hi の中心が鏡映中心 (k−1)/2 であることが鍵。
   奇数 k では中心が整数で rw = π/4 ちょうど。偶数 k では全整数が
   中心から ≥ w/2 離れ、cover 条件 T_hi < cos(w/2) と同値になる。

## エピステミック状態

- STEP-GAP 恒等式・領域不等式・PRE-BIRTH・BIRTH-UNIV・パリティ則: PROVED
  （手証明 + BigInt 厳密検証）。
- 偶数 cover の全称性: 非主張。COMPUTED j ≤ 10⁶ 違反 0
  （偶数 500000 件・min margin 7.96e-13・float horizon k ~ 2.4e7）。
- K_lo′ ≥ K_hi: PROVED（系）。gap 上側 (≤ 1) は K2756 から COMPUTED のまま。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。Lean 形式化未実施。

## 次課題

1. 偶数 K_hi のカバー条件の全称決定（frac((K_hi−1)/2) の数論。
   期待違反率 ~0.025/j・j ≤ 10⁶ で 0 違反）。
2. カバー不成立時の k_birth 決定（k = K_hi+1 での HOLE-EMPTY 性 =
   K_lo′ = K_hi+1 の判定と W_hi(K_hi+1) の整数包含の組合せ）。
3. K2756 CROSSING-REDUCTION 残ギャップ (a) window-cover（c_max 側）への
   同手法の適用（端点 argmax で cos(3w/2)/cos(w) 条件になる）。
