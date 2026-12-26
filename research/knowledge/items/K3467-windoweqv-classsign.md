---
id: K3467
title: "WINDOW-EQV + CLASS-SIGN-SQ: window=order（全j・双方向）・Y3-CLOSEDの一般j化・クラスの2-ray符号特徴付け"
kind: theorem
status: proved
topics:
  - family-equation
  - window-order
  - class-structure
  - divisor-theory
  - ladder
aliases:
  - WINDOW-EQV
  - Y3-CLOSED-ALLJ
  - CLASS-SIGN-SQ
  - KDIV-AUTO-J
  - RAY-DECOMP
relations:
  - depends_on K3461
  - depends_on K3463
  - depends_on K3464
  - depends_on K3466
  - sharpens K3466 unres class-excess
artifacts:
  - research/experiments/windoweqv-1251z-20261226/
scope:
  j: all (proof), 1..12 (machine)
  hMax: 400 (family-j machine), 999 (class machine)
evidence:
  - type: hand-proof
    claims: [WINDOW-EQV, KDIV-AUTO-J, MN-AUTO-J, Y3-CLOSED-ALLJ, CLASS-SIGN-SQ, A3-NEG]
  - type: full-enumeration
    tool: window-eqv-verify.js (j<=12, h<=400: 9745 solutions k>=5, biconditional violations 0)
    claims: [WINDOW-EQV]
  - type: full-enumeration
    tool: y3closed-window-check.js (j<=12, h in 4..400: 4828 parity solutions incl. 739 out-of-window, core violations 0)
    claims: [Y3-CLOSED-ALLJ]
  - type: full-enumeration
    tool: class-sign-verify.js (h≡3 mod 4, h<=999: 992 candidates, 3133 good pairs, class<->constant-sign mismatch 0)
    claims: [CLASS-SIGN-SQ]
---

# WINDOW-EQV + CLASS-SIGN-SQ

## 記号（K3461/K3466 と共通）

族 j: k = jh+1, R = 2k²−2k+1, N = kR。解は N の除数分割 F ≤ G・
F ≡ G ≡ k (mod j)・t = (F−k)/j ≥ 1・b = (G−k)/j ≥ 1。
A1 = tb+h², q0 = 2h, kx = A1 mod 2h, U = (t+h)(b+h),
m = tb/k, n = 2kh², disc = U²−8h²·tb, s = √disc ≥ 0,
y1 = (b−t)/2, y2 = (t+b)/2（parity 解: t ≡ b mod 2）,
A2 = A1−2h², A3 = A1−2kh²。Family A（j=1）の pre-ladder 候補は
K3463/K3466 と同一（window → parity → A1-odd → primitivity → kdiv → mn）。

## 定理 1: WINDOW-EQV（全称・証明済み・k ≥ 5、すなわち jh ≥ 4）

**F ≥ 2k ⟺ b < kh ⟺ t+b < kh。** window 条件は order 条件そのものである。

補題: F = 2k も F = 2k−1 も N の除数にならない。
- 2k | kR ⟺ 2 | R。k(k−1) は偶数なので R = 2k²−2k+1 は奇数。よって F ≠ 2k。
- gcd(2k−1, k) = 1（公約数は 2k−1−2k = −1 を割る）。2k−1 | N なら 2k−1 | R。
  R − k(2k−1) = 1−k なので 2k−1 | R ⟺ 2k−1 | k−1。k ≥ 2 で 0 < k−1 < 2k−1
  なので不可能。よって F ≠ 2k−1。

(i) の証明: jkh = jh(jh+1) = (k−1)k = k²−k なので
b < kh ⟺ G < k + jkh = k²。
(⟸) F ≥ 2k ⟹ G = N/F ≤ R/2 = k²−k+½ < k²。
(⟹) b < kh ⟹ G ≤ k²−1 ⟹ F = N/G ≥ kR/(k²−1)。
kR − (2k−2)(k²−1) = 3k−2 > 0 より F > 2k−2、すなわち F ≥ 2k−1。
F < 2k なら F = 2k−1 となり補題に矛盾。∎

(ii) の証明: t+b < kh ⟺ F+G < 2k+jkh = k²+k。
f(x) = x+N/x は (0, √N] で狭義減少（f′ = 1−N/x² < 0）。
F ≤ G より F ≤ √N。
(⟸) F ≥ 2k・F ≠ 2k より F ≥ 2k+1。F+G = f(F) ≤ f(2k+1)。
kR/(2k+1) < k²−k−1 ⟺ kR < (2k+1)(k²−k−1) = 2k³−k²−3k−1
⟺ k²−4k−1 > 0 ⟺ k ≥ 5（k=5 で 4 > 0・k=4 で −1 < 0）。
よって F+G < 2k+1+k²−k−1 = k²+k。∎
(⟹) F < 2k ⟹ F ≤ 2k−1 ⟹ F+G = f(F) ≥ f(2k−1)
（2k−1 ≤ √N ⟺ 2k³−6k²+5k−1 ≥ 0、k ≥ 2 で成立）。
kR/(2k−1) ≥ k²−k+1 ⟺ kR ≥ (2k−1)(k²−k+1) = 2k³−3k²+3k−1
⟺ (k−1)² ≥ 0。よって F+G ≥ 2k−1+k²−k+1 = k²+k ⟹ t+b ≥ kh。∎

境界 k = 4（jh = 3）: (j,h) = (1,3), (3,1) の window 内解は t+b ≥ kh
（k²−4k−1 < 0）。機械検証でも j ≤ 12, h ≤ 400 の k < 5 の解はちょうど
この 2 つ (+1 つの window 外解) で定理の境界どおり。

**意義**: pipeline の window フィルタ（F ≥ 2k）は order 条件と同値で、
課しても情報を失わない。K3466 ORDER-AUTO（j=1・片方向）の全 j 双方向化。
前セッションの未解決「j ≥ 2 で order 自動性」を閉じる。

## 定理 2: Y3-CLOSED-ALLJ（全称・証明済み・全 j・window 外も含む）

族 j の parity 解（t ≡ b mod 2）すべてに対し:

(a) **KDIV-AUTO-J**: k | tb は自動。
FG = N ≡ 0 (mod k) より (F−k)(G−k) = FG−k(F+G)+k² ≡ 0 (mod k)。
gcd(j, k) = gcd(j, jh+1) = 1 なので、j² | (F−k)(G−k) でも k | tb。∎

(b) **MN-AUTO-J**: m+n = U（m = tb/k, n = 2kh², U = (t+h)(b+h)）。
族 j の基本関係 (k+jt)(k+jb) = kR を展開すると
j²·tb = k(k−1)(2k−1) − kj(t+b) (∗)。
一方、m+n = U ⟺ k(m+n) = kU ⟺
tb + 2k²h² = k·tb + kh(t+b) + kh² ⟺
(k−1)tb = 2k²h² − kh(t+b) − kh² = kh²(2k−1) − kh(t+b) (∗∗)。
(∗) を j² で割って (k−1) を掛けると
(k−1)tb = k(k−1)²(2k−1)/j² − k(k−1)(t+b)/j。
k−1 = jh より (k−1)²/j² = h²・(k−1)/j = h なので
(k−1)tb = kh²(2k−1) − kh(t+b)、すなわち (∗∗) が成立。∎

(c) **disc 自動平方**: U = m+n なので disc = U² − 8h²·tb = (m+n)² − 4mn
（mn = (tb/k)·2kh² = 2h²·tb）。(m+n)² − 4mn = (n−m)² より
disc = (n−m)²。∎

(d) **y3 閉形式**: y3 = kh − y2 = kh − (t+b)/2 が積分枝と厳密一致。
num± = A1 − h(t+b) ± s = (t−h)(b−h) ± s（s = |n−m|）。
D := 4kh² − h(t+b) − A1 とおくと、(b) から
D − (n−m) = 2kh² − h(t+b) − tb − h² + tb/k = 0（MN 恒等式を代入）。
よって |D| = s で、ある枝の num は
(t−h)(b−h) + D = 4kh² − 2h(t+b) = 4h(kh − y2)。
4h で割り切れる（t+b 偶）ので y3 = kh − y2 は自動積分。∎

(e) **他枝 = A3/(2h)**: もう一方の枝の num は
(t−h)(b−h) − D = 2tb + 2h² − 4kh² = 2A3、
すなわち y3′ = A3/(2h) = (A1−2kh²)/(2h)。積分 ⟺ 2h | A1 ⟺ kx = 0。
primitivity（gcd(A1, 2h) = 1・K3463/K3464）の下では不可能。
K3466 Y3-MINUS-NEVER の一般 j 化。∎

(f) A3 = A1 − 2kh² < A2 = A1 − 2h²（k > 1 で自明）。

K3466 の Y3-AUTO/THIRD-REP/Y3-MINUS-NEVER（j=1・h ≡ 3 mod 4 帯）は
h ≡ 3 mod 4 や帯の構造を使わない本定理の特別な場合になっている
（K3466 の証明は本定理と独立で、mod 4 計算による）。

## 定理 3: CLASS-SIGN-SQ（全称・証明済み・Family A・j=1 帯）

good pair (o, y): o 奇 ≥ 1, y ≥ 1, o² + (2hy)² = M = (t²+h²)(b²+h²)。
primitivity: gcd(A1, 2h) = 1（K3463/K3464）。

(a) **good-pair 合同**: すべての good pair で o² ≡ A1² (mod 4h²)。
o² = M − 4h²y² ≡ M (mod 4h²)・A1² = M − 4h²y1² ≡ M (mod 4h²)
（Z1 = (t+hi)(b−hi), A1² + (2hy1)² = M）。∎

(b) **符号 well-defined**: 各奇素数 p^a ∥ h に対し o ≡ ε_p·A1 (mod p^{2a})
の ε_p ∈ {±1} が一意に定まる。(a) より (o−A1)(o+A1) ≡ 0 (mod p^{2a})。
p ∤ 2A1（primitivity）なので p が割れるのは高々一方で、その因子の
p 付値は ≥ 2a。両方の符号が成り立つなら 2A1 ≡ 0 (mod p)で矛盾。∎

(c) **主定理**: inClass（o ≡ ±kx mod 2h）⟺ ε_p がすべての p で一致、
すなわち **class = {o ≡ +A1 (mod h²)} ∪ {o ≡ −A1 (mod h²)}（2 つの ray）**。
(⟸) ε 一定なら o ≡ εA1 (mod p^{2a}) ∀p、h 奇より h² = ∏p^{2a} で
o ≡ εA1 (mod h²) ⟹ o ≡ εA1 (mod h)。o, A1 は奇なので o − εA1 は偶、
よって 2h | o − εA1 ⟹ o ≡ εkx (mod 2h)。
(⟹) o ≡ δkx (mod 2h) ⟹ o ≡ δA1 (mod p^a) ∀p ⟹ ε_p = δ ∀p。∎

(d) **標準 3 要素の ray**: Z1 = (A1, y1) と Z2 = (A1−2h², y2) は +ray
（A1 − 2h² ≡ A1 mod h²）。Z3 = (|A3|, y3) は −ray。

(e) **A3-NEG（全称・証明済み・j=1）**: A3 < 0、すなわち |A3| = 2kh² − A1
≡ −A1 (mod h²)。AM–GM で F+G ≥ 2√N より
tb = N − A(F+G) + A² ≤ (√N − A)²（j=1, A = k = h+1）。
A1 = tb+h² ≤ (√N−A)² + h² = 2h³+6h²+5h+2 − 2(h+1)√N < 2(h+1)h² = 2kh²
（最後は (4h²+5h+2)² < 4(h+1)³(2h²+2h+1) ⟺ 8h⁵+16h⁴+12h³+3h² > 0）。∎
window を仮けずじも成立（任意の除数分割で A3 < 0）。

(f) **系**: h が素数なら符号ベクトルは 1 成分で常に定数 ⟹
**クラス = good pair 全体（nGP = inClass）**。
h ≤ 999 の ngp ≠ inClass 85 例はすべて合成数 h（機械検証）。
前セッションの「クラス外 good pair の存在」（class-closure 法則の反例）
はこの定理で完全に説明される: クラス外 = 混合符号 pair であり、
h 素数では起こり得ない。

(g) **K3466 残課題の尖鋭化**: クラス過剰（inClass > 3）の除数論的特徴付けは
「**ray 過剰**: +ray が {Z1, Z2} 以外、−ray が {Z3} 以外の good pair を
持つ条件」に還元された。h ≤ 999 の 50 失敗（53 過剰要素）の内訳は
+ray 24・−ray 29（機械検証）。ray 内 p^{2a} レベル混合のクラス要素は 0。

## Z4 プロファイル（否定結果・有限観察）

53 個の過剰要素 Z4 のガウス素因数プロファイル a(Z4) について、
a4 = a1+a3−a2 / a2+a3−a1 / a1+a2−a3 / a3+a4 ≡ a1 (mod 2) /
a3+a4 ≡ a2 (mod 2) の全仮説が 53 個中 51 個で不成立
（前セッションに観測した h=223, t=3546 での XOR 一致は偶然）。
Z4 は符号ベクトルでは Z1/Z2/Z3 と区別できない（全て定数符号）。
ray 過剰の発生条件は未解決（次課題）。

## 機械検証（research/experiments/windoweqv-1251z-20261226/）

- **windoweqv-12-400.json**: j ≤ 12, 1 ≤ h ≤ 400 の族 j 全解 9748
  （parity 4832）。k ≥ 5 の 9745 解すべて（parity フィルタなし・
  window 内外両方）で双条件 (i)(ii) が完全一致（violB = violTB = 0）。
  k < 5 の 3 解は境界どおり。
- **y3closed-12-400.json**: j ≤ 12, 4 ≤ h ≤ 400 の parity 解 4828
  （window 内 4089・外 739）で core 違反 0
  （kdiv・MN・disc-square・y3 閉形式・他枝 = A3/2h）・
  window 内 order 違反 0。window 外 739 解は全例 b ≥ kh（WINDOW-EQV (i)）。
- **classsign-999.json**: h ≡ 3 mod 4, h ≤ 999 の pre-ladder 候補 992・
  good pair 3133（クラス要素 3029・クラス外 104）。
  good-pair 合同違反 0・符号未定義 0・
  **inClass ⟺ 定数符号の不一致 0（3133/3133）**・
  クラス外 104 pair は全て混合符号。
  セクター: Z1: 992, Z2: 992, Z3: 992（A3 < 0 全例）, Z4+: 24, Z4−: 29,
  p^{2a} 混合クラス要素 0。
- **survey999.json**: ladder-reduce-survey（K3466 の h ≤ 9999 全数検証の
  h ≤ 999 での独立再現・検証器は独立実装）。
  992 候補・witness 942・失敗 50（全て classSize: inClass 4:48, 5:1
  (h=543, t=1042, b=202096), 6:1 (h=127, t=1824, b=2004)）・
  wit⟺inClass=3 不一致 0・y3/order/A3/disc 違反 0。
  ngp ≠ inClass 85 例（witness 80・fail 5）・ngp 分布 3:862, 4:110, 5:13, 6:7。

## スコープと注意

- 定理 1・2・3 は**全称・初等証明付き**（本文）。機械検証は証明の転写ミスに
  対する独立検証であり、有限計算を全称の根拠にはしていない。
- Z4 プロファイル仮説の不成立は h ≤ 999 の有限観察。
- ray 過剰の特徴付けは未解決。多重度の非有界性（K3452 未解決 2）への
  接続が期待される。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。
