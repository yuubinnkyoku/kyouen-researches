---
id: K2663
title: "定理 T9a（k=9 クラスの構造: |B| = 38・rung 10 本のモデル較正 CALIBRATE OK 8/8・系 Tka の機械検証を k=9 に拡張・全 C(38,5) = 501,942 部分集合の 3 way 厳密一致・k=7/k=8 両アンカー再現）+ 定理 COLLAPSE9（W = D = 0 ⟺ t ∈ {√3, 1+√2}・崩壊 t は k=8 と同値だが両方とも孤立に変化・k-ladder 初の 2 孤立崩壊点・区間内崩壊点の消滅・1+√2 は k=8 の区間 2 内部から孤立化・√3 は mult 7 軸 {0,3,6,9} に構造変化・両点を Z[√2]/Z[√3] で浮動小数点なし直接検証・k=8 アンカー failure t=5/2 は k=9 で解除）+ 予想 C9（k=9 failure 判定: 3 区間 + 2 孤立点・区間数は k=7/k=8 と同数 3・交換点 3 つ cot(7π/32)/cot(3π/28)/cot(π/17) は厳密同定済み・2|x₉| は 3 区間の同じ側に揃わない初めての k・境界は float で Sturm 未認証）+ CC9 センサス 48 crossing（k=8 較正つき・推移 1/10/19/22/32/38/48・接線候補 1 は cot(7π/32) 近傍）+ FINESCAN（34,600 点で 3 区間ちょうど）+ 完全有理根定理 `_rational_roots_exact` 移植（K2661 開示バグの修正・bracket 内有理根検定へ変更・rr selftest 4 個）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- eps1
- k9-failure
relations:
- type: depends_on
  target: K2649
  note: 系 Tka（構造定理・手証明全称済み）の k=9 陽形モデル z_j = (t−i)^{18−j}(t+i)^j を較正対象として使用。機械検証は k ≤ 8 から k=9 に拡張された（定理自体は元から全称）
- type: related
  target: K2660
  note: k=8 予備調査（T8a + COLLAPSE8 + C8 + CC8）の直接の k=9 類似。k9prelim.py は k8prelim.py の直接一般化。COLLAPSE9 は COLLAPSE8 と同じ崩壊 t {√3, 1+√2} だが 1+√2 が区間内から孤立に転じ、区間内崩壊点が消滅。C9 は C5→…→C8→C9 のはしごで、Sturm 認証（k9bounds）が次課題
- type: related
  target: K2661
  note: k8bounds。本 kit は同 kit の完全有理根定理 `_rational_roots_exact` を k9prelim に移植し、k8prelim 由来の `_rational_roots_none` の 2 ギャップ（根 0 の見逃し・分母 q > 1 未テスト）を修正。Re((t+i)^13)→{0} の回帰 selftest を validate に追加
- type: related
  target: K2658
  note: k=7 予備調査。k9prelim は k=7 アンカー（p=17 t=4 W=D=233,186,704）を極値対コード経路で再現
- type: related
  target: K2656
  note: TIE 三角法の k=9 拡張（436 恒等式・k=7 再較正つき）。C9 の 3 交換点は TIE 因子の根として認証
- type: related
  target: K2653
  note: (★)・(P3)・(P0) は k ≤ 5 で全称証明済み。k=9 は Farey 電池 1,527 点の有限支持のみ（(★)₉ 違反 0・(P3)₉ maxpos = 2 緊密・(P0)₉ 違反 0）
aliases:
- THEOREM T9a (k=9 model calibration, machine check, 1130z): the k=9 class (m = p^9*u, p = A^2+B^2 prime 1 mod 4, A > B >= 1, gcd 1, opposite parity, u odd product of 3 mod 4 primes) has 38 points = rung 0 (2 points) + rungs 1..9 (4 points each); the t-normalized model z_j = (t-i)^(18-j)(t+i)^j (j = 0..9, H_r = Re z_j, x_r = Im z_j, rung r = 9-j) matches the Z[i]-class integer point set as SETS in 8/8 cases (p in {5,13,17,29,41,37}, u in {1,3}), and for the 6 u=1 cases the exact integer W/D of ALL C(38,5) = 501,942 subsets matches three-way (brute integer layout vs extreme-pair integer layout vs extreme-pair model layout). Extends the machine check of Corollary Tka (K2649, universally hand-proved) from k <= 8 to k = 9. Both published anchors reproduced: k=7 (p=17, t=4, W=D=233,186,704) and k=8 (p=29, t=5/2, W=D=193,943,762,880).
- THEOREM COLLAPSE9 (exact, universal over real t > 1, 1130z): W(t) = D(t) = 0 iff t in {sqrt(3), 1+sqrt(2)} — the same collapse t-values as k=8, but BOTH now ISOLATED. Hand lemma (coincidence iff lattice phi) + exact integer multiplicity census over all 47 lattice phi values of the k=9 rung pairs (max multiplicity >= 5 ONLY at phi = pi/6 and pi/8: at pi/6 mult 7 on (0,+-R) with rungs {0,3,6,9}, 38 -> 6 distinct points; at pi/8 mult 5 on (0,+-R) with rungs {0,4,8} plus 4 diagonal classes with rungs {1,3,5,7,9}, 38 -> 8 distinct points; runners-up pi/12, pi/10, pi/5 have mult 4) + direct verification in Z[sqrt(3)] and Z[sqrt(2)] with NO floats. t=1 boundary: mult 10 (rungs {1,3,5,7,9}). NEW PHENOMENA vs k=8: (a) first k with TWO ISOLATED collapse points — 1+sqrt(2) moves from INSIDE k=8 failure interval 2 to isolated at k=9 (interval 2 shifted to (2.844, 2.864); 6 nearby exact rational spots all gap > 0), so the k=6-type interval-internal collapse DISAPPEARS from the ladder; (b) the k=8 anchor failure t=5/2 (W=D=193,943,762,880) is NOT a failure at k=9 (W=4,072,819,020,480, D=5,624,369,123,520); (c) sqrt(3) rung structure changes (k=8: mult 6 diagonal + mult 5 axial; k=9: mult 7 axial only, rungs {0,3,6,9}).
- CONJECTURE C9 (float discovery, NOT Sturm-certified, 1130z): for the k=9 model, failure (D = W) occurs exactly on 3 intervals: (1.208990579, 1.228003798) with value 2|x7| -> 2|x9|, (2.844298201, 2.863947304) with value 2|x5| -> 2|x9|, (5.251639181, 5.454710419) with value 2|x9| -> 2|x8|, PLUS the 2 isolated points sqrt(3) and 1+sqrt(2) (exact). Interval count stays 3 (k=7, k=8: 3; k=4,5,6: 2). NEW vs k=8: the dominant value 2|x9| does NOT sit on the same side of all 3 intervals (high-t side of intervals 1-2, low-t side of interval 3; at k=8, 2|x8| was on the low-t side of all 3). Interval 1 does not touch t = 1 (first fail 1.21). t = 50..10000 non-failure. Boundaries are float bisection only (width ~1e-16); k9bounds (Sturm certification of the 6 crossing polynomials, K2659/K2661 analog) is the next task.
- EXACT EXCHANGE IDENTIFICATION (exchcot, Sturm + cot lemma, 1130z): k=9 has THREE failure-value exchange points (k=8 had 2): cot(7*pi/32) = 1.218503525588 (unique root in bracket of x9 - x7, elementary factor Re((t+i)^16), no rational roots), cot(3*pi/28) = 2.857835809272 (unique root of x9 - x5, elementary Re((t+i)^14), rational roots +-1 OUTSIDE the bracket — first k where an elementary exchange factor has rational roots; the check is now "no rational root IN the bracket", via the complete rational-root theorem _rational_roots_exact ported from k8bounds K2661, fixing the two k8prelim gaps disclosed there), and cot(pi/17) = 5.349527505510 (unique root of x9 + x8, elementary Im((t+i)^17), no rational roots). All three cross-identified with collision-lattice phi values (7/32, 3/28, 1/17) within 1e-9.
- CC9 CENSUS (float, methodology-calibrated, 1130z): 48 crossings of W = 2|H_i|, per-i {1:5, 2:4, 3:3, 4:6, 5:4, 6:4, 7:6, 8:8, 9:8}, 1 tangency candidate (near-tangential crossing at t ~ 1.2185 = cot(7*pi/32), |g| = 1.14e-4). The SAME code at k=8 reproduces the published CC8 exactly (38, {1:5,2:2,3:3,4:4,5:4,6:6,7:6,8:8}, 0; K2660). CC count progression k=3..9: 1, 10, 19, 22, 32, 38, 48.
- FINESCAN (1130z): fine grid 34,600 points (step 2e-4 in (1,6], 1e-3 in (6,12], 5e-3 in (12,30]) finds exactly the same 3 failure intervals (6 transitions), boundaries agreeing with the coarse map to ~1e-9.
- FINITE SPOT BATTERY (exact integer arithmetic, 1,527 unique points, 1130z): Farey B <= 12 in (1,30] (1,334) + targeted (CC9 crossings and collision lattice values +-1e-6; 224) + deterministic random (3): (star)_9 violations 0, (P3)_9 maxpos = 2 (tight), (P0)_9 violations 0, gap >= 0 violations 0. 19 exact rational failure points, ALL inside the 3 float intervals, NONE outside (triple consistency). pos = 2 rung-pair census (15 pairs): {1,3},{1,6},{1,8},{2,7},{2,9},{3,8},{3,9},{4,5},{4,7},{4,9},{5,6},{5,8},{6,7},{7,8},{8,9} (no pair containing i = 0).
- EXTREME-PAIR W/D DECOMPOSITION (exact, unchanged from k7prelim/k8prelim, 1130z): W = min over x-extreme pairs (i,j) of max(X_j - X_i, minyspan(band_ij)), D likewise in the 45-degree frame; validated float 7/7, exact integer 3/3 vs full C(38,5) enumeration, and both published anchors (k=7 p=17 t=4 and k=8 p=29 t=5/2) reproduced exactly through the same code path.
artifacts:
- path: research/experiments/k9-prelim-1130z-20261219/scripts/k9prelim.py
  role: proof
  note: 本体（validate/calibrate/ang/tie/collapse/map/finescan/cc/exchcot/farey/report 全モード・整数/Fraction 演算・決定的・stdlib only・k8prelim.py の直接一般化 + `_rational_roots_exact` 移植と rr selftest 追加）
- path: research/experiments/k9-prelim-1130z-20261219/outputs/k9validate.json
  role: evidence
  note: 極値対 vs 全列挙（float 7・整数 3・k=7/k=8 両アンカー再現・rr selftest 4 個）
- path: research/experiments/k9-prelim-1130z-20261219/outputs/k9calibrate.json
  role: evidence
  note: T9a 較正 8/8（集合一致・u=1 全 501,942 部分集合 3 way W/D 一致）
- path: research/experiments/k9-prelim-1130z-20261219/outputs/k9collapse.json
  role: evidence
  note: COLLAPSE9（47 格子 φ の多重度センサス・Z[√2]/Z[√3] 直接検証・2 孤立崩壊点・t=1 境界 mult 10・孤立スポット 11 点すべて gap > 0）
- path: research/experiments/k9-prelim-1130z-20261219/outputs/k9map.json
  role: evidence
  note: failure 地図（3 区間・二分端点 float・3 交換点・大 t 探針・ftype 構造 2x5/2x7/2x8/2x9）
- path: research/experiments/k9-prelim-1130z-20261219/outputs/k9finescan.json
  role: evidence
  note: 細 grid failure 区間検査（34,600 点・3 区間ちょうど・粗い地図と一致）
- path: research/experiments/k9-prelim-1130z-20261219/outputs/k9exchcot.json
  role: evidence
  note: 交換点厳密同定（Sturm 1/0・TIE 因子分解・bracket 内有理根検定・cot 同定 7π/32・3π/28・π/17・Re(14) の bracket 外有理根 ±1 記録）
- path: research/experiments/k9-prelim-1130z-20261219/outputs/k9cc.json
  role: evidence
  note: CC9 センサス 48 crossing・per-i 内訳・接線候補 1・k=8 較正（CC8 完全再現）
- path: research/experiments/k9-prelim-1130z-20261219/outputs/k9farey-B1-6.json
  role: evidence
  note: Farey 電池 B ≤ 6 + 的定 + 乱数（厳密 WD_int・(★)/(P3)/(P0)/gap 違反 0）
- path: research/experiments/k9-prelim-1130z-20261219/outputs/k9farey-B7-9.json
  role: evidence
  note: Farey 電池 B ∈ [7,9]
- path: research/experiments/k9-prelim-1130z-20261219/outputs/k9farey-B10-12.json
  role: evidence
  note: Farey 電池 B ∈ [10,12]
- path: research/experiments/k9-prelim-1130z-20261219/outputs/k9ang.json
  role: evidence
  note: ANG（等角間隔・円上・衝突格子 64 行）
- path: research/experiments/k9-prelim-1130z-20261219/outputs/k9tie.json
  role: evidence
  note: TIE 436 恒等式（k=7 較正 + k=9）・k=7 出版形 2 本の再現
- path: research/experiments/k9-prelim-1130z-20261219/outputs/k9prelim-report.json
  role: evidence
  note: 統合レポート（全モード merge・summary・交換点-cot 相互同定・崩壊点 vs 区間の交差検査・19 有理 failure の区間内全数）
- path: research/experiments/k9-prelim-1130z-20261219/proof.md
  role: proof
  note: 主張・方法・検証プロトコル・限界・own bug 開示（README.md は同内容の日本語要約）
- path: research/experiments/k9-prelim-1130z-20261219/MANIFEST-sha256.txt
  role: doc
  note: 全 16 ファイル sha256（自己エントリ除外）
---

## 命題

### 定理 T9a（厳密・機械検証）

k=9 クラス（m = p⁹u・p = A²+B² ≡ 1 mod 4 素数・A > B ≥ 1・
gcd(A,B) = 1・A,B 逆偶奇・u は 3 mod 4 素数の積で奇数）の点集合は
38 点 = rung 0（2 点 (0,±H₀)）+ rung 1..9（各 4 点 (±x_r,±H_r)）。
t 正規化モデル z_j = (t−i)^{18−j}(t+i)^j（j = 0..9・H_r = Re z_j・
x_r = Im z_j・rung r = 9−j）は Z[i] 類の整数点集合と 8/8 ケース
（p ∈ {5,13,17,29,41,37}・u ∈ {1,3}）で集合として完全一致、
u=1 の 6 ケースは全 C(38,5) = 501,942 部分集合の厳密整数 W/D が
brute・極値対（整数側）・極値対（モデル側）の 3 way で完全一致
（CALIBRATE OK 8/8）。系 Tka（K2649・手証明で全称済み）の機械検証が
k=9 に拡張された。k=7（p=17・t=4・W=D=233,186,704）と k=8
（p=29・t=5/2・W=D=193,943,762,880）の両出版アンカーを同一コード
経路で再現。

### 定理 COLLAPSE9（厳密・実 t > 1 で全称）

**W(t) = D(t) = 0 ⟺ t ∈ {√3, 1+√2}**。崩壊 t は k=8 と同値・
**両方とも孤立**。

手補題（点の一致 ⟺ 格子 φ）+ k=9 rung 対の全 47 格子 φ 値における
多重度の完全センサス（整数演算・多重度 ≥ 5 は φ = π/6 と π/8 のみ）+
両点での Z[√3] / Z[√2] 直接検証（浮動小数点なし）。

- φ = π/6（t = √3）: 多重度 7（(0,±R)・rung {0,3,6,9}）・38 点 → 6 点。
- φ = π/8（t = 1+√2）: 多重度 5（(0,±R)・rung {0,4,8} と斜め 4 類・
  rung {1,3,5,7,9}）・38 点 → 8 点。
- 次点: φ = π/12・π/10・π/5（多重度 4）。t = 1 境界: 多重度 10
  （rung {1,3,5,7,9}）。

**新現象**: ①初の **2 孤立崩壊点**。k=8 で 1+√2 は区間 2 の内部
（k=6 型の区間内崩壊）だったが、k=9 では区間 2 が (2.844, 2.864) に
移動して孤立化（近傍有理 6 点すべて gap > 0）・**区間内崩壊点が
ラダーから消滅**。②k=8 の p=29 アンカー failure t=5/2 は k=9 では
非 failure（W ≠ D）・k=7 アンカー t=4 も同様。③√3 の rung 構造は
変化（k=8: mult 6 斜め + mult 5 軸 → k=9: mult 7 軸のみ）。④有理 t
では両方不可視・Farey 電池の 19 個の厳密有理 failure 点はすべて
3 区間の内部。

### 予想 C9（float 発見・未認証）

k=9 モデルの failure（D = W）はちょうど 3 区間 + 2 孤立点:

- (≈1.208990579, ≈1.228003798): 値 2|x₇| → 2|x₉|・交換点 cot(7π/32)
- (≈2.844298201, ≈2.863947304): 値 2|x₅| → 2|x₉|・交換点 cot(3π/28)
- (≈5.251639181, ≈5.454710419): 値 2|x₉| → 2|x₈|・交換点 cot(π/17)
- 孤立点 √3 と 1+√2（ともに厳密・COLLAPSE9）

区間数は 3（k=7, k=8 と同数）。**2|x₉| は 3 区間の同じ側に揃わない**
（区間 1・2 は高 t 側・区間 3 は低 t 側・k=8 までの 2|x_k| は常に
低 t 側）。区間 1 は t = 1 に接しない。t = 50..10000 非 failure。
境界は float 二分のみ。k9bounds が次課題。

### 交換点の厳密同定（Sturm + cot 補題）

k=9 は 3 交換点（k=8 の 2 点から増加）:

- 2x7 ↔ 2x9: x₉−x₇ の唯一根 cot(7π/32) = 1.218503525588
  （初等因子 Re((t+i)^16)・有理根なし）
- 2x5 ↔ 2x9: x₉−x₅ の唯一根 cot(3π/28) = 2.857835809272
  （初等因子 Re((t+i)^14)・**bracket 外に有理根 ±1**（cot(π/4), cot(3π/4)）
  ・bracket 内有理根なし）
- 2x9 ↔ 2x8: x₉+x₈ の唯一根 cot(π/17) = 5.349527505510
  （初等因子 Im((t+i)^17)・有理根なし）

Sturm 1/0（bracket ±1e-6）・TIE 因子分解機械再検査・衝突格子 φ
（7/32・3/28・1/17）と 1e-9 相互同定。

**開示**: k8prelim 由来の `_rational_roots_none`（2 ギャップ・K2661
開示済み）を完全有理根定理 `_rational_roots_exact`（k8bounds 移植）
に置換し、チェックを「多項式全体で有理根なし」から「bracket 内に
有理根なし」に修正。Re((t+i)^14) の bracket 外有理根 ±1 が正当に
記録される。validate に rr selftest 4 個（Re13→{0} は k8prelim が
偽陰性だった開示済みケースの回帰テスト）。

### CC9 センサス・FINESCAN・Farey 電池

CC9: 48 crossing・per-i {1:5,2:4,3:3,4:6,5:4,6:4,7:6,8:8,9:8}・
接線候補 1（cot(7π/32) 近傍の near-tangential crossing・|g|=1.14e-4）。
k=8 再実行が出版 CC8 を完全再現（手法較正）。
CC 推移 k=3..9: 1, 10, 19, 22, 32, 38, 48。
FINESCAN: 34,600 点の細 grid でも failure 区間はちょうど 3 つ。
Farey 電池（厳密・1,527 点）: (★)₉ 違反 0・(P3)₉ maxpos = 2 緊密・
(P0)₉ 違反 0・gap 違反 0・19 個の厳密有理 failure はすべて 3 区間内
（三重一致）。pos=2 ペア 15 種（i=0 を含むペアなし）。

## 検証プロトコル

- 全モード決定的・stdlib only・**fresh 2 回実行で全 13 出力ファイルが
  byte 一致**。
- 較正 8/8（u=1 は全 501,942 部分集合の 3 way 厳密一致）。
- 崩壊: 47 格子 φ の完全整数センサス + Z[√2]/Z[√3] 直接検証。
- 交換点: Sturm（Fraction）・bracket 内唯一根・完全有理根定理に基づく
  bracket 内有理根検定・TIE 再検査・cot 同定。
- CC: k=8 再実行で出版 CC8 を完全再現（手法較正）。
- k=7・k=8 両出版アンカーを極値対コード経路で再現。

## 限界

- C9 の境界は float 二分のみ（Sturm 未認証）→ k9bounds が次課題。
- C9 は予想（float 発見 + 厳密スポット電池の有限支持）。全称機械証明
  （k9full・K2652/K2657 way）は後続課題。
- (★)₉/(P3)₉/(P0)₉ は有限支持（全称証明は k ≤ 5・K2653）。
- 地図の gap_min_rel = −3.0e-16 は failure 点での float ノイズ
  （厳密電池は gap 違反 0）。
- CC9 の接線候補 1 本は float 判定（真の接線かどうかは未認証）。
- verdicts 不消費・11×11 空盤 UNKNOWN 不変・check.py/build.py 未実施
  （repo checkout なし・慣例開示）・Lean 形式化未実施。
