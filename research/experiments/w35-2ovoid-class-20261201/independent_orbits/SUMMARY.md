# W(3,5) = GQ(5,5): 2-ovoid classes and orbits (independent computation)

Date: 2026-12-01.  Directory: `research/experiments/w35-2ovoid-class-20261201/independent_orbits/`.

Independent reimplementation (no repo module imported): board construction, 2-ovoid verification, invariants of the induced collinearity graph, exact setwise stabilisers in Sp(4,5), and full orbit BFS under explicit symplectic generators.  Source of the 2-ovoids: the stored artifact `cis-constant-intersection-20261201/output/w35_ovoid.json` and the five point sets recorded by `w35-2ovoid-20261201/independent_struct/` (the explicit lists live in `stage_second.json`, the arrays `found` = `new_solutions` = `any_new`; `result.json` of that experiment records them only through invariants).

Total compute: 389.4 s (main analysis 366.7 s incl. three complete orbit BFS, validation 22.7 s).

## 1. Board verification

- 156 points (1-spaces of F_5^4), 156 lines (totally isotropic 2-spaces), 6 points on every line, 6 lines through every point.
- alternating form B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 5): B(x,x) = 0 and B(x,y) = -B(y,x) verified.
- 2340 point pairs, each on exactly one line; 2340 orthogonal point pairs = 156*15, i.e. every orthogonal pair spans one of the 156 lines.
- Labelling is the canonical lexicographic one used by the stored artifact: the stored point list is itself a 2-ovoid in this board, which pins the labelling.

## 2. The six 2-ovoids, verified

| example | source | points | line histogram | |O n stored| |
|---|---|---|---|---|
| stored | cis-constant-intersection-20261201/output/w35_ovoid.json | 52 | {'2': 156} | 52 |
| new1 | w35-2ovoid-20261201/independent_struct/stage_second.json | 52 | {'2': 156} | 26 |
| new2 | w35-2ovoid-20261201/independent_struct/stage_second.json | 52 | {'2': 156} | 22 |
| new3 | w35-2ovoid-20261201/independent_struct/stage_second.json | 52 | {'2': 156} | 26 |
| new4 | w35-2ovoid-20261201/independent_struct/stage_second.json | 52 | {'2': 156} | 28 |
| new5 | w35-2ovoid-20261201/independent_struct/stage_second.json | 52 | {'2': 156} | 28 |

All six are genuine 2-ovoids: 52 points and every one of the 156 lines meets them in exactly 2 points.  They are pairwise distinct (pairwise intersections 26, 22, 26, 28, 28 with the stored object; full matrix in `pairwise_intersections`).

## 3. Invariants, stabilisers and orbits

Induced collinearity graph Gamma(O): 52 vertices, one edge per ambient line (every line contributes its unique pair of O-points); 156 edges, 6-regular, triangle-free.  Common-neighbour histogram over all C(52,2) = 1326 vertex pairs; 4-cycles = (1/2) * sum over pairs of C(common neighbours, 2).

| example | common-neighbour hist | 4-cycles | |Aut(Gamma)| | Stab_Sp | Stab_PSp | orbit size (Sp = PSp) | orbit |
|---|---|---|---|---|---|---|---|
| stored | {'0': 684, '1': 504, '2': 138} | 69 | 8 | 8 | 4 | 1,170,000 | 0 |
| new1 | {'0': 684, '1': 504, '2': 138} | 69 | 8 | 8 | 4 | 1,170,000 | 0 |
| new2 | {'0': 720, '1': 432, '2': 174} | 87 | 12 | 12 | 6 | 780,000 | 1 |
| new3 | {'0': 684, '1': 504, '2': 138} | 69 | 12 | 12 | 6 | 780,000 | 2 |
| new4 | {'0': 684, '1': 504, '2': 138} | 69 | 12 | 12 | 6 | 780,000 | 2 |
| new5 | {'0': 684, '1': 504, '2': 138} | 69 | 12 | 12 | 6 | 780,000 | 2 |

The stabiliser orders were obtained twice independently and agree exactly: (a) the matrix setwise stabiliser in Sp(4,5) (a closed matrix group of that order, containing -I); (b) 9,360,000 / (complete BFS orbit) and 4,680,000 / (complete BFS orbit).

## 4. Equivalence classes

The invariant vector is (common-neighbour histogram, number of 4-cycles, |Aut(Gamma)|, |Stab_Sp|).

### Class 1: ['stored', 'new1']

- common-neighbour histogram: {'0': 684, '1': 504, '2': 138}
- 4-cycles: 69
- |Aut(Gamma)|: 8 (networkx VF2: 8)
- |Stab_Sp|: 8, |Stab_PSp|: 4
- orbit size: 1,170,000 (identical for Sp and PSp, since -I acts trivially on points)
- spectrum of Gamma: 38 distinct eigenvalues, largest 6, incl. multiplicities [[-4.13694, 1], [-4.027179, 2], [-3.97512, 1], [-3.376947, 1], [-3.235906, 2], [-3.086255, 1], [-2.950279, 1], [-2.859523, 1], [-2.698414, 1], [-2.511029, 2], [-1.970046, 2], [-1.582767, 1], [-1.07534, 1], [-1.0, 4], [-0.315731, 1], [-0.183, 1], [-0.113615, 2], [0.0, 1], [0.040681, 2], [0.381966, 1], [0.90383, 1], [1.040539, 1], [1.056743, 2], [1.368134, 1], [1.425859, 1], [1.578776, 1], [1.61636, 2], [2.0, 1], [2.410697, 2], [2.608074, 2], [2.618034, 1], [2.687945, 1], [2.727939, 1], [3.034816, 1], [3.038813, 1], [3.125219, 2], [3.433665, 1], [6.0, 1]]

### Class 2: ['new2']

- common-neighbour histogram: {'0': 720, '1': 432, '2': 174}
- 4-cycles: 87
- |Aut(Gamma)|: 12 (networkx VF2: 12)
- |Stab_Sp|: 12, |Stab_PSp|: 6
- orbit size: 780,000 (identical for Sp and PSp, since -I acts trivially on points)
- spectrum of Gamma: 36 distinct eigenvalues, largest 6, incl. multiplicities [[-4.682969, 1], [-4.126135, 1], [-3.74845, 2], [-3.392575, 1], [-3.245922, 2], [-3.066102, 2], [-2.911573, 1], [-2.63248, 1], [-2.128375, 1], [-1.968881, 2], [-1.758629, 1], [-1.664725, 1], [-1.644722, 2], [-1.24815, 1], [-0.708723, 2], [-0.442453, 2], [0.09174, 2], [0.309201, 2], [0.685752, 1], [0.702959, 2], [0.807962, 1], [1.044151, 2], [1.089799, 1], [1.095847, 1], [1.305105, 2], [1.622391, 1], [2.11632, 2], [2.22846, 1], [2.245366, 1], [2.66601, 1], [2.672872, 1], [2.832307, 2], [2.888085, 2], [3.431151, 1], [3.535386, 2], [6.0, 1]]

### Class 3: ['new3', 'new4', 'new5']

- common-neighbour histogram: {'0': 684, '1': 504, '2': 138}
- 4-cycles: 69
- |Aut(Gamma)|: 12 (networkx VF2: 12)
- |Stab_Sp|: 12, |Stab_PSp|: 6
- orbit size: 780,000 (identical for Sp and PSp, since -I acts trivially on points)
- spectrum of Gamma: 34 distinct eigenvalues, largest 6, incl. multiplicities [[-4.691678, 1], [-4.028296, 1], [-3.842985, 1], [-3.540719, 2], [-3.236068, 1], [-2.961466, 2], [-2.955864, 2], [-2.353191, 2], [-2.201065, 1], [-2.077893, 1], [-1.818579, 2], [-1.773387, 1], [-1.522127, 1], [-1.0, 2], [-0.87354, 2], [-0.165791, 2], [-0.0, 3], [0.519969, 1], [0.660651, 2], [1.103312, 1], [1.236068, 1], [1.327564, 2], [1.496639, 2], [1.646425, 2], [2.24516, 1], [2.309532, 2], [2.423215, 2], [2.662315, 2], [2.769571, 1], [2.924984, 1], [3.142808, 2], [3.253418, 1], [3.321018, 1], [6.0, 1]]

**Number of distinct classes: 3** among the six examples (four among the five new examples, one of which coincides with the stored class).

Stored object's class: ['stored', 'new1'], with histogram {'0': 684, '1': 504, '2': 138}, 4-cycles 69, |Aut| 8, |Stab_Sp| 8, orbit 1,170,000.

### Does the common-neighbour histogram separate the stored 2-ovoid?

- vs class 2 (new2): {'0': 684, '1': 504, '2': 138} vs {'0': 720, '1': 432, '2': 174} -> separated = True.
- vs class 3 (new3,new4,new5): {'0': 684, '1': 504, '2': 138} vs {'0': 684, '1': 504, '2': 138} -> separated = False.

So the common-neighbour histogram (and the 4-cycle count) separates the stored class from class 2 but **not from class 3**: class 3 is a genuinely different Sp(4,5)-orbit with the same histogram {0: 684, 1: 504, 2: 138} and the same number of 4-cycles (69).  The full invariant vector (adding |Aut(Gamma)| = 12 instead of 8, |Stab_Sp| = 12 instead of 8, and a different spectrum) does separate all three classes.

## 5. Orbits of the five new examples

Do all five new examples lie in one orbit? **False**.

- orbit 0: members ['new1'], size 1,170,000 (Sp) = 1,170,000 (PSp), |Stab_Sp| = 8, |Stab_PSp| = 4.
- orbit 1: members ['new2'], size 780,000 (Sp) = 780,000 (PSp), |Stab_Sp| = 12, |Stab_PSp| = 6.
- orbit 2: members ['new3', 'new4', 'new5'], size 780,000 (Sp) = 780,000 (PSp), |Stab_Sp| = 12, |Stab_PSp| = 6.

Orbit 0 is the stored orbit, so new1 is Sp(4,5)-equivalent to the stored 2-ovoid; new2 is in a second orbit and new3, new4, new5 in a third.  The three orbits have sizes 1,170,000, 780,000 and 780,000 and are pairwise disjoint (a complete BFS from new2, closed under all generators, does not contain new3 or any member of the stored orbit).

## 6. Relation to the previous claims (`w35-2ovoid-20261201/independent_struct/result.json`)

- **(i) a second Sp(4,5)-orbit exists with stabiliser 12 (orbit size 780,000)**
  - independent evidence: orbit 1 (new2) and orbit 2 (new3,new4,new5) are both new orbits, each with |Stab_Sp| = 12 and orbit size 780,000; so at least two such orbits exist
  - verdict: **confirmed (and there are two of them, not one)**
- **(i) the stored 2-ovoid has stabiliser 8 in Sp(4,5) (4 in PSp, orbit size 1,170,000)**
  - independent evidence: |Aut(Gamma)| = |Stab_Sp| = 8 (closed matrix group), |Stab_PSp| = 4, BFS orbit = 1,170,000
  - verdict: **confirmed**
- **(ii) the two orbits are separated by the common-neighbour histogram {0:684,1:504,2:138} vs {0:720,1:432,2:174}**
  - independent evidence: the histogram separates class 2 (new2) from the stored class, but class 3 (new3,new4,new5) is a THIRD orbit with the SAME histogram {0:684,1:504,2:138} and the same 4-cycle count 69 as the stored class; |Aut|, |Stab_Sp| and the spectrum separate them
  - verdict: **refuted as a statement about all orbits**
- **(i) the five 'new' 2-ovoids: only index 0 (new1) is in the stored orbit, indices 1..4 (new2..new5) are in the other orbit**
  - independent evidence: new1 is in the stored orbit, but new2 is in orbit 1 and new3,new4,new5 are in orbit 2; the five new examples are therefore NOT mutually equivalent
  - verdict: **partly confirmed (new1) / refuted (new2..new5 in one orbit)**
- **the five new examples are all genuine 2-ovoids with line histogram {2:156}**
  - independent evidence: all six examples re-verified: 52 points, every one of the 156 lines meets them in exactly 2 points
  - verdict: **confirmed**

## 7. Method and validation

- board: points = canonical 1-spaces of F_5^4 sorted lexicographically, lines = totally isotropic 2-spaces of B(x,y)=x0y1-x1y0+x2y3-x3y2; same labelling as the stored artifact (verified: the stored point list is a 2-ovoid)
- invariants: induced collinearity graph Gamma(O): 52 vertices, one edge per ambient line (156 edges, 6-regular, triangle-free); common-neighbour histogram over all 1326 vertex pairs; 4-cycles = (1/2) sum_v C(c_uv,2)
- aut: backtracking with individualisation/refinement on the disjoint union of two copies; cross-checked against networkx VF2 for all six examples
- stabiliser: exact setwise stabiliser in Sp(4,5): for every automorphism sigma of Gamma(O) and every lambda in (F_5*)^4, M = T P^-1 with columns lambda_i sigma(p_i) on a basis p_1..p_4 inside O; keep M symplectic with M(O)=O; the resulting matrix set is closed under multiplication and inverses, so its size is |Stab_Sp|
- orbit: BFS over the PSp(4,5)-orbit of each 2-ovoid under 9 explicit symplectic generators; the 156-point permutation image was verified to have order 4,680,000 = |PSp(4,5)| by sympy Schreier-Sims, and -I acts trivially on points, so Sp- and PSp-orbits coincide; |Stab_Sp| = 9,360,000/orbit and |Stab_PSp| = 4,680,000/orbit reproduce the matrix values independently

Independent cross-checks:

- |Aut(Gamma)| by a custom individualisation/refinement search and by networkx VF2 agree for all six examples.
- The matrix setwise stabilisers are closed under multiplication and inverses and contain I and -I (verified for all six), so the orders 8, 8, 12, 12, 12, 12 are exact group orders.
- The 156-point permutation group generated by the nine symplectic matrices has order 4,680,000 = |PSp(4,5)| (sympy Schreier-Sims), so the orbits computed are the full Sp(4,5)-orbits.
- Below is the '|Stab| from complete orbit BFS' vs '9,360,000/|Stab_Sp| from the matrix computation' consistency table:

  - ['stored', 'new1']: BFS orbit 1,170,000; 9,360,000/8 = 1,170,000; match = True.
  - ['new2']: BFS orbit 780,000; 9,360,000/12 = 780,000; match = True.
  - ['new3', 'new4', 'new5']: BFS orbit 780,000; 9,360,000/12 = 780,000; match = True.

## 8. Files

- `orbits_core.py` - board, invariants, automorphisms, matrix stabilisers.
- `final.py` - main analysis: examples, classes, complete orbit BFS, writes `result.json`.
- `verify_and_augment.py` - networkx/group/spectrum validation and this summary.
- `gens_bench.py` - symplectic generators and orbit-BFS benchmark.
- `group_order.py` - sympy verification of the generated permutation group.
- `validate_aut.py`, `validate2.py`, `pilot.py` - test harnesses.
- `result.json` - machine-readable results.

