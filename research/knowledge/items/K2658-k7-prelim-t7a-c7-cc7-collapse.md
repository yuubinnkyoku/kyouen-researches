---
id: K2658
title: "定理 T7a（k=7 クラスの構造: |B| = 30・rung 8 本のモデル較正 CALIBRATE OK 8/8・系 Tka の機械検証を k=7 に拡張・全 C(30,5) = 142,506 部分集合の 3 way 厳密一致）+ 定理 COLLAPSE7（W = D = 0 ⟺ t = √3・実 t > 1 で全称・√3 は k-ladder 初の孤立 failure 点）+ 予想 C7（k=7 failure 判定: 3 区間 + 孤立点 √3・初の 3 区間・値 2|x₅|/2|x₄|/2|x₇|/2|x₆|・交換点 cot(5π/24)/cot(3π/22)/cot(π/13) は厳密同定済み・境界は float で Sturm 未認証）+ CC7 センサス 32 crossing（k=6 較正つき・推移 1/10/19/22/32）+ 極値対 W/D 分解（C(30,5) 列挙なしの厳密評価・k=6 出版アンカー再現）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- eps1
- k7-failure
relations:
- type: depends_on
  target: K2649
  note: 系 Tka（構造定理・手証明全称済み）の k=7 陽形モデル z_j = (t−i)^{14−j}(t+i)^j を較正対象として使用。機械検証は k ≤ 6 から k=7 に拡張された（定理自体は元から全称）
- type: related
  target: K2655
  note: k=6 予備調査（T6a + C6 + CC6 + COLLAPSE）の直接の k=7 類似。C7 は C5→C6→C7 のはしごで、C5/C6 が K2652/K2657 で昇格したのと同じ経路（Sturm 認証 → 全称機械証明）が次課題。COLLAPSE7 は K2655 追補の COLLAPSE（W=D=0 ⟺ √3）の k=7 版だが、√3 が failure 区間外の孤立点になる点が新規（k=6 では区間 1 の内部）
- type: related
  target: K2657
  note: k=6 境界 Sturm 認証 + σ₆ = cot(π/11) 同定。exchcot は同 kit の cot 補題（(cot θ + i) = e^{iθ}/sin θ）を k=7 の 3 交換点に再適用し、prelim 段階で厳密同定まで進めた（k=6 では prelim 段階は float 1e-12 で厳密同定は次セッションだった）。k7bounds（境界 Sturm 認証）が次課題
- type: related
  target: K2656
  note: TIE 三角法の k=7 拡張（196 恒等式・x₆+x₇ = −2t·Im((t+i)^13)・x₅+x₇ = −2(t²−1)·Im((t+i)^12)）。C7 の交換点は TIE 因子の根として予測・認証される
- type: related
  target: K2653
  note: (★)・(P3)・(P0) は k ≤ 5 で全称証明済み。k=7 は Farey 電池 1,457 点の有限支持のみ（(★)₇ 違反 0・(P3)₇ maxpos = 2・(P0)₇ 違反 0）
aliases:
- THEOREM T7a (k=7 model calibration, machine check, 0700z): the k=7 class (m = p^7*u, p = A^2+B^2 prime 1 mod 4, A > B >= 1, gcd 1, opposite parity, u odd product of 3 mod 4 primes) has 30 points = rung 0 (2 points) + rungs 1..7 (4 points each); the t-normalized model z_j = (t-i)^(14-j)(t+i)^j (j = 0..7, H_r = Re z_j, x_r = Im z_j, rung r = 7-j) matches the Z[i]-class integer point set as SETS in 8/8 cases (p in {5,13,17,29,41,37}, u in {1,3}), and for the 6 u=1 cases the exact integer W/D of ALL C(30,5) = 142,506 subsets matches three-way (brute integer layout vs extreme-pair integer layout vs extreme-pair model layout). Extends the machine check of Corollary Tka (K2649, universally hand-proved) from k <= 6 to k = 7.
- THEOREM COLLAPSE7 (exact, universal over real t > 1, 0700z): W(t) = D(t) = 0 iff t = sqrt(3). Hand lemma (coincidence iff lattice phi) + exact integer multiplicity census over all 28 lattice phi values of the k=7 rung pairs (max multiplicity >= 5 ONLY at phi = pi/6; runner-up phi = pi/8 has 4) + direct Q(sqrt3) verification: at t = sqrt(3) the 30 points collapse to 6 distinct points EACH of multiplicity 5 ((0,+-R) with rungs {0,3,6}, 4 diagonal classes with rungs {1,2,4,5,7}; k=6 had multiplicity 4 on the diagonals). t=1 boundary: multiplicity 8 at (+-R,0) (rungs {1,3,5,7}). NEW PHENOMENON: sqrt(3) is an ISOLATED failure point — the first in the k-ladder (k <= 6: the collapse point lay inside a failure interval; k=7: strictly between intervals 1 and 2, with exact rational spot checks t in {26/15, 173/100, 97/56, 69/40, 7/4, 13/8} all gap > 0). For rational t the isolated point is invisible (irrational; all 17 exact rational battery failures live inside the 3 intervals).
- CONJECTURE C7 (float discovery, NOT Sturm-certified, 0700z): for the k=7 model, failure (D = W) occurs exactly on 3 intervals: (1.285447943, 1.318922190) with value 2|x5| -> 2|x7|, (2.170120561, 2.200321031) with value 2|x4| -> 2|x7|, (3.971526550, 4.161670571) with value 2|x7| -> 2|x6| (contains t = 4, the p = 17 calibration case, W = D = 233,186,704 exact), PLUS the isolated point sqrt(3) (exact). First k with THREE failure intervals (k=4,5,6: 2). Interval 1 does not touch t = 1. t = 50..10000 non-failure. Boundaries are float bisection only (width ~1e-16); k7bounds (Sturm certification of the 6 crossing polynomials, K2657 analog) is the next task.
- EXACT EXCHANGE IDENTIFICATION (exchcot, Sturm + cot lemma, 0700z): the 3 failure-value exchange points are exactly cot(5 pi/24) = 1.303225372841 (unique root in bracket of x7 - x5 = -2 Re((t+i)^12) Im((t+i)^2), Sturm 1/0, elementary Re((t+i)^12), no rational roots), cot(3 pi/22) = 2.189694562990 (x7 - x4 = -2 Re((t+i)^11) Im((t+i)^3)), and cot(pi/13) = 4.057159485638 (x6 + x7 = -2 t Im((t+i)^13)). All irrational. Stronger than the k=6 prelim stage (float 1e-12); the identification uses the k-agnostic cot lemma from K2656/K2657.
- CC7 CENSUS (float, methodology-calibrated, 0700z): 32 crossings of W = 2|H_i|, per-i {1:3, 2:4, 3:5, 4:4, 5:4, 6:6, 7:6}, 0 tangency candidates. The SAME code at k=6 reproduces the published CC6 exactly (22, {1:3,2:2,3:3,4:4,5:4,6:6}, 0; K2655). CC count progression k=3..7: 1, 10, 19, 22, 32.
- FINITE SPOT BATTERY (exact integer arithmetic, 1,457 points, 0700z): Farey B <= 12 in (1,30] (1,334) + targeted (CC7 crossings and collision lattice values +-1e-6; 136) + deterministic random (3): (star)_7 violations 0 (W = 2|H_i| never), (P3)_7 maxpos = 2 (tight), (P0)_7 violations 0, gap >= 0 violations 0. pos = 2 rung-pair census (10 pairs): {1,3},{1,6},{2,5},{2,6},{2,7},{3,4},{4,5},{4,7},{5,6},{6,7} (no pair containing i = 0). 17 exact rational failure points, ALL inside the 3 float intervals, NONE outside (triple consistency).
- EXTREME-PAIR W/D DECOMPOSITION (exact, new algorithm, 0700z): W = min over x-extreme pairs (i,j) of max(X_j - X_i, minyspan(band_ij)) with a 2-line exchange argument (optimal subset's yspan >= band minyspan; any band 5-subset has xspan <= X_j - X_i); D likewise in the 45-degree frame. Removes the C(30,5) = 142,506 enumeration (O(n^3)). Validated: float 7/7 spots, exact integer 3/3 spots vs full enumeration, and the k=6 published anchor (p=13, t=3/2: W = 2,636,400, D = 3,787,368) reproduced exactly through the same code path.
artifacts:
- path: research/experiments/k7-prelim-0700z-20261219/scripts/k7prelim.py
  role: proof
  note: 本体（validate/calibrate/ang/tie/collapse/map/cc/exchcot/farey/report 全モード・整数/Fraction 演算・決定的・stdlib only）
- path: research/experiments/k7-prelim-0700z-20261219/outputs/k7validate.json
  role: evidence
  note: 極値対 vs 全列挙（float 7・整数 3・k=6 出版アンカー）
- path: research/experiments/k7-prelim-0700z-20261219/outputs/k7calibrate.json
  role: evidence
  note: T7a 較正 8/8（集合一致・u=1 全 142,506 部分集合 3 way W/D 一致）
- path: research/experiments/k7-prelim-0700z-20261219/outputs/k7collapse.json
  role: evidence
  note: COLLAPSE7（28 格子 φ の多重度センサス・ℚ(√3) 直接検証・孤立性の厳密 6 点・t=1 境界）
- path: research/experiments/k7-prelim-0700z-20261219/outputs/k7map.json
  role: evidence
  note: failure 地図（3 区間・二分端点 float・3 交換点・大 t 探針・ftype 構造）
- path: research/experiments/k7-prelim-0700z-20261219/outputs/k7exchcot.json
  role: evidence
  note: 交換点厳密同定（Sturm 1/0・TIE 因子分解・有理根なし・cot 同定）
- path: research/experiments/k7-prelim-0700z-20261219/outputs/k7cc.json
  role: evidence
  note: CC7 センサス 32 crossing・per-i 内訳・k=6 較正（CC6 完全再現）
- path: research/experiments/k7-prelim-0700z-20261219/outputs/k7farey-B1-6.json
  role: evidence
  note: Farey 電池 B ≤ 6 + 的定 + 乱数（厳密 WD_int・(★)/(P3)/(P0)/gap 違反 0）
- path: research/experiments/k7-prelim-0700z-20261219/outputs/k7farey-B7-9.json
  role: evidence
  note: Farey 電池 B ∈ [7,9]
- path: research/experiments/k7-prelim-0700z-20261219/outputs/k7farey-B10-12.json
  role: evidence
  note: Farey 電池 B ∈ [10,12]
- path: research/experiments/k7-prelim-0700z-20261219/outputs/k7ang.json
  role: evidence
  note: ANG（等角間隔・円上・衝突格子 36 行 28 φ）
- path: research/experiments/k7-prelim-0700z-20261219/outputs/k7tie.json
  role: evidence
  note: TIE 196 恒等式（k=6 較正 + k=7）・特別形 3 本
- path: research/experiments/k7-prelim-0700z-20261219/outputs/k7prelim-report.json
  role: evidence
  note: 統合レポート（全モード merge・summary・交換点-cot 相互同定）
- path: research/experiments/k7-prelim-0700z-20261219/proof.md
  role: proof
  note: 主張・方法・検証プロトコル・限界・own bug 開示（README.md は同内容の日本語要約）
- path: research/experiments/k7-prelim-0700z-20261219/MANIFEST-sha256.txt
  role: doc
  note: 全 16 ファイル sha256（自己エントリ除外）
---

## 命題

### 定理 T7a（厳密・機械検証）

k=7 クラス（m = p⁷u・p = A²+B² ≡ 1 mod 4 素数・A > B ≥ 1・
gcd(A,B) = 1・A,B 逆偶奇・u は 3 mod 4 素数の積で奇数）の点集合は
30 点 = rung 0（2 点 (0,±H₀)）+ rung 1..7（各 4 点 (±x_r,±H_r)）。
t 正規化モデル z_j = (t−i)^{14−j}(t+i)^j（j = 0..7・H_r = Re z_j・
x_r = Im z_j・rung r = 7−j）は Z[i] 類の整数点集合と 8/8 ケース
（p ∈ {5,13,17,29,41,37}・u ∈ {1,3}）で集合として完全一致、
u=1 の 6 ケースは全 C(30,5) = 142,506 部分集合の厳密整数 W/D が
brute・極値対（整数側）・極値対（モデル側）の 3 way で完全一致
（CALIBRATE OK 8/8）。系 Tka（K2649・手証明で全称済み）の機械検証が
k=7 に拡張された。

### 定理 COLLAPSE7（厳密・実 t > 1 で全称）

**W(t) = D(t) = 0 ⟺ t = √3**。手補題（点の一致 ⟺ 格子 φ）+
k=7 rung 対の全 28 格子 φ 値における多重度の完全センサス
（整数演算・多重度 ≥ 5 は φ = π/6 のみ・次点 φ = π/8 は 4）+
ℚ(√3) での直接検証。t = √3 では 30 点が 6 点に崩壊し、
**すべての崩壊類が多重度 5**（(0,±R) に rung {0,3,6}・斜め 4 類に
rung {1,2,4,5,7}・k=6 では斜めは 4 だった）。境界 t = 1 では
(±R,0) に多重度 8（rung {1,3,5,7}）。

**新現象: √3 は k-ladder 初の孤立 failure 点**。k ≤ 6 では崩壊点は
failure 区間の内部（k=6: 区間 1 の内部で値 2|x₆| が 0 に縮退）だったが、
k=7 では区間 1（上限 1.3189…）と区間 2（下限 2.1701…）の間に厳密に孤立。
周辺有理点 {26/15, 173/100, 97/56, 69/40, 7/4, 13/8} はすべて
gap > 0（厳密）。有理 t（整数問題の本体）では √3 は無理数のため
現れず、Farey 電池の 17 個の厳密有理 failure 点はすべて 3 区間の内部。

### 予想 C7（float 発見・未認証）

k=7 モデルの failure（D = W）はちょうど 3 区間 + 孤立点 √3:

- (≈1.285447943, ≈1.318922190): 値 2|x₅| → 2|x₇|・交換点 cot(5π/24)
- (≈2.170120561, ≈2.200321031): 値 2|x₄| → 2|x₇|・交換点 cot(3π/22)
- (≈3.971526550, ≈4.161670571): 値 2|x₇| → 2|x₆|・交換点 cot(π/13)
  （t = 4 = p=17 較正ケースを含む・W = D = 233,186,704 厳密）

**初の 3 区間**（k=4,5,6 は 2 区間）。区間 1 は t = 1 に接しない。
t = 50..10000 は非 failure。境界は float 二分のみ（幅 ~1e-16）で
**Sturm 未認証**（k7bounds が次課題）。

### 交換点の厳密同定（exchcot・Sturm + cot 補題）

3 交換点はそれぞれ TIE 因子の bracket 内唯一根（Sturm）として
**cot(5π/24)・cot(3π/22)・cot(π/13) に厳密同定**（すべて無理・
有理根なし・TIE 因子分解は機械検証済み）。k=6 の prelim 段階
（float 1e-12）を超える格上げで、K2657 の k=6 cot 同定と同等の
厳密性を prelim セッションで先取りした。cot 補題
（(cot θ + i) = e^{iθ}/sin θ・K2656/K2657・k 非依存）を再利用。

### CC7 センサス（float・方法論較正つき）

32 crossing・per-i {1:3, 2:4, 3:5, 4:4, 5:4, 6:6, 7:6}・
tangency 0。同一コードを k=6 に走らせると出版済み CC6
（22・{1:3,2:2,3:3,4:4,5:4,6:6}・0）を完全再現。
CC 個数の推移 k=3..7: **1, 10, 19, 22, 32**。

### 有限スポット電池（厳密・有限支持）

1,457 点（Farey B ≤ 12 の (1,30] 1,334 + 的定 136 + 決定的乱数 3）:
(★)₇ 違反 0・(P3)₇ maxpos = 2（緊密）・(P0)₇ 違反 0・gap ≥ 0 違反 0。
pos=2 rung 対 census 10 対（i=0 を含む対なし）。17 個の厳密有理
failure 点はすべて 3 区間の内部（区間外 0・三重一致）。

### 極値対 W/D 分解（新・厳密アルゴリズム）

W = min over x-極点対 (i,j) of max(X_j−X_i, minyspan(band_ij))
（2 行の交換論法で全列挙と同値・D も 45° 回転座標で同様）。
C(30,5) = 142,506 列挙を O(n³) に置換。float 7 点・整数 3 点で
全列挙と一致、k=6 出版アンカー（p=13, t=3/2, W=2,636,400,
D=3,787,368）を同一コード経路で厳密再現。

## 対象範囲

T7a は k=7 全クラスの構造較正（系 Tka の k=7 インスタンスの機械検証。
構造定理自体は K2649 で全称手証明済み）。COLLAPSE7 と交換点同定は
実 t > 1 で全称（手補題 + 完全格子センサス + Sturm）。C7・CC7 は
float 発見であり全称主張ではない。Farey 電池は有限支持。

## 現在の根拠

- 較正 8/8: 集合一致 + u=1 全 142,506 部分集合の 3 way W/D 一致。
- COLLAPSE7: 手補題（一致 ⟺ 格子）+ 28 格子 φ の完全多重度センサス
  （整数演算）+ ℚ(√3) 直接検証 + 孤立性の厳密 6 点。
- 交換点: Sturm（bracket 内唯一根 1・他因子 0）+ TIE 因子分解
  （機械）+ cot 補題（手・k 非依存）+ float 照合 ≤ 1e-15。
- CC センサス: k=6 較正で 22/22 検出・0 偽陽性を確認した同一手続き。
- 決定性: 12 出力 JSON は fresh 2 回実行で byte 一致。

## 限界

- C7 境界（6 数値）は float 二分のみ（Sturm 未認証）。確定には
  K2657 相当の k=7 境界認証、さらに K2652 相当の完全 W/D 地図
  （C7 全称機械証明）が必要。失敗値 2|x_r|（r=4..7）・3 交換点
  （認証済み）・√3 崩壊・CC7 センサス・TIE 系譜が次セッションを案内。
- (★)₇・(P3)₇・(P0)₇ は有限支持のみ（K2653 の全称証明の k=7 拡張は未実施）。
- Lean 形式化未実施。check.py/build.py 未実施（repo checkout なし・
  慣例開示）。verdicts 不消費。11×11 空盤 UNKNOWN 不変。
