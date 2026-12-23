# Independent zeta-function / Weil-polynomial check

I am an **opencode subagent**, running the model **deepseek-v4.1-flash-free**. This was an independent read-only recomputation from the existing experiment outputs. Existing files, K items, and git state were not modified; no git add/commit/push was run. Created files are only `zeta_weil_independent_ds.py`, `output/zeta_weil_independent_ds.json`, `output/zeta_weil_independent_ds.log`, and this answer.

## 1. Result summary

- **All 31 checks pass; 0 failed checks.**
- Reflection character row: zero-based row index **3**, degree 6, uniquely satisfying `chi(C) = trace(C) - 1` for all 25 classes.
- For all 25 classes:
  - `chi_C(x)` has integer coefficients, degree 6, and factors completely into cyclotomic polynomials over `Q`.
  - `L_C(u) = (1-u) * det(1-u g | E6) = (1-u) u^6 chi_C(1/u)` has integer coefficients, degree 7, `L_C(0)=1`.
  - Self-reciprocity `L_C(u) = -det(g) u^7 L_C(1/u)` holds coefficient-by-coefficient.
  - All cyclotomic orders equal the element orders in `field_spectrum.json`.
- **`n_distinct_L = 25`**: all 25 degree-7 polynomials `L_C` are pairwise distinct.
- Tower verification:
  - **69 fields** checked (`d = 1..64, 72, 90, 120, 180, 360`) x **36 reps** = **2484 rows**.
  - 68 fields (2448 rows) have stored raw `n_points` (d=2..64 and 5 extra gcd fields); the 36 q=2 rows use `f2_class_keys.txt` `t_1` and `N_2 = 5 + 2 t_1`.
  - Point-count mismatches: **0 / 2484**; target class-label mismatches: **0 / 2484**; zeta-derived current-field mismatches: **0 / 2484**; stored extra-field `t` mismatches: **0**.
  - Fixed-F2 zeta check `P(T) = L_C(2T)` reproduced `#X(F_{2^n})` for all 36 reps and `n=1..6`: **216 / 216** checks, **0** mismatches.
- Point-count-only reconstruction of `chi_C` from `t_1..t_6` (q=2,4,8,16,32,64) for all 36 reps: **0 / 36** mismatches; all divisions for `t_d` exact.
- Separation:
  - All 25 classes: minimum `k = 4`. At `k=3`, exactly one pair collides: **C5 and C20**.
  - 18 classes represented at F2: minimum `k = 3`. At `k=2` three pairs collide: **C13/C25, C14/C23, C21/C7**.
- Isospectral groups on the 36 F2 reps: **18 groups**, multiplicity histogram **`{1: 7, 2: 8, 3: 1, 4: 1, 6: 1}`**, exactly matching the known q=2 twist-count distribution and `f2_isomorphism_classes.per_class[*].n_iso`.
- All-27-lines check: `order(C) | d` predicts `n_27_line_orbits` in `tower_summary.json` (64 fields) and the 5 extra fields with **0** count mismatches; row-level `n_lines == 27` matches for all 68 fields x 36 reps = **2448** rows, **0** mismatches. `tower_summary.t_values` and `n_frobenius_classes` also have **0** mismatches.
- Extra form-count check: all **225** counts (9 q-values x 25 classes) are integers; every total equals `|PGL4(F_q)| q^4`. At q=2, all per-class counts match `f2_isomorphism_classes` `smooth_counts` and the sums of orbit sizes for the isospectral groups (**0** mismatches).

## 2. Table of 25 classes: polynomials and cyclotomic profiles

Coefficient lists are descending powers. `chi` is the degree-6 characteristic polynomial of `g` on `E6`; `L` is degree 7. In the profile column, `d^m` means `Phi_d(u)^m`; the scalar in `L_C = (-det g) * prod Phi_d(u)^m` is `+1` for det `-1` and `-1` for det `+1` (`det(g)=+1` for C1-C15, `-1` for C16-C25).

| Class | ord | det | chi coeffs (descending) | L coeffs (descending) | cyclo profile of L_C |
|---|---:|---:|---|---|---|
| C1 | 1 | 1 | `[1, -6, 15, -20, 15, -6, 1]` | `[-1, 7, -21, 35, -35, 21, -7, 1]` | `1^7` |
| C2 | 2 | 1 | `[1, -2, -1, 4, -1, -2, 1]` | `[-1, 3, -1, -5, 5, 1, -3, 1]` | `1^5 2^2` |
| C3 | 2 | 1 | `[1, 2, -1, -4, -1, 2, 1]` | `[-1, -1, 3, 3, -3, -3, 1, 1]` | `1^3 2^4` |
| C4 | 4 | 1 | `[1, -2, 3, -4, 3, -2, 1]` | `[-1, 3, -5, 7, -7, 5, -3, 1]` | `1^3 4^2` |
| C5 | 4 | 1 | `[1, 0, -1, 0, -1, 0, 1]` | `[-1, 1, 1, -1, 1, -1, -1, 1]` | `1^3 2^2 4` |
| C6 | 3 | 1 | `[1, -3, 3, -2, 3, -3, 1]` | `[-1, 4, -6, 5, -5, 6, -4, 1]` | `1^5 3` |
| C7 | 6 | 1 | `[1, -1, -1, 2, -1, -1, 1]` | `[-1, 2, 0, -3, 3, 0, -2, 1]` | `1^3 2^2 6` |
| C8 | 6 | 1 | `[1, 1, -1, -2, -1, 1, 1]` | `[-1, 0, 2, 1, -1, -2, 0, 1]` | `1^3 2^2 3` |
| C9 | 3 | 1 | `[1, 0, 0, -2, 0, 0, 1]` | `[-1, 1, 0, 2, -2, 0, -1, 1]` | `1^3 3^2` |
| C10 | 6 | 1 | `[1, 2, 2, 2, 2, 2, 1]` | `[-1, -1, 0, 0, 0, 0, 1, 1]` | `1 2^2 3 6` |
| C11 | 3 | 1 | `[1, 3, 6, 7, 6, 3, 1]` | `[-1, -2, -3, -1, 1, 3, 2, 1]` | `1 3^3` |
| C12 | 6 | 1 | `[1, -1, 2, -1, 2, -1, 1]` | `[-1, 2, -3, 3, -3, 3, -2, 1]` | `1 3 6^2` |
| C13 | 12 | 1 | `[1, 1, 0, -1, 0, 1, 1]` | `[-1, 0, 1, 1, -1, -1, 0, 1]` | `1 3 12` |
| C14 | 9 | 1 | `[1, 0, 0, 1, 0, 0, 1]` | `[-1, 1, 0, -1, 1, 0, -1, 1]` | `1 9` |
| C15 | 5 | 1 | `[1, -1, 0, 0, 0, -1, 1]` | `[-1, 2, -1, 0, 0, 1, -2, 1]` | `1^3 5` |
| C16 | 2 | -1 | `[1, -4, 5, 0, -5, 4, -1]` | `[1, -5, 9, -5, -5, 9, -5, 1]` | `1^6 2` |
| C17 | 2 | -1 | `[1, 0, -3, 0, 3, 0, -1]` | `[1, -1, -3, 3, 3, -3, -1, 1]` | `1^4 2^3` |
| C18 | 4 | -1 | `[1, -2, 1, 0, -1, 2, -1]` | `[1, -3, 3, -1, -1, 3, -3, 1]` | `1^4 2 4` |
| C19 | 4 | -1 | `[1, 2, 1, 0, -1, -2, -1]` | `[1, 1, -1, -1, -1, -1, 1, 1]` | `1^2 2^3 4` |
| C20 | 8 | -1 | `[1, 0, -1, 0, 1, 0, -1]` | `[1, -1, -1, 1, 1, -1, -1, 1]` | `1^2 2 8` |
| C21 | 6 | -1 | `[1, -1, -1, 0, 1, 1, -1]` | `[1, -2, 0, 1, 1, 0, -2, 1]` | `1^4 2 3` |
| C22 | 6 | -1 | `[1, 2, 2, 0, -2, -2, -1]` | `[1, 1, 0, -2, -2, 0, 1, 1]` | `1^2 2 3^2` |
| C23 | 6 | -1 | `[1, 0, 0, 0, 0, 0, -1]` | `[1, -1, 0, 0, 0, 0, -1, 1]` | `1^2 2 3 6` |
| C24 | 12 | -1 | `[1, -1, 1, 0, -1, 1, -1]` | `[1, -2, 2, -1, -1, 2, -2, 1]` | `1^2 2 4 6` |
| C25 | 10 | -1 | `[1, 1, 0, 0, 0, -1, -1]` | `[1, 0, -1, 0, 0, -1, 0, 1]` | `1^2 2 5` |

## 3. Isospectral groups and histogram

All 25 `L_C` are distinct, so on the 36 F2 reps the isospectral groups coincide with Frobenius-class groups.

**Multiplicity histogram:** `{1: 7, 2: 8, 3: 1, 4: 1, 6: 1}` (18 groups, 36 reps), matching both the known twist-count distribution and `f2_isomorphism_classes` `n_iso` counts.

Explicit groups (rep ids):

- size 1 (7): C6 `[66912]`, C11 `[67195]`, C12 `[67194]`, C16 `[66880]`, C17 `[66881]`, C19 `[66891]`, C21 `[69968]`
- size 2 (8): C8 `[66921, 68125]`, C14 `[70193, 72226]`, C15 `[69936, 73248]`, C18 `[66882, 67920]`, C22 `[67144, 68173]`, C23 `[67145, 68169]`, C24 `[69969, 70179]`, C25 `[70162, 73250]`
- size 3 (1): C7 `[66913, 66920, 68121]`
- size 4 (1): C13 `[67176, 68185, 68189, 70178]`
- size 6 (1): C20 `[66904, 67928, 68105, 68109, 70192, 78091]`

## 4. Extra F_q-form counts (Part E)

Using `P_C(q) = q^4 + a q^3 + b q^2 + c q + d` from `field_spectrum.json`, and `|PGL4(F_q)| = q^6(q^2-1)(q^3-1)(q^4-1)`:

| q | total forms = sum_C `|PGL4|*|C|*P_C(q)/51840` | all 25 counts integral? |
|---:|---:|---|
| 2 | 322560 | yes |
| 3 | 982575360 | yes |
| 4 | 252680601600 | yes |
| 5 | 18135000000000 | yes |
| 7 | 11129072850201600 | yes |
| 8 | 141551744361431040 | yes |
| 16 | 75243192996725784576000 | yes |
| 32 | 39574150144789927546375372800 | yes |
| 64 | 20764036385285609829097219188326400 | yes |

Every total equals `|PGL4(F_q)| q^4`; the sum identity `sum_C |C| P_C(q) = 51840 q^4` holds for all 9 q-values. At q=2, per-class form counts match `f2_isomorphism_classes` `smooth_counts` (total 322560) and equal the sum of the F2 orbit sizes in each isospectral group, with 0 mismatches. `P_C(q)` also matches stored `P_at_2/3/4/5` for all classes.

## 5. Notable findings, caveats, and limitations

- **No failed check or contradictory stored value was found.** All cyclotomic, point-count, zeta-function, class-power, line-orbit, and form-count checks agree.
- **q=2 raw point-count limitation:** there is no per-rep `n_points` file at q=2 in `output/`. The q=2 rows were therefore built from `f2_class_keys.txt` (`t_1`) using `N_2 = 5 + 2 t_1`; all 25 class-key rows agree with the character-table prediction. The remaining 2448 rows use stored raw point counts.
- **Part E counts total forms, not isomorphism classes.** The formula `|PGL4(F_q)| |C| P_C(q) / 51840` gives the number of smooth F_q-forms (sum of PGL4 orbit sizes), not the number of F_q-isomorphism classes. At q=2 it matches `smooth_counts` and sum-of-orbit-sizes, but not the number of orbits: for example C11 has 840 smooth forms and 1 F2-isomorphism class. The isospectral group-cardinality histogram `{1:7, 2:8, 3:1, 4:1, 6:1}` matches the separate twist-count data.
- **Collision wording:** for all 25 classes, `k=3` is the last non-separating prefix and has the unique colliding pair **C5/C20**; `k=4` separates all 25. Literally at the smallest non-separating `k=1`, there are multiple collision groups; all groups by k are recorded in the JSON. For the 18 F2 classes, `k=2` has three pairs and `k=3` separates.
- **Caveat on Part A L factoring:** the cyclotomic profile reported for `L_C` includes the extra factor from `1-u`; the `chi_C` profile is the same profile with the `Phi_1` multiplicity reduced by one. All scalar factors are accounted for (`L_C` scalar `-det(g)`).
