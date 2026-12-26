---
id: K3469
title: "RICHNESS-FLOOR: ガウスroster軌道注入 2·inClass ≤ R・Z3因子構造 (Z3-FACTOR-FREE / Z3-REDISTRIBUTE)・OCTO-CLASS R ≥ 16・R=16⟹witness・h≤99999 census"
kind: theorem
status: proved
topics:
  - family-equation
  - class-structure
  - divisor-theory
  - gaussian-integers
  - ladder
aliases:
  - RICHNESS-FLOOR
  - FILTER-BOUND
  - Z3-FACTOR-FREE
  - Z3-REDISTRIBUTE
  - OCTO-CLASS
  - EXCESS-BEYOND
relations:
  - depends_on K3466
  - depends_on K3467
  - depends_on K3468
  - sharpens K3468 unres richness-correlation
  - partially_answers K3468 unres ray-excess-divisor-theory
  - refuted_by K3473 unres 1 (1820Z, PRP条件付き: shared-split R = 12 < 16 の 21 候補)
artifacts:
  - research/experiments/richfloor-1500z-20261226/
scope:
  h: all (proof), 3..99999 (machine)
  j: 1 (proof and machine)
evidence:
  - type: hand-proof
    claims: [FILTER-BOUND, Z3-FACTOR-FREE, Z3-REDISTRIBUTE, OCTO-CLASS]
  - type: full-enumeration
    tool: richness-floor.js (h≡3 mod 4, h<=99999: 312176 candidates, theorem violations 0, min R=16, R=16 => witness 784/784 all g=1 (r1,r2)=(4,4), failure => R>=32 (R=32 only h=5615, rest >=64), R in {6..14} absent, filter-full 0, r1,r2>=4, t^2+h^2 square 4 cases all witnesses, gcd g1/gSplit/gInert = 219087/93089/0, shared-split min R=20; failure ic-dist {4:883,5:13,6:1} identical to K3468 CONIC-99999)
    claims: [FILTER-BOUND machine check, finite laws]
  - type: full-enumeration
    tool: z3free-check.js (h<=9999 and 10003..99999: 312176 candidates, actual Gaussian divisibility of Z3 by t±hi, b±hi false everywhere AND the four hand-proof punchlines false everywhere, mismatch 0)
    claims: [Z3-FACTOR-FREE machine check]
  - type: constructive-verification
    tool: z3redist-verify.js (h<=9999 and 10003..99999: 312176 candidates, X built by greedy exponent assignment, X*Y = Z3 exact, N(X)=t^2+h^2, N(Y)=b^2+h^2, X not associate to t±hi, Y not to b±hi, violations 0)
    claims: [Z3-REDISTRIBUTE machine check]
  - type: full-enumeration
    tool: excess-beyond.js (h<=99999: g=1 failures 463, excess points 467, structural-product matches both=0, inA-only 28, inB-only 11, neither 428)
    claims: [EXCESS-BEYOND finite law]
---

# RICHNESS-FLOOR: ガウス roster の軌道構造と richness 下界

## 記号（K3466/K3467/K3468 と共通）

Family A（j=1）: k = h+1, R_N = 2k²−2k+1, N = kR_N。pre-ladder
候補は famBand（window → parity → A1-odd → primitivity → kdiv → mn）、
h ≡ 3 mod 4（帯）。F = t+k（window: F ≥ 2k, F² < N, F | N）、
G = b+k = N/F、t = F−k、b = G−k。A1 = tb+h²（奇）, y1 = (b−t)/2,
y2 = (t+b)/2, A2 = A1−2h², A3 = A1−2kh² < 0（A3-NEG）,
y3 = kh−y2, M = (t²+h²)(b²+h²) = A1² + (2hy1)²。
good pair: (o,y), o 奇 ≥ 1, y ≥ 1, o² + (2hy)² = M。
inClass = good pair の個数、witness ⟺ inClass = 3（標準点
Z1 = (A1,y1), Z2 = (A2,y2), Z3 = (|A3|,y3) のみ）。
Y3-AUTO（K3466）: Z3 は常に good pair ⟹ inClass ≥ 3。

**R(M) := ∏_{p ≡ 1 (mod 4), p^e ∥ M} (e+1)**（M のガウス richness）、
r₁ := R(t²+h²), r₂ := R(b²+h²)。

前提として常用する不等式（すべて famBand 条件から従う）:

- t ≥ k（window F ≥ 2k）、t 偶・b 偶・h 奇、b ≥ t+2（y1 ≥ 1）⟹ b > k。
- **b < h²**: b = N/F − k ≤ kR_N/(2k) − k = R_N/2 − k = k²−2k+1/2
  ⟹ b ≤ k²−2k = h²−1。
- k−1 = h、k−h = 1。

## 補題 0: NO-INERT（全称・証明済み）

**primitivity gcd(A1, 2h) = 1 は gcd(t,h) = gcd(b,h) = 1 を含む。**
したがって t²+h²・b²+h² の素因数はすべて ≡ 1 (mod 4) であり、
M もそうである（2 を含まない: M 奇）。

### 証明

p | gcd(t,h) ⟹ p | tb+h² = A1 かつ p | h ⟹ p | gcd(A1, h)、
primitivity（h 奇なので gcd(A1,2h) = 1 ⟹ gcd(A1,h) = 1）に反する。
b についても同様。p ≡ 3 (mod 4) が x²+h² を割る（x = t or b）と
−1 が mod p の QR でないことから p | x, p | h ⟹ p | gcd(x,h) = 1
で矛盾。t 偶・h 奇より t²+h² は奇。∎

系: r₂(n) := #{γ ∈ Z[i] : N(γ) = n}（roster サイズ）は
n ∈ {t²+h², b²+h², M} に対し **r₂(n) = 4·R(n)**（inert 素因数なし・
奇のときの標準公式）。

## 定理 1: FILTER-BOUND（全称・証明済み）

**2·inClass ≤ R(M)。**

### 証明

good pair (o,y) ↔ roster 要素 γ = o + 2hy·i（N(γ) = M,
Re 奇 ≥ 1, Im > 0）。γ を good pair 型とし、
8 元 {±γ, ±iγ, ±γ̄, ±iγ̄} を調べる（I := Im γ = 2hy > 0、偶）:

- −γ, −γ̄: Re < 0 ✗。iγ = (−I, o): Re < 0 ✗。
  −iγ = (I, −o): Im < 0 ✗。γ̄, −γ̄ の Im ≤ 0 ✗。
- iγ̄ = (I, o): Re = I は偶、good pair 型は Re 奇 ✗。
- −iγ̄ = (−I, −o): Re < 0 ✗。

よって good pair 型は各 8 元中ちょうど γ のみ。また γ の
stabilizer（{±1,±i} × {id, conj} の中）は自明: −γ = γ 不可能、
iγ = γ ⟹ γ = 0、γ̄ = γ ⟹ I = 0（I ≥ 2）、iγ̄ = γ ⟹ (I,o) = (o,I)
⟹ o = I（奇 = 偶）✗、他も同様。ゆえに good pair 型 γ の軌道は
8 つの相異なる roster 要素からなり、good pair 同士は軌道を共有
しない。roster は 4R(M) 個（補題 0）なので

**8·inClass ≤ |roster(M)| = 4R(M) ⟹ 2·inClass ≤ R(M)。** ∎

### 系

- Y3-AUTO と併せて全候補で **R ≥ 6**。
- 失敗（inClass ≥ 4）⟹ **R ≥ 8**。
- **R = 6 ⟹ inClass = 3 ⟹ witness**、R = 8 ⟹ inClass ≤ 4。

## 定理 2: Z3-FACTOR-FREE（全称・証明済み）

γ := |A3| + 2hy3·i（= −Z̄3、N(γ) = M）とおく。このとき
**t+hi, t−hi, b+hi, b−hi のいずれも γ を割らない**
（Z3 = −γ̄ なので、共役で閉じた集合 {t±hi, b±hi} については
Z3 を割らないことと等価）。

### 証明

2 部判定: (x+yi) | γ ⟺ x²+y² | Ox+Iy かつ x²+y² | Ix−Oy
（γ·conj(x+yi) の実部・虚部がともに x²+y² の倍数であること）。
D := t²+h², E := b²+h² とおく。gcd(2h², D) = gcd(2h², E) = 1
（D, E 奇、gcd(h, D) = gcd(h, t²) = 1、E も同様; 補題 0）。
各場合で一部の mod 剰余を計算する（t² ≡ −h² mod D、
b² ≡ −h² mod E を使用）:

1. **(t+hi) | γ ⟹ D | It − Oh ≡ 2h²(kt−h²) (mod D)**
   ⟹ D | kt−h²。しかし 0 < kt−h² < D:
   kt ≥ k² > h²、かつ kt ≤ t²（t ≥ k）より kt−h² < t² < D。✗
2. **(t−hi) | γ ⟹ D | Ot − Ih ≡ 2h²(kt+b−kh) (mod D)**
   ⟹ D | kt+b−kh。しかし 0 < kt+b−kh < D:
   kt−kh = k(t−h) ≥ k > 0 で b > 0。上側は kt ≤ t² と b < h²
   （前提）より kt+b−kh < t² + h² = D。✗
3. **(b+hi) | γ ⟹ E | Ib − Oh ≡ 2h²(kb−h²) (mod E)**
   ⟹ E | kb−h²。しかし 0 < kb−h² < E:
   b > k より kb > k² > h²、かつ kb < b²（k < b）より
   kb−h² < b² < E。✗
4. **(b−hi) | γ ⟹ E | Ob − Ih ≡ 2h²(kb+t−kh) (mod E)**
   ⟹ E | kb+t−kh。しかし 0 < kb+t−kh < E:
   kb−kh = k(b−h) > 0（b > h）で t > 0。上側は
   kb+t−kh = k(b−h)+t < k(b−h)+b（t < b）
   = kb−kh+b < kb（b < h² < kh より b−kh < 0）
   < b²+h²（判別式 k²−4h² = −3h²+2h+1 < 0 により
   b²−kb+h² > 0 は全 b で成立）。✗

各剰余計算の確認（例: 場合 1）: It − Oh =
t(2kh²−h(t+b)) − h(2kh²−tb−h²)
= 2kth² − ht² − htb − 2kh³ + htb + h³
= 2kth² − ht² − 2kh³ + h³
≡ 2kth² + h³ − 2kh³ + h³ = 2h²(kt − h²) (mod D)。∎

（機械検証 z3free-check.js は、実際のガウス整除とこの 4 つの
punchline kt−h², kt+b−kh, kb−h², kb+t−kh の非成立を
19011 候補全件で確認し、不一致 0 を報告する。）

## 定理 3: Z3-REDISTRIBUTE（全称・証明済み）

**Z3 は Z3 = unit·X·Y と分解され、N(X) = t²+h², N(Y) = b²+h²、
X ≁ t±hi, Y ≁ b±hi**（≁ は unit 差を除いて等しいこと、
すなわち同伴であることの否定）。

### 証明

γ ∈ roster(M)（Y3-AUTO）。補題 0 より M の素因数はすべて
≡ 1 (mod 4) で split。各 p | M に対し p = π_p·π̄_p を固定し、
γ の指数 a_p := v_{π_p}(γ), ā_p := v_{π̄_p}(γ) とおくと
a_p + ā_p = e_p（M での p の指数）= e_p^(A) + e_p^(B)
（e^(A), e^(B) は t²+h², b²+h² での指数）。

X := ∏_{p | t²+h²} π^{x_p}·π̄^{x̄_p}, ただし
**x_p := min(a_p, e_p^(A)), x̄_p := e_p^(A) − x_p**。
割当て可能性: x̄_p ≤ ā_p ⟺（a_p ≥ e^(A) のとき x̄_p = 0 ✓;
そうでなければ e^(A) − a_p ≤ ā_p、これは
e^(A) ≤ a_p + ā_p = e_p から従う）✓。同様に x_p ≤ a_p ✓。
よって **X | γ** であり、N(X) = ∏ p^{x_p+x̄_p} = t²+h²。
Y := γ/X ∈ Z[i] は N(Y) = M/(t²+h²) = b²+h²。

X ~ t±hi ならば (t±hi) | X | γ で定理 2 に矛盾。
Y ~ b±hi ならば (b±hi) | X·Y = γ で定理 2 に矛盾。∎

（機械検証 z3redist-verify.js はこの貪欲割当てで X を陽に構成し、
X·Y = γ・ノルム・非同伴を 19011 候補全件で精確検証する。）

### 系 3.1: r₁ ≥ 3, r₂ ≥ 3

roster(t²+h²) は corner 同伴類（t+hi の同伴類 4 元と
t−hi の同伴類 4 元、t+hi ≁ t−hi なので相異なる）と X の同伴類
（4 元）を含む ⟹ 4r₁ ≥ 12 ⟹ **r₁ ≥ 3**。r₂ も同様。
**r₁ = 3 ⟺ t²+h² = p²**（単一 split 素数の 2 乗）。

## 定理 4: OCTO-CLASS（条件付き・証明済み）

gcd(t²+h², b²+h²) = 1 かつ t²+h², b²+h² が平方数でないならば、
16 個の積 {t+hi, t−hi, X, X̄} × {b−hi, b+hi, Y, Ȳ} は
**pairwise 非同伴**であり、したがって **R(M) ≥ 16**。

### 証明

(1) A 側 4 代表の pairwise 非同伴:
- t+hi ≁ t−hi: u(t−hi) = t+hi は u ∈ {±1, ±i} のどれでも
  不可能（u = 1 なら h = −h、u = i なら t = h ≠、他も同様）。
- t±hi ≁ X: 定理 2。
- X ≁ X̄: X = u·X̄ とすると X² = u·N(X) = u·(t²+h²)。
  u = ±1 なら X² = ±(t²+h²) は実 or 純虚 ⟹ t²+h² = □（仮定で
  排除）。u = ±i なら X² = ±i(t²+h²) ⟹ (a²−b²) + 2abi の
  比較で a² = b², 2ab = t²+h² ⟹ t²+h² = 2a² = 2□ だが
  t²+h² は奇。✗

(2) B 側も同様（b±hi ≁ Y は定理 2、Y ≁ Ȳ は平方仮定）。

(3) 積の一意性: A_i·B_j = u·A_i'·B_j' とし、Z[i] の素因子分解
（UFD）で比較する。A 側要素の素因子は t²+h² の素因数の上の
ガウス素素数のみ、B 側は b²+h² の上のみに支持され、
gcd = 1 により互いに素。よって指数比較は A 側・B 側で独立に
A_i ~ A_i' ∧ B_j ~ B_j' を強制し、(1)(2) より (i,j) = (i',j')。∎

(4) 16 個はすべて roster(M) に属し（N(A·B) = M）、pairwise
非同伴 ⟹ 相異なる 16 個の同伴類 ⟹ |roster(M)| ≥ 16·4 = 64
= 4R(M) ⟹ **R(M) ≥ 16**。∎

### 系 4.1: R = 16 の構造

g = 1（gcd = 1）かつ非平方で R = 16 なら roster(M) = 64 元は
ちょうど 16 積の同伴類で埋まる。すなわち**すべてのクラス要素は
構造積 A_i·B_j の同伴**である。h ≤ 99999 では R = 16 の 784 候補は
すべて g = 1・(r₁,r₂) = (4,4)（4 = (e+1) の形から非平方は自動）
で、EXCESS-BEYOND（下記）と合わせて witness であることが
構造的に説明される。

## 有限法則（h ≤ 99999、312176 候補の全数列挙）

- **R ≥ 16 everywhere**（最小 h=15, F=74, t=58, b=88）。
  R ∈ {6,8,10,12,14} は不在。**R = 16 ⟹ witness（784/784）**、
  すべて g = 1・(r₁,r₂) = (4,4)。
- **失敗 ⟹ R ≥ 32**（最小かつ唯一の R=32: h=5615, F=42072,
  t=36456, b=8413002, ic=4, r=(4,8), g=1。残り 896 失敗は
  R ≥ 64）。失敗の ic 分布 {4:883, 5:13, 6:1} は K3468 の
  CONIC-99999 と完全一致（独立実装の相互検証）。
- **r₁ ≥ 4, r₂ ≥ 4 everywhere**。t²+h² = □ は 4 件のみ
  （h=2783 t=7056, h=7279 t=31080, h=20943 t=1297576,
  h=27839 t=229680、いずれも witness、r₁ = 27, 27, 27, 25）、
  b²+h² = □ は 0 件。r₁ = 3（⟺ t²+h² = p²）は不在。
- **filter full（2·inClass = R）は 0 件**（312176/312176 で 2ic < R）。
- gcd(t²+h², b²+h²) の分布: g = 1 が 219087、shared split 素数を
  含むもの 93089（29.8%）、**inert 0 件**（補題 0 で自動）。
  shared-split の最小 R = 20（h=119, g=169）。
- **EXCESS-BEYOND**: g = 1 の失敗 463 候補の過剰点 467 個の
  うち、構造積（A 側 4 代表 × B 側 4 代表の同伴）に一致する
  ものは **0 個**（both = 0。inA-only 28, inB-only 11, neither 428）。
- Z3-FACTOR-FREE（整除 0 件・punchline 0 件・不一致 0）と
  Z3-REDISTRIBUTE（構成検証 viol = 0）も h ≤ 99999 全数で再確認。

## 未解決

1. **shared-split（g > 1）での R ≥ 16**: OCTO-CLASS の証明は
   gcd = 1 で崩れる。観測では shared-split の最小 R = 20。
   twist（共有素数の指数交換）を許した積の個数の下界評価が必要。
   **1820Z 更新（K3473）**: Q = p² 帯メンバー 42
   （h ≈ 2.1×10⁶³）で shared-split かつ R = 12 の候補が
   21 件（PRP 条件付き）見つかり、この予想の反例候補となった。
   R = 12 = 4R(Q) なので R ≥ 4R(Q) 側の法則は破れない。
2. **r₁ ≥ 4 / r₂ ≥ 4**: **解決**（K3470 系 6.1 として全称証明。
   Q-PARAM パラメタ化 F = cd で u = p² ⟺ q₀ = d は判別式
   Q − c²h² < 0、v = p² ⟺ q₁ = Q/d は判別式 c²(Qc² − k²h²) < 0
   により排除。qparam-check.js で 312176 候補・違反 0）。
3. **失敗 ⟹ R ≥ 32**: 証明済みは R ≥ 8（定理 1 の系）。
   h ≤ 99999 では 32 が最小かつ 1 件のみ。EXCESS-BEYOND の
   全称化（下記 4）と「R = 8..30 での失敗不存在」に分解される。
4. **EXCESS-BEYOND の全称定理化**: 過剰点が構造積の同伴に
   ならないことの証明。g = 1 では過剰点の A 側・B 側 profile の
   少なくとも一方が 4 代表から外れることの除数論的証明。
5. **（K3468 から継続）ray 過剰の除数論的特徴付け**: R 特徴量は
   失敗/witness の分離を強めたが、過剰点の個数・位置の
   特徴付けまでは至っていない。

## スコープと注意

- 定理 1–4 は Family A・j=1・h 奇（帯は h ≡ 3 mod 4）での
  全称・初等証明付き。機械検証は証明の転写ミスに対する独立検証
  であり、有限計算を全称の根拠にはしていない。
- 有限法則（R = 16 ⟹ witness、失敗 ⟹ R ≥ 32、r₁ ≥ 4、
  EXCESS-BEYOND、filter full 0 件）は h ≤ 99999 全数による
  強い有限証拠であって全称ではない。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。
