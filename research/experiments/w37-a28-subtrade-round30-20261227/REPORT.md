# Exact proper-subtrade test for the tracked a=28 non-partial trade (round 30)

Task: `task-144` (Muse round-30 proposal). Worker: `a28-subtrade30`.
Scope: new files only under `scratch/a28-subtrade-round30/`; no commits and no
tracked edits.

## 1. Verdict

**The tracked `a=28` trade has NO nonempty proper subtrade.** More precisely,
for the 28 lines of `A` and 28 lines of `R` in
`research/experiments/w37-trades25-20261226/output/a28_trade.json`, the only
pairs of subsets \((A',R')\), \(A'\subseteq A\), \(R'\subseteq R\), with equal
400-point incidence vectors are:

* the empty pair \((A',R')=(\varnothing,\varnothing)\), \(k=0\);
* the whole trade \((A',R')=(A,R)\), \(k=28\).

There is no such pair with \(1\le k\le 27\). In particular there is none for
the requested range \(k=1,\ldots,14\), none for \(k=15,\ldots,27\), and none
with \(k\le24\). This is stronger than the requested test: the trade is
indecomposable not only at the level of its intersection graph, but
conformally (no proper conformal subtrade exists).

This is a finite negative statement about **this explicit trade**. It does not
classify other a=28 trades, does not assert a global lower bound for arbitrary
trades, and does not contradict the conditional capstone minimum 24: no
\(k<24\) subtrade was found here (nor any proper one at all).

## 2. Inputs and canonical verification

Read-only tracked input: `a28_trade.json`
SHA-256 `6f93031c504e9744a3af32179960950afc221a8825c76ebf17f2cc65af52a4d4`.

Clean-room geometry: `geom30.py`, copied unmodified from
`scratch/global-spreads-round30/geom30.py` (SHA-256
`4f670989febd0851ce89a8bc5f3601aa8a36c666df1ca9b820e02b320b12a87f`),
building W(3,7) from the alternating form on PG(3,7). Cross-check against the
tracked geometry (`common.py` from
`research/experiments/w37-drat-a20-round29-20261227`, copied unmodified as
`common.py`; both SHA-256
`12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`):

| Check | Result |
|---|---|
| points / lines | 400 / 400, 8 points per line, 8 lines per point |
| clean-room vs tracked points, lines, `through` | all `True` |
| `len(A), len(R)` | 28, 28, distinct each, disjoint |
| equal full incidence vectors | `True` |
| full incidence histogram on 400 points | `{0:192, 1:192, 2:16}` |
| `common.verify` | `ok=True`, `n2=16`, `partial_spread=False`, `indecomposable=True` |
| `common.verify` bipartite intersection graph | one component `[28,28]`, 256 edges |
| same-side double-point degrees | A: 4 lines degree 2, 24 lines degree 1; R likewise |

Full log: `results/verify_structure.log`. Raw structure:
`structure.json`.

## 3. Elementary certificate: no proper subtrade at any size

Let \(x_i=1\) mean the \(i\)-th line of \(A\) is selected (\(i=0,\ldots,27\)),
and \(y_j=1\) mean the \(j\)-th line of \(R\) is selected
(\(j=0,\ldots,27\)). These are the 56 binary variables used in the solvers.

### 3.1 Single-covered points give forced equalities

Of the 400 points, 192 have full-trade incidence `(inc_A, inc_R)=(1,1)`.
For each such point \(p\) there is a unique line \(a(p)\in A\) and a unique
line \(r(p)\in R\) through it. For any subsets \(A'\subseteq A,R'\subseteq R\),
equality of incidence vectors at \(p\) says

```
inc_{A'}(p) = x_{a(p)} = y_{r(p)} = inc_{R'}(p).
```

So every single-covered point gives an exact equality edge between one
\(A\)-variable and one \(R\)-variable. The remaining 16 points have full
incidence `(2,2)`; each gives only
\(x_{a_1}+x_{a_2}=y_{r_1}+y_{r_2}\) and is not needed for the argument below.
The 192 points with full incidence 0 impose nothing.

### 3.2 The equality graph is connected

Form the bipartite graph \(G_1\) on 56 vertices
\(\{x_A[0],\ldots,x_A[27],y_R[0],\ldots,y_R[27]\}\), with one edge
\((x_{a(p)},y_{r(p)})\) for each of the 192 single-covered points.
Computed facts (`certify_connectivity.py`,
`results/connectivity_certificate.json`, log
`results/connectivity.log`):

* 56 vertices, 192 edges;
* degree histogram `{6:8, 7:48}` (the four lines per side with two double
  points have 6 single points each; the other 24 lines have 7);
* BFS from `A[0]` reaches all **56/56** vertices, so \(G_1\) is connected;
* the BFS tree has **55 edges**, each recorded with its unique single point
  witness and the two line indices. Every recorded tree edge is checked to be
  an actual edge of \(G_1\), and each point is verified to lie on exactly the
  two recorded lines with full incidence `(1,1)`.

### 3.3 Logical consequence

Every equality edge forces its two binary endpoints to be equal. Connectivity
therefore forces all 56 bits to have one common value \(z\in\{0,1\}\):

* \(z=0\): \(A'=R'=\varnothing\), \(k=0\);
* \(z=1\): \(A'=A,R'=R\), \(k=28\).

Hence there are exactly two subset pairs with equal incidence, and **no
nonempty proper subtrade exists at any \(k=1,\ldots,27\)**. In particular, a
\(k=1,\ldots,14\) subtrade would have to be nonempty proper, impossible;
equivalently, any hypothetical subtrade with \(15\le k\le27\) would have a
complement subtrade of size \(28-k\in[1,13]\), also impossible. The direct
connectivity argument already covers both halves without invoking complement
symmetry.

After substituting the single-point propagation, every double-point equation
reduces to \(2z=2z\), which is why `structure.json` shows 16 empty `()=()`
reduced equations. This is a consequence of the connected equality graph, not
an artifact of dropping rows; the solvers below use the original 56 bits and
all original point rows without this preprocessing.

The 55 spanning-tree equalities (child = parent via unique single point \(p\);
`A[i]`/`R[j]` are indices into the sorted sides, followed by the tracked line
number):

```
R[2]  = A[0]   via p=1    (A[0]=0,    R[2]=13)
R[3]  = A[0]   via p=2    (A[0]=0,    R[3]=21)
R[4]  = A[0]   via p=3    (A[0]=0,    R[4]=25)
R[5]  = A[0]   via p=4    (A[0]=0,    R[5]=32)
R[6]  = A[0]   via p=5    (A[0]=0,    R[6]=37)
R[9]  = A[0]   via p=7    (A[0]=0,    R[9]=53)
A[5]  = R[2]   via p=13   (A[5]=98,   R[2]=13)
A[8]  = R[2]   via p=20   (A[8]=144,  R[2]=13)
A[16] = R[2]   via p=34   (A[16]=241, R[2]=13)
A[19] = R[2]   via p=41   (A[19]=292, R[2]=13)
A[24] = R[2]   via p=48   (A[24]=341, R[2]=13)
A[27] = R[2]   via p=55   (A[27]=390, R[2]=13)
A[4]  = R[3]   via p=382  (A[4]=89,   R[3]=21)
A[11] = R[3]   via p=390  (A[11]=190, R[3]=21)
A[17] = R[3]   via p=366  (A[17]=280, R[3]=21)
A[18] = R[3]   via p=358  (A[18]=286, R[3]=21)
A[22] = R[3]   via p=374  (A[22]=324, R[3]=21)
A[20] = R[4]   via p=216  (A[20]=302, R[4]=25)
A[7]  = R[5]   via p=197  (A[7]=131,  R[5]=32)
A[3]  = R[6]   via p=303  (A[3]=78,   R[6]=37)
A[25] = R[6]   via p=337  (A[25]=345, R[6]=37)
R[1]  = A[5]   via p=99   (A[5]=98,   R[1]=7)
R[8]  = A[5]   via p=301  (A[5]=98,   R[8]=47)
R[18] = A[5]   via p=395  (A[5]=98,   R[18]=213)
R[20] = A[5]   via p=200  (A[5]=98,   R[20]=279)
R[22] = A[5]   via p=153  (A[5]=98,   R[22]=303)
R[17] = A[8]   via p=368  (A[8]=144,  R[17]=209)
R[26] = A[8]   via p=248  (A[8]=144,  R[26]=349)
R[15] = A[16]  via p=323  (A[16]=241, R[15]=162)
R[24] = A[16]  via p=142  (A[16]=241, R[24]=323)
R[0]  = A[19]  via p=89   (A[19]=292, R[0]=5)
R[13] = A[19]  via p=190  (A[19]=292, R[13]=130)
R[7]  = A[24]  via p=278  (A[24]=341, R[7]=46)
R[11] = A[24]  via p=156  (A[24]=341, R[11]=85)
R[19] = A[24]  via p=393  (A[24]=341, R[19]=227)
R[16] = A[18]  via p=202  (A[18]=286, R[16]=192)
R[21] = A[18]  via p=40   (A[18]=286, R[21]=283)
R[10] = A[3]   via p=11   (A[3]=78,   R[10]=80)
R[27] = A[3]   via p=161  (A[3]=78,   R[27]=353)
A[6]  = R[1]   via p=100  (A[6]=119,  R[1]=7)
A[10] = R[1]   via p=101  (A[10]=168, R[1]=7)
A[13] = R[1]   via p=102  (A[13]=210, R[1]=7)
A[23] = R[1]   via p=104  (A[23]=336, R[1]=7)
A[26] = R[1]   via p=105  (A[26]=357, R[1]=7)
A[9]  = R[8]   via p=257  (A[9]=151,  R[8]=47)
A[12] = R[8]   via p=289  (A[12]=194, R[8]=47)
A[14] = R[8]   via p=267  (A[14]=215, R[8]=47)
A[2]  = R[17]  via p=277  (A[2]=45,   R[17]=209)
A[15] = R[17]  via p=95   (A[15]=230, R[17]=209)
A[21] = R[26]  via p=97   (A[21]=321, R[26]=349)
A[1]  = R[16]  via p=73   (A[1]=3,    R[16]=192)
R[12] = A[6]   via p=16   (A[6]=119,  R[12]=116)
R[23] = A[6]   via p=222  (A[6]=119,  R[23]=317)
R[25] = A[6]   via p=108  (A[6]=119,  R[25]=332)
R[14] = A[10]  via p=244  (A[10]=168, R[14]=150)
```

These 55 equalities form a tree on all 56 variables, so they alone force all
bits equal. This part is a direct finite proof and does not rely on trusting
any SAT/MILP solver status.

## 4. CP-SAT exact tests (primary requested computation)

`solve_cpsat.py`, OR-Tools CP-SAT `9.15.6755`, 8 search workers, 120 s limit
per solve, random seed 0. Each fixed-\(k\) model was rebuilt independently:

* 56 `BoolVar`s: `xA[0..27]` for A-lines, `yR[0..27]` for R-lines;
* all 400 point-equality linear constraints
  \(\sum_{i:p\in A_i}x_i-\sum_{j:p\in R_j}y_j=0\), present in the model even
  when trivial (192 rows `0=0`, 192 unit equalities, 16 pair-sum equalities);
* explicit cardinalities \(\sum_i x_i=k\) and \(\sum_j y_j=k\).

No objective. Statuses are exact solver statuses; there were no timeouts and
no `UNKNOWN` results.

| k | status | wall s | branches | conflicts |
|---:|---|---:|---:|---:|
| 1 | INFEASIBLE | 0.003940 | 0 | 0 |
| 2 | INFEASIBLE | 0.000757 | 0 | 0 |
| 3 | INFEASIBLE | 0.000961 | 0 | 0 |
| 4 | INFEASIBLE | 0.001213 | 0 | 0 |
| 5 | INFEASIBLE | 0.000788 | 0 | 0 |
| 6 | INFEASIBLE | 0.000872 | 0 | 0 |
| 7 | INFEASIBLE | 0.000764 | 0 | 0 |
| 8 | INFEASIBLE | 0.000691 | 0 | 0 |
| 9 | INFEASIBLE | 0.000812 | 0 | 0 |
| 10 | INFEASIBLE | 0.000795 | 0 | 0 |
| 11 | INFEASIBLE | 0.000688 | 0 | 0 |
| 12 | INFEASIBLE | 0.000716 | 0 | 0 |
| 13 | INFEASIBLE | 0.000766 | 0 | 0 |
| 14 | INFEASIBLE | 0.000931 | 0 | 0 |

Total CP-SAT wall time for the 14 primary fixed-k solves: **0.014694 s**
(max 0.003940 s). All had 0 branches and 0 conflicts, i.e. infeasibility was
already established by root propagation/presolve.

Additional CP-SAT runs:

| model | status | wall s |
|---|---|---:|
| aggregate \(1\le\sum x_i\le14\), \(1\le\sum y_j\le14\), no fixed k | INFEASIBLE | 0.001041 |
| control k=0 | OPTIMAL, solution empty verified equal incidence | 0.023254 |
| control k=28 | OPTIMAL, solution full A,R verified equal incidence | 0.009793 |
| extension k=15..27 (13 separate fixed-k models) | all INFEASIBLE | each < 0.0013 |

For controls, `solve_cpsat.py` read back the selected indices and verified
subsets, disjointness, cardinality and exact equality of all 400 incidences.
Raw per-k statistics and control certificates: `results/cpsat_results.json`,
log `results/cpsat.log`.

## 5. Independent corroboration

### 5.1 PySAT CaDiCaL 1.95 (direct Boolean encoding, totalizer cardinality)

`solve_sat.py`, PySAT `1.9.dev27`, solver `cadical195`.
CNF variables 1..28 are `x_A`, 29..56 are `y_R`. Base CNF has 544 clauses:
192 single points each give two equivalence clauses
\(x_a\leftrightarrow y_r\); each of the 16 double points gives 10 direct
truth-table clauses forbidding assignments of its four variables with unequal
pair sums. Exact cardinality \(\sum x=k\), \(\sum y=k\) is added via
`CardEnc.equals(..., EncType.totalizer)` onto auxiliary variables starting at
57, freshly for each k.

| k | CaDiCaL status | wall s | conflicts | decisions |
|---:|---|---:|---:|---:|
| 1 | UNSAT | 0.0039 | 2 | 1 |
| 2 | UNSAT | 0.0050 | 4 | 3 |
| 3 | UNSAT | 0.0048 | 5 | 5 |
| 4 | UNSAT | 0.0046 | 5 | 8 |
| 5 | UNSAT | 0.0069 | 3 | 5 |
| 6 | UNSAT | 0.0046 | 3 | 5 |
| 7 | UNSAT | 0.0049 | 4 | 11 |
| 8 | UNSAT | 0.0050 | 15 | 19 |
| 9 | UNSAT | 0.0048 | 14 | 18 |
| 10 | UNSAT | 0.0047 | 7 | 34 |
| 11 | UNSAT | 0.0049 | 7 | 41 |
| 12 | UNSAT | 0.0048 | 3 | 12 |
| 13 | UNSAT | 0.0048 | 3 | 12 |
| 14 | UNSAT | 0.0050 | 4 | 25 |

Total primary wall time **0.068754 s** (max 0.006941 s). Extension k=15..27:
all UNSAT. Controls: k=0 SAT with x,y both empty; k=28 SAT with all 28+28
variables selected (checked from returned model). Raw data:
`results/sat_results.json`, log `results/sat.log`.

Honest scope: these are the solver's complete UNSAT answers without a DRAT
export; the independent elementary proof in Section 3 does not depend on
them.

### 5.2 SciPy/HiGHS MILP

`solve_milp.py`, SciPy `1.18.0` `scipy.optimize.milp` (HiGHS), zero objective,
56 integer variables with bounds [0,1], 400 point-equality rows plus two
explicit cardinality rows, 60 s limit per solve.

| test | HiGHS status | wall summary |
|---|---|---|
| k=1..14 fixed | all INFEASIBLE (status code 2) | total 0.104840 s, max 0.022981 s |
| extension k=15..27 | all INFEASIBLE | each <0.008 s |
| control k=0 | OPTIMAL (code 0), selected sizes [0,0], integral, equal incidence | 0.0075 s |
| control k=28 | OPTIMAL (code 0), selected sizes [28,28], integral, equal incidence | 0.0083 s |

Raw data: `results/milp_results.json`, log `results/milp.log`.

### 5.3 Agreement

All three independent solver backends (CP-SAT, CaDiCaL, HiGHS) agree on every
k=1..27: no feasible subset pair, with no UNKNOWN/LIMIT statuses. Both
positive controls (k=0 empty, k=28 full) are feasible in all three, and the
elementary connectivity proof explains why these are the only two.

## 6. Artifacts and reproduction

All outputs are in `scratch/a28-subtrade-round30/` (gitignored), far below
100 MB. No tracked file was edited or committed.

| file | purpose |
|---|---|
| `geom30.py` | clean-room W(3,7) geometry (copied unchanged) |
| `common.py` | tracked verifier (copied unchanged; hash equal) |
| `explore.py` -> `structure.json`, `results/verify_structure.log` | canonical verify, incidence, single/double points, equality-component exploration |
| `certify_connectivity.py` -> `results/connectivity_certificate.json`, `results/connectivity.log` | 56-vertex equality graph, BFS 55-edge spanning tree, elementary proof |
| `solve_cpsat.py` -> `results/cpsat_results.json`, `results/cpsat.log` | primary CP-SAT k=1..14, aggregate, controls, extension |
| `solve_sat.py` -> `results/sat_results.json`, `results/sat.log` | independent PySAT/CaDiCaL exact CNF tests |
| `solve_milp.py` -> `results/milp_results.json`, `results/milp.log` | independent SciPy/HiGHS MILP tests |
| `summarize.py` -> `results/summary.json`, `results/summarize.log` | re-reads all outputs, asserts all statuses/controls/certificate, emits compact summary |

Reproduce from the repository root (PowerShell):

```powershell
python scratch/a28-subtrade-round30/explore.py
python scratch/a28-subtrade-round30/certify_connectivity.py
python scratch/a28-subtrade-round30/solve_cpsat.py
python scratch/a28-subtrade-round30/solve_sat.py
python scratch/a28-subtrade-round30/solve_milp.py
python scratch/a28-subtrade-round30/summarize.py
```

The only tracked files read were `a28_trade.json`, `common.py`, and the
geometry modules imported by `common.py` (`w37-quotient-exact-20261206`),
all read-only. The side mapping noted by the lead (`A -> P`, `R -> N`, both
sides symmetric) does not affect the result: the test is symmetric between
the two sides and the proof treats both identically.
