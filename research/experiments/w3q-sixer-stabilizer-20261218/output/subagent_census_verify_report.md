# Independent verification report: `we6_set_census.py` / `we6_set_census.json` (K3069)

- **Date**: 2026-12-24 (Asia/Tokyo)
- **Verifier**: census-verifier (independent subagent delegated by lead)
- **Target**: `research/experiments/w3q-sixer-stabilizer-20261218/we6_set_census.py` and `output/we6_set_census.json`
- **Repo policy**: read-only. No repo file was created, modified, or deleted; no git command was run. The verification script ran with `python -B` and `sys.dont_write_bytecode = True` from outside the repo, so importing `e6.py` did not write `__pycache__`. All scratch files are in `C:\Users\yuubi\zeta_round5\`.

Pinned inputs (SHA-256):

```
b23c1e89f7eebea586487714d2a1ea892f001cc9415c9cf4fef9789e12608721  we6_set_census.py
e0e4f04de1173ed296ae6c3bb2902c43df87be72bc0f41d7a0a8d6c8403bffed  output/we6_set_census.json
bfcaaff2dbb9a5b6ddd71de6a301851edc0dd1c9b99e33ed2742ec2bddc52ee1  output/w_e6_character_table.json
e9c923c6625d56b6c2169e9aac232743fc024e077ac02059a3fe3b739f7e6bb0  output/field_spectrum.json
3eb63f6ab8ee85f5f8ac481094ff023551cea318686d9abf07d921dd862e263e  output/scheme_zeta_functions.json
405cdc74e4ba2558c5d9e0bd14c4f1163340bf7116f21dc723fa20f4f8cf9dd3  output/root_double_six_zeta.json
```

## Verdict

**ALL mathematical/numerical claims CONFIRMED; no value refuted.** Every one of the 250 cycle-type cells, all distinct-count/collision values, the single- and pair-separation results, all ten permutation-character decompositions and the three equivariant identifications were reproduced independently and agree exactly with the submitted JSON.

**One scope caveat (documentation, not a mathematical error).** `output/we6_set_census.json` stores zeta strings only for the six incidence schemes (`zeta_functions_of_incidence_schemes`: int135, skew216, pairs351, flags135, sixerline432, dsline432). It does **not** store zeta strings for lines27, ds36, tri45, sixers72. Those four are stored in companion outputs, and I verified them too: `scheme_zeta_functions.json` has `zeta_27`, `zeta_45`, `zeta_72`; `root_double_six_zeta.json` has `zeta_36_doublesix` and `zeta_72_roots`. Thus for each of the ten sets a zeta string is stored somewhere in the experiment's outputs and every stored string is correct, but only 6 of 10 are inside the census JSON itself. If the claim is read as "the census JSON stores a zeta for every set", it is refuted for the four primary sets; the data (`cycle_types`) that determines those zetas is present in the census JSON.

## Claim-by-claim verdict

| # | Claim | Independent verdict |
|---:|---|---|
| 1 | W(E6) order 51840, 25 conjugacy classes | **Confirmed.** Group closure 51840; own conjugation-orbit classification gives 25 classes summing to 51840. |
| 2 | Ten natural W(E6)-sets with sizes 27, 36, 45, 72, 135, 216, 351, 135, 432, 432 | **Confirmed.** Independently enumerated (sets are set-equal to the submitted helper definitions). |
| 3 | Cycle types for all 25 classes and all 10 sets | **Confirmed.** 250/250 cells exactly equal; each cycle type sums to the set size. |
| 4 | Distinct cycle-type counts 20,24,24,25,23,23,20,23,20,20 | **Confirmed** for all ten sets. |
| 5 | Collision groups as listed | **Confirmed** for all ten sets, exact label groups. |
| 6 | Only sixers72 separates 25 classes; 24 of 45 pairs separate | **Confirmed.** 9 pairs containing sixers72 + 15 pairs not containing it = 24; exact list matches JSON. |
| 7 | All permutation-character decompositions (row indices 0-based) | **Confirmed.** All ten decompositions, degrees, row indices and multiplicities match; all integral and reconstruct all fixed-point values and set sizes. |
| 8 | flags135 ≅ int135; sixerline432 ≅ dsline432; pairs351 = int135 ⊔ skew216 | **Confirmed**; bijections exist and equivariance holds for all 51840 group elements. |
| 9 | Finite-scheme zeta Z = prod_m (1-T^m)^(-c_m) stored for each class/set | **Confirmed for all stored strings; location caveat.** 150/150 cells in the census JSON's six incidence schemes match; the companion outputs add 125/125 matching cells covering the other four sets (sixers72 twice). Census JSON alone: 6 of 10. |
| 10 | Submitted `checks` block and internal JSON consistency | **Confirmed.** All 20 checks are True; `expected_distinct`, `sizes`, `pair_separating_count`, collisions and decompositions are internally consistent and match the independent recomputation. |

## 1. Method: what was reused vs. reimplemented

| Component | Use in this verification |
|---|---|
| `e6.py`: `lines()`, `meet_matrix()`, `h_class()`, `generators()`, `enumerate_group()` | Reused as the shared W(E6)/27-line model (explicitly allowed). Independently checked: 27 lines, meet matrix is symmetric SRG(27,10,1,5) (diag -1; lambda=1, mu=5), six generators are involutions that preserve the meet matrix, generated group has order 51840. |
| `sixer_fixed_counts.sixers`, `tritangent_fixed_counts.tritangent_planes` | Re-derived both object sets from scratch (6-cliques in the skew graph; 3-cliques in the intersection graph) and confirmed the resulting sets are **equal** to the helper sets. The helpers were imported only after the independent construction, for that equality test. |
| `output/field_spectrum.json` | Used only for the C1..C25 label names/ordering and as a comparison target. Independently verified: the 25 triples (order, trace, cycle type on 27 lines) are distinct, each corresponds to exactly one of my 25 conjugacy classes, and all 25 class sizes agree. |
| `output/w_e6_character_table.json` | Used as the supplied irreducible character table. Independently validated: orthonormal and column-orthonormal with the independent class sizes, sum of squared degrees 51840, row 1 trivial, row 0 equals det of the reflection representation computed from the NS action, labels align with classes. |
| `we6_set_census.py` / `output/we6_set_census.json` | Not executed / not trusted: the script was read only, and the JSON was loaded only after my own computations finished, for comparison. |
| Conjugacy classes | **Reimplemented**: orbit closure under conjugation by the generators; 25 classes, sizes sum 51840. |
| NS action, trace, determinant | **Reimplemented** from the 27×7 line-class matrix: U^T = (C^T C)^{-1} C^T P C; verified C U^T = P C entrywise; trace and det(U) computed exactly. |
| Object sets | **Reimplemented** (sixers, tritangent planes, double sixes, pairs, flags, incidences), then compared to the helpers. |
| All ten actions, cycle types, fixed counts | **Reimplemented** using my own index maps and my own cycle-type routine. |
| Distinct/collision counts, pair separation, character multiplicities, zeta strings, equivariance | **Reimplemented**. |

Verification script: `verify_census.py`; companion-zeta script: `verify_companion_zeta.py`. Full machine-readable results: `census_verify_results.json` (includes all 250 independent cycle types and all fixed-point counts).

## 2. Group, conjugacy classes, character table

- `|W(E6)| = 51840` by enumeration from six involutory generators; each generator preserves the 27-line intersection matrix.
- Own conjugacy-class enumeration: **25 classes**, sizes `[1, 36, 45, 80, 240, 270, 480, 540, 540, 540, 720, 1440, 1440, 1440, 1440, 1620, 2160, 3240, 4320, 4320, 4320, 5184, 5184, 5760, 6480]`, sum 51840.
- For each class I computed (order, trace, det of the reflection representation, 27-line cycle type). All 25 triples `(order, trace, 27-cycle-type)` are distinct and match the 25 `field_spectrum.json` labels one-to-one; class sizes also match.
- Trace/determinant are from the exact NS action: `U^T = (C^T C)^{-1} C^T P C`, with `C U^T = P C` checked entrywise and `det(U) = ±1`. The trace values match the supplied `trace` column. Row 0 of the character table equals `det(U)` (sign representation), and row 1 is the trivial character.
- Character table: 25×25, orthonormal and column-orthonormal against the independent class sizes; `sum(deg^2) = 51840`; row 1 all ones. (The table is a supplied input; I validated its consistency and column alignment but did not re-derive its entries from first principles.)
- All 27-line permutations in W(E6) are even; the permutation parity character is trivial, so row 0's sign character is not the 27-line permutation sign (it is `det(U)`).

### Class table (independent values)

Cycle type notation on 27 lines is `m^c` for `c` cycles of length `m`; this is the same data as the JSON's descending lists of cycle lengths.

| class | size | order | trace | det(U) | cycle type on 27 lines |
|---|---:|---:|---:|---:|---|
| C1 | 1 | 1 | 7 | +1 | `1^27` |
| C2 | 270 | 2 | 3 | +1 | `2^10 1^7` |
| C3 | 45 | 2 | -1 | +1 | `2^12 1^3` |
| C4 | 540 | 4 | 3 | +1 | `4^6 1^3` |
| C5 | 3240 | 4 | 1 | +1 | `4^5 2^3 1^1` |
| C6 | 240 | 3 | 4 | +1 | `3^6 1^9` |
| C7 | 1440 | 6 | 2 | +1 | `6^3 2^3 1^3` |
| C8 | 2160 | 6 | 0 | +1 | `6^2 3^2 2^4 1^1` |
| C9 | 480 | 3 | 1 | +1 | `3^9` |
| C10 | 1440 | 6 | -1 | +1 | `6^4 3^1` |
| C11 | 80 | 3 | -2 | +1 | `3^9` |
| C12 | 720 | 6 | 2 | +1 | `6^4 3^1` |
| C13 | 4320 | 12 | 0 | +1 | `12^2 3^1` |
| C14 | 5760 | 9 | 1 | +1 | `9^3` |
| C15 | 5184 | 5 | 2 | +1 | `5^5 1^2` |
| C16 | 36 | 2 | 5 | -1 | `2^6 1^15` |
| C17 | 540 | 2 | 1 | -1 | `2^12 1^3` |
| C18 | 1620 | 4 | 3 | -1 | `4^5 2^1 1^5` |
| C19 | 540 | 4 | -1 | -1 | `4^5 2^3 1^1` |
| C20 | 6480 | 8 | 1 | -1 | `8^3 2^1 1^1` |
| C21 | 1440 | 6 | 2 | -1 | `6^1 3^4 2^3 1^3` |
| C22 | 1440 | 6 | -1 | -1 | `6^2 3^5` |
| C23 | 4320 | 6 | 1 | -1 | `6^4 3^1` |
| C24 | 4320 | 12 | 2 | -1 | `12^1 6^1 4^2 1^1` |
| C25 | 5184 | 10 | 0 | -1 | `10^1 5^3 2^1` |

Note C16..C25 have `det(U) = -1`; these are exactly the odd classes of the sign character. The trivial character, used by all decompositions, is row **1** (0-based); row **0** is the sign character. All row indices below use the 0-based indexing of `w_e6_character_table.json`.

## 3. Object sets: independent construction and counts

| object | count | independent construction / checks |
|---|---:|---|
| 27 lines | 27 | `e6.lines()`; meet matrix SRG(27,10,1,5) |
| 36 double sixes | 36 | partner sixers: for each sixer, **exactly one** other sixer T with each line of S meeting exactly 5 lines of T; partner map is an involution without fixed points, 36 pairs; the two sixers are disjoint, union has 12 lines, and the 5^6 cross-meet profile holds both ways |
| 45 tritangent planes | 45 | all 3-subsets of pairwise intersecting lines; each intersecting pair lies in a unique plane; the third line is also `h - l_i - l_j` |
| 72 sixers | 72 | all 6-subsets of pairwise skew lines (clique enumeration in the skew graph) |
| 135 intersecting pairs | 135 | `meet == 1`, all unordered pairs |
| 216 skew pairs | 216 | `meet == 0`, all unordered pairs |
| 351 all pairs | 351 | 135 + 216 = C(27,2); disjoint partition |
| 135 line-in-plane flags | 135 | 45 planes × 3 lines; each line lies in 5 planes |
| 432 sixer-line incidences | 432 | 72 sixers × 6 lines; each line lies in 16 sixers |
| 432 double-six-line incidences | 432 | 36 double sixes × 12 lines; each line lies in 16 double sixes |

The independently enumerated sixer and tritangent-plane sets are set-equal to the submitted helper definitions: **True / True**. All ten W-actions were checked to be bijections for every class representative. Orbits under the generators: all sets are transitive (`[size]`) except `pairs351`, which splits into the two orbits `[135, 216]` (intersecting / skew pairs).

## 4. Cycle types, distinct counts, collisions, separation

I computed the ten actions on all 25 conjugacy-class representatives and compared every cell with `output/we6_set_census.json`:

- **250/250 cycle-type cells match exactly** (0 value mismatches).
- Every JSON cycle type is a descending list of cycle lengths whose sum equals the set size; its length equals the number of cycles (checked).
- The full independent 250-cell table is in `census_verify_results.json` → `cycle_types`.

| set | size | distinct types | collision groups |
|---|---:|---:|---|
| lines27 | 27 | 20 | {C10,C12,C23} {C11,C9} {C17,C3} {C19,C5} |
| ds36 | 36 | 24 | {C18,C5} |
| tri45 | 45 | 24 | {C18,C19} |
| sixers72 | 72 | 25 | — |
| int135 | 135 | 23 | {C10,C12} {C11,C9} |
| skew216 | 216 | 23 | {C10,C12} {C11,C9} |
| pairs351 | 351 | 20 | {C10,C12,C23} {C11,C9} {C17,C3} {C19,C5} |
| flags135 | 135 | 23 | {C10,C12} {C11,C9} |
| sixerline432 | 432 | 20 | {C10,C12,C23} {C11,C9} {C17,C3} {C19,C5} |
| dsline432 | 432 | 20 | {C10,C12,C23} {C11,C9} {C17,C3} {C19,C5} |

All ten distinct counts and all collision groups equal the submitted JSON exactly:

- `lines27`: 20 distinct; collisions C10=C12=C23, C11=C9, C17=C3, C19=C5.
- `ds36`: 24 distinct; collision C18=C5.
- `tri45`: 24 distinct; collision C18=C19.
- `sixers72`: **25 distinct** (no collision).
- `int135`, `skew216`: 23 distinct each; collisions C10=C12 and C11=C9.
- `pairs351`, `sixerline432`, `dsline432`: 20 distinct; same four collision groups as lines27.
- `flags135`: 23 distinct; same collision groups as int135.

### Separation by one set and by pairs

- Single separating sets (distinct count 25): **`['sixers72']`** only, among these ten. Confirmed.
- Pair-separating pairs: **24 of the 45** unordered pairs. Exact list matches JSON `pair_separating`.
  - 9 pairs contain sixers72 (all pairs `{sixers72, X}` for X ≠ sixers72).
  - 15 pairs do not contain sixers72:
    `lines27+ds36`, `lines27+tri45`, `ds36+tri45`, `ds36+int135`, `ds36+skew216`, `ds36+pairs351`, `ds36+flags135`, `ds36+sixerline432`, `ds36+dsline432`, `tri45+int135`, `tri45+skew216`, `tri45+pairs351`, `tri45+flags135`, `tri45+sixerline432`, `tri45+dsline432`.
  - The remaining 21 pairs do not separate all classes; the exact complement list is in `census_verify_results.json` → `pair_nonseparating`.

### Fixed-point values (independent; count of 1-cycles)

These are the permutation-character values `pi_S(g)`; they also equal the number of fixed objects. The table is the independent recomputation; it agrees with `fixed_counts` derived from the JSON's cycle types. Burnside check: `sum_C |C| * fixed(C) = 51840` for each transitive set and `= 103680 = 2*51840` for pairs351 (two orbits) — all satisfied.

| class | lines27 | ds36 | tri45 | sixers72 | int135 | skew216 | pairs351 | flags135 | sixerline432 | dsline432 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C1 | 27 | 36 | 45 | 72 | 135 | 216 | 351 | 135 | 432 | 432 |
| C2 | 7 | 8 | 5 | 12 | 11 | 20 | 31 | 11 | 24 | 24 |
| C3 | 3 | 12 | 13 | 0 | 15 | 0 | 15 | 15 | 0 | 0 |
| C4 | 3 | 0 | 1 | 0 | 3 | 0 | 3 | 3 | 0 | 0 |
| C5 | 1 | 2 | 1 | 2 | 1 | 2 | 3 | 1 | 0 | 0 |
| C6 | 9 | 6 | 6 | 12 | 18 | 18 | 36 | 18 | 36 | 36 |
| C7 | 3 | 0 | 4 | 0 | 6 | 0 | 6 | 6 | 0 | 0 |
| C8 | 1 | 2 | 2 | 0 | 2 | 2 | 4 | 2 | 0 | 0 |
| C9 | 0 | 3 | 3 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| C10 | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C11 | 0 | 0 | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C12 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C13 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C15 | 2 | 1 | 0 | 2 | 0 | 1 | 1 | 0 | 2 | 2 |
| C16 | 15 | 16 | 15 | 30 | 45 | 66 | 111 | 45 | 120 | 120 |
| C17 | 3 | 4 | 7 | 2 | 9 | 6 | 15 | 9 | 0 | 0 |
| C18 | 5 | 2 | 3 | 4 | 7 | 4 | 11 | 7 | 8 | 8 |
| C19 | 1 | 6 | 3 | 0 | 3 | 0 | 3 | 3 | 0 | 0 |
| C20 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 |
| C21 | 3 | 4 | 0 | 6 | 0 | 6 | 6 | 0 | 6 | 6 |
| C22 | 0 | 1 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C23 | 0 | 1 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| C24 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C25 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |

## 5. Permutation-character decompositions

For each set, `pi_S(g) = # fixed points`. Using the independently computed class sizes and the supplied 25×25 character table I computed `m_i = (1/|G|) sum_C |C| pi_S(C) chi_i(C)`. Every sum was divisible by 51840, every multiplicity was a nonnegative integer, `sum_i m_i deg_i = |S|`, and reconstruction `sum_i m_i chi_i(C) = pi_S(C)` held for every class. All ten lists equal the JSON exactly (including row index, degree and multiplicity).

Notation: `d[r]^k` means irreducible of degree `d`, 0-based character-table row `r`, multiplicity `k` (superscript omitted when k=1). This is equivalent to the prompt's `d(r)` notation with k=1.

| set | decomposition |
|---|---|
| lines27 | 1[1] + 6[3] + 20[11] |
| ds36 | 1[1] + 15[8] + 20[11] |
| tri45 | 1[1] + 20[11] + 24[13] |
| sixers72 | 1[1] + 6[3] + 15[8] + 20[11] + 30[15] |
| int135 | 1[1] + 6[3] + 20[11]^2 + 24[13] + 64[20] |
| skew216 | 1[1] + 6[3] + 15[8] + 20[11]^2 + 30[15] + 60[17] + 64[20] |
| pairs351 | 1[1]^2 + 6[3]^2 + 15[8] + 20[11]^4 + 24[13] + 30[15] + 60[17] + 64[20]^2 |
| flags135 | 1[1] + 6[3] + 20[11]^2 + 24[13] + 64[20] |
| sixerline432 | 1[1] + 6[3]^2 + 15[6] + 15[8] + 20[11]^3 + 30[15]^2 + 60[17] + 64[20]^2 + 81[23] |
| dsline432 | 1[1] + 6[3]^2 + 15[6] + 15[8] + 20[11]^3 + 30[15]^2 + 60[17] + 64[20]^2 + 81[23] |

The specific decompositions named in the claim:

- `pi_int135 = pi_flags135 = 1[1] + 6[3] + 2*20[11] + 24[13] + 64[20]` — **confirmed** (1+6(3)+2·20(11)+24(13)+64(20)).
- `pi_skew216 = 1[1] + 6[3] + 15[8] + 2*20[11] + 30[15] + 60[17] + 64[20]` — **confirmed** (15'(8) is row 8).
- `pi_pairs351 = 2*1[1] + 2*6[3] + 15[8] + 4*20[11] + 24[13] + 30[15] + 60[17] + 2*64[20]` — **confirmed**; also equals `pi_int135 + pi_skew216`.
- `pi_sixerline432 = pi_dsline432 = 1[1] + 2*6[3] + 15[6] + 15[8] + 3*20[11] + 2*30[15] + 60[17] + 2*64[20] + 81[23]` — **confirmed** (row 6 is the other degree-15 irreducible).
- The remaining decompositions also match the JSON: `lines27 = 1[1]+6[3]+20[11]`, `ds36 = 1[1]+15[8]+20[11]`, `tri45 = 1[1]+20[11]+24[13]`, `sixers72 = 1[1]+6[3]+15[8]+20[11]+30[15]`.
- As a consistency check, the degree-1 row with all +1 values is row 1; using row 0 (sign) would not give the stated multiplicities. So the claimed 0-based row numbering is exactly what the JSON uses.

## 6. W-equivariant isomorphisms and the union identity

1. **flags135 ↔ int135** via `(l, P={l,m,n}) -> {m,n}`.
   - Bijection onto the 135 intersecting pairs (checked).
   - Equivariance `f(g·x) = g·f(x)` verified for all 6 generators and, independently, for **all 51840 group elements** (135×51840 checks). **Confirmed.**

2. **sixerline432 ↔ dsline432** via `(S,l) -> (DS(S), l)`, where every sixer lies in a unique double six (checked: partner map exists and is unique for all 72 sixers).
   - The target set equals the 432 DS-line flags; image is a bijection.
   - Equivariance verified for all generators; for all group elements the map reduces to `DS(gS) = g·DS(S)` for the 72 sixers, which I checked for **all 51840 group elements**; the line coordinate is the identity. **Confirmed.**

3. **pairs351 = int135 ⊔ skew216** as W-sets.
   - Per class, the multiset of cycle lengths of pairs351 equals the union of those of int135 and skew216; fixed counts add (`pi_pairs = pi_int + pi_skew` for all 25 classes).
   - Orbit split `[135, 216]` and the decomposition `pairs351 = 2*1 + 2*6 + 15' + 4*20 + 24 + 30 + 60 + 2*64` (which equals pi_int + pi_skew) confirm this. **Confirmed.**

## 7. Zeta functions

Definition checked: for cycle type with `c_m` cycles of length `m`, the JSON strings encode `Z = prod_m (1-T^m)^{-c_m}` as e.g. `1 / ((1-T^1)^11*(1-T^2)^62)` (exponent 1 omitted).

- In `we6_set_census.json`, `zeta_functions_of_incidence_schemes` contains exactly the six sets int135, skew216, pairs351, flags135, sixerline432, dsline432. All **150/150** strings match my independent `zeta_expr(cycle_type)`, and parsing each string returns exactly the cycle multiplicities. Examples: int135/C2 `1 / ((1-T^1)^11*(1-T^2)^62)`; sixerline432/C25 `1 / ((1-T^2)*(1-T^5)^24*(1-T^10)^31)`.
- **Census JSON stores no zeta string for lines27, ds36, tri45, sixers72.** Those are found in companion outputs and also verified: `scheme_zeta_functions.json` (`zeta_27`, `zeta_45`, `zeta_72`) and `root_double_six_zeta.json` (`zeta_36_doublesix`, `zeta_72_roots`): **125/125** cells match my cycle types; the companion cycle-type columns also match (125/125).
- Therefore: every zeta string that exists is correct (150 census + 125 companion = 275 stored cells; sixers72 is counted in both, so these cover all 10 × 25 = 250 unique set-class pairs); all ten sets have a zeta stored somewhere across the experiment outputs; `we6_set_census.json` alone stores 6 of 10. This is the only discrepancy with the wording of the claim, and it is about where the strings are stored, not their values.

## 8. Internal state of the submitted JSON

- `checks` has 20 keys and **all are True**: `all_actions_bijective`, `all_decompositions_integral_and_reconstruct`, the ten `distinct_*` flags, `expected_single_72_only`, all three isomorphism/union flags; `expected_distinct` equals my distinct dict; `sizes` equals my sizes; `pair_separating_count` = 24; `single_separating_sets` = `['sixers72']`.
- `schemes` order, `sizes`, `cycle_types`, `distinct_counts`, `collisions`, `character_decompositions`, `single_separating_sets`, `pair_separating`, and `zeta_functions_of_incidence_schemes` were all compared directly with my independent values: everything matches (0 mismatches), except the documented absence of four zeta sets above.
- No malformed/truncated cycle type: all JSON cycle types sum to the set size and are sorted descending; all 10 actions are bijections; decomposition rows/degrees are valid and sum to the set size.

## 9. Residual limitations

- The 27-line model, its meet matrix and the six generators are reused from `e6.py`, as explicitly allowed. I checked their internal consistency and generated group order, but did not rebuild the cubic surface from a resolution of a plane cubic.
- The irreducible character table is a supplied input. I validated orthonormality, column orthogonality, degrees, trivial/sign rows and column alignment with my classes; I did not re-derive all 25 irreducible characters from scratch. The decomposition verification is therefore relative to that (validated) table.
- Cycle types are computed on one independently determined representative per conjugacy class (a class function is constant on a class). As a spot check, 60 further group elements sampled across classes gave the same cycle types for all ten sets. The equivariance checks, by contrast, cover all 51840 group elements.
- "Only sixers72 separates" is a statement about these ten selected natural sets, as the claim specifies. It is not a claim about all possible W(E6)-sets; I did not test other coset sets.

## 10. Files and reproduction

All are under `C:\Users\yuubi\zeta_round5\`:

| file | role |
|---|---|
| `verify_census.py` | independent computation/verification script (run: `python -B verify_census.py`) |
| `census_verify_results.json` | full independent results: class rows, 250 cycle types, fixed counts, decompositions, collision/separation, equivalence checks |
| `verify_census_run.log`, `verify_census_stdout.log` | run log (31 s on the verification host) |
| `verify_companion_zeta.py` | checks the 125 zeta cells in the two companion outputs |
| `census_verify_companion_zeta.json` | companion zeta verification results |
| `inspect_results.py` | printing helper |
| `make_report.py` | builds this report from the results JSON |

Reproduction order: `python -B verify_census.py` then `python -B verify_companion_zeta.py` (the second merges its summary into `census_verify_results.json`), then `python -B make_report.py`.

No file under the repository was touched; the repository was read only. No git command was run.

