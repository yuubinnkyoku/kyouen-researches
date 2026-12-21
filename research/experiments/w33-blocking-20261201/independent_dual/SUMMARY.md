# W(3,3) blocking number via the dual parabolic quadric Q(4,3)

Date: 2026-12-01.  Independent computation in
`research/experiments/w33-blocking-20261201/independent_dual/`.
The model is the dual parabolic quadric Q(4,3) (not the naive F_3^4
model) and the search is an exact set-cover / iterative-deepening
algorithm (not a "branch on the smallest uncovered line" DFS).

## Headline result

| quantity | value |
|---|---|
| **tau(W(3,3))** | **11** |
| **number of minimum blocking sets** | **360** |
| maximum partial ovoid of W(3,3) | **7** |
| maximum partial spread of Q(4,3) | **7** |
| wall clock, main run (compute) | **2.6 s** |
| exact set-cover search nodes | **6,303** |
| max-clique (partial-spread) search nodes | **1,037** |

The complete list is in `result.json`:

* `minimum_sets[i]` — the 11 W-points (= 11 Q-lines) of the i-th minimum
  blocking set, as indices `0..39`;
* `minimum_sets_q_point_form[i]` — the same set with every chosen Q-line
  expanded into its four Q-point indices;
* `board.q_point_coordinates` and `board.q_line_point_indices` — explicit
  coordinates of all 40 Q-points and the 4-point contents of all 40 Q-lines.

`minimum_sets` is sorted lexicographically and every entry is sorted.

## Model

Ambient space `V = F_3^5`, projective space `PG(4,3)`.  The parabolic
quadric is

```
Q(x) = x0*x1 + x2*x3 + x4^2,
B_Q(u,v) = Q(u+v) - Q(u) - Q(v)
         = u0*v1 + u1*v0 + u2*v3 + u3*v2 + 2*u4*v4   (mod 3).
```

A projective point is isotropic when `Q(x) = 0`; it is represented by the
normalized vector whose first nonzero entry is 1.  A line of Q(4,3) is a
2-dimensional totally singular subspace of `V`; equivalently the projective
span of two isotropic points `u,v` with `B_Q(u,v) = 0`.

`Q(4,3)` has 40 isotropic points and 40 such lines.  `W(3,3)` is its dual:

* **W-points** = the 40 Q-lines;
* **W-lines** = the 40 pencils (the 4 Q-lines through one Q-point);
* two W-points are collinear iff the corresponding Q-lines meet;
* a **blocking set** of W(3,3) is a set of W-points meeting every W-line,
  i.e. a set of Q-lines such that every Q-point lies on a chosen Q-line.

Thus the computation is the exact set-cover problem: universe = 40 Q-points,
candidate sets = 40 Q-lines, each candidate covering 4 universe points.

### Verification table

| invariant | expected | computed |
|---|---|---|
| isotropic projective points of Q(4,3) | 40 | 40 |
| Q-lines (2-dim totally singular subspaces) | 40 | 40 |
| points per Q-line | 4 | 4 |
| Q-lines through a Q-point | 4 | 4 |
| pairs of Q-points on how many Q-lines | ≤ 1 | exactly 1 for collinear pairs, 0 otherwise |
| number of collinear pairs | 240 | 240 |
| Q-point collinearity graph | srg(40,12,2,4) | deg 12, λ 2, μ 4 |
| Q-line intersection graph | srg(40,12,2,4) | deg 12, λ 2, μ 4 |
| GQ(3,3) axiom: lines through P meeting l (P ∉ l) | 1 | 1 |
| W-points (= Q-lines) | 40 | 40 |
| W-lines (= pencils) | 40 | 40 |
| W-points per W-line | 4 | 4 |
| W-lines through a W-point | 4 | 4 |
| W-points shared by two W-lines | ≤ 1 | 0 or 1 |
| W(3,3) point graph | srg(40,12,2,4) | deg 12, λ 2, μ 4 |

Both srg(40,12,2,4) checks are exact: all 40 vertices have degree 12, all
adjacent pairs have exactly 2 common neighbours, and all non-adjacent pairs
have exactly 4 common neighbours.  The GQ axiom check confirms that the
incidence structure is a generalized quadrangle of order (3,3), and the
duality is the classical duality between Q(4,3) and W(3,3).

## Lower bound arguments

**(1) Incidence bound: tau ≥ 10.**
Every Q-line covers exactly 4 Q-points.  A blocking set of size 10 has at
most `10 * 4 = 40` incidences.  Covering all 40 Q-points with 40 incidences
forces the 10 Q-lines to be pairwise disjoint: any shared Q-point would make
the union strictly smaller than 40.  Equivalently, in W(3,3) language, each
chosen W-point lies on 4 W-lines, so 10 W-points meet at most 40 of the 40
W-lines and have to meet every W-line exactly once.  Hence a blocking set of
size 10 would be a spread of Q(4,3), equivalently an ovoid of W(3,3) (10
pairwise non-collinear W-points).  Therefore tau ≥ 10, with equality only if
an ovoid of size 10 exists.

**(2) No ovoid: tau ≥ 11.**
The maximum number of pairwise disjoint Q-lines of Q(4,3) was computed
exhaustively (maximum clique in the 40-vertex disjointness graph, branch and
bound with greedy colouring bound): **maximum partial spread = 7**.  The
same value 7 was obtained independently by a HiGHS ILP maximization.  Since
7 < 10, Q(4,3) has no spread and W(3,3) has no ovoid, so no blocking set of
size 10 exists.  Hence **tau ≥ 11**.

An example of a maximum partial spread (7 pairwise disjoint Q-lines), i.e.
of a partial ovoid of size 7 in W(3,3), is
`L6, L18, L21, L26, L31, L35, L39` (see result.json).

The exact search of size-11 blocking sets then exhibits blocking sets of
size 11, and therefore tau = 11.

## Exact algorithm

The computation uses the dual set-cover formulation with a search strategy
different from the naive "branch on the smallest uncovered line" DFS:

1. **Iterative deepening.**  Start with `k = 11` (the rigorous lower bound)
   and search for blocking sets of size exactly `k`; the first `k` that has
   solutions is tau.
2. **Most-constrained-point branching (Algorithm-X flavour).**  At each node
   pick an uncovered Q-point lying on the fewest currently available Q-lines
   and branch over those lines.
3. **Forced-line propagation.**  If an uncovered Q-point has only one
   available Q-line, that line is forced and is added without branching.
4. **Lower bound at every node.**  For the uncovered Q-points `U`:
   `max(ceil(|U|/4), greedy partial-ovoid packing)`.  The second term is the
   size of a greedily built set of pairwise non-collinear points of `U`;
   every Q-line covers at most one of them, so this many further lines are
   necessary.  Nodes with `depth + bound > k` are pruned.
5. **Duplicate-free enumeration.**  At a branching point the candidate lines
   are ordered; in the branch that selects candidate `i`, all earlier
   candidates are forbidden.  Every minimum blocking set is therefore
   generated exactly once (at its smallest chosen candidate for the
   branching point).
6. Every reported set is validated to have size `k` and to cover all 40
   Q-points; duplicates are removed and the list is sorted.

Node counts of the main run: **6,303** search nodes, 4 forced assignments,
2,944 lower-bound prunes, 606 dead branches, 360 solutions; search time
**0.108 s**.

## Minimum blocking sets

`tau(W(3,3)) = 11` and there are exactly **360** minimum blocking sets.

Structural facts (computed from the enumeration):

* every minimum set has 11 Q-lines and therefore 44 incidences; exactly four
  Q-points are covered twice and the other 36 once, i.e. every set has
  overlap profile `(2,2,2,2)`;
* consequently exactly 4 of the `C(11,2) = 55` pairs of chosen Q-lines meet,
  and the other 51 pairs are disjoint;
* each of the 40 Q-lines occurs in exactly **99** of the 360 blocking sets
  (`360 * 11 / 40 = 99`), a uniform design property confirming the symmetry
  of the enumeration;
* example, set #0:
  `lines [0, 1, 6, 10, 15, 23, 27, 29, 33, 35, 39]`,
  Q-point form
  `[[0,4,5,6], [0,13,14,15], [1,28,34,37], [2,30,35,39], [3,32,36,38],
  [7,17,26,32], [8,18,25,28], [9,16,27,30], [10,21,23,31],
  [11,19,22,33], [12,20,24,29]]`;
  its union is all 40 Q-points and the repeated points are `0, 28, 30, 32`.

The full list of all 360 sets (both as Q-line indices and as sets of Q-point
indices) is in `result.json`, key `minimum_sets` /
`minimum_sets_q_point_form`.

## Independent cross-checks

| check | result |
|---|---|
| HiGHS ILP: minimum set cover | optimum **11** |
| HiGHS ILP: maximum partial spread | optimum **7** |
| alternative custom DFS (smallest uncovered Q-point, descending candidates) | **360** sets, identical to the main list, 115,392 nodes, 0.207 s |
| ILP solution-pool enumeration (360 MILP solves with no-good cuts) | **360** sets, identical to the main list, 148.4 s |

All three enumeration methods produce exactly the same 360 set families.
The ILP cross-check was run with `scipy.optimize.milp` (HiGHS backend).

## Timing and node counts

| run | wall clock | nodes |
|---|---|---|
| main dual-model run (model build + verification + max-clique + search + enumeration + validation) | **2.6 s** | 1,037 max-clique + 6,303 set-cover |
| exact set-cover search alone | 0.108 s | 6,303 |
| alternative DFS cross-check | 0.207 s | 115,392 |
| ILP pool enumeration | 148.4 s | 360 MILP solves |

Total compute for all runs is about 151 s, well under the 6-minute budget.
The `seconds` field of `result.json` is the main-run compute wall clock
(2.622 s); `total_script_seconds` also includes I/O of the report run.

## Reproduction

```powershell
cd research/experiments/w33-blocking-20261201/independent_dual
python dual_model_blocking.py --write     # prints report, writes result.json
python crosscheck.py                      # independent DFS + ILP enumeration
```

## Appendix A — Q-points (index : coordinates [x0,x1,x2,x3,x4])

| point | coordinates |
|---|---|
| p00 | [0, 0, 0, 1, 0] |
| p01 | [0, 0, 1, 0, 0] |
| p02 | [0, 0, 1, 2, 1] |
| p03 | [0, 0, 1, 2, 2] |
| p04 | [0, 1, 0, 0, 0] |
| p05 | [0, 1, 0, 1, 0] |
| p06 | [0, 1, 0, 2, 0] |
| p07 | [0, 1, 1, 0, 0] |
| p08 | [0, 1, 1, 2, 1] |
| p09 | [0, 1, 1, 2, 2] |
| p10 | [0, 1, 2, 0, 0] |
| p11 | [0, 1, 2, 1, 1] |
| p12 | [0, 1, 2, 1, 2] |
| p13 | [1, 0, 0, 0, 0] |
| p14 | [1, 0, 0, 1, 0] |
| p15 | [1, 0, 0, 2, 0] |
| p16 | [1, 0, 1, 0, 0] |
| p17 | [1, 0, 1, 2, 1] |
| p18 | [1, 0, 1, 2, 2] |
| p19 | [1, 0, 2, 0, 0] |
| p20 | [1, 0, 2, 1, 1] |
| p21 | [1, 0, 2, 1, 2] |
| p22 | [1, 1, 1, 1, 1] |
| p23 | [1, 1, 1, 1, 2] |
| p24 | [1, 1, 1, 2, 0] |
| p25 | [1, 1, 2, 1, 0] |
| p26 | [1, 1, 2, 2, 1] |
| p27 | [1, 1, 2, 2, 2] |
| p28 | [1, 2, 0, 0, 1] |
| p29 | [1, 2, 0, 0, 2] |
| p30 | [1, 2, 0, 1, 1] |
| p31 | [1, 2, 0, 1, 2] |
| p32 | [1, 2, 0, 2, 1] |
| p33 | [1, 2, 0, 2, 2] |
| p34 | [1, 2, 1, 0, 1] |
| p35 | [1, 2, 1, 0, 2] |
| p36 | [1, 2, 1, 1, 0] |
| p37 | [1, 2, 2, 0, 1] |
| p38 | [1, 2, 2, 0, 2] |
| p39 | [1, 2, 2, 2, 0] |

## Appendix B — Q-lines (index : Q-point indices)

| line | Q-points |
|---|---|
| L00 | [0, 4, 5, 6] |
| L01 | [0, 13, 14, 15] |
| L02 | [0, 28, 30, 32] |
| L03 | [0, 29, 31, 33] |
| L04 | [1, 4, 7, 10] |
| L05 | [1, 13, 16, 19] |
| L06 | [1, 28, 34, 37] |
| L07 | [1, 29, 35, 38] |
| L08 | [2, 4, 8, 12] |
| L09 | [2, 13, 17, 21] |
| L10 | [2, 30, 35, 39] |
| L11 | [2, 33, 36, 37] |
| L12 | [3, 4, 9, 11] |
| L13 | [3, 13, 18, 20] |
| L14 | [3, 31, 34, 39] |
| L15 | [3, 32, 36, 38] |
| L16 | [5, 19, 25, 39] |
| L17 | [5, 20, 26, 37] |
| L18 | [5, 21, 27, 38] |
| L19 | [6, 16, 24, 36] |
| L20 | [6, 17, 22, 34] |
| L21 | [6, 18, 23, 35] |
| L22 | [7, 15, 24, 39] |
| L23 | [7, 17, 26, 32] |
| L24 | [7, 18, 27, 33] |
| L25 | [8, 15, 22, 38] |
| L26 | [8, 16, 26, 31] |
| L27 | [8, 18, 25, 28] |
| L28 | [9, 15, 23, 37] |
| L29 | [9, 16, 27, 30] |
| L30 | [9, 17, 25, 29] |
| L31 | [10, 14, 25, 36] |
| L32 | [10, 20, 22, 30] |
| L33 | [10, 21, 23, 31] |
| L34 | [11, 14, 26, 35] |
| L35 | [11, 19, 22, 33] |
| L36 | [11, 21, 24, 28] |
| L37 | [12, 14, 27, 34] |
| L38 | [12, 19, 23, 32] |
| L39 | [12, 20, 24, 29] |

## Appendix C — partial-ovoid example

A maximum partial spread of Q(4,3) (7 pairwise disjoint Q-lines), i.e. a
partial ovoid of size 7 in W(3,3):

`{L06, L18, L21, L26, L31, L35, L39}`
= `{[1,28,34,37], [5,21,27,38], [6,18,23,35], [8,16,26,31],
    [10,14,25,36], [11,19,22,33], [12,20,24,29]}`.

No set of 10 pairwise disjoint Q-lines exists; hence no blocking set of
size 10 exists.
