---
id: K3466
title: "LADDER-CLASS: 幾何ラダーの完全な構造還元（witness ⟺ inClass = 3・Y3-AUTO/Y3-MINUS-NEVER/THIRD-REP/ORDER-AUTO 証明済み・失敗はすべてクラス過剰）"
kind: theorem
status: proved
topics:
  - ladder
  - family-equation
  - class-structure
  - divisor-theory
  - multiplicity-structure
aliases:
  - LADDER-CLASS
  - Y3-AUTO
  - Y3-MINUS-NEVER
  - M-LT-N
  - THIRD-REP
  - ORDER-AUTO
relations:
  - depends_on K3461
  - depends_on K3463
  - depends_on K3464
artifacts:
  - research/experiments/ladder-1500z-20261226/
scope:
  j: 1
  hMax: 9999
  candidates: 19011
evidence:
  - type: hand-proof
    claims: [M-LT-N, Y3-AUTO, Y3-MINUS-NEVER, THIRD-REP, ORDER-AUTO]
  - type: full-enumeration
    tool: ladder-census.js (h≡3 mod 4, h<=9999: 19011 candidates, L1/L2/L3/L4 violations 0; 226 fails all classSize+y3-int, inClass in {4:218,5:7,6:1})
    claims: [LADDER-CLASS]
---

# LADDER-CLASS: 幾何ラダーの構造還元

## 記号（K3461/K3463 と共通）

Family A（j = 1）: A = k = h+1, N = A·Q, Q = 2A²−2A+1。候補は
N の除数分割 F < G・t = F−A, b = G−A。A1 = tb+h², q0 = 2h,
kx = A1 mod 2h, U = (t+h)(b+h), disc = U²−8h²·tb, s = √disc,
m = (U−s)/2, n = (U+s)/2, num± = A1 − h(t+b) ± s,
y3± = num±/4h, y1 = (b−t)/2, y2 = (b+t)/2,
A2 = tb−h², A3 = A1 − 2h(y2+y3)。pre-ladder = window（t > h, b > t）
→ parity（t ≡ b mod 2）→ A1-odd → primitivity（gcd(A1, 2h) = 1）→
kdiv（k | tb）→ mn（m+n = U）通過。

## 定理 1: M-LT-N（全称・証明済み）

**m < n（したがって s = n − m）**。

証明: window より F ≥ 2A・G ≥ F+2 ≥ 2A+2（F, G 偶・G>F）。
tb = AQ − A(F+G) + A² ≤ AQ − A(4A+2) + A² = 2A³−5A²−A。
n = 2Ah² = 2A³−4A²+2A。n − tb ≥ A²+3A > 0。∎

## 定理 2: Y3-AUTO（全称・証明済み）

**num+ ≡ 0 (mod 4h)**。sgn+1 の y3 は pre-ladder 候補では常に整数。

証明: num+ = (t−h)(b−h) + s = tb − h(t+b) + h² + (n − m)。
tb − m = tb − tb/A = h·m より

  num+ = h·W, W = m − (t+b) + h + 2Ah = m − (t+b) + 3h + 2h²。

m = Q − (F+G) + A（tb/A = Q − (F+G) + A・FG = N から直接）で、
Q ≡ 1 (mod 4)・A ≡ 0 (mod 4)（h ≡ 3 mod 4）より
m ≡ 1 − (F+G) (mod 4)。t+b = F+G−2A ≡ F+G (mod 4)。よって

  m − (t+b) ≡ 1 − 2(F+G) ≡ 1 (mod 4)（F+G 偶）。

h ≡ 3 (mod 4) で 3h ≡ 1・2h² ≡ 2 (mod 4) なので
W ≡ 1 + 1 + 2 = 0 (mod 4)。∎

## 定理 3: Y3-MINUS-NEVER（全称・証明済み）

**num− ≢ 0 (mod 4h)**。sgn−1 の y3 は決して整数にならない。

証明: A ≡ 1 (mod h)・gcd(A, h) = 1 より tb/A ≡ tb (mod h)。

  num− = tb + tb/A − h(t+b) + h²(1−2A) ≡ 2tb (mod h)。

primitivity と K3464 定理 A（p | A1 ⟺ p | tb for 奇素数 p | h）より
gcd(tb, h) = 1（h 奇）。h ≥ 3 で h ∤ 2tb。∎

**primitivity の閉形式（K3464）がここで本質的に効く。**

## 定理 4: THIRD-REP（全称・恒等式・証明済み）

**y2 + y3 = kh・A3 = 2hy3 − s・M = A3² + (2hy3)²**。

証明: num+ = A1 − 2hy2 + s（h(t+b) = 2hy2）より
4h(y2+y3) = A1 + 2hy2 + s = U + s = 2n。よって y2+y3 = n/2h = kh。
A3 = A1 − 2h(y2+y3) = A1 − 2h·kh・また A1 = 4hy3 + 2hy2 − s より
A3 = 2hy3 − s。このとき (y2+y3)(A1 − 2hy3) = h·tb が
s = n − m の定義と恒等的に成立し、M = A3² + (2hy3)² が従う。∎

3 番目の表現は常に整数で存在する。ラダーの幾何的内容はこの
恒等式に集約される。

## 定理 5: ORDER-AUTO（全称・証明済み）

sgn+1 の分岐の順序条件はすべて自動:

- **A3 < A2**: A3 = tb − 2h³ − h² < tb − h² = A2。∎
- **y3 ≠ y2**: A3 = A2 ⟺ y2+y3 = h（kh = h で不可能）。
  A3 = −A2 ⟺ tb = h²A → h | tb → primitivity 矛盾。∎
- **y3 > y1**: F ∈ [2A, √N] で F + N/F は単調減少なので
  F+G ≤ 2A + Q/2。よって tb = AQ − A(F+G) + A² ≥ AQ/2 − A²
  = A³ − 2A² + A/2 > (A−1)³ = h³（A ≥ 3）。
  y3 ≤ y1 ⟺ |A3| ≥ A1 ⟺ A3 ≤ −A1 ⟺ tb ≤ h³。∎

## 主定理 6: LADDER-CLASS（有限全数検証・h ≤ 9999）

**verdict（witness）⟺ inClass = 3**。

inClass = M = (t²+h²)(b²+h²) の good 表現（o 奇・o² + (2hy)² = M・
y ≥ 1・ユニットで割った代表）で o ≡ ±kx (mod 2h) の個数。

構造的保証（証明済み）: (A1, y1)・(A2, y2) は常に good かつ in-class
（A2 = A1 − 2h² ≡ A1 ≡ kx (mod 2h)・両者奇・y1, y2 ≥ 1）。
(A3, y3) も in-class（A3 ≡ A1 (mod 2h)）で M = A3² + (2hy3)²
（定理 4）。y3 が y1, y2 と異なれば inClass ≥ 3。

機械検証（ladder-census.js・h ≡ 3 mod 4・h ∈ {3..9999}・2500 帯）:

- **19011 pre-ladder 候補**（witness 18785・FAIL 226）。
- **L3 違反 0**（witness は全例 inClass = 3・FAIL は全例
  inClass ≠ 3）。
- 226 失敗の whyTB 段階は全例「sgn+1 = classSize・sgn−1 = y3-int」。
  y3-int（定理 2 で自動）以外の段階（y3-order・A3<A2・y3<half・
  inertOdd・tooMany・wantSet・D-identity）は**19011 候補中 1 度も
  候補を殺していない**（ORDER-AUTO と整合）。
- 失敗の inClass 分布: **4: 218・5: 7・6: 1**（≥ 7 は不在）。

残余ギャップ: 「inClass = 3 ⟹ witness」の D-identity・y3<half 段階の
自動性は有限全数検証が根拠（紙の証明は今後課題）。inClass ≥ 3 の
構造的保証・want-set 一致・ORDER-AUTO は証明済み。

## 意義と帰結

1. **K3463 MULT-STRUCT-2 の ladderFails の謎が完全還元**:

     mult(h,1) = #{F : (W)(P)(X)} − #{F : inClass(F) ≠ 3}

   「幾何」条件は消え、判定は window → 2-進内部 → primitivity
   （K3464）→ **クラスサイズ = 3**（ガウス整数の類）のみになった。
   h ≤ 399 の 16 失敗はすべてクラス過剰（inClass ∈ {4,6}）。
2. 失敗の大半は inClass = 4（過剰ちょうど 1）。クラス過剰の
   除数論的特徴付けが多重度理論（K3452 未解決 2・非有界性）への
   残る鍵。
3. Family A パイプライン全体（K3461 → K3462 → K3463 → K3464 →
   本 item）で、未解決は「クラス過剰の特徴付け」と
   D-identity/y3<half 段階の紙の証明のみ。

## キット

`research/experiments/ladder-1500z-20261226/`:
ladder-census.js（L1/L2/L3/L4 検証 + 失敗リスト）・
ladder-census-9999.json（summary + 226 失敗）・README・MANIFEST。

## 未解決・次課題

1. クラス過剰（inClass > 3）の除数論的特徴付け。過剰メンバーは
   M = (t²+h²)(b²+h²) のガウス因子のどの組み合わせか。
   inClass = 4 が支配的（218/226）な理由。
2. D-identity・y3<half 段階の自動性の紙の証明（有限検証のみ）。
3. LADDER-CLASS の一般 j 拡張（j > 1・PHASE-2ADIC 許容セル）。
   Y3-MINUS-NEVER の一般 j 版は gcd(tb, odd(h)) = 1（K3464）で
   同型に見えるが未検証。
4. 多重度の非有界性（K3452 未解決 2）: mult(h,1) のExplicit
   計数が inClass 条件まで下りた。クラス過剰の下界制御が鍵。
5. 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
