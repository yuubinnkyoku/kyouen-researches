# SCAN — repo-wide (board, s, #points, max Grundy) census

This is a read-only scan of data that already exists in the repository. It was written to check the claim:

> the smallest board in this repo whose Kyouen game attains Grundy 3 has 9 points.

Every number below is copied from an existing file (path and locator are in the last column). Nothing is inferred from a pattern, and no missing value is guessed: a board whose maximum is not recorded appears under *coverage / gaps* instead of receiving a number.

## 0. Conventions

- `s` is the largest number of points a block may hold: `S` is safe iff `|S cap L| <= s` for every block `L`.
- For the integer-lattice family the repo's parameter is `q`, the forbidden number of collinear **or** cocircular points, so `s = q - 1`; both columns are shown.
- `blocks` = number of lines/blocks (linear-space boards); `forbidden` = number of forbidden q-subsets (lattice boards); `positions` = number of safe positions with a recorded Grundy value.
- `max G` = the largest Grundy value that occurs on that board with that parameter. Boards where the game is trivial (no forbidden set, `s >= block size`) still have max 1 by the parity law and are marked in `note` in `scan.json`.

## 1. Answers

- smallest board with a recorded Grundy value >= 2: **8 points** — `2x4 lattice, q=4` (s=3, max 2, 169 positions); `2x2x2 cube, 4 coplanar forbidden` (s=4, max 2, 159 positions)
- smallest board with a recorded Grundy value >= 3: **9 points** — `3x3 rook (rows+columns)` (s=2, max 3, 265 positions)
- smallest board with a recorded Grundy value >= 4: **15 points** — `3x5 lattice, q=5` (s=4, max 7, 21125 positions); `3x5 lattice, q=4` (s=3, max 5, 4672 positions); `3x5 lattice, q=6` (s=5, max 5, 30866 positions)
- smallest board with a recorded Grundy value >= 5: **15 points** — `3x5 lattice, q=5` (s=4, max 7, 21125 positions); `3x5 lattice, q=4` (s=3, max 5, 4672 positions); `3x5 lattice, q=6` (s=5, max 5, 30866 positions)
- smallest board with a recorded Grundy value >= 6: **15 points** — `3x5 lattice, q=5` (s=4, max 7, 21125 positions)
- smallest board with a recorded Grundy value >= 7: **15 points** — `3x5 lattice, q=5` (s=4, max 7, 21125 positions)
- smallest board with a recorded Grundy value >= 8: **18 points** — `3x6 lattice, q=5` (s=4, max 8, 126508 positions); `3x6 lattice, q=6` (s=5, max 8, 231312 positions)
- smallest board with a recorded Grundy value >= 9: **49 points** — `7x7 lattice, q=4` (s=3, max 10, 179810350 positions)
- smallest board with a recorded Grundy value >= 10: **49 points** — `7x7 lattice, q=4` (s=3, max 10, 179810350 positions)
- smallest board with a recorded Grundy value >= 11: **64 points** — `8x8 lattice, q=4` (s=3, max 11, 6700711937 positions)

**Verdict on the claim.** `9` is correct inside the geometric point-line board family, but the margin is thin and the sharp statement is:

- `3x3 rook` (9 points, rows+columns, `s=2`) attains 3, and **no board with 8 or fewer points attains 3** in any recorded geometric board. The best 8-point value is 2 (`2x4 lattice, q=4` and the `2x2x2` coplanar cube).
- So "the smallest board with Grundy 3 has 9 points" survives the repo-wide check, but the same catalogue also shows that **8 points already reach 2**, and that **15 points reach 7** (`3x5 lattice, q=5`) — far above the doily's 3. The doily is *not* a high-Grundy board for its size.
- K1462's own `限界` section already says the 9-point statement is only a within-catalogue comparison; the repo-wide scan confirms it happens to hold, but for a different reason than the catalogue suggests: the 8-point boards that K1462 did not list are exactly the near misses (max 2).

## 2. Table A — every recorded board with 15 or fewer points (79 rows)

| # | board | s | q | points | blocks | forbidden | positions | Grundy values | max G | evidence (path — locator) |
|---:|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| 1 | 1x1 lattice, q=4 | 3 | 4 | 1 | — | 0 | 2 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=1,q=4] (vertices, safe_sets, maximum_grundy) |
| 2 | 1x1 lattice, q=5 | 4 | 5 | 1 | — | 0 | 2 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=1,q=5] (vertices, safe_sets, maximum_grundy) |
| 3 | 1x1 lattice, q=6 | 5 | 6 | 1 | — | 0 | 2 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=1,q=6] (vertices, safe_sets, maximum_grundy) |
| 4 | 1x2 lattice, q=4 | 3 | 4 | 2 | — | 0 | 4 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=2,q=4] (vertices, safe_sets, maximum_grundy) |
| 5 | 1x2 lattice, q=5 | 4 | 5 | 2 | — | 0 | 4 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=2,q=5] (vertices, safe_sets, maximum_grundy) |
| 6 | 1x2 lattice, q=6 | 5 | 6 | 2 | — | 0 | 4 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=2,q=6] (vertices, safe_sets, maximum_grundy) |
| 7 | 2x1 lattice, q=4 | 3 | 4 | 2 | — | 0 | 4 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=1,q=4] (vertices, safe_sets, maximum_grundy) |
| 8 | 2x1 lattice, q=5 | 4 | 5 | 2 | — | 0 | 4 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=1,q=5] (vertices, safe_sets, maximum_grundy) |
| 9 | 2x1 lattice, q=6 | 5 | 6 | 2 | — | 0 | 4 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=1,q=6] (vertices, safe_sets, maximum_grundy) |
| 10 | 1x3 lattice, q=4 | 3 | 4 | 3 | — | 0 | 8 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=3,q=4] (vertices, safe_sets, maximum_grundy) |
| 11 | 1x3 lattice, q=5 | 4 | 5 | 3 | — | 0 | 8 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=3,q=5] (vertices, safe_sets, maximum_grundy) |
| 12 | 1x3 lattice, q=6 | 5 | 6 | 3 | — | 0 | 8 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=3,q=6] (vertices, safe_sets, maximum_grundy) |
| 13 | 3x1 lattice, q=4 | 3 | 4 | 3 | — | 0 | 8 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=1,q=4] (vertices, safe_sets, maximum_grundy) |
| 14 | 3x1 lattice, q=5 | 4 | 5 | 3 | — | 0 | 8 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=1,q=5] (vertices, safe_sets, maximum_grundy) |
| 15 | 3x1 lattice, q=6 | 5 | 6 | 3 | — | 0 | 8 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=1,q=6] (vertices, safe_sets, maximum_grundy) |
| 16 | AG(2,2) | 2 | — | 4 | 6 | — | 16 | 0,1 | **1** | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` game AG2(2)_s2 |
| 17 | 1x4 lattice, q=4 | 3 | 4 | 4 | — | 1 | 15 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=4,q=4] (vertices, safe_sets, maximum_grundy) |
| 18 | 1x4 lattice, q=5 | 4 | 5 | 4 | — | 0 | 16 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=4,q=5] (vertices, safe_sets, maximum_grundy) |
| 19 | 1x4 lattice, q=6 | 5 | 6 | 4 | — | 0 | 16 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=4,q=6] (vertices, safe_sets, maximum_grundy) |
| 20 | 2x2 lattice, q=4 | 3 | 4 | 4 | — | 1 | 15 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=2,q=4] (vertices, safe_sets, maximum_grundy) |
| 21 | 2x2 lattice, q=5 | 4 | 5 | 4 | — | 0 | 16 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=2,q=5] (vertices, safe_sets, maximum_grundy) |
| 22 | 2x2 lattice, q=6 | 5 | 6 | 4 | — | 0 | 16 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=2,q=6] (vertices, safe_sets, maximum_grundy) |
| 23 | 1x5 lattice, q=4 | 3 | 4 | 5 | — | 5 | 26 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=5,q=4] (vertices, safe_sets, maximum_grundy) |
| 24 | 1x5 lattice, q=5 | 4 | 5 | 5 | — | 1 | 31 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=5,q=5] (vertices, safe_sets, maximum_grundy) |
| 25 | 1x5 lattice, q=6 | 5 | 6 | 5 | — | 0 | 32 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=5,q=6] (vertices, safe_sets, maximum_grundy) |
| 26 | 1x6 lattice, q=4 | 3 | 4 | 6 | — | 15 | 42 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=6,q=4] (vertices, safe_sets, maximum_grundy) |
| 27 | 1x6 lattice, q=5 | 4 | 5 | 6 | — | 6 | 57 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=6,q=5] (vertices, safe_sets, maximum_grundy) |
| 28 | 1x6 lattice, q=6 | 5 | 6 | 6 | — | 1 | 63 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=6,q=6] (vertices, safe_sets, maximum_grundy) |
| 29 | 2x3 lattice, q=4 | 3 | 4 | 6 | — | 3 | 54 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=3,q=4] (vertices, safe_sets, maximum_grundy) |
| 30 | 2x3 lattice, q=5 | 4 | 5 | 6 | — | 0 | 64 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=3,q=5] (vertices, safe_sets, maximum_grundy) |
| 31 | 2x3 lattice, q=6 | 5 | 6 | 6 | — | 0 | 64 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=3,q=6] (vertices, safe_sets, maximum_grundy) |
| 32 | 3x2 lattice, q=4 | 3 | 4 | 6 | — | 3 | 54 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=2,q=4] (vertices, safe_sets, maximum_grundy) |
| 33 | 3x2 lattice, q=5 | 4 | 5 | 6 | — | 0 | 64 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=2,q=5] (vertices, safe_sets, maximum_grundy) |
| 34 | 3x2 lattice, q=6 | 5 | 6 | 6 | — | 0 | 64 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=2,q=6] (vertices, safe_sets, maximum_grundy) |
| 35 | 1x7 lattice, q=5 | 4 | 5 | 7 | — | 21 | 99 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=7,q=5] (vertices, safe_sets, maximum_grundy) |
| 36 | 1x7 lattice, q=6 | 5 | 6 | 7 | — | 7 | 120 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=7,q=6] (vertices, safe_sets, maximum_grundy) |
| 37 | PG(2,2) | 1 | — | 7 | 7 | — | 8 | 0,1 | **1** | `research/experiments/gq22-spread-blocking-20261201/output/small_boards.json` key 'PG(2,2)|s=1' |
| 38 | PG(2,2) | 2 | — | 7 | 7 | — | 64 | 0,1 | **1** | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` game PG2(2)_s2 |
| 39 | 2x2x2 cube, 4 coplanar forbidden | 4 | — | 8 | 12 | — | 159 | 0,1,2 | **2** | `research/experiments/cube-coplanar-q4-20261024/results.json` layers.*.normal, maximum 2 |
| 40 | AG(3,2) = S(3,4,8) | 3 | — | 8 | 14 | — | 149 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_ag32.txt` GRUNDY lines (line 10) |
| 41 | 1x8 lattice, q=6 | 5 | 6 | 8 | — | 28 | 219 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=1,m=8,q=6] (vertices, safe_sets, maximum_grundy) |
| 42 | 2x4 lattice, q=4 | 3 | 4 | 8 | — | 10 | 169 | 0,1,2 | **2** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=4,q=4] (vertices, safe_sets, maximum_grundy) |
| 43 | 2x4 lattice, q=5 | 4 | 5 | 8 | — | 0 | 256 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=4,q=5] (vertices, safe_sets, maximum_grundy) |
| 44 | 2x4 lattice, q=6 | 5 | 6 | 8 | — | 0 | 256 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=4,q=6] (vertices, safe_sets, maximum_grundy) |
| 45 | AG(2,3) lines+circles | 3 | — | 9 | 30 | — | 274 | 0,1 | **1** | `research/experiments/finite-field-kyouen-20261120/output/ag2_grundy.json` entry q=3 (points 9, blocks 30) |
| 46 | AG(2,3) | 1 | — | 9 | 12 | — | 10 | 0,1 | **1** | `research/experiments/gq22-spread-blocking-20261201/output/small_boards.json` key 'AG(2,3)|s=1' |
| 47 | AG(2,3) | 2 | — | 9 | 12 | — | 172 | 0,1 | **1** | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` game AG2(3)_s2 |
| 48 | AG(2,3) | 3 | — | 9 | 12 | — | 512 | 0,1 | **1** | `research/experiments/gq22-spread-blocking-20261201/independent_luniform/output/bruteforce_results.json` ag2q3_s3 |
| 49 | 3x3 lattice, q=4 | 3 | 4 | 9 | — | 14 | 298 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=3,q=4] (vertices, safe_sets, maximum_grundy) |
| 50 | 3x3 lattice, q=5 | 4 | 5 | 9 | — | 0 | 512 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=3,q=5] (vertices, safe_sets, maximum_grundy) |
| 51 | 3x3 lattice, q=6 | 5 | 6 | 9 | — | 0 | 512 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=3,q=6] (vertices, safe_sets, maximum_grundy) |
| 52 | 3x3 rook (rows+columns) | 1 | — | 9 | 6 | — | 34 | 0,1 | **1** | `research/experiments/gq22-spread-blocking-20261201/independent_grid33/result_s1.json` n_safe / max_grundy |
| 53 | 3x3 rook (rows+columns) | 2 | — | 9 | 6 | — | 265 | 0,1,2,3 | **3** | `research/experiments/gq22-spread-blocking-20261201/independent_grid33/result_s2.json` n_safe / max_grundy |
| 54 | 2x5 lattice, q=4 | 3 | 4 | 10 | — | 26 | 470 | 0,1,2,3 | **3** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=5,q=4] (vertices, safe_sets, maximum_grundy) |
| 55 | 2x5 lattice, q=5 | 4 | 5 | 10 | — | 2 | 961 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=5,q=5] (vertices, safe_sets, maximum_grundy) |
| 56 | 2x5 lattice, q=6 | 5 | 6 | 10 | — | 0 | 1024 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=5,q=6] (vertices, safe_sets, maximum_grundy) |
| 57 | inversive plane M(3) | 3 | — | 10 | — | — | 428 | 0,1 | **1** | `research/experiments/finite-field-kyouen-20261120/output/grundy_q3.txt` GRUNDY lines (line 11) |
| 58 | W_11 = S(4,5,11) | 3 | — | 11 | 66 | — | 232 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w11_s3.txt` GRUNDY lines (line 9) |
| 59 | W_11 = S(4,5,11) | 4 | — | 11 | 66 | — | 1024 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w11_s4.txt` GRUNDY lines (line 12) |
| 60 | W_12 = S(5,6,12) | 3 | — | 12 | 132 | — | 299 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w12_s3.txt` GRUNDY lines (line 9) |
| 61 | W_12 = S(5,6,12) | 4 | — | 12 | 132 | — | 794 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w12_s4.txt` GRUNDY lines (line 10) |
| 62 | W_12 = S(5,6,12) | 5 | — | 12 | 132 | — | 2378 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w12_s5.txt` GRUNDY lines (line 12) |
| 63 | 2x6 lattice, q=4 | 3 | 4 | 12 | — | 59 | 1167 | 0,1,2,3 | **3** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=6,q=4] (vertices, safe_sets, maximum_grundy) |
| 64 | 2x6 lattice, q=5 | 4 | 5 | 12 | — | 12 | 3249 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=6,q=5] (vertices, safe_sets, maximum_grundy) |
| 65 | 2x6 lattice, q=6 | 5 | 6 | 12 | — | 2 | 3969 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=6,q=6] (vertices, safe_sets, maximum_grundy) |
| 66 | 3x4 lattice, q=4 | 3 | 4 | 12 | — | 57 | 1199 | 0,1,2,3 | **3** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=4,q=4] (vertices, safe_sets, maximum_grundy) |
| 67 | 3x4 lattice, q=5 | 4 | 5 | 12 | — | 12 | 3308 | 0,1,2,3 | **3** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=4,q=5] (vertices, safe_sets, maximum_grundy) |
| 68 | 3x4 lattice, q=6 | 5 | 6 | 12 | — | 2 | 3972 | 0,1,2,3 | **3** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=4,q=6] (vertices, safe_sets, maximum_grundy) |
| 69 | PG(2,3) | 2 | — | 13 | 13 | — | 560 | 0,1 | **1** | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` game PG2(3)_s2 |
| 70 | PG(2,3) | 3 | — | 13 | 13 | — | 4330 | 0,1 | **1** | `research/knowledge/items/K1356-pg2q3-s3-complete-spectrum.md` line 34 evidence (4,330 positions, G0 2,184 / G1 2,146) |
| 71 | PG(2,3) | 4 | — | 13 | 13 | — | 8192 | 0,1 | **1** | `research/experiments/gq22-spread-blocking-20261201/independent_luniform/output/bruteforce_results.json` pg2q3_s4 |
| 72 | 2x7 lattice, q=4 | 3 | 4 | 14 | — | 117 | 2674 | 0,1,2,3 | **3** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=7,q=4] (vertices, safe_sets, maximum_grundy) |
| 73 | 2x7 lattice, q=5 | 4 | 5 | 14 | — | 42 | 9801 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=7,q=5] (vertices, safe_sets, maximum_grundy) |
| 74 | 2x7 lattice, q=6 | 5 | 6 | 14 | — | 14 | 14400 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=7,q=6] (vertices, safe_sets, maximum_grundy) |
| 75 | doily = GQ(2,2) | 1 | — | 15 | 15 | — | 192 | 0,1 | **1** | `research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json` s1.n_safe / s1.max_grundy |
| 76 | doily = GQ(2,2) | 2 | — | 15 | 15 | — | 7945 | 0,1,2,3 | **3** | `research/experiments/gq22-spread-blocking-20261201/output/doily_spectrum.json` s2.n_safe / s2.max_grundy |
| 77 | 3x5 lattice, q=4 | 3 | 4 | 15 | — | 118 | 4672 | 0,1,2,3,4,5 | **5** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=5,q=4] (vertices, safe_sets, maximum_grundy) |
| 78 | 3x5 lattice, q=5 | 4 | 5 | 15 | — | 27 | 21125 | 0,1,2,3,4,5,6,7 | **7** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=5,q=5] (vertices, safe_sets, maximum_grundy) |
| 79 | 3x5 lattice, q=6 | 5 | 6 | 15 | — | 4 | 30866 | 0,1,2,3,4,5 | **5** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=5,q=6] (vertices, safe_sets, maximum_grundy) |

## 3. Table B — recorded boards with more than 15 points (58 rows)

| # | board | s | q | points | blocks | forbidden | positions | Grundy values | max G | evidence (path — locator) |
|---:|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| 80 | AG(4,2) = S(3,4,16) | 3 | — | 16 | 140 | — | 5513 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_ag42.txt` GRUNDY lines (line 12) |
| 81 | AG(2,4) | 2 | — | 16 | 20 | — | 1793 | 0,1 | **1** | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` game AG2(4)_s2 |
| 82 | AG(2,4) | 3 | — | 16 | 20 | — | 26073 | 0,1,2 | **2** | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` game AG2(4)_s3 |
| 83 | 2x8 lattice, q=4 | 3 | 4 | 16 | — | 212 | 5635 | — | **2** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=8,q=4] (vertices, safe_sets, maximum_grundy) |
| 84 | 2x8 lattice, q=5 | 4 | 5 | 16 | — | 112 | 26569 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=8,q=5] (vertices, safe_sets, maximum_grundy) |
| 85 | 2x8 lattice, q=6 | 5 | 6 | 16 | — | 56 | 47961 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=8,q=6] (vertices, safe_sets, maximum_grundy) |
| 86 | 4x4 lattice, q=4 | 3 | 4 | 16 | — | — | 5811 | 0,1,2,3,4,5 | **5** | `research/experiments/original-claims/output/ceil_n4.json` max_g (top-level), K_global 7 |
| 87 | 4x4 lattice, q=5 | 4 | 5 | 16 | — | 80 | 31298 | — | **5** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=4,m=4,q=5] (vertices, safe_sets, maximum_grundy) |
| 88 | inversive plane M(4) | 3 | — | 17 | — | — | 4914 | 0,1 | **1** | `research/experiments/finite-field-kyouen-20261120/output/inv_grundy_q34.json` entry q=4 (points 17, safe_sets 4914, max_grundy 1) |
| 89 | 2x9 lattice, q=4 | 3 | 4 | 18 | — | 356 | 11130 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=9,q=4] (vertices, safe_sets, maximum_grundy) |
| 90 | 2x9 lattice, q=5 | 4 | 5 | 18 | — | 252 | 65536 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=9,q=5] (vertices, safe_sets, maximum_grundy) |
| 91 | 2x9 lattice, q=6 | 5 | 6 | 18 | — | 168 | 145924 | 0,1 | **1** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=2,m=9,q=6] (vertices, safe_sets, maximum_grundy) |
| 92 | 3x6 lattice, q=4 | 3 | 4 | 18 | — | 212 | 16992 | 0,1,2,3,4,5,6 | **6** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=6,q=4] (vertices, safe_sets, maximum_grundy) |
| 93 | 3x6 lattice, q=5 | 4 | 5 | 18 | — | 54 | 126508 | 0,1,2,3,4,5,6,7,8 | **8** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=6,q=5] (vertices, safe_sets, maximum_grundy) |
| 94 | 3x6 lattice, q=6 | 5 | 6 | 18 | — | 9 | 231312 | 0,1,2,3,4,5,6,7,8 | **8** | `research/experiments/fixed-width/output/q_point_fixed_width.json` cases[w=3,m=6,q=6] (vertices, safe_sets, maximum_grundy) |
| 95 | PG(2,4) | 2 | — | 21 | 21 | — | 5048 | 0,1 | **1** | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` game PG2(4)_s2 |
| 96 | PG(2,4) | 3 | — | 21 | 21 | — | 180058 | 0,1 | **1** | `research/knowledge/items/K1355-pg2q4-s3-complete-spectrum.md` line 3 scope: 180,058 positions; table lines 39-50 |
| 97 | PG(2,4) | 4 | — | 21 | 21 | — | 1234016 | 0,1,2,3 | **3** | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` game PG2(4)_s4 |
| 98 | W_22 = S(3,6,22) | 3 | — | 22 | 77 | — | 18162 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w22.txt` GRUNDY lines (line 13) |
| 99 | W_22 = S(3,6,22) | 4 | — | 22 | 77 | — | 311543 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w22_s4.txt` GRUNDY lines (line 16) |
| 100 | W_22 = S(3,6,22) | 5 | — | 22 | 77 | — | 2168521 | 0,1,2,3 | **3** | `research/experiments/s-parameter-kyouen-20261125/output/stats_w22_s5.txt` GRUNDY lines (line 21) |
| 101 | W_23 = S(4,7,23) | 3 | — | 23 | 253 | — | 2048 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w23.txt` GRUNDY lines (line 9) |
| 102 | W_23 = S(4,7,23) | 5 | — | 23 | 253 | — | 727928 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w23_s5.txt` GRUNDY lines (line 17) |
| 103 | W_23 = S(4,7,23) | 6 | — | 23 | 253 | — | 4211048 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w23_s6.txt` GRUNDY lines (line 22) |
| 104 | W_24 = S(5,8,24) | 1 | — | 24 | 759 | — | 25 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s1.txt` GRUNDY lines (line 7) |
| 105 | W_24 = S(5,8,24) | 2 | — | 24 | 759 | — | 301 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s2.txt` GRUNDY lines (line 8) |
| 106 | W_24 = S(5,8,24) | 3 | — | 24 | 759 | — | 2325 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s3.txt` GRUNDY lines (line 9) |
| 107 | W_24 = S(5,8,24) | 4 | — | 24 | 759 | — | 12951 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s4.txt` GRUNDY lines (line 10) |
| 108 | W_24 = S(5,8,24) | 5 | — | 24 | 759 | — | 168799 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s5.txt` GRUNDY lines (line 12) |
| 109 | W_24 = S(5,8,24) | 6 | — | 24 | 759 | — | 1937867 | 0,1 | **1** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s6.txt` GRUNDY lines (line 18) |
| 110 | W_24 = S(5,8,24) | 7 | — | 24 | 759 | — | 7932035 | 0,1,2 | **2** | `research/experiments/design-kyouen-witt-20261125/output/grundy_w24_s7.txt` GRUNDY lines (line 19) |
| 111 | W_24 = S(5,8,24) | 8 | — | 24 | 759 | — | 16777216 | 0,1 | **1** | `research/knowledge/items/K1293-design-kyouen-witt.md` line 124: s=8, 16,777,216 safe sets (= 2^24), max Grundy 1 |
| 112 | AG(2,5) lines+circles | 3 | — | 25 | 155 | — | 29226 | 0,1,2 | **2** | `research/experiments/finite-field-kyouen-20261120/output/ag2_grundy.json` entry q=5 (points 25, blocks 155) |
| 113 | AG(2,5) | 2 | — | 25 | 30 | — | 16426 | 0,1,2 | **2** | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` game AG2(5)_s2 |
| 114 | AG(2,5) | 3 | — | 25 | 30 | — | 1365826 | 0,1,2,3,4 | **4** | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` game AG2(5)_s3 |
| 115 | AG(2,5) | 4 | — | 25 | 30 | — | 16249926 | 0,1,2,3 | **3** | `research/experiments/ag2q5-s4-20261128/output/gsize_ag2q5_s4.txt` GRUNDY lines (line 22) |
| 116 | 5x5 lattice, q=4 | 3 | 4 | 25 | — | — | 151394 | 0,1,2,3,4,5,6 | **6** | `research/experiments/original-claims/output/ceil_n5.json` max_g (top-level), K_global 9 |
| 117 | inversive plane M(5) | 3 | — | 26 | — | — | 47152 | 0,1,2 | **2** | `research/experiments/finite-field-kyouen-20261120/output/grundy_q5_recheck.txt` GRUNDY lines (line 12) |
| 118 | PG(2,5) | 2 | — | 31 | 31 | — | 41572 | 0,1 | **1** | `research/experiments/s-parameter-kyouen-20261125/output/grundy_general.json` game PG2(5)_s2 |
| 119 | PG(2,5) | 3 | — | 31 | 31 | — | 7906892 | 0,1,2,3,4 | **4** | `research/experiments/s-parameter-kyouen-20261125/output/grundy_pg2q5_s3.txt` GRUNDY lines (line 17) |
| 120 | 6x6 lattice, q=4 | 3 | 4 | 36 | — | — | 5081289 | 0,1,2,3,4,5,6,7,8 | **8** | `research/experiments/structural-discovery/output/cycle5-grundy-n6-cap14.json` max_g / nimbers_seen |
| 121 | AG(2,7) lines+circles | 3 | — | 49 | 350 | — | 2276002 | 0,1,2 | **2** | `research/experiments/finite-field-kyouen-20261120/output/grundy_ag_q7.txt` GRUNDY lines (line 12) |
| 122 | AG(2,7) | 2 | — | 49 | 56 | — | 1108724 | 0,1,2 | **2** | `research/experiments/s-parameter-kyouen-20261125/output/stats_ag2q7_s2.txt` GRUNDY lines (line 14) |
| 123 | 7x7 lattice, q=4 | 3 | 4 | 49 | — | — | 179810350 | 0,1,2,3,4,5,6,7,8,9,10 | **10** | `research/knowledge/items/K0042-n7-grundy-saturation-layer.md` line 26: max-Grundy column [0,1,5,7,10,9,8,7,6,5,4,3,2,1,0] |
| 124 | inversive plane M(7) | 3 | — | 50 | — | — | 2551236 | 0,1,2 | **2** | `research/experiments/finite-field-kyouen-20261120/output/grundy_q7.txt` GRUNDY lines (line 12) |
| 125 | PG(2,7) | 2 | — | 57 | 57 | — | 2446460 | 0,1 | **1** | `research/experiments/pg2q7-cap-game-20261125/output/grundy_pg2q7_s2.txt` GRUNDY 0/1 (line 14) |
| 126 | AG(2,8) lines+circles | 3 | — | 64 | 548 | — | 10892513 | 0,1,2 | **2** | `research/experiments/finite-field-kyouen-20261120/output/grundy_ag_q8.txt` GRUNDY lines (line 14) |
| 127 | AG(2,8) | 2 | — | 64 | 72 | — | 9136801 | 0,1 | **1** | `research/experiments/pg2q8-cap-game-20261125/output/census_ag2q8.txt` SIZE lines: maximal sizes 6, 8, 10 (all even) |
| 128 | 8x8 lattice, q=4 | 3 | 4 | 64 | — | — | 6700711937 | 0,1,2,3,4,5,6,7,8,9,10,11 | **11** | `research/knowledge/items/K0183-saturation-missing-nimber-contiguity-open.md` line 78: M_8(k)=[0,3,4,6,11,10,...] (max 11 at k=4) |
| 129 | inversive plane M(8) | 3 | — | 65 | — | — | 15665794 | 0,1,2 | **2** | `research/experiments/finite-field-kyouen-20261120/output/grundy_q8.txt` GRUNDY lines (line 13) |
| 130 | Suzuki-Tits inversive plane, order 8 | 3 | — | 65 | 520 | — | 15694914 | 0,1,2,3 | **3** | `research/experiments/finite-field-kyouen-20261120/output/grundy_tits_q8.txt` GRUNDY lines (line 13) |
| 131 | PG(2,8) | 2 | — | 73 | 73 | — | 19550350 | 0,1 | **1** | `research/experiments/pg2q8-cap-game-20261125/output/census_pg2q8.txt` SIZE lines: maximal sizes 6 (2,060,352) and 10 (32,704), both even |
| 132 | AG(2,9) lines+circles | 3 | — | 81 | 819 | — | 76540114 | 0,1,2,3,4,5 | **5** | `research/experiments/finite-field-kyouen-20261120/output/grundy_ag_q9.txt` GRUNDY lines (line 15) |
| 133 | AG(2,9) | 2 | — | 81 | 90 | — | 63277282 | 0,1,2,3 | **3** | `research/experiments/ag2q9-cap-game-20261128/output/ag2q9_spectrum.json` sizes.5.N_g = {1: 7861536, 3: 466560}; max 3; positions = sum of sizes.*.N |
| 134 | inversive plane M(9) | 3 | — | 82 | — | — | 88504364 | 0,1,2,3 | **3** | `research/experiments/finite-field-kyouen-20261120/output/grundy_q9.txt` GRUNDY lines (line 26) |
| 135 | PG(2,9) | 2 | — | 91 | 91 | — | 128917712 | 0,1,2 | **2** | `research/knowledge/items/K1352-pg2q9-complete-size-classification.md` lines 36-48 (k=6 is 0/2, all other layers 0/1) |
| 136 | AG(2,11) | 2 | — | 121 | 132 | — | — | — | **3** | `research/experiments/ag2q13-childprofile-determinacy-20261128/out/cq11.json` max_g = 3 |
| 137 | AG(2,13) | 2 | — | 169 | 182 | — | — | — | **5** | `research/experiments/ag2q13-childprofile-determinacy-20261128/out/cq13.json` max_g = 5 |

## 4. Independent re-computation of the decisive boards

`verify_small_boards.py` in this directory rebuilds the boards from scratch (exact integer/rational collinearity and concyclicity predicates, Fano/PG/AG subspace constructions, K6 perfect matchings for the doily) and recomputes the complete Grundy spectrum of every lattice board up to 3x6 and of every point-line board that decides an answer. All of them reproduce both the recorded number of safe positions and the recorded maximum:

| board | points | forbidden sets | safe positions | max G (recomputed) | recorded | verdict |
|---|---:|---:|---:|---:|---:|---|
| 1x1  q=4 | 1 | 0 | 2 | 1 | 1 | PASS |
| 2x2  q=4 | 4 | 1 | 15 | 1 | 1 | PASS |
| 2x3  q=4 | 6 | 3 | 54 | 1 | 1 | PASS |
| 2x4  q=4 | 8 | 10 | 169 | 2 | 2 | PASS |
| 2x5  q=4 | 10 | 26 | 470 | 3 | 3 | PASS |
| 3x3  q=4 | 9 | 14 | 298 | 1 | 1 | PASS |
| 1x5  q=4 | 5 | 5 | 26 | 1 | 1 | PASS |
| 2x6  q=4 | 12 | 59 | 1167 | 3 | 3 | PASS |
| 3x4  q=4 | 12 | 57 | 1199 | 3 | 3 | PASS |
| 3x4  q=5 | 12 | 12 | 3308 | 3 | 3 | PASS |
| 3x4  q=6 | 12 | 2 | 3972 | 3 | 3 | PASS |
| 2x7  q=4 | 14 | 117 | 2674 | 3 | 3 | PASS |
| 3x5  q=4 | 15 | 118 | 4672 | 5 | 5 | PASS |
| 3x5  q=5 | 15 | 27 | 21125 | 7 | 7 | PASS |
| 3x5  q=6 | 15 | 4 | 30866 | 5 | 5 | PASS |
| 3x6  q=4 | 18 | 212 | 16992 | 6 | 6 | PASS |
| 3x6  q=5 | 18 | 54 | 126508 | 8 | 8 | PASS |
| 3x6  q=6 | 18 | 9 | 231312 | 8 | 8 | PASS |
| 3x3 rook (rows+columns) s=1 | 9 | 18 | 34 | 1 | 1 | PASS |
| 3x3 rook (rows+columns) s=2 | 9 | 6 | 265 | 3 | 3 | PASS |
| PG(2,2) s=1 | 7 | 21 | 8 | 1 | 1 | PASS |
| PG(2,2) s=2 | 7 | 7 | 64 | 1 | 1 | PASS |
| AG(2,3) s=1 | 9 | 36 | 10 | 1 | 1 | PASS |
| AG(2,3) s=2 | 9 | 12 | 172 | 1 | 1 | PASS |
| PG(2,3) s=2 | 13 | 52 | 560 | 1 | 1 | PASS |
| PG(2,3) s=3 | 13 | 13 | 4330 | 1 | 1 | PASS |
| doily GQ(2,2) s=1 | 15 | 45 | 192 | 1 | 1 | PASS |
| doily GQ(2,2) s=2 | 15 | 15 | 7945 | 3 | 3 | PASS |
| AG(3,2)/S(3,4,8) s=3 | 8 | 14 | 149 | 1 | 1 | PASS |

All 29 boards PASS (`all_pass = True`), see `verify_small_boards.json`.

## 5. Coverage / gaps — boards that exist in the repo but whose maximum is NOT recorded

- **9x9 lattice (q=4), 81 points** — exists: research/experiments/original-claims (n=9 board is solved for winner/K_9=18 but no full Grundy spectrum); not recorded because: full Grundy spectrum not computed (2^81 state space)
- **10x10 lattice (q=4), 100 points** — exists: results/10x10/* (search/loss experiments only); not recorded because: no Grundy spectrum or maximum
- **PG(2,11), PG(2,13), ... (q >= 11), any s** — exists: no PG(2,q) board file for q >= 11 in the repo (the q=11/13 board files are AG(2,q) blocks, not PG); not recorded because: no Grundy computation anywhere
- **PG(2,q) s=1 for q=3,4,5 (partial spread game), 13/21/31 points** — exists: board_pg2q3.txt, board_pg2q4.txt, board_pg2q5.txt; not recorded because: s=1 was only computed for PG(2,2), AG(2,3) and the doily
- **AG(2,q) s=1 for q=4,5; AG(2,11)/AG(2,13) s>=3** — exists: board_ag2q4.txt, board_ag2q5.txt; not recorded because: not computed
- **AG(2,9) s=3 and s=4, 81 points** — exists: board_ag2q9.txt; not recorded because: only s=2 was computed
- **PG(2,7) s=3/s=4, 57 points** — exists: board_pg2q7.txt (PG board published with s=2 stats); not recorded because: not computed
- **W_22 s=1, s=2; W_23 s=1,2,4; W_11 s=1,2** — exists: board_w22.txt, board_w23.txt, board_w11.txt; not recorded because: only s>=3 (and the s listed above) were computed
- **AG(3,2) s=4, AG(4,2) s=4 (vacuous games)** — exists: board_ag32.txt, board_ag42.txt; not recorded because: not recorded, but the game is trivial (all subsets safe -> max 1) for s >= block size
- **PG(2,2) s>=3, PG(2,3) s>=5, AG(2,3) s>=4 (vacuous games)** — exists: the boards above; not recorded because: not recorded; trivial by parity (max 1)
- **inversive plane M(q) for q >= 10** — exists: finite-field-kyouen-20261120 (arc counts only); not recorded because: 88M positions at q=9 already; q>=10 out of reach
- **2x2x3 ... 2x2xm coplanar prisms (12+ points)** — exists: coplanar-prism-2x2xm-20261024; not recorded because: parity law max 1 for m>=3 (proved); m=2 is the 2x2x2 row above
- **3x3x3 cube (27 points) and other 3D coplanar boards** — exists: cube/prism experiments; not recorded because: empty-board Grundy is recorded (e.g. 2 for 3x3x3) but not the maximum over all positions in one table
- **abstract residual hypergraph / graph games (NOT point-line boards)** — exists: K0437, K0482, K0686 and the minimum-vertex experiments; converse_test.json contains 300 random small hypergraph games; not recorded because: these are not Kyouen boards, but they are recorded data: a 4-vertex graph reaches Grundy 3 (K0437), a 5-vertex tree reaches 3 (K0482), a 7-point pure-triple family reaches 3 (K0686), and converse_test.json has a 6-vertex 3-edge hypergraph with Grundy 3. So the 9-point answer is only valid inside the geometric point-line board family.

### 5.1 Boards that *are* recorded but were missing from K1462's catalogue

K1462 compares only 4 boards (PG(2,2), 3x3 rook, AG(2,3), doily). The repo also records maxima for these boards with at most 15 points, all of which the catalogue omits and none of which changes the answer:

- 1 point: `1x1 lattice` (q=4,5,6) — max 1.
- 2, 3 points: `1x2`, `1x3`, `2x1`, `3x1` lattices — max 1.
- 4 points: `1x4`, `2x2` lattices (q=4,5,6), `AG(2,2) s=2` — max 1.
- 5 points: `1x5` lattices — max 1.
- 6 points: `1x6`, `2x3`, `3x2` lattices — max 1.
- 7 points: `1x7` lattices (q=5,6) — max 1.
- 8 points: `1x8` (q=6) max 1; **`2x4` (q=4) max 2**; `AG(3,2) s=3` max 1; `2x2x2` coplanar cube max 2.
- 9 points: `3x3` (q=4,5,6) max 1; `AG(2,3)` s=1,2,3 max 1; `AG(2,3)` lines+circles max 1; **`3x3 rook` s=2 max 3**.
- 10 points: `2x5` (q=4) max 3, (q=5,6) max 1; `inversive M(3)` max 1.
- 11 points: `W_11` s=3,4 — max 1.
- 12 points: `2x6`, `3x4` (q=4,5,6) — max 3; `W_12` s=3,4,5 — max 1.
- 13 points: `PG(2,3)` s=2,3,4 — max 1.
- 14 points: `2x7` (q=4) max 3, (q=5,6) max 1.
- 15 points: **`3x5` q=5 max 7** (q=4 and q=6 max 5); `doily s=1` max 1, `doily s=2` max 3.

## 6. Can the claim be falsified?

Inside the geometric family the claim is a finite statement about boards with at most 8 points, and every such board in the repo is either recorded or trivially decidable:

- 1,2,3,4,5,6,7 points: all recorded maxima are 1 (lattices, PG(2,2), AG(2,2), and the s>=block-size cases).
- 8 points: only four distinct boards exist in the data — `1x8` (max 1), `2x4` (max 2), `AG(3,2)` (max 1), `2x2x2` cube (max 2). `2x4` is recomputed here from scratch and gives max 2, so there is no 8-point board with Grundy 3.

Outside the geometric family the claim is **false as a repo-wide statement**: the repo also records Grundy 3 on much smaller abstract games (a 4-vertex graph in K0437, a 5-vertex tree in K0482, 6/7-point hypergraph families in K0686, and a 6-vertex 3-edge hypergraph in `converse_test.json`). Those are not point-line Kyouen boards, and the repo itself flags their geometric realisation as unconfirmed, so they are listed here only so that the scope of the 9-point claim is explicit.

## 7. Reproduce

```sh
cd research/experiments/gq22-spread-blocking-20261201/independent_scan
python verify_small_boards.py   # independent recomputation of the 29 decisive boards (~15 s)
python build_scan.py            # rebuilds scan.json and this report from existing data
```

`scan.json` carries the same 137 rows plus the 14 gap entries in machine-readable form (`answers`, `rows`, `gaps`).

