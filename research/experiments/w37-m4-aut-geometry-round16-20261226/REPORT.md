# REPORT — geometric realization of high-order graph Aut of explicit m4 covers

## 1. Question and scope

Tracked m4 asymmetry census artifacts showed high-order abstract graph automorphism groups for
some new covers: `r10only82` orders up to 60 and `r11new236` one order-24 pair. Are these abstract
H actually induced by projective/symplectic maps `M in GSp(4,7)` (or duality), or exotic?
And if geometric, do they give new H-invariant line-side 2-covers?

Scope tested exhaustively for graph Aut: all `r10only82` masks with `|Aut| >= 12` (20 masks) and
all `r11new236` masks with `|Aut| >= 12` (2 masks). Lower-order masks were not re-analysed here
(round10/11 lower orders <=8; r11new236 remaining orders 1,2,4).

## 2. Method

1. **Geometry**: `wplane.points_lex(7)` gives 400 canonical projective point vectors in F7^4;
   `wplane.build(7)['iso_lines']` gives 400 sorted isotropic lines. Symplectic form is
   `J = [[0,0,1,0],[0,0,0,1],[6,0,0,0],[0,6,0,0]]`; `x^T J y = x0 y2 - x2 y0 + x1 y3 - x3 y1`.
   Mask bit `l` = line index `l` (verified by `common.check_cover`: 200 lines, loads `{4:400}`).
2. **Graph Aut**: `common.enumerate_isomorphisms` (joint colour refinement + exhaustive
   individualisation, exact final adjacency check) on the 200-vertex selected-line graph and on
   the coloured 600-vertex bipartite incidence graph (line vertices 0..199 color0, point vertices
   200+p color1). Exact counts agree with tracked C census on all 22 rows, both graphs, complete
   trees, Python nodes identical (A5 rows 261/281; S4 rows 225/201 for r11new236). Every line-graph
   aut lifts to the bip aut, and orders are equal, so both graph actions identify the same H.
   Permutation-order histograms give A5 for order60 and S4 for order24.
3. **Projective realization**: frame `e0=(1,0,0,0), e1=(0,1,0,0), e2=(0,0,1,0), e3=(0,0,0,1),
   s=(1,1,1,1)` (point labels 57,8,1,0,114). For each `h in H`, take canonical images `v_i` of
   the four basis points and `w` of s. Any linear M must have columns `c_i v_i`; normalise
   `c0=1` and test all `6^3=216` ratios `(c1,c2,c3)` such that `v0+c1 v1+c2 v2+c3 v3` is
   proportional to w. Each candidate M is checked on **all 400 projective points**:
   `canon(M v_p) = canon(v_{h(p)})`. Unique ratio found for every element (one projective matrix
   per h). Because q=7 is prime, semilinearity adds nothing beyond linearity.
4. **Symplectic/similitude test**: compute `M^T J M`; require it equal `lambda J` with lambda
   nonzero. If lambda is a square (1,2,4) the projective class has a representative in Sp(4,7);
   nonsquare lambda would be the other PGSp/PSp coset. Both are inside GSp/PGSp; both accepted.
   Correlation/duality: any correlation of W composed with the symplectic polarity induces a
   collineation of W and acts on isotropic lines like that collineation, so the point-action test
   already covers correlations; a purely abstract duality cannot act as a permutation on the
   400 points unless it is such a composition, and here H acts faithfully on points and is
   already fully in PSp*. No separate non-geometric duality action is needed/observed.
5. **Orbit 2-cover**: from each reconstructed matrix/point permutation, compute its permutation
   of all 400 isotropic lines (image line = sorted images of its 8 points; verified bijective).
   Union-find gives H-orbits. Binary CP-SAT on orbit variables with exact point equations
   `sum_o cnt[o,p] y_o = 2`; enumerate all solutions with no-good cuts until INFEASIBLE. Also
   minimise `sum_p |load_p-2|` with integer deviations. Every positive would be verified directly
   as 100 distinct lines loads `{2:400}` and profiled; none occurred.

## 3. Results: all high-order graph Aut are geometric

All 22 covers: `pgl_realized = gsp_realized = psp_scalar_realized = |H|`. Total 888 group
elements, 0 failures, unique projective matrix per element.

| source | canonical/complement idx | `|H|` | group | origin of both masks |
|---|---|---:|---|---|
| r10only82 | 7 / 74 | 60 | A5 | closure_extra12 |
| r10only82 | 12 / 69 | 60 | A5 | closure_extra12 |
| r10only82 | 15 / 66 | 60 | A5 | closure_extra12 |
| r10only82 | 19 / 62 | 60 | A5 | base162 |
| r10only82 | 22 / 59 | 60 | A5 | base162 |
| r10only82 | 21 / 60 | 24 | S4 | base162 |
| r10only82 | 26 / 55 | 24 | S4 | base162 |
| r10only82 | 29 / 52 | 24 | S4 | base162 |
| r10only82 | 38 / 43 | 24 | S4 | base162 |
| r10only82 | 32 / 49 | 24 | S4 | closure_extra12 |
| r11new236 | 42 / 193 | 24 | S4 | brand_new, classes34/35 |

Origins summary: order60 = 6 `closure_extra12` masks (pairs 7,12,15) + 4 `base162` masks
(pairs 19,22). Order24 r10only82 = 8 `base162` + 2 `closure_extra12` (pair32); r11new236 pair42
both brand-new. The authoritative per-mask list is `results/high_order_summary.tsv`.

Matrix convention: row-major M, point vector v as canonical tuple from `points_lex(7)`, action
`v -> M v mod 7`, `M^T J M = lambda J`.

Examples of normalized independent generators from `results/generators_and_groups.json`
(every mask has its own explicit generators; full matrices of every element are in `work/`):

* r10only82 idx7 (A5, |H|=60), generators `h=[1,3]` of permutation orders [3,2]:
  `M1=[[1,0,0,0],[0,4,0,0],[0,0,1,0],[0,0,0,2]]`, lambda1=1, proj order3;
  `M2=[[1,4,1,1],[3,6,1,2],[1,3,6,4],[3,4,3,1]]`, lambda2=4, proj order2.
* r10only82 idx21 (S4, |H|=24), generators `h=[1,3,6]` orders [3,2,3]:
  `M1=[[1,0,0,0],[0,4,0,0],[0,0,1,0],[0,0,0,2]]`, lambda=1, order3;
  `M2=[[1,0,4,0],[0,0,0,2],[1,0,6,0],[0,6,0,0]]`, lambda=2, order2;
  `M3=[[1,3,4,3],[4,6,6,0],[2,4,6,5],[2,0,2,2]]`, lambda=1, order3.
* r11new236 idx42 (S4), generators `h=[1,2]` orders [4,3]:
  `M1=[[1,6,1,1],[3,4,0,0],[4,6,1,1],[0,6,0,1]]`, lambda=4, order4;
  `M2=[[1,0,0,0],[0,6,0,1],[2,6,1,1],[1,6,0,0]]`, lambda=1, order3.

All lambdas observed across all 888 elements are in {1,2,4}, all squares: each projective element
can be scaled into Sp(4,7). Thus H <= PSp(4,7) as a projective permutation group; in particular
H=A5/S4 subgroups exist geometrically. Since the graph Aut is an upper bound for the geometric
setwise stabilizer and every graph aut is realized, the geometric stabilizer equals H exactly.

## 4. Results: no H-invariant 2-cover; defect minimum 80

| H | masks | orbits on 400 lines | orbit sizes | C orbits | H-invariant 2covers | min defect |
|---|---:|---:|---|---:|---:|---:|
| A5 | 10 | 14 | `5^2,20^6,30^3,60^3` | 7 | 0 (exhausted) | 80 OPTIMAL |
| S4 | 12 | 25 | `2^1,6^1,8^7,12^4,24^{12}` | 12 or 13 | 0 (exhausted) | 80 OPTIMAL |

All feasibility solves returned INFEASIBLE immediately after exhaustive no-good-cut enumeration
(zero solutions). All min-defect solves returned OPTIMAL=80. Independent checks: all 10 A5 rows
brute-forced over all `2^14` orbit subsets -> zero exact 2covers, minimum defect 80 (e.g. idx7
best loads `{0:20,2:340,3:40}`); all 22 CP-SAT min-defect subsets recomputed from line incidence
-> defect 80, load histograms in `results/high_order_summary.tsv`. S4 rows rely on CP-SAT's
exact INFEASIBLE/OPTIMAL proof over 25 binary orbit variables.

Y0 sanity: tracked `dual_q7_m2.json` recomputed profile is
`{0:2422,1:1592,2:416,3:104,4:16}` (=Y0-type), and the profile function was validated there.
No valid 2cover arose here, so no profile/orbit positive is claimed.

## 5. Interpretation and limits

* High-order abstract graph Aut in the tested range are **not exotic**: they are genuinely
  geometric A5 (order60) / S4 (order24) collineations, in PSp(4,7). These 22 covers are explicit
  new symmetric m4 covers with large stabilizers, outside the tracked earlier invariant-profile
  catalogs; they could seed further group-orbit or invariant analyses beyond full-H 2covers.
* Negative orbit result only rules out a 2-cover that is a union of orbits of the **full**
  geometric H. A 2-cover with smaller stabilizer inside H, or asymmetric, is not addressed.
* We did not test whether C can split into arbitrary 2covers (out of scope); only full H-orbit
  unions were tested.
* No H-invariant 2cover was found, so task's positive-notify condition was not triggered;
  status message reported the negative and geometric-positive main result.
* Directory ~3 MB; only new scratch files; no commits/tracked edits by this worker.
