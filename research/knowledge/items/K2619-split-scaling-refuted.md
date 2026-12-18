---
id: K2619
title: "スプリットrestスケーリング予想の反証 — 「m = ℓ·p² (ℓ ≡ 1 mod 4) が failure ⟺ p² が failure」は偽（両方向の反例: m=845=5·13² は failure だが 13² は非failure・2969² は failure だが 5·2969²=44,074,805 は非failure）。Lemma R（位相分解・全称）: failure(ℓ^h·p²) は (α_ℓ, α_p) ∈ (0°,45°)² のみの関数で F(45°−α_ℓ, α_p)=F(α_ℓ, α_p)。W(X_{ℓp²}) < ℓ·W(X_{p²}) が 3,357/3,357 クラスで厳密成立。ℓ-type マップ: type A（p² failure と完全反相関）= α_ℓ∈[14.04°,32.74°] の 23/23・type C（完全相関）は帯。鏡映C帯 (35.5°,36.5°) の予言は56/56で実証・真のC帯は [8.0558°,9.6984°]∪[35.3017°,36.9442°]（連続マップ K2621）"
kind: proposition
status: refuted
topics:
- circle-lattice-points
- class-invariant
- number-theory
- rational-center
aliases:
- split-rest scaling conjecture REFUTED (finite counterexamples, both directions): the conjecture "X_{rest*p^2} fails iff X_{p^2} fails" (natural extrapolation of the 0900z census observation, recorded in K2616's scope note) is FALSE when rest contains a split prime l = 1 mod 4. Smallest counterexample m = 845 = 5*13^2 (W = D = 246, failure) while 13^2 = 169 is NOT a failure (W = 156, D = 222); this was already present in the 0900z census as the smallest size-60 failure. Reverse direction: 2969^2 = 8,814,961 fails (W = D = 2,735,040) but 5*2969^2 = 44,074,805 does not fail; for p = 2969 ALL l in {5,13,17,29,37,41,53,61} give non-failing l*p^2
- Lemma R (universal, elementary, PROVED within this item; the refuted status refers only to the scaling conjecture): X_{l^h * p^2} = (l^h p^2) * {unit * e^{i(2(e-2)alpha_p + 2(j-h)alpha_l)} : e in 0..4, j in 0..2h}, where alpha_l = arg(u_l + i v_l) in (0,45) for l = u_l^2 + v_l^2. Since W(m*Y) = m*W(Y), the failure status and normalized W/D of X_{l^h p^2} depend only on the phase set, i.e. on (alpha_l, alpha_p) in (0,45)^2 — this explains why the l*p^2 failure rate over the 211 published primes varies from 1/210 (l=5) to 38/210 (l=29) while p^2 alone fails 63/211, and why fail(l*p^2) vs fail(p*l^2) is asymmetric (56 ordered pairs within the 8 split primes: both = 2, exactly-one = 8, neither = 46)
- W strict sub-multiplicativity (finite, 3,357 classes): W(X_{l*p^2}) < l*W(X_{p^2}) strictly for all 1,680 l*p^2 classes (also l^2*p^2, l1*l2*p^2, 2l*p^2 vs their scale): 0 equalities, 0 violations of the subset upper bound W <= scale*W(p^2). The scaled copy scale*X_{p^2} is always beaten by mixing phases
- empirical map (finite observation): l*p^2 failure counts per 210 published primes: l=5: 1, 13: 9, 17: 16, 29: 38, 37: 13, 41: 20, 53: 19, 61: 14; l^2*p^2: 37/630, l1*l2*p^2: 32/627, 2l*p^2 (inert control): 10/420 with fail(2l*p^2) = fail(l*p^2) in 420/420 pairs (Lemma S numeric confirmation). All 209 split-rest failures have a witness window containing the top-axis point (0,m) — support for the eps=1 conjecture of K2616
- anticorrelation stress test (addendum, same session): the 100% anticorrelation observed for l in {5,17,29,53} (l*p^2 fails iff p^2 does not fail) holds with ZERO violations over ALL p = 1 mod 4 primes p <= 1e5 (4,782 classes per l; l=29: 805 failures all on non-failing p^2); l = 37 shows the OPPOSITE perfect correlation (all 300 l*p^2 failures sit on failing p^2, lFailOnly = 0). l-type map over ALL 44 split primes l <= 500 x p <= 3e4: type A (anticorrelated, both = 0) is exactly alpha_l in [14.036, 32.735] degrees (23/23 primes in range, zero violations over ~37,000 classes); type C (perfectly correlated, lFailOnly = 0) is a BAND alpha_l in (8.531, 9.462] degrees (l = 37, 173, 409), not a single prime; all other alpha_l are type M (mixed), with 433 (35.218) nearly C (both=98, lFailOnly=4)
- alpha -> 45 - alpha invariance (universal, immediate corollary of Lemma R, PROVED): the phase set theta = 2k*alpha_l + 2e'*alpha_p with k in {-1,0,1}, e' in {-2..2} symmetric, so F(45-alpha_l, alpha_p) = F(alpha_l, alpha_p) and F(alpha_l, 45-alpha_p) = F(alpha_l, alpha_p) (2k(45-alpha_l) = -2k*alpha_l mod 90 degrees, re-index k -> -k). Consequences: the l-type is symmetric about alpha_l = 22.5 degrees, and the mirror of the type-C band (35.5, 36.5) must also be type C — a falsifiable prediction — VERIFIED (addendum-2): all 56 split primes with alpha_l in (35.5, 36.5) degrees, l <= 50000, are type C (lFailOnly = 0 over all 1,611 primes p <= 3e4); the continuous extension (K2621) pins the true C bands at [8.0558, 9.6984] and [35.30165, 36.94423] degrees
- open problem: characterize the failure region F_h = {(alpha_l, alpha_p) in (0,45)^2 : X_{l^h p^2} fails}; in particular whether the observed perfect anticorrelation with the p^2-failure bands (0, 7.2388] and [37.7612, 45) degrees holds universally for l in {5,17,29,53}; addendum-2 (K2621) maps the full l-type structure continuously: M (0,8.0558) | C [8.0558,9.6984] | M (9.6984,11.6789) | A [11.6789,33.3211] | M (33.3211,35.3017) | C [35.3017,36.9442] | M (36.9442,45) degrees, family-2 cusp on the curve 4*alpha_p = 45 + alpha_l
relations:
- type: depends_on
  target: K2572
  note: W・D・failure の定義は同項に依存
- type: depends_on
  target: K2615
  note: witness-window 定理を検証層で使用（全 3,357 クラスで W=D 判定と一致・不一致クラス 700 件は C(60,5)/C(100,5) 総当たりでも再確認）
- type: depends_on
  target: K2617
  note: p² 側の基準（b² ≥ 15a²）が比較基線。p² failure 帯 (0°,7.2388°]∪[37.7612°,45°) との反相関観測はこの基準の上に定義される
- type: refutes
  target: K2616
  note: 同項スコープ注記の「rest·p² 側は観測のまま」のうちスプリット側について、観測から自然に立ち上がるスケーリング予想（rest·p² fails ⟺ p² fails）を反例で否定。不活性側は K2618 が証明
- type: supports
  target: K2616
  note: ε=1 予想への新支持: スプリットrest failure 209 件すべての witness 窓が上軸点 (0,m) を含む (209/209)
- type: related
  target: K2618
  note: 同一の観測（rest·p² スケーリング）の両側: 不活性側は K2618 が全称肯定、スプリット側は本項が反証
- type: related
  target: K2621
  note: 鏡映C帯の予言実証 (56/56) と連続タイプマップによる帯境界の精密化は K2621 に記録
artifacts:
- path: research/experiments/fam20-scaling-density-1110z-20261218/proof.md
  role: proof
  note: 反証の定式化・Lemma R の手証明・実験設計と per-ℓ マップ・open problem
- path: research/experiments/fam20-scaling-density-1110z-20261218/scripts/split_scaling_check.js
  role: verifier
  note: スプリット反証実験（ℓ·p²/ℓ²·p²/ℓ₁ℓ₂·p²/2ℓ·p² の 3,357 クラス・witness 一致・assembly vs scan・fast vs brute）
- path: research/experiments/fam20-scaling-density-1110z-20261218/scripts/anchor_check.js
  role: verifier
  note: センサス照合 (A)・Lemma S 双子対照 (C)・不一致 700 クラスの総当たり再検証 (D)・witness 構造 (E)
- path: research/experiments/fam20-scaling-density-1110z-20261218/scripts/verify_census_failures.js
  role: verifier
  note: 0900z センサス q0=1 failure 全 1,115 件を独立コード経路（一般M assembly + span W/D）で再検証・対照 3,913 クラス両方向確認、不一致 0
- path: research/experiments/fam20-scaling-density-1110z-20261218/outputs/out-split-scaling.json
  role: data
  note: 3,357 クラスの全記録（W・D・fail・witnessAgrees・スケーリング不一致 1,137）
- path: research/experiments/fam20-scaling-density-1110z-20261218/outputs/out-anchor-check.json
  role: data
  note: (A) 58/0 (C) 420/0 (D) 700/0 (E) 209/209 top-axis
- path: research/experiments/fam20-scaling-density-1110z-20261218/outputs/out-census-reverify.json
  role: data
  note: センサス再検証 1,115/0・対照 3,913/0
- path: research/experiments/fam20-scaling-density-1110z-20261218/scripts/anticorr_stress.js
  role: verifier
  note: 追加実験: 反相関の耐圧試験 (ℓ∈{5,17,29,53,37} × p≤10⁵ の全素数・違反 0)
- path: research/experiments/fam20-scaling-density-1110z-20261218/scripts/ell_sweep.js
  role: verifier
  note: 追加実験: ℓ-type マップ (ℓ≤500 全44スプリット素数 × p≤3×10⁴・type A/C/M 分類)
- path: research/experiments/fam20-scaling-density-1110z-20261218/outputs/out-anticorr-100000.json
  role: data
  note: 耐圧試験結果 (4,782クラス/ℓ・both=0 for A・lFailOnly=0 for 37)
- path: research/experiments/fam20-scaling-density-1110z-20261218/outputs/out-ell-sweep-30000-500.json
  role: data
  note: ℓ-type マップ (44素数・type A は α_ℓ∈[14.04°,32.74°] の23/23・type C 帯 (8.53°,9.46°])
- path: research/experiments/fam20-scaling-density-1110z-20261218/scripts/mirror_band.js
  role: verifier
  note: 追加実験2: 鏡映C帯予言試験 (α_ℓ∈(35,37) の全素数・帯内56/56 type C)
- path: research/experiments/fam20-scaling-density-1110z-20261218/scripts/boundary_map.js
  role: verifier
  note: 追加実験2: 連続拡張 F̂ (有理角近似 + BigInt W/D・素数クラス 8,051/0 検証)
- path: research/experiments/fam20-scaling-density-1110z-20261218/outputs/out-mirror-band-30000.json
  role: data
  note: 鏡映C帯 115 素数の type 分類全記録 (56/56 type C・境界層の単調構造)
scope: status refuted はスケーリング予想（有限反例による反証）について。Lemma R と α→45°−α 不変性は全称・初等手証明（本項本文・kit proof.md §3/§7.3）。per-ℓ マップ・反相関 (type A: p≤10⁵ で違反 0)・ℓ-type マップ (ℓ≤500)・ε=1 支持 209/209・W 非乗法性 3,357/3,357 は有限観測であり全称主張ではない。type A/C 帯の数値境界は K2621 の連続マップで決定済み (理論的特徴づけは open)。鏡映 C 帯の予言は実証済み (56/56)
evidence: finite_refutation_both_directions_m_845_5_times_13sq_fail_W_D_246_13sq_nonfail_m_44074805_5_times_2969sq_nonfail_2969sq_fail_W_D_2735040_all_8_l_kill_for_p_2969_lemma_R_universal_hand_proof_phase_decomposition_failure_is_function_of_alpha_l_alpha_p_in_0_45_squared_alpha_reflection_invariance_F_45_minus_alpha_l_equals_F_alpha_l_w_strict_submultiplicativity_3357_of_3357_zero_equalities_zero_subset_bound_violations_witness_window_criterion_agreement_3357_plus_3220_classes_bruteforce_recheck_700_mismatch_classes_C60_5_C100_5_zero_mismatch_assembly_vs_scan_94_classes_census_reverify_1115_failures_independent_code_path_zero_mismatch_control_3913_nonfailures_both_directions_zero_mismatch_anticorrelation_stress_test_p_le_1e5_all_4783_primes_zero_violations_for_l_in_5_17_29_53_l_29_805_failures_all_on_nonfailing_p2_l_37_opposite_perfect_correlation_300_of_300_l_type_map_all_44_split_primes_l_le_500_type_A_exactly_alpha_l_in_14_036_32_735_degrees_23_of_23_type_C_band_alpha_l_in_8_531_9_462_degrees_primes_37_173_409_mirror_C_band_prediction_35_5_36_5_open_eps1_top_axis_support_209_of_209_mirror_C_band_verified_56_of_56_true_C_bands_8_0558_9_6984_and_35_30165_36_94423_degrees_via_K2621
---

# スプリットrestスケーリング予想の反証 (K2619)

## 反証された予想

「m = rest·p² が failure ⟺ p² が failure」（0900z センサス観測からの
自然な外挿。rest が不活性素因数のみなら K2618 により全称定理）。

**偽である**（スプリット rest 側）。反例:

- m = 845 = 5·13²: failure（W = D = 246）。13² = 169 は非 failure
  （W = 156, D = 222）。0900z センサスの size-60 failure の最小値として
  既に記録済みであり、センサス自体がこの予想の反例を含んでいた。
- 逆方向: 2969² = 8,814,961 は failure（W = D = 2,735,040）だが
  5·2969² = 44,074,805 は非 failure。p = 2969 では ℓ ∈ {5,…,61} の
  8 個すべてで ℓp² が非 failure（全方向 kill）。

## 実験規模と検証

3,357 クラス（ℓ ∈ {5,13,17,29,37,41,53,61} × 211 出版素数、
60/100/180 点族 + 2ℓ 不活性対照 420 クラス）。スケーリング不一致
1,137（両方向）。検証: witness-window 基準一致 3,357/3,357、
不一致クラス 700 件の C(60,5)/C(100,5) 総当たり再計算 0 不一致、
assembly vs 直接 scan 94 クラス一致、fast vs brute（100点含む）一致、
0900z センサス 1,115 件の完全独立再検証 0 不一致 +
対照 3,913 クラス両方向 0 不一致。

## Lemma R（全称・証明済み・本項の枠組み）

X_{ℓ^h·p²} = (ℓ^h p²)·{unit·e^{i(2(e−2)α_p + 2(j−h)α_ℓ)}}。
W(m·Y) = m·W(Y) により、failure(ℓ^h p²) は位相 (α_ℓ, α_p) ∈
(0°,45°)² のみの関数。これが per-ℓ failure 率の違い
（1/210 〜 38/210）とスワップ非対称（56 対中 both=2, exactly-one=8）の
説明原理。

## 観測（有限・全称ではない）

- W(X_{ℓp²}) < ℓ·W(X_{p²}) が 3,357/3,357 で厳密成立
  （W はスプリット倍で決して乗法的でない）。
- スプリットrest failure 209 件すべての witness 窓が上軸点 (0,m) を含む
  （K2616 の ε=1 予想への新支持 209/209）。
- **反相関の耐圧試験 (追加実験)**: ℓ ∈ {5,17,29,53} の「ℓp² fails ⟺
  p² 非 fails」が p ≤ 10⁵ の全 4,783 素数で違反 0 (4,782 クラス/ℓ)。
  ℓ=29 は 805 failure すべてが非 failure の p² 上。ℓ=37 は逆の完全相関
  (300/300 が p² failure 上・lFailOnly=0)。
- **ℓ-type マップ (追加実験)**: ℓ ≤ 500 の全 44 スプリット素数 ×
  p ≤ 3×10⁴。type A (反相関) = α_ℓ ∈ [14.036°, 32.735°] の 23/23
  (違反 0・約 37,000 クラス)。type C (完全相関) は α_ℓ ∈ (8.531°, 9.462°]
  の 3 素数 (37/173/409) からなる**帯**。それ以外は type M
  (433 は α=35.218° で both=98/lFailOnly=4 の C 手前の M)。
  真の帯境界は連続マップ (K2621) で C = [8.0558°, 9.6984°] ∪
  [35.3017°, 36.9442°]・A = [11.6789°, 33.3211°] と決定
  (有限標本括弧は解像度制約)。
- **α → 45°−α 不変性 (全称・Lemma R の系)**: 位相集合
  θ = 2kα_ℓ + 2e'α_p (k∈{−1,0,1}, e'∈{−2..2}) の対称性から
  F(45°−α_ℓ, α_p) = F(α_ℓ, α_p)。ℓ-type は 22.5° について対称で、
  type C 帯の鏡映 (35.5°, 36.5°) にも type C があるはず
  （**予言実証済み**: α_ℓ ∈ (35.5°, 36.5°) のスプリット素数 56 個
  (ℓ ≤ 50,000) はすべて type C。真の C 帯は連続拡張 F̂ (K2621) で
  [35.3017°, 36.9442°]・鏡映 [8.0558°, 9.6984°] と決定）。

## Open problem

F_h = {(α_ℓ, α_p) ∈ (0°,45°)² : X_{ℓ^h p²} fails} の特徴づけ。
特に (1) type A の反相関の全称性（境界は下側 (10.784°, 14.036°) に挟まれる）、
(2) type C 帯の境界定数の理論的意味 (数値境界は K2621: 交点 35.30165°・
  cusp 36.94423° は曲線 4α_p = 45°+α_ℓ 上)、
(3) 鏡映 C 帯の予言は実証済み (56/56・addendum-2)。
Lemma R により各 ℓ の failure 密度（p に関する）は well-defined な
定数になるはずで、その値の理論的決定も open。