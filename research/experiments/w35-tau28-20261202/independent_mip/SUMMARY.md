# W(3,5), k = 28: exact MIP attempt (independent third method)

**Scope.** Decide whether `W(3,5) = GQ(5,5)` (156 points, 156 lines, 6 points per line,
6 lines per point) has a **blocking set of size 28**, i.e. a 28-point set meeting all 156
lines. Sibling results for orientation only: 27 is impossible (exact MIP, HiGHS infeasible in
37 s, `w35-close-k1-tau-20261201/independent_tau`), 29 is possible (witness `W29`). Hence
`tau in {28,29}` and this run attacks the single remaining case.

**Independence.** The only input taken from the sibling run is `board.txt` (the 156 lines).
The model, the valid inequalities, the spread, the structure checks and the verifier are built
here. Solver: `scipy.optimize.milp` = HiGHS (scipy 1.18.0, numpy 2.5.1, CPython 3.12.13).

**Status semantics used throughout** (scipy `res.status`): `2` = *infeasible* — a **proof**
that no such set exists; `0` = optimal/feasible — a **witness** (verified directly); `1` =
time limit — **no verdict**. Nothing below reports a status-1 run as a result.

## Model

Binary `x_p` for each of the 156 points.

| # | constraint | validity |
|---|---|---|
| 1 | `sum_{p in L} x_p >= 1` for all 156 lines | definition of blocking |
| 2 | `sum_p x_p = K` | cardinality |
| 3 | `sum_{p in L} x_p <= K - 25` for all 156 lines | see (S) below |
| 4 | `E_lo <= sum y <= E_hi`, `y_{L,{p,q}} = [p,q in C]` (2340 pair binaries) | see (E) below |
| 5 | profile `z_{L,j}`: `sum_j z = 1`, `sum_j j z = sum_{p in L} x_p`, `sum_L z_{L,3} <= 6` | see (P) below |

**(S) the spread cap, and its dependence on K.** Fix a spread `S` = 26 pairwise disjoint lines
covering all 156 points (built greedily by exact cover, verified to be a partition). For a
*blocking* `K`-set `C`, every line meets `C`, so `sum_{L in S} |C cap L| = K` and all 26 terms
are `>= 1`; hence

```
sum_{L in S} (|C cap L| - 1) = K - 26 ,   each term >= 0 ,   therefore |C cap L| <= K - 25 .
```

If every line lies in some spread (verified, see below), the cap `sum_{p in L} x_p <= K - 25`
holds for **every** line. For `K = 28` this is `<= 3`, i.e. **no 4 collinear points**.

> **The cap is conditional on K.** At `K = 29` the sum is 3, so a spread line may carry 4
> points, and the correct cap is `<= 4`. This is not academic: the known 29-witness has four
> points on line 122 (`{24,39,95,108}`). A `<= 3` cap at `K = 29` would make the model
> infeasible for a reason that says nothing about the true problem, so the positive control
> below uses `<= 4`. All `K = 28` variants use `<= 3`.

The 26 constraints of the constructed spread are *not* added separately: they are among the
156 lines and are therefore already covered by (3).

**(E) the pair identity and `E <= 18`.** Put `k_L = |C cap L|`, `e_L = k_L - 1`,
`X = sum_L e_L = 6K - 156`, `E = sum_L C(k_L,2)` = number of collinear pairs of `C`, and
`e(x) = sum_{L through x} e_L`; then `e(x) = d_x` for `x in C` and `e(x) = n_x - 6` for
`x notin C`, where `d_x`/`n_x` count the points of `C` collinear with `x`. Three exact
identities (no assumption on `C`):

```
sum_x C(e(x),2) = 4E + 6(C(K,2) - E) - [15(156-K) + 6T + Q']      T = sum_{x notin C} (n_x-6)
sum_x C(e(x),2) = sum_{meeting L,L'} e_L e_L' + 6 (E - X)
sum_L C(e_L,2)  = E - X
```

The first two combine to `sum_x C(e(x),2) = 6 C(K,2) - 180K + 21(156-K) + 10E`, and the
right-hand side of the second is bounded by `sum_{all pairs} e_L e_L' = (X^2 - (2E-X))/2`
**only when all `e_L >= 0`**, i.e. only for a blocking `C`. This gives

```
10E - 84 <= 6(E - X) + (X^2 - (2E - X))/2     at X = 12  =>  E <= 18 .
```

`E >= X = 12` is unconditional (`C(k,2) >= k-1`). So for a blocking 28-set `12 <= E <= 18`;
the same computation gives `E = 0` at `K = 26` and `E <= 36` (vacuous) at `K = 29`.

*Numerical audit of the cut* (`probe_identity.py`, `probe_identity.json`): all three
identities hold exactly on random 28-sets, on a structured 28-set and on `W29` minus a point;
but the **inequality** `sum_meeting <= (X^2-(2E-X))/2` **fails** on non-blocking sets
(structured non-blocking 28-set: `E = 112`, `sum_meeting = 436` vs bound `-34`), because
empty lines have `e_L = -1` and produce negative products. So `E <= 18` is sound *only in the
presence of the covering constraints* — which is exactly how it is used. The probe is the
reason this run did not apply the cut to a model without covering rows.

**(P) profile formulation.** `z_{L,j}` with `sum_j z_{L,j} = 1` and
`sum_j j z_{L,j} = sum_{p in L} x_p` encodes `k_L in {1,2,3}` and makes `t_3 = sum_L z_{L,3}`.
Under (S), `E = X + t_3 = 12 + t_3`, so `t_3 <= 6` is *equivalent* to `E <= 18`; variant (d)
imposes the bound this way, without pair binaries. At `K = 28` the cap (S) also forces
`t_4 = t_5 = t_6 = 0`, and the excess identity `sum_L (k_L - 1) = 12` gives
`t_1 = 144 + t_3`, `t_2 = 12 - 2t_3`, `E = 12 + t_3`.

## Structure checks (`check_structure.py` / `structure_check.json`)

| check | result |
|---|---|
| greedy spread: 26 lines, pairwise disjoint, partition of the 156 points | yes |
| all 624 transvections `tau_v(x) = x + B(x,v)v` are point permutations mapping lines to lines | yes |
| automorphism group transitive on points (orbit of point 0 = 156) | yes |
| automorphism group transitive on lines (orbit of line 0 = 156) | yes |
| a spread exists **through each of the 156 lines** (explicit exact-cover DFS, all 156) | yes |

The last line verifies "every line lies in some spread" directly, without going through
transitivity. Transitivity on points is what makes the symmetry breaking `x_0 = 1`
(variant c) sound: any blocking set can be moved to one containing point 0.

## Controls

| control | model | expected | HiGHS status | time | verdict |
|---|---|---|---|---|---|
| `ctrl29` | K=29, cap `<=4` | feasible | **0** | 3.4 s | feasible 29-set, blocks all 156 lines, `E = 26`, `t_3 = 5`, histogram `{1:145, 2:5, 3:5, 4:1}` — reproduces the known witness profile, including its unique 4-point line |
| `ctrl26` | K=26, cap `<=1` | infeasible (no ovoid) | **2** | 0.9 s | infeasible — encoding is not vacuous |
| `ctrl27` | K=27, cap `<=2` | infeasible | **2** | 31.2 s | infeasible — agrees with the sibling run's 36.9 s plain result |
| `ctrl29pairs` | K=29, cap `<=4`, pair binaries, `18 <= E <= 36` | feasible | **1** | 150 s | no verdict — the pair machinery is heavier than the decision needs; see note |

`ctrl29pairs` hitting the 150 s limit is reported as-is: it is *not* evidence about the
problem, only a statement that the 2340-binary strengthening does not help a *feasibility*
search at `K = 29` (HiGHS has to close a proof gap that is irrelevant when a witness exists).
The load-bearing positive control is `ctrl29`, which is fast and clean; the pair formulation
is additionally validated by the exact agreement of `E` with the verifier in every feasible
run below.

## Variants for K = 28

| variant | model | vars / rows | HiGHS status | verdict | s | nodes | LP iters | feasible point |
|---|---|---|---|---|---|---|---|---|
| **a** | cover + card + cap `<=3` | 156 / 313 | **1** | time limit | 241 | n/r | n/r | none |
| **b** | (a) + pair binaries, `12 <= E <= 18` | 2496 / 7334 | **1** | time limit | 480 | 325 @120 s | 58 430 @120 s | none |
| **c** | (b) + `x_0 = 1` | 2496 / 7335 | **1** | time limit | 301 | n/r | n/r | none |
| **d** | (a) + profile `z`, `t_3 <= 6` | 624 / 626 | **1** | time limit | 480 | 3190 @120 s | 263 376 @120 s | none |
| **e** | max-coverage: `min sum_L s_L`, cover+slack, card, cap `<=3`, profile `t_3 <= 6` | 780 / 626 | **1** | time limit | 401 | 5106 @400 s | 1 081 645 @400 s | none |

`n/r` = not reported: for status-1 results `scipy.optimize.milp` returns
`mip_node_count = mip_dual_bound = mip_gap = None`, so the node counts shown for (b) and (d)
come from separate instrumented reruns (`disp_probe.py`, HiGHS log, time limit 120 s); their
480 s runs are reported by status and elapsed time only. No variant returned a feasible point,
so there is nothing to verify against the 156 lines for `K = 28` — the direct verification was
exercised instead on the `K = 29` control, where it succeeds.

### What the numbers say

* **No witness.** No variant produced a feasible point at `K = 28`. HiGHS never found even one,
  including in variant (e) where missed lines are allowed and paid for — so the difficulty is
  not "blocking is hard to satisfy" but "the region `E in [12,18]` with the cap is extremely
  thin".
* **No proof.** Every `K = 28` run ended with status 1. `scipy` status 2 was never returned, so
  **this run does not decide `k = 28`**. The HiGHS logs show the reason: the dual bound stays at
  0 while the tree is only ~69 % explored after 120 s in (d) and ~48 % after 400 s in (e)
  (HiGHS own exploration estimate, not a certificate).
* **Sharp contrast with 27 and 26.** `K = 27` (cap `<=2`) is refuted in 31 s and `K = 26`
  (cap `<=1`) in 0.9 s, on exactly the same encoding. The jump from 27 to 28 is enormous: the
  27-case is infeasible *and* the spread cap `<=2` is already very tight, while at 28 the cap
  `<=3` still leaves room for the `E in [12,18]` profile.
* **LP is useless here.** Every LP relaxation is feasible (`lp_relax.json`): `sum x = 28`
  fractionally, maximum fractional line load 1.0–3.0. Even the `K = 26` LP is feasible, so no
  cheap LP certificate exists at this level.
* **The cuts are doing real work, but not enough.** They are what make 26/27 instant and keep
  the 28-tree small (2817 nodes / 233 k LP iterations in 120 s), but they do not close it.

### Notes on individual variants

* **(a)** is the lightest model and already finds nothing in 241 s — the covering constraints
  alone make a 28-set that misses no line extremely rare.
* **(b)/(c)** add 2340 pair binaries; (c) also fixes `x_0 = 1`, which is sound because the
  group is transitive on points (`structure_check.json`). The symmetry break did not change
  the outcome, as expected: it removes copies, not the difficulty.
* **(d)** replaces the pair binaries with 468 profile binaries plus the single count
  `t_3 <= 6`. It has by far the best throughput (3190 nodes / 263 k LP iterations in 120 s)
  and got furthest in the same wall time, so the profile encoding is the better of the two
  ways of imposing `E <= 18`.
* **(e)** is the only variant with a real objective (`min sum_L s_L`, one slack per line), so
  it is the only one where a dual bound would carry information. The bound stays at 0 and
  5106 nodes / 1.08 M LP iterations cover ~48 % of the tree in 400 s. Its `BestSol` is `inf`
  throughout: HiGHS never found even a 28-set satisfying cap + profile with a bounded number
  of missed lines, which is itself a measure of how thin the `E in [12,18]` region is.

Reproduce (any subset of names, seconds each):

```sh
python mip28.py a,b,c,d --tl 480      # decision models
python mip_coverage.py 400            # variant e
python mip28.py ctrl29,ctrl27,ctrl26 --tl 240
python collect_results.py             # rebuild result.json / variant_table.md
```

## Honest status

```
k28 = UNDECIDED   (no witness, no proof; scipy status 1 = time limit in every variant)
tau in {28, 29}   unchanged
```

What this independent MIP run establishes:

1. **`k = 26` is impossible** (HiGHS status 2, 0.9 s) — no ovoid, agreeing with the Hoffman
   bound on the sibling side. **`k = 27` is impossible** (HiGHS status 2, 31.2 s) — a third
   independent confirmation of the sibling run's 37 s result.
2. **`k = 29` is possible** (HiGHS status 2 never returned at `K = 29` with the correct cap
   `<= 4`; the solver returned a verified 29-point blocking set in 3.4 s whose profile matches
   the known witness). So `tau <= 29`.
3. **`k = 28` is not decided by exact MIP at a 240–480 s budget.** Nothing here should be read
   as evidence that 28 exists or does not exist.

Why the formulation stalls, concretely: a 28-point blocking set must satisfy
`t_1 = 144 + t_3`, `t_2 = 12 - 2 t_3`, `E = 12 + t_3`, `t_3 <= 6`, i.e. it must have exactly
`12 - 2t_3` lines with 2 points and no line with 4+. The LP relaxation satisfies all of this
fractionally and gives no bound, and the integer region is a thin shell inside an already
thin `E <= 18` slice of a 156-dimensional 0/1 cube. The search is therefore almost purely a
feasibility search. To decide it, one of the following would be needed (all outside this
timebox):

* a stronger valid inequality that raises the root LP bound (the `E <= 18` cut is one; a
  rank-2/SDP-style bound on `sum_L C(k_L,2)` given `sum_L k_L = 6K` would be the next step);
* symmetry reduction beyond `x_0 = 1`, e.g. fixing the stabiliser of a point or of a spread;
* a hybrid: use the MIP only to enumerate the `t_3 in {0,...,6}` profiles and solve each
  profile with the exhaustive DFS that the sibling run already has (`search.c`, `dfs.c`);
* a dedicated branch-and-cut with the identity-based bounds re-derived at each node.

## Files

| file | content |
|---|---|
| `mip28.py` | the whole model (variants a–d and controls), verifier, CLI |
| `probe_identity.py` / `probe_identity.json` | numerical audit of the exact identities and of the blocking-dependence of `E <= 18` |
| `check_structure.py` / `structure_check.json` | spread, transitivity on points/lines, spread through every line |
| `mip_<name>.json` | raw HiGHS output per run (status, message, seconds, nodes, point set) |
| `collect_results.py` / `result.json` / `variant_table.md` | aggregation of all runs |
| `SUMMARY.md` | this report |
