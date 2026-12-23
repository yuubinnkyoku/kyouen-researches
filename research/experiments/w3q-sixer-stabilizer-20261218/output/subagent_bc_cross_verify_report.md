# Independent verification report — K3074 (`base_change_cross_correlation.py` / `.json`)

**Verdict: PASS.** All seven claimed facts were reproduced from scratch with zero discrepancies.
No repository file was modified; all work was read-only against the repo and written only to
`C:\Users\yuubi\zeta_round8\`.

Verifier: `C:\Users\yuubi\zeta_round8\bc_cross_verify.py`
Machine-readable results: `C:\Users\yuubi\zeta_round8\bc_cross_verify_results.json`

---

## 0. What was checked and how

I loaded only the allowed data sources and the target JSON, then implemented independently
(from the mathematical definitions, not by calling the target code):

- `pi_S(C)` = number of 1-cycles in the cycle type of class `C` on scheme `S`;
- `pi_T(C^d)` computed **two independent ways**:
  1. formula `sum_{m | d} m * c_m(T)`;
  2. explicit d-th power of every cycle: an `m`-cycle splits into `gcd(m,d)` cycles of length
     `m/gcd(m,d)`, then count 1-cycles.
  These agree for all `10 schemes * 25 classes * 11 d = 2750` cases.
- `P_C(q)=q^4+a q^3+b q^2+c q+d` from `field_spectrum.json` `per_class[*].abcd`.
- Coefficient vector of `A_d(S,T;q) = sum_{k=0}^4 alpha_k q^{-k}`:
  `alpha_k = (1/51840) * sum_C |C| * coeff_k(P_C) * pi_S(C) * pi_T(C^d)` in exact `Fraction`
  arithmetic (`coeff = [1,a,b,c,d]`).
- `A_d(S,T;q)` evaluated directly in exact `Fraction` arithmetic at all 24 q values (separate
  numerator/denominator sums; denominator `sum_C |C| P_C(q)` checked equal to `51840 q^4`).
- `m1(S)=E[pi_S]`, `Var(pi_S)`, `M_d(T)=E[pi_T(C^d)]`, `Var(pi_T(C^d))` as Haar expectations
  `(1/51840) sum_C |C| * f(C)`.
- `Cov = A_0 - m1(S) M_d(T)` and `corr = Cov / sqrt(Var(pi_S) Var(pi_T(C^d)))`.
- Sign census taken from the **exact rational** covariance (no floating-point threshold).
- q=2 orbit-weighted average computed directly from `f2_isomorphism_classes.json` orbits
  (`sum_o size_o * w[class(o)] / n_forms`, `n_forms=322560`; 36 orbits), independent of
  `field_spectrum` weights.
- Comparisons to target JSON: all 1100 `correlation` floats within `1e-12` (actual max abs diff
  `0.0`), all 1100 `haar_covariance` strings exact, all 1100 x 5 `cross_coeffs` entries exact.

Verified file identities (SHA-256 prefixes; full hashes in results JSON):

| file | bytes | SHA-256 prefix |
|---|---:|---|
| `output/base_change_cross_correlation.json` | 182416 | `12dcf28298c4bc56` |
| `base_change_cross_correlation.py` | 6397 | `9e78092d596c33d2` |
| `output/base_change_cross_correlation.log` | 1540 | `e511ce37286f5311` |
| `output/field_spectrum.json` | 90725 | `e9c923c6625d56b6` |
| `output/we6_set_census.json` | 119109 | `e0e4f04de1173ed2` |
| `output/f2_isomorphism_classes.json` | 20300 | `47bdc328fa150dc1` |
| `output/config_stats_10sets.json` | 27224 | `a6397ca783744e3c` |
| `output/base_change_correlation.json` | 48170 | `78476db0dbbd14ac` |
| `output/w_e6_character_table.json` | 4938 | `bfcaaff2dbb9a5b6` |
| `output/class_power_map.json` | 11584 | `774da2673c3b0f09` |

---

## 1. Source-data integrity checks (all pass)

| check | result |
|---|---|
| 25 classes `C1..C25`; sum of class sizes | 51840 = `|W(E6)|` |
| 10 schemes; all scheme sizes equal `we6_set_census.sizes` | pass |
| all 250 cycle-type lists are partitions of the scheme degree (`sum = size`) | 250/250 |
| `lcm(cycle lengths) == field_spectrum class order` for `lines27`... all schemes | 250/250 |
| class orders divide 360 and are not divisible by 7 or 11 | `{1,2,3,4,5,6,8,9,10,12}` |
| `cycle_types["lines27"][C] == cycle_type_27` in `field_spectrum` | 25/25 |
| `sum_C |C| P_C(q) == 51840 q^4`, and all `P_C(q) >= 0`, for 24 q | pass |
| `pi_S(C)` equals the permutation character reconstructed from `w_e6_character_table` + census decomposition | 250/250 |
| `pi_T(C^d)` from class-power map (`d=2,3,4,5,6,8,9,10,12`) equals CT at the power class | 2250/2250 |
| `sum_C |C| pi_S(C) / 51840` | 1 for 9 schemes; 2 for `pairs351` (disjoint union of two orbits; matches Burnside) |
| q=2 per-class orbit-size sums vs `|C| P_C(2) * 20160 / 51840` | 25/25 classes, 0 mismatches; orbit sizes total 322560 |
| `K3070.single` Haar mean/second moment vs own `m1`, `v1 + m1^2` | 10/10 |

`int135`/`flags135` and `sixerline432`/`dsline432` have identical cycle-type maps for all 25
classes (equivariant isomorphisms recorded in K3069). This explains their exactly equal rows
and correlation pairs in the JSON.

---

## 2. Claim 1 — sign census (PASS)

Exact-rational covariance signs across all `11 * 100 = 1100` cells:

| sign | count |
|---|---:|
| positive | **993** |
| zero | **14** |
| negative | **93** |

Per-d breakdown (`positive / zero / negative`), all from exact covariances:

| d | positive | zero | negative | total |
|---:|---:|---:|---:|---:|
| 2 | 100 | 0 | 0 | 100 |
| 3 | 100 | 0 | 0 | 100 |
| 4 | 100 | 0 | 0 | 100 |
| 5 | 61 | 1 | 38 | 100 |
| 6 | 100 | 0 | 0 | 100 |
| 7 | 100 | 0 | 0 | 100 |
| 8 | 100 | 0 | 0 | 100 |
| 9 | 42 | 13 | 45 | 100 |
| 10 | 90 | 0 | 10 | 100 |
| 11 | 100 | 0 | 0 | 100 |
| 12 | 100 | 0 | 0 | 100 |

All 1100 covariances are integers; the smallest nonzero `|corr|` is `0.00430842413911613`
(d=9 `pairs351 -> flags135`), so the zero/nonzero split is not a floating-point artifact.

---

## 3. Claims 2–3 — negative rows and zeros (PASS)

Negative counts by d: **d=5: 38, d=9: 45, d=10: 10**; all other d have 100/100 positive.

| d | row S | neg | zero | pos | details |
|---:|---|---:|---:|---:|---|
| 5 | `tri45` | 10 | 0 | 0 | all 10 targets negative |
| 5 | `int135` | 10 | 0 | 0 | all 10 targets negative |
| 5 | `flags135` | 10 | 0 | 0 | all 10 targets negative |
| 5 | `pairs351` | 8 | 1 | 1 | zero: `ds36`; positive: `lines27`; other 8 negative |
| 5 | other 6 rows | 0 | 0 | 10 each | `lines27, ds36, sixers72, skew216, sixerline432, dsline432` nonnegative (all positive) |
| 9 | `lines27` | 10 | 0 | 0 | all 10 targets negative |
| 9 | `ds36` | 8 | 2 | 0 | zero: `lines27`, `ds36` |
| 9 | `tri45` | 7 | 3 | 0 | zero: `lines27`, `ds36`, `tri45` |
| 9 | `int135` | 7 | 3 | 0 | zero: `lines27`, `ds36`, `tri45` |
| 9 | `flags135` | 7 | 3 | 0 | zero: `lines27`, `ds36`, `tri45` |
| 9 | `pairs351` | 6 | 1 | 3 | zero: `tri45`; positive: `lines27`, `ds36`, `sixers72` |
| 9 | `skew216` | 0 | 1 | 9 | zero: `tri45` |
| 9 | `sixers72`, `sixerline432`, `dsline432` | 0 | 0 | 10 each | all positive |
| 10 | `tri45` | 10 | 0 | 0 | all 10 targets negative |
| 10 | other 9 rows | 0 | 0 | 10 each | all positive |

These match the claimed rows exactly. Zero counts by d: **d=5: 1, d=9: 13** (no zeros at any
other d). The 14 exact-zero cells are:

- d=5 (1): `pairs351 -> ds36`
- d=9 (13): `ds36 -> lines27`, `ds36 -> ds36`, `tri45 -> lines27`, `tri45 -> ds36`,
  `tri45 -> tri45`, `int135 -> lines27`, `int135 -> ds36`, `int135 -> tri45`,
  `skew216 -> tri45`, `pairs351 -> tri45`, `flags135 -> lines27`, `flags135 -> ds36`,
  `flags135 -> tri45`

---

## 4. Claim 4 — most-negative cases and `top_negative_cases` (PASS)

`top_negative_cases` has exactly 30 entries, is sorted ascending by correlation, and all 30
`[d, S, T, corr, cov]` rows match the independently recomputed first 30 of the 93 negative
cells (correlation to `1e-15`, covariance exact). Counts in the top 30: d=5: 16, d=9: 8,
d=10: 6. The 30th value is `-0.12262786789699316`; the next negative is
d=10 `tri45 -> tri45` at `-0.12107014684068926`.

The specific headline values all reproduce (full top 10):

| rank | d | S -> T | corr | cov |
|---:|---:|---|---:|---:|
| 1 | 5 | `tri45` -> `sixers72` | -0.286909520879 | -9 |
| 2 | 5 | `tri45` -> `sixerline432` | -0.282075973792 | -52 |
| 3 | 5 | `tri45` -> `dsline432` | -0.282075973792 | -52 |
| 4 | 5 | `tri45` -> `skew216` | -0.281348375977 | -26 |
| 5 | 5 | `tri45` -> `pairs351` | -0.272969616162 | -41 |
| 6 | 5 | `tri45` -> `int135` | -0.259392923950 | -15 |
| 7 | 5 | `tri45` -> `flags135` | -0.259392923950 | -15 |
| 8 | 5 | `tri45` -> `ds36` | -0.256073759866 | -4 |
| 9 | 5 | `tri45` -> `lines27` | -0.248281766581 | -3 |
| 10 | 5 | `tri45` -> `tri45` | -0.211406569033 | -4 |

Full verified top 30 stored in the JSON (all exact matches):

| rank | d | S -> T | corr | cov |
|---:|---:|---|---:|---:|
| 11 | 9 | `lines27` -> `skew216` | -0.148755656955 | -15 |
| 12 | 9 | `lines27` -> `sixerline432` | -0.148195589172 | -30 |
| 13 | 9 | `lines27` -> `dsline432` | -0.148195589172 | -30 |
| 14 | 9 | `lines27` -> `pairs351` | -0.147497634551 | -24 |
| 15 | 9 | `lines27` -> `tri45` | -0.147441956155 | -3 |
| 16 | 9 | `lines27` -> `int135` | -0.145085823049 | -9 |
| 17 | 9 | `lines27` -> `flags135` | -0.145085823049 | -9 |
| 18 | 10 | `tri45` -> `sixerline432` | -0.141184135676 | -35 |
| 19 | 10 | `tri45` -> `dsline432` | -0.141184135676 | -35 |
| 20 | 10 | `tri45` -> `skew216` | -0.137815692464 | -17 |
| 21 | 10 | `tri45` -> `pairs351` | -0.135199566650 | -27 |
| 22 | 10 | `tri45` -> `int135` | -0.130878393250 | -10 |
| 23 | 10 | `tri45` -> `flags135` | -0.130878393250 | -10 |
| 24 | 5 | `int135` -> `sixerline432` | -0.130479187620 | -45 |
| 25 | 5 | `int135` -> `dsline432` | -0.130479187620 | -45 |
| 26 | 5 | `flags135` -> `sixerline432` | -0.130479187620 | -45 |
| 27 | 5 | `flags135` -> `dsline432` | -0.130479187620 | -45 |
| 28 | 5 | `int135` -> `skew216` | -0.127250566171 | -22 |
| 29 | 5 | `flags135` -> `skew216` | -0.127250566171 | -22 |
| 30 | 9 | `lines27` -> `ds36` | -0.122627867897 | -2 |

The log file's first 20 printed rows also reproduce those rows verbatim (format check pass).

---

## 5. Claim 5 — d=7 and d=11 vs K3070 Haar correlations (PASS)

- `pi_T(C^d) == pi_T(C)` for all 25 classes and all 10 T at both d=7 and d=11: **0 differences**.
  (All class orders divide 360 and none is divisible by 7 or 11; no cycle length divisible by
  7 or 11 occurs.)
- K3070 `haar_correlation` stores exactly the 55 unordered pairs (upper triangle of the 10-set
  matrix). For **all 100 ordered pairs** at d=7 and **all 100** at d=11, the target
  `corr_d(S,T)` equals K3070's Haar cross-correlation, considering symmetry for the reversed
  ordered pair:
  - d=7: max `|diff| = 0.0`, 0 pairs with diff `> 1e-12`
  - d=11: max `|diff| = 0.0`, 0 pairs with diff `> 1e-12`
- Additional checks at d=7 and d=11: `haar_covariance` equals K3070 for 100/100 pairs,
  `cross_coeffs[0]` (= Haar cross moment) equals K3070 `haar_cross` for 100/100 pairs, and the
  **full five u-coefficients** of `A_d(S,T;q)` equal K3070 `cross_moments` for 100/100 ordered
  pairs (0 mismatches).
- All 200 d=7/11 cells are positive (consistent with the K3070 check
  `all_haar_correlations_positive`, minimum K3070 correlation `0.35355339059327373`).
- Diagonal d=7 and d=11 correlations are all `1.0` (within 1e-12, actually 0 diff).

---

## 6. Claim 6 — 24-q direct, q=2 orbit-weighted, checks, empty mismatch lists (PASS)

- **Direct 24-q**: `1100 cells * 24 q = 26400` exact Fraction comparisons of
  `sum_C |C| P_C(q) w_C / sum_C |C| P_C(q)` against the coefficient evaluation
  `sum_k alpha_k q^{-k}`: **0 mismatches**. The denominator identity
  `sum_C |C| P_C(q) = 51840 q^4` held for all 24 q, and all `P_C(q) >= 0`.
  Target's `mismatches` array is `[]` (length 0).
- **q=2 orbit-weighted**: for all **1100** cells,
  `(1/322560) sum_{36 orbits o} size_o * pi_S(class o) * pi_T(class o^d)`
  equals the `field_spectrum` direct q=2 expectation and the q=2 coefficient polynomial:
  **0 mismatches**. Target's `q2_mismatches` is `[]`.
  Orbit-size checks: 36 orbits, total size 322560 = `n_forms`, and for all 25 classes
  `sum_{o in C} size_o = |C| P_C(2) * 20160 / 51840` (0 class mismatches).
- Target's `q_values_checked` equals the 24-value list
  `[2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43,49,64,128]`;
  `d_values=[2..12]`; `schemes` matches the census order.
- `checks`: stored dictionary equals the independently recomputed dictionary:
  - `all_100_ordered_pairs_per_d`: true (1100 cells; 100 keys in each of
    `correlation`, `haar_covariance`, `cross_coeffs` per d)
  - `negative_cases_only_d5_d9_d10`: true
  - `negative_counts_by_d`: `{"5":38,"9":45,"10":10}`
  - `negative_total_93`: true
  - `d7_d11_corr_equals_K3070_haar_corr`: true
  - `all_coeff_formula_direct_24q`: true
  - `q2_orbit_weighted_matches`: true
  (the only non-boolean value is the expected count dictionary; every boolean is true).

Target top-level `negative_counts_by_d` also equals `{"5":38,"9":45,"10":10}`.

---

## 7. Claim 7 — diagonal S=T reproduces K3073 (PASS)

- For all `11 d * 10 S = 110` diagonal cells, `corr_d(S,S)` equals
  `base_change_correlation.json per_d[d]["schemes"][S]["haar_corr"]`: max `|diff| = 0.0`.
- All other diagonal fields also match K3073 exactly for every (d,S): `haar_cov`,
  `cross_coeffs`, `haar_cross`, `haar_mean_d`, `mean_d_coeffs`, and the `cov_negative` flag
  (0 mismatches in every field).
- K3073's `negative_correlations` has 9 entries. The independently computed diagonal negative
  cells also number **9** and agree in (d, S) and correlation value (within 1e-12, diff 0):

| d | S | corr |
|---:|---|---:|
| 5 | `tri45` | -0.211406569033 |
| 5 | `int135` | -0.101677656664 |
| 5 | `flags135` | -0.101677656664 |
| 5 | `pairs351` | -0.032028672565 |
| 9 | `lines27` | -0.081649658093 |
| 9 | `int135` | -0.025850544835 |
| 9 | `flags135` | -0.025850544835 |
| 9 | `pairs351` | -0.006570066832 |
| 10 | `tri45` | -0.121070146841 |

  Counts by d: d=5: 4, d=9: 4, d=10: 1. (K3073 stores its 9 entries in a different order
  within a d; the set and values match.)

---

## 8. Stored JSON vs independent recomputation — coverage

| quantity | coverage | result |
|---|---:|---|
| `correlation` floats | 1100 | 0 mismatches > 1e-12; max abs diff **0.0** |
| `haar_covariance` strings | 1100 | 1100/1100 exact rational equality |
| `cross_coeffs` arrays / entries | 1100 arrays, 5500 entries | 1100/1100 arrays exact |
| per-d key sets | 11 x 100 | exactly all ordered pairs, no missing/extra keys |
| `top_negative_cases` | 30 | all 30 rows exact, sorted ascending |
| `mismatches`, `q2_mismatches` | — | both `[]` |

No discrepancy of any kind was found in the target JSON or in the script's stated formula.

---

## 9. Scope and caveats

- This verifies K3074's computation on its documented inputs: the 25-class cycle-type census
  `we6_set_census.json` (K3069) and the `P_C` coefficient data `field_spectrum.json` (K3071).
  I did not re-derive the 10 permutation representations or the Das `P_C` formula from
  first principles; those are allowed data sources. Internal consistency (partition/LCM/
  character/power-map/q2-orbit checks above) supports them.
- All signs and stated correlations are for the Haar limit `u=0`; finite-q signs were not
  part of this verification (not claimed).
- `top_negative_cases` contains only the requested top 30 of 93 negative cells; the full
  distribution is in `per_d[*].correlation`.
- `d=7,11` equality uses the full K3070 symmetric 10x10 correlation matrix built from its 55
  stored unordered keys.

---

## 10. Artifacts

- Verifier script: `C:\Users\yuubi\zeta_round8\bc_cross_verify.py`
- Machine-readable results (all checks, hashes, sign/row tables, top-30 rows): `C:\Users\yuubi\zeta_round8\bc_cross_verify_results.json`
- This report: `C:\Users\yuubi\zeta_round8\bc_cross_verify_report.md`

**Overall verdict: PASS (7/7 claimed facts; no discrepancies; no repo changes).**
