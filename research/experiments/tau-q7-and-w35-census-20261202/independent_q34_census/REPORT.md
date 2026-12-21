# Exact census of minimum blocking sets in W(3,3) and W(3,4)

Independent census for the `tau-q7-and-w35-census-20261202` campaign.
Directory: `research/experiments/tau-q7-and-w35-census-20261202/independent_q34_census/`.
No git commit/push, no PDF/HTML artefacts.

## Setting and method

`W(3,q)`: points = 1-dim subspaces of `F_q^4`, `B(x,y) = x0y1 - x1y0 + x2y3 - x3y2`,
lines = totally isotropic 2-spaces (`q+1` points). `q=4` uses `F_4 = F_2[t]/(t^2+t+1)`
(elements `0,1,2=t,3=t+1`, addition = xor), `q=3` uses `F_3`.

Reduction used everywhere: fix a spread `S` (`q^2+1` pairwise disjoint lines covering
all points). Every blocking set `C` meets every spread line, so for `|C| = q^2+1+m` the
`q^2+1` positive class counts sum to `q^2+1+m`, forcing `m` "extras" (for `m=1`: exactly
one doubled class, `C = T u {e}`, `e` not in `T`). The spread lines are lines of the GQ,
so this is complete for *every* spread; we re-ran each census on 3 independent spreads
(canonical + 2 pseudo-random, `wq.W3.find_spread(seed=...)`).

Enumeration engines:
* `W3.transversals(spread, forbidden=...)` - class DFS with "line still meetable" counters
  (used for `q=3, m=1`).
* `W3.transversals_fast(spread, fixed=...)` - same plus **pairwise non-collinearity**
  propagation. Sound for `m=0` because a full solution has `(q^2+1)(q+1)` incidences on
  `q^3+q^2+q+1` lines, hence exactly one point per line, hence no two chosen points are
  collinear. Used for `q=4`.
* `W3.all_spreads()` - exact cover over lines (independent of the transversal machinery).

## 1. q = 3: tau = 11 = q^2+1+1 (m = 1)

Geometry: 40 points, 40 lines, canonical spread = 10 classes of 4 points.

**Result: exactly 360 eleven-point blocking sets.**

* Every one of the 40 choices of the extra point `e` was run; the three spreads give the
  same 360 sets (set equality, not just equal counts).
* Representation count: 720 `(e,T)` pairs in total per spread = `2 x 360`, exactly as
  predicted (a set with doubled class `L` has 2 representations: either point of
  `L cap C` can play the role of `e`).
* `m = 0` (10-point transversals = would-be ovoids): **0** - consistent with `q` odd
  (no ovoid in `W(3,3)`).
* Line histogram: **uniform**. All 360 sets have exactly `36` lines meeting them in 1
  point and `4` lines meeting them in 2 points; no 0-, 3- or 4-secants:

  | histogram | count |
  |---|---|
  | n1 = 36, n2 = 4, n3 = 0, n4 = 0 | 360 |

  (`11 x 4 = 44 = 36 + 2*4` incidences on 40 lines - consistent.)
* Double pencil type (K1483, `D(x,y) = perp(x) u perp(y)`, `x != y` collinear):
  * 240 collinear pairs; always `|perp(x)| = 13`, `|D| = 22 = 2q^2+q+1`, `|U| = |W| = 9`
    (`U = perp(x) - L`, `W = perp(y) - L`, `L = xy`);
  * the `U`-`W` collinearity graph is always `q = 3` disjoint `K_{3,3}` (shape
    `((3,3),(3,3),(3,3))` for all 240 pencils), and each `K_{3,3}` side is exactly a
    PG-line through `y` (resp. `x`) inside `perp(x)` (resp. `perp(y)`), minus the apex;
  * each double pencil carries exactly `2^q - 2 = 6` equality sets
    `S(T) = (L - {x,y}) u (u_{t in T} U_t) u (u_{t notin T} W_t)`, `1 <= |T| <= q-1 = 2`,
    of size `(q-1) + q*q = 2 + 9 = 11`;
  * for **every** pencil, the census sets contained in `D(x,y)` are *exactly* those 6
    (0 pencils disagree); the union over all 240 pencils is exactly the 360 census sets;
  * each 11-set is contained in **exactly 4** double pencils, and
    `240 * 6 = 1440 = 360 * 4`.
  * Hence **all 360 minimum blocking sets are of double pencil type** - the q=3 minimum
    blocking sets are exactly the K1483 equality family, and the census provides an
    independent, exhaustive proof of that classification at q=3 (no other 11-point
    blocking set exists).
* Bookkeeping note on the "2 + 3*1 + 3*2 = 11" formulation: the verified decomposition is
  `11 = (q-1) + q*q = 2 + 9` (2 forced points on `L - {x,y}`, plus three whole `K_{q,q}`
  sides of size `q = 3`), and the per-pencil set count is `2^q - 2 = C(3,1) + C(3,2) = 6`.
  The numbers 2, 3 and 6 all appear, but they are `(q-1)`, `q`, `2^q-2`, not
  `2 + 3*1 + 3*2`.
* Example set (point indices, `results_q3_double_pencil.json`):
  `[0,1,2,5,7,9,11,12,18,27,36]`, its 4 two-secant lines
  `[0,4,5,6], [1,4,7,10], [2,4,8,12], [3,4,9,11]` all pass through the point `4`.

**Novelty flag: 360 is, to our knowledge, not in the literature - this exact count (and
the "every minimum blocking set is a double-pencil equality set" statement) is a new
number produced here. It is a finite exhaustive computation, not a hand proof; the
matching of `240*6/4 = 360` with the K1483 classification is a consistency check, not a
substitute for the enumeration.**

Perfect regularity of the family (all 40 points and all 40 lines equivalent):

| invariant | value |
|---|---|
| sets through a fixed point | 99 for all 40 points (`360*11/40 = 99`) |
| lines that are 1-secants of a fixed set | 36 |
| lines that are 2-secants of a fixed set | 4 |
| sets for which a fixed line is a 1-secant | 324 for all 40 lines |
| sets for which a fixed line is a 2-secant | 36 for all 40 lines |
| transversals per extra point `e` | 18 for all 40 choices (`40*18 = 720 = 2*360`) |


## 2. q = 4: tau = 17 = q^2+1 (m = 0) - the 17-point blocking sets are the ovoids

Geometry: 85 points, 85 lines (spread = 17 classes of 5 points).

**Result: exactly 120 ovoids - reproduces the known number 120.**

* Three independent spreads each give the same 120 sets.
* Every set: size 17, blocking, and meets **every one of the 85 lines in exactly one
  point** (so each is an ovoid; `17*5 = 85` incidences force this).
* Number of ovoids through a fixed point: `24` for **all** 85 points;
  `85 * 24 = 2040 = 120 * 17`.
* Independent algorithm: exact-cover enumeration of **all spreads** of `W(3,4)` gives
  **120** (1934 search nodes, 0.1 s). For `q` even `W(3,q) = Q(4,q)` is self-dual, so
  #ovoids = #spreads; two unrelated algorithms agree on 120.
* Equivariance (completeness test): 6 random products of symplectic transvections
  `tau_a(x) = x + B(x,a)a` (each verified to map lines to lines) permute the 120 ovoids;
  a missing ovoid would almost surely be exposed. Same test passes for the 360 q=3 sets.

## 3. Independent ILP verification (scipy.optimize.milp / HiGHS)

Binary `x_p`, `sum_{p in L} x_p >= 1` for all 85 (resp. 40) lines, minimise `sum x_p`.

| q | points x lines | ILP optimum | k <= tau-1 | k <= tau |
|---|---|---|---|---|
| 3 | 40 x 40 | **11** (0.13 s, HiGHS Optimal) | k <= 10: **Infeasible** (0.38 s) | k <= 11: feasible (0.13 s) |
| 4 | 85 x 85 | **17** (0.08 s, HiGHS Optimal) | k <= 16: **Infeasible** (0.02 s) | k <= 17: feasible (0.02 s) |

HiGHS reports `model_status = Infeasible` for the capped models, i.e. exact proofs, and
the returned 11- and 17-point solutions were re-checked to be blocking.

## 4. Summary table

| q | tau | # minimum blocking sets | method | status |
|---|---|---|---|---|
| 3 | 11 | **360** | spread-transversal DFS (m=1, 3 spreads) + K1483 double-pencil classification (240 x 6 / 4) + ILP | exact & complete; **360 = new number** |
| 4 | 17 | **120** | spread-transversal DFS (m=0, pairwise-non-collinearity propagation, 3 spreads) + all-spreads exact cover + ILP | exact & complete; matches known 120 |

Checks that passed: 3 spread choices per q with identical families; per-point incidence
counts; every counted set blocking (and for q=4 exactly one point per line); random
symplectic equivariance; ILP infeasibility for `tau-1`.

## 5. Running times (wall clock, Windows, single core per job, up to 3 concurrent jobs)

| step | time |
|---|---|
| q=3 geometry build | 0.11 s |
| q=3 census, 3 spreads (enumeration only) | 2.50 s / 4.50 s / 1.46 s (8.78 s total incl. dedup, histograms) |
| q=3 m=0 check (no ovoid) | 0.06 s |
| q=3 double-pencil analysis (240 pencils, all components, 1440 generated sets) | 0.56 s |
| q=4 geometry build | 0.03 s |
| q=4 census per spread (enumeration) | 0.18 s / 0.27 s / 0.18 s |
| q=4 per-point ovoid counts (85 runs) | 4.63 s |
| q=4 all-spreads exact cover (independent 120) | 0.10 s |
| ILP q=3 (opt / k<=10 / k<=11) | 0.13 s / 0.38 s / 0.13 s |
| ILP q=4 (opt / k<=16 / k<=17) | 0.08 s / 0.02 s / 0.02 s |

A naive spread-transversal DFS for q=4 (no pairwise non-collinearity propagation) was
abandoned after >90 s CPU; adding that propagation reduced it to 0.2 s.

## 6. Files and reproduction

```
wq.py                    geometry: field tables, points, lines, spread, transversals,
                         transversals_fast, all_spreads, perp, projective_line
census_q3.py             -> results_q3.json         (360 sets, histograms, spread runs)
analyze_q3.py            -> results_q3_double_pencil.json  (K1483 structure, 6 per pencil)
stats_q3.py              per-point / per-line regularity invariants
census_q4.py             -> results_q4.json         (120 ovoids; --all-spreads optional)
all_spreads_q4.py        -> log_allspreads.txt      (independent 120 spreads)
ilp_q34.py               -> results_ilp.json        (HiGHS exact tau, infeasibility)
verify_equivariance.py   -> results_equivariance.json (random Sp(4,q) permutation check)
log_q3.txt log_q3_dp.txt log_q4.txt log_ilp.txt log_equiv.txt log_allspreads.txt
```

Reproduce (from this directory, Python 3.12.13, scipy 1.18.0, numpy 2.5.1):

```
python census_q3.py
python analyze_q3.py
python census_q4.py            # ~6 s
python all_spreads_q4.py       # independent count of 120
python ilp_q34.py
python verify_equivariance.py
```
