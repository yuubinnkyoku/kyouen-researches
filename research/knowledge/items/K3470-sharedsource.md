---
id: K3470
title: "SHARED-SOURCE: Q|M の付値三分法 (Q-DIV-M)・R ≥ 2R(Q)・shared 素数の Q/W 起源分類・R(Q) ≥ 3・M = Q·q² 排除 (NO-QQ)・r₁r₂ ≥ 4 (Q-PARAM)・R ≥ 4R(Q) 有限法則と危険ケース完全分類・shared-split R ≥ 16 問題の構造的還元"
kind: theorem
status: proved
topics:
  - family-equation
  - divisor-theory
  - gaussian-integers
  - class-structure
  - ladder
aliases:
  - Q-DIV-M
  - BAND-EQ
  - R-GE-2RQ
  - RQ-GE-3
  - SHARED-SOURCE
  - EXACT-ONE-OF
  - W-COROLLARY
  - Q-PARAM
  - NO-QQ
  - R12-GE-4
  - R-GE-4RQ-REDUCTION
  - R-GE-4RQ-FINITE
relations:
  - depends_on K3466
  - depends_on K3467
  - depends_on K3469
  - partially_answers K3469 unres shared-split-R16
  - answers K3469 unres r1r2-ge-4
  - updated_by K3473
artifacts:
  - research/experiments/sharedsource-1545z-20261226/
scope:
  h: all (proof), 3..299999 (machine)
  j: 1 (proof and machine)
evidence:
  - type: hand-proof
    claims: [BAND-EQ, Q-DIV-M, R-GE-2RQ, RQ-GE-3, SHARED-SOURCE, EXACT-ONE-OF, W-COROLLARY]
  - type: full-enumeration
    tool: sharedsource-check.js (h≡3 mod 4, h<=99999: 312176 candidates, violations 0 for Q|M, per-prime v_p(M)>=v_p(Q), generic-split exactness (mid-phi boost 0), p|u/p|v biconditionals, band equation, R>=R(Q), R>=2R(Q), W-coro R>=3R(Q), SHARED-SOURCE with t±b dichotomy, W-source=>t-b, NO-INERT recheck; candidate/fail/shared counts 312176/897/93089 identical to the K3469 census — independent cross-verification)
    claims: [Q-DIV-M machine check, R-GE-2RQ machine check, SHARED-SOURCE machine check]
  - type: full-enumeration
    tool: sharedsource-check.js (finite laws h<=99999: R>=4R(Q) in 312176/312176, sharp at h=15 (non-shared, R=16=4*RQ) and h=119 (shared, R=20=4*RQ); R=2R(Q) 0 cases; v=b^2+h^2 always has a prime outside Q (0 exceptions); u=t^2+h^2 Q-smooth in 8 cases only; boosts only at phi-edges; R(Q)=2 in 0 candidates (RQ-GE-3), R(Q)=3 in 1 candidate (h=4059, Q=p^2, R=192); shared-split source anatomy: prime sources Q 83221 / W 17829, dichotomy Q-t+b 54765 / Q-t-b 28456 / Q-both 0 / W-t-b 17829, min shared R=20 (h=119, g=169), min shared R(Q)=3, W-source min R=48 (h=67))
    claims: [R-GE-4RQ-FINITE, V-NEW finite law, source anatomy]
  - type: hand-proof
    claims: [Q-PARAM, NO-QQ, R12-GE-4, R-GE-4RQ-REDUCTION]
  - type: full-enumeration
    tool: qparam-check.js (h≡3 mod 4, h<=99999: 312176 candidates, violations 0 for F=cd with c|k, d|Q, gcd(c,d)=1, u=d*q0, v=(Q/d)*q1, M=Q*q0*q1, q0>=2, q1>=2, q0!=d, q1!=Q/d; q0=q1 in 0 candidates (NO-QQ machine check); q0 Q-smooth in 8 (identical to the uNew1 census — cross-verification), all with c=2; q1 Q-smooth in 0 (v-new recheck, independent implementation); danger classes D1/D2u/D2v/D3x02/D3x11 all 0; min q0=89, min q1=169)
    claims: [Q-PARAM machine check, NO-QQ machine check, R12-GE-4 machine check, danger-class census]
  - type: full-enumeration
    tool: qparam-eq.js (all divisors F of N with F>k, window conditions NOT applied, h≡3 mod 4, h<=99999, 25000 bands: the Diophantine equation q0=q1 has exactly 1 solution, h=3, F=10, c=2, d=5, q0=q1=9 — the trivial family c²=k=4, d²=Q=25 with F²=N, excluded by the window F²<N and gcd(F−1,h)>1)
    claims: [q0=q1 divisor-space census]
  - type: full-enumeration
    tool: qparam-check.js extension (h=100003..299999, 834679 candidates: identities violations 0, q0=q1 0, q1 Q-smooth 0 (v-new), danger classes D1/D2u/D2v/D3x02/D3x11 all 0, r0=r1 0; combined with the proven reduction theorem 8 this extends R>=4R(Q) to h<=299999, 1146855 candidates; qparam-eq.js 100003..299999: q0=q1 still only the h=3 trivial family, 50000 bands)
    claims: [R-GE-4RQ extension to h<=299999 via reduction, V-NEW extension, NO-QQ extension]
---

# SHARED-SOURCE: Q の整除構造と shared 素数の起源分類

K3469 未解決 (1)（shared-split での R ≥ 16）に直接攻撃する。
記号は K3469 と共通: k = h+1, N = kQ, Q = 2h²+2h+1 = k²+h²,
F | N, F ≥ 2k, F² < N, 1 ≤ v₂(F) ≤ v₂(k)−1, gcd(F−1,h) = 1,
G = N/F, t = F−k, b = G−k, u = t²+h², v = b²+h², M = uv,
g = gcd(u,v), R(M) := ∏_{p≡1(4), p^e∥M}(e+1), r₁ = R(u), r₂ = R(v)。
h ≡ 3 mod 4（帯）。K3469 補題 0（NO-INERT）より M の素因数は
すべて ≡ 1 (mod 4)。

## 補題 1: BAND-EQ（全称・証明済み）

**tb + k(t+b) = kh(2h+1)。**

### 証明

(F−k)(G−k) + k(F−k+G−k) = FG − k² = N − k² = k(Q−k)。
Q−k = 2k²−3k+1 = (2k−1)(k−1) = (2h+1)h。∎

## 定理 1: Q-DIV-M（全称・証明済み）

**Q | M。** さらに各 p | Q（e := v_p(Q), φ := v_p(F) ∈ [0, e]、
v_p(G) = e−φ）に対して精密三分法:

- **0 < φ < e（generic）**: v_p(u) = φ, v_p(v) = e−φ, **v_p(M) = e（精確）**。
- **φ = 0**: v_p(v) ≥ e（よって v_p(M) ≥ e）。
- **φ = e**: v_p(u) ≥ e。

また **p | u ⟺ p | F ∨ F ≡ 2k (mod p)**、**p | v ⟺ p | G ∨ G ≡ 2k (mod p)**。

### 証明

u = t²+h² = (F−k)²+h² = **F²−2kF+Q**（k²+h² = Q）、同様に
v = G²−2kG+Q。FG = kQ、gcd(k,Q) = 1（Q = 2hk+1）より p | Q ⟹ p ∤ k、
v_p(F)+v_p(G) = v_p(kQ) = e。

u の 3 項の付値: v_p(F²) = 2φ, v_p(2kF) = φ, v_p(Q) = e。
0 < φ < e なら最小値 φ は一意（φ < 2φ, φ < e）なので v_p(u) = φ。
v 侧: v_p(G²) = 2(e−φ), v_p(2kG) = e−φ, v_p(Q) = e で
0 < e−φ < e（φ > 0）なら v_p(v) = e−φ。このとき v_p(M) = e。
φ = 0 では v_p(G) = e なので v の 3 項の付値は (2e, e, e)、
最小値は e 以上なので v_p(v) ≥ e。φ = e は対称（u 側）。
以上より v_p(M) ≥ e ∀p | Q、すなわち Q | M。

biconditional: p | Q のもとで u ≡ F(F−2k) (mod p)。∎

### 系 1.1: Q の素因数はすべて ≡ 1 (mod 4)

Q | M と K3469 補題 0（M の素因数はすべて ≡ 1 mod 4）から従う。
したがって **R(Q) = ∏_{p|Q}(v_p(Q)+1)**（p≡3(4) の寄与を気にせず
全素因数でよい）。

### 系 1.2（K3469 データの構造的説明）

h = 15（F = 74, t = 58, b = 88）: Q = 481 = 13·37、u = 3589 = 37·97、
v = 7969 = 13·613。φ₁₃ = 0（13 | G 側）、φ₃₇ ≥ 1（37 | F 側）で
Q の各素数がちょうど u・v に分配される（generic split）。
「p | Q ⟹ p | g」は偽（g = 1）; 正しくは p | u ⟺ p | F ∨ F ≡ 2k。

## 定理 2: R-GE-2RQ（全称・証明済み）

**R(M) ≥ 2·R(Q)。**

### 証明

t > k: t = k ⟺ F = 2k | kQ ⟹ 2 | Q だが Q は奇。よって
u = t²+h² > k²+h² = Q、さらに v > u（b > t）なので
**M/Q = uv/Q > u²/Q > u > Q**。

R(M) = R(Q) · X · B と分解する。ただし
X := ∏_{p | M, p ∤ Q}(v_p(M)+1)（Q 外素数の寄与）、
B := ∏_{p | Q}(v_p(M)+1)/(v_p(Q)+1)（Q 内素数の boost 比、系 1.1 より
全素数が R に数えられる）。

- X ≥ 2 の場合（Q 外素数が存在）: R(M) ≥ 2R(Q)。✓
- X = 1 の場合: M の素因数はすべて Q に含まれ、
  M/Q = ∏_{p|Q} p^{δ_p}（δ_p := v_p(M)−v_p(Q) ≥ 0、Q-DIV-M）。
  M/Q > Q = ∏ p^{e_p} より、すべての δ_p ≤ e_p なら ∏p^{δ_p} ≤ Q で矛盾。
  よって ∃p₀: δ_{p₀} ≥ e_{p₀}+1、このとき boost 比
  (e+δ+1)/(e+1) ≥ (2e+2)/(e+1) = 2。✓ ∎

### 系 2.1

**R(Q) ≥ 8 ⟹ R(M) ≥ 16**（全称）。h ≤ 99999 では 280848/312176
候補（90.0%）がこの条件だけで R ≥ 16 を得る。

## 定理 3: RQ-GE-3（全称・証明済み）

**Q が素数なら、その帯に famBand 候補は存在しない。**
したがって候補が存在する限り **R(Q) ≥ 3**（Q 合成数）。

### 証明

候補 F が存在すると仮定（window 条件のみを使う:
F | N = kQ, F ≥ 2k, F² < N, 1 ≤ v₂(F) ≤ v₂(k)−1）。
k = 2^s·k'（k' 奇数）とおくと s ≥ 2。F = 2^a·m（a = v₂(F) ∈ [1, s−1]、
m 奇数、m | k'Q）。

- F ≥ 2k より m ≥ 2^{s+1−a}·k' ≥ 4k'。
- F² < kQ より 2^{2a}m² < 2^s·k'·Q。
- この 2 式を組み合わせると Q > 2^{s+2}·k'（= 4k）。
- Q 素数なら m | k'Q の約数は m₁·Q^ε（m₁ | k'、ε ∈ {0,1}。
  gcd(k',Q) = 1 より）。m > k' ≥ m₁ なので ε = 1、m = m₁Q。
- すると F² < kQ から 2^{2a}m₁²Q² < 2^s k'Q より
  Q < 2^{s−2a}k'/m₁² ≤ 2^{s−2}k'（a ≥ 1）。
- 2^{s+2}k' < Q < 2^{s−2}k' は矛盾。∎

## 定理 4: SHARED-SOURCE（全称・証明済み）

**p | g = gcd(u,v) とすると p ∤ k, p ∤ h かつ p | (t−b)(t+b)、
p | t+b ⟹ p | Q、p | t−b ⟹ p | Q ∨ p | W**、ただし
**W := 2h²+6h+5 = (h+1)²+(h+2)² = Q + 4k**。
すなわち **g の素因数はすべて Q か W の素因数**。

### 証明

p | u, p | v ⟹ p | u−v = t²−b² = (t−b)(t+b)。

p ∤ h: p | h とすると p | u ⟹ p | t、p | v ⟹ p | b。
t = F−k ≡ F−1 (mod p)（k = h+1 ≡ 1）より p | F−1 で
gcd(F−1,h) = 1 に矛盾。

p ∤ k: p | k とすると h ≡ −1, 2h+1 ≡ −1 (mod p)。帯方程式の
RHS = kh(2h+1) ≡ k ≡ 0、LHS ≡ tb (mod p) より p | t ∨ p | b。
しかし p | u ⟹ t² ≡ −h² ≡ −1 ⟹ t ≢ 0（同様に b ≢ 0）。矛盾。

(i) p | t+b: t ≡ −b より tb ≡ −t² ≡ h²。帯方程式で
h² ≡ kh(2h+1) ⟹ h ≡ k(2h+1) = 2h²+3h+1 ⟹ 2h²+2h+1 = Q ≡ 0 (mod p)。

(ii) p | t−b: t ≡ b ⟹ F = t+k ≡ b+k = G。FG = kQ より F² ≡ kQ。
u ≡ 0 より F²−2kF+Q ≡ 0。差し引くと Q(k+1) ≡ 2kF ⟹
F ≡ Q(k+1)/(2k)（p ∤ 2k）。再び F² ≡ kQ を代入すると
Q(k+1)² ≡ 4k³ (mod p)。ここで恒等式
**Q(k+1)² − 4k³ = h²·W**
（(2k²−2k+1)(k+1)²−4k³ = 2k⁴−2k³−k²+1 = (k−1)²(2k²+2k+1)）より
p | Q のとき完了、p ∤ Q なら p | h²W、p ∤ h より **p | W**。∎

### 系 4.1: EXACT-ONE-OF（全称・証明済み）

**p | g は t+b と t−b のちょうど一方を割る。**
両方割るなら p | 2t, 2b ⟹ p | t, b（p 奇数）⟹ p | u より p | h ⟹
p | gcd(t,h)、K3469 補題 0（gcd(t,h) = 1）に矛盾。

### 系 4.2: W-source ⟹ t−b（全称）

p | g, p ∤ Q のとき p | t+b なら (i) より p | Q で矛盾。
よって p | t−b。

## 定理 5: W-COROLLARY（全称・証明済み）

**shared 素数が Q の外（⟹ W の内）なら v_p(M) ≥ 2 なので
R(M) ≥ 3·R(Q)。**

## 定理 6: Q-PARAM（全称・証明済み）

gcd(k,Q) = 1（Q = 2hk+1）と F | N = kQ より、F は
**F = c·d**（c | k, d | Q, gcd(c,d) = 1; d = F の Q-part、
c = 2^{v₂(F)}·(F の奇数 k'-part)）と一意に書ける。
このとき次の恒等式が成り立つ:

- **u = t²+h² = d·q₀**、q₀ := c²d − 2kc + Q/d
- **v = b²+h² = (Q/d)·q₁**、q₁ := (k²/c²)(Q/d) − 2k²/c + d
- **M = uv = Q·q₀·q₁**
- **q₀ ≥ 2 かつ q₁ ≥ 2**

### 証明

u = F²−2kF+Q = c²d²−2kcd+Q = d(c²d−2kc+Q/d)（d | Q）。
G = kQ/F = (k/c)(Q/d)（c | k, d | Q）より
v = G²−2kG+Q = (Q/d)·((k²/c²)(Q/d) − 2k²/c + d)。
積は d·q₀·(Q/d)·q₁ = Q·q₀·q₁。

q₀ ≥ 2: t > k（定理 2）より u > Q。d | Q（v_p(F) ≤ v_p(FG) = e）
より d ≤ Q < u、よって q₀ = u/d > 1。
q₁ ≥ 2: v > u > Q ≥ Q/d より q₁ = v·d/Q > d ≥ 1。∎

### 系 6.1: r₁ ≥ 4・r₂ ≥ 4（全称・証明済み — K3469 未解決 (2) の解決）

**r₁ = R(u) ≥ 4 かつ r₂ = R(v) ≥ 4。**
（r₁ = 2 ⟺ u 素数、r₁ = 3 ⟺ u = p²。）

### 証明

u = d·q₀ で d ≥ 4（F ≥ 2k、c ≤ k/2 — v₂ window — より
d = F/c ≥ 4）、q₀ ≥ 2。よって u は合成数（r₁ ≠ 2）。
u = p² なら {d, q₀} = {p, p}（d ≥ 4 > 1、q₀ ≥ 2 > 1 で
(1, p²), (p², 1) は除外）⟹ q₀ = d。
q₀ = d ⟺ c²d − 2kc + Q/d = d ⟺ **(c²−1)d² − 2kcd + Q = 0**（d 倍）。
d の二次方程式の判別式は
Δ/4 = k²c² − (c²−1)Q = c²(k²−Q) + Q = **Q − c²h²**。
c ≥ 2（v₂(F) ≥ 1）より c²h² ≥ 4h² > 2h²+2h+1 = Q（h ≥ 2）
⟹ Δ < 0 ⟹ 実解なし ⟹ u ≠ p²。よって r₁ ≥ 4。

v = (Q/d)·q₁ で Q/d ≥ 2（d < Q: F² < N ⟹ c²d² < kQ ⟹
d < √(kQ)/2 < Q）、q₁ ≥ 2 ⟹ v 合成数。v = p² なら
Q/d = q₁ = p（Q/d = p² ⟹ q₁ = 1 は除外）。
q₁ = Q/d ⟺ (k²/c²)(Q/d) − 2k²/c + d = Q/d ⟺
**c²d² − 2k²cd + Q(k²−c²) = 0**（c²d 倍）。判別式は
Δ/4 = k⁴c² − c²Q(k²−c²) = c²(Qc² − k²h²)。
c ≤ k/2 より c²Q ≤ (k²/4)(2h²+2h+1) < k²h²（h ≥ 2）⟹ Δ < 0
⟹ v ≠ p²。よって r₂ ≥ 4。∎

## 定理 7: NO-QQ（全称・証明済み）

**どの素数 q についても M ≠ Q·q²。**
（危険ケース M = Q·q² の完全排除 — 下の還元で唯一の
boost なし・単一新素数ケースだったもの。）

### 証明

M = Q·q² と仮定。定理 6 より M = Q·q₀·q₁、q₀, q₁ ≥ 2 なので
q₀·q₁ = q² ⟹ q₀ = q₁ = q（q 素数）。よって q | u かつ q | v。
u, v 奇（t, b 偶、h 奇）より q は奇素数（q = 2 なら M 奇で矛盾）。

t² ≡ −h² ≡ b² (mod q) ⟹ t ≡ ±b (mod q)。

M の二つの二平方和表示（y₁ = (b−t)/2 ≥ 1, y₂ = (t+b)/2 ≥ 1、
b > t > 0 に注意）:

- **M = A₁² + (2hy₁)²**、A₁ = tb+h²
  （(tb+h²)² + h²(b−t)² = (t²+h²)(b²+h²)）
- **M = B₁² + (2hy₂)²**、B₁ = tb−h²
  （(tb−h²)² + h²(t+b)² = (t²+h²)(b²+h²)）

(i) q | t−b = −2y₁ のとき: q | y₁。q² | M = Qq² かつ
q² | (2hy₁)² より A₁² = M − (2hy₁)² は q² で割り切れる
⟹ q | A₁。A₁ = qA₁', y₁ = qy₁' とおくと
**A₁'² + 4h²y₁'² = Q**。y₁' ≥ 1 なら 4h²y₁'² ≥ 4h² > Q
（h ≥ 2）で矛盾。y₁' = 0 なら y₁ = 0 ⟹ t = b だが
F < G（F² < N = FG）より t < b で矛盾。

(ii) q | t+b = 2y₂ のとき: 同様に q | y₂、q² | B₁² ⟹ q | B₁、
B₁ = qB₁', y₂ = qy₂' として **B₁'² + 4h²y₂'² = Q**。
y₂' ≥ 1 なら同じサイズ矛盾、y₂' = 0 なら t+b = 0 で矛盾
（t, b > 0）。∎

## 定理 8: R-GE-4RQ-REDUCTION（全称・証明済み）

定理 2 の分解 R(M)/R(Q) = X·B（X = Q 外素数積、B = boost 積）
に対し、**R(M) < 4R(Q) なら次のいずれかが成り立つ**:

- **(D1)** X = 1（u, v とも Q-smooth）かつ B < 4
- **(D2)** X = 2（Q 外素数は q ただ一つ、v_q(M) = 1）かつ B < 2。
  このとき q ∈ q₀ xor q₁ で、もう一方は Q-smooth
  （u-smooth 方向か v-smooth 方向のいずれか）。
- **(D3)** X = 3（Q 外素数は q ただ一つ、v_q(M) = 2）かつ B < 4/3。
  (v_q(q₀), v_q(q₁)) ∈ {(2,0), (0,2), (1,1)}。(2,0)/(0,2) は
  もう一方が Q-smooth、(1,1) は q が shared。

**NO-QQ は D3 の (1,1)・B = 1・両 Q-part なしのサブケース
（M = Q·q²）を排除する。** また D1 と D2/D3 の v-smooth 方向は
すべて「v = b²+h² が Q-smooth」を要求するので、v-new 補題
（v は常に Q 外素因数を持つ、有限法則 312176/312176）の
全称化により一挙に排除される。残るのは:

- **(D2u)** u Q-smooth ∧ q₁ の新素数部分が素数 q¹ ∧ B < 2
- **(D3x02)** u Q-smooth ∧ q₁ の新素数部分が q² ∧ B < 4/3
- **(D3x11)** 単一 shared 新素数 q（v_q(M) = 2）∧ B < 4/3

の 3 シナリオ（いずれも h ≤ 99999 で 0 件、下記 census）。

### 証明

X ≥ 4（Q 外素数が 2 個以上、または 1 個で v_q(M) ≥ 3）なら
R(M)/R(Q) = X·B ≥ 4。X ≤ 3 は Q 外素数が q ただ一つで
v_q(M) ∈ {0, 1, 2}。v_q(M) = 0 は X = 1（D1）、
v_q(M) = 1 は X = 2（D2）、v_q(M) = 2 は X = 3（D3）。
q₀·q₁ = M/Q なので v_q(M) = v_q(q₀)+v_q(q₁) であり、
指数の分配として (D2) では (1,0)/(0,1)、(D3) では
(2,0)/(1,1)/(0,2) のみ可能。∎

## 有限法則（h ≤ 99999、312176 候補の全数列挙）

- **R ≥ 4R(Q) everywhere**（違反 0）。sharp: h = 15（非 shared、
  R = 16 = 4·RQ(4)）と h = 119（shared、R = 20 = 4·RQ(5)）で等号。
  R = 2R(Q) は 0 件。
- **v = b²+h² は常に Q 外の素因数を持つ**（312176/312176）。
  u = t²+h² は 8 件のみ Q-smooth（例: h = 127, F = 1066,
  u = 895973 = 13·41³、Q = 32513 = 13·41·61 — boost 型）。
- **boost（v_p(M) > v_p(Q)）は φ = 0 / φ = e 端のみ**（中間 φ の
  boost 0 件 — 定理 1 の generic split の精確性の機械確認）。
  boost 110615 インスタンス（φ=0: 54686, φ=e: 55929）。
- **shared-split 93089 件**（K3469 census と完全一致 — 独立実装の
  相互検証）。素数起源: Q 83221 / W 17829。候補起源: Q 75568 /
  W 14894 / QW 2627。dichotomy: Q-t+b 54765 / Q-t-b 28456 /
  **Q-both 0**（系 4.1 の機械確認）/ W-t-b 17829（系 4.2 の機械確認）。
- **shared-split min R = 20**（h = 119, F = 1014, t = 894, b = 3260,
  g = 169 = 13², Q = 13⁴, u = 13²·4813, v = 13²·62969 — generic
  split φ = 2 で v₁₃(M) = 4 = e、R = 5·2·2 = 20 = 4·RQ）。
  min R(Q) = 3（h = 4059, Q = p², R = 192）。W-source min R = 48
  （h = 67, F = 442, t = 374, b = 1334, RQ = 4）。
- **R(Q) = 2 は 0 件**（定理 3 の機械確認）、**R(Q) = 3 は 1 件のみ**
  （h = 4059）。R(Q) ≥ 4 は 312175/312176。
- **Q-PARAM 恒等式**（qparam-check.js、独立実装）: F = cd
  （c | k, d | Q, gcd(c,d) = 1）・u = d·q₀・v = (Q/d)·q₁・
  M = Q·q₀·q₁・q₀ ≥ 2・q₁ ≥ 2・q₀ ≠ d・q₁ ≠ Q/d:
  **312176 候補すべてで違反 0**（定理 6・系 6.1 の機械確認）。
  min q₀ = 89、min q₁ = 169。
- **q₀ = q₁ は 0 件**（NO-QQ の機械確認）。さらに
  qparam-eq.js で window 条件を外した全約数探索（F | N, F > k、
  25000 帯）でも解は h = 3, F = 10, c = 2, d = 5, q₀ = q₁ = 9 の
  1 件のみ — これは自明族 c² = k = 4, d² = Q = 25（F² = N）で、
  window の F² < N と gcd(F−1,h) = 1 の両方で排除される。
- **q₀ Q-smooth（⟺ u Q-smooth）は 8 件**（uNew1 census と
  完全一致 — 相互検証）。**8 件すべて c = 2**（F = 2d、
  v₂(F) = 1 かつ F の奇数部分がすべて Q に含まれる）。
  q₁ Q-smooth（⟺ v Q-smooth）は **0 件**（v-new の独立実装による
  再確認）。
- **危険クラス D1 / D2u / D2v / D3x02 / D3x11 はすべて 0 件**
  （定理 8 の機械確認）。D3x11 の構造的前提（q₀ と q₁ の
  新素数部分が等しい）自体が 0 件。

## 範囲拡張（h ≤ 299999、1146855 候補・1700Z 追加）

qparam-check.js を 100003–199999（396007 候補）と
200003–299999（438672 候補）に拡張:

- 恒等式違反 0・q₀ = q₁ 0 件・q₁ Q-smooth 0 件・危険クラス
  D1/D2u/D2v/D3x02/D3x11 すべて 0 件・r₀ = r₁ 0 件。
- **定理 8（証明済み還元）と合わせて R ≥ 4R(Q) は h ≤ 299999
  （1146855 候補）に拡大**。h ≤ 99999 は直接 R 計算
  （sharedsource-check.js、ratio min = 4）と census 経由の
  両方で確認済み。拡張分は census 経由（還元定理 + D 条件の
  機械確認）であり、直接 R 計算とは独立の経路である点に注意。
- qparam-eq.js（全約数 q₀ = q₁ 探索）も 100003–299999
  （50000 帯）に拡張: 解は引き続き h = 3 の自明族のみ。
- **u Q-smooth は 13 件に増加**（+h = 148903, 162575, 190511,
  227011, 273383）。
  **「u Q-smooth ⟹ c = 2」は反例が出て廃棄**: h = 162575
  （F = 334408 = 8·41801, c = 8, u = 13²·89²·41801,
  Q = 13·89·1093·41801, B = 4, R = 512 = 32·RQ）。
  13 件すべて r₁（q₁ の新素数部分）合成数 ∨ B ≥ 2 で安全
  （D2u/D3x02 不成立）。境界例: h = 227011 は B = 2 ちょうど
  （r₁ 合成数のため安全）、h = 127 は B = 5/2。
  h = 190511 は u = 5¹¹·525001（単一素数の巨大 boost 型）。
  新規 5 件は直接 R 計算でも検証（ratio = 16, 32, 48, 8, 96、
  すべて ≥ 4）— census 経路の繊細なケースでの直接照合。

## shared-split R ≥ 16 問題の構造的還元

K3469 未解決 (1) は次の 2 つに還元される:

1. **R ≥ 4R(Q) の全称化**（有限法則は h ≤ 99999 で無違反・sharp）。
   R(Q) ≥ 4（312175/312176）と合わせると R ≥ 16。
2. **Q = p² 帯の R ≥ 16**（R ≥ 4R(Q) でも R ≥ 12 どまり。
   観測上 R = 192、h ≤ 99999 で 1 候補のみ）。

R < 4R(Q) となる最小の危険ケースは
**M = Q·q²**（q | W, q ∤ Q, q | t−b, v_q(u) = v_q(v) = 1、
他に Q 外素数なし・boost なし）で、このとき
u = dq, v = (Q/d)q（d | Q, d² < Q < dq）。
このケースの合同系（t ≡ b, t² ≡ −h², 帯方程式 mod q）は
**q | W·Q に帰着し自動的に充足される**（(2h²+4h+1)² + 4(h+1)² =
W·Q という恒等式による）— すなわち W-source shared 素数の
代数そのものであり、初等合同式では排除できない。
**この危険ケースは定理 7 (NO-QQ) により全称的に排除された。**
排除に用いたのはまさに予言通り指数構造（A₁/B₁ 二平方和表示で
q² | A₁²（または B₁²）から A₁'² + 4h²y₁'² = Q を導き、
4h² > Q のサイズ比較で矛盾させる）。

これにより R ≥ 4R(Q) の全称化は定理 8 の 3 シナリオ
（D2u / D3x02 / D3x11）の排除に還元され、うち D2u/D3x02 は
u Q-smooth を、D1・D2v・D3 の (2,0) 側は v Q-smooth を要求する。

## 未解決

1. **R ≥ 4R(Q) の全称証明**（還元の主柱）。定理 8 により
   (i) v-new 補題の全称化（D1・D2v・D3(2,0) を一挙に排除）、
   (ii) D2u/D3x02 の排除（u Q-smooth ⟹ r₁ 合成数 ∨ B ≥ 2、
   13/13 — c = 2 パターンは h = 162575 で反例が出て廃棄）、
   (iii) D3x11 の排除（単一 shared 新素数 q・v_q(M) = 2・
   B < 4/3）、の 3 点に還元。いずれも h ≤ 299999 で 0 件。
   **(iii) の内部構造は K3471（GAUSS-PAIR・D3x11-STRUCTURE）で
   特徴付け済み**: D3x11 は same-side ガウスペアリング
   （π | t+hi ∧ π | b+hi 強制）+ Q-smooth ノルムの α, β
   （α−β = π̄m）という S-unit 型構成に完全還元され、
   cross 構成は全称的に不可能。
2. **Q = p² 帯での R ≥ 16**。→ **K3472（PELL-BAND）で全称還元と有限検証に分解**: p 合成数メンバーは未解決 (1) と同一の還元（COMPOSITE-FLOOR: R(Q) ≥ 5）、p 素数メンバーは**唯一の残り危険形 {q,q'}（q₀, q₁ ともに素数、R = 12 = 4R(Q) ちょうど）の非存在**に純化（{q,q²}/{q,q³} は BAND-KILL で全称排除・帯は R ≥ 4R(Q) の障害でない）、残りは Pell 末尾。h ≤ 10³⁹・26 メンバー・1,419,529 候補で危険形 0・D-class 0・新 p-素数メンバー（h ≈ 9.59×10²¹）を確認。
   **1820Z 更新（K3473）**: メンバー 42（h ≈ 2.10×10⁶³）で {q,q'} 危険形 21 件を初発見（q₀, q₁ とも BPSW 素数、R = 12 = 4R(Q) ちょうど・shared-split）。よって「Q = p² 帯での R ≥ 16」は **PRP 条件付きで反例候補が実在**し、残る問いは R ≥ 4R(Q) 側（R = 12 は 4R(Q) = 12 を満たすため境界不破）と、q₀, q₁ の確定的素数性証明（ECPP）に純化された。
3. **u Q-smooth 13 件の構造**: c ∈ {2×12, 8}。共通構造は
   r₁ 合成数 ∨ B ≥ 2（13/13）。u-smooth の無限性・密度は未解決。
4. （K3469 から継続）失敗 ⟹ R ≥ 32、EXCESS-BEYOND 全称化。
   ~~r₁ ≥ 4 / r₂ ≥ 4~~ は系 6.1 として解決済み。

## スコープと注意

- 補題 1・定理 1–8 は Family A・j=1・h ≡ 3 mod 4 での全称・初等証明付き。
  機械検証（sharedsource-check.js・qparam-check.js）は
  証明の転写ミスに対する独立検証であり、有限計算を全称の根拠にはしていない。
- R ≥ 4R(Q)・v-new・boost 端のみ・Q-both 0 などの有限法則は
  h ≤ 99999 では直接 R 計算（sharedsource-check.js）による。
  h ≤ 299999 への拡張は証明済み還元（定理 8）+ D 条件の
  機械 census（qparam-check.js）による — 有限計算を全称の根拠にはしていない。
  （Q-both 0 と W-source ⟹ t−b は系 4.1/4.2 として全称証明済み。）
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。

