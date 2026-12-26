# kfam: K-2ADIC（h 奇偶と k mod 4 の完全双対）+ KSCAN-EQUIV + FAMA + K-DIV-H（h | k−1・k = jh+1）+ k ≥ 12 全称化 + J-PARITY-NEC/J-COVERAGE（j ≤ 8 族の被覆）

- 日時: 2026-12-26 1113Z（fastlane 高速レーン・単独セッション）
- 前段: K3418（EQ-GAP2-GEN）・K3422（DMIN-DICHOTOMY）・K3432（MN-REDUCE・CASEA-WINDOW・mscan 完全列挙・1831 witness）・K3433（CASEB-EMPTY・K-DIV・ROSTER-EXACT・commit 0491554e）
- 本キットの検証器: `scripts/kfam.js`（equiv/fama/klow）+ `scripts/kmod.js`（合同系の有限全列挙）+ `scripts/kstage.js`（生の双一次解の段階別集計）+ `scripts/duality.js`（1831 witness への双対性検査）+ `scripts/famacross.js`（Family A vs published roster）+ `scripts/whyks.js`（verifyTB の失敗段階トレーサ・published ksolve.js v2 に whyTB 追加のみ）
- 入力データ: K3432 出版済み `research/experiments/dmin-mnscan-1015z-20261226/outputs/mscan-{2-3,4-60,61-90,91-120}.json`（BCAP=0・1831 witness）

## 概要

K3433 の K-DIV で確定した kscan 方程式を土台に、**k の 2 進構造を完全に決定した**。

1. **K-2ADIC（全称・初等・主定理）**: すべての原始 (−h,h,0) 三点点組
   （標準配置・クラスサイズ不問）に対し
   **h 奇 ⟹ k ≡ 0 (mod 4)、h 偶 ⟹ k ≡ 1 (mod 4)**。
   特に k ≡ 2, 3 (mod 4) は大域的に不可能で、**k ≥ 4 は全称**（K3433 の k ≥ 2 から改善）。
   1831 witness 全件がこの双対性を無違反で満たす（h 奇 884 個すべて k ≡ 0、h 偶 947 個すべて k ≡ 1）。
2. **KSCAN-EQUIV（全称補題）**: kscan 方程式の整数解（k | tb 付き）と MN 系の
   正の整数解が完全に一致し、disc = (n−m)²・y3 = kh − y2・m < 2h²（Case A）は
   すべて自動的に従う。よって kscan は幾何フィルタ以前の**完全な構造記述**である。
3. **FAMA（Family A = k = h+1 の全解決）**: 帰着は
   **(t+h+1)(b+h+1) = (h+1)(2h²+2h+1)**（kscan 方程式の左辺の h² が約分
   される。N_h = (h+1)(h²+(h+1)²) は near-square）。必要条件 **h ≡ 3 (mod 4)** が全称定理になる
   （h 偶 → A1 偶、h ≡ 1 mod 4 → パリティ違反）。
   h ≤ 200 で被覆帯 27（すべて ≡ 3 mod 4）・witness 84 個を完全特定し、
   うち **33 個（11 帯・h ∈ {127,…,191}）は roster 範囲 h ≤ 120 の外の新 witness**
   で KERNEL-DMIN-EQ の witness 範囲を h = 191 まで拡大する。
   幾何フィルタ全通過でもクラスサイズ ≠ 3 で落ちる反例 4 件（h=127,163）を
   併せて特定した。
4. **k ≤ 11 の完全な地上絵図（h ≤ 2000・有限計算）**: 残存可能ケースは
   k ∈ {4,8}（h 奇のみ）・k ∈ {5,9}（h 偶のみ）の 4 タイプのみで、
   完全幾何生存者は h ∈ {2..2000} 全域で **(h,t,b,k) = (2,5,9,9) の 1 個のみ**
   （クラスサイズ 4 で非 witness・h=2 空名簿と整合）。
5. **K-DIV-H（全称・初等）**: 原始 kscan 解は **h | k−1、k = jh+1**。
   線形恒等式 (k−1)A1 + kh(t+b) = (2k²−1)h² と原始性 gcd(A1,2h)=1 から
   3 行で従う。系 J-FAM-REDUCE: kscan 方程式は
   (jt+jh+1)(jb+jh+1) = (jh+1)((jh+1)²+(jh)²) に簡約（FAMA-STRUCT の
   j=1 特殊化を含む全 family の帰着）。1831 witness 全件で 0 違反。
6. **k ≥ 12 の全称化**: K-DIV-H で k ≤ 11 は 27 対 (h,k) に還元し、
   各対で kscan 方程式の全解を完全列挙して**全滅**を確認。
   **全 witness で k ≥ 12**（roster kmin = 12 が全称定理に昇格）。
   最小 k=12 は h | 11 より h=11・j=1、すなわち Family A 最小被覆帯と
   構造的に特定される。
7. **J-PARITY-NEC（全称系）+ J-COVERAGE（j ≤ 8・h ≤ 200）**:
   h 奇 ⟹ j奇 かつ jh ≡ 3 (mod 4)、j 偶 ⟹ h 偶（FAMA-NEC の一般化）。
   j ≤ 8 の族被覆走査で 391 witness（うち名簿と完全一致の 196・
   h ∈ {121..200} の新 195）・J-FAM-REDUCE の独立検証として
   名簿 j ≤ 8 スライスの完全再現を確認。

## 記号と前提（すべて K3432/K3433 出版済み）

原始 (−h,h,0) 三点点組（標準配置）から h-gap ペア (t,b)（t = y2−y1 > h,
b = y2+y1 > t, t ≡ b mod 2）を経て MN 系 m+n = (t+h)(b+h), mn = 2h²tb。
K3433 K-DIV: k := (y2+y3)/h ∈ Z, k ≥ 2, y3 = kh−y2, m·k = tb, n = 2kh²,
A1 = tb+h² は奇（奇中心）、原始性 gcd(A1, 2h) = 1、そして kscan 方程式

```
P := (k−1)t + kh,  Q := (k−1)b + kh,  C_k := 2k²−2k+1,
P·Q = k·h²·C_k                                   … (E)
```

## 定理 1: KSCAN-EQUIV（全称）

**主張.** h ≥ 1, k ≥ 2, t ≡ b (mod 2) とする。次は同値。

- (L) MN 系の正の整数解 (m,n) が存在し k = tb/m（K-DIV の k）。
- (K) k | tb かつ (E)。

**(K) ⟹ (L) の証明.** (E) を展開して (k−1) で割ると（k ≥ 2）:

```
(k−1)·tb + kh(t+b) = kh²(2k−1)                    … (*)
```

m := tb/k, n := 2kh² とおく。k·U（U := (t+h)(b+h) = tb + h(t+b) + h²）は

```
k·U = k·tb + kh(t+b) + kh² = k·tb + [kh²(2k−1) − (k−1)tb] + kh² = tb + 2k²h²
```

（途中 (*) を使用）。よって k·U = k(m+n)、すなわち **U = m+n**。また
mn = (tb/k)(2kh²) = 2h²tb。disc = U² − 4mn = (n−m)² は**自動的に平方**。
master quadratic の根 y3± = [tb+h² − h(t+b) ± (n−m)]/(4h) のうち

```
y3+ = kh − y2   （y2 = (t+b)/2）
```

は 4h(kh−y2) = 4kh² − 2h(t+b) = (n−m) + tb + h² − h(t+b) + 2(n+m−tb−h²+h(t+b)) …
の代わりに、U = m+n を代入した恒等的変形で従う（要は
tb+h²+h(t+b) = U = m+n を根公式に代入するだけ）。よって **y3 の整数性も自動**。
さらに (*) より (k−1)tb < kh²(2k−1) より

```
m = tb/k < h²(2k−1)/(k−1) = h²(2 − 1/(k−1)) < 2h²
```

で **Case A も自動**（CASEB-EMPTY と整合：kscan の世界に Case B は存在しない）。
∎

（(L) ⟹ (K) は K3433 K-DIV。幾何フィルタ（原始性・順序・クラスサイズ 3）は
この同値の外側にあり、verifyTB が担う。）

**機械検証** (`outputs/equiv-2-60.json`): h ∈ {2..60} で
mscan 型完全候補列挙（Case A 帰着・幾何フィルタのみ・クラスサイズ前）と
kscan 型 t-走査（k ≤ 200）の候補集合が (t,b) で完全一致。
順方向は全候補に BigInt で (E) を直接照合（fwdFail = 0・59 帯すべて）、
逆方向は不一致 0（revFail = 0）。

## 定理 2: K-EVPAR（全称）: h 奇 ⟹ k 偶

**証明.** h 奇とする。A1 = tb + h² 奇（奇中心定理）かつ h² 奇より tb は偶。
t ≡ b (mod 2) より **t, b はともに偶**。k が奇と仮定する（背理法）。
P = (k−1)t + kh において t = 2t₁ なら (k−1)t = (k−1)·2t₁ ≡ 0 (mod 2(k−1)) より

```
P ≡ kh (mod 2(k−1)),   Q ≡ kh (mod 2(k−1))
⟹ PQ ≡ k²h² (mod 2(k−1))
```

一方 PQ = kh²C_k（(E)）なので

```
0 ≡ kh²C_k − k²h² = kh²(C_k − k) = kh²(k−1)(2k−1)  (mod 2(k−1))
⟺  2 | kh²(2k−1)  ⟺  2 | h
```

（k, 2k−1 は奇）。これは h 奇に矛盾。∎

## 定理 3: K-EVEN2MOD4（全称）: k ≡ 2 (mod 4) は不可能

**証明.** k 偶 ⟹ k−1 奇 ⟹ t = (P−kh)/(k−1) ≡ P − kh ≡ P (mod 2)（kh 偶・奇数で
割る割り算の偶奇保存）。よって t ≡ b (mod 2) ⟺ **P ≡ Q (mod 2)**。
v₂(PQ) = v₂(k h² C_k) = 1 + 2v₂(h) ≥ 1（C_k は奇・k ≡ 2 mod 4）。
PQ 偶より P,Q はともに奇でない。P ≡ Q (mod 2) より混合も不可、よって
**P,Q とも偶** ⟹ v₂(PQ) ≥ 2 ⟹ 1 + 2v₂(h) ≥ 2 ⟹ **h 偶**。
すると t ≡ P ≡ 0, b ≡ 0 (mod 2) ⟹ tb ≡ 0 (mod 4)、h² ≡ 0 (mod 4) より
A1 = tb + h² ≡ 0 (mod 4) は偶。奇中心に矛盾。∎

## 定理 4: K-CONG3MOD4（全称）: k ≡ 3 (mod 4) は不可能

**証明.** k 奇 ⟹ h 偶（定理 2 の対偶）。h = 2h₁ とおく。
P = (k−1)t + 2kh₁ = 2(mt + kh₁)（m := (k−1)/2 は **奇**・k ≡ 3 mod 4）より
P′ := P/2 = mt + kh₁, Q′ := Q/2 = mb + kh₁ とおけば

```
P′Q′ = PQ/4 = k h² C_k / 4 = k C_k h₁²           … (†)
```

A1 奇 ⟺ tb 奇（h² ≡ 0 mod 4）⟺ **t, b とも奇**（パリティ）。
t 奇 ⟹ P′ − kh₁ = m·t ≡ m (mod 2m)（m·奇数 ≡ m mod 2m）より

```
P′ ≡ kh₁ + m (mod 2m = k−1),   Q′ ≡ kh₁ + m (mod k−1)
⟹ P′Q′ ≡ (kh₁+m)² = k²h₁² + 2kmh₁ + m² ≡ h₁² + 0 + m²  (mod 2m)
```

（k = 2m+1 ≡ 1, 2kmh₁ = 2m·k·h₁ ≡ 0 mod 2m）。一方 (†) と
k ≡ 1 (mod 2m), C_k = 2k²−2k+1 ≡ 2−2+1 = 1 (mod 2m) より
**P′Q′ ≡ h₁² (mod 2m)**。両者を合わせて

```
h₁² + m² ≡ h₁² (mod 2m)  ⟹  2m | m²  ⟹  2 | m
```

は m 奇（k ≡ 3 mod 4）に矛盾。∎

## 定理 5: K-C0MOD4-hEVEN（全称）: k ≡ 0 (mod 4) ⟹ h 奇

**証明.** k ≡ 0 (mod 4), h 偶と仮定。定理 3 と同じく t ≡ P (mod 2) かつ
パリティより P ≡ Q (mod 2)。v₂(PQ) = v₂(k) + 2v₂(h) ≥ 4 + 2 より PQ 偶、
P,Q はともに偶（両奇・混合は同一定理 3 の論法で不可）。
t ≡ P ≡ 0, b ≡ 0 (mod 2) ⟹ tb ≡ 0 (mod 4), h² ≡ 0 (mod 4) ⟹
A1 ≡ 0 (mod 4) 偶。奇中心に矛盾。∎

## 系: K-2ADIC（主定理）

- **h 奇** ⟹ k 偶（定理 2）⟹ k ≢ 2 (mod 4)（定理 3）⟹ **k ≡ 0 (mod 4)**。
- **h 偶** ⟹ k ≢ 0 (mod 4)（定理 5 の対偶）かつ k ≢ 2 (mod 4)（定理 3）⟹ k 奇
  ⟹ k ≢ 3 (mod 4)（定理 4）⟹ **k ≡ 1 (mod 4)**。

特に k = 2, 3 は不可能なので **k ≥ 4（全称）**。さらに
h 奇なら k ≥ 4、h 偶なら k ≥ 5。
k ≡ 0 (mod 4) ⟺ h 奇、k ≡ 1 (mod 4) ⟺ h 偶、という**完全双対**。

**1831 witness での検証** (`outputs/duality-1831.json`): 違反 0。
分布は h 奇 884 個（すべて k ≡ 0 mod 4）・h 偶 947 個（すべて k ≡ 1 mod 4）
の双峰のみ。既知の最小 k=12 witness (h,t,b) = (11,18,94) は h 奇・k = 12 ≡ 0
で双対性どおり。

## 定理 6: FAMA-STRUCT（全称）: Family A (k = h+1) の帰着

(E) に k = h+1 を代入すると k−1 = h, kh = h(h+1) なので

```
h²(t+h+1)(b+h+1) = (h+1)h²(2h²+2h+1)
⟹ (t+h+1)(b+h+1) = (h+1)(2h²+2h+1) =: N_h
```

（左辺の h² が約分される点に注意。N_h = (h+1)(2h²+2h+1) =
(h+1)(h²+(h+1)²) は near-square で、FAMA-COVERAGE の帯構造の源。
h=6 では唯一の候補 (F,G) = (17,35) ⟹ (t,b) = (10,28) が
A1 偶（FAMA-NEC の h 偶ケース）で落ち、帯が現れない。）
逆に、N_h = F·G (F < G), t := F−h−1 > h, b := G−h−1 > t, k = h+1 | tb を
満たす分裂は KSCAN-EQUIV で MN 解に復元される（完全な双方向）。

## 定理 7: FAMA-NEC（全称）: Family A witness は h ≡ 3 (mod 4) が必要

(i) **h 偶は不可**: N_h = (h+1)(h²+(h+1)²) は奇（h+1 奇・h²+(h+1)² 奇）。
よって F,G はともに奇 ⟹ t = F−h−1（奇−奇）は偶、b も偶 ⟹ tb ≡ 0 (mod 4)、
h² ≡ 0 (mod 4) ⟹ A1 偶で奇中心に矛盾。
(ii) **h ≡ 1 (mod 4) は不可**: v₂(h+1) = 1 ⟹ v₂(N_h) = 1 ⟹ F,G の偶奇は
混合 ⟹ t ≢ b (mod 2) でパリティ違反。
(iii) **h ≡ 3 (mod 4)**: v₂(h+1) ≥ 2 で F,G とも偶（またはとも奇の分裂も
パリティ上は可能）になり、矛盾なし。∎

（K-2ADIC との整合: h ≡ 3 mod 4 は奇 ⟹ k = h+1 偶 ⟹ k ≡ 0 (mod 4)。
実際、被覆帯 h ∈ {11,15,23,…} はすべて h ≡ 3 (mod 4)。）

## FAMA-COVERAGE（有限計算, h ≤ 200）: `outputs/fama-2-200.json`

- 候補（N_h の除数分裂 + 幾何フィルタ全通過）が出た帯は **27 帯**、すべて
  h ≡ 3 (mod 4): {11,15,23,31,43,55,59,67,71,75,83,91,95,103,107,119,
  127,131,143,151,155,159,163,171,175,179,191}。
- 候補合計 86、うち **84 が verifyTB で witness 成立**。h ≤ 120 の 51 個
  （16 帯）は published 完全名簿に全て含まれる（`outputs/famacross.json`:
  checked 51, missing 0, 16 帯すべて allInRoster。ROSTER-EXACT と独立整合）。
- **33 個は h ∈ {127,…,191} の 11 帯で、roster 範囲外の新 witness**
  （存在定理として KERNEL-DMIN-EQ の witness 範囲を h = 191 に拡大。
  h > 120 での完全性は主張しない）。
- **非 witness 反例 4 件**: (127,848,4136), (127,1824,2004),
  (163,206,23534), (163,414,15006) — すべて KSCAN-EQUIV の幾何フィルタを
  完全通過するにもかかわらずターゲットクラスの good pair が 4 または 6 個
  （クラスサイズ ≠ 3）で verifyTB 空応答（`outputs/nonwitness-why.json`:
  4 件とも stage = classSize）。Family A 候補が自動的に witness には
  ならないことの最初の明示例。

## k ≤ 11 の地上絵図（有限計算, `outputs/kstage-2-300.json`・`kstage-open-2-2000.json`）

生の双一次方程式（クラスサイズ以前）の段階別集計。R0 = 生の整数解、
R1 = 窓 + パリティ、R2 = +A1 奇、R3 = +原始性、R4 = 完全幾何（k | tb・
disc 平方・y3 恒等式・順序込み）。
（R0..R4 は本キットの内部フィルタ段階の名前で、K3438–K3440 の
root-2-integrality「R2」とは無関係。）

| k | R0 | R1 | R2 | R3 | R4 | 備考 |
|---|-----|-----|----|----|----|------|
| 2 | 1080 | 8 | **0** | 0 | 0 | 定理 3 どおり R2=0 |
| 3 | 1390 | 90 | **0** | 0 | 0 | 定理 4 どおり R2=0 |
| 4 | 1959 | 132 | 19 | **0** | 0 | h 偶は定理 5、残りは原始性で全滅 |
| 5 | 1262 | 167 | 43 | **0** | 0 | h 奇は定理 2、残りは原始性で全滅 |
| 6 | 1344 | 149 | **0** | 0 | 0 | 定理 3 どおり |
| 7 | 2374 | 284 | **0** | 0 | 0 | 定理 4 どおり |
| 8 | 990 | 189 | 71 | **0** | 0 | 定理 5 + 原始性 |
| 9 | 2176 | 442 | 158 | 1 | **1** | 唯一の生存者 **(h,t,b) = (2,5,9)** |
| 10 | 1050 | 131 | **0** | 0 | 0 | 定理 3 どおり |
| 11 | 2004 | 262 | **0** | 0 | 0 | 定理 4 どおり |

（h ∈ {2..300}・k 固定の完全 t-走査。h ∈ {2..2000} でも残存 4 ケース
k ∈ {4,5,8,9} の R4 は (2,5,9) のみ — `kstage-open-2-2000.json`:
k=4: R3=0、k=5: R3=0、k=8: R3=0、k=9: R4=1。）

- **(2,5,9,9)**: k=9・h 偶の完全幾何生存者。k | tb（45=9·5）✓、
  disc 平方 ✓、原始性・順序 ✓。しかしクラスサイズ 4 で非 witness
  (`nonwitness-why.json`)。h=2 の名簿が空（ROSTER-EXACT・DMIN-DICHOTOMY）
  と整合し、**k ≤ 11 で witness が存在しないことの幾何側からの説明**
  （幾何では殺しきれず、クラスサイズが最後の関門）になる。
- 以上は有限計算であり、k ∈ {4,5,8,9} の全称不可能性は主張しない
  （k ≥ 12 の全称化は OPEN のまま）。
- 合同系による独立検証 (`outputs/kmod-targeted.json`): 定理 3・4・5 の
  撃滅ケース k ∈ {2,3,6,7,10,11} は合同系（(E) mod M + パリティ + k|tb +
  A1 奇 + 部分原始性）が **M = 16, 24, 48, 168, 80, 440 で EMPTY**
  （有限全列挙で残留 0）。これは各定理の証明と独立な機械確認である
  （任意の整数解は合同解に落ちるので、EMPTY ⟹ 全称不可能が正当）。
  残存 k ∈ {4,5,8,9} は M = 112, 640, 224, 504 で残留合同解あり
  （h=1,2 の縮退・t=b クラスなど窓で消えるもの）で OPEN と整合。

## 定理 8: MASTER-LIN と K-DIV-H（全称）: k = jh+1

出版済み kscan 方程式（K3433 K-DIV・クラスサイズ不問）

```
((k−1)t + kh)((k−1)b + kh) = k·h²·(2k²−2k+1)
```

を展開して (k−1) で割り、(k−1)h² を加えると**線形恒等式**

```
(k−1)·A1 + kh·(t+b) = (2k²−1)·h²        (A1 = tb + h²)
```

が従う（MASTER-LIN）。mod h で見ると (k−1)A1 ≡ 0 (mod h)、すなわち
h/gcd(h,k−1) | A1。ここで原始性フィルタ gcd(A1, 2h) = 1（K3432 mscan・
K3438 R2-PRIM と同じ条件・全 1831 witness が満たす）を課すと
h/gcd(h,k−1) | h かつ h/gcd(h,k−1) | A1 なので h/gcd(h,k−1) = 1、すなわち

**K-DIV-H: 原始 kscan 解はすべて h | k−1、つまり k = jh+1 (j ≥ 1)。**

機械検証（`outputs/klinear-1831.json`・BigInt）: 全 1831 witness で
線形恒等式 0 違反・h | k−1 0 違反。j 分布: j=1（Family A）51 個、
j=2 が 19 個、…、j>16 が 1539 個（最大 j ≈ 2.16e12）。

**系 J-FAM-REDUCE（全称）**: k = jh+1 を kscan 方程式に代入すると
P' = (k−1)t+kh = h(jt+jh+1) なので h² が約分されて

```
(jt + jh + 1)(jb + jh + 1) = (jh+1)·((jh+1)² + (jh)²)
```

j=1 は FAMA-STRUCT（(t+h+1)(b+h+1) = (h+1)(h²+(h+1)²)）に一致。
機械検証: 全 1831 witness で 0 違反。witness の (t,b) は各 (h,j) で
N(h,j) = (jh+1)((jh+1)²+(jh)²) の除数分裂として完全に特徴付けられる。

## 定理 9: k ≥ 12 の全称化（K-DIV-H + 27 対の完全列挙）

K-DIV-H により k ≤ 11 の witness は h | k−1、つまり 27 個の対
(h,k)（h ∈ divisors(k−1), h ≥ 1）に制限される。各対で kscan 方程式の
**全解**を除数分裂 P'Q' = k·h²·C_k（P' ≡ Q' ≡ kh mod (k−1)・窓 t > h・b > t）
として完全列挙し、出版済みの全フィルタ（パリティ・A1 奇・原始性・k | tb・
MN 復元・クラスサイズ 3 = verifyTB）に通す（`scripts/ksmall.js`・
`outputs/ksmall-27pairs.json`・`outputs/ksmall-detail.json`）。

結果: **27 対すべて撃滅**。

- 24 対は kscan+窓の段階で候補 0（そもそも整数解なし）。
- (h,k) = (3,7): 唯一の候補 (t,b) = (5,14) がパリティで死亡。
- (h,k) = (6,7): 唯一の候補 (t,b) = (10,28) が A1 = 316 偶で死亡
  （FAMA-NEC の h 偶ケースそのもの・h=6 は Family A 非被覆帯の実例）。
- (h,k) = (2,9): 唯一の候補 (t,b) = (5,9) が完全幾何を通過し
  クラスサイズ 4 で死亡（KLOW-EMPIRICAL の (2,5,9) と同一・整合）。

よって（出版済み全称前提 K3418/K3422/K3423/K3432/K3433 + K-DIV-H のもとで）
**k ≤ 11 の witness は h ≥ 1 のどこにも存在しない。全 witness で k ≥ 12。**
観測されていた k ≥ 12（roster kmin = 12）は全称定理に昇格した。
最小値の構造も確定: k = 12 ⟹ h | 11 ⟹ h ∈ {1,11} だが h=1 は死亡済みなので
h = 11・j = 1、すなわち **最小 k witness は Family A の最小被覆帯 h = 11**。

## 定理 10: J-PARITY-NEC（全称）と J-COVERAGE（j ≤ 8・h ≤ 200・有限）

**J-PARITY-NEC（全称・K3447 K-2ADIC + K3448 K-DIV-H の系）**:
k = jh+1 と K-2ADIC を組み合わせると

- **h 奇 ⟹ j奇 かつ jh ≡ 3 (mod 4)**（k = jh+1 が ≡ 0 mod 4 であるために必要）
- **j 偶 ⟹ h 偶**（j 偶で h 奇なら k = jh+1 が偶で ≡ 1 or 2 mod 4・不可）

j=1 は FAMA-NEC（h ≡ 3 mod 4）を回復する。機械検証: 1831 witness 全件
+ j ≤ 8・h ≤ 200 の走査 witness 391 個で違反 0（`outputs/jparity-1831.json`）。

**J-COVERAGE（有限計算・`scripts/jfam.js`）**: j ∈ {1..8}・h ∈ {2..200} で
J-FAM-REDUCE の除数分裂 (jt+jh+1)(jb+jh+1) = N(h,j) を完全列挙し全
フィルタ + verifyTB に通した:

| j | 被覆帯 | witness | 名簿内 (h ≤ 120) | 新 (121..200) |
|---|---|---|---|---|
| 1 | 27 | 84 | 51 | 33 |
| 2 | 20 | 48 | 19 | 29 |
| 3 | 32 | 68 | 34 | 34 |
| 4 | 60 | 87 | 41 | 46 |
| 5 | 16 | 23 | 12 | 11 |
| 6 | 13 | 22 | 11 | 11 |
| 7 | 18 | 23 | 13 | 10 |
| 8 | 27 | 36 | 15 | 21 |
| 計 | 213 | 391 | 196 | 195 |

相互検証（`scripts/jcross.js`・`outputs/jcross-1831.json`）: h ≤ 120 の
196 個は published 完全名簿と (h,t,b,k) 完全一致・不一致 0・欠落 0。
j 別の個数 51/19/34/41/12/11/13/15 は名簿の j 分布（`klinear-1831.json`）
と完全一致 — J-FAM-REDUCE + K-DIV-H が mscan とは独立に名簿の
j ≤ 8 スライスを完全再現することの強い独立検証。195 個の新 witness は
h ∈ {121..200}（最大 h=200・j=4・k=801・(t,b)=(223,151389)）で
KERNEL-DMIN-EQ の witness 範囲を h=200 に拡大する（存在のみ・
h ∈ {121..200} の完全性は主張しない）。

## 再現

```
node scripts/kfam.js equiv 2 60 200              > outputs/equiv-2-60.json
node scripts/kfam.js fama 2 200 verify           > outputs/fama-2-200.json   # env KSOLVE=…/ksolve.js
node scripts/kfam.js klow 4 2000 11              > outputs/klow-4-2000.json
node scripts/kstage.js 2 300 2,3,4,5,6,7,8,9,10,11 > outputs/kstage-2-300.json
node scripts/kstage.js 2 2000 4,5,8,9            > outputs/kstage-open-2-2000.json
for km in "2 16" "3 24" "4 112" "5 640" "6 48" "7 168" "8 224" "9 504" "10 80" "11 440"; do
  node scripts/kmod.js one $km
done                                             > outputs/kmod-targeted.json
node scripts/duality.js <4つの mscan JSON>        > outputs/duality-1831.json
node scripts/famacross.js outputs/fama-2-200.json <4つの mscan JSON> > outputs/famacross.json
for pair in "127 848 4136" "127 1824 2004" "163 206 23534" "163 414 15006" "2 5 9"; do
  node scripts/whyks.js why $pair
done                                             > outputs/nonwitness-why.json
node scripts/klinear.js <4つの mscan JSON>        > outputs/klinear-1831.json
node scripts/ksmall.js                           > outputs/ksmall-27pairs.json
{ node scripts/ksmall.js 7 3; node scripts/ksmall.js 7 6; node scripts/ksmall.js 9 2; } > /tmp/ksmall-pairs.ndjson
# outputs/ksmall-detail.json は上記 3 出力を {mode:"ksmall-detail",pairs:[…]} にマージしたもの
node scripts/jfam.js parity <4つの mscan JSON>     > outputs/jparity-1831.json
for j in 1 2 3 4 5 6 7 8; do node scripts/jfam.js $j 2 200 verify; done > /dev/null
#    各出力を outputs/jfam-j$j-2-200.json として保存
node scripts/jcross.js <4つの mscan JSON> outputs/jfam-j*-2-200.json > outputs/jcross-1831.json
```

いずれも決定的（乱数・時刻不使用・BigInt 検算）。`kfam.js fama` の
verify 段は published ksolve.js（K3432 キット）の verifyTB を
`KSOLVE` 環境変数のパスで呼ぶ。

## スコープと注意

- 定理 1–7 と系 K-2ADIC は**全称**（初等証明・前提は K3418/K3422/K3423/
  K3432/K3433 の出版済み全称定理のみ）。
- 定理 8（MASTER-LIN・K-DIV-H・J-FAM-REDUCE）は**全称**（初等証明。
  K-DIV-H は原始性フィルタを仮定に使う点のみ条件付き）。
- 定理 9 の k ≥ 12 全称化は K-DIV-H（全称）+ 27 対の**有限完全列挙**の
  合成。列挙は各対で kscan 方程式の全整数解を尽くすので対ごとの証明は
  完全（verifyTB は出版済み ksolve.js v2 と同一ロジック）。
- J-PARITY-NEC は**全称**（K-2ADIC + K-DIV-H の初等系）。J-COVERAGE は
  **有限計算**（j ≤ 8・h ≤ 200）。195 新 witness は存在定理として
  witness 範囲を h=200 に拡大するのみで h ∈ {121..200} の完全性は
  主張しない（j > 8 と h > 200 は未走査）。
- FAMA-COVERAGE・kstage・klow は**有限計算**で全称主張ではない
  （klow の h ≤ 2000 は定理 9 で全称化された）。
- Family A の h > 200 の被覆・h ∈ {121..200} の完全性は未調査。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。

## 追加（1205Z）: j ≤ 8 族被覆の h ∈ {201..240} 延長

出版済み jfam.js（無変更・`node scripts/jfam.js J 201 240 verify`）で
j = 1..8・h ∈ {201..240} の族被覆を走査した。結果
（新 witness / 被覆帯）: j=1: 57/8・j=2: 20/5・j=3: 17/7・j=4: 29/17・
j=5: 10/4・j=6: 1/1・j=7: 6/2・j=8: 9/7。計 **149 witness・51 (h,j) 帯**。
出力 `outputs/jfam-j{1..8}-201-240.json`。この 149 個は
mscan240-1205z-20261226 キットの h ∈ {201..240} 完全名簿の j ≤ 8
スライスと (h,t,b,k) 双方向完全一致（三経路一致の h ≤ 240 への拡大。
J-COVERAGE の j=1 行は Family A h ≤ 240 被覆: 84 + 57 = 141 witness・
27 + 8 = 35 帯）。

## 追加（1430Z）: j ≤ 8 族被覆の h ∈ {241..280} 延長

出版済み jfam.js（無変更・`node scripts/jfam.js J 241 280 verify`）で
j = 1..8・h ∈ {241..280} の族被覆を走査した。結果
（新 witness / 被覆帯）: j=1: 13/7・j=2: 22/6・j=3: 17/5・j=4: 24/12・
j=5: 2/2・j=6: 3/2・j=7: 7/2・j=8: 14/9。計 **102 witness・45 (h,j) 帯**。
出力 `outputs/jfam-j{1..8}-241-280.json`。この 102 個は
mscan280-1430z-20261226 キットの h ∈ {241..280} 完全名簿の j ≤ 8
スライスと (h,t,b,k) 双方向完全一致（三経路一致の h ≤ 280 への拡大。
J-COVERAGE の j=1 行は Family A h ≤ 280 被覆: 141 + 13 = 154 witness・
35 + 7 = 42 帯）。
