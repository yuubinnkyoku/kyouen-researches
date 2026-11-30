# W(3,5) = GQ(5,5): structural hypotheses for 2-ovoids (independent run)

Board: 156 points (1-spaces of F_5^4, B(x,y)=x0y1-x1y0+x2y3-x3y2), 156 totally isotropic lines of 6 points.

Target object: the stored 52-point 2-ovoid of `research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json`; re-verified here from scratch: 52 points, every one of the 156 lines meets it in exactly 2 points.

All computations are exact (integer/F_5 arithmetic, exact DFS, exact MILP with HiGHS); no git command was used and nothing outside this directory was written.


## Verdicts

| # | hypothesis | verdict | decisive evidence |
|---|---|---|---|
| (a) | union of two ovoids | **False** | no ovoid exists: 0 solutions, exhaustive |
| (b) | symmetric difference of two 3-ovoids | **False** | 80 points, per-line {0:5,2:66,4:81,6:4} |
| (c) | point set of a GQ(2,4) subquadrangle | **False** | 27 vs 52 points; and no such subquadrangle exists (MILP infeasible) |
| (d) | union of two 1-systems (26-point partial ovoids) | **False** | spreads DO exist (300), but the split graph is non-bipartite |
| (e) | invariant under a large group | **True (comparative only: stabiliser order 8 is not 'large' in absolute terms)** | exact stabiliser order 8 (orbit 1.17M); 3-ovoid stabiliser order 2 |
| (f) | complement is a 2-ovoid | **False** | complement = 104 points, 4 per line (a 4-ovoid) |
| (g) | constant intersection with non-isotropic 2-spaces | **False** | 650 of them (6 points each): {0:88,1:168,2:138,3:168,4:88} |

## Full evidence

### (a) a 2-ovoid is the union of two ovoids (two 26-point sets meeting every line in exactly 1)

**Verdict: False**

Exhaustive block-driven exact search over all point sets with exactly 1 point on each of the 156 lines: 0 solutions, search COMPLETE (530 nodes, 0.481 s). No 26-point ovoid exists in W(3,5), so a 52-point 2-ovoid can never be written as the union of two of them (incidence count 26*6 = 156 = number of lines is satisfiable numerically, but no exact solution exists). Independent confirmation: the 26+26 split graph of the stored object is non-bipartite, i.e. it cannot even be 2-coloured with one point per line (see (d)).

### (b) a 2-ovoid is the symmetric difference of two 3-ovoids (78-point hemisystems)

**Verdict: False**

Two 3-ovoids A,B found by simulated annealing and verified (78 points, every line exactly 3): {'3': 156} and {'3': 156}. A xor B has 80 points with per-line counts {'0': 5, '2': 66, '4': 81, '6': 4} - only 66/156 lines carry exactly 2 points, so it is neither a 2-ovoid nor a 4-ovoid. General obstruction: for 3-ovoids |A^B cap L| = 6 - 2|A cap B cap L| is even, so A^B is a 2-ovoid only if A cap B is a 2-ovoid, and then A minus (A cap B) would be a 26-point ovoid (impossible, (a)); A^B is a 4-ovoid only if A cap B is an ovoid (impossible). Candidate family: 0 of the tested symmetric differences equal the stored 2-ovoid, and only 66 of the 156 line conditions are met by the best pair.

### (c) a 2-ovoid is the point set of a GQ(2,4) subquadrangle

**Verdict: False**

Size obstruction: |O| = 52, a subquadrangle of order (2,4) has (s+1)(st+1) = 27 points, so |O cap S| <= 27 < 52 for every such S. Stronger: W(3,5) contains NO GQ(2,4) subquadrangle at all. The necessary 0/1 design conditions (27 points; no ambient line with 4 or more points; exactly (t+1)(st+1) = 45 lines with exactly 3 points; each point of S on exactly t+1 = 5 of them) were encoded as a MILP and HiGHS proved them INFEASIBLE (status 2, 'The problem is infeasible. (HiGHS Status 8: model_status is Infeasible; primal_status is None)', 0.02 s); the dual order (4,2) is also infeasible (status 2). Model sanity: the (5,5) instance is feasible (HiGHS status 0). This contradicts the task's premise that W(3,5) contains GQ(2,4) subquadrangles.

### (d) a 2-ovoid is a union of two disjoint 1-systems / spreads (26-point partial ovoids)

**Verdict: False**

Premise corrected: spreads of W(3,5) DO exist. A complete census (exhaustive exact search, 94862 nodes, complete) finds exactly 300 spreads and each was verified to be 26 pairwise skew lines covering all 156 points; the maximum partial spread is exactly 26 (0/1 MILP optimum, attained, pairwise skew, covers 156 points). What fails is the 26+26 split: the line-pair graph on the 52 points (one edge per line: 156 edges, degrees [6], 1 component) is non-bipartite (odd cycle [87, 117]), so no 2-colouring and no division into two 26-point partial ovoids exists; such a division would make each half meet every line in exactly 1 point, i.e. an ovoid, which does not exist. Every spread nevertheless meets the 2-ovoid in exactly 2 points on each of its 26 lines (trivially, every line does).

### (e) the 2-ovoid is invariant under a large group; is its setwise stabiliser at least as large as that of a 3-ovoid?

**Verdict: True (comparative only: stabiliser order 8 is not 'large' in absolute terms)**

Generating set of Sp(4,5) used: 6 symplectic transvections (tau_e0..tau_e3, tau_{e0+e2}, tau_{e1+e3}) plus diag(2,3,1,1), diag(1,1,2,3), the index swap and a block rotation; all 10 matrices verify M J M^t = J and preserve the 156 lines, and the group they generate is transitive on points (orbit 156) with point-stabiliser orbits {1} u [30, 125] (rank 3, as for Sp(4,5)). Lower bound from the generating set: of 2488 words of length <= 3 (generators and inverses) exactly 1 stabilises the 2-ovoid (the identity) and 1 stabilises the 3-ovoid; capped orbit BFS gives at least 90702 distinct images of the 2-ovoid and at least 93812 of the 3-ovoid (just a lower bound). EXACT values from the exhaustive transport search (validated on 5/5 known group images): setwise stabiliser in Sp(4,5) of the stored 2-ovoid = 8 (4 projective elements x (+-1)), so orbit size 1170000; of the 3-ovoid = 2 (1 projective), orbit size 4680000. A 2-ovoid from the second orbit has stabiliser 12 (orbit 780000). So the 2-ovoid's stabiliser is 4x bigger than the 3-ovoid's but is a tiny group of order 8 - not a 'large group' invariant.

### (f) the complement of a 2-ovoid is again a 2-ovoid (2-ovoids come in complement pairs)

**Verdict: False**

Complement has 104 points and meets every line in exactly 4 points (line histogram {'4': 156}), i.e. it is a 4-ovoid; 52 != 104, so it is not a 2-ovoid.

### (g) constant intersection with non-isotropic 2-spaces (4-point sets)

**Verdict: False**

F_5^4 has 806 two-dimensional subspaces: 156 totally isotropic (= the lines of the GQ, each met in exactly 2 points, constant) and 650 non-isotropic. Wording correction: a non-isotropic 2-space carries 5+1 = 6 points of W(3,5), not 4 (its restricted form is non-degenerate, so no two of its 6 points are orthogonal). Distribution of |O cap P| over the 650 non-isotropic 2-spaces: {'0': 88, '1': 168, '2': 138, '3': 168, '4': 88} - not constant. Over the 9750 four-point subsets of non-isotropic 2-spaces: {'0': 2298, '1': 3288, '2': 2868, '3': 1208, '4': 88} - not constant.


## Second 2-ovoid and isomorphism

- Fixing the 5 points [0, 6, 16, 20, 24] of the stored 2-ovoid, the exact search is complete and has 2420 completions; 5 distinct new 2-ovoids were captured and each was re-verified (52 points, 2 per line).
- Not identical: the intersections with the stored object have sizes [26, 22, 26, 28, 28].
- Same Sp(4,5)-orbit: indices [0] yes, indices [1, 2, 3, 4] NO (exhaustive transport search, validated 5/5 on known group images). So there are at least two Sp(4,5)-orbits of 2-ovoids; their stabilisers are 8 (orbit 1,170,000) and 12 (orbit 780,000).
- Stabiliser summary: stored 2-ovoid 8, 2-ovoid from the second orbit 12, 3-ovoid 2 (|Sp(4,5)| = 9,360,000).

## Notable corrections to the working assumptions

1. **Spreads exist** in W(3,5): a complete census finds exactly 300 (26 pairwise skew lines covering all 156 points) and the maximum partial spread is 26. The classical dichotomy is: W(3,q) has spreads for all q, while ovoids of W(3,q) exist only for q even (confirmed here: 0 ovoids for q = 5).
2. **No GQ(2,4) subquadrangle** exists in W(3,5) (MILP proof of infeasibility for orders (2,4) and (4,2); the (5,5) instance is feasible, so the model is not vacuous).
3. A **non-isotropic 2-space** carries 6, not 4, points; the distributions are reported for the 650 six-point sets and for their 9,750 four-point subsets.

## Files

- `struct_core.py`
- `stage_ab.py`
- `stage_c.py`
- `stage_dfg.py`
- `stage_spread.py`
- `stage_e.py`
- `stage_iso.py`
- `stage_extra.py`
- `assemble.py`
- `stage_a.json`
- `stage_b.json`
- `stage_second.json`
- `stage_c.json`
- `stage_d.json`
- `stage_f.json`
- `stage_g.json`
- `stage_spread.json`
- `stage_e.json`
- `stage_iso.json`
- `stage_extra.json`
- `result.json`
