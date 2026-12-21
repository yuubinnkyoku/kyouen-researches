# Independent doily GQ(2,2): exact K ladder for s = 0,1,2,3

Experiment: `research/experiments/w33-hemisystem-20261201/independent_doily`

- Script: `compute.py` (run: `python compute.py`)
- Generated (UTC): 2026-11-30T17:36:58+00:00
- Method: exhaustive enumeration of all 2^15 = 32768 subsets, exact integer
  arithmetic, no solver.
- Machine-readable result: `result.json` (SHA-256 `18a753e76d8e64e2922a42ac2bdad8fe504ff65289ba0aec5c6cc89be50b4254`).
- Verdict: K = (0, 5, 10, 15) for s = 0,1,2,3; all four counting ceilings 5s
  are attained.

## 1. Board and verification

The doily GQ(2,2) = W(3,2):

- **Points**: the 15 pairs {i,j} of {1,...,6}.
- **Lines**: the 15 partitions of {1,...,6} into three pairs; a line is the
  set of its three pairs.
- **Collinearity**: two points are collinear iff the pairs are disjoint.

All of the following checks pass:

| check | result |
|---|---|
| `point_count_15` | yes |
| `line_count_15` | yes |
| `every_line_has_3_points` | yes |
| `every_line_partitions_1_to_6` | yes |
| `permutation_construction_agrees` | yes |
| `every_point_lies_on_3_lines` | yes |
| `two_points_collinear_iff_pairs_disjoint` | yes |
| `collinear_pairs_45` | yes |
| `noncollinear_pairs_60` | yes |
| `two_points_on_at_most_one_line` | yes |
| `two_lines_meet_in_at_most_one_point` | yes |
| `perp_of_point_meets_nonincident_line_once` | yes |
| `six_star_ovoids_exist` | yes |
| `stars_meet_every_line_once` | yes |
| `stars_pairwise_meet_in_one_point` | yes |
| `each_point_on_two_stars` | yes |

Consequences used below: 15 points, 15 lines, 3 points per line, 3 lines per
point, 45 collinear pairs (one line each), 60 non-collinear pairs (no line).
The 15 lines are the 15 perfect matchings of K6. The line set was built twice
(recursive partition generation and all 720 permutations of {1,...,6}); the
two constructions agree.

## 2. Ladder

Counting ceiling: each point lies on exactly 3 lines, so
`sum_L |S cap L| = 3|S| <= 15*s`, hence `|S| <= 5s = floor(15*s/3)`.

| s | ceiling 5s | K(s) | attained | count | every line exactly s |
|---|---|---|---|---|---|
| 0 | 0 | 0 | yes | 1 | yes |
| 1 | 5 | 5 | yes | 6 | yes |
| 2 | 10 | 10 | yes | 6 | yes |
| 3 | 15 | 15 | yes | 1 | yes |

For s=0 and s=3 the extremal sets are the empty set and the full point set.
For s=1 the extremal sets are exactly the six ovoids; for s=2 they are exactly
their six complements. In every case the counting bound is tight, so every
line has exactly s points of every extremal set.

## 3. Ovoids (s=1)

An ovoid is a 5-point set meeting every line exactly once. There are exactly
six; they are the six stars of K6:

| star at vertex i | points | line intersections |
|---|---|---|
| 1 | {1,2}, {1,3}, {1,4}, {1,5}, {1,6} | 1 (every line) |
| 2 | {1,2}, {2,3}, {2,4}, {2,5}, {2,6} | 1 (every line) |
| 3 | {1,3}, {2,3}, {3,4}, {3,5}, {3,6} | 1 (every line) |
| 4 | {1,4}, {2,4}, {3,4}, {4,5}, {4,6} | 1 (every line) |
| 5 | {1,5}, {2,5}, {3,5}, {4,5}, {5,6} | 1 (every line) |
| 6 | {1,6}, {2,6}, {3,6}, {4,6}, {5,6} | 1 (every line) |

- Each ovoid has 5 points and all 15 lines meet it exactly once (checked).
- Every pair of ovoids meets in exactly 1 point (15 of 15 pairs).
- Each of the 15 points lies on exactly 2 of the 6 ovoids.

## 4. Ovoid complements (s=2)

Complementing the six ovoids gives six 10-point sets. Each of them meets every
line exactly twice (checked for every complement). They are exactly the
extremal sets for s=2, and each is a blocking set (every line meets it).

Every pair of complements meets in exactly 6 points (15 of 15 pairs).

## 5. Hemisystem: parity obstruction

A hemisystem on W(3,q) is a set meeting every line in `(q+1)/2` points. For
q=2 this would require `(q+1)/2 = 3/2 = 1.5` points per line. Line
intersection sizes are integers, so no such set exists: there is no midpoint
object. Equivalently, a uniform set with h points on every line would satisfy
`3|S| = 15h`, i.e. `|S| = 5h`; h=1.5 would give `|S| = 7.5`, impossible.

The exhaustive enumeration confirms the only uniform intersection values are:

| h (points on every line) | number of sets | set sizes |
|---|---|---|
| 0 | 1 | 0 |
| 1 | 6 | 5 |
| 2 | 6 | 10 |
| 3 | 1 | 15 |

So the uniform objects are exactly: empty set (h=0), 6 ovoids (h=1),
6 ovoid complements (h=2), full point set (h=3). The midpoint h=1.5 is absent
by parity: q=2 is even, hence `(q+1)/2` is not an integer.

## 6. Even-q contrast

For q=2 (even) both ovoid-related ceilings are attained: s=1 with the 6 ovoids
of size q^2+1 = 5, and s=2 with their 6 complements of size 10, which meet
every line exactly q = 2 times. In fact all four ladder ceilings 0, 5, 10, 15
are attained.

For q=3 (W(3,3)) the analogous ovoid rung is s=1 with ceiling q^2+1 = 10, and
the complement rung is s=q=3 with ceiling q(q^2+1) = 30 (not s=2: the
complement of an ovoid meets each line q = 3 times). W(3,3) has no ovoid
(q odd), so neither of those two ceilings is attained. The q=3 statement is
supplied context / known literature; this q=2 script does not recompute it.
The mechanism is parity: ovoids of W(3,q) exist for even q, not for odd q.

## 7. Reproduction

```sh
cd research/experiments/w33-hemisystem-20261201/independent_doily
python compute.py
```

The script rebuilds the board, verifies all board axioms, enumerates all 32768
subsets, checks the ovoid and complement families both by bitmask enumeration
and by direct 5-subset / 10-subset enumeration, and rewrites `result.json` and
this file.
