---
id: K3472
title: "PELL-BAND & BAND-DANGER & BAND-KILL & BAND-GCD-REDUCE: Q=p² 帯の完全代数構造（負 Pell 列挙・BAND-FORCE・shared-split 強制・危険形の 3→1 純化・{q,q²}/{q,q³} 全称排除・共通素数の quartic 局所化・非空虚 104 実例）と h≤10⁴⁵ 全帯検証・新 p-素数メンバー"
kind: theorem
status: proved
topics:
  - family-equation
  - divisor-theory
  - gaussian-integers
  - class-structure
  - ladder
aliases:
  - PELL-BAND
  - BAND-FORCE
  - BAND-GENERIC
  - BAND-SHARED
  - BAND-NEQ
  - BAND-NOP
  - BAND-NOP-GEN
  - BAND-XFLOOR
  - BAND-DANGER
  - BAND-KILL
  - BAND-4RQ
  - COMPOSITE-FLOOR
  - BAND-GCD-REDUCE
  - EXACT-PAIR
  - BAND-GCD-COMPOSITE
  - PELL-K-SPLIT
relations:
  - depends_on K3469
  - depends_on K3470
  - related_to K3471
  - partially_answers K3470 unres 2
  - partially_answers K3469 unres 1
  - answers K3472 unres 4 (1740Z)
  - answers K3472 unres 1 (1820Z, via K3473, PRP条件付き・否定的: {q,q'} は実在する)
  - refutes K3469 unres 1 (1820Z, via K3473, PRP条件付き: shared-split R = 12 < 16)
  - partially_answers K3472 unres 3 (1850Z: 1740Z skip 2 メンバーを d-aware 完全検証・h≤10^45 30/30・末尾 j=31/32 検証)
artifacts:
  - research/experiments/pellband-1650z-20261226/
  - research/experiments/pellband-daware-1850z-20261226/
scope:
  h: all (proof), 3..1.6e57 (machine; 30/30 members h<=1e45 fully verified as of 1850Z — 28 generic + 2 d-aware — plus tail j=31..38,42 d-aware; j=39 partial, j=40/43/44/45 factored pending census)
  j: 1 (proof and machine)
evidence:
  - type: hand-proof
    claims: [PELL-BAND, BAND-FORCE, BAND-GENERIC, BAND-SHARED, BAND-NEQ, BAND-NOP, BAND-XFLOOR, BAND-DANGER, COMPOSITE-FLOOR, BAND-KILL, BAND-4RQ, BAND-NOP-GEN, BAND-GCD-REDUCE, EXACT-PAIR, BAND-GCD-COMPOSITE, PELL-K-SPLIT]
  - type: full-enumeration
    tool: pellband-check.js (Pell 再帰で Q=p² 帯メンバーを完全列挙。HMAX=10^39: 26 メンバー・1,419,529 候補。HMAX=10^45 (1740Z): 30 メンバー中 28 を完全検証・1,434,875 候補すべてで BAND-FORCE 恒等式・window 純化・BAND-GENERIC (v_p(u)=v_p(v)=1, B=1, R=3X; 分解可能な 2,034 件は精確 R で照合)・BAND-NEQ・BAND-NOP・BAND-XFLOOR を検証し違反 0; 危険形 0 件・K3470 定理 8 D-class 0 件; 新規検証メンバー h≈2.26e40 (2,421 候補)・h≈2.61e43 (12,925 候補) とも p 合成数; 新 p-素数メンバーは h≤10^45 で追加なし (3 個のまま); 2 メンバー (h≈7.69e41, 8.88e44) は N の約数個 201,553,920/134,369,280 が DIV_CAP 超過で skip 記録; h<=10^9 6 メンバー 650 候補は全件精確 R (min 20 = h=119, h=4059 は R=192=3*64 で K3469 既知値と一致); 新 p-素数メンバー h=9587501471344016464299, p=13558774610046711780701 (決定的 MR) の 58 候補すべて安全; Pell リストと h<=99999 総当たり Q=□ スキャン照合一致)
    claims: [machine check of all band identities, danger census, Pell tail extension to 1e45]
  - type: unit-test
    tool: pellband-selftest.js (BAND-DANGER 分類ロジック: 手計算 16 ケース + 2<=q0!=q1<=350 全組で danger <=> X<=5 の精確同値を総当たり検証 0 不一致 + 2 実装一致; 24 passed)
    claims: [BAND-DANGER classification soundness]
  - type: full-enumeration
    tool: bandgcd-check.js (1755Z addendum: p-prime band members h=3/4059/9587501471344016464299 re-enumerated in full (59 candidates, independent of the 50-candidate JSON cap): q0>p 59/59 (structural fact of BAND-KILL), gcd(q0,q1)>1 in 0, danger forms {q,q^2}/{q,q^3} 0 (BAND-KILL machine check), both-prime {q,q'} 0 (the single remaining danger form), near-misses q0-prime 2 / q1-prime 3 recorded)
    claims: [BAND-KILL machine check, BAND-4RQ machine context]
  - type: full-enumeration
    tool: bandgcd2-check.js (1740Z addendum: p-prime members re-enumerated, all theorem-13 conditions checked per candidate: q0>p, q1>q0, gcd(q0,q1,c^2-1)=1 — violations 0/59)
    claims: [BAND-GCD-REDUCE machine check on p-prime members]
  - type: full-enumeration
    tool: bandgcd3-census.js (1740Z addendum: W-SUPPORT census over all 26 band members h<=1e39, d=p slice, 21,115 windowed + 37,572 relaxed candidates: gcd(q0,q1)>1 occurs in 104 instances (54 windowed), ALL in composite-p members, q|p in 0 (BAND-NOP-GEN machine check), theorem-13 conditions (i)-(v) verified 104/104 with 0 violations, both-composite (BAND-GCD-COMPOSITE) 104/104, common primes {41:89, 457:8, 2953:3, 113:2, 5897:2} all 1 mod 4; 119 minus-branch witnesses (q|m-c, q|quartic, but p-congruence fails => q does not divide q0) show the quartic is necessary but not sufficient — the p-congruence selects the sign branch; 2 instances independently re-verified in Python without lib-extra)
    claims: [BAND-GCD-REDUCE non-vacuous machine verification, EXACT-PAIR branch census, BAND-GCD-COMPOSITE machine check]
  - type: numeric-check
    tool: Python (PELL-K-SPLIT: x_{2m+1} - (-1)^m = 4 P_m P_{m+1} verified for j=0..5 band members plus even-m negative control x_5-1 = 4 P_2 P_3)
    claims: [PELL-K-SPLIT numeric check]
  - type: full-enumeration
    tool: pellband-daware.js (1850Z addendum: d-aware famBand enumeration F = c*d with c|k, d|p^2 — no N-divisor materialization, window-exact; regress vs the published generic enumeration on j=1..27,29,42: F-set equality, per-candidate record SHA-1 equality, 9 aggregate counters equal, viol 0 — 1,421,950+12,925+102,878 candidates; the 21 {q,q'} danger instances of j=42 reproduced with (q0,q1) pairs exactly matching bandgcd4-m42.json, and re-censused a third time via the standalone slice path (102,878 cands, cwinOK); slice census of the two 1740Z divisor-cap skip members: j=28 (h~7.69e41, D_N=201,553,920) 43,425,865 candidates and j=30 (h~8.88e44, D_N=134,369,280) 17,516,375 candidates, both p-composite, D-class hits 0, danger 0, all identity/window/d-rederivation checks pass with 0 violations — h<=1e45 band now 30/30 fully verified; Pell tail via p=P_{4j-1} primitive-part factoring (12 members fully factored incl. P_167 prime = independent confirmation of the Pocklington proof): j=31 3,205 / j=32 538,874 / j=34 19,337,933 / j=35 1,693 / j=36 11,664,587 / j=37 150,139 / j=38 925,668 candidates censused, all D-class 0, viol 0; j=39 in progress (47.6M candidates clean through decade 1e27); j=33/41/46 recorded as factor-timeout skips, P_131/P_163/psi_183 rho-hard)
    claims: [d-aware enumeration equivalence, skip-member complete census, h<=1e45 30/30 machine verification, Pell tail j=31..38+42 D-class census, Pell primitive-part factoring]
---

# PELL-BAND: Q = p² 帯の完全代数構造と R ≥ 16 への還元

K3470 未解決 (2)「Q = p² 帯での R ≥ 16」に直接攻撃する。記号は
K3469/K3470 と共通: k = h+1, N = kQ, Q = 2h²+2h+1, F | N（window）,
G = N/F, t = F−k, b = G−k, u = t²+h², v = b²+h², M = uv,
R(M) = ∏(e+1)。Family A・j = 1・h ≡ 3 (mod 4)。

## 定理 1: PELL-BAND（全称・証明済み）

**Q = p² ⟺ (2h+1)² − 2p² = −1**（負の Pell 方程式）。
帯条件 h ≡ 3 (mod 4) は x := 2h+1 ≡ 7 (mod 8) と同値で、
負 Pell の全解は x+y√2 = (1+√2)^(2j+1)（j ≥ 0）だから、
**帯メンバーは (1+√2)^(4j+3) すなわち (7,5) から
(x,y) → (17x+24y, 12x+17y)（×17+12√2 = (1+√2)⁴）で完全列挙**される。

### 証明

2Q = 4h²+4h+2 = (2h+1)²+1 より Q = p² ⟺ (2h+1)² − 2p² = −1。
負 Pell 解は x 奇・y 奇（mod 4 で x²−2y² ≡ 1−2 ≡ −1）なので
h = (x−1)/2, p = y は整数。x mod 8 は解列 1, 7, 41, 239, … と
1, 7 交互（(1+√2)² = 3+2√2 の作用で x' = 3x+4y ≡ 3x+4y (mod 8)、
y' = 2x+3y; x≡1,y≡1 → x'≡7; x≡7,y≡5 → x'≡41≡1 (mod 8) の
交代から帰納法）であり、h ≡ 3 (mod 4) ⟺ x ≡ 7 (mod 8) は
奇数番目の解 (1+√2)^(4j+3) に一致する。∎

## 定理 2: BAND-FORCE（全称・証明済み・p 素数）

p を素数とし、F を帯メンバー（Q = p², k = h+1）の famBand 候補
（F | N, F ≥ 2k, F² < N, 1 ≤ v₂(F) ≤ v₂(k)−1, gcd(F−1,h) = 1）とする。
このとき K3470 Q-PARAM の分解 F = cd（c | k, d | Q, gcd(c,d) = 1）で
**d = p が強制**され、m := k/c とおくと

- **F = cp, G = mp, k = cm, 2 ≤ c < m**
- **t = c(p−m), b = m(p−c)**
- **u = p·q₀, v = p·q₁**（q₀ = c²(p−2m)+p, q₁ = m²(p−2c)+p）
- window は **c | k, 2 ≤ c, c² < k（⟺ c < m）,
  1 ≤ v₂(c) ≤ v₂(k)−1, gcd(cp−1, h) = 1** に純化される。

### 証明

gcd(k, Q) = 1（K3470）より F = cd は一意。d | p² なので
d ∈ {1, p, p²}。

- d = 1: F = c ≤ k < 2k ≤ F で矛盾。
- d = p²: F = cp², G = N/F = k/c ≤ k。p² = Q > k²（Q − k² = h² > 0）
  より p > k なので F = cp² ≥ p² > k ≥ G となり F < G（F² < N = FG）と矛盾。
- ゆえに d = p。F = cp, G = (k/c)p、c | k（F | N から）、m := k/c。
  F ≥ 2k: c = 1 なら F = p < 2k（(2k)² = 4(h+1)² = 4h²+8h+4 >
  2h²+2h+1 = p² より 2k > p）で矛盾、ゆえに c ≥ 2。
  F < G ⟺ c < m。F² < N ⟺ c²p² < cmp² ⟺ c < m（⟺ c² < cm = k）。
  v₂(F) = v₂(cp) = v₂(c)（p 奇）。gcd(F−1,h) = gcd(cp−1,h)。
  q₀, q₁ は Q-PARAM の公式 q₀ = c²d−2kc+Q/d, q₁ = (k²/c²)(Q/d)−2k²/c+d
  に d = p, k = cm を代入して得る（q₀ = c²p−2kc+p = c²(p−2m)+p、
  q₁ = m²p−2km+p = m²(p−2c)+p）。∎

## 定理 3: BAND-GENERIC / BAND-SHARED（全称・証明済み）

定理 2 の設定で **v_p(u) = v_p(v) = 1, v_p(M) = 2 = e, B = 1、
したがって R(M) = R(Q)·X = 3X**
（X = R(q₀q₁) = ∏_ℓ (v_ℓ(q₀)+v_ℓ(q₁)+1)）。特に **p | g = gcd(u,v)、
すなわち帯内候補はすべて shared-split**。

### 証明

u = d·q₀ = p·q₀, v = (Q/d)·q₁ = p·q₁（Q-PARAM）。p ∤ q₀q₁ は
定理 5 なので v_p(u) = v_p(v) = 1、v_p(M) = 2 = v_p(Q) = e
（φ = 1 = e/2 の精確 generic split、boost は端 φ ∈ {0, e} のみで
発生（K3470）なので B = 1）。M = Q·q₀·q₁ かつ gcd(q₀q₁, Q) = 1
（Q の素因数は p のみ、定理 5）より
R(M) = R(Q)·R(q₀q₁) = 3X。p | u ∧ p | v より p | g。∎

## 定理 4: BAND-NEQ（全称・証明済み）

**q₀ ≠ q₁**。

### 証明

q₁ − q₀ = m²(p−2c)+p − (c²(p−2m)+p)
= (m−c)(p(m+c) − 2cm)。m > c ≥ 2 より m−c > 0。
p > k = cm > 2cm/(m+c)（m+c > 2）なので p(m+c) − 2cm > 0。∎

## 定理 5: BAND-NOP（全称・証明済み）

**p ∤ q₀q₁**。

### 証明

q₀ ≡ c²(p−2m) ≡ −2mc² (mod p)。p | q₀ なら p | 2mc² なので
p 素数より p | m ∨ p | c。しかし 0 < m, c < cm = k < p で矛盾。
q₁ ≡ −2cm² (mod p) も同様。∎

## 定理 6: BAND-XFLOOR（全称・証明済み）

**X ≥ 4**。

### 証明

q₀, q₁ ≥ 2（K3470 Q-PARAM: u > Q ≥ p·max(d, Q/d) 等）。
X = 2 ⟺ q₀q₁ 素数 ⟺ {1, 素数} — q₀, q₁ ≥ 2 で排除。
X = 3 ⟺ q₀q₁ = ℓ² ⟹ {q₀,q₁} = {ℓ, ℓ}（BAND-NEQ で排除）∨ {1, ℓ²}
（≥ 2 で排除）。∎

## 定理 7: BAND-DANGER（全称・証明済み）

**R(M) < 16 ⟺ (q₀, q₁) が {q,q'}（互いに異なる素数）・
{q,q²}・{q,q³}（順序任意、q 素数）のいずれか**。
このとき R(M) = 12（X = 4）または 15（X = 5）。
危険形判定は素数判定（MR・決定的 < 3.3×10²⁴）と等式比較
（isqrt/icbrt による q₀ = q², q₀ = q³ の検出）で
**q₀, q₁ を素因数分解せずに厳密に決定可能**。

### 証明

R(M) = 3X（定理 3）と X ≥ 4（定理 6）より
R(M) < 16 ⟺ X ≤ 5 ⟺ X ∈ {4, 5}。
X = 4 ⟺ q₀q₁ = ℓ³ ∨ ℓ·ℓ'（異素数）。
q₀q₁ = ℓ³（両因子 ≥ 2）⟹ {ℓ, ℓ²} = {q, q²} 形。
ℓℓ' ⟹ {ℓ, ℓ'} = {q, q'} 形。
X = 5 ⟺ q₀q₁ = ℓ⁴ ⟹ {ℓ, ℓ³} = {q, q³} 形 ∨ {ℓ², ℓ²}
（BAND-NEQ で排除）。逆は自明（X = 4, 4, 5 → R = 12, 12, 15）。∎

## 定理 8: COMPOSITE-FLOOR（全称・証明済み・p 合成数）

p が合成数なら **R(Q) = ∏(2aᵢ+1) ≥ 5**（p = ℓ² で最小）。
よって R(M) < 16 ⟹ R(M) < 16 ≤ 20 ≤ 4R(Q) ⟹ K3470 定理 8 の
危険クラス D1/D2u/D2v/D3x02/D3x11 に帰着し、
**p 合成数メンバーは一般問題（K3470 未解決 (1) R ≥ 4R(Q)）と
同じ還元を共有する**（帯は追加の困難を持ち込まない）。

### 証明

Q = p² = ∏ℓᵢ^2aᵢ より R(Q) = ∏(2aᵢ+1)。p 合成数なら
単一素べき ℓ^a (a ≥ 2) のとき R = 2a+1 ≥ 5、
素因数 ≥ 2 個のとき R ≥ 3·3 = 9。∎

## 定理 10: BAND-KILL（全称・証明済み・1755Z addendum・p 素数）

**帯内候補で (q₀, q₁) = (q, q²) または (q, q³)（q 素数）は不可能。**
したがって **R(M) < 16 ⟹ R(M) = 12 ⟹ q₀, q₁ がともに素数**
（互いに異なる。BAND-NEQ）。R = 15 は全称的に起こらない。

### 証明

BAND-NEQ より q₀ < q₁ なので、危険形 {q,q²}/{q,q³} では
q₀ = q（素数）、q₁ ∈ {q², q³} と定まる。このとき素数 q は
q₀ と q₁ の両方を割る（q | q₀ ∧ q | q₁）。

1. q ≠ p: BAND-NOP（p ∤ q₀q₁）。q = p なら p | q₀ で矛盾。
2. u = p·q₀, v = p·q₁ より q | u ∧ q | v、すなわち **q | g**。
3. K3470 SHARED-SOURCE: q ∤ k, q ∤ h, q | (t−b)(t+b)。
   q | t+b なら q | Q = p² ⟹ q = p（除外）なので q ∤ t+b、
   EXACT-ONE-OF より **q | t−b**。
4. t−b = c(p−m) − m(p−c) = p(c−m)。q ∤ p より **q | m−c**。
5. m > c ⟹ m−c ≥ 1、q 素数 ≥ 2 より **q ≤ m−c < m < k = cm < p**。
6. 一方 q = q₀ = c²(p−2m)+p = p + c²(p−2m)。p > k = cm ≥ 2m より
   p−2m ≥ 1、c ≥ 2 より **q > p**。

5 と 6 は矛盾。∎

### 注意（BAND-GCD — 1740Z update）

上の証明で使ったのは「共通素数 q が q₀ 自身」の場合のみ、と
1755Z には記録したが、**一般の共通素数は定理 13 BAND-GCD-REDUCE
で完全に特徴付けられた**: gcd(q₀, q₁) > 1 は実在する
（h ≤ 10³⁹ で 104 実例・すべて p 合成数メンバー）が、
p 素数メンバーでは系 15 により R ≥ 16 の certificate になる
（危険形はすべて q₀ または q₁ の素数性を要求するため）。

## 系 11: BAND-4RQ（全称・証明済み・p 素数）

**R(M) = 3X ≥ 12 = 4R(Q)。すなわち Q = p² 帯（p 素数）は
R ≥ 4R(Q) の全称化（K3470 未解決 (1)）に対する障害ではない。**
（p 合成数は COMPOSITE-FLOOR により同じ還元を共有。）

### 証明

BAND-GENERIC（R = 3X）と BAND-XFLOOR（X ≥ 4）。∎

## 系 12: K3470 未解決 (2) の最終純化（1755Z addendum）

**Q = p² 帯での R ≥ 16 は次に純化される:**

1. **p 合成数メンバー** ⟶ K3470 未解決 (1) と同一（COMPOSITE-FLOOR）。
2. **p 素数メンバー** ⟶ **「q₀ = c²(p−2m)+p と q₁ = m²(p−2c)+p が
   ともに素数になることはない」**（唯一の残り危険形 {q,q'}、
   R = 12 = 4R(Q) ちょうど）。BAND-KILL により {q,q²}/{q,q³} は
   全称排除済み。
3. **Pell 末尾**: h > 10³⁹ のメンバー（1740Z に h ≤ 10⁴⁵ まで拡大・下記）。

エピステミック注記: {q,q'} は Bunyakovsky 型の条件（2つの
p-一次形式が同時に素数）であり、**有限実験では排除できず、
むしろ巨大メンバーで真に発生する可能性が残る**。もしこの形が
存在すれば shared-split R ≥ 16 予想（K3469 未解決 (1)）の
反例となる（R = 12）。この帯は予想の潜在的な反例 locus である。
ただし系 15 により {q,q'} は必ず gcd(q₀, q₁) = 1 を伴う。

## 定理 13: BAND-GCD-REDUCE（全称・証明済み・1740Z addendum）

帯メンバー（h ≡ 3 mod 4, Q = p²、**p は素数でも合成数でもよい**）
の d = p 候補（F = cp, G = mp, k = cm, 2 ≤ c < m,
gcd(cp−1, h) = 1）において、素数 q が **q | q₀ ∧ q | q₁** を
満たすとき、次がすべて成り立つ:

- **(i) q ∤ p**（BAND-NOP-GEN・下記）、**q ∤ k, q ∤ h**（SHARED-SOURCE）
- **(ii) q | m−c**、したがって **q ≤ m−c < m < k = cm < p < q₀ < q₁**
- **(iii) q ∤ c(c²+1)(c²−1)**（特に gcd(q₀, q₁, c²−1) = 1）
- **(iv) q | 2c⁴+2c²+1**（W = 2k²+2k+1 の c-局所化）・**q ≡ 1 (mod 4)**
- **(v) p(c²+1) ≡ 2c³ (mod q)**

### 証明

q は奇数: k ≡ 0 (mod 4)（帯）なので c 偶 ∨ m 偶。c 偶なら
q₀ = c²(p−2m)+p ≡ p ≡ 1 (mod 2)、m 偶なら q₁ ≡ 1 (mod 2)
（p² = Q 奇より p 奇）。よって 2 ∤ gcd(q₀, q₁)。

(i) BAND-NOP-GEN: q | p とすると q | Q = p²、gcd(k, Q) = 1
（Q − 2hk = 1）より q ∤ k = cm。q | p のとき
q₀ = c²(p−2m)+p ≡ −2mc² (mod q) なので q | q₀ ⟹ q | mc ⟹ q | k
で矛盾（q₁ ≡ −2cm² も同様）。ゆえに q ∤ p。
q | q₀ ⟹ q | u = p·q₀、q | q₁ ⟹ q | v = p·q₁ より q | g。
K3470 SHARED-SOURCE: q ∤ k, q ∤ h, q | (t−b)(t+b)。
q | t+b ⟹ q | Q ⟹ q | p（(i) で除外）なので、EXACT-ONE-OF より
q | t−b。

(ii) t−b = c(p−m) − m(p−c) = p(c−m)。q ∤ p より q | m−c。
m > c より m−c ≥ 1、q ≥ 2（q 素数）より q ≤ m−c。
m−c < m < k < p（BAND-FORCE のサイズ関係）< q₀
（BAND-KILL の段階 6: q₀ = p + c²(p−2m) > p、p−2m ≥ 1）< q₁
（BAND-NEQ の証明と同じ式で q₁ > q₀）。∎

(iii) q | c とすると (ii) より q | m、ゆえに q | k = cm — (i) で除外。
m ≡ c (mod q) より k = cm ≡ c² (mod q)、h = k−1 ≡ c²−1 (mod q)。
q₀ = c²(p−2m)+p ≡ c²(p−2c)+p = p(c²+1) − 2c³ (mod q)。
q | q₀ より **(v) p(c²+1) ≡ 2c³ (mod q)**。
q | c²+1 とすると (v) より 2c³ ≡ 0、q 奇より q | c — 除外。
q | c²−1 とすると c² ≡ 1 なので (v) より p·2 ≡ 2c³、
p ≡ c³ ≡ c·c² ≡ c (mod q)。すると F = cp ≡ c² ≡ 1 (mod q)
なので q | F−1、また h ≡ c²−1 ≡ 0 (mod q) なので q | h —
window 条件 gcd(F−1, h) = 1 に矛盾。除外。∎

(iv) Pell 恒等式: p² = Q = 2h²+2h+1、h = cm−1 より
**p² = 2c²m²−2cm+1 ≡ 2c⁴−2c²+1 (mod q)**（m ≡ c）。
(v) を平方して p² を代入すると
(2c⁴−2c²+1)(c²+1)² ≡ 4c⁶ (mod q)。左辺を展開して
2c⁸+2c⁶−c⁴+1 ≡ 4c⁶、すなわち
**2c⁸−2c⁶−c⁴+1 = (c²−1)²(2c⁴+2c²+1) ≡ 0 (mod q)**。
(iii) より q ∤ c²−1 なので **q | 2c⁴+2c²+1**。
2×(quartic) = 4c⁴+4c²+2 より (2c²+1)² = 4c⁴+4c²+1 ≡ −1 (mod q)。
q 奇なので −1 が QR ⟹ **q ≡ 1 (mod 4)**。∎

### 注意（W-source との整合）

(iv) の quartic は W = 2k²+2k+1 に k ≡ c² (mod q) を代入した
ものそのものである。SHARED-SOURCE の帰結 q | W（q | t−b 側）を
c-局所化した強化版と言える。∎

## 補題 14: EXACT-PAIR（全称・証明済み・1740Z addendum）

定理 13 と同じ設定で、奇素数 q が q ∤ c(c²+1) を満たすとき

**q | gcd(q₀, q₁) ⟺ q | m−c ∧ p(c²+1) ≡ 2c³ (mod q)**。

### 証明

(⟸) m ≡ c (mod q) のとき
q₀ ≡ c²(p−2c)+p = p(c²+1)−2c³、
q₁ = m²(p−2c)+p ≡ c²(p−2c)+p = 同一の式 (mod q)。
よって q | q₀ ⟺ q | q₁ ⟺ p(c²+1) ≡ 2c³ (mod q)。
(⟹) 定理 13 (ii), (v)。∎

**必要条件の非十分性**: q | m−c ∧ q | quartic だけでは
q | gcd(q₀,q₁) は従わない（p ≡ −2c³/(c²+1) (mod q) の符号 branch
では q₀ ≡ −4c³ ≢ 0）。機械 census はこの両 branch を分離して
104 正例（congruence-plus）・119 負例（minus branch）を記録した
（下記）。すなわち共通素数の判定は O(log) の合同チェックで
**正確に**決定できる。

## 系 15: BAND-GCD-COMPOSITE（全称・証明済み・p 素数メンバー）

p 素数メンバーの帯内候補で **gcd(q₀, q₁) > 1 ならば q₀・q₁ は
ともに合成数**。したがって:

1. 危険形 {q,q'}（q₀, q₁ ともに素数）は **必ず gcd(q₀, q₁) = 1** を伴う。
2. **gcd(q₀, q₁) > 1 ⟹ 危険形 3 種すべて不成立 ⟹ R(M) ≥ 16
   （certificate）**。

### 証明

共通素数 q は定理 13 (ii) より q ≤ m−c < p < q₀ < q₁ を満たす。
q ≥ 2 < q₀ なので q は q₀ の真の約数（q ≠ q₀）⟹ q₀ 合成数。
同様に q₁ 合成数。{q,q²}/{q,q³} は q₀ = q 素数を要求し、{q,q'}
は q₀, q₁ ともに素数を要求するので、いずれの危険形も不成立。
BAND-DANGER（R(M) < 16 ⟺ 危険形）により R(M) ≥ 16。∎

## 補題 16: PELL-K-SPLIT（全称・証明済み・1740Z addendum）

P_n := (1+√2)^n の y 座標（Pell 数）、x_n := (1+√2)^n の x 座標
とするとき、任意の m ≥ 1 で

**x_{2m+1} − (−1)^m = 4·P_m·P_{m+1}**。

特に帯メンバー（x = x_{4j+3}、m = 2j+1 奇）では

**k = (x+1)/2 = 2·P_{2j+1}·P_{2j+2}**。

### 証明

α := 1+√2, β := 1−√2（αβ = −1, α+β = 2）。
P_n = (α^n−β^n)/(2√2) より
4P_mP_{m+1} = (α^m−β^m)(α^{m+1}−β^{m+1})/2。
展開すると α^{2m+1} + β^{2m+1} − α^mβ^{m+1} − α^{m+1}β^m
= 2x_{2m+1} − (−1)^m(β+α) = 2x_{2m+1} − 2(−1)^m
（α^mβ^{m+1} = β(αβ)^m = β(−1)^m、α^{m+1}β^m = α(−1)^m）。
2 で割って 4P_mP_{m+1} = x_{2m+1} − (−1)^m。∎

帰結: 帯メンバーの k の因数分解は半分の指数の Pell 数 2 つに
帰着する。Pell 数は強 divisibility sequence（a | b ⟹ P_a | P_b）
なので k は機械的に分解しやすい — h ≤ 10⁴⁵ の全メンバーで
k の分解に成功した構造的理由です（2 つの divisor-cap skip は
N = kQ 全体の約数個爆発であり k の分解失敗ではない）。

## 機械検証（pellband-check.js・HMAX = 10³⁹・26 メンバー）

- 全候補 **1,419,529 件**で BAND-FORCE 恒等式・window 純化・
  BAND-GENERIC・BAND-NEQ・BAND-NOP・BAND-XFLOOR 違反 0。
  分解可能な 2,034 件は精確 R(M) で R = 3X を直接照合。
- **危険形 0 件・D-class 0 件**（p 素数 59 候補・p 合成数
  1,419,470 候補とも）。
- h ≤ 10⁹（6 メンバー・650 候補）は全件精確 R: すべて R ≥ 16、
  min R = 20（h = 119, Q = 13⁴, R = 4R(Q)、K3469/K3470 既知値と
  完全一致）。h = 4059 の R = 192 = 3·64 は K3469 census と一致。
- **新 p-素数メンバー**: h = 9587501471344016464299（≈9.6×10²¹）、
  p = 13558774610046711780701（決定的 MR 範囲内・Python 独立検証）。
  候補 58 件すべて危険形なし ⟹ R ≥ 16。代表: c = 70 の
  q₀ = 1748355073465955681·44281·29²（X₀ = 12 ⟹ R ≥ 72）、
  c = 82 の q₀ = 5²·139336235319881·55697·269·101·17（R ≥ 576）。
  q₀ 素数 2 件・q₁ 素数 3 件（危険組合せ 0）。
- Pell リストと h ≤ 99999 総当たり Q = □ スキャンが完全一致。
- pellband-selftest.js: BAND-DANGER 分類の単体テスト 24 件
  （2 ≤ q₀ ≠ q₁ ≤ 350 全組の danger ⟺ X ≤ 5 精確同値を含む）全 PASS。
- **bandgcd-check.js（1755Z addendum）**: p 素数メンバー 3 個
  （h = 3 / 4059 / 9587501471344016464299）の候補を JSON 上限
  （50 件）に依らず再全列挙（59 件）し、
  **q₀ > p 59/59**（BAND-KILL の構造的事実）、
  gcd(q₀, q₁) > 1 が 0 件、{q,q²}/{q,q³} 0 件（BAND-KILL 機械確認）、
  {q,q'} 両素数 0 件（唯一の残り危険形）、ニアミス
  q₀ 素数 2 件（c = 574, 14350）・q₁ 素数 3 件（c = 1450,
  1970050, 105988690）を記録。

## 機械検証 1740Z addendum（BAND-GCD-REDUCE・Pell 末尾延伸）

- **bandgcd2-check.js**: p 素数メンバー 3 個の全 59 候補で
  定理 13・系 15 の条件を検証: q₀ > p・q₁ > q₀・
  gcd(q₀, q₁, c²−1) = 1、違反 0/59。p-素数メンバーでは
  gcd(q₀, q₁) > 1 は 0 件（系 15 の前提は空でない限り常に成立）。
- **bandgcd3-census.js（W-SUPPORT census・HMAX = 10³⁹・26 メンバー）**:
  d = p スライス（c ≥ 2, c < m, gcd(cp−1,h) = 1; v₂ window は
  定理 13 の証明で不使用なので windowed 21,115 + relaxed 37,572
  候補の両方を記録）で **gcd(q₀, q₁) > 1 の実例 104 件**を発見
  （windowed 54 / relaxed 50、すべて p 合成数メンバー）。
  - **定理 13 (i)–(v) が 104/104 で違反 0**（q ∤ p も 104/104 —
    BAND-NOP-GEN の機械確認。q | p の共通素数は 0 件）。
  - **系 15 の両合成数 104/104**（q₀ 素数 0・q₁ 素数 0）。
  - 共通素数の分布: 41 (89 回), 457 (8), 2953 (3), 113 (2),
    5897 (2) — すべて ≡ 1 (mod 4)。
  - **EXACT-PAIR の符号分岐**: support G := gcd(m−c, 2c⁴+2c²+1) > 1
    は 222 件（windowed 113）で、うち 104 件が congruence-plus
    （真の共通素数）、119 件が minus branch
    （q | m−c ∧ q | quartic だが p(c²+1) ≢ 2c³ (mod q) ⟹
    q ∤ q₀）。**quartic は必要だが十分でない**ことが
    実例で確定。
  - 代表実例: h = 325692820333408821261503, c = 32, q = 113
    （windowed。q₀ = 113·3993538436051226488847313,
    q₁ = 113·422241730310234855765704289878036655994727787066451087880968501173）。
    最大メンバー h ≈ 6.67×10³⁸ だけで 83 件（41 が 78 回・457 が 5 回）。
  - **Python 独立検証**: 上記代表実例と h ≈ 6.67×10³⁸, c = 21646,
    q = 41 の 2 インスタンスを lib-extra に依存しない独立コードで
    全恒等式（Q = p², F·G = N, u = p·q₀, v = p·q₁, Pell 恒等式）・
    window・定理 13 全条件を再検証、全 PASS。
- **Pell 末尾延伸（pellband-check.js・HMAX = 10⁴⁵・45.8 秒）**:
  30 メンバー中 28 を完全検証。新規メンバー:
  h = 22643228011924840308557008285075363170939（≈2.26×10⁴⁰・
  2,421 候補・p 合成数 R(Q) = 81）と
  h = 26130265504231789982903833058610216366959379（≈2.61×10⁴³・
  12,925 候補・p 合成数 R(Q) = 729）。全候補 **1,434,875 件**で
  恒等式違反 0・危険形 0・D-class 0・crossCheck 一致。
  **新 p-素数メンバーなし（3 個のまま）**。
  2 メンバー（h ≈ 7.69×10⁴¹・h ≈ 8.88×10⁴⁴）は N の約数個
  （201,553,920 / 134,369,280）が DIV_CAP を超え skip
  （明示的に記録・取りこぼしではない。d-aware 列挙での再検証は
  次回課題）。
- **PELL-K-SPLIT**: Python で j = 0..5 の帯メンバー
  （k = 2·P_{2j+1}·P_{2j+2}: 4 = 2·1·2, 120 = 2·5·12,
  4060 = 2·29·70, 137904 = 2·169·408, 4684660 = 2·985·2378,
  159140520 = 2·5741·13860）と偶数 m の負のコントロール
  （x₅−1 = 40 = 4·P₂·P₃）を数値検証、全一致。

## 機械検証 1820Z addendum（メンバー 42・{q,q'} 初出現 — 詳細は K3473）

- **pellband-members.js**: 帯メンバー j = 1..46 の p 素数性スキャン
  （Pell 再帰・12-base MR）: p-prime は **{1, 3, 15, 42} のみ**。
  j = 42 は h ≈ 2.10×10⁶³（64 桁）で 1740Z の HMAX = 10⁴⁵ を
  大幅に超える初の p-素数メンバー。
- **bandgcd4-census.js**: メンバー 42 の全 famBand 候補
  **102,878 件**を census（k = h+1 は 16 素因数に完全分解・
  約数 442,368）。q₀ > p 102,878/102,878、gcd(q₀, q₁) > 1 は
  0 件（系 15 と整合）、{q,q²}/{q,q³} 0 件（BAND-KILL）、
  **{q,q'} 両 PRP 21 件 — 危険形の初出現**
  （最小 c = 13895196・q₀ 78 桁・q₁ 176 桁）。
  21 件すべて R(M) = 12 = 4R(Q) ちょうど・shared-split・
  gcd(q₀, q₁) = 1。単側 PRP は q₀ 1,979 / q₁ 1,233
  （素朴期待値 457.3 / 289.8 — K3473 の QR 局所構造で説明）。
  メンバー 1, 3, 15 の再 census（bandgcd4-h3/h4059/newmember.json）
  は 1755Z・1740Z の結果と完全一致。
- **p の素数証明（pocklington-m42.py）**: メンバー 42 の p
  （64 桁）は Pocklington–Lehmer で**証明済み素数**
  （p−1 の既分解部分 35 桁 > √p 32 桁・基底 23。
  証明書は outputs/pocklington-m42.json・再検証済み）。
- **verify-qq-m42.py**: 21 インスタンスを (h, p, c) から
  lib-extra 非依存の Python で再導入・全 window/恒等式再検証 +
  MR 40 素数基底 + 強 Lucas（BPSW）で独立再判定: **21/21 ALL OK**。
- **delta-measure.js**: 102,878 候補で恒等式
  q₀ = p(c²+1)−2ck, q₁ = p(m²+1)−2mk 違反 0・
  gcd(q₀, h) = gcd(q₁, h) = 0・小素数割り切り率 δ_ℓ を測定
  （ℓ ≡ 3 (mod 4), ℓ ∤ h で δ = 0 — K3469 NO-INERT と整合。
  詳細は K3473）。
- **正誤 (1755Z)**: outputs/bandgcd-h3.json のメタデータ p が
  誤って 3 と記録されていた（正しくは p = 5。h = 3 は
  候補 0 件なので census 結果への影響なし）。
  bandgcd4-h3.json が修正版。

## 機械検証 1850Z addendum（d-aware 列挙・skip メンバー完全検証）

- **pellband-daware.js**: N = k·p² の約数を材料化しない
  d-aware famBand 列挙。F = c·d（c | k・d | p²・gcd(k,p) = 1 から
  一意分解）を直接走り、window（F ≥ 2k・F² < N・
  1 ≤ v₂(F) ≤ v₂(k)−1・gcd(F−1,h) = 1）を正確に課す。
  gcd 検査は h の 10⁶ 未満素因数のモジュラー濾過 + cofactor
  BigInt gcd（ヒューリスティックなし）。検証ブロックは出版
  pellband-check.js から verbatim + d の F からの再導出照合 +
  window 再検査。
- **regress（完全一致）**: j = 1..27, 29, 42 の 29 メンバーで
  出版 generic 列挙と d-aware を全候補で比較。
  F-集合・レコード SHA-1・集計 9 項目すべて一致・違反 0。
  j = 42 の 21 {q,q'} 危険形は (q₀, q₁) 対が bandgcd4-m42.json
  と完全一致（K3473 の独立確認）。
- **skip メンバー完全 census**: 1740Z の 2 divisor-cap skip を
  slice モード（c-デケード・チェックポイント型）で完全検証:
  **j = 28（h ≈ 7.69×10⁴¹・D_N = 201,553,920）:
  43,425,865 候補**、**j = 30（h ≈ 8.88×10⁴⁴・
  D_N = 134,369,280）: 17,516,375 候補**。両メンバーとも
  p 合成数で **K3470 定理 8 D-class hit 0 件**・危険形 0・
  恒等式/window/d 再導出すべて違反 0。
  **これにより h ≤ 10⁴⁵ の帯 30 メンバーは 30/30 完全検証済み**
  （計 ~6,240 万候補・R < 16 候補 0 件）。
- **Pell 末尾**: j = 31（3,205 候補）・j = 32（538,874）・
  **j = 34（19,337,933）・j = 35（1,693）・j = 36（11,664,587）・
  j = 37（150,139）・j = 38（925,668）** を census
  （いずれも D-class 0・違反 0）。j = 39 は進行中
  （47.6M 候補まで全て違反 0・デケード 1e27 まで）。
  **j = 42 は第三経路（d-aware slice）で再 census**:
  102,878 候補・21 {q,q'} の (q₀, q₁) 対が出版 census と
  完全一致・cwinOK（BAND-FORCE c-window 102,878 = 候補数）。
- **p = P_{4j−1} の分解（1850Z）**: Pell 強整除性による原始部分
  分解（psi_d = P_d/Πpsi_e・割り切れ・積の完全検査付き）+
  予算付き rho で **12 メンバーの p を完全分解**
  （j = 31..40, 42..45）。P_167（j = 42）は**素数**
  （出版 Pocklington 証明の独立 MR 確認）。素指数 139, 151, 179
  （j = 35, 38, 45）も分解（P_179 = 141190480129 × 57 桁素数）。
  **未分解: P_131（j = 33）・P_163（j = 41）・psi_183（j = 46）**
  （いずれも 10⁶ 未満素因数なしまたは rho 困難・
  factor-timeout skip として明示記録）。
- **環境事故と再現**: ~19:45Z の sandbox リセットで最初の
  実装を喪失。スクラッチ再構築後に**全数値がリセット前と
  完全一致**（regress 29 メンバー・j = 28/30/31/32 の
  候補数・pairChecks・gcdChecks・dHist・デケード別候補数）。
  独立実装 2 回・同一結果は列挙の健全性に対する追加証拠。

## K3471 との接続

K3471（GAUSS-PAIR）の機械検証に出てきた h = 4059, F = 332978 は
Q = 5741² 帯の唯一の候補（shared 5741, v = 1, m = −12）だが、
本項の BAND-FORCE はこれを c = 58, d = 5741, m = k/c = 4060/58 = 70
と完全に説明する: t = 58(5741−70) = 328918 ✓, b = 70(5741−58) = 397810 ✓。
帯の shared-split（BAND-SHARED）は K3471 の same-side 強制
（W-source ⟹ t−b 側）のインスタンスでもある。

## 未解決

1. ~~{q,q'} の全称排除（唯一の残り危険形・p 素数メンバー）~~
   **解決 — 否定的（1820Z・K3473・PRP 条件付き）**:
   q₀ = c²(p−2m)+p と q₁ = m²(p−2c)+p がともに素数になる
   組合せは**実在する**。メンバー 42（h ≈ 2.1×10⁶³・p は
   Pocklington 証明済み）の全 102,878 候補で **21 インスタンス**
   （q₀, q₁ とも BPSW+MR40 の PRP）。各インスタンスは
   R(M) = 12 = 4R(Q) ちょうど・shared-split なので
   **shared-split R ≥ 16 予想（K3469 未解決 (1)）の
   PRP 条件付き反例候補**（R ≥ 4R(Q) 側は不破）。
   素数性の決定的証明（ECPP 等）が確定反例への残課題。
   1755Z のエピステミック注記（Bunyakovsky 型・巨大メンバーで
   真に発生）は定量的に的中（K3473 ヒューリスティック:
   素朴期待 1.28 件に対し QR 局所構造で補正すると
   予測 ≈ 23 件・観測 21 件）。
2. **p-素数メンバーの無限性・密度**: Pell 列の p = y 座標の素数性。
   **46 メンバー中 4 件**（h = 3, 4059, 9.6×10²¹, 2.1×10⁶³;
   j = 1, 3, 15, 42 — 1820Z スキャン。j = 42 の p は
   Pocklington 証明済み、他 3 件は決定的 MR 範囲内）。
   y の素数密度は未解析（Pell 数列の素数性は一般に難問）。
   PELL-K-SPLIT により p = P_{4j+3} と書けるので、
   Pell 数 P_n の素数性問題（n 素数 ⟹ P_n 素数とは限らないが
   P_n 素数 ⟹ n 素数、という既知の必要条件）に帰着。
3. **Pell 末尾**: h > 10⁴⁵ の帯メンバーの候補検証
   （次は h ≈ 3.0×10⁴⁶）。j = 42（h ≈ 2.1×10⁶³）は
   1820Z に全候補 census 済み（K3473）。
   **1850Z 進展**: 1740Z の 2 divisor-cap skip メンバー
   （h ≈ 7.69×10⁴¹・8.88×10⁴⁴）は d-aware 列挙で完全検証済み
   （43,425,865 + 17,516,375 候補・D-class 0）。
   h ≤ 10⁴⁵ は 30/30 完全検証。末尾は **j = 31..38, 42 が検証済み**
   （j = 42 は第三経路で再確認）・j = 39 は進行中。
   **残り: j = 39（継続）・j = 40, 43, 44, 45（p 分解済み・
   census 未実施）・j = 33, 41, 46（p = P_131/P_163/psi_183 が
   rho 困難・factor-limited skip として明示記録）**。
4. ~~gcd(q₀, q₁) > 1 の可能性~~ **解決（1740Z）**: 実在する
   （h ≤ 10³⁹ で 104 実例・すべて p 合成数メンバー・54 windowed）。
   定理 13（BAND-GCD-REDUCE）で完全に特徴付けられ、系 15 により
   p 素数メンバーでは R ≥ 16 の certificate である（危険ではない）。
   p-素数メンバーでの発生は 0/59・開放だが、仮に起きても
   R ≥ 16 が従うだけである。

## スコープと注意

- 定理 1–8・10–16 は Family A・j = 1・h ≡ 3 mod 4 での
  全称・初等証明付き（定理 13・補題 14 は d = p スライスでは
  p の素数性を仮定しない）。
  機械検証は証明の転写ミスに対する独立検証であり、有限計算を
  全称の根拠にはしていない。
- 素数判定は p < 3.3×10²⁴（h ≲ 2.3×10²²）まで決定的 MR。
  それを超えるメンバーは 28-base MR（確率的）だが、
  「合成数」判定は常に確実で真の素数は必ず MR を通るため、
  危険形検出の健全性（偽陰性なし）には影響しない。
- 1740Z の Pell 末尾延伸は 30 メンバー中 28 の完全検証と
  2 件の明示的 skip 記録からなる（skip は検証済みと主張しない）。
  **1850Z にこの 2 skip は d-aware census で完全検証され、
  h ≤ 10⁴⁵ は 30/30 完全検証となった**（ただし d-aware は
  generic 列挙と異なるコード経路であり、両者の同値性は
  29 メンバーの regress 完全一致で支えられる）。
- 1820Z のメンバー 42 census で p は Pocklington 証明済みだが、
  {q,q'} 21 インスタンスの q₀, q₁ は BPSW+MR40 の PRP であり
  素数証明ではない（K3473 のエピステミック状態を参照）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
