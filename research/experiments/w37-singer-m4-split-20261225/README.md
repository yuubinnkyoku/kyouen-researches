# Can the Singer-invariant m=4 line covers of W(3,7) be split into two 2-covers?

**Answer: no. All 60 labelled (5 Singer classes × 12) covers collapse to 12 distinct
covers, and none of the 12 splits. Every one is proved infeasible by an exact,
solver-independent orbit-count integrality certificate; HiGHS independently returns
INFEASIBLE for all 12 raw 200-binary/400-equality MILPs, with no timeouts and no
unknown cases.**

Status: finite exact computation for W(3,7), q=7. No existing tracked or untracked
file was edited; everything is new in this directory.

## Result at a glance

| quantity | value |
|---|---|
| Singer classes checked | 5 (`a = 1,2,3,6,9`, distinct charpolys) |
| labelled covers per class | 12 (as in `K1708` line-side census: `1,1,0,0,12,0,0,1,1`) |
| labelled covers total | 60 |
| distinct covers, deduplicated by 400-bit line-index set | **12** (the same 12 in every class, with the same 8-orbit subsets) |
| size of each cover / point load histogram | 200 distinct isotropic lines / `{4: 400}` |
| covers that split into two 100-line 2-covers | **0** |
| covers proved unsplittable | **12 / 12** |
| solver timeouts / unknown | **0** |
| exact orbit-count certificate | all 12: some orbit-count coordinate is forced to 25/2 |
| HiGHS raw MILP (presolve on, and off) | 12/12 `status 2 INFEASIBLE` (each < 0.25 s) |
| HiGHS aggregate orbit MILP (8 integer vars) | 12/12 `status 2 INFEASIBLE` (each < 0.04 s) |
| disjoint unordered pairs among the 12 covers | 6, exactly the 6 complement pairs |
| any invariant cover containing or disjoint from Y0 / seed1 / seed2 | none |
| independent re-verification (`verify_all.py`) | **ALL 483 CHECKS PASS** |

## 1. What was extracted, and why 60 labelled covers are only 12 sets

`extract_covers.py` imports the tracked `class_census.py` (hash recorded in the output),
rebuilds the geometry for each class, and asserts against
`output/class_resolved_census.json` for every class: the characteristic polynomial,
the invariant-form solution dimension (2), the 16×25 orbit sizes, the 16×16 orbit-count
matrix `N`, and both census tables.

A key fact found on the way: the returned invariant form is **the same matrix for all
five classes**,

```
J = [[0,4,5,1],
     [3,0,6,1],
     [2,1,0,0],
     [6,6,0,0]]   (mod 7)
```

and the five generators are powers of one and the same matrix:
`g_2 = g_1^2`, `g_3 = g_1^3`, `g_6 = g_1^6`, `g_9 = g_1^9` (asserted exactly). Hence all
five classes are generators of the **same cyclic subgroup `S = <g_1>` of order 25**;
their geometries, points, lines and line orbits coincide, and the 16 point orbits and
16 line orbits coincide. (The five elements are still distinct conjugacy classes —
their characteristic polynomials differ — but they generate the same `S`.)

The line-side m=4 census condition is: choose 8 of the 16 line orbits `O_k` such that
`sum_{k in T} N[k][j] = 4` for every point orbit `j`. There are exactly 12 such subsets
`T` in each class, and they are the same 12 in all five classes. Each cover is the
union of its 8 line orbits, 200 distinct lines; direct recomputation from the 400-point
incidence gives point-load histogram `{4: 400}` for every cover. All 60 labelled covers
are stored in `per_class`, and the 12 distinct sets are `covers[c00..c11]`.

## 2. Split decision: every cover is unsplittable

A split of `C` into two 2-covers is the same as a subset `H ⊂ C` with every point load
exactly 2: then `C \ H` automatically also has load `4 - 2 = 2`, size 100, and the two
halves are disjoint with intersection 0.

### 2a. Exact orbit-count integrality certificate (primary proof)

Let `S = {T_1,...,T_8}` be the 8 selected line orbits of a cover `C`, `O_k` the line
orbit, `Q_j` the 16 point orbits (each of size 25). Suppose `H ⊂ C` is any 2-cover, not
assumed `S`-invariant. Put

```
u_k = |H ∩ O_k|  ∈ {0,1,...,25}.
```

For each point orbit `Q_j`, count incidences `(x, L)` with `x ∈ Q_j`, `L ∈ H`, `x ∈ L`:

* on the point side every `x` lies on exactly 2 lines of `H`, so the count is `25·2 = 50`;
* on the line side every line `L ∈ O_k` meets `Q_j` in exactly `N[k][j]` points
  (checked directly for every line of every orbit), so the count is `sum_k u_k N[k][j]`.

Therefore the integer vector `u` must satisfy

```
M u = 50·1,        M[j][k] = N[T_k][j]   (16 × 8 integer matrix).
```

Each column of `M` sums to 8 (each line orbit meets 25·8 points), hence `M·1 = 4·1`
and `u0 = (25/2)·1` is the real solution `M u0 = 50·1`. Solving `M` exactly over `Q`
(sympy `Matrix.rank()`, `nullspace()`), the full real solution set is
`u = (25/2)·1 + sum_t θ_t b_t`, where `b_t` is a primitive integer basis of `ker_Q M`.
The coordinates outside the union of the supports of the `b_t` are **fixed to 25/2 in
every real solution**. Since `u_k` must be an integer, no `H` exists — regardless of
bounds, and regardless of whether `H` is `S`-invariant. The certificate is exact
rational linear algebra, independent of any solver.

| cover | selected line orbits `T` | complement | rank `M` | primitive integer kernel basis (positions 0..7 in `T`) | coordinates forced to 25/2 |
|---|---|---|---|---|---|
| c00 | 0,1,5,6,9,10,12,15 | c11 | 8 | — | all 0..7 |
| c01 | 0,2,4,6,11,12,13,15 | c10 | 7 | `e0 - e1` | 2,3,4,5,6,7 |
| c02 | 0,2,4,6,11,12,14,15 | c09 | 7 | `e0 - e1` | 2,3,4,5,6,7 |
| c03 | 0,2,5,7,10,13,14,15 | c08 | 6 | `e0 - e1`, `e5 - e6` | 2,3,4,7 |
| c04 | 0,2,5,8,10,13,14,15 | c07 | 6 | `e0 - e1`, `e5 - e6` | 2,3,4,7 |
| c05 | 0,3,4,7,8,11,13,14 | c06 | 6 | `e3 - e4`, `e6 - e7` | 0,1,2,5 |
| c06 | 1,2,5,6,9,10,12,15 | c05 | 8 | — | all 0..7 |
| c07 | 1,3,4,6,7,9,11,12 | c04 | 8 | — | all 0..7 |
| c08 | 1,3,4,6,8,9,11,12 | c03 | 8 | — | all 0..7 |
| c09 | 1,3,5,7,8,9,10,13 | c02 | 7 | `e3 - e4` | 0,1,2,5,6,7 |
| c10 | 1,3,5,7,8,9,10,14 | c01 | 7 | `e3 - e4` | 0,1,2,5,6,7 |
| c11 | 2,3,4,7,8,11,13,14 | c00 | 6 | `e3 - e4`, `e6 - e7` | 0,1,2,5 |

So: ranks `8,7,6` occur 4 times each; every cover has `M` row sums 4; every kernel
basis vector is supported on a disjoint orbit pair and vanishes on the listed fixed
coordinates; at least one coordinate (indeed 8, 6 or 4 of them) is 25/2 in every real
solution. This alone rules out any 2-cover `H ⊂ C`.

An equivalent parity phrasing: `w = 2u - 25·1` is an integer kernel vector with all
coordinates odd; in the rank-deficient cases every rational kernel vector vanishes on
at least four coordinates, so no all-odd kernel vector exists (rank-8 cases have trivial
kernel).

### 2b. HiGHS corroboration (scipy 1.18.0 `scipy.optimize.milp`)

| model | variables / rows | status for all 12 covers | timing |
|---|---|---|---|
| raw split MILP: `A x = 2·1`, `x ∈ {0,1}^200`, presolve on | 200 binary / 400 equalities, 1600 nonzeros | **INFEASIBLE** (status 2), 12/12 | 0.07–0.23 s each |
| same raw MILP, presolve off | same | **INFEASIBLE** (status 2), 12/12 | 0.08–0.19 s each |
| aggregate orbit MILP: `M u = 50·1`, `u ∈ Z^8`, `0 ≤ u ≤ 25` | 8 integer / 16 equalities | **INFEASIBLE** (status 2), 12/12 | < 0.04 s each |
| residual MILP: `min ||M u - 50·1||_1`, integer `u ∈ [0,25]^8`, `sum u = 100` | 40 vars / 17 rows | **OPTIMAL** (status 0), 12/12; optimum `L1 = 8` | < 0.25 s each |

No solver timeout occurred. The raw matrix was checked to have line degree 8 and
point degree 4. `M u = 50·1` with `sum u = 100` has no integer solution; the minimum
`L1` residual is exactly 8 for every cover: the closest integer orbit counts have
total absolute violation 8 across the 16 orbit equations (8 rows by ±1 each for 10
covers, or 4 rows by ±2 each for c01 and c02). Example c00:
`u = (13,12,12,13,12,12,13,13)`, exact residual `(-1,1,-1,1,0,0,0,0,-1,0,-1,0,1,0,0,1)`.
The exact certificate (2a) is the proof; the MILP statuses corroborate it.

### 2c. If a split had existed

The code contains positive-witness extraction (re-solve the 0/1 vector exactly on the
400 points, verify half and complement both `{2:400}` and intersection 0). **No positive
instance was found, so that branch was not triggered**; statements about halves, their
intersections with Y0, graph invariants or a symplectic map from Y0 are therefore
vacuous. No PSp(4,7) search was performed because the set of halves is empty. In
particular, no invariant cover `C` contains any subset with point loads 2; a fortiori
no 100-line half is (or is not) a PSp(4,7) image of Y0.

Scope: this decides the 12 invariant covers arising from the order-25 subgroup `S`. It
does **not** claim anything about non-`S`-invariant 4-covers, other q, or the general
Y0-to-m=4 extension problem beyond the facts in §3.

## 3. Negative structural facts

All recorded in `output/structure.json`.

### 3a. Intersections and disjointness of the 12 invariant covers

The 12×12 line-intersection matrix is stored. Off-diagonal intersection sizes have
histogram

```
0: 6   25: 6   100: 48   175: 6      (66 unordered pairs)
```

Each intersection is exactly the union of the line orbits shared by the two orbit
subsets, so every size is a multiple of 25. The 6 disjoint pairs are exactly the 6
complement pairs `(c00,c11), (c01,c10), (c02,c09), (c03,c08), (c04,c07), (c05,c06)`
(complement of an m=4 cover is an m=4 cover in the same class). Each cover has one
disjoint partner (its complement), one partner meeting it in 25 lines, eight meeting
it in 100 lines, and one meeting it in 175 lines. No non-complement disjoint pair
exists. Since the 12 sets are shared by all five classes, the same statement holds
for the 60 labelled ones.

### 3b. Relation to Y0 and the seed 2-covers

The known line-side 2-covers used are the ones that verify `{2:400}` on the wplane
line list: `Y0` (`dual_q7_m2.json`, K2903), `q7_m2_extend_m2.json` (same set as Y0),
`seed1` and `seed2` (`sample_extend.py`). After translating to the census indexing
(explicit `T`, §4) all four verify `{2:400}` again; the three distinct sets are
`Y0 = extend_m2`, `seed1`, `seed2`.

| known 2-cover | `|C ∩ Y|` for the 12 invariant covers (sorted) | contained in some C? | disjoint from some C? | S-invariant? | `|gY ∩ Y|` |
|---|---|---|---|---|
| Y0 (alias extend_m2) | 46,47,49,49,50,50,50,50,51,51,53,54 | no (max 54 < 100) | no (min 46 > 0) | no | 18 |
| seed1 | 41,44,45,47,47,49,51,53,53,55,56,59 | no | no | no | 23 |
| seed2 | 35,44,45,48,48,48,52,52,52,55,56,65 | no | no | no | 18 |

Consequences:

* no invariant m=4 cover contains a known 2-cover, and none is disjoint from one; a
  disjoint union with a complement (which would be an extension witness) does not occur;
* Y0 overlaps every invariant cover in 46–54 of its 100 lines, close to the random
  expectation 50, with intersection point loads 0/1/2 (stored per cover); it has no
  privileged relation to any of the 12;
* since each `C` is `S`-invariant, `|g^i(Y0) ∩ C| = |Y0 ∩ C|` for all 25 images, so no
  `S`-image of Y0 is contained in or disjoint from any `C` either;
* the 25 `S`-images of each known 2-cover are all distinct; for Y0 the 24 non-identity
  images meet Y0 in 17–30 lines (distribution `{17:4, 18:4, 20:4, 23:4, 25:2, 29:4, 30:2}`),
  and similarly for seeds: all 625 ordered pairs inside each orbit family and between
  every pair of the three families intersect (0 disjoint pairs). Thus no union of two `S`-images of
  these covers is a 4-cover.

This does not settle whether a non-invariant 4-cover extends Y0; it only removes the
12 invariant covers and their S-translates from the search space. The `m4` obstacle for
Y0 in `w37-3ovoid-satcl-20261205` remains open in general.

Other w37 files with 100-element integer lists are **not** line-side 2-covers in the
wplane indexing: the `w37-3ovoid-plane-20261205/output/q7_m2_milp_{lineonly,plane,polar}.json`
store 100 *points* (point-side 2-ovoids), and `w37-3ovoid-sat-20261204/output/m2_minicard.json`
fails the line-load check in both wplane and w37geo indexing. They are excluded from
the known line-cover table. The list of known line-side 2-covers is what was verified
here, not an exhaustive census.

### 3c. Orbit-union constraints and the invariant spread

* For each cover, among all `2^8 = 256` subsets of its 8 line orbits, **none** is a
  2-cover (loads 2 everywhere). Globally the line-side m=2 census is 0, so no
  `S`-invariant 2-cover exists at all. The stronger statement of §2a is that even
  non-invariant subsets cannot be 2-covers.
* The unique `S`-invariant spread (`m=1`, line-side count 1) consists of line orbits
  `[3,15]`, 50 lines, point loads `{1:400}`. It meets every invariant m=4 cover in
  exactly 25 lines (never 50), so none contains it. (If `C` contained it, `C \ spread`
  would be an `S`-invariant 3-cover, contradicting the line-side m=3 census count 0.)

### 3d. Collinearity graph baseline (for future half comparisons)

The Y0 line-intersection graph is 8-regular on 100 vertices, 400 edges, connected;
adjacent pairs always have 0 common neighbours (400 pairs); skew pairs have common
neighbour histogram `{0:2422, 1:1592, 2:416, 3:104, 4:16}` (total 4550 skew pairs;
the other 400 pairs are edges).
Its 100 eigenvalues (rounded to 6 dp, ascending) are stored in `structure.json`; the
largest is 8.0, the smallest ≈ −5.657198. Any future 2-cover half that is a PSp(4,7)
image of Y0 must have the same intersection-graph spectrum and common-neighbour
histograms; no half exists here. (For contrast, the 200-line collinearity graph of
each invariant m=4 cover is 24-regular, as expected: 8 points per line × 3 other cover
lines through each point.)

## 4. Line indexing: census vs other w37 scripts

All three models use the same 400 canonical points (sorted lexicographic
representatives of PG(3,7)). Line numbering is "sorted by the sorted 8-tuple of point
indices" in all of them, but the symplectic forms differ, so the **line index does not
label the same geometric line across models**:

| model | form | relation |
|---|---|---|
| census (`class_census.py`) | `J = [[0,4,5,1],[3,0,6,1],[2,1,0,0],[6,6,0,0]]` | identical for all five classes → their line indices agree exactly |
| wplane (`wplane.py`, `Y0`, seeds, satcl) | `J0`: `x0 y2 - x2 y0 + x1 y3 - x3 y1` | different from J; only 3 of 400 line indices coincide with census |
| w37geo (`w37geo.py`) | `Jg`: `x0 y1 - x1 y0 + x2 y3 - x3 y2` | different from both; only 1 of 400 coincides with census; line 0 differs |

Explicit isometry census → wplane (checked `T^T J0 T = J` over GF(7)):

```
T = [[1,1,0,0],
     [0,1,0,0],
     [0,4,5,1],
     [0,0,1,0]]
```

With `y = T x`, `x -> y` maps census lines to wplane lines. The resulting 400-element
line permutations, their inverse, and the census→w37geo variant are stored in
`output/index_map.json`. Therefore Y0's stored wplane indices were carried to census
indices via `wplane_to_census_line` before any intersection was computed; the resulting
census line sets are stored in `structure.json` and re-derived independently in
`verify_all.py`. Claiming Y0's raw indices directly in the census geometry would be
wrong (it would not even be a 2-cover there).

## 5. Files and reproduction

```
cd research/experiments/w37-singer-m4-split-20261225
python extract_covers.py    # ~18 s; rebuilds census, extracts/dedups 12 covers -> invariant_m4_covers.json
python split_test.py        # ~9 s; exact certificates + all MILPs -> split_verdicts.json
python structure.py         # ~9 s; index_map.json + structure.json
python verify_all.py        # ~5 s; independent checks -> verification.log (483 PASS) + verification_summary.json
```

Environment: Python 3.12.13, numpy 2.5.1, scipy 1.18.0 (bundled HiGHS), sympy 1.14.0,
Windows; no extra packages installed. Inputs are read-only tracked files; their sha256
are in the outputs: `class_census.py 37e74492…`, `class_resolved_census.json
4500dd15…`, `wplane.py 1b853576…`, `w37geo.py f9096136…`, `dual_q7_m2.json 59970047…`.

| file | role |
|---|---|
| `common.py` | GF(7) linear algebra, census rebuild/assertions, symplectic-basis isometry, incidence verification |
| `extract_covers.py` | extraction and deduplication of the 12 covers |
| `split_test.py` | exact orbit-count certificate, raw/aggregate/residual HiGHS models |
| `structure.py` | index map, intersections, known 2-covers, spread, graph baseline |
| `verify_all.py` | independent verification of all saved outputs |
| `output/invariant_m4_covers.json` | 12 covers (lines, orbits, complements, per-class provenance), N, orbits, geometry lines/points, hashes |
| `output/index_map.json` | explicit `T` matrices and line permutations census ↔ wplane ↔ w37geo |
| `output/split_verdicts.json` | per-cover certificate (M, rank, kernel, forced coordinates), all MILP statuses/timings, witnesses (none) |
| `output/structure.json` | intersection matrix, disjoint pairs, known 2-covers in census indexing with intersections, orbit stats, spread, Y0 graph baseline |
| `output/run_extract.log`, `run_splits.log`, `run_structure.log`, `verification.log`, `verification_summary.json` | run logs and independent verification evidence |

`verify_all.py` re-checks from the saved data: provenance hashes; all 400 stored lines
are J-isotropic on all 28 pairs; line/point orbits; recomputed N; every cover's 200
lines, exact `{4:400}` loads, orbit-union and complement; order 25, J-symplecticity
and invariance of every cover under all five `g_a`; every certificate (M row sums,
rank, kernel vectors, forced coordinates, `M·(25/2)·1 = 50·1`); fresh HiGHS runs (12/12
raw and aggregate INFEASIBLE); residual witnesses exact L1 = 8; the isometry and line
permutation; translation of the original Y0/seed JSONs; all structure numbers and Y0
graph invariants.

## 6. Scope and honesty notes

* Exact finite facts only for the 12 distinct `S`-invariant line-side m=4 covers of
  W(3,7) associated with the order-25 cyclic subgroup `S`; five classes are five
  generators of the same `S`, verified by matrix identities.
* The unsplittability proof is exact rational algebra and does not rely on solver
  correctness. HiGHS statuses are corroboration; no timeout or floating ambiguity
  affected any verdict (residual objective is a secondary quantitative statement, and
  stored integer `u` witnesses were re-evaluated exactly to L1 = 8).
* No positive split witness exists; positive-branch code was not exercised by data.
* "Known 2-covers" = Y0, extend_m2 (=Y0), seed1, seed2 verified in wplane indexing;
  not an exhaustive classification of 2-covers of W(3,7), and no PSp(4,7) orbit
  classification of 2-covers or halves was computed.
* The Y0 m=4 extension problem for arbitrary non-invariant 4-covers remains open; this
  experiment only excludes the 12 invariant covers (and all their S-translates of Y0)
  as extension containers.

## 7. Suggested knowledge-item wording

Draft (Japanese; numbering provisional):

```
title: "W(3,7) の Singer 不変直線側 4-cover は 5 類すべてで同じ 12 個に重複し、そのいずれも 2 つの 2-cover に分割できない: 直線軌道カウント M u = 50·1 が座標 25/2 を強制する整数性障害"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- no Singer-invariant m=4 line cover of W(3,7) splits into two 2-covers
- the 60 class-labelled Singer-invariant 4-covers are only 12 distinct line sets
- ranking of orbit-count matrices for the 12 invariant m=4 covers: ranks 8,7,6 occur four times each
- Y0 intersects every invariant m=4 cover in 46..54 lines
relations:
- related K1708: "K1708 の 5 類×12 個の直線側 m=4 解を明示抽出すると、5 類は同じ位数 25 部分群 S の生成元で、J・点・直線・軌道・N が同一、12 個は全類共通の 12 線集合に重複する。K1708 の『類ごとに 12』は正しく、本項はその重複と非分割性を追加する"
- related K2903: "Y0 を明示同型 T で census 索引に移すと各不変 4-cover との交差は 46..54 本、0 本も 100 本もない。Y0 は不変 4-cover に含まれず、補集合にも含まれない"
- related K2947: "Y0 を拡張する 4-cover が Singer 不変である可能性は 12 個すべて非分割で排除される。非不変 4-cover の存在は未決のまま"
scope: "W(3,7) の位数 25 部分群 S に不変な直線側 m=4 cover 12 個の分割可否。各 cover C の任意の部分集合 H（S 不変でなくてよい）について、直線軌道カウント u_k が M u = 50·1（16×8）を満たすが、実解空間で 8/6/4 個の座標が 25/2 に固定され整数解なし。よって 2-cover 部分集合は存在しない。非不変 4-cover、一般の q、PSp(4,7) による 2-cover の分類は扱わない。"
evidence: |
  (1) 5 類の g_a は g_1^a (a=1,2,3,6,9) で同一部分群、J は同一。12 個の 8 軌道部分集合は全類共通。
  (2) 各 C (200 直線) の点荷重は {4:400}。H⊂C が荷重 2 なら u_k=|H∩O_k| は M u=50·1 を満たす。
      ランクは 8(4 個),7(4 個),6(4 個)。すべての実解で少なくとも 1 座標（実際 8/6/4 個）が 25/2、整数不可能。
  (3) 生 MILP 200 binary/400 等式は 12/12 INFEASIBLE（presolve on/off とも 0.25 s 未満、タイムアウト 0）。
      集約 8 整数 MILP も 12/12 INFEASIBLE、整数 L1 残差最小は全 12 個で 8。
  (4) 12 個の交差分布は {0:6,25:6,100:48,175:6}、素な組はちょうど 6 個の相補ペア。
      Y0 との交差は 46..54、seed1 は 41..59、seed2 は 35..65、含む/素はない。
  (5) 独立検証 verify_all.py は 483 項目すべて PASS。
```

If a shorter proposition-style title is preferred:

> "No Singer-invariant m=4 line cover of W(3,7) is the disjoint union of two 2-covers:
> the five order-25 classes yield only 12 distinct covers, and an exact orbit-count
> integrality obstruction (a coordinate forced to 25/2) excludes every 2-cover subset."
