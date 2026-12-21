# Independent exact count of W(3,5) 2-ovoids through a fixed point

Experiment: `w35-2ovoid-class-20261201/independent_count`
Date: 2026-12-01
Scope: W(3,5) = GQ(5,5), 156 points, 156 lines, 6 points per line.

## Board

- Points: canonical representatives of the 156 one-dimensional subspaces of F_5^4
  (first nonzero coordinate equal to 1), in lexicographic order. Point 0 = (0,0,0,1).
- Form: B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 5).
- Lines: the 156 totally isotropic 2-spaces (pairs of points with B(x,y) = 0).
- Verified: 156 points / 156 lines, every line has 6 points, every point lies on
  6 lines and has 30 collinear partners, 2340 collinear pairs (each pair on exactly
  one line).
- The stored 52-point set from
  `research/experiments/cis-constant-intersection-20261201/output/w35_ovoid.json`
  is a valid 2-ovoid in this board (every line exactly 2), and it contains point 0.
  Its common-neighbour histogram is exactly {0:684, 1:504, 2:138}, matching the
  value recorded in `research/knowledge/items/K1473-w35-two-ovoid.md`.

## Method

`count.c` (gcc -O2 -march=native):

1. Fix p = point 0. The 6 lines through p each need exactly one more point, giving
   5^6 = 15,625 starting configurations.
2. Exact DFS with unit propagation over the remaining 150 lines:
   - count > 2 or count + free < 2: prune;
   - count == 2: every free point of the line is forced OUT;
   - count + free == 2: every free point of the line is forced IN;
   - branch on the unresolved line with the fewest completions.
3. Each leaf has all 156 lines at exactly 2 points, hence exactly 52 points by
   double counting (6*|S| = 2*156). Every solution is reached exactly once: a
   2-ovoid through p has a unique second point on each line through p, so it has a
   unique starting configuration, and the branches partition the completions of the
   chosen line.
4. Per solution the induced collinearity graph on S is formed and the multiset of
   |N_S(a) cap N_S(b)| is taken over all C(52,2) = 1326 unordered pairs. Only values
   0, 1, 2 occur. (The 156 collinear pairs always contribute 0, so the 0-bucket is
   156 + non-collinear zero pairs.)

## Results

Full run through p = 0: **1,650,000 solutions** in 98.062 s wall clock
(10,880,977 DFS nodes). By point-transitivity (Sp(4,5) is transitive on points)
the number of 2-ovoids through any point is N/3, so the implied total number of
2-ovoids is **N = 4,950,000**.

| common-neighbour histogram | through p | implied total | 4-cycles (standard) | pairs with 2 common nbrs | remark |
|---|---:|---:|---:|---:|---|
| {0:660, 1:552, 2:114} | 130,000 | 390,000 | 57 | 114 | additional class |
| {0:684, 1:504, 2:138} | 650,000 | 1,950,000 | 69 | 138 | **stored 2-ovoid** (its own Sp(4,5)-orbit has 1,170,000 elements, i.e. 390,000 through p) |
| {0:720, 1:432, 2:174} | 390,000 | 1,170,000 | 87 | 174 | previously known non-equivalent class (known orbit: 780,000, i.e. 260,000 through p) |
| {0:732, 1:408, 2:186} | 390,000 | 1,170,000 | 93 | 186 | additional class |
| {0:780, 1:312, 2:234} | 90,000 | 270,000 | 117 | 234 | class already recorded as S3 in K1473 |
| **total** | **1,650,000** | **4,950,000** | | | |

`seconds` in result.json is the p = 0 enumeration wall-clock time. A second full
run through p = 1 (90.812 s) produced exactly the same total and the same split,
confirming point-independence.

## Cross-check

The 200-start slice (starts 0..199, which is strongly biased but contains 17,930
solutions in all five classes) was re-enumerated by an independent pure-Python DFS
(`crosscheck.py`):

- C dump: 17,930 solutions; Python: 17,930 solutions; **solution sets identical**.
- All 17,930 dumped C solutions were independently checked to be 52-point sets
  meeting every line exactly twice; 0 invalid.
- The Python recomputation of the histogram classes reproduces the C slice counts
  exactly: 1570 / 7450 / 4110 / 3990 / 810.
- The stored 2-ovoid is start index 7000; a direct Python run of that start finds
  170 solutions and contains the stored set.

## Comparison with the two-orbit hypothesis

The hypothesis predicted k = N/3 = 650,000 through a fixed point, split
390,000 / 260,000 between the stored class and the previously known class.

Observed: **k = 1,650,000** (N = 4,950,000), split over **five** invariant classes:
130,000 / 650,000 / 390,000 / 390,000 / 90,000. The two-orbit hypothesis is
therefore **false**: the two known orbits (1,170,000 + 780,000 = 1,950,000
elements, contributing 390,000 + 260,000 through p) account for only 650,000 of
the 1,650,000 solutions through p, and at least three further invariant classes
exist. Because the common-neighbour histogram is only a cheap invariant, the five
classes are not claimed to be exactly five orbits; they are five non-isomorphic
induced-graph types, and each class may itself split into several Sp(4,5)-orbits.

Interesting consistency: the 1,170,000-element stored orbit contributes exactly
390,000 through p and the 780,000-element second orbit exactly 260,000; those are
the two numbers of the predicted split, but they are only part of the true split.

## 4-cycle convention

For a graph, the standard number of 4-cycle subgraphs is
(1/2) * sum over unordered pairs C(c_ab, 2) = n2/2 when the maximum common-neighbour
count is 2. The repository's K1473 note records n2 itself as the "4-cycle count"
(2-common-neighbour pairs), which is twice the standard subgraph count. Both are
listed in the table and in `result.json`.

## Files

- `result.json` -- machine-readable result (required keys plus details).
- `count.c`, `count.exe` -- exact C enumerator.
- `crosscheck.py`, `verify_dump.py`, `board.py` -- independent Python board and
  DFS cross-check.
- `solutions_slice_c.txt` -- 17,930 C solutions of the 200-start slice (192-bit
  masks, one per line).
- `python_crosscheck.json` -- cross-check summary.
- `full_run_console.txt`, `full_run_p1.txt` -- raw console output of the two full
  runs.
- `full_run.txt` -- partial mask dump from an interrupted preliminary run (not
  used; ignore).
