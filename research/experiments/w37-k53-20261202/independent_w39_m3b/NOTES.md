# W(3,9) 3-ovoid hunt — independent attempt (m3b)

Written from scratch in this directory (no git commit). Code: `w39.py`;
self-tests: `test_engine.py`; post-hoc checker: `report_states.py`.

## 0. Bottom line

**No 3-ovoid of W(3,9) was found, and this run gives no evidence either way.**
The search could not be calibrated: it also fails to reach E = 0 for the
m = 5 hemisystem and for m = 1, both of which are known to exist.  A failure
at m = 3 with an uncalibrated search is therefore *not* evidence for
nonexistence.  The valuable output is (a) a verified geometry, (b) an exact
reformulation of the problem (section 3) that makes the m = 3 case a
"minimum number of collinear pairs" problem, and (c) an honest negative
calibration report plus one flag about the m = 2 control.

## 1. Geometry (TASK 1) — VERIFIED

F_9 = F_3[t]/(t^2+1), V = F_9^4, B(x,y) = x0y1 - x1y0 + x2y3 - x3y2
(elements encoded a + 3b; tables for +, *, -, inverse; t^2 = -1 checked).

    points = 820            lines (totally isotropic) = 820
    every line has 10 points, every point is on 10 lines
    B alternating (B == -B^T, zero diagonal)

Spread: 82 pairwise disjoint lines covering all 820 points (greedy exact
cover with restarts, then independently checked for disjointness and cover).
Counting cross-check: each non-spread line meets exactly 10 spread classes,
one point each; 82 * 90 = 7380 = 738 * 10.

## 2. Search representation (complete, not a heuristic restriction)

Any m-ovoid meets each spread line in exactly m points, so **every m-ovoid
is a state of the "m of 10 points per class" representation** (82 classes,
C(10,m) options per class).  This is important: the search space contains
all m-ovoids, so E = 0 is a *proof* of existence, never of nonexistence.

    E_1 = sum over the 738 non-spread lines of | |O cap L| - m |
    E_2 = sum over the 738 non-spread lines of ( |O cap L| - m )^2

Spread lines contribute 0 automatically.  One exchange inside a class
(drop x, add y) touches only the 9 + 9 non-spread lines through x and y, so
the whole neighbourhood (82 * m * (10-m) moves) is scored in one vectorised
numpy pass over (82,10,9)/(82,10,10) int arrays.  No 820x820 dense float
matrices; `w39.npz` (points 820x4 + lines 820x10) is 14 kB.

Self-tests (`test_engine.py`) check: delta arithmetic equals recomputed
energy over hundreds of random moves; incremental counts equal a from-
scratch recount after 3000 moves; a random greedy cap in W(3,9) tops out at
38 points (target 82), i.e. naive construction is far from an ovoid.

## 3. Exact reformulation (derived and numerically verified here)

A = 820x820 point-line incidence matrix.  Verified numerically on the full
matrix:

    A 1 = 10 1,  A^T 1 = 10 1,  A A^T = 10 I + C   (C = collinearity graph)
    spectrum(A A^T) = {100 (x1), 18 (x450), 0 (x369)}  =>  rank(A) = 451

For 0/1 chi with |chi| = 82m (so sum_L c_L = 9|chi|):

    E_2(chi) = || A chi - m 1 ||^2 = 2 e(chi) + 820m - 820m^2 ,

e(chi) = number of collinear pairs inside the set.  Hence

**minimising E_2 is exactly minimising collinear pairs** among 82m points,
and E_2 = 0 iff the set is an m-ovoid.

Spectral consequence (a cheap certificate): A chi = m 1 implies
C chi = (q+1)(m 1 - chi), so a set O with |O| = 82m is an m-ovoid iff every
p in O has exactly 10(m-1) neighbours in O -- **20 for m = 3** -- and every
point outside O has exactly 10m -- **30 for m = 3**.  So a candidate 3-ovoid
can be certified without touching the lines at all; conversely any set whose
inside-degree is not 20 cannot be one.  Also chi = (m/10)1 + w with
C w = -10 w, i.e. chi must lie in a specific affine 369-dimensional slice
(rank A = 451); this is a real constraint on the m = 3 feasibility question.

## 4. Calibration — FAILED (this is the main honest result)

Best energies (150 s per run, 8 processes, tabu / ILS, both objectives;
E over the 738 non-spread lines = E over all 820 lines because spread lines
are always exact):

| m | object that is known to exist | best E reached | hit 0? |
|---|-------------------------------|----------------|--------|
| 1 | ovoid, 82 points              | 144 (124k it)  | NO |
| 2 | 2-ovoid, 164 points           | 144 (15 s)     | NO |
| 5 | hemisystem, 410 points        | **62** (207k it)| NO |
| 3 | 3-ovoid, 246 points (target)  | **92** (190k it)| NO |

Per-run table (all runs are in `run_*.log` / `res_*.json`):

    m=5 seed11 tabu E2  150s  best_E=62  (207528 it)
    m=5 seed12 tabu E2  150s  best_E=82
    m=5 seed13 tabu E1  150s  best_E=72
    m=5 seed14 ILS  150s     best_E=154
    m=5 seed 1 tabu E1   90s  best_E=98
    m=3 seed23 tabu E1  150s  best_E=92  (190527 it)
    m=3 seed21 tabu E2  150s  best_E=98
    m=3 seed22 ILS      150s  best_E=204
    m=3 seed24 ILS      150s  best_E=164
    m=1 seed 1 tabu E1   75s  best_E=144
    m=2 (calib, 15s)          best_E=144

Post-hoc check of the saved best states against **all 820 lines**
(`report_states.py`, recomputed from the raw line list, not from the search
arrays):

    m=5 (best run)  410 points, 93/820 lines wrong, counts {3:1, 4:45, 5:727, 6:47}
    m=3 (best run)  246 points, 94/820 lines wrong, counts {2:47, 3:726, 4:47}
    m=1             82 points, 159/820 lines wrong, counts {0:85,1:661,2:68,3:1,4:5}

The m = 3 numbers are "727 good lines out of 820" — nothing like an ovoid.
But the same is true (727/820) for the m = 5 hemisystem, which exists.  The
method simply is not strong enough; it has no resolving power at m = 3.
Tabu on E_2 was consistently the best method; ILS was much worse.

## 5. TASK 3 (point-transitivity reduction) — implemented, one run

By transitivity of Sp(4,9) on points, WLOG a 3-ovoid contains any fixed
point P, so a 245-point 3-safe set with the 10 deficient lines concurrent at
P is enough.  `--lock P` forces the class point P to stay selected and
forbids moves removing it (a legitimate restriction, not a heuristic).
One 60 s run with P = point 0 (un_m3_lock0_q.log, 104k it): best E_2 = 112,`n109/820 lines wrong, counts {2:53,3:711,4:55,5:1}.  No ovoid; same range as the`nunlocked runs, so the
reduction does not change the verdict (it does cut the state space by ~10x
and should be kept in any stronger attempt).

## 6. Flags for the parent

1. **The m = 2 control may not exist in W(3,9).**  "All even m occur" is the
   q **even** statement.  For q odd the m-ovoids known to exist are
   m = 1, (q+1)/2 = 5, and q = 9 (complements: m <-> 10-m, so m = 2 is
   equivalent to m = 8).  If m = 2 is not actually realised, using it as a
   positive control was impossible from the start.  **Check this in the
   literature before repeating the experiment.**
2. Do not read anything into the m = 3 best energy.  A real attempt needs
   either (a) a search that first solves m = 5 in seconds (then its m = 3
   failure is informative), or (b) a non-search argument.
3. The reformulation in section 3 is worth reusing: an m-ovoid is exactly a
   246-point set with exactly 2460 collinear pairs (equivalently all
   inside-degrees 20), i.e. a min-2e problem, and it sits in the affine
   369-slice {chi : A chi = 3*1}.  A SAT/CP or SDP-style attack on
   "A chi = 3*1, chi in {0,1}^820" is a *complete* method, unlike this one.

## Files

    w39.py            geometry, spread, engine (E1/E2), tabu/ILS/walk, verify
    test_engine.py    self-tests (delta arithmetic, recount, cap size)
    report_states.py  recomputes the 820 line counts of a saved state
    w39.npz           points (820x4), lines (820x10)
    spread.json       the 82 spread lines used
    res_*.json        per-run results (state = best state found)
    run_*.log, m5_tabu_s1.log, m1_tabu_s1.log, calib_m2.log
