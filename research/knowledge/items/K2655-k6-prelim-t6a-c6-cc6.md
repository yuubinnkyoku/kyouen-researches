---
id: K2655
title: "定理 T6a（k=6 クラスの構造: |B| = 26・rung 7 本のモデル較正 CALIBRATE OK 8/8・系 Tka の機械検証を k=6 に拡張・全 65,780 部分集合の厳密 W/D 一致）+ 予想 C6（k=6 failure 判定: 2 区間 (≈1.6272,≈1.8612) ∪ (≈3.3364,≈3.4977)・区間 1 は t=1 非接続・√3 三重衝突で W=D=0 に崩壊・区間 2 の交代点は cot(π/11)・float 発見・Sturm 未認証）+ CC6 推定 22 点（k=3/4/5 の 1/10/19 からの +9 等差の破綻）"
kind: theorem
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- eps1
- k6-failure
relations:
- type: depends_on
  target: K2649
  note: 系 Tka（構造定理・手証明全称済み）の k=6 陽形モデル z_j = (t−i)^{12−j}(t+i)^j を較正対象として使用。機械検証は k ≤ 5 から k=6 に拡張された（定理自体は元から全称）
- type: related
  target: K2651
  note: k=5 予備調査（T5a + C5）の直接の k=6 類似。C6 は C5 が K2652 で昇格したのと同じ経路（Sturm 認証 → 全称機械証明）が次課題
- type: related
  target: K2652
  note: C5 の全称機械証明（52 ピース W/D 地図・Sturm 認証境界）。C6 の境界 Sturm 認証・完全地図はこの機械の k=6 移植が担う（未実施）
- type: related
  target: K2653
  note: (★)・(P3) は k ≤ 5 で全称証明済み。k=6 は Farey 電池 1,421 点の有限支持のみ（(★)₆ 違反 0・(P3)₆ maxpos = 2・(P0)₆ 違反 0）
- type: related
  target: K2654
  note: CC4/CC5 センサス（10/19 点）の手法を k=6 に適用（方法論較正: k=5 で 18 crossing + 1 tangency = 19 を完全再現）。CC6 推定 22 点は +9 等差系列（1,10,19,→28?）を破る
- type: related
  target: K2656
  note: C6 の交代点 cot(π/11) と √3 崩壊は TIE 三角法の予測（rung (5,6) 衝突・三重衝突）の直接検証。境界の Sturm 認証は K2656 の cot 格子構造で案内される
aliases:
- THEOREM T6a (k=6 model calibration, machine check, 0511z): the k=6 class (m = p^6*u, p = A^2+B^2 prime 1 mod 4, A > B >= 1, gcd 1, opposite parity, u odd product of 3 mod 4 primes) has 26 points = rung 0 (2 points) + rungs 1..6 (4 points each); the t-normalized model z_j = (t-i)^(12-j)(t+i)^j (j = 0..6, H_r = Re z_j, x_r = Im z_j, rung r = 6-j) matches the Z[i]-class integer point set {(Re,Im) i^s (A+iB)^j (A-iB)^(12-j) u : j = 0..12, s = 0..3, Re = 0 mod 4} as SETS in 8/8 cases (p in {5,13,17,29,41,37}, u in {1,3}), and for the 6 u=1 cases the exact integer W/D of ALL C(26,5) = 65,780 subsets also matches (e.g. p=13, t=3/2: W = 2,636,400, D = 3,787,368). Extends the machine check of Corollary Tka (K2649, universally hand-proved) from k <= 5 to k = 6. Canonical subset reduction (global x/y inversion 4-group, 65,780 -> 17,475 orbit representatives) verified against full enumeration at 3 t values.
- CONJECTURE C6 (float discovery, NOT Sturm-certified, 0511z): for the k=6 model, failure (D = W) occurs exactly on 2 intervals: (approx 1.627219173, approx 1.861197181) and (approx 3.336379700, approx 3.497703053) (bisection endpoints, width ~1e-13); interval 1 does NOT touch t = 1 (k=5 type, not k=4 type). Failure value: interval 1 is 2|x6| throughout (no winner exchange) and CONTAINS t = sqrt(3) = cot(pi/6), a TRIPLE collision (rungs {0,3,6}/{1,4}/{2,5} coincide) at which W = D = 2|x6| = 0 collapses (5 points degenerate at (0,R); a phenomenon absent for k <= 5); interval 2 exchanges 2|x6| -> 2|x5| at the root of x5 + x6 = 0, which bisection gives as t = 3.405687238889... = cot(pi/11) (1e-12 match, direct verification of the TIE prediction: rung (5,6) collision, s = 11, Im((t+i)^11) = 0). t = 50..10000 non-failure. Boundaries are float-only (Sturm certification = next long-lane task, k5bounds analog).
- CC6 ESTIMATE (float census, methodology-calibrated, 0511z): 22 crossing candidates, 0 tangency candidates (per-i: 1:3, 2:2, 3:3, 4:4, 5:4, 6:6), from t in (1,4] step 0.001 + (4,10] step 0.005 + (10,30] step 0.1 with per-i 45-step bisection. Methodology calibration: the same code at K = 5 reproduces CC5 exactly (18 crossings = the 18 interior points of K2654, plus 1 tangency at sigma_1 = 1.496605762665 -> 19 total). The +9 arithmetic progression of CC counts (k=3/4/5: 1/10/19) BREAKS at k=6 (22 = 19 + 3). Certified complete census (K2652-grade W/D map) still required.
- FINITE SPOT BATTERY (exact integer arithmetic, 1,421 points, 0511z): Farey B <= 12 in (1,30] (1,368) + targeted 94 (CC candidates and collision cot values +-1e-6) + 3 deterministic random: (star)_6 violations 0 (W = 2|H_i| never), (P3)_6 maxpos = 2 (tight), (P0)_6 violations 0 (2|H0| > W also on all float grids, g0 max relative -1.63), gap >= 0 violations 0. pos = 2 rung-pair census (finite): {1,3},{1,4},{1,6},{2,5},{2,6},{3,4},{4,5},{5,6} (k=5's 6 pairs plus {1,6},{2,6},{5,6}; no pair containing i = 0, consistent with (P0)).
- THEOREM COLLAPSE (exact, addendum same session 0511z, machine check k6collapse.py): for real t > 1, W(t) = D(t) = 0 iff t = sqrt(3). Point multiplicity >= 2 in the 26-entry model list iff phi is a lattice point; exact enumeration over the 20 lattice phi values gives max point multiplicity >= 5 iff phi = pi/6 (t = sqrt 3), where the list collapses to 6 distinct points (class {0,3,6} at (0,+-R) with multiplicity 5, class {1,2,4,5} with multiplicity 4); all other 19 lattice values have max multiplicity <= 3, so W > 0. Direct independent verification at t = sqrt(3) in Q(sqrt 3) exact arithmetic: all C(26,5) = 65,780 subsets give W = D = 0, gap = 0 (failure). Boundary t = 1 (phi = pi/4, outside the open domain): multiplicity 7 (rungs {0,2,4,6} at (0,+-R), {1,3,5} at (+-R,0)). CORRECTIONS established by the same enumeration: the k=6 collision lattice has 20 DISTINCT phi values (k6ang.json's 25 entries are (s,phi) pairs with phi repeated across s: 1/5, 1/6, 1/8, 1/10), and the t=1 degeneration is rungs {0,2,4,6}/{1,3,5} (the earlier {0,4}/{1,5}/{2,6}/{3} reading was wrong). The failure value 2|x6| = 2R|sin 12phi| has its kink at phi = pi/6 exactly (sin 12phi = sin 2pi = 0). The collapse is a model-only degeneracy: for rational t (the actual integer problem) Olmsted's corollary keeps all points distinct.
artifacts:
- path: research/experiments/k6-prelim-0511z-20261219/scripts/k6prelim.py
  role: proof
  note: 本体（calibrate/canonical/ang/tie/sigcot/map/cc/farey/report 全モード・整数/Fraction 演算・決定的）
- path: research/experiments/k6-prelim-0511z-20261219/scripts/k5cc.py
  role: proof
  note: CC センサスの方法論較正版（K = 5 で CC5 の 18 crossing + σ₁ tangency = 19 点を完全再現）
- path: research/experiments/k6-prelim-0511z-20261219/outputs/k6calibrate.json
  role: evidence
  note: T6a 較正 8/8（集合一致・u=1 全 65,780 部分集合 W/D 一致・canonical 三方一致）
- path: research/experiments/k6-prelim-0511z-20261219/outputs/k6map.json
  role: evidence
  note: failure 地図（2 区間・二分端点 float・√3 崩壊・cot(π/11) 交代点・大 t 探針）
- path: research/experiments/k6-prelim-0511z-20261219/outputs/k6cc.json
  role: evidence
  note: CC6 センサス 22 crossing・per-i 内訳・候補 (t,i) 表
- path: research/experiments/k6-prelim-0511z-20261219/outputs/k5xcc.json
  role: evidence
  note: k=5 較正（18+1 = 19 完全再現・検出力/偽陽性の尺度）
- path: research/experiments/k6-prelim-0511z-20261219/outputs/k6farey-B1-6.json
  role: evidence
  note: Farey 電池 B ≤ 6（厳密 WD_int・(★)/(P3)/(P0)/gap 違反 0）
- path: research/experiments/k6-prelim-0511z-20261219/outputs/k6farey-B7-9.json
  role: evidence
  note: Farey 電池 B ∈ [7,9]
- path: research/experiments/k6-prelim-0511z-20261219/outputs/k6farey-B10-12.json
  role: evidence
  note: Farey 電池 B ∈ [10,12] + 的定 94 + 乱数 3・pos=2 ペア census
- path: research/experiments/k6-prelim-0511z-20261219/proof.md
  role: proof
  note: 主張・方法・検証プロトコル・開示（README は同内容の日本語要約）
- path: research/experiments/k6-prelim-0511z-20261219/scripts/k6collapse.py
  role: proof
  note: 追補本体（格子 20 φ 値の多重度完全列挙・ℚ(√3) における t=√3 の全 65,780 部分集合 W/D 直接評価・決定的）
- path: research/experiments/k6-prelim-0511z-20261219/outputs/k6collapse.json
  role: evidence
  note: 追補機械可読報告（C1/C2/C3 OK・k6ang の 25 エントリの pair 類一致・t=1 境界構造）
- path: research/experiments/k6-prelim-0511z-20261219/MANIFEST-sha256.txt
  role: doc
  note: 全 29 ファイル sha256（自己エントリ除外済み・追補込み）
---

## 命題

### 定理 T6a（厳密・機械検証）

k=6 クラス（m = p⁶u・p = A²+B² ≡ 1 mod 4 素数・A > B ≥ 1・
gcd(A,B) = 1・A,B 逆偶奇・u は 3 mod 4 素数の積で奇数）の
点集合は 26 点 = rung 0（2 点 (0,±H₀)）+ rung 1..6（各 4 点
(±x_r,±H_r)）。t 正規化モデル z_j = (t−i)^{12−j}(t+i)^j
（j = 0..6・H_r = Re z_j・x_r = Im z_j・rung r = 6−j）は、
Z[i] 類の整数点集合と 8/8 ケース（p ∈ {5,13,17,29,41,37}・
u ∈ {1,3}）で集合として完全一致、u=1 の 6 ケースは全
C(26,5) = 65,780 部分集合の厳密整数 W/D も完全一致
（CALIBRATE OK 8/8）。系 Tka（K2649・手証明で全称済み）の
機械検証が k=6 に拡張された。

### 予想 C6（float 発見・未認証）

k=6 モデルの failure（D = W）はちょうど 2 区間:

- (≈1.627219173, ≈1.861197181): failure 値は全体で 2|x₆|
  （勝者交代なし）。**t = 1 に接しない**（k=5 型）。区間内の
  t = √3 = cot(π/6) は三重衝突（rung {0,3,6}/{1,4}/{2,5} 一致）
  で **W = D = 2|x₆| = 0 に崩壊**（k ≤ 5 にない型の退化）。
- (≈3.336379700, ≈3.497703053): failure 値は 2|x₆| → 2|x₅|
  で交代。交代点は x₅+x₆ = 0 の根で **cot(π/11) = 3.405687238889…**
  （1e-12 一致・TIE 予測（rung (5,6) 衝突・s = 11）の直接検証）。

t = 50..10000 は非 failure。境界は float 二分のみで
**Sturm 未認証**（k5bounds 相当の認証が次課題）。

### CC6 推定（float センサス・方法論較正つき）

22 crossing・tangency 0（per-i: 1:3, 2:2, 3:3, 4:4, 5:4, 6:6）。
同一コードを k=5 に走らせると CC5 の 18 内部点を 18 crossing で
完全再現 + σ₁ tangency 1 = 19 完全一致（検出力・偽陽性の較正）。
k=3/4/5 の 1/10/19 からの **+9 等差は k=6 で破れる**（22 = 19+3）。

### 定理 COLLAPSE（追補・厳密・機械検証）

実 t > 1 について **W(t) = D(t) = 0 ⟺ t = √3**。多重度 ≥ 2 ⟺
φ が格子点（手証明）であり、20 個の格子 φ の完全列挙（整数演算）で
多重度 ≥ 5 は φ = π/6 のみ。t = √3 では類 {0,3,6}（点 (0,±R)・
多重度 5）と {1,2,4,5}（多重度 4）に崩壊（distinct 26 → 6）。
独立経路として ℚ(√3) 厳密演算で全 65,780 部分集合の W/D を直接計算し
W = D = 0・gap = 0 を確認。境界 t = 1 では多重度 7
（rung {0,2,4,6}/{1,3,5}）。failure 値 2|x₆| の kink は
sin 12φ = 0（φ = π/6）で厳密に説明される。実物の整数問題（有理 t）
では Olmsted 系により点の重複は起きず、崩壊はモデル特有の退化。

### 有限スポット電池（厳密・有限支持）

1,421 点（Farey B ≤ 12 の (1,30] 1,368 + 的定 94 + 決定的乱数 3）
で整数演算: (★)₆ 違反 0・(P3)₆ maxpos = 2（緊密）・(P0)₆ 違反 0・
gap ≥ 0 違反 0。pos = 2 rung 対 census: {1,3},{1,4},{1,6},{2,5},
{2,6},{3,4},{4,5},{5,6}（i=0 を含む対なし）。

## 対象範囲

T6a は k=6 全クラスの構造較正（系 Tka の k=6 インスタンスの
機械検証。構造定理自体は K2649 で全称手証明済み）。C6・CC6 は
float 発見であり全称主張ではない。Farey 電池は有限支持。

## 現在の根拠

- 較正 8/8: 集合一致 + u=1 全 65,780 部分集合の W/D 一致 +
  canonical 縮約（17,475 代表）との三方一致。整数演算のみ。
- failure 地図: grid (1,30] 1,000 点 + 境界二分 45 回（幅 ~1e-13）
  + 大 t 探針。交代点の cot(π/11) 同定は TIE 三角法（K2656）の
  予測と 1e-12 一致という独立方向の支持つき。
- CC センサス: k=5 較正で 18/18 検出・0 偽陽性を確認した同一
  手続きの k=6 適用。
- 決定性: 11 出力 JSON は fresh 2 回実行で byte 一致。

## 限界

- C6 境界・CC6 は float 発見（Sturm 未認証）。確定には
  K2652 相当の k=6 完全 W/D 地図が必要（次のロングレーン課題）。
  相対しきい値 1e-3 を下回る接線型 CC 点・grid 分解能以下の
  近接対は排除しきれない。
- (★)₆・(P3)₆・(P0)₆ は有限支持のみ（k ≤ 5 の全称証明 K2653 の
  k=6 拡張は未実施）。
- √3 崩壊は追補（k6collapse.py）で厳密化済み: W = D = 0 ⟺ t = √3
  （全称・整数演算）。C6 の境界値・区間の端点は引き続き float。
- Lean 形式化未実施。check.py/build.py 未実施（repo checkout
  なし・慣例開示）。verdicts 不消費。11×11 空盤 UNKNOWN 不変。
