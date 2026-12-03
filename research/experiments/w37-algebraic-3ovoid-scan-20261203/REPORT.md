# w37-algebraic-3ovoid-scan-20261203 — is BLP Q9.1 (a 3-ovoid of W(3,7)) algebraically solvable?

Session 2026-12-03. Question tested: does one of the natural algebraic ansätze

* `S = {p : F(p) = 0}`, `F` homogeneous of degree 3 or 4,
* `S = {p : chi(g(p)) = 1}`, `g` quadratic or cubic, `chi` = quadratic character of `F_7`,
* `S = {p : g(p)/h(p)` is a nonzero square`}` with `deg g = deg h`,

produce a **3-ovoid** of `W(3,7)`: a 150-point set meeting **every one of the 400 isotropic
lines in exactly 3 points**? (Definition fixed as in the task: `V = F_7^4`,
`omega(x,y) = x0y1 − x1y0 + x2y3 − x3y2`, points = 1-dim subspaces, point id = index in the
sorted list of canonical vectors, isotropic line = totally isotropic 2-space.)

## Answer

**No.** Nothing in this scan hit the target. The best *set* found has exactly 3 points on
343 of the 400 isotropic lines; the best *150-point* set found has exactly 3 points on only
157 of them. Nothing is 3 everywhere.

Notation in the tables: **profile** = histogram `{j : number of isotropic lines with
exactly j points of S}`; **bad** = number of the 400 isotropic lines with ≠ 3 points;
**size** = number of points of `S`.

| family | parameter count | scope reached | sizes met | best size | best profile | bad | 3 everywhere? |
|---|---|---|---|---|---|---|---|
| quadratic zero sets `F_2 = 0` | 47,079,208 projective forms, 9 classes | **complete** (degree bound) | — | — | at most 2 per line | — | **impossible** |
| cubic zero sets `F_3 = 0` | 13,298,711,049,602,000 | **excluded by proof**; 3-plane part **enumerated** (10,746,800 multisets) | 57, 106, 148, 155 (+ sampled 36…92) | **155** | {3:343, 1:35, 8:22} | **57** | **no** (no 150-point set exists) |
| quartic zero sets `F_4 = 0` | 63,136,448,710,944,130,280,452,937,657 | sampled 50,000; 4-plane part by inclusion–exclusion | sampled 30…156, **none = 150** | 149 | {3:148, 2:147, 1:10, 4:79, 8:16} | 252 | **no**, **not excluded** |
| `{chi(Q) = 1}`, `Q` quadratic | 47,079,208, 81 diagonal classes | **exhaustive** (81 forms = all classes) | 0, 147, 168, 175, 196, 343 | **147** | {3:336, 0:40, 7:24} | **64** | **impossible** |
| `{chi(g) = 1}`, `g` cubic, canonical marking | 13,298,711,049,602,000 | sampled 50,000 | 128…210 (282 with 150) | 150 | {3:157, 0:12, 1:22, 2:97, 4:64, 5:32, 6:15, 7:1} | 243 | **no**, **not excluded** |
| `{chi(l1/l2) = 1}` (1,1) | **exactly 159,600 distinct sets** | **exhaustive** (deduplicated) | 147 only | **147** | {3:343, 0:36, 7:21} | **57** | **impossible** |
| `{chi(g/h) = 1}` (2,2) | 2,216,451,825,907,264 pairs | sampled 100,000 + 20,000 structured + 120,000 annealing steps | 98…200 (3,730 with 150) | 150 | {3:144, 0:22, 1:2, 2:117, 4:68, 5:24, 6:21, 7:2} | 256 | **no**, **not excluded** |
| `{chi(g/h) = 1}` (3,3) | 1.77·10^32 pairs | sampled 20,000 | 105…190 (803 with 150) | 150 | {3:142, 0:8, 1:38, 2:86, 4:77, 5:39, 6:9, 7:1} | 258 | **no**, **not excluded** |
| `{chi(F) = 1}`, `F` quartic | 63,136,448,710,944,130,280,452,937,657 | sampled 50,000 | 130…214 (175 with 150) | 150 | {3:129, 0:9, 1:27, 2:113, 4:69, 5:34, 6:19} | 271 | **no**, **not excluded** |
| verified 2-ovoid `O` ∪ `{F_2 = 0}` | verified `O` × 47,079,208 | sampled 20,000; structure proved | 104…184 (940 with 150) | 150 | {3:152, 2:132, 4:112, 8:4} | 248 | **no** |

All numbers are read directly from `output/*.json`.

Two facts decide most of the scan *before* any line-by-line test:

* **(size)** double counting point–line incidences gives `8·|S| = Σ_L |S ∩ L|`, so a
  3-ovoid must have `|S| = 3·400/8 = 150` exactly. A family that never produces a
  150-point set is dead. This alone kills the quadratic zero sets, the whole
  `{chi(Q)=1}` family (sizes 0/147/168/175/196/343), the `(1,1)` ratio family (all 147),
  every union of at most 3 planes (57/106/148/155) and every union of 4 planes
  (183/184/190/204).
* **(no plane inside S)** every plane of `PG(3,7)` contains exactly 8 isotropic lines
  (machine-checked: all 400 planes contain exactly 8 of the 400 isotropic lines), so a set
  containing a plane has `|S ∩ L| = 8` on 8 isotropic lines. Every set divisible by a
  linear form is excluded outright.

## 1. Setup and calibration

`scripts/w37alg.py` imports the pre-existing model
`research/experiments/w37-polar-line-histogram-20261203/scripts/w37geom.py` (`build(7)`) —
the exact geometry is reused, not re-implemented.

`scripts/01_geometry_and_control.py` → `output/geometry_and_control.json`:

| check | value |
|---|---|
| points | 400 (`(7+1)(7^2+1)`), ids = sorted canonical vectors |
| isotropic / polar / all lines | 400 / 2450 / 2850 |
| points per isotropic line; isotropic lines per point | 8 ; 8 |
| planes (hyperplanes) | **400**, 57 points each, **exactly 8 isotropic lines each** |

**Positive control.** `research/experiments/w37-k53-20261202/independent_audit101/audit_movoid_q7_m2_verified.json`
(verified 2-ovoid, 100 points) replayed through the same profile code:

```
size 100, isotropic profile {2: 400}                  <- PASS: 2 on all 400 lines
polar profile {0:388, 1:548, 2:578, 3:548, 4:388}     <- symmetric, n_j = n_{4-j}: Theorem PP
complement (300 points) isotropic profile {6: 400}
```

The control is re-run and asserted at the start of each of the five scripts.

## 2. Structural lemmas (machine-checked)

* **(L0) degree bound.** A binary form of degree `d` has at most `d` projective zeros, so a
  degree-`d` zero set has `|S ∩ L| ≤ d`. Degree 2 is impossible; degree 3 is the first case
  where 3 is possible at all.
* **(L2) plane sections.** A plane cubic in `PG(2,7)` has at most **22** points (exhaustive
  over all `C(59,3) = 32,509` 3-line products: sizes {8:57, 15:3192, 21:26068, 22:3192};
  conic+line ≤ 15, irreducible ≤ 13). A plane quartic has at most **29** points (exhaustive
  over `C(60,4) = 487,635` 4-line products: {8,15,21,22,26,27,29}). Both maxima occur only
  for unions of concurrent lines.
* **(L3) projection identity.** For every `x ∈ S`, every form tested (30 random cubics and
  30 random quartics, *all* `x ∈ S`):
  `8(|S|−1) = Σ_{planes P ∋ x} (|S ∩ P| − 1)` — verified true in every case (`true` in the
  JSON). Hence, if no line of `S` passes through `x`, all plane sections of a cubic have
  ≤ 21 points and `8(|S|−1) ≤ 57·20`, i.e. **size ≤ 143** (≤ 100 if no section is even a
  union of 3 lines). For a quartic the same argument gives only size ≤ 186 — which is why
  quartics stay open.

**Corollary: cubic zero sets are impossible.** If `F_3` has a linear factor, `S` contains a
plane and fails on 8 isotropic lines. If not: either `S` has a smooth point lying on no line
of `S` (then size ≤ 143 ≠ 150), or `S` is a cone over a plane cubic
(size `1 + 7·|C| ≤ 92`), or `F_3` is a product of two conics (size ≤ 16). The only cubic zero
sets with ≥ 144 points are unions of three planes, with **148** or **155** points —
enumerated exhaustively below — and those contain planes. So **no cubic zero set is a
3-ovoid**.

## 3. Zero sets (`scripts/02_zero_sets_deg234.py` → `output/zero_sets_deg234.json`)

**Degree 2** — 4,000 sampled quadratic forms: line counts
{0: 586194, 1: 223580, 2: 785526, 8: 4700} over all 1.6·10^6 (form, line) pairs. The `8`s
occur only when the zero set contains a plane (rank ≤ 2); a nondegenerate quadric never
exceeds 2.

**Degree 3, exhaustive part.** All `C(402,3) = 10,746,800` multisets of 3 of the 400 planes
(each is one cubic that factors into three linear forms):

| size | count of multisets | profile (class representative) |
|---|---|---|
| 57 | 400 | 1 plane: {8:8, 1:392} |
| 106 | 159,600 | 2 planes: {8:16, 2:336, 1:48} |
| **148** | 10,427,200 | 3 planes, no common line: {3:252, 1:126, 8:22} → 148 bad |
| **155** | 159,600 | 3 planes through one common line: {3:343, 1:35, 8:22} → **57 bad** |

No 3-plane union has 150 points (`any_150: false`). The 155-point class is the closest
approach to a 3-ovoid in this whole experiment: 343 of 400 lines carry exactly 3 points, and
the 57 failures are exactly the isotropic lines meeting the common line (57 if that line is
isotropic, 64 if polar — computed: `{M_isotropic: 57, M_polar: 64}`).

**Degree 3, sampled parts.** 20,000 general cubics (sizes 36…92, mean 57.20, histogram
{36:45, 43:1086, 50:4751, 57:7856, 64:5037, 71:1101, 78:112, 85:11, 92:1}); 20,000 products
`L·Q` (64…155); 10,000 cones over plane cubics (`1 + 7N(C)` ∈ {1, 8, …, 148, 155}). None has
150 points.

**Degree 4.** Exhaustive over multisets of ≤ 3 distinct planes (same enumeration) plus
inclusion–exclusion for 4 distinct planes: union sizes ∈ {183, 184, 190, 204}, verified on
200,000 random 4-subsets ({183:17886, 184:170147, 190:11925, 204:42}). 4-plane unions never
have 150 points and always contain planes.
Sampled: 20,000 general quartics (30…88, mean 57.14); 20,000 products `Q1·Q2` (56…156; among
the 14,613 samples with no linear factor the maximum is exactly **128**, matching
`≤ 64 + 64`); 10,000 cones over plane quartics (8…141, all of the form `1 + 7N`).
**No quartic zero set with 150 points was found; this family is not excluded.**

**Cardinality verdict for the whole zero-set route.** Across all seven scans of this section
(deg 2, deg 3 general, `L·Q`, cone over a cubic, deg 4 general, `Q1·Q2`, cone over a quartic
— 4,000 + 20,000 + 20,000 + 10,000 + 20,000 + 20,000 + 10,000 = 104,000 sampled forms) **not
one zero set had exactly 150 points** (`n_candidates_with_150_points = 0` in every scan).
The closest quartic sample had 149 points with profile {3:148, 2:147, 1:10, 4:79, 8:16}.
Together with the exhaustive `none = 150` for unions of ≤ 4 planes, this is the empirical
content of "150 is a knife-edge cardinality for a zero set".

## 4. Character sets (`scripts/03_character_sets.py` → `output/character_sets.json`)

**(A) quadratic `g` — this part is exhaustive.** `chi(Q)` is well defined on points (even
degree) and the cardinality is a `GL_4(F_7)`-invariant, so it depends only on the class of
`Q`; every quadratic form over `F_7` is diagonalisable, so the `3^4 = 81` diagonal forms
`Σ d_i x_i²` with `d_i ∈ {0, 1, 3}` (one representative per square class, 0 = absent) cover
every class. Result: 9 set-classes, cardinalities

```
{0, 147, 168, 175, 196, 343}      <- 150 never occurs
```

| class | size | profile | bad |
|---|---|---|---|
| rank 2 split, `Q = l1·l2` | **147** | {3:336, 0:40, 7:24} | **64** |
| rank 3, one chi-class | 147 | {3:196, 0:60, 4:140, 7:4} | 204 |
| rank 3, other chi-class | 196 | {3:189, 0:5, 4:147, 7:59} | 211 |
| rank 4 hyperbolic | 168 | {3:224, 0:8, 4:168} | 176 |
| rank 4 elliptic | 175 | {3:168, 0:32, 4:168, 7:32} | 232 |
| rank 2 anisotropic | 196 | {0:32, 4:336, 7:32} | 400 |
| rank 1 (square / nonsquare coefficient) | 343 / 0 | {7:392, 0:8} / empty | 400 |
| rank 0 | 0 | empty | 400 |

20,000 random quadratic forms land in exactly these 9 (size, #zeros) classes
(`n_unclassified: 0`), confirming the classification. So `{chi(Q) = 1}` is never a 3-ovoid.
The `(1,1)` ratio family of §5 is exactly the `rank 2 split` line of this table.

**(B) cubic `g`, canonical marking — sampled, 50,000 out of 13,298,711,049,602,000 cubics.**
Honesty point: for odd degree `chi(g(λx)) = chi(λ)·chi(g(x))`, so `{chi(g)=1}` is **not** a
projective notion; the numbers below use the canonical representative (first nonzero
coordinate 1), as requested by the task. Sizes 128…210, of which 282 samples have
`size = 150`. Best 150-point sample: {3:157, 0:12, 1:22, 2:97, 4:64, 5:32, 6:15, 7:1} →
**243 bad lines**, intersection range 0…7. Not excluded.

## 5. Square-class ratios (`scripts/04_square_class_ratios.py` → `output/ratio_sets.json`)

For `deg g = deg h` the ratio is a function of the point, and `chi(g/h) = chi(gh)`.

**(1,1) — exhaustive.** The set depends on `(l1, l2)` only through the unordered pair of
planes and the `chi`-class of the ratio, giving `(400·399/2)·2 = 159,600` sets; the
enumeration deduplicates to exactly `n_sets = 159,600`, every one with **147 points**
(`{147: 159600}`, `any_150: false`). Profile census (2,000 sampled sets): {3:336, 0:40, 7:24}
(64 bad) for 1,718 sets and {3:343, 0:36, 7:21} (57 bad) for 282 sets — exactly the
prediction that the bad lines are the isotropic lines meeting `M = H1 ∩ H2` (64 if `M` is
polar, 57 if isotropic). The family comes within 57 lines and is excluded by cardinality.

**(2,2) — sampled.** 100,000 uniform pairs of quadratic forms: sizes 98…200, **3,730 with
size 150**, and **none** of them has fewer than 250 bad lines; the best 150-point sample is
{3:144, 0:22, 1:2, 2:117, 4:68, 5:24, 6:21, 7:2} (256 bad, intersection range 0…7).
Structured sub-family `(l1l2)/(l3l4)` (4 marked planes, 20,000 draws): sizes 0…294, none with
150, best 147 points / 64 bad.
**Simulated annealing** on the 20 coefficients (300 restarts × 400 steps = 120,000
evaluations; objective = bad + 2·|size − 150|): best score **70** = 64 bad lines on a
**147**-point set, i.e. the `(1,1)`-type local optimum, reached by only 1 of 300 restarts;
`n_restarts_reaching_score_0 = 0`, the other restart endpoints were 168…292.

**(3,3) — sampled** (20,000 pairs): sizes 105…190, 803 with size 150, best 258 bad lines,
intersection range 0…8 over all sampled lines. Note in passing that the naive degree
argument does **not** exclude `(3,3)`: on a line the ratio has degree (3,3), but an
irreducible binary cubic has no roots at all, so a line can carry up to 8 non-special points.

**(4,0) — `chi(F)` for a quartic `F`, sampled** (50,000): sizes 130…214, 175 with size 150,
best {3:129, 0:9, 1:27, 2:113, 4:69, 5:34, 6:19} (271 bad).

## 6. The 2-ovoid route (`scripts/05_two_ovoid_route.py` → `output/two_ovoid_route.json`)

* **Structure.** If a 3-ovoid `S` contained the 2-ovoid `O`, then `S \ O` would have 50
  points and exactly one point on every isotropic line — i.e. it would be an *ovoid* of
  `W(3,7)`, and `W(3,q)` has no ovoid for `q` odd (Thas). So **no 3-ovoid contains a
  2-ovoid**, and "2-ovoid + 50 points" is a dead route. Independently, no algebraic family
  in §3–§5 produces a set of 50 points at all, so "`O` ∪ (algebraic set)" never has 150
  points.
* **Computation.** 20,000 random `O ∪ Q`, `Q` a quadric surface: sizes 104…184, 940 with
  exactly 150 points (in 2 of the 20,000 samples `O ∩ Q = ∅`); best {3:152, 2:132, 4:112,
  8:4} (248 bad, intersection range 2…8). No 3-ovoid.
* **Expressiveness test.** Hill climbing to fit the known 2-ovoid by `{chi(F) = 1}` (target
  `+1` on `O`, `−1` off it) reaches at most **263/400** matching points with a quadratic form
  and **255/400** with a quartic. The character ansatz cannot even reproduce the 2-ovoid that
  does exist — a caution against reading the negative results above as "the ansatz is nearly
  right".

## 7. What is *not* excluded (honest limits)

* **A failed scan is not evidence that no 3-ovoid exists.** Nothing here decides BLP Q9.1.
  The repository's other evidence (LP/spectral/SNF blindness, symmetry closure, SOS
  equivalence) is untouched by this experiment.
* **Excluded by proof or by exhaustive enumeration**: quadratic zero sets; cubic zero sets;
  `{chi(Q) = 1}` for quadratic `Q` (81 classes = all classes); `(1,1)` ratios (all 159,600
  sets); every zero set divisible by a linear form; every union of at most 4 planes.
* **Only sampled, therefore NOT excluded**: quartic zero sets (general, products of two
  quadrics, cones — 50,000 draws); `{chi(g) = 1}` for cubic `g` (50,000 of 1.33·10^16);
  `(2,2)` ratios (100,000 uniform + 20,000 structured + 120,000 annealing evaluations of
  2.216·10^15 pairs); `(3,3)` ratios (20,000 of 1.77·10^32); `{chi(F) = 1}` for quartic `F`
  (50,000 of 6.31·10^28); `O ∪ quadric` (20,000). The sampled fractions are 10^-11 or
  smaller; these families remain open.
* The `(2,2)` annealing result (best local optimum = the 147-point, 64-bad-line `(1,1)`-type
  set, 1/300 restarts) is *heuristic*: it says the landscape is dominated by the `(1,1)`
  near-miss, not that no `(2,2)` 3-ovoid exists.
* Sizes quoted for sampled families are observed values, not proven bounds; the exhaustive
  cardinality statements (quadratic `chi`-sets, `(1,1)` ratios, plane unions) are complete
  only in the sense stated (classes of forms, not of all point sets).

## 8. Files and reproduction

```
scripts/w37alg.py                    shared library: geometry (imports w37geom.build(7)),
                                     bit masks, line-incidence arrays, chi table, monomial
                                     Vandermonde, profile summaries, positive control
scripts/01_geometry_and_control.py   incidence checks + 2-ovoid positive control
scripts/02_zero_sets_deg234.py       zero sets of degree 2/3/4; lemmas L1/L2/L3
scripts/03_character_sets.py         {chi(g)=1}: quadratic exhaustive, cubic sampled
scripts/04_square_class_ratios.py    (1,1) exhaustive; (2,2)/(3,3)/(4,0) sampled; annealing
scripts/05_two_ovoid_route.py        2-ovoid union route + expressiveness test
scripts/run_all.py                   runs all five in order
output/geometry_and_control.json     output/zero_sets_deg234.json
output/character_sets.json           output/ratio_sets.json
output/two_ovoid_route.json          output/run_all.log   (full console transcript)
```

```sh
python research/experiments/w37-algebraic-3ovoid-scan-20261203/scripts/run_all.py
```

Pure python 3.12 + numpy, deterministic (`numpy.random.default_rng(20261203)`); the whole
run takes 97 s (01: 15.5 s, 02: 41.3 s, 03: 5.7 s, 04: 30.2 s, 05: 4.6 s). No git command
was run; nothing outside `research/experiments/w37-algebraic-3ovoid-scan-20261203/` was
created or modified (byte-code writing is disabled for the reused model directory).
