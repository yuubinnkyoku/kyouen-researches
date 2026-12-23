# Round-3 independent verification (2026-12-24)

**Model:** `deepseek-v4.1-flash-free`

**Scope:** read-only verification of the repository experiment
`research/experiments/w3q-sixer-stabilizer-20261218` (observed HEAD
`ce76294c38`; corrected round-318 files in commit `943b259d33`). I wrote only
under `C:\Users\yuubi\zeta_round3\`:
`round3_independent_ds.py`, `round3_independent_ds.json`, this file, and logs.
No repository file was modified.

Main command:

```sh
cd research/experiments/w3q-sixer-stabilizer-20261218
uv run --locked python "C:\Users\yuubi\zeta_round3\round3_independent_ds.py" full
```

The JSON result has `all_numeric_tables_match = true` and
`all_checks_pass = false` because of **one** incorrect boolean in
`weyl_root_separation.json` (detailed in §B4).

---

## A. `config_point_statistics.py` / `output/config_point_statistics.json`

### A1. Independent recomputation

Inputs read directly:
`field_spectrum.json`, `scheme_zeta_functions.json`,
`root_double_six_zeta.json`, `f2_isomorphism_classes.json`, and
`config_point_statistics.json` (only for comparison).

I recomputed `pi_S(C)` as the number of 1-cycles in the primary cycle-type
rows:

| scheme | primary cycle-type source |
|---|---|
| `lines27` | `field_spectrum.json` `cycle_type_27` |
| `doublesix36` | `root_double_six_zeta.json` `cycle_type_36_doublesix` |
| `tritangent45` | `scheme_zeta_functions.json` `cycle_type_45` |
| `sixers72` | `scheme_zeta_functions.json` `cycle_type_72` |

All four agree with the stored `fixed_*` fields and with the `pi_values` in
`config_point_statistics.json` for all 25 classes. I also checked: 25
classes; class sizes sum to 51840; class sizes and traces agree across
`field_spectrum.json`, `scheme_zeta_functions.json`, and
`root_double_six_zeta.json`; `t1 == trace`; and the class-polynomial mass
identity `sum_C |C| P_C(q) = 51840 q^4` holds coefficientwise (and at every
tested `q`).

Writing `u = q^-1`, every moment is computed exactly from
`sum_C |C| P_C(q) w_C / (51840 q^4)` with `P_C(q) = q^4 + a_C q^3 + b_C q^2 + c_C q + d_C`.

### A2. Verified coefficient arrays

All arrays below are my independent values and match both the brief and
`output/config_point_statistics.json` exactly.

| scheme | E[X] coeffs (q^0,...,q^-4) | E[X^2] coeffs | E[tX] coeffs | Var(X) coeffs (q^0,...,q^-8) |
|---|---|---|---|---|
| lines27 | `[1,0,0,0,0]` | `[3,-1,1,-2,3]` | `[2,0,0,-1,1]` | `[2,-1,1,-2,3,0,0,0,0]` |
| doublesix36 | `[1,-1,0,0,0]` | `[3,-6,4,-1,1]` | `[1,-1,0,0,2]` | `[2,-4,3,-1,1,0,0,0,0]` |
| tritangent45 | `[1,0,0,0,0]` | `[3,-2,4,-4,1]` | `[1,0,0,-1,2]` | `[2,-2,4,-4,1,0,0,0,0]` |
| sixers72 | `[1,-1,0,0,1]` | `[5,-10,11,-16,23]` | `[2,-2,1,-1,3]` | `[4,-8,10,-16,21,2,0,0,-1]` |

Closed-form means therefore confirmed:
`lines = 1`, `tritangent = 1`, `doublesix = 1 - q^-1`,
`sixers = 1 - q^-1 + q^-4`.

`E[t]` is identically 1: coefficients `[1,0,0,0,0]`. Covariance arrays
(`E[tX] - E[t]E[X]`, degree still ≤ 4 here because `E[t]=1`) are
`lines [1,0,0,-1,1]`, `doublesix [0,0,0,0,2]`,
`tritangent [0,0,0,-1,2]`, `sixers [1,-1,1,-1,2]`; these match the
`covariance_trace_coeffs` in the JSON.

### A3. Checks

- **Direct evaluation at 24 q values:** I evaluated the direct rational sums
  and compared with the coefficient polynomials at all 24 claimed `q` values
  (and additional `q` values) for mean, second moment, trace cross moment and
  variance. **0 mismatches**.
- **q = 2 orbit weighting:** using the 36 orbits in
  `f2_isomorphism_classes.json` (orbit sizes sum to `n_forms = 322560`, 36
  orbits), the orbit-size-weighted mean, second moment and trace cross moment
  at `q=2` equal the class-formula values for all four schemes. The
  unweighted 36-isomorphism-class means also match the JSON:
  `lines 16/9`, `doublesix 13/9`, `tritangent 9/4`, `sixers 11/6`.
- **Haar limits (second moment, E[tX]):**
  `lines27 (3,2)`, `doublesix36 (3,1)`, `tritangent45 (3,1)`,
  `sixers72 (5,2)`. Hence the brief's `(3,3,5,3)` and `(2,1,2,1)` are correct
  in the ordering **(lines, tritangent, sixers, doublesix)** (not the order of
  the first listed set in the brief).
- **Positivity / Cauchy–Schwarz:** for every tested `q` (the 24 claimed values
  plus the extra list in the JSON, 2 through 128), `Var(X) >= 0` and
  `Cov(t,X)^2 <= Var(t) Var(X)`. Examples at `q=2`:
  `lines Var=27/16`, `doublesix 11/16`, `tritangent 25/16`,
  `sixers 479/256`; all pass Cauchy–Schwarz. (This is a finite check, not a
  proof for all `q`; note the leading `q^-8` coefficient `-1` for sixers does
  not affect these tested positive values.)
- **Scope caveat:** I did not re-derive the geometric input `field_spectrum.json`
  or the Das coefficient character decomposition (which uses
  `w_e6_character_table.json`). The verification above is exact arithmetic from
  the primary stored rows.

---

## B. `weyl_root_separation.py` / `output/weyl_root_separation.json`

### B1. Independent enumeration and invariants

I independently enumerated:

- `W(A4) = S5` (120), `W(A5) = S6` (720) as permutations;
- `W(B_n)` (`n=4,5,6`) as all signed permutations, orders 384, 3840, 46080;
- `W(D_n)` (`n=4,5,6`) as signed permutations with sign product +1, orders
  192, 1920, 23040.

Conjugacy classes were partitioned by union-find over conjugation by Coxeter
generators (`adjacent transpositions`, plus one sign flip for B, double sign
flip for D). This yields the known class numbers
`A4 7`, `A5 11`, `B4 20`, `B5 36`, `B6 65`, `D4 13`, `D5 18`, `D6 37`,
with class sizes summing to the group order.

For each class representative I computed:

1. **Reflection charpoly** two ways and asserted equality: product of signed
   cycle factors `x^l - eps` for B/D (and
   `(prod_cycles (x^l - 1))/(x - 1)` for A), and Faddeev–LeVerrier on the
   explicit matrix.
2. **Signed root cycle type** on the full root system `Phi` (both `α` and
   `-α` are distinct).
3. **Root-line cycle type** on `Phi/{±}` (antipodal root pairs).

The two root invariants are genuinely different. The brief's claimed
"distinct root cycle type" column matches the **line** invariant, not the
signed/full-root invariant.

### B2. Independent table

`φ = |Phi|` (full roots), `L = |Phi/{±}|` (root lines). Collision sizes list
nontrivial fibre sizes.

| group | order | classes | φ | L | distinct charpoly | distinct signed | distinct line | cp collisions | signed collisions | line collisions |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| A4 | 120 | 7 | 20 | 10 | 7 | **7** | 7 | `[]` | `[]` | `[]` |
| A5 | 720 | 11 | 30 | 15 | 11 | **11** | 9 | `[]` | `[]` | `[2,2]` |
| B4 | 384 | 20 | 32 | 16 | 14 | **17** | 12 | `[3,3,2,2]` | `[2,2,2]` | `[2×8]` |
| B5 | 3840 | 36 | 50 | 25 | 24 | **32** | 18 | `[3,3,3,3,2×4]` | `[2×4]` | `[2×18]` |
| B6 | 46080 | 65 | 72 | 36 | 40 | **56** | 35 | `[5,4,3×5,2×8]` | `[2×9]` | `[4,3,2×25]` |
| D4 | 192 | 13 | 24 | 12 | 9 | **9** | 5 | `[3,3]` | `[3,3]` | `[5,3,2,2]` |
| D5 | 1920 | 18 | 40 | 20 | 16 | **18** | 14 | `[2,2]` | `[]` | `[2×4]` |
| D6 | 23040 | 37 | 60 | 30 | 28 | **32** | 13 | `[3,3,2×5]` | `[3,2,2,2]` | `[5,4×4,2×8]` |

Refinement flags from my independent computation:

- `signed_rootct_refines_charpoly` is **true in all 8 groups**.
- `charpoly_refines_signed_rootct` is true only in `A4, A5, D4` (equal
  partitions); strict refinement of charpoly by signed rootct in
  `B4, B5, B6, D5, D6`.
- `line_rootct_refines_charpoly` is true only in `A4`; false in the other 7.
- `charpoly_refines_line_rootct` is true in `A4, A5, D4`; false in
  `B4, B5, B6, D5, D6` (line and charpoly cross-cut there).

All 17 comparable summary fields in each of the 8 `groups` entries of the
current repository `output/weyl_root_separation.json` match these independent
values exactly (group names, orders, class counts, root counts, all distinct
counts, all collision lists and counts, and all four refinement flags). The
repository `checks` object (8 booleans, all true) also matches my independent
recomputation.

### B3. Comparison with the brief's Task B claim table and interpretation

The brief table's `distinct root cycle type` values `7,9,12,18,35,5,14,13`
match the **root-line** invariant exactly for all 8 groups. They do **not**
match the signed full-root invariant (`7,11,17,32,56,9,18,32`).

Consequences for the brief's interpretation:

- Under **line** root cycle type: `line` does not generally refine charpoly;
  among the 8 groups only `A4` has line separating all classes; in
  `B4,B5,B6,D5,D6` line and charpoly cross-cut; in `D4` charpoly refines line
  (and in `A5` too); `D5` line is 14<18 etc.
- Under **signed** root cycle type: signed rootct refines charpoly in all 8
  groups, and it separates all classes in `A4 (7/7)`, `A5 (11/11)`, **`D5
  (18/18)`** — not only `A4` and `E6`. It does not separate `B4, B5, B6, D4,
  D6`. So the brief's sentence "only A4 and E6 have both separating" is false
  for signed roots (A5 and D5 also separate); for line roots E6 is not
  separating (24<25).

### B4. E6 reference and the one repository discrepancy

From the primary E6 files:

- 25 classes (`field_spectrum`, `scheme_zeta_functions`,
  `zeta_weil_polynomials`, `root_double_six_zeta` all have 25 entries);
- 25 distinct `chi_coeffs` / `L_coeffs` (repository `n_distinct_L = 25`);
- 25 distinct cycle types on the 72 signed roots
  (`cycle_type_72_roots`) and on the 72 sixers (`cycle_type_72_sixers`,
  `scheme` `cycle_type_72`);
- **24** distinct cycle types on the 36 antipodal root pairs
  (`cycle_type_36_rootpairs`, and also `cycle_type_36_doublesix`); the unique
  collision is `C5` and `C18`, whose `chi_coeffs` are distinct, so charpoly
  separates them.

Thus the correct E6 refinement facts are:

- signed rootct 25, charpoly 25 → both separate, each refines the other;
- line rootct 24, charpoly 25 → `line_rootct_refines_charpoly = false`
  (C5/C18 share line type but have distinct charpoly), and
  **`charpoly_refines_line_rootct = true`** (all 25 charpolys distinct on 25
  classes).

**Discrepancy in `output/weyl_root_separation.json`:** `E6_reference` stores
`"charpoly_refines_line_rootct": false`. This is wrong; it must be `true`.
All other E6 reference fields (25/25 counts, 24 line, flags
`charpoly_refines_signed_rootct=true`, `signed_rootct_refines_charpoly=true`,
`line_rootct_refines_charpoly=false`, `both_separate_signed=true`) match my
independent check. The repository `checks` do not test this E6 flag, so they
still all report true.

### B5. D4 / Carter Lemma 27 optional check

My independent D4 computation has 13 classes, 9 charpoly types with collision
sizes `[3,3]`, and 9 signed root types with the same `[3,3]` partition;
line root types are 5 with collision sizes `[5,3,2,2]`.

The `x^4 - 1 = (x-1)(x+1)(x^2+1)` charpoly collision consists of **three
order-4 classes of size 24 each**:

- one class of signed cycle type `(1,+)(1,-)(2,-)` (product of cycle signs
  `+1`), size 24;
- two `W(D4)-split` classes of signed cycle type `(4,+)` (the 48 positive
  4-cycles split into two classes of size 24).

All three share signed full-root cycle type `[4,4,4,4,4,2,2]` and line cycle
type `[4,4,2,2]`, so even signed root fixed-point counts do not distinguish
them. This is consistent with the reported Carter Lemma 27 statement "three
A3-type classes in W(D4) sharing a charpoly" (checked as structural
consistency; I did not re-derive Carter's classification from the paper).

The other D4 charpoly collision, `(x^2-1)^2`, consists of three order-2
classes of size 6: `diag` signed type `(1,+)^2(1,-)^2` and the two split
classes of type `(2,+)^2`; all share signed root type `[2^10,1^4]` and line
type `[2^4,1^4]`.

---

## B6. Caveats

1. The current repository version is the corrected version that separates
   `signed` (full roots) and `line` (root pairs). My independent computation
   checks both. The brief's Task B table still numerically reproduces the
   **line** invariant (while its E6 sentence uses signed 25/25), so the brief's
   single "root cycle type" label is ambiguous. The earlier pre-fix script's
   `canon` collapse produced the line partition via a non-bijective facade;
   that defect is absent from the current `weyl_root_separation.py`.
2. The E6 reference was checked from the stored primary E6 data files, not by
   independently enumerating `W(E6)` of order 51840.
3. Positivity/Cauchy–Schwarz was checked on the listed finite `q` values;
   this is not a proof for all `q`.
4. I did not independently verify the `das_coefficient_decompositions` /
   `das_coefficients_are_signed_irreducibles` check in
   `config_point_statistics.json` (it depends on the stored E6 character
   table). All listed Task A arithmetic claims and all other checked
   `config_point_statistics.json` fields match.
