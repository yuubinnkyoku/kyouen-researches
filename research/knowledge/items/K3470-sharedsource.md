---
id: K3470
title: "SHARED-SOURCE: Q|M の付値三分法 (Q-DIV-M)・R ≥ 2R(Q)・shared 素数の Q/W 起源分類・R(Q) ≥ 3・R ≥ 4R(Q) 有限法則・shared-split R ≥ 16 問題の構造的還元"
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
  - R-GE-4RQ-FINITE
relations:
  - depends_on K3466
  - depends_on K3467
  - depends_on K3469
  - partially_answers K3469 unres shared-split-R16
artifacts:
  - research/experiments/sharedsource-1545z-20261226/
scope:
  h: all (proof), 3..99999 (machine)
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
排除には指数構造（v_q(u) = v_q(v) = 1・他に新素数なし・
boost なし・d | Q の割り当て）が必要。

## 未解決

1. **R ≥ 4R(Q) の全称証明**（上記の還元の主柱）。
   v-new 補題（v は常に Q 外素因数を持つ）の全称化が一つの路。
2. **Q = p² 帯での R ≥ 16**。
3. **u の Q-smooth 8 件の構造**（boost 型のみか、無限にあるか）。
4. （K3469 から継続）r₁ ≥ 4、失敗 ⟹ R ≥ 32、EXCESS-BEYOND 全称化。

## スコープと注意

- 補題 1・定理 1–5 は Family A・j=1・h ≡ 3 mod 4 での全称・初等証明付き。
  機械検証（sharedsource-check.js、312176 候補・違反 0）は証明の
  転写ミスに対する独立検証であり、有限計算を全称の根拠にはしていない。
- R ≥ 4R(Q)・v-new・boost 端のみ・Q-both 0 などの有限法則は
  h ≤ 99999 全数による強い有限証拠であって全称ではない
  （ただし Q-both 0 と W-source ⟹ t−b は系 4.1/4.2 として全称証明済み）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
