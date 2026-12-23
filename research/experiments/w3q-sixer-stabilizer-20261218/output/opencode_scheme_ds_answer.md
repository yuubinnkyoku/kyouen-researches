# Independent check of W(E6) scheme zeta functions

Model: `deepseek-v4.1-flash-free`  
Date: 2026-12-24  
Output directory: `C:\Users\yuubi\zeta_round2\` (repo read-only; no repo files modified)

## Verdict

All numbered claims recomputed from the 27-line permutation representation are **confirmed**.
No discrepancies were found against `output/scheme_zeta_functions.json`.

## Independent computation

- Rebuilt the 72 sixers directly as 6-subsets of pairwise skew lines, and the 45 tritangent
  planes directly as 3-subsets of pairwise intersecting lines (also checked equality with
  the helper modules and with the `h - l_i - l_j` formulation).
- Enumerated all **51840** elements of `W(E6)` via `e6.enumerate_group(e6.generators())`.
- For every element computed trace, order, and cycle types on 27 lines / 72 sixers /
  45 tritangent planes; aggregated into 25 classes keyed by `(order, trace, 27-cycle type)`.
- Class sizes sum to **51840**, all 25 sizes and orders match `field_spectrum.json`,
  and the orders computed from the 72- and 45-point actions agree with the 27-line order.
- Sum over all group elements of fixed points is **51840** for each of the three schemes.

### 1. Class mapping
All 25 local labels `C1..C25` map bijectively to the 25 computed classes; key uniqueness and
size matching were asserted. No class-label collision or missing class.

### 2. Character decompositions
Using zero-based row indices of `w_e6_character_table.json` (verified row-orthonormal on the
25 classes with these sizes):

- `pi_27 = 1 + chi6 + chi20`:
  rows `1` (deg 1), `3` (deg 6), `11` (deg 20); multiplicities all 1;
  degree sum **27**, norm squared **3**.
- `pi_72 = 1 + chi6 + chi15' + chi20 + chi30`:
  rows `1` (deg 1), `3` (deg 6), `8` (deg 15), `11` (deg 20), `15` (deg 30);
  multiplicities all 1; degree sum **72**, norm squared **5**.
- `pi_45 = 1 + chi20 + chi24`:
  rows `1` (deg 1), `11` (deg 20), `13` (deg 24); multiplicities all 1;
  degree sum **45**, norm squared **3**.

All multiplicities are exact integers, nonnegative, and reconstruct the character values on
all 25 classes. The claim `pi_45 = 1 + chi20 + chi24` is **confirmed** (row 1 deg 1,
row 11 deg 20, row 13 deg 24).

Row indices by degree for reference: degree 20 rows = `[9, 10, 11]`, degree 24 rows = `[12, 13]`.

### 3. Separation and collisions
Distinct cycle types across the 25 classes:

- 27 lines: **20**
- 72 sixers: **25** (all classes separated)
- 45 tritangent planes: **24**
- combined `(27,72,45)`: **25** (no combined collision)
- pairwise: 27+72 = 25, 27+45 = 25, 72+45 = 25.

Collisions:

- **27-line collisions:**
  - `[C10, C12, C23]`: cycle type `[6^4, 3]`
  - `[C11, C9]`: cycle type `[3^9]`
  - `[C17, C3]`: cycle type `[2^12, 1^3]`
  - `[C19, C5]`: cycle type `[4^5, 2^3, 1]`
- **72-sixer collisions:** none.
- **45-tritangent collision:** `[C18, C19]`, cycle type `[4^10, 2, 1^3]`.

Each 27-line collision is split by the 72-sixer cycle types alone and also by the
45-tritangent cycle types alone:
`[C10,C12,C23]` → 3 distinct types for 72 and for 45;
`[C11,C9]`, `[C17,C3]`, `[C19,C5]` → 2 distinct types each for 72 and for 45.

### 4. Zeta functions
For every class `C` and every `n = 1..order(C)`, and for each of the three schemes,
computed `sum_{m|n} m c_m` from the cycle multiplicities and compared with the character
value `pi_S(g^n)`, where `g^n` was obtained by direct permutation multiplication and mapped
to its class:

- **(class, n, scheme) checks: 396** (= 132 class-n pairs × 3 schemes: 132 each for 27, 72, 45)
- **Mismatches: 0** (0 for each scheme separately).

Also expanded `prod_m (1 - T^m)^(-c_m)` as a formal power series through `T^order` and checked
`n a_n = sum_{k=1}^n F_k a_{n-k}` with `F_k = sum_{m|k} m c_m`: **396 checks, 0 mismatches**.
Reconstructed fixed counts match stored `sixer_fixed_counts.json` and
`tritangent_fixed_counts.json` on all 25 rows.

## Comparison with `output/scheme_zeta_functions.json`

After finishing the independent computation, compared all 25 rows field by field:
size, order, trace, 27/72/45 cycle types, orbit counts (`c_m`), fixed points, number of
orbits, and cyclotomic exponents `e_d = sum_{m: d|m} c_m`; plus character decompositions,
all collision lists, refinement claims, distinct counts, pairwise distinct counts, and
top-level checks. **489 field checks, 0 issues; all 12 reference top-level checks confirmed.**
Reference `extension_character_checks.n_checked = 132` matches our 132 class-n pairs
(our 396 includes the three schemes).

No discrepancy was found.

## Caveats / scope

- The 27-line representation, group generators/enumeration, and trace oracle were taken from
  the existing read-only helper `e6.py`; the sixer and tritangent sets, cycle-type code,
  actions on 72/45 objects, character decomposition, collision analysis, and zeta checks were
  implemented independently in `scheme_independent_ds.py`.
- The irreducible character table and `field_spectrum.json` class labels were read from the
  repository outputs rather than re-derived from representation theory; the character table
  was independently checked for row orthonormality against the 25 computed class sizes, and
  all decompositions were recomputed from fixed-point values.
- Files written (all outside the repo): `scheme_independent_ds.py`,
  `scheme_independent_ds.json`, `scheme_independent_ds.log`, `compare_ds.py`,
  `compare_ds.log`, `run_stdout_ds.log`, and this report.
