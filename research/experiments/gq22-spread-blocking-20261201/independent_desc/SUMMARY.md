# Structural verification of maximal safe sets (doily, s=2 and s=1)

Board: points = the 15 pairs of {1..6}; lines = the 15 perfect matchings
(partitions into three pairs). `S` is safe for s=2 iff no line is a subset of `S`,
and safe for s=1 iff every line meets `S` in at most 1 point.

Method: exhaustive enumeration of all 2^15 subsets of the 15 points;
inclusion-maximal safe sets extracted; each described family built explicitly
from set operations; comparison is **set equality of 15-bit masks**, not counts.

Board checks (asserted in the script): 15 perfect matchings, each a partition
of {1..6}; each point lies on exactly 3 lines; two points are collinear iff
they are disjoint, and then on exactly one line.

Actual maximal s=2 sets by size: 6: 10, 8: 60, 9: 15, 10: 6 (total 91).
Actual maximal s=1 sets by size: 3: 20, 5: 6 (total 26).

## Verdicts

| item | description | described | actual | equal | verdict |
|---|---|---:|---:|---|---|
| A1 | unions of two edge-disjoint triangles (3+3 splits) | 10 | 10 | True | PASS |
| A2 | star(v) + triangle on 3 of the other 5 elements | 60 | 60 | True | PASS |
| A3 | all pairs meeting a fixed 2-set {u,v} | 15 | 15 | True | PASS |
| A4 | E(K_5) on a 5-set | 6 | 6 | True | PASS |
| B | 20 triangles + 6 stars (s=1 maximal) | 26 | 26 | True | PASS |
| C | complements: stars, E(K_4), E(K_5)-triangle, K_{3,3} | 91 | 91 | True | PASS |

## Diagnostics

- safe2_count: `7945`
- safe1_count: `192`
- max2_total: `91`
- max2_by_size: `{'6': 10, '8': 60, '9': 15, '10': 6}`
- max1_total: `26`
- max1_by_size: `{'3': 20, '5': 6}`
- max2_extraction_consistent: `True`
- max1_extraction_consistent: `True`
- A_families_pairwise_disjoint: `True`
- A_union_equals_actual_max2: `True`
- A_union_size: `91`
- all_A_entries_are_safe2: `True`
- all_B_entries_are_safe1: `True`
- C_complement_of_A_union: `True`
- described C (blocking) sets by size: `{5: 6, 6: 15, 7: 60, 9: 10}`
- A1..A4 described families are pairwise disjoint and their union is exactly
  the actual set of all 91 maximal s=2 safe sets.

## Conclusion

Every structural description matches the brute-force object set exactly.
The descriptions are correct as *sets*, not merely as counts.
