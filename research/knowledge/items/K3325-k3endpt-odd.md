---
id: K3325
title: "D_x = 0 端点形 bad config の全称排除（ENDPT）と奇数帯 K3-RED 不等式の完成（K3-RED-ODD）: 主方程式 ME: d·[X·D_y + g·(X−z)] = X·[D_y·(D_y+X−z) − g₁g₂]（d = |y_p−y_q|、g は Case A で g₁・Case B 鏡映で g₂）と必要条件群（C1: D_y ≤ g・C3: D_y−d ≤ g'・CONC: dg < D_yX 厳密・パリティ d ≡ X−z・中心 c = frac(X/2 + d(X−z)/(2X)) の分母 = q0・XGAP: q0 | g₁,g₂）により、K3-RED 残課題の最後の奇数帯ブロック B1 (z=4, D_x=0, D_y 1..4)・B2 (z=2, D_x=0, D_y 1..3)・B3 (z=−2, D_x=0, D_y=1) が全称排除される。キー不等式 (g₁−D_y)(g₂−D_y) ≤ D_y(2D_y−z) が候補空間を有界族（g ≤ D_y+K ≤ 20・機械全数閉包・q0 フィルタなしスーパーセット 8.0M ペア 0 サバイバー）と非有界族 F1/F2/F3（g = 3 側・閉形式で d 非整数封印）に純化し、(4,1),(4,2),(2,1) は不等式即死・(−2,1) は (3,3) ⟹ d=0 ⟹ c=0・(2,2) は d=3/4 ∉ ℤ と c=1/2 ⟹ q0=2 偶。K3320 RED-BAD・K3321 (3,0)・K3322 XGAP・K3324 (3,1) との合わせ技で**奇数帯 k=3 type d 類の D ≥ 6（K3-RED 不等式）が全称成立**。残る未解決は M 偶 & q0 奇帯（カーネル形・minD 10 観測）と偶数 q0 帯（K3326 で否認）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- concavity
- chord-equation
aliases:
- ENDPT (proved, universal): for odd-band k=3 type d classes, no bad config with D_x = 0 exists. Setup: D_x = 0 forces p = x-max, q = x-min, r strictly between (x-coordinates pairwise distinct on the upper arc); L-CONC gives y_r > min(y_p,y_q) hence D_y = y_r - min(y_p,y_q) >= 1 and z = X - (y_p+y_q); write g1 = x_r - x_min, g2 = x_max - x_r, X = g1+g2. MASTER EQUATION (Case A, y_p >= y_q, d = y_p - y_q >= 0): the center (c,0) lies on the perpendicular bisector of chord qp, c - x_min = X/2 + d(X-z)/(2X); requiring r on the same circle and eliminating the radius gives ME-A: d*[X*D_y + g1*(X-z)] = X*[D_y*(D_y+X-z) - g1*g2]. Case B (y_q > y_p) is the mirror x -> -x of Case A with (g1,g2) swapped (z, D_y, X invariant). Necessary conditions N1-N5: N1 ME; N2 parity d = X-z mod 2, y_low = (X-z-d)/2 >= 1, d <= X; N3 C1 (u_q <= u_r) D_y <= g_case, C3 (v_p >= v_r) D_y - d <= g_other; N4 CONC (arc strictly above chord) d*g_case < D_y*X; N5 center c = frac(X/2 + d(X-z)/(2X)) in (0,1) with denom(c) = q0 odd >= 3 and q0 | g1, g2 (XGAP). Key inequality (d >= 0): D_y*(D_y+X-z) >= g1*g2, equivalently (g1-D_y)(g2-D_y) <= D_y*(2D_y-z) =: K. Case analysis with g1,g2 >= q0 >= 3: (4,1),(4,2),(2,1) die immediately (factors >= 2 resp. >= 1 vs K in {-2,0,0}); (-2,1): K=4 forces (g1,g2)=(3,3), ME gives d=0, c = frac(3) = 0 not in (0,1); (2,2): K=4 forces {(3,3),(3,6),(6,3)}: d=3/4 non-integer, or d=0 giving c=1/2 hence q0=2 even; (2,3),(4,3),(4,4): bounded part (g <= D_y + K <= 20) closed by exhaustive machine check over the SUPERSET without the q0 filter (all (g1,g2) >= 3 satisfying the key inequality, GMAX = 1e6, 8,000,086 pairs, 40 ME-integer candidates all dying on parity / c=0 / non-integer d, 0 survivors), unbounded families (g = 3 side, the only g <= D_y possible since q0 | g, q0 odd >= 3, D_y <= 4) sealed in closed form: F1 (D_y=3, g_case=3): d = X(6-z)/(2X-z) = 2+2/(X-1) in (2,2.4] for z=2 resp. 1+2/(X-2) in (1,1.5] for z=4, X >= 6, never an integer; F2 (D_y=3, g_other=3, g_case=3h >= 6): d = 3X(6-z)/[3X+g_case(X-z)], d >= 1 forces g_case <= 10 (z=2, explicit 36/23, 8/7) resp. <= 5.6 (z=4, none), otherwise 0 < d < 1; F3 (D_y=4, g_other=3, g_case=3h >= 6): d = (g1+3)(g1+12)/[4(g1+3)+g1(g1-1)], 1 < d < 2 for g1 >= 12, explicit 27/11, 21/10 for g1 in {6,9}; D_y=4 with g_case=3 dies on C1, g=4 impossible (no odd q0 >= 3 divides 4).
- K3-RED-ODD (proved, via chain): combining ENDPT with K3320 (RED-BAD: D < 6 iff bad configs B1-B4 via L-PAR z even, L-Z0 z != 0, L-CONC (0,0) excluded, L-AUTO |z| >= 6 automatic), K3321 (B3/B4 (3,0) shapes), K3322 (XGAP: B4 all D_x in 1..4, B3 (1,·),(2,·), B2 (1,·), and all D_x >= 1 shapes for q0 >= 5), K3324 (B3 (3,1)), every bad shape of the odd band is excluded, hence D >= 6 for EVERY odd-band (M = 1 mod 4, q0 odd, the repo band definition) k=3 type d class. ENDPT itself holds for every q0-odd class of both M parities (its proof uses only q0 odd >= 3 and XGAP). Remaining open: (a) M even & q0 odd (repo even band): endpoint shapes are excluded here, but the kernel shapes B3 (3,0), B3 (3,1), B4 (3,0) remain (the K3321/K3324 reductions use AO which needs M odd; minD 10 observed, 0 violations); (b) q0 even: the inequality is FALSE (K3326: 10 violator classes with D in {4,5} at M <= 1e7, including odd-z shapes beyond B1-B4).
- E-ENDPT2 (finite observation): census over all odd-band k=3 classes M <= 4e6, q0 <= 49: 27,868 classes, identity failures 0, D < 6 violations 0, minD 6; among the 14,960 D_x = 0 classes the realized min D_y is 3 at z=-4, 8 at z=-2, 4 at z=2 (M=325, D=6 tight - the exact K3-RED boundary), 7 at z=4; mecheck mode validates ME and all necessary conditions on every one of the 14,960 real endpoint classes (0 failures).
relations:
- type: depends_on
  target: K3320
  note: RED-BAD bad-config 還元（恒等式 D = 2max(D_y, D_x+z) − z・L-PAR/L-Z0/L-CONC/L-AUTO・B1–B4 表）と type d 記法を継承
- type: depends_on
  target: K3322
  note: XGAP（奇 q0 ≥ 3 のクラスの任意の 2 点 x 距離に q0 | g）を N5 で使用
- type: depends_on
  target: K3321
  note: B3/B4 の (3,0) 形閉包と bad 形の残形特定を受け継ぐ
- type: depends_on
  target: K3324
  note: B3 (3,1) 形閉包を受け継ぎ、B3 の残りを (0,1) に純化した上で本項目が閉じる
- type: related
  target: K2569
  note: 奇数帯で Lemma CD の k=3 制限（= K3-RED 不等式）が全称成立した。K2569 残枝のうち奇数帯 28% 族が閉じる。偶数帯は未証明のまま残る
- type: related
  target: K3318
  note: K3-RED 不等式・D・X・Y₁+Y₂・type d 記法の定義元。M=325 の緊達例 (2,0,4) は ENDPT の境界 (D_y = 4) と一致
- type: related
  target: K3326
  note: 偶数 q0 帯で K3-RED 不等式が否認（D=4/5 違反 10 類）。反例 M=425 (2,0,3) は ENDPT の N5（q0 奇）仮説が本質的であることを示す実例
artifacts:
- path: research/experiments/k3endpt-0240z-20261226/README.md
  role: experiment-report
  note: ME・必要条件・場合分け・閉形式封印・機械検証の全文書
- path: research/experiments/k3endpt-0240z-20261226/scripts/k3endpt.js
  role: computation
  note: 3 モード検証器（candidates/mecheck/census）。クラス列挙は K3320 k3d_analysis.js から逐語移植
- path: research/experiments/k3endpt-0240z-20261226/outputs/k3endpt-candidates.json
  role: data
  note: candidates 集計（8 形・GMAX=1e6・8,000,086 ペア・ME 整数解 40・サバイバー 0）
- path: research/experiments/k3endpt-0240z-20261226/outputs/k3endpt-mecheck.json
  role: data
  note: mecheck 集計（M ≤ 4e6・14,960 端点類・ME 違反 0・必要条件違反 0）
- path: research/experiments/k3endpt-0240z-20261226/outputs/k3endpt-census.json
  role: data
  note: census 集計（minD 6・違反 0・z 別 min D_y(D_x=0) 分布）
- path: research/experiments/k3endpt-0240z-20261226/MANIFEST-sha256
  role: manifest
  note: キット全ファイルの SHA-256
scope: ENDPT は全称定理（必要条件群は手証明・非有界族の閉形式封印は手証明・有界族の有限閉包は決定的機械検証）。K3-RED-ODD は既存定理との合わせ技による全称定理。スコープは奇数帯（repo 定義: M ≡ 1 (mod 4) & q0 奇）k=3 type d 類。ENDPT 自体は q0 奇全類（M 偶含む）に成立。M 偶 & q0 奇（repo 偶数帯）はカーネル形 B3 (3,0)/(3,1)・B4 (3,0) が残り未証明（minD 10 観測）。偶数 q0 帯は K3326 で不等式が否認済み。E-ENDPT2 は有限観測
evidence: 手証明（ME・必要条件・キー不等式・閉形式封印）+ 決定的機械検証（q0 フィルタなしスーパーセット 8.0M ペア 0 サバイバー・実クラス 14,960 個で ME と必要条件 0 違反・census minD 6）・決定的
---

# K3325: D_x = 0 端点形の全称排除と奇数帯 K3-RED の完成

## 設定（E0）

K3320 の記法を継承。k=3 type d 類: 中心 (c, 0)・c = w0x/q0 ∈ (0,1) 既約・
半径² ρ² の上半円弧上の 3 つの格子点。奇数帯: M ≡ 1 (mod 4) & q0 奇（repo 定義。type d より
q0 ≥ 2、奇 ⟹ **q0 ≥ 3**）。p = argmax(x+y)・q = argmin(x−y)・r = 残り。

D_x = 0 ⟺ x_p = x_max かつ x_q = x_min。上弧では同じ x ⟹ 同じ点なので
3 点の x は相異 ⟹ **x_min < x_r < x_max**。g₁ := x_r − x_min・
g₂ := x_max − x_r・X = g₁ + g₂。

**L-CONC（精密化）**: 上弧 y(x) = √(ρ²−(x−c)²) は厳密凹。弦 qp の
高さは内点で両端点の min より真に大きいので y_r > min(y_p, y_q)。
よって上位 2 つの y は {y_r, max(y_p,y_q)} であり

> **D_y = y_r − min(y_p, y_q) ≥ 1**（整数性）・z = X − (y_p + y_q)

## 主方程式（E1/E2）

**Case A (y_p ≥ y_q)**: d := y_p − y_q ≥ 0・D_y = y_r − y_q。
中心は x 軸上かつ弦 qp の垂直二等分線上:

> c − x_min = X/2 + (y_p² − y_q²)/(2X) = X/2 + d(X−z)/(2X)

（M=325 の実例 q=(−5,2), r=(1,6), p=(4,5): 17/3 = 4.5 + 3·7/18 ✓）。
r が同一円上: (g₁−A)² + (y_q+D_y)² = A² + y_q²（A := c − x_min）より
g₁² + 2y_qD_y + D_y² = 2g₁A。y_q = (X−z−d)/2 を代入し X 倍して整理:

> **ME-A: d·[X·D_y + g₁·(X−z)] = X·[D_y·(D_y+X−z) − g₁·g₂]**

**Case B (y_q > y_p)**: 鏡映 x → −x は u ↔ −v・v ↔ −u を誘導し、
q' = refl(p)・p' = refl(q) が新しい argmin-u / argmax-v、
z' = z・D_y' = D_y・X' = X・g₁' = g₂・g₂' = g₁・d' = y_q − y_p。
よって Case B は (g₁,g₂) を交換した Case A として処理できる
（c* = −c ∉ ℤ も同様に c ∉ ℤ を保つ）。

ME の数値検証: M ≤ 4×10⁶・q0 ≤ 49 の奇数帯 k=3 類 27,868 個中
D_x = 0 は 14,960 個、**全てで ME と必要条件が成立**（meFail 0・condFail 0）。

## 必要条件（E3/E4）

Case A における bad 形 (z, D_y) の必要条件:

- **N1** ME（d は非負整数）
- **N2** パリティ: d ≡ X−z (mod 2)・y_q = (X−z−d)/2 ≥ 1・d ≤ X
  （最後は u_q ≤ u_p）
- **N3** C1: u_q ≤ u_r ⟹ D_y ≤ g₁・C3: v_p ≥ v_r ⟹ D_y − d ≤ g₂
- **N4** CONC: 弧は弦の真上 ⟹ d·g₁ < D_y·X（厳密）
- **N5** 中心: c = frac(X/2 + d(X−z)/(2X)) ∈ (0,1)・denom(c) = q0・
  q0 奇 ≥ 3・q0 | g₁・q0 | g₂（XGAP, K3322）

**キー不等式（E4）**: ME の分母 X·D_y + g₁(X−z) > 0（X−z = y_p+y_q ≥ 2）
と d ≥ 0 より右辺 ≥ 0:

> **D_y·(D_y + X − z) ≥ g₁·g₂ ⟺ (g₁−D_y)(g₂−D_y) ≤ D_y·(2D_y − z) =: K**

## 場合分け（手証明）

g₁, g₂ ≥ q0 ≥ 3（XGAP）。

**即死形**: (4,1): K = −2 < 0。(4,2): K = 0 だが因子 ≥ 1。(2,1): K = 0
だが因子 ≥ 2。いずれも (g₁−D_y)(g₂−D_y) ≤ K が不可能。

**(−2,1)**: K = 4・因子 ≥ 2 ⟹ (g₁−1)(g₂−1) = 4 ⟹ (3,3) のみ。
ME: d·[6 + 3·8] = 6·[1·9 − 9] = 0 ⟹ d = 0 ⟹ c = frac(X/2) = frac(3) = 0
∉ (0,1)・型 d と矛盾。**排除**。

**(2,2)**: K = 4・q0 | g₁,g₂ を使うと候補 {(3,3),(3,6),(6,3)}。
(3,3): d = 18/24 = 3/4 ∉ ℤ。(3,6)/(6,3): d = 0 ⟹ c = frac(9/2) = 1/2
⟹ denom = 2 = 偶。**排除**。

**(2,3)/(4,3)/(4,3)**: キー不等式で g₁,g₂ > D_y の有界族は
g ≤ D_y + K ≤ 20 の有限集合。g ≤ D_y 側（非有界）は q0 | g・q0 奇 ≥ 3・
D_y ≤ 4 より **g = 3 のみ**（g = 4 は奇 q0 ≥ 3 で割れない）。
非有界族の閉形式封印:

- **F1** (D_y = 3, g_case = 3, g_other = 3h): ME より
  d = X(6−z)/(2X−z)。z=2: d = 2 + 2/(X−1) ∈ (2, 2.4]（X ≥ 6）、
  z=4: d = 1 + 2/(X−2) ∈ (1, 1.5]。いずれも非整数。**封印**。
- **F2** (D_y = 3, g_other = 3, g_case = 3h ≥ 6):
  d = 3X(6−z)/[3X + g_case(X−z)]。z=2: d ≥ 1 ⟹ g_case² − 8g_case − 27
  ≤ 0 ⟹ g_case ∈ {6,9}（d = 36/23, 8/7）、残りは 0 < d < 1。z=4:
  d ≥ 1 ⟹ g_case ≤ 5.6 該当なし ⟹ 0 < d < 1。**封印**。
- **F3** (D_y = 4, g_other = 3, g_case = 3h ≥ 6):
  d = (g_case+3)(g_case+12)/[4(g_case+3) + g_case(g_case−1)]。
  d − 1 = (12g_case+24)/分母 > 0・2 − d = (g_case²−9g_case−12)/分母 > 0
  ⟺ g_case ≥ 11 ⟹ g_case ≥ 12 で 1 < d < 2、g_case ∈ {6,9} は
  d = 27/11, 21/10。**封印**。D_y = 4 で g_case = 3 は C1 即死。

有界族は機械が q0 フィルタなしのスーパーセット（キー不等式を満たす
すべての (g₁,g₂) ≥ 3、GMAX = 10⁶ まで）で全数検証し **0 サバイバー**。
ME 整数解は全 40 個が d ∈ {0,1} で、d = 0 は c = 0（X 偶）または
パリティ違反（X 奇）で死、d = 1 はパリティ違反。∎

## K3-RED-ODD（奇数帯の完成）

K3320 RED-BAD: D < 6 ⟺ z ∈ {±2,±4}（L-PAR・L-Z0・L-AUTO）かつ
bad config B1–B4（(0,0) は L-CONC）。奇数帯で各形の排除:

| z | bad 形 | 排除根拠 |
|---|---|---|
| 4 | D_x=0, D_y 1..4 | **ENDPT**（D_x ≥ 1 は D = 2D_x+4 ≥ 6 で自動） |
| 2 | D_x=0, D_y 1..3 | **ENDPT**（D_x=1 は XGAP・D_x ≥ 2 は自動） |
| −2 | (0,1) | **ENDPT**・(1,·),(2,·) XGAP・(3,0) K3321・(3,1) K3324（D_x ≥ 4 自動） |
| −4 | D_x 1..4, D_y=0 | XGAP (1,2,4)・K3321 (3)（D_x ≥ 5 自動） |

> **K3-RED-ODD（全称定理）**: 奇数帯 k=3 type d 類はすべて D ≥ 6。∎

## 機械検証

- **candidates**（GMAX = 10⁶・q0 フィルタなし）: 8 形・
  8,000,086 ペア・ME 整数解 40・**サバイバー 0**。
- **mecheck**（M ≤ 4×10⁶・q0 ≤ 49）: 27,868 類中 D_x = 0 は 14,960 類・
  **ME 違反 0・必要条件違反 0**（tieSkip 0）。
- **census**（同範囲）: **minD = 6・D < 6 違反 0・恒等式違反 0**。
  実測 min D_y(D_x=0): z=−4 で 3・z=−2 で 8・z=2 で 4（M=325・D=6 緊達）・
  z=4 で 7。いずれも必要下界（B3: 2・B2: 4・B1: 5）以上。

## エピステミック状態

ENDPT は全称定理: 必要条件群・キー不等式・閉形式封印は手証明、
有界族の有限閉包は決定的機械検証。K3-RED-ODD は
K3320+K3321+K3322+K3324+K3325 の合わせ技で全称成立。
**残る未解決は 2 レジーム**（K3326 の 3 レジーム分解）:
(a) M 偶 & q0 奇（repo 偶数帯）: ENDPT・XGAP は q0 奇なので
適用可能で端点形は排除済み。残りはカーネル形 B3 (3,0)/(3,1)・
B4 (3,0) のみ（K3321/K3324 の還元は AO で M 奇を要求するため
未適用・minD 10 観測・違反 0）。
(b) 偶数 q0 帯（M ≡ 1 (mod 4) & q0 偶）: **K3326 で K3-RED 不等式が
否認**（D=4/5 違反 10 類・z 奇数で L-PAR 崩壊・B1–B4 の外の形）。
11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
