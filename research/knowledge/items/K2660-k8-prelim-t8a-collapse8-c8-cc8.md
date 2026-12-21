---
id: K2660
title: "定理 T8a（k=8 クラスの構造: |B| = 34・rung 9 本のモデル較正 CALIBRATE OK 8/8・系 Tka の機械検証を k=8 に拡張・全 C(34,5) = 278,256 部分集合の 3 way 厳密一致）+ 定理 COLLAPSE8（W = D = 0 ⟺ t ∈ {√3, 1+√2}・k-ladder 初の 2 崩壊点・√3 は k=7 から継続の孤立 failure 点・1+√2 は区間 2 内部の k=6 型連続縮退崩壊・両点を Z[√2]/Z[√3] で浮動小数点なし直接検証）+ 予想 C8（k=8 failure 判定: 3 区間 + 孤立点 √3・区間数は k=7 と同数 3・値 2|x₈| が 3 区間すべての低 t 側・交換点 cot(5π/26)/cot(π/15) は厳密同定済み・境界は float で Sturm 未認証）+ CC8 センサス 38 crossing（k=7 較正つき・推移 1/10/19/22/32/38）+ FINESCAN（34,600 点の細 grid で 3 区間ちょうどを確認・k7prelim にない追加モード）+ 極値対 W/D 分解（k=7 出版アンカー再現）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- eps1
- k8-failure
relations:
- type: depends_on
  target: K2649
  note: 系 Tka（構造定理・手証明全称済み）の k=8 陽形モデル z_j = (t−i)^{16−j}(t+i)^j を較正対象として使用。機械検証は k ≤ 7 から k=8 に拡張された（定理自体は元から全称）
- type: related
  target: K2658
  note: k=7 予備調査（T7a + C7 + CC7 + COLLAPSE7）の直接の k=8 類似。k8prelim.py は k7prelim.py の直接一般化。COLLAPSE8 は COLLAPSE7 の k=8 版だが、2 崩壊点・逆の種類（孤立 vs 区間内）という新現象を含む。C8 は C5→C6→C7→C8 のはしごで、C5/C6 が K2652/K2657 で昇格したのと同じ経路（Sturm 認証 → 全称機械証明）が次課題
- type: related
  target: K2659
  note: k=7 境界 Sturm 認証。k8bounds（C8 の 6 境界の交差多項式 Sturm 認証）が K2659 の k=8 版として次課題。k=7 では 6 境界すべてが非初等だったのに対し k=8 の境界の代数的性格（初等 vs 非初等）は未調査
- type: related
  target: K2657
  note: k=6 境界 Sturm 認証 + σ₆ = cot(π/11) 同定。exchcot は同 kit の cot 補題（k 非依存）を k=8 の 2 交換点に再適用し prelim 段階で厳密同定まで完了（k=6 と同じく prelim 段階で厳密同定）
- type: related
  target: K2656
  note: TIE 三角法の k=8 拡張（256 恒等式・k=7 再較正つき）。C8 の 2 交換点は TIE 因子の根として認証
- type: related
  target: K2653
  note: (★)・(P3)・(P0) は k ≤ 5 で全称証明済み。k=8 は Farey 電池 1,483 点の有限支持のみ（(★)₈ 違反 0・(P3)₈ maxpos = 2 緊密・(P0)₈ 違反 0）
aliases:
- THEOREM T8a (k=8 model calibration, machine check, 0930z): the k=8 class (m = p^8*u, p = A^2+B^2 prime 1 mod 4, A > B >= 1, gcd 1, opposite parity, u odd product of 3 mod 4 primes) has 34 points = rung 0 (2 points) + rungs 1..8 (4 points each); the t-normalized model z_j = (t-i)^(16-j)(t+i)^j (j = 0..8, H_r = Re z_j, x_r = Im z_j, rung r = 8-j) matches the Z[i]-class integer point set as SETS in 8/8 cases (p in {5,13,17,29,41,37}, u in {1,3}), and for the 6 u=1 cases the exact integer W/D of ALL C(34,5) = 278,256 subsets matches three-way (brute integer layout vs extreme-pair integer layout vs extreme-pair model layout). Extends the machine check of Corollary Tka (K2649, universally hand-proved) from k <= 7 to k = 8.
- THEOREM COLLAPSE8 (exact, universal over real t > 1, 0930z): W(t) = D(t) = 0 iff t in {sqrt(3), 1+sqrt(2)}. Hand lemma (coincidence iff lattice phi) + exact integer multiplicity census over all 35 lattice phi values of the k=8 rung pairs (max multiplicity >= 5 ONLY at phi = pi/6 and pi/8: at pi/6 mult 6 on 4 diagonal classes with rungs {1,2,4,5,7,8} and mult 5 on (0,+-R) with rungs {0,3,6}, 34 -> 6 distinct points; at pi/8 mult 5 on (0,+-R) with rungs {0,4,8}, 34 -> 8 distinct points; runners-up pi/10 and pi/5 have mult 4) + direct verification in Z[sqrt(3)] and Z[sqrt(2)] with NO floats (point coordinates built over the quadratic ring, multiplicity counted exactly). t=1 boundary: mult 9 at (+-R,0) (rungs {0,2,4,6,8}). NEW PHENOMENA vs k <= 7: (a) first k with TWO collapse points; (b) the two are of OPPOSITE kinds — sqrt(3) is an ISOLATED failure point (strictly between failure intervals 1 and 2; 5 nearby exact rational spots all gap > 0; persists from k=7 with changed rung structure), while 1+sqrt(2) lies INSIDE failure interval 2 with the failure value 2|x8| shrinking to 0 continuously (the k=6-type interval-internal collapse, absent at k=7; 6 nearby exact rational spots all gap = 0); (c) both irrational hence invisible to rational t — all 26 exact rational battery failures lie inside the 3 intervals.
- CONJECTURE C8 (float discovery, NOT Sturm-certified, 0930z): for the k=8 model, failure (D = W) occurs exactly on 3 intervals: (1.443690803, 1.457545895) with value 2|x8| -> 2|x5|, (2.301050610, 2.544447846) with value 2|x8| throughout (contains the collapse point t = 1+sqrt(2) with W = D = 0 and the p = 29 calibration case t = 5/2, W = D = 193,943,762,880 exact), (4.609333490, 4.809546519) with value 2|x8| -> 2|x7|, PLUS the isolated point sqrt(3) (exact). Interval count stays 3 (k=7: 3; k=4,5,6: 2). Interval 1 does not touch t = 1 (first fail 1.445). t = 50..10000 non-failure. Boundaries are float bisection only (width ~1e-16); k8bounds (Sturm certification of the 6 crossing polynomials, K2659 analog) is the next task.
- EXACT EXCHANGE IDENTIFICATION (exchcot, Sturm + cot lemma, 0930z): the 2 failure-value exchange points are exactly cot(5*pi/26) = 1.448750112781 (unique root in bracket of x8 - x5 = -2*Re((t+i)^13)*(3t^2-1), elementary factor Re((t+i)^13), no rational roots) and cot(pi/15) = 4.704630109478 (unique root of x8 + x7 = -2t*Im((t+i)^15), elementary Im((t+i)^15), no rational roots). Both are collision-lattice phi values (5/26 with s = 13 = 8+5; 1/15 with s = 15 = 8+7), cross-identified within 1e-9.
- CC8 CENSUS (float, methodology-calibrated, 0930z): 38 crossings of W = 2|H_i|, per-i {1:5, 2:2, 3:3, 4:4, 5:4, 6:6, 7:6, 8:8}, 0 tangency candidates. The SAME code at k=7 reproduces the published CC7 exactly (32, {1:3,2:4,3:5,4:4,5:4,6:6,7:6}, 0; K2658). CC count progression k=3..8: 1, 10, 19, 22, 32, 38.
- FINESCAN (new k=8 mode vs k7prelim, 0930z): fine grid 34,600 points (step 2e-4 in (1,6], 1e-3 in (6,12], 5e-3 in (12,30]) finds exactly the same 3 failure intervals (6 transitions), boundaries agreeing with the coarse map to ~1e-9 — the coarse map grid (5e-3) missed no narrow interval.
- FINITE SPOT BATTERY (exact integer arithmetic, 1,483 points, 0930z): Farey B <= 12 in (1,30] (1,335) + targeted (CC8 crossings and collision lattice values +-1e-6; 174) + deterministic random (3): (star)_8 violations 0 (W = 2|H_i| never), (P3)_8 maxpos = 2 (tight), (P0)_8 violations 0, gap >= 0 violations 0. 26 exact rational failure points, ALL inside the 3 float intervals, NONE outside (triple consistency: exact battery vs coarse map vs finescan). pos = 2 rung-pair census (12 pairs): {1,3},{1,6},{1,8},{2,6},{2,7},{3,8},{4,5},{4,7},{5,6},{5,8},{6,7},{7,8} (no pair containing i = 0).
- EXTREME-PAIR W/D DECOMPOSITION (exact, unchanged from k7prelim, 0930z): W = min over x-extreme pairs (i,j) of max(X_j - X_i, minyspan(band_ij)), D likewise in the 45-degree frame; validated float 7/7, exact integer 3/3 vs full C(34,5) enumeration, and the k=7 published anchor (p=17, t=4: W = D = 233,186,704, K2658) reproduced exactly through the same code path.
artifacts:
- path: research/experiments/k8-prelim-0930z-20261219/scripts/k8prelim.py
  role: proof
  note: 本体（validate/calibrate/ang/tie/collapse/map/finescan/cc/exchcot/farey/report 全モード・整数/Fraction 演算・決定的・stdlib only・k7prelim.py の直接一般化 + finescan モードと 2 崩壊点の Z[√d] 直接検証の一般化）
- path: research/experiments/k8-prelim-0930z-20261219/outputs/k8validate.json
  role: evidence
  note: 極値対 vs 全列挙（float 7・整数 3・k=7 出版アンカー p=17 t=4 W=D=233,186,704 再現）
- path: research/experiments/k8-prelim-0930z-20261219/outputs/k8calibrate.json
  role: evidence
  note: T8a 較正 8/8（集合一致・u=1 全 278,256 部分集合 3 way W/D 一致）
- path: research/experiments/k8-prelim-0930z-20261219/outputs/k8collapse.json
  role: evidence
  note: COLLAPSE8（35 格子 φ の多重度センサス・Z[√2]/Z[√3] 直接検証・2 崩壊点・t=1 境界 mult 9・孤立/区間内スポット）
- path: research/experiments/k8-prelim-0930z-20261219/outputs/k8map.json
  role: evidence
  note: failure 地図（3 区間・二分端点 float・2 交換点・大 t 探針・ftype 構造 2x8/2x5/2x7）
- path: research/experiments/k8-prelim-0930z-20261219/outputs/k8finescan.json
  role: evidence
  note: 細 grid failure 区間検査（34,600 点・3 区間ちょうど・粗い地図と一致）
- path: research/experiments/k8-prelim-0930z-20261219/outputs/k8exchcot.json
  role: evidence
  note: 交換点厳密同定（Sturm 1/0・TIE 因子分解・有理根なし・cot 同定 5π/26 と π/15）
- path: research/experiments/k8-prelim-0930z-20261219/outputs/k8cc.json
  role: evidence
  note: CC8 センサス 38 crossing・per-i 内訳・k=7 較正（CC7 完全再現）
- path: research/experiments/k8-prelim-0930z-20261219/outputs/k8farey-B1-6.json
  role: evidence
  note: Farey 電池 B ≤ 6 + 的定 + 乱数（厳密 WD_int・(★)/(P3)/(P0)/gap 違反 0）
- path: research/experiments/k8-prelim-0930z-20261219/outputs/k8farey-B7-9.json
  role: evidence
  note: Farey 電池 B ∈ [7,9]
- path: research/experiments/k8-prelim-0930z-20261219/outputs/k8farey-B10-12.json
  role: evidence
  note: Farey 電池 B ∈ [10,12]
- path: research/experiments/k8-prelim-0930z-20261219/outputs/k8ang.json
  role: evidence
  note: ANG（等角間隔・円上・衝突格子 49 行）
- path: research/experiments/k8-prelim-0930z-20261219/outputs/k8tie.json
  role: evidence
  note: TIE 256 恒等式（k=7 較正 + k=8）・k=7 出版形 2 本の再現
- path: research/experiments/k8-prelim-0930z-20261219/outputs/k8prelim-report.json
  role: evidence
  note: 統合レポート（全モード merge・summary・交換点-cot 相互同定・崩壊点 vs 区間の交差検査）
- path: research/experiments/k8-prelim-0930z-20261219/proof.md
  role: proof
  note: 主張・方法・検証プロトコル・限界・own bug 開示（README.md は同内容の日本語要約）
- path: research/experiments/k8-prelim-0930z-20261219/MANIFEST-sha256.txt
  role: doc
  note: 全 16 ファイル sha256（自己エントリ除外）
---

## 命題

### 定理 T8a（厳密・機械検証）

k=8 クラス（m = p⁸u・p = A²+B² ≡ 1 mod 4 素数・A > B ≥ 1・
gcd(A,B) = 1・A,B 逆偶奇・u は 3 mod 4 素数の積で奇数）の点集合は
34 点 = rung 0（2 点 (0,±H₀)）+ rung 1..8（各 4 点 (±x_r,±H_r)）。
t 正規化モデル z_j = (t−i)^{16−j}(t+i)^j（j = 0..8・H_r = Re z_j・
x_r = Im z_j・rung r = 8−j）は Z[i] 類の整数点集合と 8/8 ケース
（p ∈ {5,13,17,29,41,37}・u ∈ {1,3}）で集合として完全一致、
u=1 の 6 ケースは全 C(34,5) = 278,256 部分集合の厳密整数 W/D が
brute・極値対（整数側）・極値対（モデル側）の 3 way で完全一致
（CALIBRATE OK 8/8）。系 Tka（K2649・手証明で全称済み）の機械検証が
k=8 に拡張された。

### 定理 COLLAPSE8（厳密・実 t > 1 で全称）

**W(t) = D(t) = 0 ⟺ t ∈ {√3, 1+√2}**。k-ladder で初の **2 つの崩壊点**。

手補題（点の一致 ⟺ 格子 φ）+ k=8 rung 対の全 35 格子 φ 値における
多重度の完全センサス（整数演算・多重度 ≥ 5 は φ = π/6 と π/8 のみ）+
両点での Z[√3] / Z[√2] 直接検証（浮動小数点なし）。

- φ = π/6（t = √3）: 多重度 6（斜め 4 類・rung {1,2,4,5,7,8}）+
  多重度 5（(0,±R)・rung {0,3,6}）・34 点 → 6 点。
- φ = π/8（t = 1+√2）: 多重度 5（(0,±R)・rung {0,4,8}）・34 点 → 8 点。
- 次点: φ = π/10・π/5（多重度 4）。t = 1 境界: 多重度 9（rung {0,2,4,6,8}）。

**新現象**: ①初の 2 崩壊点。②2 点が逆の種類 — √3 は**孤立 failure 点**
（区間 1 と 2 の間・近傍有理 5 点すべて gap > 0 厳密・k=7 から継続）、
1+√2 は**区間 2 の内部**（近傍有理 6 点すべて gap = 0・値 2|x₈| が 0 に
連続縮退する k=6 型・k=7 には不在だった型の再出現）。③√3 は k=7 と同じ
t で孤立崩壊点として残存（rung 構造は変化）。④有理 t では両方不可視・
Farey 電池の 26 個の厳密有理 failure 点はすべて 3 区間の内部。

### 予想 C8（float 発見・未認証）

k=8 モデルの failure（D = W）はちょうど 3 区間 + 孤立点 √3:

- (≈1.443690803, ≈1.457545895): 値 2|x₈| → 2|x₅|・交換点 cot(5π/26)
- (≈2.301050610, ≈2.544447846): 値 2|x₈| が全区間で継続・内部点
  t = 1+√2 で W = D = 0・t = 5/2（p=29 較正ケース・W = D = 193,943,762,880
  厳密）を含む
- (≈4.609333490, ≈4.809546519): 値 2|x₈| → 2|x₇|・交換点 cot(π/15)

区間数は 3（k=7 と同数）。区間 1 は t = 1 に接しない。t = 50..10000
非 failure。境界は float 二分のみ。k8bounds が次課題。

### 交換点の厳密同定（Sturm + cot 補題）

2x8 ↔ 2x5 の交換点は x₈−x₅ = −2·Re((t+i)^13)·(3t²−1) の唯一根
cot(5π/26) = 1.448750112781、2x8 ↔ 2x7 の交換点は
x₈+x₇ = −2t·Im((t+i)^15) の唯一根 cot(π/15) = 4.704630109478
（bracket ±1e-6・Sturm 1/0・有理根なし・TIE 因子分解機械再検査・
衝突格子 φ 5/26・1/15 と 1e-9 相互同定）。

### CC8 センサス・FINESCAN・Farey 電池

CC8: 38 crossing・per-i {1:5,2:2,3:3,4:4,5:4,6:6,7:6,8:8}・接線 0
（k=7 再実行が出版 CC7 を完全再現。推移 k=3..8: 1,10,19,22,32,38）。
FINESCAN（k=8 追加モード）: 34,600 点の細 grid でも failure 区間は
ちょうど 3 つ・粗い地図と一致（見落とし区間なし）。
Farey 電池（厳密・1,483 点）: (★)₈ 違反 0・(P3)₈ maxpos = 2 緊密・
(P0)₈ 違反 0・gap 違反 0・26 個の厳密有理 failure はすべて 3 区間内
（三重一致: 厳密電池 vs 粗い地図 vs finescan）。

## 検証プロトコル

- 全モード決定的・stdlib only・**fresh 2 回実行で全 13 出力ファイルが
  byte 一致**。
- 較正 8/8（u=1 は全 278,256 部分集合の 3 way 厳密一致）。
- 崩壊: 35 格子 φ の完全整数センサス + Z[√2]/Z[√3] 直接検証。
- 交換点: Sturm（Fraction）・唯一根・有理根検定・TIE 再検査・cot 同定。
- CC: k=7 再実行で出版 CC7 を完全再現（手法較正）。
- k=7 出版アンカー（p=17 t=4 W=D=233,186,704）を極値対コード経路で再現。

## 限界

- C8 の境界は float 二分のみ（Sturm 未認証）→ k8bounds が次課題。
- C8 は予想（float 発見 + 厳密スポット電池の有限支持）。全称機械証明
  （k8full・K2652/K2657 way）は後続課題。
- (★)₈/(P3)₈/(P0)₈ は有限支持（全称証明は k ≤ 5・K2653）。
- 地図の gap_min_rel = −4.5e-14 は崩壊点近傍の failure 点での float
  ノイズ（厳密電池は gap 違反 0）。
- verdicts 不消費・11×11 空盤 UNKNOWN 不変・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。
