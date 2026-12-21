# W(3,7): K(1) via the vertex-transitivity of H  —  symmetric reduction

**Status: NOT closed.** The reduction asked for is *verified* and reduces the instance
from 343 to **294 binaries**, but the exact value does not close in the budget: the root
LP bound of the reduced instance is 48 against an optimum near 31, so branch and bound
cannot get there in minutes.

Certified (this directory, machine-checked):

```
alpha(G1) >= 31   (witness of 31 points, verified from coordinates AND from the board file)
alpha(G1) <= 45   (HiGHS dual bound, 294 binaries, 6,432 rows, 420 s, 2,448 nodes)
                 =>  K(1) = 2 + alpha(G1)  =>  33 <= K(1) <= 47
LP/spectral:      alpha(G1) <= 48, alpha(H) <= 49, Hoffman alpha(H) <= 49
```
The best *upper* bound for K(1) is therefore still the literature value
`q^2 - q + 1 = 43` (Tallini); the MILP bound obtained here (47) and in the sibling
experiment (46) are both weaker.

## 1. The reduction, re-derived and verified

`W(3,q)`: points = all points of `PG(3,q)`, and `x, y` are collinear iff
`B(x,y) = x0y1 - x1y0 + x2y3 - x3y2 = 0` (B alternating, so every point is isotropic).

| step | statement | verification (`setup_check.json`) |
|---|---|---|
| chart | `p0 = (1,0,0,0)`; `perp(p0) = {p : p1 = 0}`; `H = {p1 != 0} = F_q x F_q^2` | `|H| = 343`, `|perp(p0)| = 57`, `N[v0] = slice t=0`, `|N[v0]| = 49` |
| adjacency | `(t,u) ~ (s,v) <=> t - s + w(u,v) = 0`, `w(u,v) = u2v3 - u3v2` | **58,653 pairs, 0 mismatches** |
| Cayley | `(t,u)*(s,v) = (t+s-w(u,v), u+v)`; `x ~ y <=> x y^{-1} in S`, `S = {(0,w) : w != 0}` | **0 mismatches, `|S| = 48`, S inverse-closed** |
| translations | all 343 right translations are automorphisms | **343 built, 0 failures** (full `A[P,P] == A` test) |
| transitivity | orbit of `v0` under the translations is all of `H` | **343/343** |

Consequently every vertex of `H` lies in some maximum independent set, and

```
alpha(H) = 1 + alpha(H - N[v0]),      H - N[v0] =: G1 = {t != 0},  |V(G1)| = 294
K(1)    = 1 + alpha(H) = 2 + alpha(G1).
```

`G1`: **294 vertices, 6,048 edges (41.2-regular), 384 line cliques** (the 392 lines not
through `p0`, 8 of them losing the one point inside `N[v0]`). This is exactly the instance
the task specifies; the numbers 294/6048/384 are the "exact instance sizes".

## 2. Why the reduction does not unlock the problem: 56 clique covers

For every `q0 in perp(p0) \ {p0}` (56 points) the 49 lines through `q0` that are not
contained in `perp(p0)` **partition `H` into 49 cliques of size 7** (`setup_check.json:
clique_covers: 56 covers, 49 lines each`). Hence `alpha(H) <= 49`, and this combinatorial
bound is exactly the value of the LP with all clique rows:

| instance | rows | LP |
|---|---|---|
| H (343) edges only | 8,232 | 171.5 |
| H (343) edges + 392 cliques | 8,624 | **49.0** |
| G1 (294) edges only | 6,048 | 147.0 |
| G1 (294) edges + 384 cliques | 6,432 | **48.0** |

Matching the sibling experiment: no LP, spectral or Hoffman argument can separate 31 from
48; the whole gap has to be closed by branch and bound. That is the honest reason the
method fails here, and it is a property of the instance, not of the budget.

## 3. MILP runs (HiGHS through `scipy.optimize.milp`, `mip_rel_gap = 0`, single-threaded)

| formulation | vars | rows | time limit | nodes | incumbent (alpha(G1) >=) | dual (alpha(G1) <=) |
|---|---|---|---|---|---|---|
| max IS | 294 | 6,432 | 420 s | 2,448 | **31** | **45** |
| min vertex cover (`y_u+y_v >= 1`, `y(C) >= |C|-1`) | 294 | 6,432 | — | — | — | — |

The min-VC model is correct (at q = 3 it returns VC = 13, i.e. alpha = 5, agreeing with
the max-IS model) but at q = 7 HiGHS terminates the process abnormally, with no solution
and no diagnostic (`exit code 1`, empty output, repeated). It is therefore **not** used as
evidence here; an earlier, sign-buggy version of the same model reported "infeasible" and
that output has been deleted rather than reported.

The max-IS run independently reproduced the 31-point witness found by the structural
construction (below), i.e. two different means agree on 31.

The dual bound 45 for `G1` corresponds to `K(1) <= 47`, weaker than the sibling's 45 for
the 343-variable form (`K(1) <= 46`) and weaker than Tallini's 43: the reduction buys a
20 % smaller model but the LP/dual gap scales with it, so the certified upper bound does
not improve.

### (a) Fixing a second vertex: **not valid** (recorded negative result)

The automorphism group used is `(t,u) -> (lam^2 t + c, lam A u)`, `A in SL(2,q)`
(`|SL(2,7)| = 336`, verified). Its orbits on `G1` are

```
{(t,u) : u != 0, t in {1,2,4}}  144      {(t,u) : u != 0, t in {3,5,6}}  144
{(t,0) : t in {1,2,4}}            3      {(t,0) : t in {3,5,6}}            3
```

The largest orbit has size **144**, and the complement of one orbit has 150 vertices,
which is far more than 31, so nothing forces a maximum independent set of `G1` to meet a
given orbit. Fixing a second vertex would therefore only give a *lower* bound. The
tempting 245-variable instance `G2 = {t not in {0,1}}` (LP bound 40) is available under
the conditional inequality

```
alpha(G1) <= max( alpha(G1 - O), 1 + alpha(G2) ),      O = a 144-orbit,
```

which would need a second (150-variable) run to certify; it is **not** used here.

## 4. Lower bound: 31 points in G1, verified twice

`witness_g1.py` takes the sibling experiment's 32-point independent set in `H`
(re-verified here from coordinates: 528 pairs, no orthogonal pair), translates it by
`y^{-1}` (an automorphism, so size is preserved) so that it contains `v0`, and drops
`v0`. All 31 remaining points automatically lie in `G1 = {t != 0}`.

| check | result |
|---|---|
| coordinates (`verify_witness.py`) | 31 points, nonzero, isotropic, **465 pairs, 0 orthogonal** |
| board file alone | all 400 lines contain at most one witness point; histogram `{0: 152, 1: 248}` |

So `alpha(G1) >= 31` and `K(1) = 2 + alpha(G1) >= 33`.

## 5. Controls on the same code path (`controls.json`)

| q | H | G1 | alpha(G1) | K(1) = 2 + alpha(G1) | nodes | time | expected |
|---|---|---|---|---|---|---|---|
| 3 | 27 v | 18 v | 5 | **7** | 6 | 1.95 s | 7 (matches) |
| 5 | 125 v | 100 v | 15 | **18** | 7,791 | 116.3 s | 18 (matches) |

Both controls pass through the identical reduction and solver, so the pipeline is
validated at the two sizes where the answer is known. (Also spot-checked: the min-VC
model returns VC = 13 on the q = 3 instance, i.e. alpha = 5, agreeing with the max-IS
model.)

## 6. Files

| file | content |
|---|---|
| `k1vt.py` | board from coordinates, chart, Heisenberg Cayley model + translation check, slices, LP/MILP helpers, independence check |
| `run_setup.py` / `setup_check.json` | all structural verifications, instance sizes, LP bounds, 56 clique covers, stabiliser orbits |
| `run_milp.py` / `milp_g1max.json`, `milp_g1vc.json` | max-IS and min-VC formulations on G1 |
| `witness_g1.py` / `witness_g1.json` | the 31-point set in G1 (translated sibling witness) |
| `verify.py`, `verify_witness.py` / `verify_g1_witness.json` | the two independent verifications |
| `run_controls.py` / `controls.json` | q = 3 and q = 5 controls |

Environment: Python 3.12.13, numpy 2.5.1, scipy 1.18.0 (HiGHS), 16 logical cores, at most
two solver processes at a time, single-threaded solves.

## 7. What would actually close it

The instance is a max-cap problem whose LP bound is the clique-cover bound 48/49, so
nothing LP-like helps. The realistic options are (i) a dedicated maximum-clique branch and
bound on the complement (dense, ~0.86) with a clique-cover bound taken from the 56 covers
above — that bound is the only cheap one that is tight for this graph; (ii) a bespoke
"cap in `AG(3,q)`" search with the `T_u`-fibre pigeonhole, i.e. the difference structure
`t_u - t_v != -w(u,v)`; or (iii) a published bound on partial ovoids of `W(3,q)`, `q` odd,
which is far from 33 in the literature.
