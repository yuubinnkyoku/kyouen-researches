# W(3,7) = GQ(7,7): explicit 2-ovoid (m=2) and 6-ovoid (m=6)

**Result: SUCCESS.** A 100-point set meeting all 400 lines in exactly 2 points was
found by randomised tabu search and verified exactly; its complement is a 300-point
6-ovoid (every line exactly 6 points).

Directory: `research/experiments/w35-2ovoid-class-20261201/independent_w37_m2/`

| item | value |
|---|---|
| points / lines | 400 / 400 |
| points per line / lines per point | 8 / 8 |
| collinear pairs | 11200 = 400*28 |
| seeds tried (m=2) | 128 |
| seeds solved (m=2) | 93 |
| steps to solve (min / median / max) | 702 / 105641 / 299549 |
| best penalty on unsolved m=2 seeds | 56 |
| verified m=2 solutions | 93 (93 pairwise distinct sets) |
| size of S / line histogram | 100 / {'2': 400} |
| lines inside S | 0 |
| induced collinearity degrees | {'8': 100} |
| hyperplane identity m=2 | sum_planes |S n pi| = 5700 = 5700 = 100*57 |
| plane histogram m=2 | p in S: {'9': 100} (100 planes, each 9 = 1+8*1); p not in S: {'16': 300} (300 planes, each 16 = 2*8) |
| hyperplane identity m=6 | 17100 = 17100 = 300*57 |
| plane histogram m=6 | p in S: {'41': 300}; p not in S: {'48': 100} |
| m=6 via complement | size 300, histogram {'6': 400}, lines inside 0 |
| m=6 tabu seeds solved | 31 / 48 |
| m=4 sanity control | 8 / 8 seeds, histogram {'4': 400} |
| total campaign wall clock | 28.87 s |

## Board

Points are the 400 one-dimensional subspaces of F_7^4, normalised so the first non-zero
coordinate is 1 and sorted lexicographically (index = position in that list). Lines are the
400 totally isotropic 2-spaces for `B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 (mod 7)`.
Independently re-verified: 400 points, 400 lines, every line has 8 points, every point is on
8 lines, every point pair lies on at most one line (11200 collinear pairs).

## Method

Write `z = 2x - 1` in `{+1,-1}^400`. Then `sum_{p in L} x_p = m` for all lines is equivalent to
`sum_{p in L} z_p = 2m - 8` (target `-4` for m=2, `+4` for m=6). The penalty is

```
F(z) = sum_L (s_L - target)^2 ,   s_L = sum_{p in L} z_p ,   F = 0  <=>  m-ovoid.
```
Tabu search in C (gcc -O2): unit flips, line sums updated incrementally, gain-based best
move with `g_p = 4*(8 - z_p * sum_{L in PL[p]} (s_L - target))`, tabu tenure 6..24,
aspiration when a move beats the incumbent, random 3..8-point kick after 3000 stagnant
steps, density-matched random start (exactly 50m entries +1). Plain tabu sufficed for
m=2, so the weighted (breakout) variant was not needed.

Sanity control: the same binary with m=4 (target 0, the known hemisystem of W(3,7))
solved 8 of 8 seeds in <= 4129 steps, reproducing the earlier
m=4 result, which validates the board data, the gains and the verifier.

## The 2-ovoid

Found on seed 1 after 137248 tabu steps; all 93 tabu solutions were re-verified.
Sorted point indices:

```
8 11 16 17 19 30 31 45 50 60 62 64 67 68 70 74 75 81 85 87 91 100 103 104 105 108 110 113 114 117 119 122 128 129 134 135 137 142 144 150 151 155 159 169 185 187 191 192 194 202 206 210 212 216 229 230 233 236 237 239 240 241 242 246 248 249 253 255 262 265 267 272 276 277 279 306 308 309 322 324 326 327 328 331 335 337 341 342 345 347 349 351 354 362 373 374 379 389 391 394
```

Structural readout: 100 points, every one of the 400 lines contains exactly 2 of them, no
line is contained in S, and the induced collinearity graph is 8-regular (degree 8 on all
100 points, 400 induced collinear pairs = 400 lines x 1 pair).

All 93 solutions produced by the campaign are pairwise distinct (pairwise
intersections range from 8 to 48); no two of them are complementary.

## Verification performed

- **Independent rebuild.** `verify_ovoid.py` rebuilds the 400 points and the 400 totally
  isotropic 2-spaces from the bilinear form by its own code path (it never imports
  `board.py` nor the C data). Both boards agree point-by-point and line-by-line.
- **Line condition.** All 400 line sums recomputed: histogram `{2: 400}`; `|S| = 100 = 50m`
  (double counting `m*400 = 8*|S|`).
- **Hyperplane identity.** With `pi = p^perp` the 400 planes of PG(3,7),
  `sum_pi |S n pi| = 5700 = 100*57`, split as
  `100*9 + 300*16`: the 100 planes `p^perp`, `p in S`, contain 9 points of S
  (p itself plus 1 more on each of the 8 lines through p), the other 300 planes contain
  16 = 2*8 (2 on each of the 8 lines through p, with p not in S).
- **No line inside S.** 0 lines are fully contained in S.
- **Induced collinearity.** Every point of S has exactly 8 neighbours in S (degree
  distribution `{'8': 100}`), as forced by `(q+1)(m-1) = 8`.
- **m=6 complement.** 300 points, histogram `{6: 400}`; the same hyperplane split gives
  `300*41 + 100*48 = 17100 = 300*57` (41 = 1+8*5, 48 = 6*8).

## The 6-ovoid

Complement of the 2-ovoid: 300 points, every line exactly 6, no line inside S;
independently produced by tabu too (31/48 seeds solved).

## Files

| file | content |
|---|---|
| `board.py` | builds and verifies the board, writes `board.json` |
| `gen_c.py` | emits `board_data.h` (LINE, PL arrays) |
| `search.c` / `search.exe` | tabu search (`search.exe <m> <seed0> <nseeds> <max_steps> <weighted> <outdir>`) |
| `runner.py` | parallel seed campaign driver -> `runs_*.json`, `logs/` |
| `verify_ovoid.py` | independent board rebuild + candidate verifier |
| `finalize.py` | verifies all candidates, writes `result.json` and this file |
| `extra_checks.py`, `extra_checks.json` | third-path cross-checks (board agreement, plane identity, distinctness) |
| `runs_m2_plain.json`, `runs_m6_plain.json`, `runs_m4_sanity.json` | per-seed records |
| `sols/` | 0/1 vectors of every tabu-found solution (one flag per point index) |

## Honest caveats

- The search is randomised: success is empirical (93/128 seeds for m=2). Nothing is claimed
  about the total number of 2-ovoids of W(3,7).
- `found_m2`/`found_m6` record finite computational objects: the claims are exactly checked
  for the displayed sets, not a classification.
- Pilot runs of seeds 1,4,5 (m=2) and 1,2,3 (m=4) were also left as `sol_m*_seed*.txt` in
  this directory root; the campaign outputs live in `sols/`.
