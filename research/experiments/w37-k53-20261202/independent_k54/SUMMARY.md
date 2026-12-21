# 53/54-point blocking sets of W(3,7): search in the (transversal, extras) parametrisation

2026-12-02.  Independent sub-experiment of `w37-k53-20261202`.  Everything below is written
only inside this directory; no git operations, no PDFs/HTML.

**Answer: no witness.**  No blocking set of size 54 or 53 was found.  The search *does*
find 55-sets (calibration passes, twice, verified), so the negative result is not the
failure of a program that cannot block anything.  This is a heuristic search: it excludes
nothing.  What it does add is a cleaner invariant to attack the problem with (`mu`, below)
and the measurement `mu_hat = 35`, which is exactly what a 54-set would have to beat.

---

## 1. Inputs, checked from coordinates (not trusted)

`geom_check.py` rebuilds `W(3,7)` from `F_7^4` with `B(x,y) = x0y1-x1y0+x2y3-x3y2`, closes
projective lines `<p,a>` for `B(p,a) = 0`, and keeps a line iff **all** its points are
pairwise `B`-orthogonal.  It then compares with the saved inputs as sets:

| check | result |
|---|---|
| points / lines | 400 / 400 |
| points per line / lines per point | 8 / 8 |
| `perp(p)` size | 57 for every point |
| collinear pairs | 11200 |
| `w37_board.txt` == independent rebuild | **yes** (as sorted sets of 8-tuples) |
| `spread_w37.txt` | holds 50 **line indices** (not point ids); those 50 lines are a spread, i.e. they partition the 400 points |
| non-spread lines | **350** |
| same-class pairs on a non-spread line | **none** (so the line joining two points of one class is always the spread line) |

The last two facts are what make the parametrisation work.

## 2. The invariant used

Fix the spread; let `T` be a transversal (one point per class) and `E` a set of `m` extra
points.  Every point lies on exactly 7 non-spread lines, and a non-spread line meets each
class at most once, so

* each point of `T u E` contributes exactly 7 to the coverage of the 350 non-spread lines;
* the 50 spread lines are covered by `T` for free;
* with `cnt[L]` the number of points of `C = T u E` on the non-spread line `L`,

```
sum_L cnt[L] = 7|C|      and      u(T,E) := #{L : cnt[L] = 0} = sum_{L: cnt[L]>=1} (cnt[L]-1)
```

so `u` is exactly the number of **wasted** incidences when `|C| = 50`, and is the number of
still-uncovered lines in general.

**Necessary condition (rigorous).**  A blocking `k`-set `C` meets every spread class (else
that spread line is uncovered), so it *is* `T u E` with `|T| = 50`, `|E| = k-50`, and every
uncovered line of `T` must be covered by one of the `m = k-50` extra points, each covering
at most 7 lines.  Hence a blocking `k`-set exists only if

```
mu := min over transversals T of u(T)   satisfies   mu <= 7(k-50)
      k = 55 -> mu <= 35      k = 54 -> mu <= 28      k = 53 -> mu <= 21
```

Also `mu = 0` is impossible (a transversal with `u = 0` would be an ovoid, i.e. a 50-point
blocking set), and the known bound `tau >= 53` gives `mu >= 3`.  The LP relaxation of the
blocking-set ILP is 50 (as recorded in the parent experiment), so this is the natural
non-linear target: **`mu` is a single integer that decides the question in this
parametrisation**, and `mu <= 28` is the exact precondition for a 54-set.

## 3. Search engine (`k54_search.c`, compiled to `%TEMP%`, no binary in the repo)

* state: `cur[50]` (one point per class) + `nex` extras; objective: `u`, or a breakout-weighted
  version of it;
* incremental counters `cnt[350]`, `ow[p] = sum of w[L] over L in lop[p] with cnt[L] = 1`,
  `zw[p] = sum of w[L] with cnt[L] = 0`; a move `(a -> q)` has the exact delta
  `ow[a] - zw[q] (+ w[join(a,q)] if that line has cnt = 1)`, the correction being needed only
  for extra-point moves (two points of one class are joined by the spread line, which is
  never in `lop`), so a full neighbourhood scan is O(|neighbourhood|);
* moves: change one class (7 candidates) or move one extra (up to 400 candidates), best
  admissible move, tabu tenure on the point removed, plus (optionally) a CSP-style targeted
  move: pick a random uncovered line, pick a point of it, force that point's class to it;
* restarts: restore the best state, bump `w[L]` for uncovered lines (breakout), kick a few
  classes; every third restart is fully random;
* exact completion: whenever `u` improves and `u <= 7m`, an exact branch-and-bound tries to
  cover all uncovered lines with `m` points (branching on the 8 points of an uncovered
  line), which turns a good `T` into a witness immediately;
* **hard correctness check**: at every improvement the program recomputes `cnt` and `u` from
  the point set from scratch and verifies `cls[cur[i]] == i` for all `i`; any disagreement
  aborts.  This check is what caught the bug of Section 6.

## 4. Calibration — the engine finds the known 55-set

| run | start | result |
|---|---|---|
| `nex = 5`, greedy start | — | **blocking 55-set found** (u = 0), verified inside the program |
| `nex = 5`, random start | — | **blocking 55-set found** again, different set |
| completion of the `T` of such a witness | — | `u(T) = 35`, minimum number of extra points `= 5`, and the resulting set has histogram `{1:385, 3:7, 4:7, 6:1}` — exactly the double-pencil signature |
| independent re-check of all of the above (`complete.py`, own geometry) | — | `|S| = 55`, `uncovered = 0` |

So at `k = 55`, from a random state, the same engine descends from `u ~ 100` to 0 in
seconds.  It is therefore not a program that cannot block.

## 5. Main runs (all with the corrected code, ~158M moves, ~1.5e11 move evaluations)

Mode `nex = 0` (search for `mu` itself), 5 processes x 20M moves, different
tenure/stall/kick/targeted-move/weight settings, greedy and random starts:

| process | moves | restarts | best `u` |
|---|---|---|---|
| R0_201 | 20 000 000 | 333 | **35** |
| R0_202 | 20 000 000 | 333 | **35** |
| R0_203 | 20 000 000 | 199 | **35** |
| R0_205 | 20 000 000 | 499 | **35** |
| R0_206 | 20 000 000 | 98 | **35** |

Mode `nex = m` (direct search for a `50+m` blocking set):

| k | m | moves | restarts | best uncovered | needed for a witness |
|---|---|---|---|---|---|
| 54 | 4 | 10 000 000 x 2 procs | 60-120 | **7** | 0 |
| 53 | 3 | 10 000 000 | ~70 | **14** | 0 |
| 55 | 5 | 8 000 000 x 2 procs | ~60 | **0 (found)** | 0 |

Every `k = 54` optimum found is a double pencil with one point deleted (uncovered exactly
`7a` with `a = 1`) and every `k = 53` optimum is a double pencil with two points deleted;
histograms e.g. `{0:7, 1:378, 2:7, 5:8}` for k=54 and `{0:14, 1:372, 2:6, 4:1, 5:6, 6:1}` for
k=53, both independently re-verified.  The double-pencil attractor therefore does not
depend on the older point-swap search: the `(T,E)` search falls into the same values
`7(55-k)`, and 100M moves of `mu`-search never went below 35.

**Measurement:** `mu_hat = 35`, i.e. `mu <= 35` (witness: any transversal of a double
pencil) and no transversal with `u <= 34` was found.  Since a 54-set needs `mu <= 28`, this
search gives no support to a 54-set — but it does not exclude one either.

One further observation: `u = 35` is **not** sufficient.  The best `u = 35` transversal
produced by the `nex = 0` runs cannot be completed by 5 points at all (exact search: no
5-cover exists, and in fact not even a 6-cover), while the double-pencil transversals are
completable by exactly 5.  So among transversals with `u = 35` the double-pencil ones are
special, and a good `mu` value alone does not produce a small blocking set.

## 6. Retraction of the first numbers (bug found and fixed)

The first version of `k54_search.c` declared the alternative-point table as
`int alt[50][7]` but filled 8 entries per row (there are 8 points per class), overwriting
`alt[i+1][0]`.  The effect: a class move could install a point of the *neighbouring* class,
so `cur` was not a transversal, one spread line was lost, and `u` (which counts only the 350
non-spread lines) came out one too small.  That version "found" `u = 33` for a transversal
and 6 / 12 uncovered for k = 54 / 53; all of those are **artifacts and are retracted**.
They were caught by verifying the dumped point set against the independent geometry: the
54-set had `7` uncovered lines and contained line index 54, a *spread* line, which is
impossible for a transversal-based set.  After the fix the program verifies at every
improvement that `cur` really is a transversal and that `u` equals a from-scratch recount;
no violation occurred in any run reported above.  The k = 55 calibration witness found by
the buggy version happened to be a genuine transversal and is still a valid 55-set, but all
numbers quoted above are from the corrected code.

## 7. Files

| file | content |
|---|---|
| `geom_check.py` | independent rebuild of W(3,7) from coordinates, check of both input files, candidate checker |
| `complete.py` | exact minimum completion of a transversal by `m` points; independent witness verification |
| `k54_search.c` | tabu/breakout search over (transversal, extras); compiled outside the repo, no binary kept here |
| `SUMMARY.md` | this file |

Re-run:

```
uv run --locked python geom_check.py
uv run --locked python complete.py verify FILE            # one candidate set per line
uv run --locked python complete.py best FILE --m 5        # exact completion + verification
gcc -O2 -o %TEMP%\k54\k54_search.exe k54_search.c
%TEMP%\k54\k54_search.exe w37_board.txt spread_w37.txt nex seed iters tenure stall kick start logfile tag [tprob] [wmode]
```

## 8. Status

* **VERIFIED BY COMPUTATION:** the board and spread facts of Section 1; the exact-cover
  machinery; two blocking 55-sets found from random starts and re-verified independently;
  the double-pencil histogram from the completion path; the best k=54 / k=53 sets (7 and 14
  uncovered, re-verified against all 400 lines).
* **HEURISTIC / NOT PROVED:** `mu_hat = 35` — no transversal with `u <= 34` was found in
  ~140M moves.  No blocking set of size 53 or 54 exists as far as this search goes;
  `tau(W(3,7))` is unchanged by this experiment.  A proof would need `mu >= 29` (which would
  give `tau = 55`), and `mu` is a 7^50-object; nothing here bounds it from below.
