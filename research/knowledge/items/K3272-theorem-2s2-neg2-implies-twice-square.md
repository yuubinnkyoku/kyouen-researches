---
id: K3272
title: "定理 2s²: slack = −2 ⟹ M = 2s²（全称・初等証明）— 境界キル（C∩∂bbox = コーナー対・点分母キル）+ 窓数え上げ（内部点 = 3）+ 軸鏡映 ρ の作用（不動点ちょうど 1 個）+ 不動点での円方程式 (q0x*−w0x)² = M/2。K2606 系A2 の機械観測「M = 2·奇²」の定理化。系: v₂(M) 奇・M の奇数部分は完全平方・ncut5 ≤ √(2M)/q0+1・(1+i)/2 縮約像の M は平方数。構造検証 56/56（奇数q0 40 + 偶数q0 16・全列挙）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- first-appearance
aliases:
- Theorem 2s^2 (proved, universal): for every primitive class C with >=5 points, any q0 >= 3: slack(C) = -2 implies M = 2*s^2 with s = |q0*x* - w0x| in Z, where p* = (x*, y*) is the unique fixed point of the axis reflection (constructed in the proof). Proof chain: (1) Lemma SQ of K3271: a span-argmin 5-subset S* has a square t x t bbox with a corner pair, v-sat {SW,NE} or u-sat {NW,SE}; the center lies on the perpendicular bisector of the corner chord, i.e. on the axis x+y = c (v-sat, c = x0+y0+t) or x-y = c' (u-sat, c' = x0-y0). (2) Boundary kill: C ^ boundary(bbox) = exactly the corner pair; any other boundary point shares a horizontal or vertical chord with SW or NE, forcing 2cx in Z or 2cy in Z, and the axis condition (cx+cy in Z resp. cx-cy in Z) then bounds BOTH reduced coordinate denominators by 2, so the point-denominator is <= 2 < q0, contradicting primitivity via K2606's key lemma (primitive iff point-denominator = q0). (3) Window counting: |C ^ interior(bbox)| = 3 exactly; >= 3 because the 3 non-corner points of S* lie in the closed bbox, on the circle, and not on the boundary; <= 3 because 4 interior points together with SW would form a 5-subset with span <= t-1 < span*, contradicting minimality. (4) The axis reflection rho (v-sat: rho(x,y) = (c-y, c-x); u-sat: rho(x,y) = (y+c', x-c')) preserves both the circle (center on the axis) and Z^2 (c, c' integers), hence preserves C = circle ^ Z^2 (K2543 identification); it swaps the corner pair and permutes the 3 interior points; a permutation of order 2 of 3 points with at most one fixed point (two fixed points force the center to be the chord midpoint, 2cx and 2cy in Z, killed as in (2)) must be exactly one fixed point + one transposition. So p* exists and is unique. (5) Circle equation at p*: v-sat: x*+y* = c = cx+cy gives y*-cy = -(x*-cx), so R^2 = 2(x*-cx)^2 = M/q0^2, i.e. (q0*x*-w0x)^2 = M/2; u-sat: x*-y* = c' = cx-cy gives y*-cy = x*-cx, same conclusion. Hence M = 2*s^2. QED
- Corollary (factorization): M = 2*s^2 means v2(M) is odd and the odd part of M is a perfect square; all 56 known slack=-2 classes have exactly this form (e.g. 84050 = 2*205^2 = 2*5^2*41^2, 3447938 = 2*1313^2 = 2*13^2*101^2). K2606's A-odd branch conclusion "M = 2 mod 4" corresponds to s odd
- Corollary (odd M): slack = -2 is impossible for odd M (alternative proof of K2606 Corollary A1, independent of the tau parametrization of Theorem A)
- Corollary (span bound): the corner pair gives a+b = -q0*t for a = q0*x0-w0x, b = q0*y0-w0y with a^2+b^2 = 2s^2 >= (a+b)^2/2 = (q0*t)^2/2, hence t <= 2s/q0 and ncut5 = t+1 <= sqrt(2M)/q0 + 1: a universal upper bound on how early slack=-2 classes can appear at a given q0
- Corollary (reduction): under the (1+i)/2-reduction of K2563's TWO lemma, a slack=-2 class (M = 2s^2) reduces to M/2 = s^2, a perfect square
- structural corollary (machine-confirmed 56/56): every slack=-2 class has exactly 6 points in the closed span-argmin bbox: the corner pair on the boundary, and 3 interior points splitting as exactly 1 axis-fixed point + 1 rho-pair; the span-argmin 5-subset is unique; v-sat and u-sat classes come in y-flip pairs with the fixed point on x+y = const resp. x-y = const (data: v-sat p* = (k, -k+1)-shaped, u-sat p* on the diagonal x = y)
- machine verification: verify_2s2_structure.js rebuilds every class from (M, q0, w0) and checks the FULL structural chain by exhaustive C(size,5) enumeration: 40/40 odd-q0 classes (1705z even census l4viol) + 16/16 even-q0 classes (rebuilt from K2606's published case-3 M values 84050, 638450, 791282, 949442 at q0 in {4,6}, rediscovering exactly the published 16) = 56/56 ALL PASS: square bbox, corner-pair-only boundary, interior = 3, rho preserves C, exactly one fixed point in all of C, axis identity (q0*x*-w0x)^2 = M/2, M = 2s^2; deterministic
relations:
- type: proves
  target: K3271
  note: 同項の予想 2s²（slack = −2 ⟹ M = 2s²・56/56 有限支持）を全称定理として解決。証明は同項の補題 SQ を入口とし、K2563 の L4 機構の q0 非依存部分（境界キル・窓数え上げ・不動点存在）を再利用して、そこから τ 機構を経ずに鋭い恒等式 (q0x*−w0x)² = M/2 を直接抽出する
- type: related
  target: K2606
  note: 同項の系A2（16 類の「M = 2·奇²」は機械観測）を定理に昇格。系A1（奇数 M でケース3不可能）の別証明を与える。本定理は定理A の τ パラメータ化に依存せず、キー補題（原始性 ⟺ 点分母 = q0）のみを使用
- type: related
  target: K2563
  note: L4 証明の「唯一のタイトケース」機構（境界キル・|INT|=3 窓数え上げ・軸不動点 p* 存在）と同じ道具立て。K2563 はそこから τ = A/B 経由で M の偶奇（2進殺し）のみを取り出したが、本定理は p* での円方程式から M = 2s² という鋭い形を直接得る。L4（奇数 q0・奇数 M）は影響なし
- type: depends_on
  target: K2543
  note: 類 = 円∩Z² の同一視（同項で 126,332 類機械検証）を ρ(C) = C の導出に使用
artifacts:
- path: research/experiments/slack-symmetry-ext-1705z-20261225/scripts/verify_2s2_structure.js
  role: verifier
  note: 56 slack=-2 類の全構造鎖検証（全列挙・境界キル・窓数え上げ・ρ 不変・不動点・軸恒等式・2s²）56/56 PASS・決定的
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/2s2-structure.jsonl
  role: data
  note: 56 類の構造検証レコード（satType・s・p*・checks）
- path: research/experiments/slack-symmetry-ext-1705z-20261225/outputs/census-even-summary.json
  role: data
  note: l4viol 40 類（奇数q0 側入力）
scope: 定理は初等証明で全称（全原始類・全 q0 ≥ 3・≥5 点）。機械検証は全既知 −2 類（56 類）での構造鎖の確認であり、定理の真理性は証明による（機械検証は独立確認）。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: universal_elementary_proof_boundary_kill_point_denominator_window_counting_interior3_axis_reflection_unique_fixed_point_circle_equation_identity_q0x_minus_w0x_squared_equals_M_over_2_machine_verified_56_of_56_full_enumeration_all_known_neg2_classes_40_odd_q0_plus_16_even_q0_published_M_values_rediscovered_exactly_deterministic_sharpens_K2606_corollary_A2_observation_to_theorem_alternative_proof_of_corollary_A1
---

# 定理 2s²: slack = −2 ⟹ M = 2s²

## 主定理

**原始類 C（≥5 点・q0 ≥ 3）において slack(C) = −2 ならば
M = 2s²（s ∈ Z）。**

K2606 が 16 類で機械観測した「M = 2·奇²」と、K3271 が 56/56 で
支持した予想 2s² が、全称定理として確定した。

## 証明

記法: ncut5 = span*+1（span* = 5 点部分集合の最小
max(x-range, y-range)）、ndiagMin = 5 点部分集合の最小
max(u-range, v-range)（u = x−y・v = x+y）、
slack = 2ncut5−4−ndiagMin。類は C = 円∩Z²（K2543）。

**ステップ 1（ケース3署名・K3271 補題 SQ）**:
slack = −2 ⟹ ndiagMin = 2span*。任意の span-argmin S* で
nd(S*) ≥ 2span* かつ nd(S*) ≤ W+H ≤ 2span* より等号:
W = H = t（正方形）かつ nd(S*) = W+H、すなわち
{SW, NE} ⊆ S*（v 飽和）または {NW, SE} ⊆ S*（u 飽和）。
コーナー対の弦の垂直二等分線上に中心があるので、中心は軸
x+y = c（v 飽和・c = x₀+y₀+t）または x−y = c'（u 飽和・
c' = x₀−y₀）上にある。

**ステップ 2（境界キル）**: C ∩ ∂bbox はコーナー対ちょうど。
∂bbox 上に他の点 p ∈ C があれば、p はコーナーでない限り
SW または NE と水平・垂直な弦をなす（p が NW/SE なら
SW/NE との垂直・水平弦）。円の中心はこの弦の垂直二等分線上:
2cx ∈ Z または 2cy ∈ Z。軸条件 cx+cy ∈ Z（v）または
cx−cy ∈ Z（u）から、もう一方の座標も既約分母 ≤ 2。よって
中心の点分母 ≤ 2 < q0。K2606 のキー補題（原始性 ⟺ 点分母 = q0）
に矛盾。

**ステップ 3（窓数え上げ）**: |C ∩ int(bbox)| = 3。
(≥3) S* の SW/NE 以外の 3 点は閉 bbox 内・円上・境界外
（ステップ 2）なので内部点。(≤3) 内部点が 4 点あれば、
それらと SW の 5 点部分集合の span は ≤ t−1 < span* で
最小性に矛盾。

**ステップ 4（軸鏡映の作用）**: ρ を軸鏡映
（v: ρ(x,y) = (c−y, c−x)・u: ρ(x,y) = (y+c', x−c')）と
すると、ρ は円（中心が軸上）と Z²（c, c' ∈ Z）を保ち、
C = 円∩Z² から ρ(C) = C。ρ はコーナー対を入れ替え、
内部 3 点を置換する。ρ の不動点は軸上の円の点で、2 個あれば
中心 = 弦の中点となり 2cx, 2cy ∈ Z でステップ 2 と同じキル。
よって不動点は高々 1 個。3 点の位数 2 の置換で不動点 ≤ 1
のものは「1 不動点 + 1 互換」しかない。**軸上の不動点 p* が
ちょうど 1 個存在する。**

**ステップ 5（円方程式）**: v 飽和: x*+y* = c = cx+cy より
y*−cy = −(x*−cx)。よって
R² = (x*−cx)² + (y*−cy)² = 2(x*−cx)²。
u 飽和: x*−y* = c' = cx−cy より y*−cy = x*−cx で同じ。
R² = M/q0² を代入すると
**(q0x* − w0x)² = M/2**。左辺は整数の平方なので
M = 2s²（s = |q0x*−w0x| ∈ Z）。∎

## 系

- **因数分解**: v₂(M) は奇数・M の奇数部分は完全平方
  （例: 84050 = 2·5²·41²・3447938 = 2·13²·101²）。
  K2606 の A-odd 分枝「M ≡ 2 mod 4」は s 奇数の場合に対応。
- **奇数 M**: slack = −2 は不可能（K2606 系A1 の別証明・
  τ パラメータ化に依存しない）。
- **スパン上界**: コーナー対の座標 a = q0x₀−w0x・b = q0y₀−w0y は
  a+b = −q0t・a²+b² = 2s² ≥ (a+b)²/2 = (q0t)²/2 を満たすので
  t ≤ 2s/q0、すなわち **ncut5 ≤ √(2M)/q0 + 1**（−2 類の
  early-appearance 上限）。
- **縮約**: (1+i)/2 縮約（K2563 TWO）で M = 2s² ⟹ M/2 = s²
  は完全平方。−2 類の縮約像の M は平方数。
- **6 点構造**: 閉 bbox 内の類点はちょうど 6 個
  （コーナー対 + 不動点 + ρ 対）。span-argmin は一意。
  v/u 飽和は y-flip 対（データでは v 飽和の p* は
  (k, −k+1) 形・u 飽和の p* は対角線 x = y 上）。

## 機械検証（独立確認）

verify_2s2_structure.js が全既知 −2 類（56 類）で証明の各
ステップの結論を全列挙で検証:

- 40 類: 1705z 偶数センサスの l4viol（奇数 q0 ∈ {3,5,7}）
- 16 類: K2606 出版のケース3 M 値（84050・638450・791282・949442）
  を偶数 q0 ∈ {4..12} で再走査し、slack = −2 の類を再発見
  （ちょうど出版の 16 類・q0 ∈ {4,6}・各 4 共役と一致）

全 56 類で: 正方形 bbox ✓・コーナー対のみの境界 ✓・内部 3 点 ✓・
ρ(C) = C ✓・全体で不動点 1 個 ✓・軸恒等式 (q0x*−w0x)² = M/2 ✓・
M = 2s² ✓。決定的（再実行で byte-identical）。

## 影響

- **K3271 の予想 2s² が解決**（同項を更新）。
- **K2606 の系A2 が定理に**。系A1 に独立な別証明。
- **K2563 への回収**: L4 機構の「タイトケース」解析から
  τ を経由せず直接得られる帰結があり、偶数 M 側では
  それが M = 2s² という強い形になる。奇数側 L4 は無傷。
- 偶数側二分法レーンへの接続: −2 類の縮約像は M = 平方数
  （上界 ncut5 ≤ √(2M)/q0+1 と合わせて、−2 類が
  witness になり得る範囲を強く制限する）。

## エピステミック状態

定理は初等証明で全称（全原始類・全 q0 ≥ 3）。機械検証は
独立確認（全既知 −2 類で構造鎖の各結論を確認）。11×11 空盤は
UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
（repo checkout なし・慣例開示）。
