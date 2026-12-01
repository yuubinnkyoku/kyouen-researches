# Independent re-verification: τ(W(3,5)) = 29 (round 98)

**Scope / independence.** Only `research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt`
and the two claim items (`K1484-tau-w35-is-29.md`, `K1483-double-pencil-theorem.md`) were read.
All code in this directory was written from scratch for this check: no existing solver, spread
enumerator, orbit script, or witness generator was imported or copied. The finite search is our own
C++17 pair-major DFS; the only external solver used is SciPy/HiGHS for the small double-pencil ILP.

**Verdict: all seven items PASS.** Chain re-derived end-to-end. Numbers below are from this run.

| # | Item | Verdict | Key numbers |
|---|------|---------|-------------|
| 1 | Spread census | **PASS** | 300 spreads; every one of the 156 lines is in exactly 50 |
| 2 | Cap lemma | **PASS** | Σ(|C∩L|−1)=|C|−26 over all 300 spreads; W29 max intersection 4 (line 122), sharp |
| 3 | Spread-transversal reduction | **PASS** | 130 non-spread lines, each meets 6 distinct classes; C=T∪{e1,e2} exhaustive via 12090 pairs |
| 4 | Orbit reduction | **PASS** | subgroup order 15,600; 7 orbits, sizes 78+156+156+1950+1950+3900+3900=12090; rep set exact |
| 5 | 7 representatives UNSAT | **PASS** | 7/7 UNSAT, 24,807,441 nodes, 66.7 s |
| 6 | Controls | **PASS** | 3 extras: SAT 29-set (707,784 nodes); W29 valid; 0 extras: UNSAT (1,588,740 nodes) |
| 7 | Double pencil D(77,146) | **PASS** | \|D\|=56; W29⊂D; 4 forced + max matching 25 ⇒ min 29; ILP min 29, ≤28 infeasible |

## 1. Board and spread census — PASS

Fresh parse of `board.txt`: 156 points, 156 lines, 6 points/line, 6 lines/point, every pair on at
most one line, λ=4 for the 2340 collinear pairs and μ=6 for the 9750 non-collinear pairs, i.e.
srg(156,30,4,6).

All spreads were enumerated by complete DFS (at each step an uncovered point with the fewest
available disjoint lines is chosen; every spread is generated exactly once). Result:

- **300** spreads, DFS 22,132 nodes, 0.35 s;
- each spread consists of 26 pairwise disjoint lines covering all 156 points;
- spread-membership histogram over the 156 lines: **{50: 156}** — every line lies in exactly 50 spreads.

## 2. Cap lemma — PASS

For the fixed spread `L_1..L_26`, the classes partition the points, so for **any** C

    Σ_i (|C ∩ L_i| − 1) = |C| − 26.

If C is blocking then every `|C ∩ L_i| ≥ 1`, hence all 26 summands are ≥0 and
`|C ∩ L_i| ≤ |C| − 25`. At |C|=28 this gives |C∩L_i|≤3; at |C|=29 it gives ≤4.
Because every line lies in 50 spreads (item 1), the bound applies to every line, not only the
chosen spread's lines.

Checks performed:

- For W29 and **all 300 spreads**: Σ over the 26 lines = 3 = 29−26, every term ≥0, maximum
  line intersection = 4 — exactly the bound, sharp;
- the unique 4-point line is line id **122** (0-based), `[24,39,77,95,108,146]`, which is
  `xy` for x=77, y=146; W29's line-intersection histogram is `{1:145, 2:5, 3:5, 4:1}`;
- for 200 random sets of size 26..29 and all 300 spreads, the identity `Σ(|C∩L|−1)=|C|−26` held.

## 3. Spread-transversal reduction — PASS

For the fixed spread:

- 26 classes, one point per class in a transversal T; 156−26 = **130** non-spread lines;
- each non-spread line meets exactly **6 distinct classes** (verified for all 130);
- if |C|=28 and C is blocking, the cap identity reads Σ_i(|C∩L_i|−1)=2 with 26 non-negative
  integer terms, so C is exactly one point per class plus two extra points:
  **C = T ∪ {e1,e2}**, T a transversal, e1,e2 ∉ T (they may be in the same class, giving a
  3-point class; otherwise two 2-point classes);
- conversely, for fixed {e1,e2}, C=T∪{e1,e2} is blocking iff T covers every non-spread line not
  already covered by e1 or e2 (the spread lines are automatic). This is exactly the constraint
  system solved in item 5.

Completeness: every 28-point blocking set yields such a pair {e1,e2}; item 4 shows all 12,090
unordered pairs reduce to the 7 searched representatives.

## 4. Orbit reduction — PASS

**Automorphisms.** A coordinate model of W(3,5) was built independently (points = 1-dimensional
subspaces of F_5^4, lines = totally isotropic 2-subspaces for B(x,y)=x0y1−x1y0+x2y3−x3y2). An
explicit isomorphism to `board.txt` was found by constraint DFS in **156 nodes / 0.09 s** and
verified on **all 156 board lines**. Symplectic transvections were used to generate a subgroup of
the stabiliser of the fixed spread: **10 generators**, each verified to map **all 156 lines to
lines** and to permute the 26 spread lines among themselves. The generated group has order
**15,600** on the 156 points.

**Pair orbits.** Acting on the 12,090 unordered pairs, the orbit sizes are

    78, 156, 156, 1950, 1950, 3900, 3900        (sum 12090)

and the lexicographically least representative of each orbit is exactly

    [0,1], [0,6], [0,7], [0,9], [0,31], [0,36], [0,51].

The size attached to each representative in **our** fixed spread is:

| representative | orbit size |
|---|---:|
| [0,7] | 78 |
| [0,6] | 156 |
| [0,9] | 156 |
| [0,31] | 1950 |
| [0,51] | 1950 |
| [0,1] | 3900 |
| [0,36] | 3900 |

Note on presentation: K1484 displays the sizes `78,156,156,1950,1950,3900,3900` and the reps
`[0,1],[0,6],...` on two separate lines. They are **not** meant to be paired left-to-right:
`[0,1]` is a non-collinear pair, while the 78/156 orbits consist of pairs on a spread line
(collinear), so `[0,1]` cannot have orbit size 78 or 156 for any spread. The multiset of sizes and
the set of representatives both match the claim exactly.

## 5. Seven representatives: complete search — PASS

For each representative {e1,e2} we solved the exact CSP: one point per spread class, e1,e2
forbidden, cover all 130 non-spread lines not covered by e1,e2. Implementation: complete
pair-major DFS with per-line live-literal counters, unit propagation and MRV on the least-live
uncovered line. All seven are **UNSAT**:

| extras {e1,e2} | verdict | DFS nodes |
|---|---|---:|
| [0,1] | UNSAT | 3,514,634 |
| [0,6] | UNSAT | 3,107,474 |
| [0,7] | UNSAT | 3,253,945 |
| [0,9] | UNSAT | 4,251,524 |
| [0,31] | UNSAT | 3,204,521 |
| [0,36] | UNSAT | 3,658,061 |
| [0,51] | UNSAT | 3,817,282 |
| **total** | **7/7 UNSAT** | **24,807,441** (66.7 s) |

Hence no 28-point blocking set exists in W(3,5).

## 6. Controls — PASS

- **3 extras (positive control).** For the fixed spread, W29 has class counts 24×1, one class
  with 2 points `{35,99}`, one class with 3 points `{14,57,90}`. Choosing
  E = `{14,35,57}`, the same search is **SAT** at 707,784 nodes and returns a blocking 29-set
  (one point per class + E; distinct from W29, intersection 7). W29 itself is a valid completion
  for these extras: `T29 = W29 \ E` is a transversal and covers every non-spread line not covered
  by E. So W29 is reachable and the encoding accepts it.
- **0 extras (negative control).** The same search is **UNSAT** at 1,588,740 nodes: no 26-point
  blocking set exists (a 26-point blocking set would be an ovoid, and W(3,5) has none).
- For reference, the 29-set found by the positive control is
  `[10,14,18,19,21,22,35,37,41,44,50,54,57,61,70,74,75,77,81,94,102,110,114,122,123,126,130,131,145]`.

## 7. Double pencil D(77,146) — PASS

For x=77, y=146 (they are collinear):

- |perp(77)| = 31, |perp(146)| = 31, intersection = line `xy` = `[24,39,77,95,108,146]` (6 points),
  hence **|D| = 31+31−6 = 56**;
- **W29 ⊂ D**;
- the 4 points `L\{x,y} = [24,39,95,108]` are forced: every non-`xy` line through one of them meets
  D only in that point (checked for all lines);
- U = perp(77)\L and W = perp(146)\L have 25 points each; the U–W collinearity graph is
  **5-regular bipartite** and has a **maximum matching of size 25** (augmenting-path computation),
  so every vertex cover has ≥25 points; the forced 4 + 25 = **29** lower bound follows;
- K1483's decomposition is reproduced: `[24,39,95,108]` (forced) plus five 5-point groups
  `[7,47,73,99,125]`, `[20,35,69,103,112]`, `[19,44,90,123,131]`, `[1,57,62,67,72]`,
  `[14,49,85,113,141]`; the five groups partition W29, two lie in U and three in W, and
  W29∩(U∪W) is a vertex cover of size 25;
- **direct ILP** (SciPy/HiGHS, 56 binary variables, 156 coverage constraints):
  minimum = **29**, and the model with the additional constraint |S|≤28 is **infeasible**.

Therefore the double-pencil minimum is 29 and W29 attains it.

## Bottom line

The complete chain is independently reproduced:

- 300 spreads / 50 memberships per line;
- the counting lemma gives the 28 ⇒ transversal+2 reduction;
- the 12,090 pairs reduce to exactly 7 orbits under a genuine spread-preserving automorphism group;
- all 7 orbit representatives are UNSAT (24.8M nodes), so **no 28-point blocking set exists**;
- the positive control finds a 29-point blocking set, the negative control finds no 26-point one;
- the double pencil has minimum 29 (structural proof + ILP).

**τ(W(3,5)) = 29. PASS.**

## Files

| file | role |
|---|---|
| `geom.py` | board parse, srg checks, complete spread enumeration → `structural.json` |
| `model_iso.py` | coordinate model + explicit isomorphism to the board → `isomorphism.json` |
| `orbits.py` | transvection subgroup, spread-stabiliser verification, pair orbits → `orbits.json` |
| `prepare_cases.py` | W29 checks, cap identity, search inputs → `w29_checks.json`, `cases.txt` |
| `search.cpp` | fresh complete pair-major DFS (the 9 cases) → `search_results.json` |
| `final_checks.py` | validation of search results, orbit table, double pencil → `pencil_checks.json` |
| `pencil_ilp.py` | direct ILP for D(77,146) → `pencil_ilp.json` |

Reproduce (Windows, from this directory):

```powershell
python geom.py
python model_iso.py
python orbits.py
python prepare_cases.py
g++ -O2 -std=c++17 -o search.exe search.cpp
.\search.exe .
python final_checks.py
python pencil_ilp.py
```
