---
id: K3471
title: "AB-DICHOTOMY & GAUSS-PAIR: shared 素数の A₁/B₁ 厳密二分とガウス素ペアリング（W-source same-side 強制・t+b 側 cross 強制・D3x11 シナリオの構造的還元）"
kind: theorem
status: proved
topics:
  - family-equation
  - gaussian-integers
  - divisor-theory
  - class-structure
aliases:
  - AB-DICHOTOMY
  - GAUSS-PAIR
  - D3x11-STRUCTURE
relations:
  - depends_on K3470
  - partially_answers K3470 unres 1-iii
artifacts:
  - research/experiments/sharedsource-1545z-20261226/
scope:
  h: all (proof), 3..299999 (machine)
  j: 1 (proof and machine)
evidence:
  - type: hand-proof
    claims: [AB-DICHOTOMY, GAUSS-PAIR, D3x11-STRUCTURE]
  - type: full-enumeration
    tool: gausspair-check.js (h≡3 mod 4, h<=299999, 1146855 candidates: shared-coverage (prod p^min(v_p(u),v_p(v)) over primes of Q,W equals g) 0 violations; EXACT-ONE-OF / p∤h / p∤k / W-source=>t-b / t+b=>Q all 0 violations; AB-DICHOTOMY 368830 shared-prime instances (t-b side 167533 = Q-t-b 102401 + W-t-b 65132, t+b side 201297 = Q-t+b), 0 violations; GAUSS-PAIR 265694 instances with v_p(u)=v_p(v)=1 (same-side forced on t-b side 121893, cross forced on t+b side 143801; W-source 49060 / Q-source 216634), all verified by exact BigInt Gaussian arithmetic: pi|b+hi xor pi|b-hi, pi^2 | the paired representation, componentwise p | the other with coprime-to-p quotient, alpha*pi=t+hi, Norm(alpha)=u/p, alpha-beta=conj(pi)*m (m=(t-b)/p) resp. alpha+beta'=conj(pi)*m' (m'=(t+b)/p), 0 violations; h<=99999 counts identical to the K3469 census (93089 shared candidates / 83221 Q / 17829 W / 54765+28456+0 / 17829+0) — third independent implementation agreeing; min |m| = 12 at h=4059 (the unique Q=p^2 band candidate, shared 5741), 588 and 1754 in the extension bands)
    claims: [AB-DICHOTOMY machine check, GAUSS-PAIR machine check, D3x11-STRUCTURE machine check]
---

# AB-DICHOTOMY & GAUSS-PAIR: shared 素数の二平方和表現における厳密構造

K3470 の未解決 (1)(iii)（D3x11 = 単一 shared 新素数 q・v_q(M)=2・B < 4/3 の排除）に
直接仕向ける。記号は K3470 と共通: k = h+1, N = kQ, Q = 2h²+2h+1,
F | N（window）, G = N/F, t = F−k, b = G−k, u = t²+h², v = b²+h², M = uv,
g = gcd(u,v), h ≡ 3 mod 4。さらに

- **A₁ := tb+h², B₁ := tb−h², y₁ := (b−t)/2, y₂ := (t+b)/2**
- **M = A₁² + (2hy₁)² = B₁² + (2hy₂)²**
  （(tb±h²)² + h²(b∓t)² = (t²+h²)(b²+h²)、t < b により y₁, y₂ ≥ 1）

t, b は偶数（v₂(F) ≥ 1, v₂(k) ≥ 2）、h 奇より u, v, M, g は奇。
K3469 補題 0（NO-INERT・gcd(t,h)=1）より M の素因数はすべて ≡ 1 (mod 4)。

## 補題 1: AB-DICHOTOMY（全称・証明済み）

**p | g とする（p は奇素数・p ≡ 1 mod 4・p ∤ 2h・p ∤ k）。このとき
p | t−b と p | t+b のちょうど一方（EXACT-ONE-OF、K3470 系 4.1）に対し**

- **p | t−b ⟹ p | y₁, p | A₁, p ∤ y₂, p ∤ B₁**
- **p | t+b ⟹ p | y₂, p | B₁, p ∤ y₁, p ∤ A₁**

すなわち shared 素数は二つの二平方和表現のうち**ちょうど一方の実部**
（A₁ または B₁）を割り、他方の実部は割らない。y 側も同期する。

### 証明

p | g より v_p(M) = v_p(u)+v_p(v) ≥ 2。p ∤ 2h（K3470 定理 4: p ∤ h;
p 奇）。

(i) p | t−b の場合: y₁ = (b−t)/2 と p 奇より p | y₁、よって
v_p((2hy₁)²) ≥ 2。A₁² = M − (2hy₁)² の右辺は両項 p² で割れるので
p² | A₁²、p | A₁。一方 EXACT-ONE-OF より p ∤ t+b、p 奇より p ∤ y₂、
v_p((2hy₂)²) = 0。B₁² = M − (2hy₂)² は付値 (≥2, 0) の差なので
v_p(B₁²) = 0、p ∤ B₁。

(ii) p | t+b の場合: A₁ ↔ B₁, y₁ ↔ y₂ を入れ替えると同型。∎

### 系 1.1（起源別の整理）

W-source（p | g, p ∤ Q）は p | t−b（K3470 系 4.2）なので
**p | A₁, p ∤ B₁ 側**に固定される。Q-source は両側あり得る
（h ≤ 299999 で Q-t+b 201297 / Q-t−b 102401 件）。

## 定理 2: GAUSS-PAIR（全称・証明済み）

**p | g かつ v_p(u) = v_p(v) = 1 とする。Z[i] で p = π·π̄
（共役ガウス素素数）と分解し、π | t+hi になるよう向きを定める
（v_p(u) = 1 と gcd(t+hi, t−hi) = 1 より π, π̄ のちょうど一方が
t+hi をちょうど 1 回割る——p | t ∧ p | h でない限り両方は不可能）。
このとき:**

- **(a) p | t−b（W-source または Q-t−b source）なら π | b+hi が強制される**
  （same-side ペアリング）。cross（π | b−hi）は不可能。
  したがって **π² | B₁+2hy₂i = (t+hi)(b+hi)**（v_π = 2, v_π̄ = 0）かつ
  **A₁+2hy₁i = (t+hi)(b−hi) = p·w**（成分ごとに p で割り切れ、
  w は p と Z[i] で互い素: v_π(w) = v_π̄(w) = 0）。
- **(b) p | t+b（Q-t+b source）なら π | b−hi が強制される**（cross ペアリング）。
  same-side は不可能。したがって **π² | A₁+2hy₁i = (t+hi)(b−hi)** かつ
  **B₁+2hy₂i = (t+hi)(b+hi) = p·w'**（w' は p と互い素）。

### 証明

gcd(t+hi, t−hi) = 1 in Z[i]: 共通のガウス素因子は 2t と 2hi を割り、
有理素としては gcd(t,h) = 1（K3469 補題 0）より 2 の上にしか乗れないが、
u = t²+h² は奇（t 偶・h 奇）なので 1+i ∤ t+hi。よって互い素。
したがって v_π(t+hi) + v_π(t−hi) = v_π(u) = 1 であり、
π, π̄ のちょうど一方が t±hi の一方をちょうど 1 回割る。
π | t+hi と向きを定めると v_π(t+hi) = 1, v_π̄(t+hi) = 0
（両方なら p | t ∧ p | h で矛盾）。b 側も同様:
v_π(b+hi) + v_π(b−hi) = 1。

(a) p | t−b と仮定。補題 1 より p | A₁ ∧ p | y₁、すなわち
A₁+2hy₁i = (t+hi)(b−hi) は成分ごと p で割り切れ、π と π̄ の両方で
割り切れる。ここで cross（π | b−hi, π̄ | b+hi）と仮定すると
v_π((t+hi)(b−hi)) = 1+1 = 2,
v_π̄((t+hi)(b−hi)) = 0+0 = 0
（π̄(b−hi) = v_π(b+hi) = 0）。π̄ ∤ (t+hi)(b−hi) は
p | A₁ ∧ p | y₁ と矛盾。よって π | b+hi（same-side）:
v_π(b+hi) = 1, v_π̄(b+hi) = 0, v_π(b−hi) = 0, v_π̄(b−hi) = 1。
このとき:

- B₁+2hy₂i = (t+hi)(b+hi): v_π = 2, v_π̄ = 0 ⟹ **π² | B₁+2hy₂i**
  （π̄ では割れない——p ∤ B₁ ∧ p ∤ y₂、補題 1 と整合）。
- A₁+2hy₁i = (t+hi)(b−hi): v_π = 1, v_π̄ = 1 ⟹ 成分ごと p で割り切れ
  （p | A₁ ∧ p | y₁ と整合）、商 w = (A₁+2hy₁i)/p は
  v_π(w) = 0 ∧ v_π̄(w) = 0（p と Z[i] で互い素）。

(b) p | t+b と仮定。補題 1 より p | B₁ ∧ p | y₂ より
B₁+2hy₂i = (t+hi)(b+hi) は π と π̄ の両方で割り切れる。
same-side（π | b+hi）と仮定すると v_π̄((t+hi)(b+hi)) = 0+0 = 0 で矛盾。
よって π | b−hi（cross）: v_π(A₁+2hy₁i) = v_π((t+hi)(b−hi)) = 1+1 = 2
より **π² | A₁+2hy₁i**、B₁+2hy₂i = (t+hi)(b+hi) は v_π = v_π̄ = 1 で
成分ごと p 割り切り・商は p と互い素。∎

### 系 2.1（α, β, m パッケージ）

(a) の場合、**α := (t+hi)/π, β := (b+hi)/π** はガウス整数で
（π | t+hi, π | b+hi の厳密割り算）、

- **Norm(α) = u/p, Norm(β) = v/p**
- **α−β = (t−b)/π = π̄·m, m := (t−b)/p ∈ Z∖{0}**
- **B₁+2hy₂i = π²·αβ, A₁+2hy₁i = p·αβ̄**（αβ̄ は p と互い素）

(b) の場合は **β' := (b−hi)/π** とおくと
**α+β' = π̄·m', m' := (t+b)/p ∈ Z∖{0}**、Norm(β') = v/p、
A₁+2hy₁i = π²·αβ'、B₁+2hy₂i = p·αβ̄'。

## 系 3: D3x11-STRUCTURE（全称・証明済み）

K3470 定理 8 の危険シナリオ **D3x11**（Q 外素数は q ただ一つ、
v_q(M) = 2、(v_q(q₀), v_q(q₁)) = (1,1)、B < 4/3）を仮定する。
このとき q | g・q ∤ Q より q | W・q | t−b（K3470 定理 4・系 4.2）、
v_q(u) = v_q(v) = 1 なので定理 2(a) が適用できて:

**q = ππ̄ と分解すると π | t+hi かつ π | b+hi が強制（same-side）で、
α = (t+hi)/π, β = (b+hi)/π に対し**

- **Norm(α) = u/q = d·s₀ と Norm(β) = v/q = (Q/d)·s₁ はともに
  Q-smooth**（D3x11 仮定。s₀, s₁ は K3470 定理 1 の三分法における
  端 boost 積: s₀ は p^e ∥ d の素数のみ、s₁ は p ∤ d の素数のみから成分を持つ）
- **α−β = π̄·m, m = (t−b)/q ≠ 0**
- **π² | B₁+2hy₂i = π²·αβ**、**A₁+2hy₁i = q·αβ̄**（αβ̄ は q と互い素）

すなわち **D3x11 は「同じガウス素数 π が t+hi と b+hi の両方を割り、
商 α, β のノルムがともに Q-smooth で、差が π̄ の実数倍」という
same-side 構成に完全に還元される**。cross 構成は全称的に不可能
（定理 2(a) の kill）。これが D3x11 シナリオに対する最初の構造定理であり、
K3470 未解決 (1)(iii) の排除対象は
「Q-smooth ノルムを持つ α, β ≠ α+π̄m という S-unit 型の組の非存在」
に純化された。

## 機械検証（gausspair-check.js、h ≤ 299999、1,146,855 候補）

BigInt 厳密ガウス整数演算（Cornacchia で π = a+ci を構成し、
π | x+yi ⟺ p | xa+yc ∧ p | ya−xc、π² | z ⟺ p² | z·π̄² の両成分、
α·π = t+hi・Norm(α) = u/p・α−β = π̄m の恒等式検証）により:

- **shared-coverage**（g の素因数がすべて primes(Q) ∪ primes(W) に
  あることの候補ごとの検証: ∏ p^min(v_p(u),v_p(v)) = g）: 違反 0。
- **EXACT-ONE-OF・p ∤ h・p ∤ k・W-source ⟹ t−b・t+b ⟹ Q**: 違反 0。
- **AB-DICHOTOMY**: shared 素数インスタンス **368,830**
  （t−b 側 167,533 = Q-t−b 102,401 + W-t−b 65,132、
  t+b 側 201,297 = Q-t+b）すべてで違反 0。
- **GAUSS-PAIR**: v_p(u) = v_p(v) = 1 のインスタンス **265,694**
  （t−b 側 same-side 強制 121,893・t+b 側 cross 強制 143,801、
  W-source 49,060・Q-source 216,634）すべてで違反 0。
  π² 割り切り・成分ごと p 割り切り + 商の p との互い素・
  α/β の厳密代数すべて検証済み。
- **h ≤ 99999 の計数は K3469 census と完全一致**
  （93089 shared 候補・83221 Q / 17829 W・54765+28456+0・17829+0）—
  3 実装目の独立一致。
- 代表例: h = 67, F = 442（W-source, p = 5, π = 2+i）:
  α = 163−48i（Norm = 28873 = 13·2221）, β = 547−240i
  （Norm = 356809 = 509·701）, m = −192。
  h = 4059, F = 332978（Q = 5741² 帯の唯一の候補、shared 5741,
  Q-source t−b 側）: m = −12（全 (1,1) t−b インスタンスで最小の |m|）。
- min |m|: 帯ごとに 12（h ≤ 99999）・588・1754。

## 未解決

1. **D3x11 の完全排除** = 系 3 の還元先: Q-smooth ノルムの
   α, β（α−β = π̄m ≠ 0・帯の制約付き）の非存在。
   S-unit 方程式型（Thue–Mahler 流）で、初等合同式では
   q | W の代数が自動的に充足される以上の武器が必要。
   h ≤ 299999 で 0 件（K3470 qparam-check の D3x11 クラスと整合）。
2. **GAUSS-PAIR の高付値版**: v_p(u) = v_p(v) = 2 以上の shared 素数
   （例: h = 119, g = 13²）でのペアリングの一般則。
   v_π(t+hi) と v_π(t−hi) の配分が (a,0) 型に限られるか
   （(a−1,1) 型は p | t ∧ p | h を強制するか）は自明でない。
3. **min |m| = (b−t)/(2q) の下界**: (1,1) W-source で |m| ≥ 1 は
   自明だが、|m| が小さい候補の特徴付け（h = 4059 の m = 12 は
   Q = p² 帯と偶然か）は未解析。

## スコープと注意

- 補題 1・定理 2・系 3 は Family A・j=1・h ≡ 3 mod 4 での全称・初等証明付き。
  機械検証は証明の転写ミスに対する独立検証であり、有限計算を
  全称の根拠にはしていない。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
