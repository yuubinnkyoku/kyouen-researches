---
id: K2619
title: "スプリットrestスケーリング予想の反証 — 「m = ℓ·p² (ℓ ≡ 1 mod 4) が failure ⟺ p² が failure」は偽（両方向の反例: m=845=5·13² は failure だが 13² は非failure・2969² は failure だが 5·2969²=44,074,805 は非failure）。Lemma R（位相分解・全称）: failure(ℓ^h·p²) は (α_ℓ, α_p) ∈ (0°,45°)² のみの関数。W(X_{ℓp²}) < ℓ·W(X_{p²}) が 3,357/3,357 クラスで厳密成立（W はスプリット倍で決して乗法的でない）"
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
- empirical map (finite observation, 3,357 classes, m up to ~5.4e9, M = m^2 up to ~2.9e19): l*p^2 failure counts per 210 p: l=5: 1, 13: 9, 17: 16, 29: 38, 37: 13, 41: 20, 53: 19, 61: 14; l^2*p^2: 37/630, l1*l2*p^2: 32/627, 2l*p^2 (inert control): 10/420 with fail(2l*p^2) = fail(l*p^2) in 420/420 pairs (Lemma S numeric confirmation). For l in {5,17,29,53}: l*p^2 failure implies p^2 non-failure AND p^2 failure implies l*p^2 non-failure in all 210 samples (100% anticorrelation); for l = 37 all 13 l*p^2 failures occur on failing p^2. All 209 split-rest failures have a witness window containing the top-axis point (0,m) — new 209/209 support for the eps=1 conjecture of K2616
- open problem: characterize the failure region F_h = {(alpha_l, alpha_p) in (0,45)^2 : X_{l^h p^2} fails}; in particular whether the observed perfect anticorrelation with the p^2-failure bands (0, 7.2388] and [37.7612, 45) degrees holds universally for l in {5,17,29,53}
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
scope: status refuted はスケーリング予想（有限反例による反証）について。Lemma R は全称・初等手証明（本項本文・kit proof.md §3）。per-ℓ マップ・反相関・ε=1 支持 209/209・W 非乗法性 3,357/3,357 は有限観測（p ≤ 3000 の 211 出版素数・ℓ ≤ 61・m ≤ ~5.4×10⁹）であり全称主張ではない。実験範囲外の ℓ・p への外挿は open problem（F_h の特徴づけ）に残す
evidence: finite_refutation_both_directions_m_845_5_times_13sq_fail_W_D_246_13sq_nonfail_m_44074805_5_times_2969sq_nonfail_2969sq_fail_W_D_2735040_all_8_l_kill_for_p_2969_lemma_R_universal_hand_proof_phase_decomposition_failure_is_function_of_alpha_l_alpha_p_in_0_45_squared_w_strict_submultiplicativity_3357_of_3357_zero_equalities_zero_subset_bound_violations_witness_window_criterion_agreement_3357_classes_bruteforce_recheck_700_mismatch_classes_C60_5_C100_5_zero_mismatch_assembly_vs_scan_94_classes_fast_vs_brute_4_classes_including_one_100pt_census_reverify_1115_failures_independent_code_path_zero_mismatch_control_3913_nonfailures_both_directions_zero_mismatch_per_l_map_anticorrelation_l_in_5_17_29_53_swap_asymmetry_56_ordered_pairs_both_2_exactly_one_8_eps1_top_axis_support_209_of_209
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
- ℓ ∈ {5,17,29,53}: ℓp² failure ⟺ p² 非 failure が 210 標本で
  100% 反相関。ℓ = 37 は逆（13/13 が p² failure 上）。
- スプリットrest failure 209 件すべての witness 窓が上軸点 (0,m) を含む
  （K2616 の ε=1 予想への新支持 209/209）。

## Open problem

F_h = {(α_ℓ, α_p) ∈ (0°,45°)² : X_{ℓ^h p²} fails} の特徴づけ。
特に ℓ ∈ {5,17,29,53} の p² failure 帯との完全反相関が全称か。
Lemma R により各 ℓ の failure 密度（p に関する）は well-defined な
定数になるはずで、その値の理論的決定も open。