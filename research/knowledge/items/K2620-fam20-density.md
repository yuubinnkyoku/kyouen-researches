---
id: K2620
title: "サイズ20族 failure の自然密度 — p ≡ 1 (mod 4) 素数の中で fam20 failure（t = b/a ≥ √15）となる割合は δ = (4/π)·arctan(1/√15) = 2 − (4/π)·arctan(√15) = 0.32172249302066497508…（K2617 + Hecke の Gaussian 素数角等分布による導出・failure・非failureとも無限）"
kind: proposition
status: proved
topics:
- circle-lattice-points
- class-invariant
- number-theory
- rational-center
aliases:
- natural density of size-20 family failures (proved, derived from K2617 + Hecke equidistribution): among primes p = 1 mod 4, the density of fam20 failures (leg ratio t = b/a >= sqrt(15), equivalently p >= 4a) is delta = (4/pi)*arctan(1/sqrt(15)) = 2 - (4/pi)*arctan(sqrt(15)) = 0.32172249302066497508...; consequently both failing and non-failing p are infinite
- derivation: with p = u^2+v^2 (u > v > 0) and alpha = arg(u+iv) in (0,45) degrees, the legs of the p^2-triple are a = min(|u^2-v^2|, 2uv), b = max(...); for alpha < 22.5 the ratio t = cot(2*alpha), for alpha > 22.5 the ratio t = tan(2*alpha), so t >= sqrt(15) iff alpha in (0, 7.2388] union [37.7612, 45) degrees (half-width theta/2, theta = arctan(1/sqrt(15)) = 14.4775 degrees); Hecke (1918/1920): arguments of Gaussian prime divisors of p = 1 mod 4 are equidistributed in (0,90) degrees, so alpha is uniform in (0,45) and delta = (2 * theta/2)/45 = theta/45 = (4/pi)*arctan(1/sqrt(15))
- machine verification (sieve + Cornacchia + exact BigInt leg comparison): p <= 1e6 reproduces the published extension table exactly (39,175 primes, 12,546 failures, failList set identity, 0 mismatches); p <= 1e7: 332,180 primes, 106,838 failures, band ratios 0.32135/0.32010; p <= 1e8: 2,880,504 primes, 926,586 failures, overall ratio 0.321675 (theory 0.321722, 37 s); fold-over logic (alpha < 22.5 vs > 22.5 case split) numerically validated by 2e6 Monte Carlo samples (difference 1.9e-5); 60-digit constant computed with high-precision Decimal and cross-checked via pi
relations:
- type: depends_on
  target: K2617
  note: failure ⟺ t = b/a ≥ √15 の全称基準が密度計算の被覆条件。この基準と Hecke 等分布のみから δ が従う
- type: related
  target: K2619
  note: Lemma R により各スプリット ℓ の ℓp² failure 密度も well-defined な定数になるはずだが、その値は open（F_h の特徴づけに依存）
artifacts:
- path: research/experiments/fam20-scaling-density-1110z-20261218/proof.md
  role: proof
  note: 密度導出の全文（cot/tan 折り返し・Hecke 適用・定数の60桁値・限界の明記）
- path: research/experiments/fam20-scaling-density-1110z-20261218/scripts/density_bands.js
  role: verifier
  note: sieve + Cornacchia + BigInt 厳密比較による密度センサス（p ≤ 10⁷/10⁸・出版 10⁶ 表との完全一致検証組み込み）
- path: research/experiments/fam20-scaling-density-1110z-20261218/outputs/out-density-10000000.json
  role: data
  note: p ≤ 10⁷: 332,180 素数・106,838 failure・帯比率
- path: research/experiments/fam20-scaling-density-1110z-20261218/outputs/out-density-100000000.json
  role: data
  note: p ≤ 10⁸: 2,880,504 素数・926,586 failure・全体比率 0.321675
- path: research/experiments/fam20-density-xcheck-1200z-20261218/scripts/fam20_density.js
  role: verifier
  note: 第三者xcheck（1200zセッション・独立実装: (u,v)ペア列挙+sieve・Cornacchia不使用）。全カットオフ（10⁵/10⁶/10⁷/10⁸）で同一の census 値を再現（4,783/1,537・39,175/12,546・332,180/106,838・2,880,504/926,586・不一致0）
scope: 導出は K2617（全称証明済み）と Hecke の Gaussian 素数角等分布（1918/1920、古典的結果として引用・本キットでは再証明しない）のみに依存し、その限りで全称。等分布の誤差項は引用した定理の通りで本項では評価しない。数値センサス（10⁶・10⁷・10⁸）は有限機械支持。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: derivation_from_K2617_plus_hecke_equidistribution_fold_over_cot_tan_case_split_alpha_22_5_boundary_exact_band_half_width_theta_half_arctan_1_over_sqrt15_over_45_equals_4_over_pi_arctan_1_over_sqrt15_0_32172249302066497508_60_digit_decimal_pi_crosscheck_sieve_cornacchia_bigint_exact_leg_comparison_p_le_1e6_published_table_exact_set_identity_39175_primes_12546_failures_zero_mismatch_p_le_1e7_332180_primes_106838_failures_band_ratios_0_32135_0_32010_p_le_1e8_2880504_primes_926586_failures_overall_0_321675_monte_carlo_2e6_fold_logic_difference_1_9e_5
第三者xcheck_2026_12_18_1200z_uv_pair_enumeration_sieve_no_cornacchia_all_cutoffs_10e5_10e6_10e7_10e8_identical_counts
---

# サイズ20族 failure の自然密度 (K2620)

## 定理

p ≡ 1 (mod 4) 素数のうち fam20 failure（K2617: t = b/a ≥ √15）と
なるものの自然密度は

**δ = (4/π)·arctan(1/√15) = 2 − (4/π)·arctan(√15)
= 0.32172249302066497508…。**

特に failure・非 failure の p はともに無限である。

## 導出の骨格

p = u²+v²（u > v > 0）、α = arg(u+iv) ∈ (0°, 45°)。α < 22.5° では
t = cot(2α)、α > 22.5° では t = tan(2α)。よって

t ≥ √15 ⟺ α ∈ (0°, θ/2] ∪ [45°−θ/2, 45°)、θ = arctan(1/√15)
≈ 14.4775°（帯幅はそれぞれ θ/2 ≈ 7.2388°）。

Hecke の等分布で α は (0°,45°) 上一様なので
δ = (θ/2 + θ/2)/45° = θ/45° = (4/π)·arctan(1/√15)。

## 機械検証

- p ≤ 10⁶: 出版 fam20 拡張表と failList 集合が完全一致（不一致 0）。
- p ≤ 10⁷: 332,180 素数・106,838 failure。帯比率
  (10⁵,10⁶]: 0.32135、(10⁶,10⁷]: 0.32010。
- p ≤ 10⁸: 2,880,504 素数・926,586 failure、全体 0.321675
  （理論値 0.321722 へ収束・37秒）。
- 折り返しロジックは Monte Carlo 2×10⁶ サンプルで検証（差 1.9×10⁻⁵）。
- 第三者xcheck（2026-12-18 1200z・別実装: (u,v) ペア列挙 + sieve、Cornacchia 不使用）:
  全カットオフ（10⁵〜10⁸）で同一の素数数・failure 数を再現（不一致 0）。
  キット: research/experiments/fam20-density-xcheck-1200z-20261218。
- 脚比較は b² ≥ 15a² の BigInt 厳密判定（p ~ 10⁸ で b² が 2⁵³ を超えるため）。

## 限界

- Hecke 等分布は古典的定理として引用（本キットでは再証明しない）。
- K2617 は全称証明済みなので、δ の導出に実験は不要だが、
  上の数値は導出の折り返しロジックと定数の独立確認。