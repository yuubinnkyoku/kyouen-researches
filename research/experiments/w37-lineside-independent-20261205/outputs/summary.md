### Geometry sanity table

| q | #points | #lines | (q+1)(q^2+1) | points/line | lines/point | incidences | build s | checks s |
|---|---------|--------|--------------|-------------|-------------|------------|---------|----------|
| 3 | 40 | 40 | 40 | [4] | [4] | 160 | 0.038 | 0.008 |
| 5 | 156 | 156 | 156 | [6] | [6] | 936 | 0.67 | 0.05 |
| 7 | 400 | 400 | 400 | [8] | [8] | 3200 | 4.591 | 0.422 |

### Census, POINT side: A x = m*1 (m-ovoid of W(3,q))

| q | m | status | seconds | MIP nodes | weight | recheck | LP relaxation |
|---|---|--------|---------|-----------|--------|---------|---------------|
| 3 | 1 | infeasible | 0.142 | 0 | - | - | optimal |
| 3 | 2 | optimal | 0.016 | 1 | 20 | PASS | optimal |
| 3 | 3 | infeasible | 0.14 | 0 | - | - | optimal |
| 5 | 1 | infeasible | 1.738 | 0 | - | - | optimal |
| 5 | 2 | optimal | 0.021 | 1 | 52 | PASS | optimal |
| 5 | 3 | optimal | 0.018 | 1 | 78 | PASS | optimal |
| 5 | 4 | optimal | 0.02 | 1 | 104 | PASS | optimal |
| 5 | 5 | infeasible | 2.52 | 0 | - | - | optimal |
| 7 | 1 | infeasible | 32.255 | 0 | - | - | optimal |
| 7 | 2 | limit | 60.015 | 0 | - | - | optimal |
| 7 | 3 | limit | 60.042 | 0 | - | - | optimal |
| 7 | 4 | optimal | 0.066 | 1 | 200 | PASS | optimal |
| 7 | 5 | limit | 60.016 | 0 | - | - | optimal |
| 7 | 6 | optimal | 55.737 | 2870 | 300 | PASS | optimal |
| 7 | 7 | limit | 60.019 | 0 | - | - | optimal |

### Census, LINE side: A^T y = m*1 (m-cover = m-ovoid of Q(4,q))

| q | m | status | seconds | MIP nodes | weight | recheck | LP relaxation |
|---|---|--------|---------|-----------|--------|---------|---------------|
| 3 | 1 | optimal | 0.018 | 1 | 10 | PASS | optimal |
| 3 | 2 | optimal | 0.016 | 1 | 20 | PASS | optimal |
| 3 | 3 | optimal | 0.02 | 1 | 30 | PASS | optimal |
| 5 | 1 | optimal | 0.039 | 1 | 26 | PASS | optimal |
| 5 | 2 | optimal | 0.405 | 1 | 52 | PASS | optimal |
| 5 | 3 | optimal | 0.365 | 1 | 78 | PASS | optimal |
| 5 | 4 | optimal | 0.344 | 1 | 104 | PASS | optimal |
| 5 | 5 | optimal | 0.129 | 1 | 130 | PASS | optimal |
| 7 | 1 | optimal | 7.385 | 52 | 50 | PASS | optimal |
| 7 | 2 | limit | 60.168 | 0 | - | - | optimal |
| 7 | 3 | limit | 60.04 | 0 | - | - | optimal |
| 7 | 4 | limit | 60.087 | 0 | - | - | optimal |
| 7 | 5 | limit | 60.04 | 0 | - | - | optimal |
| 7 | 6 | limit | 60.017 | 0 | - | - | optimal |
| 7 | 7 | optimal | 7.039 | 1 | 350 | PASS | optimal |

### Spreads and pairwise disjoint spreads

| q | #spreads | how | disjoint pairs | max pairwise disjoint | line resolution |
|---|----------|-----|----------------|-----------------------|-----------------|
| 3 | 36 | exhaustive enumeration | 0 | 1 | none exists |
| 5 | 300 | exhaustive enumeration | 0 | 1 | none exists |
| 7 | 268 | random pool | 0 | 1 | none exists |

### Klein dual check: hyperplane sections of Q(4,q)

| q | #points of Q(4,q) | section-size histogram | #ovoids (elliptic sections) | disjoint ovoid pairs |
|---|-------------------|------------------------|-----------------------------|----------------------|
| 3 | 40 | {'10': 36, '13': 40, '16': 45} | 36 | 0 |
| 5 | 156 | {'26': 300, '31': 156, '36': 325} | 300 | 0 |
| 7 | 400 | {'50': 1176, '57': 400, '64': 1225} | 1176 | 0 |

### Expectation checks

| exp | q | side | m | expected feasible | census status | weight | independent evidence | verdict |
|-----|---|------|---|-------------------|---------------|--------|----------------------|---------|
| (i) | 3 | point | 1 | False | infeasible | - | UNSAT: HiGHS returned infeasible; exhaustive exact-cover search, 41 nodes; unpruned enumeration of all 1048576 spread transversals | **confirmed** |
| (i) | 3 | point | 2 | True | optimal | 20 | witness: census (HiGHS); complement of the m=2 solution; exact-cover engine 1 | **confirmed** |
| (i) | 3 | point | 3 | False | infeasible | - | UNSAT: HiGHS returned infeasible; exhaustive exact-cover search, 41 nodes; unpruned enumeration of all 1048576 spread transversals | **confirmed** |
| (ii) | 3 | line | 1 | True | optimal | 10 | witness: census (HiGHS); complement of the m=3 solution; exact-cover engine 1; spread found by exact-cover search | **confirmed** |
| (ii) | 3 | line | 2 | True | optimal | 20 | witness: census (HiGHS); complement of the m=2 solution; exact-cover engine 1 | **confirmed** |
| (ii) | 3 | line | 3 | True | optimal | 30 | witness: census (HiGHS); complement of the m=1 solution; exact-cover engine 1 | **confirmed** |
| (iii) | 5 | point | 3 | True | optimal | 78 | witness: MILP + implied weight equation; census (HiGHS); complement of the m=3 solution; exact-cover engine 1 | **confirmed** |
| (iv) | 7 | line | 1 | True | optimal | 50 | witness: MILP + implied weight equation; census (HiGHS); complement of the m=7 solution; spread found by exact-cover search; symmetry-restricted MILP | **confirmed** |
| (iv) | 7 | line | 2 | True | limit | - | witness: symmetry-restricted MILP | **confirmed** |
| (iv) | 7 | line | 3 | True | limit | - | none | **unresolved** |
| (iv) | 7 | line | 4 | True | limit | - | none | **unresolved** |
| (iv) | 7 | line | 5 | True | limit | - | none | **unresolved** |
| (iv) | 7 | line | 6 | True | limit | - | witness: complement of the m=2 solution | **confirmed** |
| (iv) | 7 | line | 7 | True | optimal | 350 | witness: MILP + implied weight equation; census (HiGHS); complement of the m=1 solution; symmetry-restricted MILP | **confirmed** |
| (iv) | 7 | line | 8 | True | None | - | witness: all objects (trivial) | **confirmed** |
