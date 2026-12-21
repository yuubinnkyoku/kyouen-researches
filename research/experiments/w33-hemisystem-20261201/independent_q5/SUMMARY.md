# Hemisystem of W(3,5) = GQ(5,5) — independent construction

Independent experiment (q=5), separate from the q=3 run in the parent
directory. Everything here was built from scratch; the parent's q=3 answer
was not used.

## Board

Points: the 156 one-dimensional subspaces of `F_5^4`,
`B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 5)`.
Lines: the 156 totally isotropic 2-spaces (6 points each).

Board verification (also printed by `solve_q5.py`):

| property | value |
|---|---|
| points (1D subspaces of F_5^4) | 156 |
| lines (totally isotropic 2-spaces) | 156 |
| points per line (min, max) | (6, 6) |
| lines per point (min, max) | (6, 6) |
| max #lines through a pair of distinct points | 1 |
| collinear point pairs | 2340 |
| total point pairs C(156,2) | 12090 |
| points collinear with a given point | 30 |
| point graph lambda (collinear pairs) | 4 |
| point graph mu (non-collinear pairs) | 6 |
| SRG parameters (v,k,lambda,mu) | (156, 30, 4, 6) |

The number 30: each point lies on 6 lines, each line contains 5 other
points, and lines through a point meet only in that point, so
6*5 = 30. Consistent with 156*30/2 = 2340 = 156*C(6,2).

Why |S| = 78: each point is on 6 lines, so
`6|S| = sum_L |S ∩ L| <= 3*156 = 468`, hence `|S| <= 78`; equality forces
every line to meet S in exactly 3 points.

## Answer

**Found: yes.** A set of **78** points meeting every one of the 156 lines
in exactly **3** points.

- size: 78
- line-intersection histogram: `{3: 156}` (all 156 lines have exactly 3)
- complement (the other 78 points) also has histogram `{3: 156}`
- every S-point has 12 S-neighbours; every non-S point has 18 S-neighbours
- on each line through an S-point there are exactly 2 further S-points

### Point ordering

Point `i` is the `i`-th element of the lexicographically sorted list of
normalized 4-tuples in `{0..4}^4`: the first nonzero coordinate is scaled
to 1. The full ordered list is in `points.txt`; lines as point indices are
in `lines.txt`.

### Hemisystem (78 point indices, sorted)

```
0 1 2 3 4 7 9 12 14 15 16 17 19 20 22 23 26 30 33 35 36 37 38 40 41 42
43 44 45 48 53 57 60 61 63 64 66 68 69 72 73 74 77 78 82 83 87 89 91 92
93 94 95 97 98 101 102 109 110 112 113 114 115 116 119 121 122 127 128
130 131 133 139 140 146 147 152 155
```

## Method and timing

1. **Stage 1 (symmetry, exact):** for a random element `h` of order 13 in
   `Sp(4,5)`, the 156 points and 156 lines split into 12 orbits of size 13
   each. A union of 6 point orbits (78 points) is a hemisystem iff each of
   the 12 line-orbit representatives meets it in 3 points; all
   `C(12,6) = 924` orbit selections were checked exhaustively. For the 24
   random order-13 elements tried, no invariant hemisystem was found.
2. **Stage 2 (exact MILP):** the full 156x156 point-line incidence matrix
   `A` with 156 binary variables and 156 equalities `A x = 3`, `x in {0,1}`,
   solved by SciPy/HiGHS (HiGHS 1.x via `scipy.optimize.milp`). HiGHS
   returned a feasible 0/1 solution.
3. **Verification:** the candidate was then checked by direct counting on
   every one of the 156 lines (histogram `{3: 156}`), and independently
   re-checked by `verify_result.py`, which rebuilds the board through a
   different code path (enumeration of all 806 2-subspaces of `F_5^4` via
   RREF, keeping the 156 totally isotropic ones; the pair-span line set is
   rebuilt too and both agree).

Times (wall clock, single process):
- board construction + verification: ~0.7 s
- MILP solve: ~5.1 s
- total `solve_q5.py` run: **~5.8 s** (well under the 8 minute budget)

## Files

| file | content |
|---|---|
| `solve_q5.py` | builds the board, prints the verification table, runs the symmetry + MILP search, writes `result.json` |
| `result.json` | machine-readable result (`board`, `found`, `size`, `hemisystem`, `line_intersection_check`, `method`, `seconds`, ...) |
| `verify_result.py` | independent verifier (different line construction), writes `verification.txt`, `points.txt`, `lines.txt` |
| `verification.txt` | independent verification table (PASS) |
| `run_log.txt` | full console output of `solve_q5.py` |
| `points.txt` | point index -> normalized coordinates |
| `lines.txt` | line index -> its 6 point indices |

Reproduce (from the repo root):

```sh
python research/experiments/w33-hemisystem-20261201/independent_q5/solve_q5.py
python research/experiments/w33-hemisystem-20261201/independent_q5/verify_result.py
```
