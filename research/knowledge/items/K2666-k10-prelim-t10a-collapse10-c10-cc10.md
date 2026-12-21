---
id: K2666
title: "定理 T10a（k=10 クラスの構造: |B| = 42・rung 11 本のモデル較正 CALIBRATE OK 8/8・系 Tka の機械検証を k=10 に拡張・全 C(42,5) = 850,668 部分集合の 3 way 厳密一致・k=7/k=8/k=9 3 アンカー再現）+ 定理 COLLAPSE10（W = D = 0 ⟺ t ∈ {cot(π/5), √3, 1+√2, cot(π/10)}・崩壊点が 2 → 4 に倍増・k=10 は初の非二次崩壊値: cot(π/5) と cot(π/10) は 4 次体（5t⁴−10t²+1・t⁴−10t²+5・後者は p=5 Eisenstein・前者はその相反多項式）・Q[t]/(minpoly) の Fraction 剰余演算で 4 次体直接検証・事前登録 CG 予測（K2664）が完全確認: set_match all_ok True・初出現 2 点は mult 5 を class 0 のみで達成・1+√2 の class-2 (±R,0) は mult 6 に成長・区間内崩壊が復活（cot(π/5)・cot(π/10) は区間内部・√3・1+√2 は孤立）・t=1 境界 mult 11）+ 予想 C10（k=10 failure 判定: 4 区間 + 2 孤立点・k-ladder 初の 4 区間・k-ladder 初の整数 failure t ∈ {2,3,6}（t=2 は p=5 較正ケース W=D=4,031,000・t=6 は p=37 較正ケース・t=3 は W=D=3,024,863,232）・交換点 2 つ cot(5π/34)/cot(π/19) は厳密同定済み・境界は float で Sturm 未認証）+ CC10 センサス 52 crossing（k=9 較正つき・推移 1/10/19/22/32/38/48/52・接線候補 0）+ FINESCAN（34,600 点で 4 区間ちょうど）+ Farey 電池 1,559 点（厳密有理 failure 37 点・すべて 4 区間内）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- eps1
- k10-failure
relations:
- type: depends_on
  target: K2649
  note: 系 Tka（構造定理・手証明全称済み）の k=10 陽形モデル z_j = (t−i)^{20−j}(t+i)^j を較正対象として使用。機械検証は k ≤ 9 から k=10 に拡張された（定理自体は元から全称）
- type: depends_on
  target: K2664
  note: Theorem CG（k-ladder 崩壊分類・手証明全称）。本 kit の CG 予測チェックは claim 1330z で事前登録した CG の k=10 予測（崩壊 4 点・rung 構造・初出現 mult 5 class-0 単独・class-2 成長）を独立実装で完全確認（set_match=True・all_ok=True）。k=10 は CG が新崩壊点を予測した最初の k で、実機確認された
- type: related
  target: K2663
  note: k=9 予備調査（T9a + COLLAPSE9 + C9 + CC9）の直接の k=10 類似。k10prelim.py は k9prelim.py の直接一般化。COLLAPSE10 は COLLAPSE9 の {√3, 1+√2} に cot(π/5)・cot(π/10) が加わり倍増。k=9 の「区間内崩壊点消滅」は k=10 で撤回（k=9 は過渡形）。k=9 アンカー t=16/3（W=D=2,493,425,324,926,650,616,128）を validate で再現
- type: related
  target: K2665
  note: k9bounds（C9 の 6 境界 Sturm 認証）。k10bounds（C10 の 8 境界認証）が次課題。t=2（W=D=4,031,000）はラダー最小桁の failure 値で k10bounds 以降の較正アンカー候補
- type: related
  target: K2653
  note: (★)・(P3)・(P0) は k ≤ 5 で全称証明済み。k=10 は Farey 電池 1,559 点の有限支持のみ（(★)₁₀ 違反 0・(P3)₁₀ maxpos = 2 緊密・(P0)₁₀ 違反 0）
- type: related
  target: K2656
  note: TIE 三角法の k=10 拡張（476 恒等式・k=7/k=8 再較正つき）。C10 の 2 交換点は TIE 因子の根として認証
- type: related
  target: K2670
  note: 記録修正（1515z）: 本文の「FIRST INTEGER FAILURES IN THE LADDER: t = 2, 3, 6」「all k <= 9 rational failures were non-integer」は誤り。k=7 t=4 は整数 failure として K2658 kit で既出版（W=D=233,186,704・本センサスで再現）で、k=2 は定理Fにより整数 t >= 5 すべてが failure。「t=2 is the smallest-magnitude failure value in the ladder」も誤り（k=2 t=5 の 960・k=3 t=7/5 の 497,280 < 4,031,000）。正しくは「k=10 モデルにおける整数 failure は t=2,3,6」。本文は編集せず本 relation で指摘
aliases:
- THEOREM T10a (k=10 model calibration, machine check, 1330z): the k=10 class (m = p^10*u, p = A^2+B^2 prime 1 mod 4, A > B >= 1, gcd 1, opposite parity, u odd product of 3 mod 4 primes) has 42 points = rung 0 (2 points) + rungs 1..10 (4 points each); the t-normalized model z_j = (t-i)^(20-j)(t+i)^j (j = 0..10, H_r = Re z_j, x_r = Im z_j, rung r = 10-j) matches the Z[i]-class integer point set as SETS in 8/8 cases (p in {5,13,17,29,41,37}, u in {1,3}), and for the 6 u=1 cases the exact integer W/D of ALL C(42,5) = 850,668 subsets matches three-way (brute integer layout vs extreme-pair integer layout vs extreme-pair model layout). Extends the machine check of Corollary Tka (K2649, universally hand-proved) from k <= 9 to k = 10. All THREE published anchors reproduced through the same code path: k=7 (p=17, t=4, W=D=233,186,704), k=8 (p=29, t=5/2, W=D=193,943,762,880), k=9 (t=16/3, W=D=2,493,425,324,926,650,616,128).
- THEOREM COLLAPSE10 (exact, universal over real t > 1, 1330z): W(t) = D(t) = 0 iff t in {cot(pi/5), sqrt(3), 1+sqrt(2), cot(pi/10)} — the collapse set DOUBLES from k=9 (2 points) to 4 points, and k=10 is the FIRST k with NON-QUADRATIC collapse values: cot(pi/5) (minpoly 5t^4-10t^2+1) and cot(pi/10) (t^4-10t^2+5, Eisenstein at p=5; the former is its reciprocal polynomial) are QUARTIC. _exact_collapse_check was generalized to Fraction remainder arithmetic in Q[t]/(M), giving direct no-float verification in the quartic fields (max_mult 5 for both, W=D=0). Multiplicities: cot(pi/5) mult 5 (class 0, rungs {0,5,10}, 42 -> 10 points), sqrt(3) mult 7 (axial, rungs {0,3,6,9}, 42 -> 6), 1+sqrt(2) mult 6 (class-2 (+-R,0), rungs {2,6,10}, 42 -> 8; the class-0 rung {0,4,8} mult 5 persists but is no longer maximal), cot(pi/10) mult 5 (class 0, rungs {0,5,10}, 42 -> 10). Exact integer multiplicity census over all 59 lattice phi values (>= 5 ONLY at the four). t=1 boundary: mult 11 (rungs {0,2,4,6,8,10}). PRE-REGISTERED CG PREDICTION FULLY CONFIRMED (Theorem CG K2664; prediction registered in claim 1330z BEFORE the run; independent implementation): set_match=True, all_ok=True — first-appearance points cot(pi/5), cot(pi/10) attain mult EXACTLY 5 at class 0 ONLY; sqrt(3) class-0 rungs {0,3,6,9} mult 7; the 1+sqrt(2) class-2 growth to mult 6 happened as predicted. NEW vs k=9: (a) interval-internal collapse RETURNS (cot(pi/5) inside interval 1, cot(pi/10) inside interval 3; 8 nearby rational spots all gap = 0), so the k=9 "no interval-internal collapse" state was transient; (b) sqrt(3) and 1+sqrt(2) remain isolated (11 nearby spots all gap > 0).
- CONJECTURE C10 (float discovery, NOT Sturm-certified, 1330z): for the k=10 model, failure (D = W) occurs exactly on 4 intervals: (1.346724747, 1.411584775) value 2|x10| alone, (1.997539238, 2.018234587) value 2|x7| -> 2|x10| with exchange cot(5*pi/34), (2.959490708, 3.194872343) value 2|x10| alone, (5.893032019, 6.098039424) value 2|x10| -> 2|x9| with exchange cot(pi/19), PLUS the 2 isolated points sqrt(3) and 1+sqrt(2) (exact). FIRST k with FOUR intervals (k=7,8,9: 3; k=4,5,6: 2). FIRST INTEGER FAILURES IN THE LADDER: t = 2, 3, 6 in Z are exact W = D (t=2: W=D=4,031,000, the p=5 u=1 calibration case itself, m=5^10 class degenerate; t=3: W=D=3,024,863,232, not a prime-class t; t=6: W=D=1,616,783,875,873,848, the p=37 u=1 calibration case; all k <= 9 rational failures were non-integer). t=2 is the smallest-magnitude failure value in the ladder (anchor candidate for k10bounds). 2|x10| appears in all 4 intervals (high-t side of interval 2, low-t side of interval 4) and solely supports intervals 1 and 3 — the first dominant value to span everything. Interval 1 does not touch t = 1 (first fail 1.35). t = 50..10000 non-failure. Boundaries float bisection only (width ~1e-16); k10bounds (Sturm certification of the 8 crossing polynomials) is the next task.
- EXACT EXCHANGE IDENTIFICATION (exchcot, Sturm + cot lemma, 1330z): k=10 has TWO failure-value exchange points (k=9 had 3): cot(5*pi/34) = 2.008270725986 (unique root in bracket of x10 - x7, elementary factor Re((t+i)^17), no rational roots) and cot(pi/19) = 5.992671458523 (unique root of x10 + x9, elementary Im((t+i)^19), no rational roots). Both cross-identified with collision-lattice phi values (5/34, 1/19) within 1e-9. Checks: Sturm 1/0, complete rational-root theorem in-bracket, TIE factorization re-verification.
- CC10 CENSUS (float, methodology-calibrated, 1330z): 52 crossings of W = 2|H_i|, per-i {1:5, 2:2, 3:3, 4:4, 5:4, 6:4, 7:6, 8:8, 9:8, 10:8}, 0 tangency candidates (k=9 had 1; the k=9 near-tangential crossing at cot(7*pi/32) does not persist). The SAME code at k=9 reproduces the published CC9 exactly (48, {1:5,2:4,3:3,4:6,5:4,6:4,7:6,8:8,9:8}, 1 tangency; K2663). CC count progression k=3..10: 1, 10, 19, 22, 32, 38, 48, 52. g0 max rel (W-2|H0|)/W = -3.07 (P0 float support).
- FINESCAN (1330z): fine grid 34,600 points (step 2e-4 in (1,6], 1e-3 in (6,12], 5e-3 in (12,30]) finds exactly the same 4 failure intervals (8 transitions), boundaries agreeing with the coarse map to ~1e-9.
- FINITE SPOT BATTERY (exact integer arithmetic, 1,559 unique points, 1330z): Farey B <= 12 in (1,30] (1,334) + targeted (CC10 crossings and collision lattice values +-1e-6; 266 in the B <= 6 chunk) + deterministic random (3): (star)_10 violations 0, (P3)_10 maxpos = 2 (tight), (P0)_10 violations 0, gap >= 0 violations 0. 37 exact rational failure points (up from 19 at k=9; includes the 3 integers), ALL inside the 4 float intervals, NONE outside (triple consistency). pos = 2 rung-pair census (16 pairs): {1,3},{1,8},{1,10},{2,9},{3,8},{3,9},{3,10},{4,7},{4,9},{5,6},{5,8},{6,7},{7,8},{7,10},{8,9},{9,10} (no pair containing i = 0).
- EXTREME-PAIR W/D DECOMPOSITION (exact, unchanged from k7prelim..k9prelim, 1330z): W = min over x-extreme pairs (i,j) of max(X_j - X_i, minyspan(band_ij)), D likewise in the 45-degree frame; validated float 7/7, exact integer 3/3 vs full C(42,5) enumeration, and all three published anchors reproduced exactly through the same code path.
artifacts:
- path: research/experiments/k10-prelim-1330z-20261219/scripts/k10prelim.py
  role: proof
  note: 本体（validate/calibrate/ang/tie/collapse/map/finescan/cc/exchcot/farey/report 全モード・整数/Fraction 演算・決定的・stdlib only・k9prelim.py の直接一般化 + `_exact_collapse_check` の Q[t]/(M) 4 次体一般化 + 事前登録 CG 予測チェックブロック）
- path: research/experiments/k10-prelim-1330z-20261219/outputs/k10validate.json
  role: evidence
  note: 極値対 vs 全列挙（float 7・整数 3・k=7/k=8/k=9 3 アンカー再現・rr selftest 4 個）
- path: research/experiments/k10-prelim-1330z-20261219/outputs/k10calibrate.json
  role: evidence
  note: T10a 較正 8/8（集合一致・u=1 全 850,668 部分集合 3 way W/D 一致）
- path: research/experiments/k10-prelim-1330z-20261219/outputs/k10collapse.json
  role: evidence
  note: COLLAPSE10（59 格子 φ の多重度センサス・2 次 + 4 次体直接検証・CG 予測チェック all_ok・t=1 境界 mult 11・孤立スポット gap 一覧）
- path: research/experiments/k10-prelim-1330z-20261219/outputs/k10map.json
  role: evidence
  note: failure 地図（4 区間・二分端点 float・2 交換点・大 t 探針・ftype 構造 2x7/2x9/2x10）
- path: research/experiments/k10-prelim-1330z-20261219/outputs/k10finescan.json
  role: evidence
  note: 細 grid failure 区間検査（34,600 点・4 区間ちょうど・粗い地図と一致）
- path: research/experiments/k10-prelim-1330z-20261219/outputs/k10exchcot.json
  role: evidence
  note: 交換点厳密同定（Sturm 1/0・TIE 因子分解・bracket 内有理根検定・cot 同定 5π/34・π/19）
- path: research/experiments/k10-prelim-1330z-20261219/outputs/k10cc.json
  role: evidence
  note: CC10 センサス 52 crossing・per-i 内訳・接線候補 0・k=9 較正（CC9 完全再現・接線 1 込み）
- path: research/experiments/k10-prelim-1330z-20261219/outputs/k10farey-B1-6.json
  role: evidence
  note: Farey 電池 B ≤ 6 + 的定 + 乱数（厳密 WD_int・(★)/(P3)/(P0)/gap 違反 0・整数 failure t=2,3,6 を含む）
- path: research/experiments/k10-prelim-1330z-20261219/outputs/k10farey-B7-9.json
  role: evidence
  note: Farey 電池 B ∈ [7,9]
- path: research/experiments/k10-prelim-1330z-20261219/outputs/k10farey-B10-12.json
  role: evidence
  note: Farey 電池 B ∈ [10,12]
- path: research/experiments/k10-prelim-1330z-20261219/outputs/k10ang.json
  role: evidence
  note: ANG（等角間隔・円上・衝突格子 81 行）
- path: research/experiments/k10-prelim-1330z-20261219/outputs/k10tie.json
  role: evidence
  note: TIE 476 恒等式（k=7/k=8 較正 + k=10）・k=7 出版形 2 本の再現
- path: research/experiments/k10-prelim-1330z-20261219/outputs/k10prelim-report.json
  role: evidence
  note: 統合レポート（全モード merge・summary・CG 予測チェック・交換点-cot 相互同定・崩壊点 vs 区間の交差検査・37 有理 failure の区間内全数）
- path: research/experiments/k10-prelim-1330z-20261219/proof.md
  role: proof
  note: 主張・方法・検証プロトコル・限界・own bug 開示（README.md は同内容の日本語要約）
- path: research/experiments/k10-prelim-1330z-20261219/MANIFEST-sha256.txt
  role: doc
  note: 全 16 ファイル sha256（自己エントリ除外）
---

## 命題

### 定理 T10a（厳密・機械検証）

k=10 クラス（m = p¹⁰u・p = A²+B² ≡ 1 mod 4 素数・A > B ≥ 1・
gcd(A,B) = 1・A,B 逆偶奇・u は 3 mod 4 素数の積で奇数）の点集合は
42 点 = rung 0（2 点 (0,±H₀)）+ rung 1..10（各 4 点 (±x_r,±H_r)）。
t 正規化モデル z_j = (t−i)^{20−j}(t+i)^j（j = 0..10・H_r = Re z_j・
x_r = Im z_j・rung r = 10−j）は Z[i] 類の整数点集合と 8/8 ケース
（p ∈ {5,13,17,29,41,37}・u ∈ {1,3}）で集合として完全一致、
u=1 の 6 ケースは全 C(42,5) = 850,668 部分集合の厳密整数 W/D が
brute・極値対（整数側）・極値対（モデル側）の 3 way で完全一致
（CALIBRATE OK 8/8）。系 Tka（K2649・手証明で全称済み）の機械検証が
k=10 に拡張された。k=7（p=17・t=4）・k=8（p=29・t=5/2）・k=9
（t=16/3・K2663 farey）の 3 出版アンカーを同一コード経路で再現。

### 定理 COLLAPSE10（厳密・実 t > 1 で全称）

**W(t) = D(t) = 0 ⟺ t ∈ {cot(π/5), √3, 1+√2, cot(π/10)}**。
崩壊点は k=9 の 2 点から 4 点に倍増し、**k=10 は初の非二次崩壊値**
（cot(π/5)・cot(π/10) は 4 次体）。

手補題（点の一致 ⟺ 格子 φ）+ k=10 rung 対の全 59 格子 φ 値における
多重度の完全センサス（整数演算・多重度 ≥ 5 は 4 点のみ）+
Q[t]/(M) の Fraction 剰余演算による直接検証（2 次体・4 次体とも
浮動小数点なし）。

- φ = π/5: mult 5（class 0・rung {0,5,10}）・42 → 10 点。
- φ = π/6（√3）: mult 7（軸 rung {0,3,6,9}）・42 → 6 点。
- φ = π/8（1+√2）: mult 6（class-2 (±R,0) rung {2,6,10}）・
  42 → 8 点。class 0 rung {0,4,8} の mult 5 は存続するが最大でなくなる。
- φ = π/10: mult 5（class 0・rung {0,5,10}）・42 → 10 点。
- 4 次体の根拠: t⁴−10t²+5 は p=5 で Eisenstein・5t⁴−10t²+1 はその
  相反多項式。cot²(π/10) = 5+2√5 は Q(√5) で非平方。
  t = 1 境界: mult 11。

**事前登録 CG 予測の完全確認**: claim 1330z が run 前に登録した
Theorem CG（K2664）の k=10 予測は独立実装（k9prelim.py 系の厳密
センサス）ですべて確認（set_match=True・all_ok=True・初出現 2 点は
mult 5 を class 0 のみで達成・1+√2 の class-2 は mult 6 に成長）。
CG が新崩壊点を予測した最初の k での実機確認。

**新現象**: ①区間内崩壊が復活（cot(π/5) は区間 1 内・cot(π/10) は
区間 3 内・近傍有理 8 点すべて gap = 0）・k=9 の「区間内崩壊消滅」は
過渡形だった。②√3・1+√2 は孤立継続（近傍有理 11 点すべて gap > 0）。

### 予想 C10（float 発見・未認証）

k=10 モデルの failure（D = W）はちょうど 4 区間 + 2 孤立点:

- (≈1.346724747, ≈1.411584775): 値 2x10 単独・cot(π/5) を含む
- (≈1.997539238, ≈2.018234587): 値 2x7 → 2x10・交換点 cot(5π/34)・
  **整数 t=2 を含む**
- (≈2.959490708, ≈3.194872343): 値 2x10 単独・cot(π/10) を含む・
  **整数 t=3 を含む**
- (≈5.893032019, ≈6.098039424): 値 2x10 → 2x9・交換点 cot(π/19)・
  **整数 t=6 を含む**
- 孤立点 √3 と 1+√2（ともに厳密・COLLAPSE10）

区間数は 4（初の 4 区間）。**k-ladder 初の整数 failure**:
t = 2（W=D=4,031,000・p=5 u=1 較正ケース・m=5¹⁰ クラス縮退）・
t = 3（W=D=3,024,863,232）・t = 6（W=D=1,616,783,875,873,848・
p=37 u=1 較正ケース）。k ≤ 9 の有理 failure はすべて非整数だった。
t=2 はラダー最小桁の failure 値（k10bounds 較正アンカー候補）。
境界は float 二分のみ。k10bounds が次課題。

### 交換点の厳密同定（Sturm + cot 補題）

k=10 は 2 交換点（k=9 の 3 点から減少）:

- 2x7 ↔ 2x10: x₁₀−x₇ の唯一根 cot(5π/34) = 2.008270725986
  （初等因子 Re((t+i)^17)・有理根なし）
- 2x10 ↔ 2x9: x₁₀+x₉ の唯一根 cot(π/19) = 5.992671458523
  （初等因子 Im((t+i)^19)・有理根なし）

Sturm 1/0（bracket ±1e-6）・TIE 因子分解機械再検査・衝突格子 φ
（5/34・1/19）と 1e-9 相互同定。

### CC10 センサス・FINESCAN・Farey 電池

CC10: 52 crossing・per-i {1:5,2:2,3:3,4:4,5:4,6:4,7:6,8:8,9:8,10:8}・
接線候補 0（k=9 の 1 から減少）。k=9 再実行が出版 CC9 を完全再現
（48・接線 1・手法較正）。CC 推移 k=3..10:
1, 10, 19, 22, 32, 38, 48, 52。
FINESCAN: 34,600 点の細 grid でも failure 区間はちょうど 4 つ。
Farey 電池（厳密・1,559 点）: (★)₁₀ 違反 0・(P3)₁₀ maxpos = 2 緊密・
(P0)₁₀ 違反 0・gap 違反 0・37 個の厳密有理 failure（整数 3 点込み）は
すべて 4 区間内（三重一致）。pos=2 ペア 16 種（i=0 を含むペアなし）。

## 検証プロトコル

- 全モード決定的・stdlib only・**fresh 2 回実行で全 13 出力ファイルが
  byte 一致**。
- 較正 8/8（u=1 は全 850,668 部分集合の 3 way 厳密一致）。
- 崩壊: 59 格子 φ の完全整数センサス + Q(√3)/Q(√2)/Q[cot(π/5)]/
  Q[cot(π/10)] 直接検証 + 事前登録 CG 予測チェック。
- 交換点: Sturm（Fraction）・bracket 内唯一根・完全有理根定理に基づく
  bracket 内有理根検定・TIE 再検査・cot 同定。
- CC: k=9 再実行で出版 CC9 を完全再現（手法較正）。
- k=7・k=8・k=9 の 3 出版アンカーを極値対コード経路で再現。

## 限界

- C10 の境界は float 二分のみ（Sturm 未認証）→ k10bounds が次課題
  （8 境界・k9bounds の 6 境界から増加）。
- C10 は予想（float 発見 + 厳密スポット電池の有限支持）。全称機械証明
  （k10full・K2652/K2657 way）は後続課題。
- (★)₁₀/(P3)₁₀/(P0)₁₀ は有限支持（全称証明は k ≤ 5・K2653）。
- 地図の gap_min_rel = −3.0e-15 は failure 点での float ノイズ
  （厳密電池は gap 違反 0）。
- COLLAPSE10 の「多重度 ≥ 5 ⟺ W=D=0」は手補題（k6collapse 系の
  初等論法・出版済み）に依存。4 次体検証は minpoly 既約性を前提
  （t⁴−10t²+5 は p=5 Eisenstein・5t⁴−10t²+1 はその相反多項式・
  有理根なし + Q 上 2 次分解なしの機械検証済み）。
- verdicts 不消費・11×11 空盤 UNKNOWN 不変・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。
