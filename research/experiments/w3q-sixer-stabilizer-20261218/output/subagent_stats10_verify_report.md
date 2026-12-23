# Independent verification of K3070 — configuration point statistics and covariance for 10 natural W(E6)-sets

- Verifier: `stats10-verifier` (independent teammate; repo read-only)
- Date: 2026-12-24 (Asia/Tokyo)
- Scratch/report dir: `C:\Users\yuubi\zeta_round6\`
- Reproduce: `cd C:\Users\yuubi\zeta_round6; python -B verify_stats10.py`
- Machine-readable results: [`stats10_verify_results.json`](C:/Users/yuubi/zeta_round6/stats10_verify_results.json)
- Independent script: [`verify_stats10.py`](C:/Users/yuubi/zeta_round6/verify_stats10.py)

## Verdict

**CONFIRMED — no numerical discrepancy found.** All 65/65 checks in the independent
recomputation pass; every coefficient array, direct rational evaluation, q=2 orbit
evaluation, Haar covariance/correlation value and K3070 text claim tested matches
exactly (0 mismatches).

The recomputation used only the JSON inputs (`field_spectrum.json` `abcd`/`size`/`trace`,
`we6_set_census.json` `cycle_types`, `f2_isomorphism_classes.json` orbits, and
`w_e6_character_table.json` for an extra cross-check). It did **not** import or execute
`config_stats_10sets.py`, and made no repo writes.

The only discrepancy ever seen during this verification was in two *metadata notes* of
K3070 (see §8); the lead corrected them at 02:34:57 JST while this verification was
running, and the current K3070 (sha256 `07b0…79fa`) is consistent with the artifacts.
The numerical content of K3070 was unchanged by that edit. No outstanding discrepancy.

## Inputs pinned (SHA-256)

| artifact | bytes | sha256 |
|---|---:|---|
| K3070 `.md` (current, 02:34:57 JST) | 7567 | `07b0ab2ccd140aa5b321a513e7d6a7ff498837305f8cdc8de56d14dc3dc679fa` |
| `config_stats_10sets.py` | 10164 | `abb2d2a6d76e7d6041ca4f82d6ca84ba32d47fbd921145760ae851f61522ad5e` |
| `output/config_stats_10sets.json` | 27224 | `a6397ca783744e3c712538b4464cd43e279b0851487203c1f9b20c8c04880eff` |
| `output/we6_set_census.json` | 119109 | `e0e4f04de1173ed296ae6c3bb2902c43df87be72bc0f41d7a0a8d6c8403bffed` |
| `output/field_spectrum.json` | 90725 | `e9c923c6625d56b6c2169e9aac232743fc024e077ac02059a3fe3b739f7e6bb0` |
| `output/f2_isomorphism_classes.json` | 20300 | `47bdc328fa150dc18368fc81b23c55a7df37da1eccc33dd7937c6611ab4d34ac` |
| `output/w_e6_character_table.json` (extra check) | 4938 | `bfcaaff2dbb9a5b6ddd71de6a301851edc0dd1c9b99e33ed2742ec2bddc52ee1` |

All moments are exact `fractions.Fraction`; no floating point enters the
moment/covariance computation. Floats appear only when comparing the JSON correlation
strings and formatting the correlation matrix.

## 1. Input sanity (before recomputing K3070)

- `field_spectrum.json`: 25 classes `C1..C25`, `Σ|C| = 51840`.
  `Σ_C |C| P_C(q) = 51840 q^4` holds identically (coefficient vector
  `[51840,0,0,0,0]`) and is also checked at every one of the 24 q values.
  `P_C(q) ≥ 0` at all 24 q (min 0; some classes are absent at q=2, as expected).
  `abcd` evaluates to the stored `P_at_2`, `P_at_3`, `P_at_4`, `P_at_5` for all 25
  classes (100/100).
- `we6_set_census.json` → `π_S`: all 10×25 cycle types sum to the scheme size
  (250/250). Distinct cycle-type counts equal `distinct_counts` (10/10).
- Independent π cross-checks (read-only):
  - permutation-character reconstruction from `w_e6_character_table.json`
    (`row` is 0-based; rows 1/3/11 etc.) reproduces `π_S(C)` for **all 250**
    (scheme, class) pairs, exactly and nonnegatively;
  - `trace` = `1 + χ6` for all 25 classes (and `trace = t1`), i.e. the `t` used in
    `E[tX_S]` is the stated `1+χ6`;
  - `π_lines27` = 1-count of `field_spectrum.cycle_type_27` (25/25);
  - `π_sixers72` = `field_spectrum.sixers_fixed` (25/25);
  - the 6 `zeta_functions_of_incidence_schemes` strings re-encode exactly the
    `cycle_types` after the census zeta convention (150/150);
  - Burnside `(1/W)Σ|C|π_S(C)` = 1 for 9 schemes and 2 for `pairs351` (the two orbits
    int135/skew216), so the Haar means `⟨π_S,1⟩` are 1 and 2 respectively.
- `f2_isomorphism_classes.json`: 36 orbits, orbit sizes sum to `n_forms = 322560`;
  `size·aut_order = 20160` for all 36; per-class orbit-size sums for all 25 classes
  satisfy `Σ_{orbits in C} size = n_forms·|C|P_C(2)/(51840·2^4)` exactly, and equal
  `per_class[].forms`; all `forms_ok`/`mass_ok` flags are true.

## 2. Means, second moments, E[tX]

All three coefficient arrays for all 10 schemes (30 arrays × 5 coefficients = 150
coefficients) equal the JSON exactly and equal the K3070 table exactly (10/10 rows).
Closed-form means match the K3070 text:

| scheme | size | E[X] coefficients (q⁰,q⁻¹,q⁻²,q⁻³,q⁻⁴) |
|---|---:|---|
| lines27 | 27 | `[1,0,0,0,0]` |
| ds36 | 36 | `[1,-1,0,0,0]` |
| tri45 | 45 | `[1,0,0,0,0]` |
| sixers72 | 72 | `[1,-1,0,0,1]` |
| int135 | 135 | `[1,0,0,0,0]` |
| skew216 | 216 | `[1,-1,0,0,1]` |
| pairs351 | 351 | `[2,-1,0,0,1]` |
| flags135 | 135 | `[1,0,0,0,0]` |
| sixerline432 | 432 | `[1,-1,1,-1,2]` |
| dsline432 | 432 | `[1,-1,1,-1,2]` |

So lines 1; ds 1−q⁻¹; tri 1; sixers 1−q⁻¹+q⁻⁴; int135 1; skew216 1−q⁻¹+q⁻⁴;
pairs351 2−q⁻¹+q⁻⁴; flags135 1; sixerline432=dsline432
1−q⁻¹+q⁻²−q⁻³+2q⁻⁴ — all confirmed.

`E[X²]` and `E[tX]` arrays: all 10 each match JSON and K3070 table; e.g.
`E[X²](int135)=[8,-13,37,-62,48]`, `E[X²](sixerline432)=[26,-113,371,-690,558]`,
`E[tX](lines27)=[2,0,0,-1,1]`, `E[tX](dsline432)=[3,-4,7,-10,11]`
(identical to sixerline432, as stated).

## 3. 24-q direct rational evaluation

`q_values_checked` is exactly the 24-value list
`[2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43,49,64,128]`
(24 prime powers, 2..128), identical to `QS` in `config_stats_10sets.py`.

For each q, `P_C(q)` was evaluated from `abcd` and each moment was recomputed as the
direct rational sum `Σ_C |C| P_C(q)·w(C)/(51840 q^4)` (explicit denominator
`51840 q^4`, also checked equal to `Σ|C|P_C(q)` at every q). Compared against both
my recomputed coefficient polynomials and the JSON coefficient polynomials:

| moment | objects | q values | direct vs recomputed poly | direct vs JSON poly | mismatches |
|---|---:|---:|---:|---:|---:|
| `E[X]`, `E[X²]`, `E[tX]` | 10×3 = 30 | 24 | 720 | 720 | **0** |
| `E[X_S X_T]` (55, including diagonal) | 55 | 24 | 1320 | 1320 | **0** |
| `Cov(X_S,X_T)` (55) | 55 | 24 | 1320 | 1320 | **0** |

Total: 3,360 exact direct evaluations vs recomputed polynomials and 3,360 vs JSON
polynomials, **0 mismatches**. This independently confirms K3070's `mismatches: []`,
`q2_mismatches: []`, and the 24-q verification statement.

## 4. q=2: 36-orbit size-weighted census and uniform-over-class means

- 36 orbits; orbit sizes sum to 322,560 = `n_forms`; 25/25 class masses equal
  `|C|P_C(2)/(51840·2^4)` (see §1).
- Orbit-weighted moments: 30 single values (10 schemes × mean/second/trace_cross),
  55 cross moments (all pairs incl. diagonal), 55 q=2 covariances. **All match**
  the coefficient polynomials at q=2, the direct `P_C(2)` rational sums, and the JSON
  (`q2_mismatches: []`); 0 mismatches.
- All 55 cross moments were checked (not a sample).

| scheme | stack `E[X]` at q=2 | uniform over 36 iso classes |
|---|---:|---:|
| lines27 | 1 | 16/9 |
| ds36 | 1/2 | 13/9 |
| tri45 | 1 | 9/4 |
| sixers72 | 9/16 | 11/6 |
| int135 | 1 | 13/4 |
| skew216 | 9/16 | 28/9 |
| pairs351 | 25/16 | 229/36 |
| flags135 | 1 | 13/4 |
| sixerline432 | 3/4 | 91/18 |
| dsline432 | 3/4 | 91/18 |

All stack values are the mean polynomial evaluated at q=2; all uniform values are
`Σ_orbits π_S(class)/36`, and all equal the JSON dictionary and K3070's text.

## 5. Haar limits: covariance and correlation

`E[X_S]=⟨π_S,1⟩` = 1 for 9 schemes, 2 for pairs351. `E[X_S X_T]=⟨π_Sπ_T,1⟩` is a
positive integer for all 55 pairs (range 2..32); diagonal values (orbits on S×S) are
3,3,3,5,8,10,32,8,26,26 for (lines,ds,tri,sixers,int,skew,pairs,flags,sixerline,dsline).
Covariance `E[XY]−E[X]E[Y]` and correlation `Cov/√(Var_X Var_Y)` recomputed exactly.

**All 55 Haar covariances are ≥ 0; in fact all are strictly positive** (min = 1; integer).
**All correlations are > 0.** Minimum `corr² = 1/8`, attained uniquely at
**tri45|sixers72**, i.e. `corr = 1/(2√2) = 0.35355339059327373`; the JSON value
`haar_correlation["tri45|sixers72"]` and `checks.haar_min_correlation_positive` both
equal this to double precision. No other pair attains 1/8.

Special exact values (all confirmed):

| pair | Cov | Var_a, Var_b | corr |
|---|---:|---|---:|
| int135–flags135 | 7 | 7, 7 | **1** exactly |
| sixerline432–dsline432 | 25 | 25, 25 | **1** exactly |
| int135–pairs351 | 13 | 7, 28 | **13/14** exactly (`0.9285714285714286`) |
| tri45–sixers72 | 1 | 2, 4 | **1/(2√2)** (`corr²=1/8`) |

Also verified: `π_flags135 = π_int135` and `π_sixerline432 = π_dsline432` for all 25
classes, and their entire cross/covariance/correlation rows are identical (hence the
correlation-1 pairs).

JSON cross-check: `haar_covariance` has all 55 keys and every value is exact;
`haar_correlation` has all 55 keys, diagonals exactly 1, all positive, and maximum
absolute difference from `Cov/√(Var_a Var_b)` (computed as exact rational squared /
float) is **0.0** (all match). The two numeric `checks` values match to ≤1e-15. The 8
boolean `checks` are all true and consistent with recomputation.

Haar covariance matrix (exact integers; order lines, ds, tri, sixers, int, skew, pairs,
flags, sixerline, dsline):

| | lines | ds | tri | sixers | int | skew | pairs | flags | sixerline | dsline |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **lines** | 2 | 1 | 1 | 2 | 3 | 3 | 6 | 3 | 5 | 5 |
| **ds** | 1 | 2 | 1 | 2 | 2 | 3 | 5 | 2 | 4 | 4 |
| **tri** | 1 | 1 | 2 | 1 | 3 | 2 | 5 | 3 | 3 | 3 |
| **sixers** | 2 | 2 | 1 | 4 | 3 | 5 | 8 | 3 | 8 | 8 |
| **int** | 3 | 2 | 3 | 3 | 7 | 6 | 13 | 7 | 10 | 10 |
| **skew** | 3 | 3 | 2 | 5 | 6 | 9 | 15 | 6 | 14 | 14 |
| **pairs** | 6 | 5 | 5 | 8 | 13 | 15 | 28 | 13 | 24 | 24 |
| **flags** | 3 | 2 | 3 | 3 | 7 | 6 | 13 | 7 | 10 | 10 |
| **sixerline** | 5 | 4 | 3 | 8 | 10 | 14 | 24 | 10 | 25 | 25 |
| **dsline** | 5 | 4 | 3 | 8 | 10 | 14 | 24 | 10 | 25 | 25 |

Haar correlation matrix (6 decimals; full-precision values and exact `corr²` fractions
for all 55 pairs are in the results JSON):

| | lines | ds | tri | sixers | int | skew | pairs | flags | sixerline | dsline |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **lines** | 1.000000 | 0.500000 | 0.500000 | 0.707107 | 0.801784 | 0.707107 | 0.801784 | 0.801784 | 0.707107 | 0.707107 |
| **ds** | 0.500000 | 1.000000 | 0.500000 | 0.707107 | 0.534522 | 0.707107 | 0.668153 | 0.534522 | 0.565685 | 0.565685 |
| **tri** | 0.500000 | 0.500000 | 1.000000 | 0.353553 | 0.801784 | 0.471405 | 0.668153 | 0.801784 | 0.424264 | 0.424264 |
| **sixers** | 0.707107 | 0.707107 | 0.353553 | 1.000000 | 0.566947 | 0.833333 | 0.755929 | 0.566947 | 0.800000 | 0.800000 |
| **int** | 0.801784 | 0.534522 | 0.801784 | 0.566947 | 1.000000 | 0.755929 | 0.928571 | 1.000000 | 0.755929 | 0.755929 |
| **skew** | 0.707107 | 0.707107 | 0.471405 | 0.833333 | 0.755929 | 1.000000 | 0.944911 | 0.755929 | 0.933333 | 0.933333 |
| **pairs** | 0.801784 | 0.668153 | 0.668153 | 0.755929 | 0.928571 | 0.944911 | 1.000000 | 0.928571 | 0.907115 | 0.907115 |
| **flags** | 0.801784 | 0.534522 | 0.801784 | 0.566947 | 1.000000 | 0.755929 | 0.928571 | 1.000000 | 0.755929 | 0.755929 |
| **sixerline** | 0.707107 | 0.565685 | 0.424264 | 0.800000 | 0.755929 | 0.933333 | 0.907115 | 0.755929 | 1.000000 | 1.000000 |
| **dsline** | 0.707107 | 0.565685 | 0.424264 | 0.800000 | 0.755929 | 0.933333 | 0.907115 | 0.755929 | 1.000000 | 1.000000 |

## 6. Covariance arrays (u⁰..u⁸) — selected pairs

`Cov = E[XY] − E[X]E[Y]` recomputed for all 55 pairs. The requested examples:

| pair | mean product `E[X]E[Y]` (u⁰..u⁸) | cross moment (u⁰..u⁴) | Cov (u⁰..u⁸) | JSON |
|---|---|---|---|---|
| lines27–lines27 | `[1,0,0,0,0,0,0,0,0]` | `[3,-1,1,-2,3]` | `[2,-1,1,-2,3,0,0,0,0]` | exact ✓ |
| sixers72–sixers72 | `[1,-2,1,0,2,-2,0,0,1]` | `[5,-10,11,-16,23]` | `[4,-8,10,-16,21,2,0,0,-1]` | exact ✓ |
| int135–skew216 | `[1,-1,0,0,1,0,0,0,0]` | `[7,-22,58,-104,91]` | `[6,-21,58,-104,90,0,0,0,0]` | exact ✓ |
| int135–flags135 | `[1,0,0,0,0,0,0,0,0]` | `[8,-13,37,-62,48]` | `[7,-13,37,-62,48,0,0,0,0]` | exact ✓ |
| tri45–sixers72 | `[1,-1,0,0,1,0,0,0,0]` | `[2,-4,6,-11,13]` | `[1,-3,6,-11,12,0,0,0,0]` | exact ✓ |
| sixerline432–dsline432 | `[1,-2,3,-4,7,-6,5,-4,4]` | `[26,-113,371,-690,558]` | `[25,-111,368,-686,551,6,-5,4,-4]` | exact ✓ |

All 55 `covariance_pairs` arrays in JSON match this recomputation exactly (including
diagonal variance arrays). The mean product reaches u⁸; the highest nonzero covariance
coefficients found are u⁸ = −4 for sixerline432–sixerline432 / dsline432–dsline432
(and u⁶..u⁸ nonzero only when both means contain q⁻⁴ terms).

## 7. K3070 document claims checked against recomputation

Parsed directly from K3070 and compared with the recomputation:

- 10/10 rows of the coefficient table (size, `E[X]`, `E[X²]`, `E[tX]`) exact.
- 6/6 cross-moment examples exact: lines×ds `[2,-3,2,-1,3]`;
  lines×sixers `[3,-4,4,-5,8]`; sixers×ds `[3,-6,5,-7,12]`;
  int×skew `[7,-22,58,-104,91]`; int×flags `[8,-13,37,-62,48]`;
  sixerline×dsline `[26,-113,371,-690,558]`.
- 38/38 correlation values in the K3070 upper-triangle excerpt match to the printed
  2-decimal rounding (the excerpt lists 38 of the 45 off-diagonal pairs; it omits 7
  entries in the dsline column. All 7 omitted values equal the corresponding
  sixerline values because `π_dsline = π_sixerline`; the full 45 off-diagonal
  correlations were checked directly via the JSON matrix).
- 10/10 q=2 "stack vs uniform" text values match (`lines 1 vs 16/9`, …, as in §4).
- Closed forms, min correlation `1/(2√2)` at tri45–sixers72, "all cov nonneg, all corr
  positive", corr(int135,flags135)=1, corr(sixerline432,dsline432)=1,
  corr(int135,pairs351)=13/14 (`≈0.929`), all confirmed.
- `checks` dict: 10 keys = 8 booleans (all true) + 2 numeric values
  (`haar_corr_pairs351_int135 = 0.9285714285714286`, `haar_min_correlation_positive =
  0.35355339059327373`). The self-reported block is consistent with this recomputation.
  Current K3070 artifact note now correctly says "checks 10 keys (8 bool all True + 2
  numeric)".
- `run.py` gate claims: `gate_config_stats_10sets()` exists and returns pass; the
  three `CFGSTAT10/*` gates in `output/model.json` are all `ok: true`
  (`gates_total 823`, `gates_failed 0`). `test_sixer.ConfigStats10Tests` (3 tests)
  passes. (These are the repo's own gates/tests, not the independent recomputation.)

## 8. Discrepancies / provenance

- **No numerical discrepancy.** Every quantitative claim tested is confirmed exactly.
- During verification (between my first read and my final run), K3070 was edited at
  02:34:57 JST; `git diff` shows the only changes were two artifact notes:
  - `checks 9 all True` → `checks 10 keys (8 bool all True + 2 numeric)`;
  - `CFGSTAT10/* ゲート (追加予定)` → `CFGSTAT10/* 3 ゲート (実装済み)`.
  Both old notes were stale relative to the artifacts (JSON really has 10 checks = 8
  true booleans + 2 numbers; run.py really has the three gates). The current K3070
  (sha256 `07b0…79fa`, pinned above) has no remaining metadata discrepancy. I saw no
  change to any numerical statement.
- Minor observation (not a claim in K3070): the text says "全 55 対の cross moment";
  the 55 here includes the 10 diagonal pairs `S=T` (45 distinct + 10 diagonal = 55).
  JSON has exactly those 55, and diagonal cross moments equal the second moments.

## 9. Supplementary (outside K3070's stated claims)

K3070's "限界" note says finite-q correlation signs were not verified. From the
verified covariance polynomials:

- At all 24 q values, every one of the 55 covariance values is **> 0** (min 5/16 at
  q=2, ds36–tri45); hence all finite-q correlations are positive.
- Minimum finite-q correlation over the 24 q values: `corr² = 8019/168112`,
  `corr ≈ 0.218404` at q=3, tri45–sixers72. At q=2 alone: min corr ≈ 0.219318,
  also at tri45–sixers72 (min cov 5/16 at ds36–tri45).
This does not contradict K3070; it strengthens the unverified finite-q remark.

## 10. Scope and trust boundary

This verification is conditional on the provided `field_spectrum.json` values
`abcd`, `size`, `trace` (P_C was not re-derived from point counts) and on the provided
`we6_set_census.json` `cycle_types` as the definition of π_S (as instructed). The
latter is nevertheless independently cross-checked against the W(E6) character table
(250/250) and the field spectrum's 27-line cycle types / sixers-fixed data, and
`Σ|C|P_C(q) = 51840 q^4` plus the q=2 orbit census were checked from scratch.
The raw 27-line/sixer geometry and the raw q=2 form enumeration were not re-run.

## Files

- [`stats10_verify_report.md`](C:/Users/yuubi/zeta_round6/stats10_verify_report.md) — this report
- [`stats10_verify_results.json`](C:/Users/yuubi/zeta_round6/stats10_verify_results.json) — all 65 checks, matrices, exact fractions, parsed K3070 text checks, input hashes
- [`verify_stats10.py`](C:/Users/yuubi/zeta_round6/verify_stats10.py) — standalone from-scratch script
