# GQ(2,2) Kyouen, s=2: exact Grundy spectrum

Independent computation over all 2^15 subsets; board verified, safe counts cross-checked by inclusion-exclusion, Grundy values cross-checked by a second recursive memoized implementation.

## Method (5 lines)

1. Enumerate the 15 points (2-subsets of {1..6}) and 15 lines (perfect matchings of K6); verify 3 points/line, 3 lines/point, at most one line per point pair.
2. Mark all 2^15 subsets safe iff no line mask is contained in the subset.
3. Process safe masks in descending numeric order (every move goes to a larger mask) and set Grundy g(S) = mex of g(S + point) over safe extensions.
4. In the same pass compute E(S), the set of sizes of maximal safe extensions, as E(S) = {|S|} if S is maximal, else the union of E(S + point).
5. Aggregate N[k], M[k][g], maximal-set sizes, and the all-even / all-odd / mixed parity classes of E(S); write result.json and this file.

## Board

- 15 points = 2-element subsets of {1,2,3,4,5,6}.
- 15 lines = partitions of {1,2,3,4,5,6} into three pairs; each line has 3 points.
- Each point lies on 3 lines; any two points lie on at most one common line; the GQ(2,2) closest-point axiom also holds.

## Safe sets by size

| k | N[k] |
|---:|---:|
| 0 | 1 |
| 1 | 15 |
| 2 | 105 |
| 3 | 440 |
| 4 | 1185 |
| 5 | 2058 |
| 6 | 2215 |
| 7 | 1380 |
| 8 | 465 |
| 9 | 75 |
| 10 | 6 |
| 11 | 0 |
| 12 | 0 |
| 13 | 0 |
| 14 | 0 |
| 15 | 0 |

Total safe sets: **7945** (of 32768 subsets).

## M[k][g]: safe sets of size k with Grundy value g

| k \ g | 0 | 1 | 2 | 3 |
|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 |
| 1 | 0 | 15 | 0 | 0 |
| 2 | 105 | 0 | 0 | 0 |
| 3 | 0 | 440 | 0 | 0 |
| 4 | 1185 | 0 | 0 | 0 |
| 5 | 0 | 1338 | 720 | 0 |
| 6 | 1075 | 180 | 0 | 960 |
| 7 | 300 | 840 | 240 | 0 |
| 8 | 330 | 135 | 0 | 0 |
| 9 | 15 | 60 | 0 | 0 |
| 10 | 6 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 | 0 |
| 15 | 0 | 0 | 0 | 0 |

## Maximal safe sets by size

| k | maximal safe sets |
|---:|---:|
| 6 | 10 |
| 8 | 60 |
| 9 | 15 |
| 10 | 6 |

## Parity classes of E(S)

E(S) = set of sizes of maximal safe sets T with T ⊇ S. Classes: all sizes even, all sizes odd, or both.

| k | even only | odd only | mixed | total |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 1 | 1 |
| 1 | 0 | 0 | 15 | 15 |
| 2 | 0 | 0 | 105 | 105 |
| 3 | 0 | 0 | 440 | 440 |
| 4 | 60 | 0 | 1125 | 1185 |
| 5 | 492 | 0 | 1566 | 2058 |
| 6 | 1015 | 180 | 1020 | 2215 |
| 7 | 840 | 300 | 240 | 1380 |
| 8 | 330 | 135 | 0 | 465 |
| 9 | 60 | 15 | 0 | 75 |
| 10 | 6 | 0 | 0 | 6 |

## Grundy spectrum

- Distinct Grundy values: [0, 1, 2, 3]
- Maximum Grundy value: 3
