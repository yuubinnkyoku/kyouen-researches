---
id: K3472
title: "PELL-BAND & BAND-DANGER & BAND-KILL: Q=p² 帯の完全代数構造（負 Pell 列挙・BAND-FORCE・shared-split 強制・危険形の 3→1 純化・{q,q²}/{q,q³} 全称排除）と h≤10³⁹ 全帯検証・新 p-素数メンバー"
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
  - BAND-XFLOOR
  - BAND-DANGER
  - BAND-KILL
  - BAND-4RQ
  - COMPOSITE-FLOOR
relations:
  - depends_on K3469
  - depends_on K3470
  - related_to K3471
  - partially_answers K3470 unres 2
  - partially_answers K3469 unres 1
artifacts:
  - research/experiments/pellband-1650z-20261226/
scope:
  h: all (proof), 3..6.7e38 (machine)
  j: 1 (proof and machine)
evidence:
  - type: hand-proof
    claims: [PELL-BAND, BAND-FORCE, BAND-GENERIC, BAND-SHARED, BAND-NEQ, BAND-NOP, BAND-XFLOOR, BAND-DANGER, COMPOSITE-FLOOR]
  - type: full-enumeration
    tool: pellband-check.js (Pell 再帰で Q=p² 帯メンバー 26 個 (h<=10^39) を完全列挙、famBand 候補 1,419,529 件すべてで BAND-FORCE 恒等式・window 純化・BAND-GENERIC (v_p(u)=v_p(v)=1, B=1, R=3X; 分解可能な 2,034 件は精確 R で照合)・BAND-NEQ・BAND-NOP・BAND-XFLOOR を検証し違反 0; 危険形 0 件・K3470 定理 8 D-class 0 件; h<=10^9 6 メンバー 650 候補は全件精確 R (min 20 = h=119, h=4059 は R=192=3*64 で K3469 既知値と一致); 新 p-素数メンバー h=9587501471344016464299, p=13558774610046711780701 (決定的 MR) の 58 候補すべて安全; Pell リストと h<=99999 総当たり Q=□ スキャン照合一致)
    claims: [machine check of all band identities, danger census, new p-prime member]
  - type: unit-test
    tool: pellband-selftest.js (BAND-DANGER 分類ロジック: 手計算 16 ケース + 2<=q0!=q1<=350 全組で danger <=> X<=5 の精確同値を総当たり検証 0 不一致 + 2 実装一致; 24 passed)
    claims: [BAND-DANGER classification soundness]
  - type: full-enumeration
    tool: bandgcd-check.js (1755Z addendum: p-prime band members h=3/4059/9587501471344016464299 re-enumerated in full (59 candidates, independent of the 50-candidate JSON cap): q0>p 59/59 (structural fact of BAND-KILL), gcd(q0,q1)>1 in 0, danger forms {q,q^2}/{q,q^3} 0 (BAND-KILL machine check), both-prime {q,q'} 0 (the single remaining danger form), near-misses q0-prime 2 / q1-prime 3 recorded)
    claims: [BAND-KILL machine check, BAND-4RQ machine context]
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

### 注意（BAND-GCD は定理ではない）

上の証明で使ったのは「共通素数 q が q₀ 自身」の場合のみ。
一般の共通素数（q₀ の真の約数）は q ≤ m−c < p としか言えず、
gcd(q₀, q₁) > 1 は全称的には排除されていない
（機械 census: 59 候補で 0 件）。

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
3. **Pell 末尾**: h > 10³⁹ のメンバー。

エピステミック注記: {q,q'} は Bunyakovsky 型の条件（2つの
p-一次形式が同時に素数）であり、**有限実験では排除できず、
むしろ巨大メンバーで真に発生する可能性が残る**。もしこの形が
存在すれば shared-split R ≥ 16 予想（K3469 未解決 (1)）の
反例となる（R = 12）。この帯は予想の潜在的な反例 locus である。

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

## K3471 との接続

K3471（GAUSS-PAIR）の機械検証に出てきた h = 4059, F = 332978 は
Q = 5741² 帯の唯一の候補（shared 5741, v = 1, m = −12）だが、
本項の BAND-FORCE はこれを c = 58, d = 5741, m = k/c = 4060/58 = 70
と完全に説明する: t = 58(5741−70) = 328918 ✓, b = 70(5741−58) = 397810 ✓。
帯の shared-split（BAND-SHARED）は K3471 の same-side 強制
（W-source ⟹ t−b 側）のインスタンスでもある。

## 未解決

1. **{q,q'} の全称排除（唯一の残り危険形・p 素数メンバー）**:
   q₀ = c²(p−2m)+p と q₁ = m²(p−2c)+p がともに素数になる
   組合せの非存在。{q,q²}/{q,q³} は BAND-KILL で全称排除済み。
   q₀ 素数 2 件・q₁ 素数 3 件は実在するので「片側素数」は
   排除できない — ペアとしての排除が必要。
   h ≤ 10³⁹ の 59 p-素数候補では 0 件。
   **エピステミック注意: この形は Bunyakovsky 型で、巨大メンバーで
   真に発生する可能性が残る。発生すれば shared-split R ≥ 16 予想の
   反例（R = 12 = 4R(Q) ちょうど、R ≥ 4R(Q) 法則は破れない）。**
2. **p-素数メンバーの無限性・密度**: Pell 列の p = y 座標の素数性。
   26 メンバー中 3 件（h = 3, 4059, 9.6×10²¹）。y の素数密度は
   未解析（Pell 数列の素数性は一般に難問）。
3. **Pell 末尾**: h > 10³⁹ の帯メンバーの候補検証
   （メンバーは 5.5 倍刻みで指数的に増大、次は
   h ≈ 2.26×10²⁴ で k·p² の約数列挙が重い）。
4. **gcd(q₀, q₁) > 1 の可能性**（BAND-KILL では排除されていない）:
   共通素数 q は q | m−c ∧ q | c²(p−2c)+p を満たす必要がある。
   59 候補で 0 件。もしあっても R ≥ 16 には影響しない
   （X は増える方向）。

## スコープと注意

- 定理 1–8 は Family A・j = 1・h ≡ 3 mod 4 での全称・初等証明付き。
  機械検証は証明の転写ミスに対する独立検証であり、有限計算を
  全称の根拠にはしていない。
- 素数判定は p < 3.3×10²⁴（h ≲ 2.3×10²²）まで決定的 MR。
  それを超えるメンバーは 28-base MR（確率的）だが、
  「合成数」判定は常に確実で真の素数は必ず MR を通るため、
  危険形検出の健全性（偽陰性なし）には影響しない。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
