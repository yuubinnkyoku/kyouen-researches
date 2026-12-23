# Independent verification report: K3112, K3113, K3116

Verifier: `hecke-verifier` (independent subagent). Repo was treated as read-only; all scratch
files are under `C:\Users\yuubi\zeta_round38\`.

## Verdict summary

| Item | Verdict | Short reason |
|---|---|---|
| **K3112** | **REFUTE as written** (numeric JSON is correct *for row 2 only*) | row 2 is the **sign-twist** of the reflection representation, not the reflection representation (row 3); the odd-degree Λ/Sym rows change. Also the literal identity `27 lines = 1 + Λ⁵V + Sym²V` has dimension 28, not 27 (an extra trivial is counted). |
| **K3113** | **CONFIRM** (one terminology caveat) | all 25 classes real; all 250 stored coefficients equal `(d_i/|W|)|C|χ_i(C)`; support projector, 10×10 orthogonality and ranks `M_i d_i` all verified. Caveat: the numbers are **class masses**, not coefficients in the standard class-sum basis `K_C=Σ_{g∈C}g`; see below. |
| **K3116** | **CONFIRM** (same caveat) | absent rows/degrees, kernel projector (C1 = 587/864), `dim 25 = 10 + 15`, ranks on V all verified; caveat identical to K3113. |

43 independent checks were run; 41 pass. The only two failing checks are the two literal
27-lines equalities of K3112. See `verify_results.json`.

## Independent method (no repo code)

`build_w_e6.py` constructs W(E6) from first principles as the integral reflection group on the
E6 root lattice. The E6 Cartan matrix (arms of lengths 2,2,1) is used to build the six simple
reflections as exact 6×6 integer matrices; the group is enumerated by BFS. Conjugacy classes
are then obtained by BFS under conjugation by the simple reflections. All arithmetic is exact.

Results (`w_e6_group_classes.json`):

- group order 51840; **25 conjugacy classes**; class sizes sum to 51840.
- class sizes and class orders match `field_spectrum.json` for all 25 classes;
- the 25×25 character table is orthonormal from these group class sizes:
  `(1/|W|)Σ_C |C|χ_i(C)χ_j(C) = δ_ij`, and column orthogonality
  `Σ_i χ_i(C)^2 = |W|/|C|` (so the table is the character table of the constructed group);
- the power map computed directly from matrix powers `g→g^d` (d = 1..12) agrees for all 25
  classes with the scripts' `classpow` built from `zeta_weil_polynomials.json` `trace_word`
  + `we6_set_census.json` `cycle_type_27`; the cycle-type power formula also agrees;
- `trace_word` = `1 + tr(g^d)` for every d (verified through d=24);
- **all 25 classes are real**: the actual inverse matrix of a class representative lies in the
  same conjugacy class (also `g^359 = g^{-1}`);
- the 10 natural permutation characters (from the 1-cycles of the 10 `cycle_types`) reconstruct
  the V-support and multiplicities independently (see K3113/K3116 below).

Artifacts: `build_w_e6.py`, `w_e6_group_classes.json`, `verify_items.py`, `verify_results.json`.

## Baseline: which character row is the reflection representation?

Class **C16** has size 36 and order 2 (the 36 reflections of E6). For all 36 elements of C16
the root-lattice matrix satisfies `rank(M − I) = 1`, i.e. they are genuinely reflections.
Their matrix trace is **+4**, so the reflection character is **row 3**:

- `χ_row3(C16) = +4`, `χ_row2(C16) = −4`;
- `det(M) = χ_row0(C)` for all 25 classes (row 0 is the sign character);
- `χ_row2(C) = det(C)·χ_row3(C)` for all 25 classes, i.e. **row 2 = sign ⊗ row 3**.

This agrees with the repo's own prior identification: `zeta_weil_polynomials.json` has
`"reflection_row_index": 3` and K3054 explicitly says the reflection row is index 3 and
index 2 is its sign twist. K3025's `π_lines27 = 1 + χ6(row3) + χ20(row11)` also uses row 3.

**K3112 computes with row 2 and calls it the reflection representation.** The numerical
computations are correct for row 2, but the item's identification and odd-degree decompositions
are not those of the reflection representation.

## K3112 — reflection λ-ring

### Confirmed exactly for the literal row-2 object

Using both (a) Adams power sums `p_d = χ(g^d)` + Newton identities and (b) an independent
eigenvalue path (`Λ^k` = coefficients of the actual root-lattice characteristic polynomial,
`Sym^k` from `1/det(I−tM)`), the JSON for row 2 is reproduced exactly:

- `Λ^k(row2)` k=1..6: `{2:1}`, `{6:1}`, `{9:1}`, `{5:1}`, `{3:1}`, `{0:1}` →
  rows `[2,6,9,5,3,0]` (all irreducible), dims `[6,15,20,15,6,1]`.
- `Sym^k(row2)` k=1..6 exactly equal `reflection_lambda_ring.json["symmetric_powers"]`
  (including the k=4,5,6 multi-term decompositions), dims `[6,21,56,126,252,462]`.
- `Λ⁶ = row 0 = sign`.
- λ/Sym dimensions and all JSON decompositions match.

### Discrepancy 1 — wrong 6-dimensional irrep (row 2 vs row 3)

For the actual reflection representation V = row 3, sign twist gives
`Λ^k(row2) = det^k · Λ^k(row3)` and `Sym^k(row2) = det^k · Sym^k(row3)`, so **even k are
unchanged and odd k are sign-twisted**:

| k | Λ^k(row2) | **Λ^k(row3) = reflection** |
|---:|---|---|
| 1 | row 2 | **row 3** |
| 2 | row 6 | row 6 |
| 3 | row 9 | row 9 (row 9 is sign-self-dual) |
| 4 | row 5 | row 5 |
| 5 | row 3 | **row 2** |
| 6 | row 0 | row 0 |

Thus the true reflection λ-rows are **`[3,6,9,5,2,0]`**, not `[2,6,9,5,3,0]`
(degrees `[6,15,20,15,6,1]` are unchanged and all Λ^k remain irreducible).

Reflection symmetric powers (row 3):

- k=1: `{3:1}` (instead of `{2:1}`)
- k=2: `{1:1, 11:1}` (same)
- k=3: `{3:1, 11:1, 15:1}` (instead of `{2:1, 10:1, 14:1}`)
- k=4: `{1:1, 3:1, 8:1, 11:2, 20:1}` (same)
- k=5: `{1:1, 3:2, 6:1, 11:2, 15:2, 17:1, 20:1}` (instead of `{0:1, 2:2, 5:1, 10:2, 14:2, 16:1, 19:1}`)
- k=6: `{1:2, 3:2, 6:1, 8:2, 11:4, 13:1, 15:1, 17:1, 20:2, 23:1}` (same)

(rows 10↔11, 14↔15, 2↔3, 5↔6, 16↔17, 19↔20 are sign pairs.)

### Discrepancy 2 — `27 lines = 1 + Λ⁵V + Sym²V` is false literally (dimension 28 vs 27)

From the census fixed-points (`#1-cycles` in `cycle_types["lines27"]`), for all 25 classes

`π_lines27 = 1 + χ_row3 + χ_row11 = {1:1, 3:1, 11:1}`, dimension **27**.

Verified equalities:

- `π_lines27 = 1 + row3 + row11` ✓ (all 25 classes);
- for row 2: `Λ⁵(row2) + Sym²(row2) = row3 + (1+row11) = {1:1,3:1,11:1}` ✓ (**no leading 1**);
- for actual reflection row 3: `V + Sym²(V) = row3 + (1+row11) = {1:1,3:1,11:1}` ✓.

But the literal item identity:

- row 2: `1 + Λ⁵(row2) + Sym²(row2) = {1:2, 3:1, 11:1}`, dim **28** ≠ 27;
- row 3: `1 + Λ⁵(row3) + Sym²(row3) = {1:2, 2:1, 11:1}`, dim **28** ≠ 27.

The reason is that `Sym²V = 1 + row11` already contains the trivial summand; the prefactor
`1` double-counts it. The correct forms are
`π_lines27 = Λ⁵V + Sym²V` for row 2, or `π_lines27 = V + Sym²V` for reflection row 3, or
simply `1 + row3 + row11`. The `1 + Λ⁵V + Sym²V` claim (title and body, line 71) is wrong.

The JSON flag `27_lines_1_plus_Lambda5_plus_Sym2: true` is also a false positive: the code
only checks `lines == {1:1,3:1,11:1}`, `lines["3"] == Λ⁵["3"]`, and
`lines["11"] == Sym²["11"]`; it never checks that the sum equals `lines`.

## K3113 — explicit central idempotents

All stated numerical claims confirmed, using the independently constructed group classes and
independently recomputed multiplicities.

- **All 25 classes real**: `g^{-1}` lies in the same class for every class (actual matrix
  inverse), so `χ_i(C^{-1}) = χ_i(C)`.
- **V-support and multiplicities**: the sum of the 10 permutation characters (from the census
  1-cycle counts) decomposes as
  `M = {1:11, 3:11, 6:2, 8:6, 11:20, 13:4, 15:7, 17:4, 20:9, 23:2}`,
  `Σ M_i d_i = 1881 = dim V`, present rows `[1,3,6,8,11,13,15,17,20,23]`.
- **Orthogonality**: 10×10 block `(1/|W|)Σ_C |C|χ_i(C)χ_j(C)=δ_ij` verified.
- **All 250 stored coefficients** equal `d_i |C| χ_i(C) / 51840` exactly. Examples:

| row i | C1 coefficient | check |
|---:|---:|---|
| 1 (trivial) | 1/51840 | ✓ (given example) |
| 3 | 1/1440 | 6²/51840 |
| 11 | 5/648 | 20²/51840 |
| 23 | 81/640 | 81²/51840 |
| 3 at C16 | 1/60 | 6·36·4/51840 |

- **Sum of the 10 idempotents = V-support projector**: `Σ_i e_i(C) = (|C|/W)Σ_present d_iχ_i(C)`
  for every class (e.g. C1 = 16620/51840 = 277/864, C2 = 15/16); trace on V = 1881.
- **Each e_i acts as δ_ij on the 25 irreps** (scalar `(1/(W d_j))Σ_C |C| d_iχ_i(C)χ_j(C)`).
- **Ranks on V**: trace of e_i on V computed from the stored mass coefficients is
  `[11,66,30,90,400,96,210,240,576,162]`, exactly `M_i d_i` and the claim.

### Caveat (notation, not arithmetic): "class-sum basis" coefficients are actually class masses

The JSON key `coefficients_class_sum_basis` and K3113's wording "class-sum 係数" are
misleading. If `K_C = Σ_{g∈C} g` is the standard class-sum basis, then

`e_i = (d_i/|W|) Σ_C χ_i(C^{-1}) K_C = Σ_C (d_iχ_i(C)/W) K_C`,

so the class-sum coefficient is `d_iχ_i(C)/W` **without** `|C|`. The stored number is
`|C|` times that, i.e. the total mass on class C / the coefficient shared by each individual
group element in `e_i = Σ_g a_g g`.

Concrete example: for row 1 (trivial), stored C2 = `1/192 = 270/51840`, while the coefficient
on the class sum `K_{C2}` should be `1/51840`. The stored value is correct for the formula
`e_i(C)=(d_i/|W|)|C|χ_i(C)` and for reconstructing `e_i` as a sum over **all group elements**
(`Σ_C e_i(C) g_C`, with `|C|` copies), and all internal checks in the script use that
convention consistently. But do not substitute the stored numbers directly as coefficients of
`K_C`. Suggested wording: "coefficients on class representatives (class masses)" and divide by
`|C|` if the standard class-sum-basis coefficients are wanted.

## K3116 — center map kernel/image

All stated numerical claims confirmed:

- **V-support**: present rows `[1,3,6,8,11,13,15,17,20,23]`, recomputed multiplicities
  `[11,11,2,6,20,4,7,4,9,2]`, dim 1881.
- **Absent rows/degrees**: exactly `[0,2,4,5,7,9,10,12,14,16,18,19,21,22,24]` and
  `[1,6,10,15,15,20,20,24,30,60,60,64,80,81,90]`.
- **Dimensions**: 25 classes ⇒ dim Z(C[W]) = 25; the 10×25 central-character matrix
  `ω_i(K_C)=|C|χ_i(C)/d_i` has rank 10 on the present rows, rank 15 on the absent rows, and
  rank 25 on all rows. Thus the image on V has dim **10**, kernel dim **15**; the 15 absent
  primitive idempotents are independent and act by 0 on V (trace 0 / `M_j=0`), so they span
  the kernel.
- **Kernel projector**: all 25 stored coefficients equal
  `(|C|/W) Σ_{j absent} d_jχ_j(C)` exactly, and equal `1 − e_support`:
  - C1 = **587/864** ✓ (explicitly requested);
  - e.g. C2 = −15/16 (stored convention), C3 = −15/32;
  - trace of `e_ker` on V = 0; trace of `e_support` on V = 1881.
- **`ranks_on_V`** = `[0,11,0,66,0,0,30,0,90,0,0,400,0,96,0,210,0,240,0,0,576,0,0,162,0]`
  matches `M_i d_i` at present rows, 0 at absent, sum 1881.

Caveat is the same as K3113: the stored kernel coefficients are class masses, i.e.
`|C|` times the coefficient of the class sum `K_C`. For example the standard class-sum
coefficient at C2 is `−1/288`, not the stored `−15/16` (|C2| = 270). The C1 value 587/864 is
unambiguous because |C1| = 1.

## Related note (out of scope)

K3117 also uses "reflection representation V=χ6(row2)" and its n=3 Schur decompositions are
therefore sign-twisted relative to the true reflection row 3 (for odd |λ|; n=2,4 are unchanged).
This was not separately audited here, but the same convention issue should be checked.

## Verdicts in one line each

- **K3112: REFUTE as written** — the JSON decompositions are exact for row 2, but row 2 is the
  sign twist of reflection; reflection Λ rows are `[3,6,9,5,2,0]` and odd Sym rows differ.
  The literal `1+Λ⁵V+Sym²V` identity has dim 28 ≠ 27 (drop the extra `1`; for row 2
  `π_lines27 = Λ⁵V+Sym²V`, for reflection row 3 `π_lines27 = V+Sym²V = 1+row3+row11`).
- **K3113: CONFIRM** — all coefficients/ranks/orthogonality/support real and exact; only the
  label "class-sum basis" should be corrected to class masses (stored = |C| × standard
  class-sum coefficient).
- **K3116: CONFIRM** — kernel/image dimensions, absent rows/degrees, kernel projector
  (C1 = 587/864), and ranks all verified; same class-mass wording caveat.
