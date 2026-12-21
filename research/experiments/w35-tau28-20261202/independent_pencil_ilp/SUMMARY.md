# W(3,5) — is there a 28-point blocking set inside a two-pencil?

**Question.** For `perp(x) = {x} u {p : p collinear with x}` (31 points) and a pair
`{x,y}`, let `P2 = perp(x) u perp(y)`. Decide whether a blocking set `C <= P2` with
`|C| = 28` exists. Separate the collinear and the non-collinear case.

**Answer (short).**

| family | min blocking set inside `P2` | 28 inside the family? |
|---|---|---|
| `x ~ y` (collinear) | **29** | **NO — proved** |
| `x not~ y` | **30** | **NO** |

So the two-pencil family contains **no** 28-point blocking set, for either type of pair,
and the collinear two-pencils are exactly the two-pencils that host a 29-point blocking
set (they reproduce a set with the same line histogram as the known `W29`).

Scope of the proof: it is a statement about sets contained in `perp(x) u perp(y)`.
It does **not** decide the global question "is there a 28-point blocking set in `W(3,5)`";
a global 28-set, if it exists, must simply not be contained in any two-pencil. Since a
28-set has 28 points and any two-pencil that contains it would need min <= 28, the useful
consequence for a global search is: **a 28-point blocking set is contained in no
`perp(x) u perp(y)` whatsoever**, and likewise for every subset of size <= 28.

## Board and pencil facts (`pencil_ilp.py stage1`, `stage1_pencil_facts.json`)

Read from `../w35-close-k1-tau-20261201/independent_tau/board.txt` (156 points, 156 lines,
6 points per line, 6 lines per point, 2340 collinear pairs). Nothing else was imported;
`W29` is the parent's recorded witness and is re-verified here.

* `|perp(x)| = 31` for every point.
* For a representative collinear pair `(77,146)`: `|perp(x) cap perp(y)| = 6`
  (the six points of the line `xy`), so `|P2| = 56`.
* For a representative non-collinear pair `(0,1)`: `|perp(x) cap perp(y)| = 6`
  (`= {x,y}^perp`, the GQ parameter `t+1`), so `|P2| = 56` as well.
  The brief estimated "about 61 points for collinear, 56 for non-collinear"; the exact
  counts are **56 and 56**.
* **Correction to the brief's "lines with no point in the two-pencil":** the census over
  all 12090 pairs shows **every** two-pencil meets **all 156 lines** — 2340/2340 collinear
  and 9750/9750 non-collinear pairs are "covering". No case is trivially infeasible, and the
  `>= 1` constraints are all non-vacuous. (`covering_pair_lists.json` has the pair list.)
* Line/pencil intersection profile for `(77,146)`: 20 lines meet `P2` in 1 point, 125 in
  2 points, 11 in 6 points (`11 = 12 - 1` = the six lines through `x` plus the six through
  `y` minus the shared line `xy`).
* `W29 <= perp(77) u perp(146)`: **verified**; `W29` blocks all 156 lines, histogram
  `{1:145, 2:5, 3:5, 4:1}` (26 collinear pairs inside `W29`, excess 18).

## Scoped cap lemma (`spreads.py`, `fact_cap_bounds.json`) — a proof, not a heuristic

A *spread* is a set of 26 pairwise disjoint lines covering all 156 points; the spread
identity, used below, is

```
sum_{L in S} |C cap L| = |C|        (a spread partitions the points, so each point of C
                                     lies on exactly one line of S)
=>  sum_{L in S} (|C cap L| - 1) = |C| - 26 .
```

If `C` blocks every line then every term `|C cap L| - 1 >= 0`, so each term is at most the
total `|C| - 26`, i.e. **`|C cap L| <= |C| - 25` for every `L` in `S`**. Every line of
`W(3,5)` lies in a spread — verified computationally: the exact-cover enumeration finds
**300 spreads** (complete, 94862 nodes) and each of the 156 lines lies in **exactly 50** of
them (`spreads.json`, no sampling). Hence for a blocking set `C`:

| `|C|` | cap on `|C cap L|` | status |
|---|---|---|
| 28 | **3** | valid (`sum = 2`, so each term `<= 2`) |
| 29 | **4** | valid (`sum = 3`); **cap 3 is false** — `W29` has 4 points on line 122 |
| 30 | 5 | valid (`sum = 4`) |

So the k = 28 `<= 3 per line` cut **is valid**, and `cap3 = True` at k = 28 models exactly
the same feasible sets as the plain model. The k = 29 half is sharp: `W29`'s histogram is
`{1:145, 2:5, 3:5, 4:1}`, i.e. the predicted maximum 4 is attained.

Correction to an earlier draft of this summary: I first reported this cut as invalid using
`W29` as the counterexample. That was wrong — the cap depends on `|C|`, and I applied a
k = 28 statement at k = 29. `fact_cap3_refuted.json` is now a retraction pointing here;
the scoped statement lives in `fact_cap_bounds.json`.

Because the cap is valid, `cap3 = True` at k = 28 is a legitimate model, and its
infeasibility (recorded) is a legitimate proof. The headline runs below are nevertheless
**cap-free** (`cap = None`), which is strictly stronger than needed.

## MILP results (`pencil_ilp.py run <k>`, scipy 1.18.0 / HiGHS)

Variables: one binary per point of `P2` (56 variables). Constraints: `sum_{p in L cap P2}
z_p >= 1` for all 156 lines, and `sum z_p = k`. Zero objective, so a feasible point is
reported as `optimal` immediately; `infeasible` is a genuine presolve/B&B proof.

| family | pair | k | cap | status | s | solution | verified blocking |
|---|---|---|---|---|---|---|---|
| collinear | (77,146) | 27 | – | infeasible | 0.04 | – | – |
| non-collinear | (0,1) | 27 | – | infeasible | 0.03 | – | – |
| collinear | (77,146) | **28** | – | **infeasible** | 0.02 | – | – |
| non-collinear | (0,1) | **28** | – | **infeasible** | 0.02 | – | – |
| collinear | (77,146) | **28** | 3 (valid) | infeasible | 0.01 | – | – |
| non-collinear | (0,1) | **28** | 3 (valid) | infeasible | 0.02 | – | – |
| collinear | (77,146) | 29 | – | **optimal** (control) | 0.02 | 29 | yes |
| collinear | (77,146) | 29 | **4 (valid)** | **optimal** (control) | 0.02 | 29, max line 4 | yes |
| collinear | (77,146) | 29 | 3 (not valid at k=29) | infeasible | 0.01 | – | – |
| non-collinear | (0,1) | 29 | – | infeasible | 0.02 | – | – |
| non-collinear | (0,1) | 29 | 4 (valid) | infeasible | 0.03 | – | – |

Positive control at `k = 29`: the collinear case is feasible and HiGHS returns
`[5, 9, 11, 14, 24, 29, 34, 39, 49, 51, 54, 56, 85, 86, 95, 100, 105, 108, 113, 116,
118, 128, 134, 136, 138, 141, 142, 151, 155]`, a 29-point blocking set inside `P2` with
histogram `{1:145, 2:5, 3:5, 4:1}` — the same profile as `W29`, so the encoding reproduces
the expected double-pencil-like set. The control is repeated with the valid `cap = 4`
(`case_*_k29_cap4.json`): still feasible, again a 29-set with maximum line size 4, i.e.
exactly saturating the spread bound. The non-collinear `k = 29` infeasibility (with and
without cap 4) is not an encoding artefact: the same encoding is feasible for the
collinear pair.

Minimisation version (`min sum z`, `pencil_ilp.py min`) gives the family covering number:

| family | pair | min blocking size | s |
|---|---|---|---|
| collinear | (77,146) | **29** | 0.04 |
| non-collinear | (0,1) | **30** | 0.03 |

## Independent exact confirmation (`verify_min.py reps`)

No solver: every line of `W(3,5)` meets `P2`, so after forcing the points of the
one-point lines and deleting the lines they hit, "blocking set inside `P2`" is exactly a
minimum hitting set on the residual lines (125 edges of size 2 plus 10 hyperedges of size 6
for `(77,146)`; 120 edges of size 2 for `(0,1)`). Solved by branch and bound with a
disjoint-line lower bound, and the resulting witness is re-verified against all 156 lines.

| family | pair | forced | residual | exact min | nodes | witness verified | = HiGHS |
|---|---|---|---|---|---|---|---|
| collinear | (77,146) | 4 | 125 x 2, 10 x 6 | **29** | 233 | yes | yes |
| non-collinear | (0,1) | 6 | 120 x 2 | **30** | 915 | yes | yes |

`29 = 4 + 25` and `30 = 6 + 24`; the branch tree is small enough that exhaustion is a
complete proof of the lower bound, independent of HiGHS.

## Random-pair robustness (`pencil_ilp.py random 28 4`, seed 20261202)

* 8 random **collinear** pairs (4 sampled from the covering pool + 4 arbitrary):
  `k = 28` **infeasible** in all 8.
* 8 random **non-collinear** pairs: `k = 28` **infeasible** in all 8.
* Full census (`verify_min.py census`): **all 2340 collinear pairs** give min = **29**
  (no sampling, no group theory needed); **600 random non-collinear pairs** all give
  min = **30**. 2940 pairs in 42 s.

Justification for fixing representatives, as required: the automorphism group
`Sp(4,5) = PSp(4,5)` of `W(3,5)` is transitive on points and on ordered pairs of
collinear points, and also transitive on non-collinear pairs (classical; `W(3,5)` is a
rank-3 / strongly regular `srg(156,30,4,6)` geometry). So a single representative of each
type suffices **given** that classical fact. That is why the exhaustive collinear census
is worth reporting: for the collinear family the conclusion does not depend on the
transitivity statement at all — all 2340 pairs were checked. For the non-collinear family
the exhaustive statement is not computed (9750 pairs would need ~5 min); the representative
plus a 600-pair random sample (all min = 30) plus transitivity covers it.

## Honest status of each claim

| claim | status | basis |
|---|---|---|
| `|perp(x)| = 31`, `|perp(x) u perp(y)| = 56` for both pair types | verified | direct computation |
| every two-pencil meets all 156 lines | verified, exhaustive | 12090-pair census |
| `W29 <= perp(77) u perp(146)` and blocks | verified | direct computation |
| `sum_{p in L} x_p <= 3` is a valid cut **at k = 28**; at k = 29 the valid cap is 4 | **proved** | spread identity + complete enumeration of all 300 spreads (every line in exactly 50); sharp at k = 29, where `W29` has 4 on line 122 |
| no 28-point blocking set inside a **collinear** two-pencil | **proved** | exact hitting-set exhaustion, **all 2340 pairs** (min = 29); HiGHS agrees on the representative |
| no 28-point (indeed no 29-point) set inside a **non-collinear** two-pencil | proved for `(0,1)`; exhaustive-in-`Sp(4,5)`-orbit + sampled | exact algorithm min = 30 on `(0,1)`; 600 random pairs all 30; transitivity of `Sp(4,5)` |
| global k = 28 for `W(3,5)` | **not decided here** | this experiment only covers sets inside one two-pencil |

Consequence for the global search: a hypothetical 28-point blocking set cannot be
contained in any two-pencil union — e.g. it cannot be a subset of `W29`-type pencils, and
in particular every 28-set must "spread out" beyond every `perp(x) u perp(y)`. Equivalently,
for every pair `{x,y}` a 28-set must contain a point outside `perp(x) u perp(y)`; the
complement of a two-pencil has 100 points, so this is a real restriction but not a
contradiction.

## Files

| file | content |
|---|---|
| `pencil_ilp.py` | board load, perp/pencil construction, pair census, HiGHS models (`stage1`, `run <k> [nocap3]`, `cap <k> <cap>`, `min`, `random <k> <n>`) |
| `verify_min.py` | independent exact minimum blocking size (hitting-set branch and bound), `reps` and `census` |
| `spreads.py` | enumerates all 300 spreads, verifies the spread identity / scoped cap lemma, writes `spreads.json` + `fact_cap_bounds.json` |
| `make_table.py` | regenerates `results_table.md` from the JSONs (single source of numbers) |
| `stage1_pencil_facts.json` | board sizes, pencil sizes, W29 containment, intersection profile, covering census |
| `covering_pair_lists.json` | all 12090 pairs, split by type (all are covering) |
| `case_<family>_x.._y.._k<k>_cap<N>.json` | one file per MILP run (status, message, seconds, solution, verification); `cap3N`/`cap4` in older names, `cap = None` runs have no `_cap` field name change |
| `cases_k<k>_cap<N>.json` | the two runs of that k side by side |
| `cases_min.json`, `case_*_min.json` | minimisation runs |
| `random_pairs_k28.json` | 16 random-pair runs at k = 28 |
| `verify_min_reps.json`, `verify_min_census.json` | independent exact checks and the 2940-pair census |
| `spreads.json` | all 300 spreads (certificates), line incidences 50 each |
| `fact_cap_bounds.json` | the scoped cap lemma, both halves, with the one-line proof |
| `fact_cap3_refuted.json` | **retraction** of the earlier "cap 3 is invalid" claim, pointing at `fact_cap_bounds.json` |
| `results_table.md` | all tables above, regenerated |

Reproduce, in this order:

```sh
python pencil_ilp.py stage1
python pencil_ilp.py run 27 nocap3 ; python pencil_ilp.py run 28 nocap3
python pencil_ilp.py run 29 nocap3 ; python pencil_ilp.py run 28 ; python pencil_ilp.py run 29
python pencil_ilp.py cap 29 4        # positive control with the valid cap 4
python pencil_ilp.py min
python pencil_ilp.py random 28 4
python verify_min.py reps ; python verify_min.py census
python spreads.py ; python make_table.py
```
