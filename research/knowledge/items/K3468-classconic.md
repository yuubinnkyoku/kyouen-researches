---
id: K3468
title: "CLASS-CONIC: クラス=楕円の整数点・full型クラス点はちょうどZ1/Z2・h≤99999 census・ray過剰の構造データ"
kind: theorem
status: proved
topics:
  - family-equation
  - class-structure
  - divisor-theory
  - ladder
  - conic
aliases:
  - CLASS-CONIC
  - FULL-ONLY
  - RAY-CENTER
  - CONIC-ORACLE
  - CONIC-99999
relations:
  - depends_on K3466
  - depends_on K3467
  - sharpens K3466 unres class-excess
  - sharpens K3467 unres ray-excess
artifacts:
  - research/experiments/conicclass-1315z-20261226/
scope:
  h: all (proof), 3..99999 (machine)
  j: 1 (proof and machine)
evidence:
  - type: hand-proof
    claims: [CLASS-CONIC, RAY-CENTER, FULL-ONLY]
  - type: full-enumeration
    tool: conic-verify.js (h≡3 mod 4, h<=999: 992 candidates, conic point set == Gaussian inClass set, mismatch 0; failure list identical to published survey999.json)
    claims: [CLASS-CONIC]
  - type: full-enumeration
    tool: conic-census.js (h≡3 mod 4, h<=9999: 19011 candidates / 226 failures, (h,F,t,b,ic) identical to published ladder-census-9999.json; h<=99999: 312176 candidates, universal asserts 0 violations)
    claims: [CONIC-ORACLE, K3466/K3467 machine claims 10x extension]
  - type: full-enumeration
    tool: gauss-pattern.js (h<=9999: 226 failures, 913 class points, full = 452 = 2x226 exactly Z1/Z2, all 235 excess points proper)
    claims: [FULL-ONLY machine check]
  - type: statistical
    tool: richness-compare.js (h<=999 and h<=9999, all candidates: failure richness ~2.5x witness)
    claims: [richness correlation, finite observation only]
---

# CLASS-CONIC: クラス=楕円の整数点

## 記号（K3466/K3467 と共通）

Family A（j=1）: k = h+1, R = 2k²−2k+1, N = kR。pre-ladder 候補は
K3466/K3467 と同一（famBand: window → parity → A1-odd → primitivity →
kdiv → mn）。A1 = tb+h²（奇）, y1 = (b−t)/2, y2 = (t+b)/2,
A2 = A1−2h², A3 = A1−2kh² < 0（A3-NEG）, M = (t²+h²)(b²+h²) =
A1² + (2hy1)²。good pair: (o,y), o 奇 ≥ 1, y ≥ 1,
o² + (2hy)² = M。クラス要素 inClass は CLASS-SIGN-SQ により
o ≡ ±A1 (mod h²)（2 つの ray）。

## 定理 1: CLASS-CONIC（全称・証明済み・Family A・j=1・h 奇）

primitivity gcd(A1, 2h) = 1 の下、クラス要素 (o, y) と

**y² = y1² + c·A1 − c²·h² … (E)**

の整数点 (c, y), y ≥ 1 との間に

**o = |A1 − 2c·h²|**

で全単射がある。標準 3 要素は c ∈ {0, 1, k} に位置する
（Z1 = (A1, y1) が c=0, Z2 = (A2, y2) が c=1, Z3 = (|A3|, y3) が c=k）。

### 証明

(class → conic) (o,y) をクラス要素とする。CLASS-SIGN-SQ より
o ≡ εA1 (mod h²), ε ∈ {±1}。o − εA1 = m·h² とおくと、o, εA1 は
ともに奇で h² は奇なので m は偶、m = 2c。よって
o = εA1 + 2c·h²、すなわち o² = (A1 − 2c·h²)²（c → −c で ε を吸収）。
o² = M − 4h²y² と A1² = M − 4h²y1² を差し引くと
(A1 − 2ch²)² − A1² = 4h²(y1² − y²)
⟹ −4ch²A1 + 4c²h⁴ = 4h²(y1² − y²)
⟹ y² = y1² + cA1 − c²h²。(E) が成り立ち、y ≥ 1 は仮定どおり。∎

(conic → class) (c, y), y ≥ 1 を (E) の整数点とし
o = |A1 − 2ch²| とおく。A1 奇・2ch² 偶より o は奇で o ≥ 1
（o = 0 は偶奇で不可能）。上の計算を逆にたどると
o² + (2hy)² = M、すなわち good pair。さらに
o = |A1 − 2ch²| ≡ ±A1 (mod h²) なので CLASS-SIGN-SQ より inClass。∎

(全単射性) c は o から一意: ε = +1 と −1 の両方が可能なら
2A1 ≡ 0 (mod 2h²)、すなわち h² | A1。primitivity より gcd(A1, h) = 1
で h ≥ 3 だから不可能。よって (o,y) → c は一意で、逆は
o = |A1−2ch²| と (E) により (c,y) → (o,y) が定まり、両方向の合成が
恒等。（y は o から M = o² + (2hy)² により一意。）∎

### 標準点の確認

- c=0: y² = y1² ⟹ y = y1、o = A1（Z1）。
- c=1: y² = y1² + A1 − h² = y1² + tb = y2²
  （y2² − y1² = ((t+b)²−(b−t)²)/4 = tb）⟹ y = y2、o = A1−2h² = A2 > 0（Z2）。
- c=k: K3466 Y3-AUTO により Z3 = (|A3|, y3) は good pair で
  |A3| = |A1 − 2kh²| なので対応する conic 点は c = k。∎

## 系 1: RAY-CENTER（全称・証明済み）

(E) を c について平方完成すると

**h²(c − c*)² + y² = y1² + A1²/(4h²) = M/(4h²),  c* := A1/(2h²)。**

すなわち (E) は中心 (c*, 0)、半軸 (√M/(2h²), √M/(2h)) の楕円で、
**c* は ray 境界そのもの**: '+' ray ⟺ o = A1−2ch² > 0 ⟺ c < c*。
A2 > 0 と A3-NEG より 1 < c* < k が常に成り立つので、
Z1, Z2 は左半分（+ray）、Z3 は右半分（−ray）に位置する。
CLASS-SIGN-SQ の 2 ray はこの楕円の左右半分である。

## 系 2: CONIC-ORACLE（クラスサイズオラクル）

クラスサイズ inClass = |{(c,y) : y ≥ 1, (E) の整数点}|。
(E) の c 範囲は長さ 2√M/(2h²)·… = √M/h²（楕円幅）で、
t, b ≫ h のとき √M ≈ tb なので O(tb/h²) 個の c をスキャンすればよい。
各 c は y² = y1² + cA1 − c²h² の平方判定のみ（BigInt）で、
QR 篩（小素数法の剰余類弾き）で非平方を前置き除去できる。
**M の素因数分解もガウス roster 列挙も不要**である
（出版 Gaussian 法は M の完全因数分解と最大 200000-combo の
roster 列挙を必要とする）。これが h ≤ 99999 census を
約 8 分で可能にした。

## 命題 3: FULL-ONLY（全称・証明済み）

クラス点のガウスパターンが full 型
（γ = u·(t±hi)(b±hi), u ∈ {±1}）であるのはちょうど Z1, Z2。
よって **Z3 および過剰点（c ∉ {0,1,k}）はすべて proper**
（γ が (t±hi)(b±hi) の積の形でない）。

### 証明

γ = u(t+σ₁hi)(b+σ₂hi)（σ ∈ {±1}）の 4 組合わせは
- (t+hi)(b+hi) = A2 + 2hy2·i → good pair (A2, y2) = Z2
- (t+hi)(b−hi) = A1 + 2hy1·i → Z1
- (t−hi)(b+hi) = conj 側 → Z1
- (t−hi)(b−hi) → Z2

と、good pair を生成するのは Z1/Z2 のみ。単位元 u = ±i は
実部と虚部を交換し、実部が偶になるため good pair を生まない
（o は奇）。u = ±1 は符号のみで good pair 不変。∎

## 機械検証（kit conicclass-1315z-20261226）

1. **conic-verify-999.json**（h ≤ 999, 992 候補）: 全候補で
   conic 点集合 == 出版 Gaussian inClass 集合（セット不一致 0・
   標準点不一致 0・assert 違反 0）。famBand と raw pipeline の
   構造フィルタ等価も不一致 0。失敗リストは出版 survey999.json
   と完全一致（ic 分布 {4:48, 5:1, 6:1}）。
2. **conic-census-9999.json**: h ≤ 9999 の 19011 候補・226 失敗が
   出版 ladder-census-9999.json と (h,F,t,b,ic) 全件一致。
   独立実装（出版 Gaussian 法 vs 本楕円法）の一致。
3. **CONIC-99999 census**（h ≡ 3 mod 4, h ≤ 99999, 312176 候補・
   20578 バンド・約 8 分）: 失敗 897（ic 分布 {4:883, 5:13, 6:1}）、
   **inClass ≥ 7 は不在**（最大は h=127 の 6）。万能 assert
   （kdiv/mn/disc-square/y3closed/y3minus/order/A3-NEG）が
   312176 候補全てで成立 — K3466/K3467 の全称主張の機械証拠を
   10 倍に拡張。失敗率は 1.19%（h≤9999）から 0.14–0.17%
   （7万–10万）へ、ほぼ 1/h で減衰。
4. **excess-analysis-99999.json**: 912 過剰点（+ray 392・−ray 520、
   c < 0 が 18 点）。**候補間共有仮説を反例 0 で完全否定**:
   過剰点が同 h の他候補の標準要素（o 一致）と一致する例は
   912 点中 0（o-only 一致も 0）。過剰点は各候補固有。
   31 過剰点の直接 BigInt 検証（norm・奇奇・ray 合同・(E)）で bad 0。
5. **gauss-pattern-9999.json**: h ≤ 9999 の 226 失敗・913 クラス点の
   ガウス因子パターン。full 型は 452 = 2×226 でちょうど各候補の
   Z1/Z2（FULL-ONLY の機械確認）。Z3 は全 226 点が proper。
   過剰 235 点も全て proper（proper-other 190・proper-forced 41・
   proper-amb 4）。
6. **richness-999.json / richness-9999-slim.json**: 失敗候補は
   witness よりガウス分解が豊か: h ≤ 9999 で
   R = ∏(e_p+1)（p ≡ 1 mod 4 の M の素因数）平均 819.6 vs 310.3
   （2.6 倍・中央値 512 vs 192）、両側 split 素数を持つ割合
   0.49 vs 0.30。h ≤ 999 でも 363.5 vs 148.2。ただし相関であって
   判定条件ではない（witness の R_max 5760 > 失敗の R_max 4608）。

## 未解決（次課題）

1. **ray 過剰の特徴付け**（K3467 unres から継続）: どのような
   (h,t,b) で楕円 (E) が c ∈ {0,1,k} 以外の整数点を持つか。
   本項目は問題を「楕円の格子点の個数」に還元した。richness 相関は
   統計的傾向のみ。c 分布に clustering なし・候補間共有なし・
   c < 0 も 18 点存在、が消去済みの仮説。
2. **inClass 有界性予想（新規・未証明）**: 有限証拠（h ≤ 99999 の
   312176 候補で ic ≤ 6、ic ≥ 7 不在）に基づき、
   「Family A・j=1 で inClass は有限個の値しか取らない」
   （さらに inClass ≤ 6？）を予想として提起する。
   楕円の薄さ（幅 √M/h² と格子点密度）から、大きな h で
   過剰点が発生しにくくなることの定式化が一つの攻め方。
3. **c < 0 の過剰点**: 18 点観測。o = A1 + 2|c|h² > A1 となる
   クラス要素の理論的位置づけは未整理。

## スコープと注意

- CLASS-CONIC / RAY-CENTER / FULL-ONLY は全称・初等証明付き
  （本項目本文）。CLASS-CONIC は CLASS-SIGN-SQ（K3467）に依存し、
  h が奇であることを使う（h² が奇 ⟹ m 偶）。Family A・j=1 に限る。
- CONIC-99999 census・richness・候補間共有否定は有限観察。
  inClass ≥ 7 不在は h ≤ 99999 の全列挙という強い有限証拠だが
  全称主張ではない。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費。check.py/build.py は
  repo checkout なしのため未実施（慣例開示）。
