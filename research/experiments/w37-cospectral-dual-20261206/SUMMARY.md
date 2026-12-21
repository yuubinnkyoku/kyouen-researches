# The dual quadrangle: an explicit 3-ovoid of Q(4,7), and why spectra cannot decide Q9.1

Q9.1 asks whether `W(3,7)` has a 3-ovoid. This experiment does not answer it. It
answers a methodological question that had to be settled first: **can the
question be settled by looking at the point graph?** It cannot, and here is a
witness.

## 0. Verdict

1. **A verified 3-ovoid of `Q(4,7)` exists and is machine-checkable.** 150 lines
   of `W(3,7)` covering each of the 400 points exactly three times; 140 of them
   are invariant under an order-5 element and all 140 are verified
   (`lineside_witness.json`, exhaustive at 30769 nodes, `capped=false`). This is
   an independent realisation of BLT 2009 Example 5.
2. **The point graph cannot see the difference.** `N N^T = A_W + 8I` and
   `N^T N = A_Q + 8I`, so both point graphs are `SRG(400,56,6,8)` with spectrum
   `56^1 6^224 (-8)^175`; neighbourhoods induce `8K_7`; both have exactly 400
   8-cliques and 68600 disjoint 8-clique pairs. One side has solutions, the
   other is open. Hence **no argument from the spectrum, the SRG parameters, the
   local structure or the clique structure can settle Q9.1.**
3. **The defect identity explains all of it.** For `|S| = m(q²+1)`,
   `defect(S) = 2q·||Π_{q-1}(1_S − (m/(q+1))·1)||²`; a 3-ovoid is exactly an
   equality case, so no isoperimetric improvement of the expander bound is
   possible. At `q=7, m=3`: `defect = 14·||Π_6 w||²`.
4. **The `defect 14` floor of the earlier local search carries no evidential
   weight.** The identical kernel solves `m=3` at `q=5` on *both* sides in
   0.04 s, and at `q=7` fails on *both* sides (14 for points, 28–36 for lines)
   even though the line side provably has 140 solutions. HiGHS likewise times
   out at 240 s on the feasible line system.

So the asymmetry is real but it lives in the **orientation of the incidence
matrix**, not in any spectral invariant. The point and line actions of
`PGSp(4,7)` are inequivalent `G`-sets — `W(3,7)` has spreads but no ovoids for
odd `q` — and that is the only place a non-blind argument can start.

## 1. Geometry (`geom.py`)

One incidence table gives both quadrangles: points and totally isotropic lines
of `PG(3,7)` under `<x,y> = x0y1 − x1y0 + x2y3 − x3y2`, and the Klein dual
`Q(4,7)` whose points are the lines of `W(3,7)` and whose lines are the stars
at points of `W(3,7)`.

| check | value |
|---|---|
| points / lines | 400 / 400 = (q²+1)(q+1) |
| line size / lines per point | 8 / 8 |
| incidences | 3200 |
| non-orthogonal pairs on a line | 0 |
| orthogonal pairs off every line | 0 |
| lines maximal totally isotropic (`L^⊥ = L`), 40 sampled | 0 failures |
| `|x^⊥|` (polar lemma) | 57 = 1 + 8·7 |
| point graph of `W` / of `Q` | `SRG(400,56,6,8)` both |

## 2. The witness (`lineside_witness.py`)

`quotient.py`'s `side="lines"` model varies over line orbits and imposes, for
every point orbit, total coverage `m·|orbit|`; invariance makes the coverage
constant on orbits, so a solution is exactly a set of lines meeting every point
in three lines. For the order-5 cell `p5_02` (80 line orbits, all of size 5, 81
equations):

```
solutions 140, nodes 30769, capped false
each: 150 lines, load histogram {3: 400}, defect 0
      t − (3/8)·1 is a −8 eigenvector of A_Q, residual 0.0, ||w_6||² < 1.1e-28
```

The count 140 at 30769 nodes is already recorded in K1739; this run reproduces
it independently and adds the identification as a 3-ovoid of `Q(4,7)`, the
`-8` eigenvector check and the explicit solution set.  The per-cell round-41
JSON holds only one solution because it ran with a limit. Note `A_Q` is the
line-intersection graph, and its spectrum is again `56^1 6^224 (-8)^175`.

## 3. Why the layered construction is unavailable (`spreads.py`)

A spread of `W(3,7)` is 50 disjoint lines covering all 400 points. Three
pairwise disjoint spreads would give a 150-line 3-cover for free. They do not
exist:

| q | spread found | disjoint partner | nodes for the partner search |
|---|---|---|---|
| 3 | 10 lines | none (exhaustive) | 46 |
| 5 | 26 lines | none (exhaustive) | 2219 |
| 7 | 50 lines | none (exhaustive, 40 independent tries) | 87k–98k each, cap 2M never hit |

`q=3` and `q=5` agree with the existing complete censuses (36 and 300 spreads,
zero disjoint pairs), which is the cross-check that the exact cover is right.
On the point side the analogous layering would split a 3-ovoid into three
50-point parts each meeting a line at most once; counting `Σ_L |A∩L| = 8·50 =
400 = #lines` forces `A` to be an ovoid, and `W(3,q)` has none for odd `q`. So
both layered routes are dead and `Q(4,7)`'s 3-ovoid is not layered.

## 4. The defect identity (`spectral.py`)

For any 150-subset of either geometry,

```
defect(S) = Σ_L (|S∩L| − 3)² = 14·||Π_6(1_S − (3/8)·1)||²
```

checked on 5 random sets per side (`|defect − 14||w_6||²| < 1e-6`) and on all
140 witnesses (`defect = 0`, norm `< 1.1e-28`). The identity holds because the
two non-trivial eigenvalues are `q−1` and `−(q+1)`, so `defect = (r−s)||w_r||²`
with `r−s = 2q = 14`; the derivation is in K1745.

## 5. Calibration of the search (`dualsearch.py`, `q5_control.py`, `milp_q47.py`)

Same kernel, same objective, only the geometry substituted (asserted, no
multiprocessing: a Windows spawn would silently drop the patch and search
`W(3,7)`).

| instance | result |
|---|---|
| `q=5, m=3`, points | defect 0 at 0.04 s, size 78, loads `{3:156}` |
| `q=5, m=3`, lines | defect 0 at 0.04 s, size 78, loads `{3:156}` |
| `q=7, m=3`, points | defect 14 in 8/8 seeds, `{2:7, 3:386, 4:7}` |
| `q=7, m=3`, lines | 28, 34, 34, 32, 30, 36, 28, 34 — never 0 |
| `q=7, m=3`, lines, HiGHS MILP | time limit at 240 s, no integral point |

The last two rows are the point: the line system has 140 verified solutions and
both a tabu search and a MIP solver fail on it. Therefore the point side's
floor at 14 measures the kernel, not the geometry.

## 5b. m = 2, both sides (`m2_census.py`)

The same model at `m = 2` (size 100), over all 12 prime-order representatives.

| side | found | exhaustive? | nodes |
|---|---|---|---|
| points (2-ovoid of `W(3,7)`) | `p5_02` only: 100 points, `bad = 0` | 12/12, no caps | 17439 |
| lines (2-ovoid of `Q(4,7)`) | none | 12/12, no caps | 1152 |

The point side is a positive control (BLT Thm 5.1 partitions `W(3,q)` into
2-ovoids for odd `q`); the line side is therefore informative: no element of
order 3, 5 or 7 fixes a 2-ovoid of `Q(4,7)`. BLT Table 1 lists `m = 2` for
`q = 7` as unknown, and this does **not** fill that cell — "no invariant
solution" is not "no solution". Order 2 is not covered: the central
involution fixes all 400 lines, and the resulting 200-variable / 400-equation
system did not finish inside the budget, so it is recorded as a boundary (K1749).

Note the contrast with `m = 3`: there the order-5 element has 140 invariant
line-side solutions, here zero. Invariant existence depends on `m` and on the
side independently.

## 6. What this changes

* Q9.1 stays open, but its search space is now split correctly: everything
  spectrally invariant is provably blind, and the only non-blind handle is the
  inequivalence of the point and line `G`-sets.
* The 2026-12-04 local-search summary is left as written (a primary record); its
  evidential weight is superseded by K1747.
* No claim here uses solver infeasibility. Every negative statement is either a
  proof or an exhaustive search with its node count reported.

## 7. Files

`geom.py` geometry and verification; `spectral.py` spectra, 8-cliques, defect
identity; `lineside_witness.py` witness extraction and re-verification;
`dualsearch.py` same-kernel comparison; `q5_control.py` m=3 control at q=5;
`spreads.py` exact cover and disjoint-spread search; `milp_q47.py` HiGHS run;
`m2_census.py` the m=2 census on both sides.
Outputs in `output/`: `spectral.json`, `lineside_witness.json`,
`search_compare.json`, `q5_control.json`, `spreads_q7.json`, `milp_q47.json`,
`m2_census.json`.
