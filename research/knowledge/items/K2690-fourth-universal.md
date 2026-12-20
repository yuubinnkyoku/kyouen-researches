---
id: K2690
title: "系 FOURTH-univ (q0 rank ≥ 5, 全偶数 s ≥ 8 両分岐) [PROVED]: I1-I4 の手証明化により K2688 の s ∈ [8,30] 制限を除去。I1: Y−F4 = 2M·sin(φ−e)·P(φ) (正因子積、機械不要)、I2: Y−minV = 2M[sin(3φ−e)g(φ)−sin(2φ+e)] (g(φ)>1 と 3φ−e ≥ 2φ+e ⟺ u ≥ 4e (窓定義そのもの) の 2 行証明)、I3: box_q0−Y ≥ 2M·B、B = 1−(u+e)²/2−(3u/2−e)(1+u/2)、窓内 dB/de ≥ 1/28 (有理定数和 27/28)、最悪値 1−3π/16−5π²/256 > 713219/3268864 > 0、I4: G(e) := [box_q0−Y]/M は e について窓内厳密単調増加 (s·G' ≥ (72s+1294)/175 > 0、cos(2/5) > 23/25・√2 < 10/7)、G(0) = P(π/s)+P(2π/s) > 13/25 > 0。u := 2φ。Y 族 v/u 原子順序の全比較を手証明化 (g(X)−g(Y) = 2sin((X−Y)/2)P((X+Y)/2) 恒等式で π/4 跨ぎ比較も処理、K2688 が機械認証に委ねた f((s+2)φ) vs f((s−2)φ) は g > 1 > P で崩壊)、u < v は vspan−uspan = 2[cos(u−e)−cos(2u−e)] (ep>0) / 2[cos(u−e)−cos(e+2u)] (ep<0) の完全崩壊 (Lemma Y1-univ)。Lemma XW: ep<0 X 族で X_v−w = 2[cos e−cos(e+2u)] > 0 かつ X_v = 2sin(e+u)g(u) = X/M ⟹ V_X = X が常に成立、K2688 chain の「V_X ≥ X」記述の論理ギャップを解消"
kind: proposition
status: proved
aliases: []
topics:
- k-ladder
- q0-family
- y-family
- x-family
- fourth-value
- rank-structure
- even-s-generalization
- hand-proof
- window-monotonicity
relations:
- type: extends
  target: K2688
  note: 系 FOURTH (rank ≥ 5, s∈[8,30]) を全偶数 s ≥ 8 に全称化。I1-I4・原子順序の一部・u<v の機械区間認証をすべて手証明で置換。Y 族構成・第四値法則・角度統一 (v-原子 max = g(2φ−e)) を再使用
- type: extends
  target: K2687
  note: Lemma XY (Y−X = M[g(δ)−g(e)] > 0、全称・機械不要) と X = minV·g(2φ) を chain で再使用。V_X ≥ X を V_X = X に確定 (Lemma XW) して XV の記述を厳密化
- type: extends
  target: K2685
  note: rung 補語の (u,v) 値と box_q0 両分岐閉形式 (ep>0: 2M cos(2φ+e)、ep<0: M[P(2φ−e)+g(2φ)]) を原子表現・I3/I4 で再使用
- type: extends
  target: K2686
  note: F4RANK の F4/M = 2sin2φ·g((s−2)φ) 形式を I1 の崩壊で再使用
- type: related
  target: K2681
  note: SHARP-core の順位構造 (q0 族は第四値までのすべてに厳密に上) の量化範囲を偶数 s 全般に拡大
artifacts:
- path: research/experiments/fourthuniv-0200z-20261220/proof.md
  role: proof
  note: §0 記法 (u := 2φ・和積恒等式・窓評価 u ≥ 4e (ep>0) / u > 2e (ep<0))、§1 I1 完全崩壊 (補題 I1a: 2sin u·g(u−e)+P(2u−e) = g(e))、§2 I2 完全崩壊 (補題 I2a: Y/M = 2sin(3φ−e)g(φ))、§3 I3 解析下界 (dB/de ≥ 1/28・s=8 e→0 外挿点 713219/3268864)、§4 I4 単調性 (G' ≥ (72s+1294)/175s・G(0) > 13/25)、§5 Lemma Y1-univ (原子順序 14+14 比較・u<v 崩壊)、§6 Lemma XW (V_X = X)、§7 系 FOURTH-univ chain・依存関係、§8 認証定数、§9 機械検証、§10 整数形、§11 慣例開示
- path: research/experiments/fourthuniv-0200z-20261220/fourthuniv.js
  role: verifier
  note: identity / sweep / certify の 3 モード。identity は s∈{8..64} 偶数 × φ 窓 96 分割 2783 grid 点で全恒等式 (I1/I2/I3 崩壊形・uspan 崩壊形・X_v = X)・原子順序・不等式を float 検証、sweep は有理 spot (B≤60 A≤1200 gcd=1 偶数 s∈[8,50]) 12804 spot を BigInt 整数形で厳密検証 (s>30 は 4367 spot の新領域)、certify は 20 項目の有理定数を BigInt 厳密認証 (π は atan(1/2)+atan(1/3) 交互級数 40 項)。決定性 2 回バイト一致
- path: research/experiments/fourthuniv-0200z-20261220/outputs/fourth-identity-a.json
  role: certificate
  note: 2783 grid 点 allOK。min margins: I1 = 0.0241、I2 = 0.00302、I3 = 0.5415、I4 = 0.5442、XW = 0.00966
- path: research/experiments/fourthuniv-0200z-20261220/outputs/fourth-sweep-a.json
  role: certificate
  note: 12804 spot allOK。min margins (M-normalized): I1 = 0.0318 (s=50)、I2 = 0.00540 (s=48、5π²/4s² = 0.00537 と一致)、I3 = 0.5412 (s=8)、I4 = 0.5414 (s=8、P(π/8) と一致)、XY = 0.0301 (s=50)、XW = 0.0158 (s=50)
- path: research/experiments/fourthuniv-0200z-20261220/outputs/fourth-certify-a.json
  role: certificate
  note: 20 項目 allOK。π ∈ (333/106, 355/113)、cos(2/5) > 23/25、√2 < 10/7、27/28 和、713219/3268864 > 0、(72s+1294)/175 (s=8,10,30,1000)、P(π/8) > 13/25、u ≥ 4e の代数
---

## 内容

K2688 (2355z) の系 FOURTH (q0 族は第四値にもならない、rank ≥ 5) は
偶数 s ∈ [8,30] 両分岐 + s=6 ep<0 に限定した [PROVED] で、
I1-I4・原子順序の一部・u < v は機械区間認証に依存していた。
本項はこれらをすべて手証明化し、**全偶数 s ≥ 8 両分岐**に拡張した
([PROVED]、機械認証への依存なし)。

### 記法の統一

u := 2φ、e = |sφ−π/2|、P(x) = cos x − sin x、g(x) = sin x + cos x。
窓評価: ep>0 は u = (π+2e)/s、**u ≥ 4e** (⟺ e ≤ π/(4s−2)、窓定義そのもの)、
ep<0 は u = (π−2e)/s、**u > 2e**。主武器は和積恒等式
g(X)−g(Y) = 2sin((X−Y)/2)·P((X+Y)/2) と g+P = 2cos。

### I1-I4 の手証明 (いずれも全偶数 s ≥ 8)

- **I1 (Y > F4, ep>0)**: 補題 I1a (2 sin u·g(u−e) + P(2u−e) = g(e)、
  積和公式で (2u−e) 項が完全消滅) により
  **Y − F4 = 2M·sin(φ−e)·P(φ)**。正因子積で > 0 が自明。
- **I2 (Y > minV, ep>0)**: 補題 I2a (Y/M = 2sin(3φ−e)·g(φ)) により
  **Y − minV = 2M[sin(3φ−e)g(φ) − sin(2φ+e)]**。
  3φ−e ≥ 2φ+e (⟺ u ≥ 4e) と sin 増加域・g(φ) > 1 の 2 行証明。
- **I3 (box_q0 > Y, ep>0)**: cos x ≥ 1−x²/2・sin x ≤ x・g(φ) ≤ 1+φ で
  I3/M ≥ 2B、B = 1−(u+e)²/2−(3u/2−e)(1+u/2)。
  ep>0 では u = (π+2e)/s と e の陽関数なので B は 1 変数になり、
  dB/de ≥ 1/28 > 0 (有理定数和 27/28) で窓内単調増加。
  B > B(π/s, 0) = 1−3π/(2s)−5π²/(4s²) ≥ (s=8) 1−3π/16−5π²/256
  > 713219/3268864 > 0。
- **I4 (box_q0 > Y, ep<0)**: G(e) := [box_q0−Y]/M = g(u)+P(e+2u)−2sin(u−e)
  は ep<0 では u = (π−2e)/s により e の 1 変数関数で、
  s·G' ≥ −2 + (4−s)(10/7) + (2s+4)(23/25) = (72s+1294)/175 > 0
  (cos(u−e) > cos(2/5) > 23/25、g(e+2u) ≤ √2 < 10/7)。
  よって G は窓内で e について厳密単調増加で、
  G(e) > G(0) = P(π/s)+P(2π/s) > 13/25 > 0。

### Lemma Y1-univ (原子順序・u < v の手証明化)

Y 族の v/u 原子順序の全比較 (両分岐で 14+14) を初等論法で手証明。
基本は P < 1 < g (x ∈ (0, π/2))、P の減少性、
g(X)−g(Y) = 2sin((X−Y)/2)P((X+Y)/2) (π/4 跨ぎ比較も処理)。
K2688 が機械区間認証に委ねた f((s+2)φ) vs f((s−2)φ) (ep<0 v-原子) は
g(u−e) > 1 > P(e+u) で崩壊する。
**u < v は完全崩壊**: vspan − uspan = 2[cos(u−e)−cos(2u−e)] (ep>0) /
2[cos(u−e)−cos(e+2u)] (ep<0) (g+P = 2cos により)、cos 減少で > 0。
よって box(Y 族) = vspan·M = Fourth が機械認証なしに全称成立。

### Lemma XW (V_X = X の確定)

ep<0 の X 族: vspan = g(e)−P(e+2u)、uspan = g(e+2u)−P(e)。
**X_v − w = 2[cos e − cos(e+2u)] > 0** なので V_X = X_v、さらに
積和公式で X_v = 2sin(e+u)g(u) = X/M。
**V_X = X が常に成立**し、K2687/K2688 chain の「V_X ≥ X」の
論理ギャップを閉じた。

### 系 FOURTH-univ [PROVED]

- ep>0 (s ≥ 8): D < min{minV,F4} < max{minV,F4} < Y < box_q0
  (D < min{minV,F4}: K2682、minV ≠ F4: K2687 NOCOLLIDE、
  I1/I2/I3: 本項手証明)。
- ep<0 (s ≥ 8): D < minV < V_X = X < Y < box_q0
  (minV < X: g(2φ) > 1、X < Y: K2688 Lemma XY (全称)、
  V_X = X: Lemma XW、I4: 本項手証明)。

**q0 rank ≥ 5 が全偶数 s ≥ 8 両分岐で成立** ([PROVED])。
s = 6 は K2688 のまま (ep<0: apex chain [PROVED]、
ep>0: rank = 4 exactly [COMPUTED])。

### 機械検証 [COMPUTED] (手証明の独立確認)

identity 2783 grid 点 (s ∈ {8..64} 偶数、全恒等式・原子順序・不等式)、
sweep 12804 有理 spot (B ≤ 60, A ≤ 1200, 偶数 s ∈ [8,50]、BigInt 整数形、
s > 30 は 4367 spot の新領域)、certify 20 項目 (π 区間・cos(2/5)・√2・
27/28・713219/3268864・(72s+1294)/175・13/25)、allOK。
決定性 2 回バイト一致。sweep の min margin は手証明の漸近と一致
(I2 min = 0.00540 ≈ 5π²/(4·48²)、I4 min = 0.5414 ≈ P(π/8))。

### 11×11 長期レーンへの接続

q0 族の rank ≥ 5 が s によらず閉形式比較だけで確定したため、
大盤面の値域計算でも q0 族の候補除外は定数評価不要の
角度比較 (φ, e の窓評価) で行える。block containment (K2688) と
合わせて rank 構造の全域計算が軽量化される。

### 慣例開示

repo checkout なし (check.py/build.py 未実施)、PC 到達不可
(scheduled task)、verdicts 不消費、手証明の形式検証 (Lean 等) 未実施。
全称主張の根拠は手証明であり、機械検証は独立確認である。
