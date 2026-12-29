---
id: K8073
title: CAPS w=3 cross(j) 定理 — Δ_j(3,t) = S(rung(j,1))−S(2,2) の完全二分法 (j=5..12, 単一交差 tc(j) = t*_{j−2} − 2^{j−1})、cross(j) = q*_{j−2} − 2^{j−1} (20/57/147/357/839/1930/4366/9746/21526) の定理昇格、blocks 3-10 勝者マップ完成 (w=3 below-Φ(3) は q ≤ 23573 で完全決定)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8062
  note: rung 閾値列 q*_1..q*_10 = 10/28/73/179/421/967/2186/4878/10770/23574 (t* = q*−1) を tc(j) = t*_{j−2} − 2^{j−1} の定義と blocks 構造の両方で再利用。X7 ゲートで閾値の両側 (t = q*_j−2 で rung (j+2,1) < Φ(3)、t = q*_j−1 で > Φ(3)) を j=1..10 engine 回帰
- type: extends
  target: K8061
  note: 観察D の cross 族 (有限スキャン 4/20/57/147) を j=4..12 の定理 grade に昇格し j=12 まで拡張。cross(j) = q*_{j−2} − 2^{j−1} が交差位置の厳密値
- type: extends
  target: K8071
  note: blocks 0-1 (q < 28) の勝者マップと D4-3 (j=4 二分法、tc(4)=19、cross(4)=20) をそのまま利用。本項目は blocks 3-10 を決定し、組立で w=3 below-Φ(3) 勝者マップを q ≤ 23573 で完全決定
- type: connects
  target: K8069
  note: BT = M 組立 (below-Φ(3) ティア M = max{L, B(2,2)})。X8 でブロック 3-4 の全列挙 (6 レース) により M と唯一達成者が予測と一致することを回帰
- type: connects
  target: K8067
  note: below-Φ(3) ティアの勝者構造の w=3 側を完成。同項目の非主張 (w≥4 B(2,2) 窓) は K8071 が決着済み
- type: related
  target: K8058
  note: 彼らの Z := S(4,1)−S(2,2) は Δ₄ と同一量 (K8071 が両側全称証明を供給)。本項目は同じ比較を j=5..12 に拡張: Δ_j = A·P_j/Q_j + (3−j) の有理正規化と Sturm 単一根 + マグニチュードチェーンで各 j の完全二分法を確定
artifacts:
- path: research/experiments/caps-w3-crossj-20261229/README.md
  role: proof
  note: 定理・系 (blocks 3-10 勝者マップ)・証明骨格 (4ステップ)・ゲート一覧・スコープ明記 (j≥13・一般 j の P_j/Q_j 閉形式・2^{j−1} オフセットの理由・w≥4・d=1/d=0・11×11 は主張しない)
- path: research/experiments/caps-w3-crossj-20261229/scripts/verify_w3_crossj.py
  role: verifier
  note: X1-X9 fail-closed 機械検証 (閉形式 vs engine・有理恒等式 exact・P/Q 表の導出一致・Sturm 根計数・tc 基点マグニチュード・engine 符号回帰・K8062 閾値回帰・勝者マップ全列挙・cross 表)
- path: research/experiments/caps-w3-crossj-20261229/output/w3_crossj_verification.json
  role: evidence
  note: ゲート報告 (all_pass: true)
- path: research/experiments/caps-w3-crossj-20261229/MANIFEST.sha256
  role: manifest
scope:
  claimed: w=3, below-Φ(3) ティア、j ∈ {5,…,12} の各 j について Δ_j(3,t) ≤ −2 (t ∈ [j, tc(j)))・≥ 2 (t ≥ tc(j))、tc(j) = t*_{j−2} − 2^{j−1}。系: blocks m=3..10 (q ∈ [q*_{m−1}, q*_m)) で B(2,2) が [q*_{m−1}, q*_m−2^{m+1})、ラダー B(m+2,1) が [q*_m−2^{m+1}, q*_m) を制覇。K8071 blocks 0-1 と合わせ w=3 below-Φ(3) 勝者マップは q ≤ 23573 で完全決定
  not_claimed: j ≥ 13 (q*_{j−2} が K8062 に存在しない)、一般 j の P_j/Q_j 閉形式 (表は j 毎の導出)、交差オフセットがちょうど 2^{j−1} になる理由 (観察として記録、説明なし)、w ≥ 4 への類推、d=1/d=0 ティア、11×11 の判定 (verdicts 不消費)
evidence: X1-X9 ALL GATES PASS (閉形式 234 点・有理恒等式 161 点 exact・Sturm j=4..12・マグニチュード exact・符号回帰 1466 点 (j=5..8 は tc まで網羅)・閾値回帰 20 点・全列挙 6 レース・cross 表 9 j)。検証器: caps-w3-crossj-20261229
---

# K8073: CAPS w=3 cross(j) 定理 (完全二分法) と blocks 3-10 勝者マップ

## 定理 (w=3, j = 5..12 の各 j)

K8062 の rung 閾値 q*_1..q*_10 = 10/28/73/179/421/967/2186/4878/10770/23574
(t*_m = q*_m − 1) を用い

```
tc(j)    := t*_{j−2} − 2^{j−1}
cross(j) := tc(j) + 1 = q*_{j−2} − 2^{j−1}
Δ_j(3,t) := S(rung(j,1)) − S(2,2)
```

と置くと、各 j ∈ {5,…,12} について

```
Δ_j(3,t) ≤ −2   (すべての t ∈ [j, tc(j)))
Δ_j(3,t) ≥  2   (すべての t ≥ tc(j))
```

すなわち B(j,1) < B(2,2) は交差より厳密に下、B(j,1) > B(2,2) は上、
交差は t = tc(j) の**ただ一度**。j = 4 (tc(4) = 19) は K8071 補題 D4-3。

cross 表 (K8061 観察D の 4/20/57/147 有限スキャンを定理昇格 + j=12 まで拡張):

```
j        : 4    5    6    7    8     9     10    11     12
cross(j) : 20   57   147  357  839   1930  4366  9746   21526
```

## 系 (w=3 勝者マップ、blocks 3..10)

ブロック m (q ∈ [q*_{m−1}, q*_m)、ラダー側 B(m+2,1)、j = m+2) において

```
B(2,2) が M   : q ∈ [q*_{m−1}, q*_m − 2^{m+1})
ラダー B(m+2,1) : q ∈ [q*_m − 2^{m+1}, q*_m)
```

B(2,2) 副窓は常に非空 (t*_{m−1} < tc(m+2)、X4 で厳密確認)。
K8071 (blocks 0-1、q < 28) と合わせ、**w=3 の below-Φ(3) 勝者マップは
q ≤ 23573 で完全決定** (M 値と唯一達成者が (w,q) の陽関数)。

## 証明骨格 (各 j、機械検証済み)

Δ_j = A·P_j(t)/Q_j(t) + (3−j)、A = C(2t−2, t−2) ≥ 1。
P_j はモニック整数係数、Q_j は整数係数、deg P_j = ⌊j/2⌋+1、
deg Q_j = ⌊j/2⌋ (X2: engine と exact 一致、X3: sympy 導出と表の一致)。

1. Q_j は [j, ∞) で根なし・正 (X4 Sturm)。
2. P_j は [j, ∞) で実根ちょうど 1 本、それは (tc−1, tc) 内。
   P_j(j) < 0、P_j(tc) > 0 (X4)。
3. 負側 (j ≥ 5): 整数係数 + 整数根なし ⟹ 負区間の整数点で
   P_j ≤ −1 ⟹ Δ_j ≤ −A/Q_j + 3−j < 3−j ≤ −2。
4. 正側: P_j ≥ 1 ⟹ Δ_j ≥ A/Q_j + 3−j ≥ 2。A/Q_j ≥ j−1 は
   [tc, ∞) で成立: tc 基点の exact 値 (X5) + A/Q_j の狭義単調性
   (N_j = 2t(2t−1)Q_j(t) − (t−1)(t+1)Q_j(t+1) が [tc, ∞) で
   根なし・正、X4)。

## 検証 (X1-X9、fail-closed、ALL GATES PASS)

- X1: Δ_j 閉形式 (2t−2 / 2t−j 二項基底) vs engine、j=4..12・234 点・0 bad
- X2: 有理恒等式 A·P_j/Q_j + (3−j) == engine (Fraction exact)、161 点・0 bad
- X3: 宣言 P/Q 表と sympy 導出の一致 (モニック・整数・次数)
- X4: Sturm 根計数 (P_j 単一根 ∈ (tc−1,tc)・Q_j 根なし正・N_j 根なし正・tc はブロック内)
- X5: A(tc)/Q_j(tc) ≥ j−1 (exact、分子最小 bit長 92)
- X6: engine 符号回帰 1466 点 (j=5..8 は t ∈ [j, tc] 網羅・符号反転 1 回、j=9..12 は決定点 + 境界)
- X7: K8062 閾値回帰 (rung (j+2,1) vs Φ(3)、j=1..10・20 点)
- X8: 勝者マップ全列挙 (w=3、q ∈ {28,56,57,73,100,147}、blocks 3-4 の両副窓、M と唯一達成者が予測と一致)
- X9: cross 表 (engine が t = cross−2 で ≤ −2、t = cross−1 で ≥ 2、j=5,6 は K8061 観察と一致)

## 主張しないこと

- j ≥ 13: q*_{j−2} が K8062 に存在しないため tc(j) が定義できない
  (K8062 の閾値列を 11 以上に延長すれば本定理の枠組みはそのまま適用可能)。
- 一般 j の P_j/Q_j 閉形式: 表は j 毎の導出結果。
- 交差オフセットがちょうど 2^{j−1} になる理由: 観察として記録するのみ。
- w ≥ 4・d=1/d=0 ティア・11×11 判定 (verdicts 不消費)。
