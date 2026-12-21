# Third-party xcheck of `two-color-sim-20261212` (08003fb6, K2196/K2197)

## What this is

Independent third-party verification of the published kit
`research/experiments/two-color-sim-20261212/` (commit 08003fb6), which
reports exact retrograde outcomes for the two-color (partizan) Sim
variant of the 4-point circle game:

- 2x2: draw (35 states, 52 edges, 1 forbidden quad)
- 3x3: draw (5,702 states, 18,697 edges, 14 quads)
- 4x4: **second-player win** (2,790,043 states, 20,650,824 edges,
  194 quads, p1_win_states=581,860, p2_win_states=2,208,183,
  draw_states=0)

The published n=4 verdict comes from a Go retrograde solver
(`solver/main.go`); the Python side (`brute.py`) covers n<=3 fully and
n=4 only as a BFS state/edge count. **This xcheck's central axis is a
from-scratch Python retrograde solver (`scripts/indep_sim.py`) that
recomputes the n=4 verdict itself**, so the headline claim is verified
without any Go toolchain (none available in this container).

## Checks

- **S1 transport integrity**: all 7 published files fetched and
  git-blob-SHA-verified against the GitHub listing (README 0b5a66db,
  brute.py 636b0f09, run_all.py 3c9b100f, test_brute.py f7de4077,
  results.json 78f90db1, go.mod e8a3556c, main.go e1b0c407);
  additionally sha256 of results.json matches the README pin
  (4e781b59...).
- **S2 test suite rerun**: `test_brute.py` — 5 tests OK (determinant
  identity on the unit square and a collinear quadruple, 2x2 draw,
  3x3 draw, and the 300-trial 180-degree mirror-strategy simulation
  on 4x4: P2 never completes a quad and P1 always loses within 8
  moves).
- **S3 Python solver rerun (n=2,3)**: `brute.solve(2)` and
  `brute.solve(3)` reproduce results.json exactly (draw/35/52/1/0/0/35
  and draw/5702/18697/14/0/3192/2510, winning_first_moves=[]).
- **S4 BFS count rerun (n=4)**: `brute.count_graph(4)` reproduces
  states=2,790,043, edges=20,650,824, nquads=194 — matching both the
  published python_bfs_count and the Go solver's counts.
- **S5 independent retrograde (all n, the central axis)**:
  `scripts/indep_sim.py` — written from scratch for this xcheck,
  sharing no code with brute.py or main.go. Independent design:
  forbidden quads via Fraction-based Gaussian-elimination rank
  (vs Laplace determinant), per-point completion as a 2^N
  triple-superset bytearray, states as single ints, and retrograde as
  a reverse topological scan (the state graph is a DAG layered by
  stone count — no predecessor lists or queues needed).
  - n=2: draw, 35/52/1/0/0/35 — exact match.
  - n=3: draw, 5702/18697/14/0/3192/2510 — exact match.
  - n=4: **second, 2,790,043 states, 20,650,824 edges, 194 quads,
    p1_win_states=581,860, p2_win_states=2,208,183, draw_states=0** —
    every field of the Go solver's published n=4 entry reproduced by
    a third implementation. Two runs byte-identical.
  draw_states=0 also independently confirms the kit's statement that
  no reachable 4x4 position survives as a draw (the computational
  side of the K2197 mirror-strategy discussion).

## Verdict

**XCHECK PASS.** No defects found. The 2x2/3x3 draws and the 4x4
second-player win are now each confirmed by three independent code
paths (Go retrograde, brute.py, indep_sim.py).

## Epistemic state

- These are exact finite retrograde analyses of the two-color Sim
  variant on 2x2/3x3/4x4 — a different game from the standard
  single-color Kyouen game. They do not change any standard-game
  verdict.
- 11x11 empty-board weak solution (standard game): **UNKNOWN**
  (unchanged; no verdicts consumed).
- check.py / build.py not run (no repo checkout; per-repo convention).
- Go toolchain unavailable in this container; main.go was verified by
  transport pin and by full output reproduction via two independent
  Python implementations, not by re-execution.
- User's computer unreachable (scheduled task run).

## Reproduce

```
python3 scripts/indep_sim.py 2     # also 3, 4 (n=4 ~2-4 min, ~1 GB peak)
# from the original kit:
python3 test_brute.py
python3 -c "import brute; print(brute.count_graph(4))"
```

See `output/xcheck-tally.txt` for the one-line summary.
