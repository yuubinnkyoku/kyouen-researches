# W(3,3) line-free sets: top of the size distribution

Experiment directory: `research/experiments/w33-blocking-20261201/independent_near/`
(reproduction: `python run_all.py`, 91.8 s total on this machine, plus
`python fix_derived.py` which only re-derives the ratio fields of `result.json`).

## Board

Points = 40 one-dimensional subspaces of `F_3^4`; form
`B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 3)`;
lines = 40 totally isotropic 2-spaces (4 points each).
A set is line-free iff no line has all four of its points in the set.

Structure was checked programmatically (`w33_board.py`): 40 points, 40 lines,
4 points per line, 4 lines per point, each point collinear with exactly 12
others, any two points on at most one common line (160 = 40x4 incidences).

Convention: `N(k)` = number of k-point line-free sets.

## Main result

| k  | N(k) | N(k-1)/N(k) | nodes (A) | s = 40-k | blocking sets of size s |
|----|------|-------------|-----------|----------|-------------------------|
| 30 | **0** | inf (N(29)/N(30), N(30)=0) | 1 524 | 10 | **0** |
| 29 | **360** | 29.111111 | 24 884 | 11 | 360 |
| 28 | **10 480** | 18.450382 | 172 246 | 12 | 10 480 |
| 27 | **193 360** | 12.585850 | 838 475 | 13 | 193 360 |
| 26 | 2 433 600 (supplementary) | 8.601065 | 3 028 838 | 14 | 2 433 600 |
| 25 | 20 931 552 (supplementary) | — | 8 314 204 | 15 | 20 931 552 |

* **K = max{k : N(k) > 0} = 29**
* **number of maximum line-free sets = N(29) = 360**
* **first k with N(k) = 0 is k = 30**, and hence `N(k)=0` for every `k >= 30`
  (a line-free k-set with k>30 would contain a line-free 30-subset).
* Minimum blocking set size is 11 (no blocking 10-set), so the maximum
  line-free set has 40-11 = 29 points.

All of k = 25..30 were completed exactly; the requested range k = 27..30 was
completed by two independent exact methods and by a third structural argument.

## Approach (A): complement formulation (primary count)

A k-set is line-free iff its complement (size s = 40-k) meets every line, i.e.
is a blocking set. `approach_a.py` counts blocking sets of exact size s by the
standard uncovered-line search:

* state: chosen points, excluded points, uncovered-line bitmask (40 bits), budget;
* prune `#uncovered > 4*budget` (a new point covers at most 4 lines), prune an
  uncovered line with no undecided point, force an uncovered line with exactly
  one undecided point;
* branch on an uncovered line: case-split on the *first* undecided point of that
  line that belongs to the blocking set. These cases partition the model space,
  so every blocking set is counted exactly once (no inclusion-exclusion needed);
* when all lines are covered, the remaining budget is free:
  `C(#undecided, budget)` completions.

Two branching orders were run (fewest-undecided line, and lowest-index line);
both give identical counts. Node counts and times are in `result.json`; the
size-13 search used 8.4e5 nodes and 1.9 s.

## Approach (B): direct line-free superset search (not completable)

`approach_b.py` grows a set in increasing point order and rejects a partial set
as soon as the newly added point completes a line (only the 4 lines through it
can become complete).

* The machinery is exact: for k = 4,5,6 it reproduces the closed forms
  91 350, 656 568, 3 813 180 (matching `C(40,k)` minus the k-sets containing a
  line).
* For k = 27..30 the tree is hopeless: the direct search must traverse *all*
  line-free partial sets. There are already 74 556 945 line-free 8-sets
  (inclusion-exclusion over the 40 lines: 76 904 685 - 2 347 740), which
  exceeds the 2e7 node budget by itself, and the counts keep growing
  (line-free sets around size 20 number about 1e9).
* Runs for k = 30, 29, 28, 27 with a 2e7-node / 10 s cap hit the cap after
  ~4.0-4.3e6 nodes. Notably the search does reach depth 29 immediately (it
  finds a line-free 29-set), but it cannot exhaust the space, so it certifies
  nothing for these sizes. B is therefore reported as not completed.

## Approach (C): independent exact recount

`approach_c.py` counts the same blocking sets with a genuinely different search
tree: binary include/exclude DPLL on points, with the line unit-propagation and
the same cardinality bounds. It reproduces A exactly:

| s | A | C |
|---|---|---|
| 10 | 0 | 0 |
| 11 | 360 | 360 |
| 12 | 10 480 | 10 480 |
| 13 | 193 360 | 193 360 |

## Independent structural verification

* Every enumerated blocking set (360 of size 11, 10 480 of size 12, 193 360 of
  size 13) was materialised and checked: correct size, all distinct, meets all
  40 lines, complement contains no full line.
* A 10-point blocking set would have to meet each of the 40 lines exactly once
  (10 x 4 = 40 incidences), i.e. be an **ovoid** = 10 pairwise non-collinear
  points covering all lines. The non-collinearity graph has clique number **7**
  (2 880 maximum 7-cliques, `check_ovoid.py`), so no ovoid exists and N(30)=0
  independently of the searches. This is the structural reason N(30)=0:
  W(3,3) has no ovoid.

## Notes

* `result.json` holds the machine-readable output: `N_k`, `K`,
  `count_maximum`, `blocking_counts`, `completed_sizes`, `nodes`, `seconds`,
  plus verification data and the approach-B status.
* `growth_ratio_Nk-1_over_Nk` in `result.json` is keyed by k and holds
  N(k-1)/N(k); the k=30 entry is `"inf"` because N(30)=0.
* All counts here are finite computations on W(3,3); no claim is made about
  W(3,q) for other q.
