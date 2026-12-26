---
id: K3322
title: "XGAP 補題と K3-RED bad-config の純化（XGAP・XGAP-SPLIT・XGAP-BAD）: 奇 q0 ≥ 3 のクラスでは任意の 2 点の x 距離 g に q0 | g が強制され（弦方程式の系）、よって 0 < D_x < q0 は実現不可能・D_x = q0 なら split は (q0,0)/(0,q0) のみ。この系で bad config B4（z=−4, D_x ∈ 1..4）は全形閉包、B3 は (0,1),(3,1) のみ、B2 は (0,1),(0,2),(0,3) のみ、B1 は (0,1)..(0,4) のみが残り、q0 ≥ 5 では D_x ≥ 1 の bad config は全不存在。K3-RED 不等式の残課題が「D_x = 0 端点形と B3 (3,1)」に純化。XGAP は K3321 SPLIT-RED の D_y = 0 仮定を除去する独立の強化（全称・初等証明 + 1e6 数値確認: 実現 D_x はすべて 3 の倍数・D_x ∈ {1,2,4} 出現ゼロ）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
aliases:
- XGAP (proved, universal): for any two integer points at x-distance g on a level-q0 upper arc (q0 odd >= 3, center c = w0x/q0 in lowest terms), the chord equation c = [2g*x1 - y1^2 + y2^2 + g^2]/(2g) with integer numerator forces q0 | 2g, hence q0 | g. In particular q0 = 3 classes have all pairwise x-distances divisible by 3, and q0 >= 5 classes have no pair at x-distance 1..q0-1.
- XGAP-SPLIT (proved, universal): D_x = (x_max - x_p) + (x_q - x_min) with nonnegative integer parts; if D_x >= 1 then some part a >= 1 generates a pair at x-distance a, so q0 | a (same for b). Hence 0 < D_x < q0 is unrealizable, and D_x = q0 forces the split (q0, 0) or (0, q0) (the x-distance-q0 pair).
- XGAP-BAD (proved, universal): applying XGAP-SPLIT to the K3320 bad-config table for odd-band k=3 type d classes: B4 (z=-4, D_x in 1..4, D_y=0) is FULLY CLOSED (D_x in {1,2,4} killed by XGAP since a+b = D_x with 3|a and 3|b is impossible when D_x is not a multiple of 3; D_x = 3 closed by K3321; q0 >= 5 killed since D_x <= 4 < q0). B3 (z=-2) reduces to (0,1) and (3,1) only ((1,0),(2,0),(1,1),(2,1) by XGAP, (3,0) by K3321, (0,0) by L-CONC). B2 (z=2) reduces to (0,1),(0,2),(0,3) only ((1,*) by XGAP, (0,0) by L-CONC). B1 (z=4, D_x=0) keeps (0,1)..(0,4) (symmetric branch already closed in K3320). The remaining K3-RED program is exactly: the D_x = 0 endpoint shapes and B3 (3,1) (which reduces to the same M = p^2 q kernel as K3321 via Q3-C, with a different shape condition).
- E-XGAP (finite observation, independent check): all 2510 q0=3 k=3 classes with M = p^2*q <= 1e6 (p = 5 mod 12, q = 1 mod 12): every pairwise x-distance divisible by 3 (0 failures); realized D_x values are all multiples of 3 ({0: 1164, 3: 12, 6: 46, 9: 20, 12: 42, ...}); D_x in {1,2,4} occurs 0 times; badCfg 0 (min D = 6 attained by (z, D_x, D_y) = (2, 0, 4) at M = 325, consistent with K3320).
- E-ENDPT (finite observation, addendum): survey of the remaining bad shapes over all 20,434 q0=3 k=3 classes with M <= 1e7: the B3 (3,1) shape (z = -2, D_x = 3, D_y = 1) occurs 0 times; the minimum realized D_y among D_x = 0 shapes is 4 for z = 2 (M = 325, D = 6 tight), 14 for z = 4, 8 for z = -2 (M = 2425, D = 18), 3 for z = -4 (M = 925, D = 10). So after XGAP-BAD the remaining program needs: B2 exclusion iff D_y >= 4 at (z=2, D_x=0), B1 iff D_y >= 5 at (z=4, D_x=0), B3 (0,1) iff D_y >= 2 at (z=-2, D_x=0), and B3 (3,1) never realized up to 1e7 (suggesting it may be excluded by the same M = p^2 q kernel grind as K3321 with a modified shape condition).
relations:
- type: depends_on
  target: K3320
  note: bad config B1–B4 表・Q3-C 弦方程式・L-CONC を直接受け継ぎ、残課題の B1–B4 排除を大きく前進させる
- type: depends_on
  target: K3321
  note: (3,0) カーネル閉包（K3-KERNEL）を前提として B4 を全形閉包・B3 の残形を (0,1),(3,1) に純化。XGAP は SPLIT-RED の (2,1)/(1,2) 排斥から D_y = 0 仮定を除去する独立の強化
- type: depends_on
  target: K2563
  note: 類・レベル q0・原始性の定義は K2563 の枠組みを使用
- type: related
  target: K2569
  note: 残る D_x = 0 端点形と B3 (3,1) の排除が完了すれば K3-RED 不等式（Lemma CD の k=3 制限）が全称成立する
artifacts:
- path: research/experiments/k3xgap-0240z-20261226/README.md
  role: experiment-report
  note: XGAP・XGAP-BAD の証明設計と E-XGAP 数値確認の記録
- path: research/experiments/k3xgap-0240z-20261226/scripts/k3xgap.js
  role: computation
  note: 全 k=3 クラスの XGAP 確認（全ペア x 距離 mod 3・fail 0）+ shape 分布
- path: research/experiments/k3xgap-0240z-20261226/scripts/k3xgap2.js
  role: computation
  note: D_x 値分布の抽出（D_x ∈ {1,2,4} ゼロ・全 D_x が 3 の倍数）
- path: research/experiments/k3xgap-0240z-20261226/outputs/xgap-1m.json.txt
  role: data
  note: E-XGAP 1e6 集計（classes 2510・xgapFail 0・badCfg 0）
- path: research/experiments/k3xgap-0240z-20261226/outputs/dxdist-1m.json.txt
  role: data
  note: D_x 分布（0/3/6/9/12 のみ・{1,2,4} ゼロ）
- path: research/experiments/k3xgap-0240z-20261226/scripts/k3endpt.js
  role: computation
  note: 残り bad 形のサーベイ（B3 (3,1) 出現ゼロ・D_x=0 形の min D_y）
- path: research/experiments/k3xgap-0240z-20261226/outputs/endpt-1e7.json.txt
  role: data
  note: E-ENDPT 1e7 サーベイ（20434 クラス・shape31 ゼロ・dyMinAt0）
- path: research/experiments/k3xgap-0240z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの SHA-256
scope: XGAP・XGAP-SPLIT・XGAP-BAD は全称・初等証明（弦方程式のみ・任意の奇 q0 ≥ 3・任意のクラスサイズ、k=3 限定ではない）。E-XGAP は有限数値確認（M ≤ 1e6）で全称定理ではないが独立実装による裏付け。K3-RED 不等式（D ≥ 6）自体は未証明: 残る D_x = 0 端点形（B1 (0,1..4) 非対称枝・B2 (0,1..3)・B3 (0,1)）・B3 (3,1)・偶数帯。偶数帯（q0 偶数）では q0 | 2g から q0 | g が導けないため XGAP は適用外
evidence: 弦方程式による初等証明（XGAP）+ 場合分け（XGAP-SPLIT・XGAP-BAD）+ 独立実装による数値確認（2510 クラス・fail 0・D_x 分布）・決定的
---

# K3322: XGAP 補題と bad-config の純化

## 設定

K3320 の記法を継承: type d 上弧（中心 c = w0x/q0 既約・奇 q0 ≥ 3）・
u = x−y・v = x+y・p = argmax v・q = argmin u・z = u_p − v_q・
D_x = X − (x_p − x_q)・D_y = (Y₁+Y₂) − (y_p+y_q)・
恒等式 D = 2·max(D_y, D_x+z) − z。bad config B1–B4（K3320 表）。

## XGAP（x 距離の分母強制）〔証明〕

同一の level-q0 上弧にある整数 2 点 (x₁, y₁), (x₂, y₂)
（y > 0・g = x₂ − x₁ > 0）の円方程式の差は弦方程式

> c = [2g·x₁ − y₁² + y₂² + g²] / (2g)

を与える（K3320 Q3-C と同一の式）。分子は整数で c = w0x/q0 は
既約なので **q0 | 2g**、q0 奇より **q0 | g**。

特に **q0 = 3 クラスでは全ペア x 距離が 3 の倍数**、
**q0 ≥ 5 クラスでは x 距離 1..q0−1 のペアは存在しない**。∎

## XGAP-SPLIT（D_x の実現可能値）〔証明〕

D_x = (x_max − x_p) + (x_q − x_min)。2 項は非負整数で、第 1 項
a ≥ 1 なら 2 点 (x_max, x_p) が x 距離 a で存在し XGAP より
**q0 | a**（第 2 項 b も同様）。

- **0 < D_x < q0 は実現不可能**（a ≥ 1 or b ≥ 1 が必要だが
  q0 | a, q0 | b と a + b = D_x < q0 は両立しない）。
- **D_x = q0 なら split は (q0, 0) / (0, q0) のみ**（a, b は
  q0 の倍数で a + b = q0 ⟹ 一方が 0）。
- q0 = 3 では **D_x ∈ {1, 2} は実現不可能・D_x = 3 は距離 3
  ペア強制**（K3321 SPLIT-RED が L-DIST/L-CONS で導いた結論を
  D_y 仇定なしで再現する独立の強化）。∎

## XGAP-BAD（bad config の純化・主結果）〔証明〕

奇数帯 k=3 type d 類の bad config（D < 6 ⟺ B1–B4、K3320）に
XGAP-SPLIT を適用する:

**B4 (z = −4, D_x ∈ 1..4, D_y = 0): 全形不存在（閉包）。**
q0 = 3: D_x = 1, 2, 4 は D_x ≢ 0 (mod 3) で split (a,b) に
3|a ∧ 3|b が不可能 ⟹ 排斥。D_x = 3 は K3321 の grind で排斥。
q0 ≥ 5: 0 < D_x ≤ 4 < q0 ⟹ 排斥。∎

**B3 (z = −2, D_x ∈ 0..3, D_y ∈ 0..1): 残る (0,1), (3,1) のみ。**
(1,0),(2,0),(1,1),(2,1) は D_x ∈ {1,2} で XGAP 排斥。
(3,0) は K3321。(0,0) は K3320 L-CONC（凹性）。∎

**B2 (z = 2, D_x ∈ 0..1, D_y ∈ 0..3): 残る (0,1),(0,2),(0,3) のみ。**
(1,·) は XGAP 排斥、(0,0) は L-CONC。∎

**B1 (z = 4, D_x = 0, D_y ∈ 1..4): 残る (0,1),(0,2),(0,3),(0,4) のみ。**
対称枝 y_p = y_q は K3320 で閉包済み（c ∈ ℤ 強制）。∎

**系**: K3-RED 不等式の全称証明に残るのは
**(i) D_x = 0 端点形**（p, q が x 端点: B1 (0,1..4) 非対称枝・
B2 (0,1..3)・B3 (0,1)）と **(ii) B3 (3,1)**（距離 3 ペア ⟹
Q3-C ⟹ q0 = 3 ⟹ K3321 と同じ M = p²q カーネル・shape 条件のみ
異なる）と **(iii) 偶数帯**。∎

## E-XGAP（数値確認・独立実装）

M ≤ 1e6 の全 q0=3 k=3 クラス（M = p²q・p ≡ 5 mod 12・
q ≡ 1 mod 12・2510 クラス）で:

- 全ペア x 距離が 3 の倍数: **fail 0**。
- 実現 D_x 値: {0: 1164, 3: 12, 6: 46, 9: 20, 12: 42, ...}
  **すべて 3 の倍数**、D_x ∈ {1, 2, 4} は出現 0。
- badCfg 0（min D = 6 は (z, D_x, D_y) = (2, 0, 4) が M = 325 で
  緊達・K3320 の境界観測と整合）。

## E-ENDPT（残り bad 形のサーベイ・追伸）

M ≤ 1e7 の全 20,434 q0=3 k=3 クラスで残り bad 形の実現を調査:

- **B3 (3,1) 形 (z = −2, D_x = 3, D_y = 1) は出現 0**。
- D_x = 0 形の最小 D_y: **z = 2 で 4**（M = 325・D = 6 緊達）・
  **z = 4 で 14**・**z = −2 で 8**（M = 2425・D = 18）・
  **z = −4 で 3**（M = 925・D = 10）。
- D < 20 の近傍は D = 6 (M=325)・10 (M=925)・12 (M=1525, z=8 は
  bad 範囲外)・18 (M=2425) のみ。

XGAP-BAD 後の残課題は次の D_y 下界問題に帰着: B2 排除 ⟺
(z=2, D_x=0) で D_y ≥ 4、B1 排除 ⟺ (z=4, D_x=0) で D_y ≥ 5、
B3 (0,1) 排除 ⟺ (z=−2, D_x=0) で D_y ≥ 2。いずれも実測下界
（4, 14, 8）は必要下界（4, 5, 2）を上回っており、幾何（弦の
高さの精密化・x_r − x_min ≥ q0）で閉じる見込み。B3 (3,1) は
K3321 と同じ M = p²q カーネルの grind（shape 条件を D_y = 1 に
差し替え）で処理できる。

## エピステミック状態

XGAP・XGAP-SPLIT・XGAP-BAD は全称・初等証明（弦方程式のみ、
k=3 に依らない任意の奇 q0 ≥ 3 クラスに適用可能）。E-XGAP は
有限数値確認で証明の代替ではない。**K3-RED 不等式（D ≥ 6）自体は
未証明**: 残る D_x = 0 端点形・B3 (3,1)・偶数帯（q0 偶では
q0 | 2g から q0 | g が導けず XGAP は適用外）。11×11 空盤は
UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（checkout なし）。
