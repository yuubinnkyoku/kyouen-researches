# W(3,q) K(s) ladder and blocking number, q = 2,3,4 (independent build)

Boards are rebuilt from scratch: points = 1-dim subspaces of GF(q)^4, lines = totally isotropic 2-spaces of B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2, with GF(4) implemented on the basis {1,w}, w^2 = w+1. Structural invariants asserted in the run: |P| = |L| = (q+1)(q^2+1) = 15, 40, 85; q+1 points per line; q+1 lines per point. Distinct points p,r are collinear iff B(p,r) = 0, so the collinearity graph needs no geometric line search.

## Two exact reductions

**(T1) the ceiling is always an upper bound.**  If every line meets S in at most s points, the q+1 lines through a point p in S are disjoint from the q+1 lines through any other point of S (a shared line would make the two points collinear, i.e. would put 2 points of S on one line, which is allowed only for s >= 2 but still counts the same line twice). Counting point-line incidences inside S gives |S|(q+1) <= s|L| = s(q+1)(q^2+1), i.e. |S| <= s(q^2+1). Hence K(s) <= ceiling(s) always, and K(s) = ceiling(s) exactly when a witness of that size exists. This is why attainment can be settled constructively, without an exhaustive search at each s.

**(T2) s = q is the blocking-number row.**  A set S meets every line in at most q of its q+1 points iff its complement meets every line, i.e. iff P \ S is a blocking set. So K(q) = |P| - tau.

## Per-q results

### q = 2  (15 points, 15 lines, line size 3)

| s | ceiling s(q^2+1) | K(s) | attained | witness / reason |
|---|------------------|------|----------|------------------|
| 0 | 0 | 0 | yes | empty set |
| 1 | 5 | 5 | yes | maximum partial ovoid (5 points) |
| 2 | 10 | 10 | yes | complement of minimum blocking set (5 points) |
| 3 | 15 | 15 | yes | whole point set |

- tau (blocking number) = **5**, minimum blocking sets: **6**; lower bound from a greedy packing of pairwise disjoint lines = 5.
- maximum partial ovoid K(1) = **5**, count = **6**.
- total wall time for this q = 0.466 s.
- exhaustive cross-check over all 2^15 subsets: ladder 0, 5, 10, 15, tau = 5, max partial ovoid = 5, count of maximum partial ovoids = 6, independent sets by size = [1, 15, 60, 80, 30, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0].

### q = 3  (40 points, 40 lines, line size 4)

| s | ceiling s(q^2+1) | K(s) | attained | witness / reason |
|---|------------------|------|----------|------------------|
| 0 | 0 | 0 | yes | empty set |
| 1 | 10 | 7 | NO | maximum partial ovoid (7 points) |
| 2 | 20 | 20 | yes | 2-ovoid: 20 points, exactly 2 on every line |
| 3 | 30 | 29 | NO | complement of minimum blocking set (11 points) |
| 4 | 40 | 40 | yes | whole point set |

- tau (blocking number) = **11**, minimum blocking sets: **360**; lower bound from a greedy packing of pairwise disjoint lines = 10.
- maximum partial ovoid K(1) = **7**, count = **2880**.
- total wall time for this q = 1.386 s.
- non-attainment is certified, not merely unobserved: s=1 needs an ovoid of 10 points and the exhaustive maximum partial ovoid search proves the maximum is 7; s=3 needs a 30-point set, whose complement would be a blocking set of size 10 < tau = 11.

### q = 4  (85 points, 85 lines, line size 5)

| s | ceiling s(q^2+1) | K(s) | attained | witness / reason |
|---|------------------|------|----------|------------------|
| 0 | 0 | 0 | yes | empty set |
| 1 | 17 | 17 | yes | maximum partial ovoid (17 points) |
| 2 | 34 | 34 | yes | 2-ovoid: 34 points, exactly 2 on every line |
| 3 | 51 | 51 | yes | 3-ovoid: 51 points, exactly 3 on every line |
| 4 | 68 | 68 | yes | complement of minimum blocking set (17 points) |
| 5 | 85 | 85 | yes | whole point set |

- tau (blocking number) = **17**, minimum blocking sets: **120**; lower bound from a greedy packing of pairwise disjoint lines = 17.
- maximum partial ovoid K(1) = **17**, count = **120**.
- total wall time for this q = 101.848 s.
- every ceiling is attained: 1-, 2-, 3-ovoids found and verified (17, 34, 51 points with exactly 1, 2, 3 points on every line), the 4-ovoid is the complement of a minimum blocking set (68 points), and s=5 gives the whole point set with ceiling 5*17 = 85 = |P|.

## Ladder tables

**W(3,2):**

| s | ceiling s(q^2+1) | K(s) | attained | witness / reason |
|---|------------------|------|----------|------------------|
| 0 | 0 | 0 | yes | empty set |
| 1 | 5 | 5 | yes | maximum partial ovoid (5 points) |
| 2 | 10 | 10 | yes | complement of minimum blocking set (5 points) |
| 3 | 15 | 15 | yes | whole point set |

**W(3,3):**

| s | ceiling s(q^2+1) | K(s) | attained | witness / reason |
|---|------------------|------|----------|------------------|
| 0 | 0 | 0 | yes | empty set |
| 1 | 10 | 7 | NO | maximum partial ovoid (7 points) |
| 2 | 20 | 20 | yes | 2-ovoid: 20 points, exactly 2 on every line |
| 3 | 30 | 29 | NO | complement of minimum blocking set (11 points) |
| 4 | 40 | 40 | yes | whole point set |

**W(3,4):**

| s | ceiling s(q^2+1) | K(s) | attained | witness / reason |
|---|------------------|------|----------|------------------|
| 0 | 0 | 0 | yes | empty set |
| 1 | 17 | 17 | yes | maximum partial ovoid (17 points) |
| 2 | 34 | 34 | yes | 2-ovoid: 34 points, exactly 2 on every line |
| 3 | 51 | 51 | yes | 3-ovoid: 51 points, exactly 3 on every line |
| 4 | 68 | 68 | yes | complement of minimum blocking set (17 points) |
| 5 | 85 | 85 | yes | whole point set |

## Summary of the exact values

| q | |P| | K(0) | K(1) | K(2) | K(3) | K(4) | K(5) | tau | max partial ovoid |
|---|-----|------|------|------|------|------|------|-----|-------------------|
| 2 | 15 | 0 | 5 | 10 | 15 |  |  | 5 | 5 |
| 3 | 40 | 0 | 7 | 20 | 29 | 40 |  | 11 | 7 |
| 4 | 85 | 0 | 17 | 34 | 51 | 68 | 85 | 17 | 17 |

Ceilings: s(q^2+1) = 5s (q=2), 10s (q=3), 17s (q=4). Attainment fails only at q=3, s=1 (7 vs 10) and q=3, s=3 (29 vs 30); all other entries meet the ceiling exactly. For q=2 all four ceilings 0,5,10,15 are attained; for q=4 all six ceilings 0,17,34,51,68,85 are attained.

## Cross-checks against the repo records

- **q=2 ladder 0,5,10,15** - agrees: True. computed: `null`; record: exhaustive enumeration of all 2^15 subsets of the 15 points (brute_force in the q=2 record) reproduces K = 0,5,10,15 for s=0..3, tau = 5, max partial ovoid = 5 and exactly 6 maximum partial ovoids; the branch and bound and the hitting-set enumerator return the same numbers
- **q=3, K(1) = 7, count 2880** - agrees: True. computed: `{"K(1)": 7, "count_max_partial_ovoids": 2880}`; record: research/experiments/w33-ovoid-20261201/output/w33_s1_spectrum.json and w33-hemisystem-20261201/output/w33_ladder.json (K = 7, count 2880, attained false)
- **q=3, K(3) = 29, tau = 11, count 360** - agrees: True. computed: `{"tau": 11, "K(3)": 29, "count_minimum_blocking": 360}`; record: research/experiments/w33-blocking-20261201/output/w33_blocking_family.json (tau = 11, K = 29, count_minimum = 360, maximum partial ovoid 7)
- **q=3, K(2) = 20 hemisystem** - agrees: True. computed: `{"K(2)": 20, "witness": "2-ovoid of 20 points found and verified (exactly 2 per line)"}`; record: research/experiments/w33-hemisystem-20261201/output/w33_hemisystem.json (432 hemisystems, every line exactly 2)
- **q=4 census** - agrees: True. computed: `{"count_max_partial_ovoids (= 1-ovoids)": 120, "count_minimum_blocking": 120, "ovoid_size": 17}`; record: research/experiments/w35-2ovoid-class-20261201/independent_audit/audit.json quoting independent_w34/result.json: complete CIS of W(3,4) = (1, 120, 28,800, 28,800, 120, 1) for m = 0..5

## Files

- `ladders234.py` - the whole computation (board build, branch and bound, hitting-set enumeration, ovoid search, q=2 brute force).
- `ladders234_raw.json` - raw run of the q = 2,3 pass; `q4_only.json` - raw run of the q = 4 pass (the q=4 pass takes about 102 s, dominated by the 2- and 3-ovoid local searches).
- `result.json` - machine-readable per-q records.

Reproduce with `python ladders234.py 2 3` and `python ladders234.py 4`, then `python finalize.py`.
