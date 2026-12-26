# Round18 a=18 trade elimination — research teammate report (task-81)

## Result

**No a=18 incidence trade was found. Every normalized direct case and every
independent compact pattern case is computationally INFEASIBLE, with no
timeout left unresolved.**

1. **Direct full-400-line normalized CP-SAT (primary, 40 cases).** Adapts
   tracked round17 `root/run_one_a17.py` to sizes 18: 400-line `P,N` booleans,
   disjoint, `sum P=sum N=18`, `P0=P1=1`, `N_r0=N_r1=1` for the five H8 reps,
   `kp,kn in [0,2]` equal incidence sums and equal to each other, `z_p` iff
   `kp=2`, `sum z=n2`. 40 = 8 values `n2=1..8` x 5 reps.
   * quick scan `w1, 45 s/case`, 8 parallel: **22 INFEASIBLE, 18 UNKNOWN**.
   * rerun the 18 UNKNOWN `w2, 240 s/case`, 6 parallel: **16 INFEASIBLE,
     2 UNKNOWN** (`n7_r23`, `n8_r23`).
   * rerun those two `w8, 420 s/case`, 2 parallel: `n8_r23` **INFEASIBLE**
     212.88 s (234 conflicts, 55,090 branches); `n7_r23` **INFEASIBLE**
     232.32 s (294 conflicts, 45,701 branches).
   * **Final: 40/40 INFEASIBLE**, 0 UNKNOWN, 0 FOUND. OR-Tools CP-SAT
     9.15.6755. Exact INFEASIBLE walls 0.25–232.32 s (median 37.61 s, sum
     2423.90 s). Full per-case table and attempt history below and in
     `output/results_summary.json`.
2. **Independent compact Gamma-degree-pattern reduction (75 cases).**
   Generalised round17 `structure17.py`/`pattern_model.py` to a=18. The four
   fixed-line Gamma degrees now lie in `{1,2,3}^4` with `r0+r1d<=4`,
   `s1+s2<=4`, `4<=S=r0+r1d+s1+s2<=6`, giving **15 patterns** (not the 11 one
   gets by forgetting degree 3). Crossed with five reps: **75/75 INFEASIBLE**,
   solve 0.178–13.909 s (median 0.522 s, sum 123.05 s), 0–1093 conflicts,
   0 timeouts, 0 FOUND. Every compact instance includes the tracked necessary
   bound `n2=sum x_p <= 8` but does **not** fix `n2`; its UNSAT therefore
   covers all `n2=1..8` at once. No solution/FOUND branch triggered.
3. **Consequence.** Tracked round9 already has partial-spread `n2=0` a=18
   `partial_a18` INFEASIBLE (35.306 s wall, 34.993 s solve; re-read from
   `runs_summary.json`). Together with the two independent a=18 nonpartial
   eliminations above, **no a=18 trade exists computationally**. With round17
   a=17 elimination, the **computational general lower bound moves to a>=19**
   (the rigorous combinatorial lower bound remains **a>=15**). Open general
   range: **a=19..23**; open partial-spread range: **a=20..23**.

This is a finite computational result conditional on the explicit H8 symmetry
certificate, the exact reductions/encodings and solver exactness. No DRAT/LRAT
proof checking was performed here; no CNF proof was produced for a=18.

## 1. Inputs re-verified from tracked files

* `research/experiments/w37-trade-round9-20261226/output/pattern_bounds.json`
  entry `"18"`: `k2_bound` note `a<=23 => k_p<=2 (n3=n4=0)`,
  `allowed_n2_nonpartial = [1,2,3,4,5,6,7,8]`, `max_n2 = 8`; the eight
  `k2_bound_evidence` rows `n2=1..8` have positive slack 552,480,408,336,264,
  192,120,48. Thus a=18 nonpartial trades have `n2 in 1..8`; larger `n2` and
  `k_p>=3` are already excluded by tracked round9/K3390 theory.
* `research/experiments/w37-trade-round9-20261226/output/runs_summary.json`
  row `partial_a18`: `a=18, n2=0, partial=true, workers=2, time_limit=90,
  status=INFEASIBLE, wall_s=35.306, solve_s=34.993, conflicts=500,
  branches=11622, found=false`. So only nonpartial `n2=1..8` remained.
* Normalisation H8 (round16 certificate, rerun in tracked round17
  `output/symmetry_orbits.json`, seed 20261226): points/lines/flags/
  ordered_A_pair/local_config orbits sizes 400/400/3200/22400/(5 x 67200),
  expected local configs 336,000; five fibre reps `{2,3},{2,4},{2,6},
  {2,7},{4,6}` covering all 15 R-pairs. The same normalisation is valid for
  a=18: any nonpartial trade has a double point p0, its two A-lines are
  ordered and map to (line0,line1), and the unordered R-pair to one of the
  five reps. This worker did not re-run the 8-transvection orbit BFS; the
  tracked certificate is inherited unchanged.
* `scratch/a18-trade-round18/common.py` is byte-identical (SHA-256
  `12B0EFF70EB61A6184D3FD31905E4C7D909BA52F5C9B2D61D128EE82379CF048`) to
  tracked round16/round17 `common.py`; geometry is canonical
  `quotient.geometry(7)` ordering, and `common.verify` is the tracked
  independent verifier.

## 2. Direct normalized model (`run_one_a18.py`)

Default mode is exactly the tracked round17 direct model with `a=18`:

* `P[l],N[l]` Bool for all `l=0..399`; `sum P = sum N = 18`;
  `P[l]+N[l] <= 1` for every line.
* `P[0]=P[1]=1`; `N[r0]=N[r1]=1` for `(r0,r1)` in the five reps.
* For each of the 400 points: `kp,kn` IntVar in `0..2` with
  `kp = sum_{l through p} P[l]`, `kn = sum_{l through p} N[l]`, `kp = kn`.
  This enforces pointwise equality of A/R incidences and `k_p<=2` (`k_p>=0`
  automatic); no `k_p=3+` possibility is needed for a<=23.
* `z[p]` Bool with `kp <= 1+z[p]` and `kp >= 2*z[p]`; since `kp in {0,1,2}`
  this is exactly `z[p]=1 <=> k_p=2`. `sum_p z[p] = n2`.
* Model size: 2000 variables (800 P/N bools, 800 k IntVars, 400 z bools),
  2407 constraints in every case.

No other constraint is added in any reported run (`fix_fiber_zero=false` in
all attempts; the optional flag exists only for possible follow-up). Hence
INFEASIBLE means no normalized trade with those sizes and n2 exists at all,
independent of any Gamma/class/pattern assumption. A hypothetical solution
would have been mapped back as original line indices `A=[l:P_l=1]`,
`R=[l:N_l=1]`, passed through `common.verify` (sizes, distinctness,
disjointness, equal point incidence, histogram, n2) and saved as
`*_FOUND.json` only if `ok and a==18 and n2==requested`; no FOUND occurred.

### Portfolio execution

Each case is its own Python/CP-SAT process launched by `scan.py`, with an
internal CP-SAT time limit and external kill margin `timeout+30 s`. Flags:
seed 2026122618 for all runs. `w1` quick scan used 8 concurrent processes on
the shared 16-logical-core host; `w2` used 6 concurrent x 2 workers = 12
threads; final `w8` used 2 concurrent x 8 workers = 16 threads. Other
round18 workers were also running on the same host, so measured process wall
times are larger than CP-SAT solve walls; statuses/conflicts/branches are
CP-SAT exact. All external and internal timeouts were completed cleanly; no
runaway child remained.

| tag | workers/case | internal limit | parallel procs | cases | INFEASIBLE | UNKNOWN | FOUND |
|---|---|---|---|---|---|---|---|
| quick45_w1 | 1 | 45 s | 8 | 40 | 22 | 18 | 0 |
| long240_w2_p6 | 2 | 240 s | 6 | 18 (previous UNKNOWN) | 16 | 2 | 0 |
| long420_w8_p2 | 8 | 420 s | 2 | 2 (previous UNKNOWN) | 2 | 0 | 0 |

Final wall statistics (CP-SAT `WallTime`, seconds): min 0.25, max 232.32,
median 37.605, sum 2423.90. Fastest/slowest by n2: n1 0.25–11.09; n2
30.16–38.82; n3 4.02–72.34; n4 3.62–124.49; n5 17.03–125.59; n6 4.67–94.81;
n7 14.40–232.32; n8 11.02–212.88.

### Final direct per-case results (40/40 INFEASIBLE)

`wall` is CP-SAT solve seconds for the solving attempt; `w` its workers;
`att` lists every attempt for that case.

| n2 | Rpair | final | solved in | wall s | conflicts | branches | w | attempts |
|---|---|---|---|---|---|---|---|---|
| 1 | {2,3} | INFEASIBLE | quick45_w1 | 8.82 | 33552 | 129221 | 1 | quick45_w1:INF@8.82 |
| 1 | {2,4} | INFEASIBLE | quick45_w1 | 6.02 | 28159 | 100687 | 1 | quick45_w1:INF@6.02 |
| 1 | {2,6} | INFEASIBLE | quick45_w1 | 9.65 | 35489 | 132429 | 1 | quick45_w1:INF@9.65 |
| 1 | {2,7} | INFEASIBLE | quick45_w1 | 0.25 | 0 | 0 | 1 | quick45_w1:INF@0.25 |
| 1 | {4,6} | INFEASIBLE | quick45_w1 | 11.09 | 44762 | 147038 | 1 | quick45_w1:INF@11.09 |
| 2 | {2,3} | INFEASIBLE | quick45_w1 | 37.31 | 74246 | 262444 | 1 | quick45_w1:INF@37.31 |
| 2 | {2,4} | INFEASIBLE | quick45_w1 | 31.43 | 57450 | 226140 | 1 | quick45_w1:INF@31.43 |
| 2 | {2,6} | INFEASIBLE | quick45_w1 | 38.82 | 80300 | 291316 | 1 | quick45_w1:INF@38.82 |
| 2 | {2,7} | INFEASIBLE | quick45_w1 | 30.16 | 57788 | 222805 | 1 | quick45_w1:INF@30.16 |
| 2 | {4,6} | INFEASIBLE | quick45_w1 | 37.65 | 74276 | 297763 | 1 | quick45_w1:INF@37.65 |
| 3 | {2,3} | INFEASIBLE | long240_w2_p6 | 54.2 | 202 | 7018 | 2 | w1 UNKNOWN@45.01; w2 INF@54.2 |
| 3 | {2,4} | INFEASIBLE | quick45_w1 | 4.02 | 26 | 4618 | 1 | quick45_w1:INF@4.02 |
| 3 | {2,6} | INFEASIBLE | quick45_w1 | 9.83 | 60 | 15763 | 1 | quick45_w1:INF@9.83 |
| 3 | {2,7} | INFEASIBLE | quick45_w1 | 24.98 | 138 | 13549 | 1 | quick45_w1:INF@24.98 |
| 3 | {4,6} | INFEASIBLE | long240_w2_p6 | 72.34 | 275 | 11983 | 2 | w1 UNKNOWN@45.01; w2 INF@72.34 |
| 4 | {2,3} | INFEASIBLE | long240_w2_p6 | 75.32 | 371 | 21825 | 2 | w1 UNKNOWN@45.02; w2 INF@75.32 |
| 4 | {2,4} | INFEASIBLE | quick45_w1 | 3.62 | 17 | 5149 | 1 | quick45_w1:INF@3.62 |
| 4 | {2,6} | INFEASIBLE | quick45_w1 | 12.69 | 249 | 17959 | 1 | quick45_w1:INF@12.69 |
| 4 | {2,7} | INFEASIBLE | long240_w2_p6 | 124.49 | 358 | 13731 | 2 | w1 UNKNOWN@45.0; w2 INF@124.49 |
| 4 | {4,6} | INFEASIBLE | long240_w2_p6 | 102.4 | 439 | 15588 | 2 | w1 UNKNOWN@45.01; w2 INF@102.4 |
| 5 | {2,3} | INFEASIBLE | long240_w2_p6 | 98.59 | 312 | 17869 | 2 | w1 UNKNOWN@45.0; w2 INF@98.59 |
| 5 | {2,4} | INFEASIBLE | long240_w2_p6 | 125.59 | 871 | 89049 | 2 | w1 UNKNOWN@45.01; w2 INF@125.59 |
| 5 | {2,6} | INFEASIBLE | quick45_w1 | 17.03 | 76 | 10280 | 1 | quick45_w1:INF@17.03 |
| 5 | {2,7} | INFEASIBLE | quick45_w1 | 43.38 | 168 | 8307 | 1 | quick45_w1:INF@43.38 |
| 5 | {4,6} | INFEASIBLE | long240_w2_p6 | 65.74 | 268 | 9094 | 2 | w1 UNKNOWN@45.02; w2 INF@65.74 |
| 6 | {2,3} | INFEASIBLE | long240_w2_p6 | 80.36 | 269 | 22764 | 2 | w1 UNKNOWN@44.98; w2 INF@80.36 |
| 6 | {2,4} | INFEASIBLE | long240_w2_p6 | 94.81 | 589 | 101427 | 2 | w1 UNKNOWN@45.02; w2 INF@94.81 |
| 6 | {2,6} | INFEASIBLE | quick45_w1 | 18.63 | 96 | 9968 | 1 | quick45_w1:INF@18.63 |
| 6 | {2,7} | INFEASIBLE | quick45_w1 | 4.67 | 20 | 5356 | 1 | quick45_w1:INF@4.67 |
| 6 | {4,6} | INFEASIBLE | long240_w2_p6 | 93.0 | 344 | 14147 | 2 | w1 UNKNOWN@45.01; w2 INF@93.0 |
| 7 | {2,3} | INFEASIBLE | long420_w8_p2 | 232.32 | 294 | 45701 | 8 | w1 UNK@45.01; w2 UNK@240.02; w8 INF@232.32 |
| 7 | {2,4} | INFEASIBLE | long240_w2_p6 | 14.4 | 58 | 10666 | 2 | w1 UNKNOWN@45.01; w2 INF@14.4 |
| 7 | {2,6} | INFEASIBLE | long240_w2_p6 | 201.51 | 795 | 82638 | 2 | w1 UNKNOWN@45.01; w2 INF@201.51 |
| 7 | {2,7} | INFEASIBLE | long240_w2_p6 | 154.06 | 462 | 25403 | 2 | w1 UNKNOWN@45.0; w2 INF@154.06 |
| 7 | {4,6} | INFEASIBLE | long240_w2_p6 | 95.96 | 439 | 53375 | 2 | w1 UNKNOWN@45.01; w2 INF@95.96 |
| 8 | {2,3} | INFEASIBLE | long420_w8_p2 | 212.88 | 234 | 55090 | 8 | w1 UNK@45.0; w2 UNK@240.02; w8 INF@212.88 |
| 8 | {2,4} | INFEASIBLE | quick45_w1 | 21.9 | 105 | 20040 | 1 | quick45_w1:INF@21.9 |
| 8 | {2,6} | INFEASIBLE | quick45_w1 | 11.02 | 38 | 5547 | 1 | quick45_w1:INF@11.02 |
| 8 | {2,7} | INFEASIBLE | quick45_w1 | 37.56 | 119 | 16890 | 1 | quick45_w1:INF@37.56 |
| 8 | {4,6} | INFEASIBLE | long240_w2_p6 | 105.4 | 193 | 22521 | 2 | w1 UNKNOWN@44.98; w2 INF@105.4 |

## 3. Independent compact a=18 reduction

This is a separate formulation (scratch rewrite of round17 structure/pattern
code), not a re-run of the direct model. Its soundness rests on the tracked
`k_p<=2` theorem for a<=23 plus the following derivation, implemented and
asserted in `structure18.py`.

### 3.1 Gamma degrees for a=18

Fix a double point p0=0 with A-lines 0,1 and R-lines r1,r2 (a rep). For a
line l of A (dually R), let its Gamma degree be the number of double points
on l. If q is a double point with A-lines u,v and the two R-lines x,y, then
each other double point on u contributes two R-lines meeting u, and each of
the remaining 8-r_u single points on u contributes one R-line; hence u meets
`2r_u+(8-r_u)=8+r_u` R-lines in total, `6+r_u` of them outside {x,y}.
The outside R-neighbour sets of u and v are disjoint (otherwise an R-line
would meet u,v at two distinct points outside q, producing a forbidden
triangle in the GQ). There are `a-2=16` R-lines outside {x,y}, so
`(6+r_u)+(6+r_v) <= 16`, i.e. **r_u+r_v <= a-14 = 4**. Dually for R.
Therefore every positive Gamma degree is in `{1,2,3}`, and any two same-side
lines sharing a double point have degree sum <=4. In particular for the four
fixed lines through p0: `r0+r1d<=4`, `s1+s2<=4`.

### 3.2 Class counts and 15 patterns

The 392 lines not through p0 split by the unique fixed line they meet
outside p0 into classes `a0,a1,r1,r2` (49 each) and `none` (196). Selected
other A-lines (16 total):

| class | count | reason |
|---|---|---|
| a0 | r0-1 | each double point on line0 outside p0 has one further A-line |
| a1 | r1d-1 | dual of above |
| r1 | 6+s1 | points of r1 outside p0 carry `sum k = 7+(s1-1)=6+s1` A-incidences |
| r2 | 6+s2 | dual |
| none | 6-S, S=r0+r1d+s1+s2 | remainder to 16 |

Selected other R-lines (16 total), dually: `a0=6+r0`, `a1=6+r1d`,
`r1=s1-1`, `r2=s2-1`, `none=6-S`. Nonnegativity of `none` gives `S<=6`;
every fixed line is incident with p0 so each degree >=1 gives `S>=4`.
With `(r0,r1d)` and `(s1,s2)` each in `{(1,1),(1,2),(2,1),(1,3),(2,2),(3,1)}`
(sum<=4) and total `S in {4,5,6}`, there are exactly **15 patterns**:

| S | patterns `(r0,r1d,s1,s2)` | count |
|---|---|---|
| 4 | (1,1,1,1) | 1 |
| 5 | (2,1,1,1),(1,2,1,1),(1,1,2,1),(1,1,1,2) | 4 |
| 6 | (1,1,1,3),(1,1,2,2),(1,1,3,1),(2,1,1,2),(2,1,2,1),(1,2,1,2),(1,2,2,1),(1,3,1,1),(2,2,1,1),(3,1,1,1) | 10 |

This includes the degree-3 boundary patterns that a naive `{1,2}^4`
generalisation would miss; all are necessary possibilities, so including
them keeps the elimination complete. `structure18.py` asserts the 49x4+196
partition, per-pattern class cardinalities/requirements summing to 16, and
prints candidate universes and point-incidence statistics
(`output/structure18.log`).

### 3.3 Compact model and results

For each `(pattern, rep)` (`pattern_model18.py`):

* Bool vars only on selectable class universes (`nP,nN` between 49 and 343,
  shared candidates up to 245); exact required selected counts per class and
  totals 16 each side; `P_l+N_l<=1` on shared candidates.
* At all 400 points, exact equality of A/R incidence expressions including
  fixed-line contributions, `k_p<=2`, and `x_p` Bool/constant with
  `x_p=1 <=> k_p=2` (constant forced where the candidate maximum or fixed
  incidence determines it).
* Fixed-line Gamma degrees equal the pattern values; every selected line has
  Gamma degree <=3 (necessary from the edge inequality); selected lines in
  class `a0/a1` on the P side (resp. `r1/r2` on the N side) have degree >=1
  because their intersection with a fixed same-side line is forced to be a
  double point.
* Edge inequality `rdeg(l)+rdeg(m)<=4` enforced whenever two same-side
  candidate lines meeting at a non-p0 point are both selected (and that
  point is a double point). For a=18 the edge sum 4 is vacuous at the fixed
  lines but is needed as the derivation of degree<=3 for other selected
  lines; it is retained and flag `--no-edge` exists for ablations.
* `sum_p x_p = n2` is left free; only the tracked necessary global bound
  `n2<=8` is posted. Since UNSAT holds even with `n2` free, all n2=1..8 are
  eliminated pattern by pattern.

Any model solution would be a full trade after expanding fixed lines; the
tool verifies A,R with `common.verify`, asserts sizes 18, `n2=|x|` in 1..8,
sum Gamma degrees `=2*n2`, and fixed pattern degrees; it would print and save
`FOUND`. None occurred.

All 75 = 15 patterns x 5 reps are **INFEASIBLE**, `solve_s` 0.178–13.909,
median 0.522, sum 123.05; process/build overhead and shared-host contention
made `wall_s` (build+solve) 0.382–16.732 and process walls 6.47–48.12 s.
Summary by pattern (five reps each; full 75-row table in
`output/cpsat/c120_w1_p4_summary.json` and `output/results_summary.json`):

| pattern | degrees | cases | status | solve s range | conflicts | branches | nP/nN/shared | model vars/cons |
|---|---|---|---|---|---|---|---|---|
| D1111 | (1,1,1,1) | 5 | INFEASIBLE | 5.487-13.909 | 5053 | 61446 | 294/294/196 | 974/14127 |
| D1112 | (1,1,1,2) | 5 | INFEASIBLE | 1.883-4.607 | 0 | 0 | 294/343/245 | 1023/16529 |
| D1113 | (1,1,1,3) | 5 | INFEASIBLE | 0.218-0.53 | 0 | 0 | 98/147/49 | 603/3731 |
| D1121 | (1,1,2,1) | 5 | INFEASIBLE | 1.777-3.284 | 0 | 0 | 294/343/245 | 1023/16529 |
| D1122 | (1,1,2,2) | 5 | INFEASIBLE | 0.265-0.775 | 0 | 0 | 98/196/98 | 652/5104 |
| D1131 | (1,1,3,1) | 5 | INFEASIBLE | 0.718-1.079 | 0 | 0 | 98/147/49 | 603/3731 |
| D1211 | (1,2,1,1) | 5 | INFEASIBLE | 1.549-7.634 | 131 | 2702 | 343/294/245 | 1030/16690 |
| D1212 | (1,2,1,2) | 5 | INFEASIBLE | 0.253-0.439 | 0 | 0 | 147/147/98 | 659/4922 |
| D1221 | (1,2,2,1) | 5 | INFEASIBLE | 0.413-0.972 | 0 | 0 | 147/147/98 | 659/4922 |
| D1311 | (1,3,1,1) | 5 | INFEASIBLE | 0.317-0.694 | 0 | 0 | 147/98/49 | 610/3892 |
| D2111 | (2,1,1,1) | 5 | INFEASIBLE | 1.547-2.757 | 0 | 0 | 343/294/245 | 1030/16690 |
| D2112 | (2,1,1,2) | 5 | INFEASIBLE | 0.246-0.356 | 0 | 0 | 147/147/98 | 659/4922 |
| D2121 | (2,1,2,1) | 5 | INFEASIBLE | 0.259-0.395 | 0 | 0 | 147/147/98 | 659/4922 |
| D2211 | (2,2,1,1) | 5 | INFEASIBLE | 0.283-0.445 | 0 | 0 | 196/98/98 | 666/5426 |
| D3111 | (3,1,1,1) | 5 | INFEASIBLE | 0.178-1.454 | 0 | 0 | 147/98/49 | 610/3892 |

The compact suite used 1 worker per case, 4 parallel processes, internal
limit 120 s/case, tag `c120_w1_p4`; total orchestrator wall 452.2 s under
shared-host load. No compact case hit the limit. Since the patterns are a
partition of all normalized a=18 nonpartial trades (by the exact degree
tuple of the four fixed lines), the 75 negative cases give a second,
independent computational elimination of all n2=1..8.

## 4. Cross-check and limitations

* Both formulations share only the normalized definition `a=18`, the fixed
  lines/reps, and the tracked `k_p<=2` bound. Direct uses no Gamma/class
  reasoning; compact depends on the derivation in section 3. All 40 direct
  (n2,rep) cases are INFEASIBLE and all 75 compact (pattern,rep) cases are
  INFEASIBLE: no contradiction, no solution.
* Tracked inputs were read and asserted; H8 orbit certificate and round9
  a=18 partial UNSAT were not re-run by this worker in the 30-minute box.
  Geometry/verifier file is byte-identical to tracked round16/round17.
* Solver status `INFEASIBLE` is CP-SAT's exact status (not UNKNOWN); this is
  not a DRAT/LRAT externally checked proof. No witness exists, so the FOUND
  branch never ran on a solution. The copied `common.verify` was sanity
  checked on the tracked a=24 normalized witness: `a=24`, sizes [24,24],
  distinct/disjoint/equal_incidence all true, `n2=0`, `partial_spread=true`,
  `ok=true`.
* Finite computation only: it does not assert a=19..23 impossible, nor
  partial-spread a=20..23, nor anything about 2-covers/fixed-Y0 or new m4
  covers. The rigorous combinatorial lower bound stays a>=15.

## 5. Recommended knowledge wording for lead

Round18: a=18 nonpartial trades (`k_p<=2`, `n2=1..8`) eliminated. Evidence:
(i) root/worker normalized direct full-400-line CP-SAT 40/40 INFEASIBLE
(n2=1..8 x five H8 R-pair reps; worker scratch run: 22 quick, 16 at 240 s,
last two n7/n8 rep23 at 232.32/212.88 s with 8 workers; walls 0.25-232.32 s,
0 timeouts); (ii) independent compact Gamma-degree-pattern CP-SAT 75/75
INFEASIBLE (15 patterns in {1,2,3}^4, sum<=6, class counts, edge
`r_u+r_v<=4`; solve 0.178-13.909 s; n2 free except tracked `<=8`). With
round9 tracked partial a=18 `partial_a18` INFEASIBLE (35.306 s wall), **no
a=18 incidence trade exists computationally**. With round17 a=17
elimination, **general lower bound a>=19 computational**; strict
combinatorial bound a>=15 unchanged; open general a=19..23, partial-spread
a=20..23. No DRAT external verification; results depend on H8 certificate,
tracked k<=2/n2<=8 bounds, exact solver statuses and compact derivation.

## Artifacts (all new, under scratch/a18-trade-round18 only)

* `common.py` (tracked copy), `run_one_a18.py`, `scan.py` — direct model and
  robust parallel driver.
* `structure18.py`, `structure18.log` — a=18 reduction, 15 patterns, asserted
  class counts/point stats.
* `pattern_model18.py`, `run_compact_suite18.py` — compact model/driver.
* `output/direct/quick45_w1_summary.json` + `quick45_w1/*.json`,
  `output/direct/long240_w2_p6_summary.json` + subdir,
  `output/direct/long420_w8_p2_summary.json` + subdir,
  `output/logs/*.out/.err` — every attempt, per-case exact CP-SAT record.
* `output/cpsat/c120_w1_p4_summary.json` + `c120_w1_p4/*.json` — all 75
  compact cases.
* `aggregate_results.py`, `make_tables.py`, `output/results_summary.json`,
  `output/report_tables.txt` — merged final results and report tables.
* `REPORT.md`, `README.md`. Scratch only; no tracked edits, no commits.
