### Board and pencil facts

* points/lines = 156/156, 6 per line, 6 lines per point, 2340 collinear pairs
* `perp(x)` size = [31] for every point
* rep collinear pair (77, 146): |perp(x) cap perp(y)| = 6, |pencil| = 56
* rep non-collinear pair (0, 1): |perp(x) cap perp(y)| = 6, |pencil| = 56
* line/pencil intersection profile (collinear): {'1': 20, '2': 125, '6': 11}
* W29 inside the pencil of (77, 146): True; blocks: True; histogram {'1': 145, '2': 5, '3': 5, '4': 1}
* lines disjoint from a two-pencil: collinear 0/2340, non-collinear 0/9750  (all pairs are covering)

### MILP feasibility in the two-pencil (cap = None = headline model)

| family | pair | k | cap | cap valid? | status | s | |C| | max line | blocks |
|---|---|---|---|---|---|---|---|---|---|
| collinear | (77, 146) | 27 | — | — | **infeasible** | 0.043 | None | None | None |
| collinear | (77, 146) | 27 | 3 (NOT valid here) | no | **infeasible** | 0.015 | None | None | None |
| noncollinear | (0, 1) | 27 | — | — | **infeasible** | 0.025 | None | None | None |
| noncollinear | (0, 1) | 27 | 3 (NOT valid here) | no | **infeasible** | 0.025 | None | None | None |
| collinear | (77, 146) | 28 | — | — | **infeasible** | 0.019 | None | None | None |
| collinear | (77, 146) | 28 | 3 (valid, = k-25) | yes | **infeasible** | 0.008 | None | None | None |
| noncollinear | (0, 1) | 28 | — | — | **infeasible** | 0.022 | None | None | None |
| noncollinear | (0, 1) | 28 | 3 (valid, = k-25) | yes | **infeasible** | 0.023 | None | None | None |
| collinear | (77, 146) | 29 | — | — | **optimal** | 0.022 | 29 | 4 | True |
| collinear | (77, 146) | 29 | 3 (NOT valid here) | no | **infeasible** | 0.014 | None | None | None |
| collinear | (77, 146) | 29 | 4 (valid, = k-25) | yes | **optimal** | 0.024 | 29 | 4 | True |
| noncollinear | (0, 1) | 29 | — | — | **infeasible** | 0.019 | None | None | None |
| noncollinear | (0, 1) | 29 | 3 (NOT valid here) | no | **infeasible** | 0.024 | None | None | None |
| noncollinear | (0, 1) | 29 | 4 (valid, = k-25) | yes | **infeasible** | 0.033 | None | None | None |

### Scoped cap lemma (proof, via the spread identity)

* 300 spreads enumerated completely (94862 nodes); each of the 156 lines lies in [50] of them, so **every** line lies in a spread
* identity: for a spread S: sum_{L in S} |C cap L| = |C| (a spread partitions the points), so sum_{L in S} (|C cap L| - 1) = |C| - 26
* k=28 -> cap 3 (no line carries 4 or more points of a 28-set); k=29 -> cap 4 (no line carries 5 or more points of a 29-set); cap 3 at k=29 is false, W29 has 4 points on line 122
* a 29-set saturates the k=29 bound: predicted max 4 = observed 4

### Minimum blocking set inside the two-pencil (MILP minimisation)

| family | pair | min size | seconds |
|---|---|---|---|
| collinear | (77, 146) | **29** | 0.044 |
| noncollinear | (0, 1) | **30** | 0.028 |

### Independent exact check (hitting-set branch and bound, no solver)

* collinear (77, 146): min = **29**, forced points 4, residual hyperedges {'2': 125, '6': 10}, nodes 233, witness verified True, agrees with HiGHS: True
* noncollinear (0, 1): min = **30**, forced points 6, residual hyperedges {'2': 120}, nodes 915, witness verified True, agrees with HiGHS: True
* census over 2940 pairs (41.91 s): {'collinear': {'29': 2340}, 'noncollinear': {'30': 600}}
* random pairs at k = 28 (seed 20261202): 16 runs, statuses ['infeasible']

