# Independent verification report: K3073 base-change autocorrelation

**Verifier:** `bc-verifier` (independent subagent)
**Date:** 2026-12-24 (Asia/Tokyo), approximately 02:50–03:00
**Experiment dir:** `C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches\research\experiments\w3q-sixer-stabilizer-20261218`

**Repository was read-only for this verification.** Nothing inside the repo was
created, modified, or deleted; no git operations were performed. All scripts,
reports, and snapshots are under `C:\Users\yuubi\zeta_round7\`.

## Artifacts

| Artifact | Path |
|---|---|
| Independent verification program | `C:\Users\yuubi\zeta_round7\independent_bc_verify.py` |
| Full machine-readable details | `C:\Users\yuubi\zeta_round7\bc_verify_details.json` |
| Byte snapshot of verified JSON | `C:\Users\yuubi\zeta_round7\verified_base_change_correlation.json` |
| This report | `C:\Users\yuubi\zeta_round7\bc_verify_report.md` |

The independent program reads only the raw data sources
(`field_spectrum.json`, `we6_set_census.json`, `w_e6_character_table.json`,
`f2_isomorphism_classes.json`) plus the target JSON for comparison. It does not
import `base_change_correlation.py` or reuse its helper functions.

## Target hashes (stable at start and end of verification)

| File | SHA-256 |
|---|---|
| `base_change_correlation.py` | `95EA606C240C5C08042AA2DC2BDFB4755F5FB05FAF5590BF69DDCD082F55C961` |
| `output/base_change_correlation.json` | `78476DB0DBBD14ACCE2E410CD98A8E1657AF433B4BE2F9A11CAEABFBFF62A281` |
| `output/base_change_correlation.log` | `416B7C61494D0D25AC6674EFBC31B3B94E79110230E43689E648A112511217C1` |
| `output/field_spectrum.json` | `E9C923C6625D56B6C2169E9AAC232743FC024E077AC02059A3FE3B739F7E6BB0` |
| `output/we6_set_census.json` | `E0E4F04DE1173ED296AE6C3BB2902C43DF87BE72BC0F41D7A0A8D6C8403BFFED` |
| `output/w_e6_character_table.json` | `BFCAAFF2DBB9A5B6DDD71DE6A301851EDC0DD1C9B99E33ED2742EC2BDDC52EE1` |
| `output/f2_isomorphism_classes.json` | `47BDC328FA150DC18368FC81B23C55A7DF37DA1ECCC33DD7937C6611AB4D34AC` |

Note: the target `.py`/`.json` were updated once at 02:50:25–02:50:28 while the
first inspection was in progress (adding `q2_negative_cases` and the associated
check). Everything below was computed against the stable hashes above; the
current JSON indeed contains those extra fields and they were also verified.

## Bottom line

**The computation and the JSON values CONFIRM in full. One claimed fact is
partially REFUTED at the wording level: "all other correlations positive" is
false for two entries, where the correlation is exactly 0.**

- Exact sign census over all `11 d-values × 10 schemes = 110` Haar correlations:
  - **99 strictly positive**
  - **2 exactly zero: `d=9 ds36`, `d=9 tri45`** (Cov = 0 exactly)
  - **9 strictly negative** (the listed negative cases)
- The JSON itself is correct: it stores `haar_cov: "0"`, `haar_corr: 0.0`,
  `cov_negative: false` for those two cases, and `negative_correlations` lists
  only the 9 truly negative cases. Only the sentence "all other correlations are
  positive" needs to become "all others are nonnegative; two are exactly zero".
- All other claimed facts (1, 2, 4, 5, 6, 7 and the negative-value half of 3) were
  confirmed exactly/independently. Details and two further caveats follow.

---

## Independent method

1. **Character-table integrity.** Checked all 625 values are Python integers;
   row orthogonality `Σ_C |C| χ_i(C) χ_j(C) = 51840 δ_ij` for all 625 row pairs;
   column orthogonality `Σ_χ χ_i(C)^2 = |C_G(g)| = 51840/|C|`, recovering every
   class size from the character table independently and matching
   `field_spectrum.json`; checked `Σ deg^2 = 51840` and `Σ|C| = 51840`.
2. **Cycle data and power maps.** Wrote own `power_cycle_type`:
   each `L`-cycle splits into `gcd(L,d)` cycles of length `L/gcd(L,d)`.
   `π_S(C^d)` was computed as the number of 1-cycles after powering the census
   cycle type; cross-checked against `Σ_{m|d} m c_m(C)` for all 25 classes ×
   10 schemes × 11 values of d = **2750/2750 agreements**. Also verified the
   census cycle types against the character-table decompositions (their `row`
   field is 0-based; row 1 is the trivial character) for all 10 schemes and all
   25 classes.
3. **Fixed classes.** In addition to the script's 27-cycle-type comparison, used
   the class-level criterion derived from the rational character table:
   all characters are integer-valued, hence every class is rational, so
   `g^d` is conjugate to `g` whenever `gcd(d, ord(g)) = 1`; if
   `gcd(d, ord(g)) > 1`, `ord(g^d) < ord(g)` and it cannot be conjugate to `g`.
   Thus `C` is fixed iff `gcd(d, ord(C)) = 1`. The fixed sets from this
   criterion and from the 27-cycle-type comparison coincide for every d = 2..12.
4. **Moments.** Built the polynomials from scratch using
   `P_C(q)/q^4 = 1 + a u + b u^2 + c u^3 + d u^4` (`u = 1/q`), averaged with
   weights `|C|·w(C)/51840`, and compared the resulting `[u^0,…,u^4]` arrays.
   Direct evaluation used the raw sums
   `Σ_C |C| P_C(q) w(C) / Σ_C |C| P_C(q)` with exact `Fraction` arithmetic at
   all 24 q-values; also checked `Σ_C |C| P_C(q) = 51840 q^4` exactly.
5. **Haar quantities.** Computed `m1, md, A, var1, var_d, cov` as exact
   `Fraction`s from class sizes and `π_S` values; `haar_corr` was compared using
   an 80-digit `Decimal` square root (not the target script's float path).
   Also independently checked the q=2 orbit distribution equals
   `|C|P_C(2)/(51840·16)` for all 25 classes and the orbit-weighted moments.
6. **JSON audit.** Compared all 110 per-(d,scheme) records, all 220 coefficient
   arrays, the reference arrays, the negative list, `q2_negative_cases`,
   `checks`, and `mismatches`/`q2_mismatches`. All 10 checks are semantically
   true under the independent recomputation.

---

## Claim-by-claim

### 1. Class orders, exponent, integer characters — CONFIRMED

- Class orders from `field_spectrum.json` and independently from the lcm of the
  27-cycle types:
  `{1,2,3,4,5,6,8,9,10,12}`.
- Exponent = lcm of those orders = **360** (both computations).
- All 625 character-table entries are integers.
- Character table passes row and column orthogonality; recovered class sizes
  match `field_spectrum.json` exactly. (This also validates that the character
  columns are aligned with the C1..C25 labels.)

### 2. Power-map fixed classes — CONFIRMED

Fixed classes iff `gcd(d,30)=1` for d=2..12, and the counts match exactly:

| d | gcd(d,30) | fixed classes | non-fixed count |
|---:|---:|---:|---:|
| 2 | 2 | 6 | 19 |
| 3 | 3 | 12 | 13 |
| 4 | 2 | 6 | 19 |
| 5 | 5 | 23 | 2 |
| 6 | 6 | 2 | 23 |
| 7 | 1 | 25 | 0 |
| 8 | 2 | 6 | 19 |
| 9 | 3 | 12 | 13 |
| 10 | 10 | 5 | 20 |
| 11 | 1 | 25 | 0 |
| 12 | 6 | 2 | 23 |

- `d=5` non-fixed classes are exactly **C15 (order 5), C25 (order 10)**.
- The fixed sets from the order criterion and from 27-cycle-type equality agree
  exactly for all d.

**Caveat on the script's test (result unaffected):** the 27-line cycle type is
*not* a complete class invariant. There are four duplicate-cycle-type groups:
`{C3,C17}`, `{C5,C19}`, `{C9,C11}`, `{C10,C12,C23}`. Therefore equality of
`cycle_type_27` is not by itself a valid class-equality test in general. For
d=2..12 the fixed-class set still coincides exactly with the rigorous
`gcd(d,ord(C))=1` criterion above, so all reported fixed counts are correct.
For the K item, state the fixed-class fact via `gcd(d,ord(C))` (or via rational
classes) rather than presenting 27-cycle-type equality as the proof.

### 3. Haar correlations and sign census — CONFIRMED except "all other positive"

All 110 `haar_corr` values, 110 `haar_cov`/`haar_cross`/`haar_mean_d` strings
match the independent recomputation; the maximum float difference was
`5.55e-17` (the target stores floats for `haar_corr`).

The nine **negative** cases match the claimed list and values (full precision):

| d | scheme | Cov | A | m1 | md | corr |
|---:|---|---:|---:|---:|---:|---:|
| 5 | tri45 | −4 | 3 | 1 | 7 | −0.211406569032676 |
| 5 | int135 | −11 | 8 | 1 | 19 | −0.10167765666389865 |
| 5 | pairs351 | −18 | 78 | 2 | 48 | −0.032028672564772306 |
| 5 | flags135 | −11 | 8 | 1 | 19 | −0.10167765666389865 |
| 9 | lines27 | −1 | 5 | 1 | 6 | −0.08164965809277261 |
| 9 | int135 | −3 | 20 | 1 | 23 | −0.025850544834696777 |
| 9 | pairs351 | −4 | 108 | 2 | 56 | −0.006570066831552475 |
| 9 | flags135 | −3 | 20 | 1 | 23 | −0.025850544834696777 |
| 10 | tri45 | −3 | 9 | 1 | 12 | −0.12107014684068926 |

**Refuted wording: "all other correlations positive".** There are exactly two
additional zero cases:

| d | scheme | Cov | A | m1 | md | var1 | var_d | corr |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 9 | ds36 | **0** | 8 | 1 | 8 | 2 | 133 | **0.0** |
| 9 | tri45 | **0** | 9 | 1 | 9 | 2 | 207 | **0.0** |

For these two, `Cov = A − m1·md = 0` exactly, so `corr = 0` exactly. Both
variances are positive, so the correlation is well-defined as zero.
The JSON already reports these correctly; no JSON value is wrong.

Corrected sign census: **99 positive, 2 zero, 9 negative** out of 110.

- `d=7` and `d=11`: **confirmed exactly 1 for all 10 schemes**. In exact
  rationals, for every scheme `md=m1`, `A=E[π²]`, `var1=var_d`, and
  `Cov=var1`; hence `Cov² = var1·var_d` and `corr=+1` identically, not merely
  numerically. For 9 schemes `m1=md=1`; for **pairs351** `m1=md=2`, and the
  exact identities still give correlation exactly 1.
- The other 99 entries are indeed positive, as claimed; only the two zeros
  above contradict the universal positivity sentence.

Full 6-decimal table is in the Appendix; full precision is in
`bc_verify_details.json`.

### 4. d=5 structure — CONFIRMED

- Only non-fixed classes at d=5 are **C15, C25** (orders 5 and 10).
- `π_S(C15)=π_S(C25)=0` for `tri45`, `int135`, `flags135`.
- For those three schemes the polynomial `cross_coeffs` equals the d=1 second
  moment array (`second_moment_reference`), and HAAR `A_5 = E_Haar[π_S²]`.
- The negative covariance is indeed caused by the lag-5 mean exceeding the
  lag-1 mean and the second moment:

| scheme | M_5(q) (u=1/q) | M_1(q) | Haar A=E[π²] | Haar md | Haar var1 | Haar var_d | Cov | corr |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| tri45 | 7 + 3u² | 1 | 3 | 7 | 2 | 179 | −4 | −0.211406569032676 |
| int135 | 19 + 9u² | 1 | 8 | 19 | 7 | 1672 | −11 | −0.10167765666389865 |
| flags135 | 19 + 9u² | 1 | 8 | 19 | 7 | 1672 | −11 | −0.10167765666389865 |

Thus `M_5(S) > M_1(S)=1` holds pointwise for these three schemes, and
`md > A` gives negative covariance. For `pairs351` at d=5, `m1=2`, `md=48`,
`A=78`, `Cov=−18`; it is negative for a different reason and is correctly
included in the negative list.

### 5. Coefficients, 24 q-values, q=2 orbit weights — CONFIRMED

- All **220** coefficient arrays (`11 d × 10 schemes × {mean_d, cross}`) are
  exactly equal to the independently constructed `[u^0,…,u^4]` arrays (strings
  compared through `Fraction`). No mismatch.
- At all 24 q-values and all 110 (d,scheme) combinations, the direct weighted
  sums match both our coefficient arrays and the JSON coefficient arrays:
  **5280/5280** direct comparisons (mean and cross) exact.
- Denominator identity `Σ_C |C| P_C(q) = 51840 q^4` holds for all 24 q values
  (264/264 evaluations).
- q=2 orbit-weighted moments: **220/220** match the direct class-weighted value
  and the JSON coefficients. The orbit class distribution equals
  `|C| P_C(2)/(51840·16)` for all 25 classes; `n_forms=322560` equals the sum of
  orbit sizes; `Σ|C|P_C(2)=829440=51840·16`.
- JSON `mismatches=[]` and `q2_mismatches=[]` are therefore accurate.

### 6. d=2 mean coefficient examples — CONFIRMED

| scheme | independently computed `mean_d_coeffs` [u⁰,u¹,u²,u³,u⁴] |
|---|---|
| lines27 | `[3, -1, -1, 2, -1]` |
| sixers72 | `[5, -4, -3, 4, -1]` |
| int135 | `[6, -5, -5, 10, -2]` |
| tri45 | `[3, -2, -2, 2, -1]` |

These match the JSON and the claimed arrays exactly. (These are coefficients of
`M_d(q)` after dividing by `q^4`, i.e. in `u=1/q`; they are *not* coefficients in
ascending powers of q.)

### 7. `checks`, mismatches — CONFIRMED

- `mismatches=[]`, `q2_mismatches=[]`.
- All 10 current `checks` entries are `true`, and each is independently
  semantically true:
  `all_character_values_integers`, `exponent_is_360`,
  `gcd_d_30_1_iff_all_classes_fixed`, `d7_d11_all_fixed_corr_1`,
  `negative_covariance_cases`, `A5_equals_second_tri_int_flags`,
  `d5_nonfixed_classes_are_C15_C25`, `all_coeff_formula_direct_24q`,
  `q2_orbit_weighted_matches`, and the added
  `q2_covariance_negative_for_all_Haar_negative_cases`.
- The added `q2_negative_cases` block matches the independent q=2 computation
  for all 9 Haar-negative cases (mean_1, mean_d, cross, cov, corr, sign).
- **Minor check-quality note:** the script's check named
  `d5_nonfixed_classes_are_C15_C25` only tests `pmap_fixed_count(5)==23`; it does
  not test the labels. Our independent computation does verify the labels are
  exactly C15 and C25, so the fact is true, but the check implementation is
  weaker than its name. Similarly, `negative_covariance_cases` compares against
  a hard-coded expected list; we independently derived the list from the data.

---

## Other observations / caveats for the K item

1. **Two zero correlations.** Replace "all other (d=2..12, 10 schemes)
   correlations positive" by "nonnegative, with exactly two zeros at
   `(d=9, ds36)` and `(d=9, tri45)`; the other 99 are positive." The JSON itself
   needs no change.
2. **`pairs351` has Haar mean 2, not 1.** `m1 = (1/51840)Σ|C|π_S(C)` equals 1
   for nine schemes and 2 for `pairs351` (consistent with its `mean_reference`
   leading coefficient 2). Statements such as "M_1(S)=1" are true only for the
   schemes where stated (notably `tri45`, `int135`, `flags135` in claim 4); do
   not globalize them. d=7/11 correlation remains exactly 1 despite
   `m1=md=2` for `pairs351`.
3. **27-cycle-type non-separation.** See the caveat under claim 2. The reported
   fixed counts are still correct, but the proof/check should use
   `gcd(d,ord(C))=1`.
4. **q=2 sign census is broader.** For completeness, at q=2 covariance is
   negative for **17** (d,scheme) pairs (the 9 Haar-negative ones plus 8
   others). The JSON's `q2_negative_cases` intentionally records only the 9
   Haar-negative cases, and its check only asserts those 9 are negative. No
   overclaim is present, but do not state that q=2 negatives equal the Haar
   negative list.
5. **`exact` correlations are comparisons at float precision.** `haar_corr` in
   the JSON is a double; all 110 match an 80-digit evaluation of the exact
   rational `Cov/sqrt(var1·var_d)` to within `5.55e-17`. Exact sign/covariance
   claims are supported by exact `Fraction` arithmetic.

---

## Appendix: full independently computed Haar correlation table

All values below are rounded to 6 decimals from our independent exact
computation; nonnegative sign and exact zeros match the JSON. (Full precision
in `bc_verify_details.json`.)

| d | lines27 | ds36 | tri45 | sixers72 | int135 | skew216 | pairs351 | flags135 | sixerline432 | dsline432 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | +0.648886 | +0.680414 | +0.697486 | +0.500000 | +0.647946 | +0.584166 | +0.650449 | +0.647946 | +0.346050 | +0.346050 |
| 3 | +0.308607 | +0.464991 | +0.412568 | +0.541002 | +0.237729 | +0.320800 | +0.285699 | +0.237729 | +0.324632 | +0.324632 |
| 4 | +0.564076 | +0.429198 | +0.445566 | +0.363434 | +0.495040 | +0.347189 | +0.439481 | +0.495040 | +0.208313 | +0.208313 |
| 5 | +0.248282 | +0.128037 | −0.211407 | +0.180334 | −0.101678 | +0.045910 | −0.032029 | −0.101678 | +0.085920 | +0.085920 |
| 6 | +0.130189 | +0.426162 | +0.494186 | +0.322078 | +0.219359 | +0.206880 | +0.226471 | +0.219359 | +0.122102 | +0.122102 |
| 7 | +1.000000 | +1.000000 | +1.000000 | +1.000000 | +1.000000 | +1.000000 | +1.000000 | +1.000000 | +1.000000 | +1.000000 |
| 8 | +0.448129 | +0.190693 | +0.345134 | +0.134840 | +0.381843 | +0.172935 | +0.287457 | +0.381843 | +0.103761 | +0.103761 |
| 9 | −0.081650 | **0.000000** | **0.000000** | +0.083697 | −0.025851 | +0.023375 | −0.006570 | −0.025851 | +0.067066 | +0.067066 |
| 10 | +0.270914 | +0.253185 | −0.121070 | +0.176777 | +0.027983 | +0.191079 | +0.120445 | +0.027983 | +0.111812 | +0.111812 |
| 11 | +1.000000 | +1.000000 | +1.000000 | +1.000000 | +1.000000 | +1.000000 | +1.000000 | +1.000000 | +1.000000 | +1.000000 |
| 12 | +0.169300 | +0.304061 | +0.466673 | +0.241092 | +0.244339 | +0.159045 | +0.209056 | +0.244339 | +0.095427 | +0.095427 |

---

## Final verdict

**CONFIRM the numerical computation and `output/base_change_correlation.json`
against the raw data, with one claim-level correction and two caveats.**

- All coefficient arrays, direct 24-q evaluations, q=2 orbit-weighted moments,
  negative cases, d=5 structure, fixed counts/orders/integrality, and all 10
  `checks` are confirmed independently.
- The only factual discrepancy in the stated claim set is the universal
  positivity sentence: `d=9 ds36` and `d=9 tri45` have Haar covariance and
  correlation exactly **0**. Corrected census: **99 positive, 2 zero, 9
  negative**.
- The JSON is correct as written (`0`/`0.0`/`cov_negative:false`), so no JSON
  regeneration is required for this finding; the K text should state the two
  zero exceptions.
- Remember `pairs351` has Haar mean 2 (not 1) and that 27-cycle types have
  duplicate classes; neither invalidates any reported value.
