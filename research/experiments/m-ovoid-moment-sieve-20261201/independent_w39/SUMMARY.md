# W(3,9) 3-ovoid search — independent run (`independent_w39`)

## Board

- W(3,9) = GQ(9,9) over GF(9) = GF(3)[t]/(t^2+1) (t^2 = -1 = 2, irreducible: no root in GF(3)).
- Points: 820 (one-dimensional subspaces of F_9^4); form B(x,y) = x0 y1 - x1 y0 + x2 y3 - x3 y2.
- Lines: 820 totally isotropic 2-spaces, 10 points each, 10 lines through each point.
- Collinear pairs: 36900 = 820*45, no pair on two lines; every line verified totally isotropic; incidence graph connected.
- Independent rebuild (separate pair-representation of GF(9), star-at-a-point line construction) reproduces `board.txt` exactly.

## Search

- C tabu search: z = 2x-1 in {+1,-1}^820, penalty F = sum_L (sum_{p in L} z_p - tau)^2,
  tau = 2m-(q+1) = 2m-10; incremental line sums, gain-based best move, tabu tenure 8..24,
  aspiration, random kick on stagnation, density-matched random start.
- F = 4 * sum_L (k_L - m)^2, so F = 0 exactly for an m-ovoid; F is always a multiple of 4.
- Incremental F and the auxiliary sums were cross-checked against brute-force recomputation in a `-DVERIFY` build.

## Controls

- **m = 5 (hemisystem value (q+1)/2, tau = 0): SUCCESS.** 8/8 seeds reached F=0, in 83643, 142767, 532360, 444912, 55606, 251571, 183019, 208965 steps. The resulting 5-ovoid was independently
  rebuilt and verified: every one of the 820 lines meets it in 5 points; plane histogram {41: 410, 50: 410}, as predicted.
- **m = 4 (even m, tau = -2): SUCCESS.** 8/8 seeds reached F=0, in 1345344, 706784, 1494285, 3337411, 1750394, 831435, 1768854, 2167111 steps. This exercises the tau != 0 code path.
- m = 2: 56 runs (32 x 3M, 8 x 5M, 16 x 8M steps) did not reach F=0; best penalty 240. 2-ovoids are known to exist for odd q (BLP), so this is a heuristic limitation of the plain tabu search, not evidence of non-existence.
- m = 1: 8 runs all floor at F = 576 (no ovoid in W(3,9)).

## m = 3 run

- 128 seeds x 6,000,000 steps = 768,000,000 tabu steps (sum of per-seed CPU 4758 s, wall 332 s on 16 processes).
- Total compute for the whole study (board, controls, tuning, main run, verification) ~540 s wall-clock, under the 10-minute timebox.
- Seeds reaching F = 0: **0**. Best penalty: **F = 80** (seed 37).
- Penalty distribution (best F per seed): 80: 6, 88: 1, 136: 4, 144: 30, 152: 25, 160: 61, 208: 1.
- Step budget used per seed: min 6000000, median 6000000, max 6000000.

## Best near-miss

- F = 80, size |S| = 248, wrong lines = 20 (k histogram: 3: 800, 4: 20).
- Wrong-line k values: 4: 20.
- Concurrent (all wrong lines through a common point): **False**; common points [].
- Max wrong lines through one point: 10 (points [130, 519]).
- Pencil centres (points all of whose 10 lines are wrong): [130, 519]; their pencils cover exactly the wrong lines: True.
- Unit-flip landscape at the best configuration: min delta F = 24, improving flips = 0 (strict local minimum: True).
- Pairwise intersection sizes among wrong lines: 0: 90, 1: 100.

## Interpretation

- No 3-ovoid of W(3,9) was found in 128 seeds / 768,000,000 tabu steps.
- The floor is remarkably stable: the best value F = 80 was reached by 6 seeds, and the three
  best distinct near-misses (seeds 37, 44, 99) all have the same shape: |S| = 248 = 246+2, 800 lines with
  exactly 3 points, 20 overfull lines with exactly 4 points, and the 20 overfull lines are exactly the
  union of the two pencils through two non-collinear points outside S (each such point has all 10 of its lines overfull).
- The best configuration is a strict local minimum of F under all 820 single-point flips (min delta = +24).
- This is a finite-search data point only; it is consistent with the Bamberg–Law–Penttila conjecture
  (no 3-ovoids of W(3,q) for q > 5) but is not a proof. Caveat: the plain tabu search also failed to
  find the known 2-ovoids of W(3,9) in 56 runs, so it is not exhaustive; m=4 and m=5 controls show that
  exact m-ovoids are reachable when they exist.

## Files and reproduction

- `board_build.py` — builds and verifies the board, writes `board.txt` + `board_meta.json`.
- `search.c` — tabu search (`gcc -O3 -march=native -o search.exe search.c`); tuning via env vars.
- `runner.py` / `jobs_m3.json` — runs the 128 m=3 seeds (16 processes x 8 seeds x 6M steps).
- `verify_ovoid.py` — independent GF(9) rebuild and ovoid/plane-histogram verification (`python verify_ovoid.py sol.txt m`).
- `analyze.py <wall_seconds>` — aggregates `m3_p*.log/bin`, writes `result.json` + this file.
- `inspect_best.py` — detailed delta-landscape check of the best configuration.
- `bench_m2.*`, `dbg_m2.*` — early debugging artifacts (an incremental-delta bug was found this way;
  the `-DVERIFY` build rechecks the incremental F against brute force every step).
- Raw data: `m3_p00..15.log`, `m3_p00..15.bin`, control logs `ctl_*`, `tune_m2_*`.
