# W(3,7) spread-resolution CSP — independent from-scratch implementation and measurements

Date: 2026-12-04.
Directory: `research/experiments/w37-spread-resolution-csp-independent-20261204/`.
Everything here was written from scratch for this experiment: the geometry, the
solver, the validation. **No file or module from elsewhere in the repository is
imported, copied or read for the geometry** — in particular no existing
`geom.py`/`w37_geom.py`. The only outside information used is (a) the list of
established facts in the task brief, which supplies the control *expectations*
but no computation, and (b) for comparison only, I read
`w37-3ovoid-milp-20261204/SUMMARY.md` (a report, no code) to see the
independently obtained incidence rank; that comparison is quoted in §2.

All measurements are pure Python 3.12.13 on Windows, 16 logical CPUs. The solver
path uses no numpy; numpy/scipy are used only in the auxiliary cross-checks
(incidence rank, and an attempted MILP witness).

---

## 0. Headline (what to take away)

| question | answer |
|---|---|
| geometry correct? | **yes**, built from scratch and cross-checked four ways (counts, 11,200 collinear pairs, incidence rank 225/175 over F₂,F₃,F₇,F₁₀₀₀₇, and a certified 2-ovoid) |
| q=3, q=5 controls behave? | **yes**, all of them, exactly as expected |
| (q=7, m=1) control (expect UNSAT)? | **yes — UNSAT proven by exhaustive DFS in 40,916 nodes / 14.7 s** |
| (q=7, m=2) control (expect SAT)? | **CONTROL FAILED for the solver**: no verdict in 240 s (472,320 / 582,400 nodes in two runs). The instance *is* SAT — I certify a 2-ovoid (100 points, all 400 lines exactly 2) by a different, exact route |
| (q=7, m=3)? | **run did not terminate**: 532,736 nodes / 240.08 s and 745,728 nodes / 240.05 s, no witness, no UNSAT claim |
| why does m=1 work and m≥2 not? | measured: one decision + full counting propagation decides **57 of 400** points for m=1 but **1 of 400** for m≥2 ("cascade width") |

The (7,3) run is **not** control-validated (the (7,2) control did not behave), so
per the task's condition it must be read as a raw measurement only. It says
nothing about whether W(3,7) has a 3-ovoid.

---

## 1. Files

| file | what it is |
|---|---|
| `geom_from_scratch.py` | W(3,q) as the symplectic polar space, written from the definition; also the independent validator `validate_ovoid` |
| `spread_csp.py` | exact DFS + counting propagation (the primary solver) |
| `spread_csp_cbj.py` | the same search plus sound conflict-directed backjumping |
| `run_single.py` | run one (q,m) instance with a budget |
| `run_controls.py` | run every control + the q=7 attempts, write `runs/controls.json` |
| `validate_cbj.py` | 129-instance agreement test between the two solvers |
| `propagation_strength.py` | the "cascade width" measurement (why m=1 is easy) |
| `extra_checks.py` | incidence ranks over F₂,F₃,F₇,F₁₀₀₀₇ (MILP part abandoned, see §6) |
| `dump_geometry.py` | dumps `runs/geometry_q7.json` + pair-count checks |
| `symmetry_hunt.py` | exact orbit-union search for m-ovoids invariant under a cyclic subgroup of Sp(4,7) |
| `four_partition.py` | confirms that four disjoint 2-ovoids partition the 400 points |
| `aux_witness.py` | attempted HiGHS (scipy) witness; **failed** within budget, see §6 |
| `runs/*.json` | all raw numbers |

---

## 2. Geometry, built from the definition

Points are the 1-dimensional subspaces of F₇⁴, stored normalised (first non-zero
coordinate = 1). The form is `B(x,y) = x0y1 − x1y0 + x2y3 − x3y2`. An isotropic
line is a 2-dimensional totally isotropic subspace, generated as
`{u, w} ∪ {u + t·w : t ∈ F₇*}` for every pair `{u,w}` with `B(u,w) = 0`, and
deduplicated by its point set. **No counting formula is used to generate
anything; every count below is asserted after the fact.**

| check | value |
|---|---|
| points | **400** = (7+1)(7²+1) |
| isotropic lines | **400** |
| points per line / lines per point | **8 / 8** |
| incidences | **3200** = 400·8 |
| collinear pairs (each on exactly one line) | **11,200** = 400·C(8,2) |
| non-collinear pairs | **68,600** = C(400,2) − 11,200 |
| build time | 0.28 s (lines) + 0.37 s (spread) |
| rank of the 400×400 incidence matrix over F₂ / F₃ / F₇ / F₁₀₀₀₇ | **225 / 225 / 225 / 225**, nullity 175 (each computed in ≤ 0.63 s) |

The rank 225 / nullity 175 agrees exactly with the independent number reported
by `research/experiments/w37-3ovoid-milp-20261204/SUMMARY.md`, which was built
by a different implementation. For reference the same computation gives rank 25
(nullity 15) for q=3 and rank 91 (nullity 65) for q=5.

### The spread

A spread needs 50 pairwise disjoint isotropic lines covering all 400 points.

Pure greedy **fails**, and this is itself a concrete measurement:

| greedy strategy | lines taken before dead end |
|---|---|
| first fit, sorted line order | 34 |
| first fit, ordered by min point | 34 |
| first fit, ordered by point sum | 27 |
| first fit, ordered by max point | 31 |
| first fit, reversed indices | 44 |
| point-driven greedy, 2000 random seeds | **0 of 2000 completed** |
| exact-cover backtracking | **50 lines, complete, 307 nodes** |

So the spread was produced by a 307-node exact-cover backtracking search
(deterministic, `geom_from_scratch.build_spread`). Assertions that pass:

* 50 lines, pairwise disjoint, union = all 400 points;
* every one of the **350** non-spread lines meets exactly **8 distinct** spread
  lines in exactly **1 point** each. Measured profile over the 350 lines:
  `{(8 blocks, multiplicities (1,1,1,1,1,1,1,1)): 350}` — i.e. all 350, no
  exceptions. This is the structural fact the reformulation needs.

---

## 3. The CSP that is solved

For a fixed spread, `S` is an m-ovoid **iff**

* `|S ∩ L| = m` for each of the 50 spread lines, and
* `|S ∩ M| = m` for each of the remaining 350 isotropic lines.

This is lossless: the m-ovoid condition quantifies over all 400 isotropic lines,
the spread lines included, and every other line is a constraint over 8 distinct
spread blocks with one point each. Solution set of the CSP = set of m-ovoids.

Per spread line there are C(8,3) = **56** allowed 3-subsets (for q=7, m=3), and
28 for m=2 — the search is over these choices.

### Propagation

Every line carries "exactly m of my 8 points are chosen". Each such constraint
is a cardinality constraint over booleans, whose complete domain-consistent
propagation is exactly the counting rule

```
nin == m                 -> force every free point of the line OUT
nin + nfree == m         -> force every free point of the line IN
nin > m or nin+nfree < m -> contradiction
```

run to fixpoint with a work queue. **Remark (why no smarter per-constraint
filtering exists):** a block contributes exactly one boolean to any line meeting
it, so the achievable totals for one constraint always form the full integer
interval between the forced-in count and that count plus the number of free
points. Hence *for a single constraint* the counting rule already is generalised
arc consistency; maintaining per-block sets of allowed 3-subsets cannot prune
more than this for any one constraint. Extra strength can only come from
reasoning about *combinations* of constraints (see the CBJ solver, §4.2).

### Search

Depth-first, binary branching on one point (IN first by default), branching on
the line with the fewest remaining completions `C(nfree, m−nin)` ("most
constrained"), then inside that line on the free point with the largest summed
tightness `Σ 1/slack`. Trail-based undo, deadline checked every 256 nodes. Node
count = number of `_search` entries.

### 3.1 The line order is doing a lot of work (measured)

The constraint set is all 400 lines, but the order in which they are scanned
fixes the tie-breaking of "most constrained line" and therefore the shape of the
tree. Ordering the 50 spread lines first ("spread-first", what every control
here uses) is vastly better than the natural sorted order:

| instance | spread-first order | natural (sorted) line order |
|---|---|---|
| q=5, m=2 | **SAT, 22 nodes, 0.01 s** | TIMEOUT, 80,896 nodes, 10.02 s |
| q=5, m=3 | **SAT, 35 nodes, 0.00 s** | SAT, 24,687 nodes, 3.62 s |

So for q=5 the spread-first ordering is worth a factor >3,700 in nodes. Since
this lever is so large, 8 random permutations of the spread-first order were
also tried on the (7,2) instance: **all 8 timed out** at 30 s with 73,472–88,320
nodes, 0 witnesses (`runs/random_order_m2.json`), so no reordering rescued q=7
either.

---

## 4. Two solvers, and why the second one exists

### 4.1 Plain DFS

`spread_csp.py`. Node rate on the q=7 instances: **1,970–3,110 nodes/s**
(pure Python; the rate varies with machine load and with how deep the run gets).

### 4.2 Conflict-directed backjumping

`spread_csp_cbj.py`. Every assignment carries a bitmask of the decision levels
responsible for it (`decision → 1<<d`; a point forced by line L gets the OR of
the reasons of the points that made L fire). A contradiction on line L yields a
conflict set, and the search jumps to the deepest decision level in it instead
of one level up. This is sound: decisions outside the conflict set cannot
influence the contradiction.

Validation (`validate_cbj.py`): **129 instances** — all of W(3,3) with m=1,2,3,
W(3,3) with sub-sampled line sets, and 120 random hypergraphs of the same shape
(P ∈ {12,16,20,24}, k ∈ {3,4,5}, m ∈ {1,2}) — **41 SAT, 88 UNSAT, 0
disagreements** between the plain DFS and CBJ, with every witness re-validated.
5 backjumps fired in that suite, so the jump path is exercised. On the instances
that need no jump the two solvers visit **exactly the same node count** (e.g.
both 23 nodes for W(3,3), m=1), which confirms CBJ is a conservative extension
of the plain search. On q=7, CBJ does jump (2,973 jumps for m=2, 7,681 for m=3
in 60 s) but it does not decide the instances either — the masks are dominated
by the most recent decision.

---

## 5. Controls

Canonical single run: `python run_controls.py` → `runs/controls.json`
(budgets: 120 s for q=3/q=5, 180 s for (7,1), 240 s for (7,2) and (7,3);
`closed=True` means the whole tree was searched, i.e. the verdict is a proof).

| instance | expected | result | nodes | seconds | witness re-validated |
|---|---|---|---|---|---|
| q=3, m=1 | UNSAT (Thas, q odd) | **UNSAT** | 23 | 0.00 | – |
| q=3, m=2 | SAT | **SAT** | 9 | 0.00 | yes: size 20, histogram {2: 40} |
| q=3, m=3 | UNSAT (m=q+1 would force all points) | **UNSAT** | 23 | 0.01 | – |
| q=5, m=1 | UNSAT (Thas) | **UNSAT** | 729 | 0.12 | – |
| q=5, m=2 | SAT | **SAT** | 22 | 0.00 | yes: size 52, histogram {2: 156} |
| q=5, m=3 | SAT | **SAT** | 35 | 0.00 | yes: size 78, histogram {3: 156} |
| q=5, m=4 | SAT (complement of m=2) | **SAT** | 36 | 0.00 | yes: size 104, histogram {4: 156} |
| q=5, m=5 | UNSAT (m=q+1) | **UNSAT** | 729 | 0.19 | – |
| **q=7, m=1** | **UNSAT (Thas)** | **UNSAT** | **40,916** | **19.33** (14.73 s in an uncontended run) | – |
| **q=7, m=2** | **SAT** | **TIMEOUT** | **472,320** (run A) / **582,400** (run B) | 240.08 | **control failed** |
| **q=7, m=3** | open | **TIMEOUT** | **532,736** (run A) / **745,728** (run B) | 240.05 | no witness |

Statement about the controls, explicitly: **all controls except (q=7, m=2)
behaved exactly as expected.** The (q=7, m=2) control did **not** behave as
expected: the solver produced neither a witness nor an UNSAT proof inside the
budget. It is a negative result about the solver/formulation, not about the
mathematics — the instance is provably SAT, see §6.

Witness validation is done by `geom_from_scratch.validate_ovoid`, which
recomputes `|S ∩ L|` for all 400 raw lines and checks the size is m(q²+1); the
solver's own bookkeeping is not trusted.

---

## 6. The (7,2) instance: solver timeout, but SAT is certified

### 6.1 What the solver did

Run A (240 s budget, concurrent with other jobs): **472,320 nodes, 240.079 s,
max depth 47, TIMEOUT**. The same instance was also attacked with:

| variant | budget | outcome |
|---|---|---|
| plain DFS, IN-first (canonical run) | 240 s | TIMEOUT |
| plain DFS, OUT-first value order | 30 s | TIMEOUT, 86,784 nodes, max depth 71 |
| CBJ | 60 s | TIMEOUT, 126,976 nodes, 2,973 backjumps |
| DFS with a fixed collinear pair forced IN (symmetry restriction) | 110 s | TIMEOUT, 257,792 nodes |
| DFS with a fixed non-collinear pair forced IN | 110 s | TIMEOUT, 259,072 nodes |
| 5 different branching heuristics (`combos`, `minfree`, `assigned`, `slack`, `combos-big`) | 8 s each | all TIMEOUT at 17k–20k nodes |
| 40 randomized-restart DFS runs (random line/point/value order) | 1 s each | 0 hits, ~3,500 nodes each |

### 6.2 Diagnostics: why it is blind

`propagation_strength.py` makes **one** decision at the root and propagates to
fixpoint ("cascade width"):

| instance | points decided by one decision | of | forced OUT |
|---|---|---|---|
| q=7, m=1 | **57** | 400 | 56 |
| q=7, m=2 | **1** | 400 | 0 |
| q=7, m=3 | **1** | 400 | 0 |
| q=5, m=1 | 31 | 156 | 30 |
| q=5, m=2 | 1 | 156 | 0 |
| q=3, m=1 | 13 | 40 | 12 |
| q=3, m=4 | 40 (everything) | 40 | 0 |

For m=1 a decision forces all 56 other points of the 8 lines through it OUT, and
the cascade never stops. For m≥2 a decision changes `8` lines from "need m out of
8" to "need m−1 out of 7" and forces **nothing**: the counting rule cannot fire
until a line is nearly decided. The 240 s runs reached max stack depth 47 (m=2)
and 75 (m=3); a 30 s instrumented probe reached at best 241 (m=2) / 246 (m=3) of
400 points decided on a single branch, i.e. the search never gets close to a
completed assignment. The same probe puts the first propagation event at
depth 2 (m=2) and depth 3 (m=3), with a mean of 150.2 (m=2) / 129.5 (m=3)
decided points per node.

### 6.3 Certified 2-ovoid (auxiliary exact route)

Since the DFS cannot deliver the control, I obtained a witness by a route that
is still exact and still my own code: **symmetry-quotient orbit search**
(`symmetry_hunt.py`). For a random element of Sp(4,7) (built by symplectic
Gram–Schmidt, checked to satisfy `MᵀJM = J`), the 400 points split into orbits;
the script runs an exact DFS over *subsets of orbits* subject to the necessary
conditions "exactly m points on each of the 50 spread lines" and "total
m(q²+1)", and then re-validates the result on all 400 lines.

Result for m=2, **first** random element tried (order 25, 16 orbits of size 25):

* a union of 4 orbits = **100 points** with **exactly 2 points on every one of
  the 400 isotropic lines** (`histogram {2: 400}`, 0 lines wrong), 2 points on
  every spread line, 400 collinear pairs inside the set;
* found in well under a second, saved as `runs/twoovoid_witness_symmetric.json`;
* 2 of the first 5 random elements admit such a symmetric 2-ovoid, so symmetric
  2-ovoids are common — the DFS misses them because it cannot see orbits.

Bonus cross-check of a quoted fact: among the C(16,4) = 1820 four-orbit unions of
that element, **exactly 4** are 2-ovoids, and those four are pairwise disjoint
and cover all 400 points (`four_partition.py`, saved as
`runs/four_2ovoid_partition_verified.json`). So "the 400 points split into four
2-ovoids" is confirmed here by construction, with every class re-validated.

**This certifies that the (7,2) CSP is satisfiable**, so the DFS timeout in §6.1
is a limitation of the search, not a modelling error.

### 6.4 Auxiliary MILP attempt (failed, recorded for honesty)

`aux_witness.py` tried HiGHS through `scipy.optimize.milp`:

* 4-colouring formulation (1600 binaries; `Σ_c y[p][c] = 1` per point and
  `Σ_{p∈L} y[p][c] = 2` per line and colour, whose colour classes are exactly
  2-ovoids): **time limit reached after 150.1 s with no primal solution**;
* single 2-ovoid formulation (400 binaries, 400 equalities, `x[p0]=1`, redundant
  `Σx = 100`, random ±1 objective): **three seeds, 90 s each, all three hit the
  time limit with no primal solution** (`runs/aux_witness.json`).

So this route produced nothing here; the orbit search of §6.3 is what certifies
satisfiability. (For comparison, the independent MILP experiment
`w37-3ovoid-milp-20261204` did find a 2-ovoid in 277 branch-and-bound nodes with
a different setup, which is consistent with 2-ovoids being rare but not
vanishingly so.)

---

## 7. The (7,3) run

Budget: hard 240 s wall clock, exactly as required.

| run | nodes | seconds | max depth | finished? | outcome |
|---|---|---|---|---|---|
| A (concurrent with other jobs) | **532,736** | **240.078** | 75 | **NO** | no witness, no UNSAT |
| B (canonical `run_controls.py`) | **745,728** | **240.05** | – | **NO** | no witness, no UNSAT |

**The (7,3) run did not terminate.** It explored 532,736 nodes in run A
(≈2,220 nodes/s at that load) and 745,728 nodes in run B (≈3,110 nodes/s), and
was stopped by the wall clock both times; it found no 3-ovoid and proved
nothing. `timed_out = True`, `closed = False` in `runs/controls.json`.

Per the task's condition, because the (7,2) control did not behave as expected,
this run is **not** a control-validated attempt: it is a raw measurement of what
a propagation-only DFS does on the spread-resolution CSP in 240 s. It carries no
evidential weight for or against the existence of a 3-ovoid in W(3,7).

For completeness, the same 240 s budget on the *symmetric* subfamily (which is
where the m=2 witness lived) was also explored, exactly:

* `symmetry_hunt.py 3 200`: **200 random elements of Sp(4,7), 156 actually
  searched** (44 skipped because they had more than 40 orbits), **8,201,804 DFS
  nodes in the orbit-subset search, 0 hits**. Orders represented: 25 (36
  elements), 24 (29), 56 (21), 21 (18), 12 (18), 28 (13), 42 (11), 14 (10).
  This rules out a 3-ovoid invariant under any of those 156 elements; it says
  nothing about invariant 3-ovoids in general, and nothing about W(3,7).

---

## 8. Summary of the four concrete numbers requested

1. **(q=7, m=1)** UNSAT, **40,916 nodes**, **14.73 s** (uncontended) / **19.33 s**
   (canonical run under load). This is an exhaustive search of the full tree:
   the verdict is a proof, and it agrees with Thas' theorem.
2. **(q=7, m=2)** the solver **did not decide it**: **472,320 nodes / 240.079 s**
   (run A) and **582,400 nodes / 240.080 s** (run B). The instance is SAT; a
   certified witness (100 points, every line exactly 2) is in
   `runs/twoovoid_witness_symmetric.json`. **Control failed.**
3. **(q=7, m=3)** **532,736 nodes / 240.078 s** (run A) and **745,728 nodes /
   240.05 s** (run B); did **not** terminate, no witness, no UNSAT.
4. **Controls q=3, q=5**: all eight behaved exactly as expected (nodes 9, 22, 23,
   23, 35, 36, 729, 729; all verdicts correct; all witnesses re-validated).

## 9. Honest limitations

* The (7,2) control — the one that was supposed to validate the solver on a
  known-satisfiable q=7 instance — **failed**. The solver found no 2-ovoid in
  240 s, and no variant I tried (other branch polarity, backjumping, symmetry
  fixing, randomised restarts, other heuristics, HiGHS) found one either. The
  witness in §6.3 comes from a different (exact but non-CSP) algorithm.
* Node counts for the 240 s runs depend on machine load; two runs of the same
  instance differ (see §7). Times for time-limited runs are simply the budget.
* No statement is made about the open question. The (7,3) figures are
  measurements of a search process, not evidence.
* The reason the formulation is weak here is quantified, not guessed: cascade
  width 57 for m=1 versus 1 for m≥2 at q=7. Any future work using this
  formulation at q=7 needs either conflict learning with much better reason
  sets, or a symmetry quotient (which is what produced the m=2 witness).

## 10. Handoff notes for the parent agent

* **The spread-resolution CSP with counting propagation does not decide q=7 for
  m ≥ 2.** This is measured, not conjectured: cascade width 1 after one
  decision; 472k–582k nodes in 240 s for (7,2) and 533k–746k for (7,3), both
  timed out; CBJ, other branch polarity, 8 line reorderings, 40 randomised
  restarts and 5 branching heuristics all timed out too. If a sibling
  implementation reports a fast (7,2)/(7,3) verdict from this formulation with
  only counting propagation, the difference has to be somewhere else (a seeded
  or symmetry-restricted search, not the propagation).
* **Useful fixtures produced here.** `runs/twoovoid_witness_symmetric.json` (a
  2-ovoid: 100 points, every line exactly 2) and
  `runs/four_2ovoid_partition_verified.json` (four disjoint 2-ovoids covering
  all 400 points) are certified against this from-scratch line list. They are a
  ready-made correctness fixture for any other W(3,7) implementation — but only
  after mapping point labels (all point numberings here are the sorted
  normalised coordinates in `runs/geometry_q7.json`).
* **The only cheap exact tool that worked** for q=7 was the symmetry quotient
  (`symmetry_hunt.py`): orbit-union search under one element of Sp(4,7). It
  found 2-ovoids at once (2 of 5 random elements) and ruled out 3-ovoids for 156
  random elements in 8.2M nodes. A systematic version (all conjugacy classes of
  maximal subgroups, or pairs of generators) would be the natural next exact
  attempt on the 3-ovoid question; it is still only a subfamily search.

