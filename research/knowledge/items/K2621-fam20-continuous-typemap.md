---
id: K2621
title: "ℓp² failure の連続タイプマップ — Lemma R により failure は (α_ℓ,α_p) のみの関数なので、有理角近似 (u,v ≤ B・角誤差 <10⁻⁵°) + BigInt 厳密 W/D で素数格子の外まで正当に評価できる (F̂・素数クラス 8,051/0 一致)。α_ℓ ∈ (0°,45°) の ℓ-type 全域地図: M (0°,8.0558°) | C [8.0558°,9.6984°] | M (9.6984°,11.6789°) | A [11.6789°,33.3211°] | M (33.3211°,35.3017°) | C [35.3017°,36.9442°] | M (36.9442°,45°) (境界 ±10⁻⁴°)。C帯上端 36.94423° は family-2 窓の cusp で曲線 4α_p = 45°+α_ℓ 上 (10⁻⁵°・2独立方法+鏡映一致)、下端 35.30165° は窓上端と p² しきい値 θ₀/2 の交点、A帯端 11.67886° は failure 帯窓の cusp。K2619 の鏡映C帯予言は 56/56 素数で実証"
kind: proposition
status: verified
topics:
- circle-lattice-points
- class-invariant
- number-theory
- rational-center
aliases:
- continuous l-type map for the l*p^2 family (addendum-2 of the fam20 scaling session): since Lemma R's proof never uses primality of (u,v), the assembled 60-point set's W/D/failure is a function of (alpha_l, alpha_p) alone for ANY positive integer pair; rational angle approximation (u,v <= B=4000, angle error < 1e-5 deg) with exact BigInt W/D therefore extends the type classification off the prime lattice (F-hat); validated on 8,051 prime classes with ZERO mismatches
- full type map of alpha_l in (0,45) degrees (edges to +/-1e-4 deg by bisection at rational angles): M (0, 8.0558) | C [8.0558, 9.6984] | M (9.6984, 11.6789) | A [11.6789, 33.3211] | M (33.3211, 35.3017) | C [35.3017, 36.9442] | M (36.9442, 45); boundary pairs respect the 22.5-degree mirror symmetry to within 1e-5 deg (numerical check of the proved invariance)
- band-edge structure: the C-band lower edge 35.30165 deg is the CROSSING where the family-1 window top w(alpha_l) crosses the p^2-failure threshold theta0/2 = 7.238756 deg from above (eps-extrapolation alpha_p = theta0/2 + eps, eps = 1e-3 -> 5e-5, converges to 35.301618); the C-band upper edge 36.94423 deg is the CUSP of the family-2 window (violating alpha_p near 20.49/24.51, a 22.5-symmetric pair) and lies ON the curve 4*alpha_p = 45 + alpha_l to numerical precision 1e-5 deg (window-edge extrapolation (36.944213, 20.486066), curve-entry bisection 36.944227 -> alpha_p = 20.486057, mirror cusp 8.055773 = 45 - 36.944227 exact); the A-band edge 11.67886 deg is the cusp (11.67886, 37.98642) where the failing-zone window (anchored at 45 - theta0/2 = 37.7612 for alpha_l <~ 11.63) closes; family-2 window edges are linear in alpha_l to 1e-6 deg near the cusp (slopes -0.6575 / +2.684 per degree)
- mirror C-band prediction of K2619 VERIFIED (finite, exact): all 56 split primes with alpha_l in (35.5, 36.5) degrees, l <= 50000, are type C (lFailOnly = 0 vs all 1,611 primes p <= 3e4); measured contiguous type-C interval [35.301, 36.939] (96 primes) with monotone boundary-layer signature (lFailOnly 8 -> 1 approaching from below, 1 -> 9 from above); fringe violations concentrate just above theta0/2 (7.24-7.35 and mirror 37.66-37.69) and at the 20.47-20.56 / 24.41-24.54 mirror pair
- finite-bracket refinement: the prime-lattice C bracket (35.291, 35.301) sits just BELOW the true crossing 35.30165 — 38917 (alpha = 35.300999) is continuously type M with window width ~0.0005 deg (below prime sampling density 35.8/deg), so the earlier finite-sample band (8.531, 9.462] was a sampling-resolution artifact, the true C bands being [8.0558, 9.6984] and [35.3017, 36.9442]; the upper bracket (36.939, 36.948) contains the cusp and the single observed violator 9437 (alpha_p = 20.4879) at l = 21433 is quantitatively reproduced by the cusp geometry (predicted window (20.4836, 20.4961])
relations:
- type: depends_on
  target: K2619
  note: Lemma R（位相分解）と α→45°−α 不変性が本項の基盤。鏡映C帯予言の実証と ℓ-type 帯の精密化
- type: depends_on
  target: K2617
  note: p² failure しきい値 θ₀/2 = arctan(1/√15)/2 = 7.238756° が family-1 交点の定義
- type: related
  target: K2615
  note: witness-window 基準。F̂ の各点評価は整数 W/D そのもの
- type: related
  target: K2616
  note: ε=1 予想。連続マップは witness 構造の全域地図への第一歩
artifacts:
- path: research/experiments/fam20-scaling-density-1110z-20261218/proof.md
  role: proof
  note: §8 連続拡張 F̂ の定義と正当性・タイプマップ・境界構造・エピステミック状態
- path: research/experiments/fam20-scaling-density-1110z-20261218/scripts/boundary_map.js
  role: verifier
  note: 連続拡張 F̂ (有理角近似 + BigInt W/D) と素数クラス 8,051/0 検証
- path: research/experiments/fam20-scaling-density-1110z-20261218/scripts/mirror_band.js
  role: verifier
  note: 鏡映C帯予言試験 (α_ℓ∈(35,37) の全115素数 × p≤3×10⁴・帯内56/56 type C)
- path: research/experiments/fam20-scaling-density-1110z-20261218/scripts/cusp_verify.js
  role: verifier
  note: family-1 交点の ε 外挿・family-2 cusp の曲線上侵入二分
- path: research/experiments/fam20-scaling-density-1110z-20261218/outputs/out-mirror-band-30000.json
  role: data
  note: 鏡映C帯 115 素数の type 分類全記録
- path: research/experiments/fam20-scaling-density-1110z-20261218/outputs/out-cusp-verify-4000.json
  role: data
  note: 交点 ε 外挿系列・cusp-on-curve 二分結果
scope: 各 F̂ 評価は有理角における整数 W/D の厳密計算だが、「帯内に隠れ窓なし」はスキャン解像度 0.01°–0.05° と素数標本証拠による有限判定で、解像度未満のスリラーは原理的に残る。cusp ∈ 曲線 4α_p = 45°+α_ℓ は数値一致 (10⁻⁵°) であって厳密には予想。交点定数 35.30165°・A帯 cusp (11.67886°, 37.98642°) の理論的特徴づけは open。h=1 (ℓp²) 族のみ
evidence: rational_angle_extension_Fhat_validated_8051_prime_classes_zero_mismatch_mirror_C_band_prediction_verified_56_of_56_primes_alpha_l_in_35_5_36_5_all_type_C_lFailOnly_zero_measured_contiguous_C_interval_35_301_36_939_96_primes_monotone_boundary_layer_lFailOnly_8_to_1_and_1_to_9_fringe_violations_concentrate_just_above_theta0_half_7_24_7_35_mirror_37_66_37_69_and_at_20_47_20_56_24_41_24_54_pairs_full_type_map_M_0_8_0558_C_8_0558_9_6984_M_9_6984_11_6789_A_11_6789_33_3211_M_33_3211_35_3017_C_35_3017_36_9442_M_36_9442_45_edges_to_1e_minus_4_deg_C_lower_edge_crossing_35_30165_window_top_crosses_theta0_half_from_above_eps_extrapolation_converges_C_upper_edge_cusp_36_94423_on_curve_4_alpha_p_equals_45_plus_alpha_l_two_methods_and_mirror_agree_to_1e_minus_5_deg_A_edge_cusp_11_67886_37_98642_failing_zone_window_closes_band_interior_scans_zero_violations_0_02_0_05_deg_fine_failing_zone_scans_zero_at_12_5_13_5
---

# ℓp² failure の連続タイプマップ (K2621)

## 連続拡張 F̂

Lemma R の証明は (u,v) の素数性を使わない。したがって
assembleLP2(u,v,pu,pv) の 60 点集合の位相は常に
{2kα_ℓ + 2e'α_p + 90°n} で、W/D/failure は (α_ℓ, α_p) のみの関数。
有理角近似 (u,v ≤ B、角誤差 < 10⁻⁵°) + BigInt 厳密 W/D で
素数格子の外を評価できる。素数クラス 8,051 件で 0 不一致。

## タイプマップ (境界 ±10⁻⁴°)

M (0°, 8.0558°) | C [8.0558°, 9.6984°] | M (9.6984°, 11.6789°) |
A [11.6789°, 33.3211°] | M (33.3211°, 35.3017°) | C [35.3017°,
36.9442°] | M (36.9442°, 45°)。

- C帯下端 35.30165°: family-1 窓の上端が p² しきい値 θ₀/2 を
  上から横切る交点。鏡映 9.69839° は高側と 4×10⁻⁶° で一致。
- C帯上端 36.94423°: family-2 窓の cusp。曲線 4α_p = 45°+α_ℓ 上
  (2独立方法 + 鏡映 8.055773° = 45° − 36.944227° が完全一致)。
- A帯端 11.67886°: failure 帯窓 (45°−θ₀/2 锚付き) の cusp
  (11.67886°, 37.98642°)。

## 鏡映C帯予言の実証

α_ℓ ∈ (35.5°, 36.5°) のスプリット素数 56 個 (ℓ ≤ 50,000) は
すべて type C (K2619 §7.3 の予言実証)。実測連続区間
[35.301°, 36.939°] (96 素数)。

## 限界

帯内「隠れ窓なし」はスキャン解像度 (0.01°–0.05°) + 素数標本証拠に
よる有限判定。cusp-on-curve は数値予想。交点定数・A帯 cusp の
理論的特徴づけは open。