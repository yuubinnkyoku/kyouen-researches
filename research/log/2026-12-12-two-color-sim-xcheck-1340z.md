# 2026-12-12 13:40Z: two-color-sim kit third-party xcheck (08003fb6, K2196/K2197) — PASS

## Scope

Independent third-party verification of
`research/experiments/two-color-sim-20261212/` (commit 08003fb6):
exact retrograde outcomes for the two-color (partizan) Sim variant —
2x2 draw, 3x3 draw, 4x4 second-player win (2,790,043 states,
draw_states=0), plus the K2197 mirror-strategy discussion.

## Checks and results

- **S1 transport**: 7/7 files git-blob-SHA-verified against the
  GitHub listing; results.json sha256 matches the README pin
  (4e781b59...).
- **S2 test suite rerun**: 5 tests OK, including the 300-trial
  180-degree mirror-strategy simulation (P2 never completes a quad;
  P1 always loses within 8 moves).
- **S3 brute.solve(2)/(3) rerun**: exact match to results.json.
- **S4 brute.count_graph(4) rerun**: states=2,790,043,
  edges=20,650,824, nquads=194 — exact match.
- **S5 independent retrograde (central axis)**: from-scratch
  `indep_sim.py` (Fraction-based rank test for forbidden quads,
  2^N triple-superset completion tables, int-encoded states, reverse
  topological scan over the stone-count-layered DAG — zero code
  shared with brute.py / main.go):
  - n=2 draw 35/52/1/0/0/35, n=3 draw 5702/18697/14/0/3192/2510 —
    exact matches.
  - n=4: **second, 2,790,043 states, 20,650,824 edges, 194 quads,
    p1_win_states=581,860, p2_win_states=2,208,183, draw_states=0** —
    every field of the Go solver's published n=4 entry reproduced by a
    third implementation, without any Go toolchain. Two runs
    byte-identical. draw_states=0 independently confirms that no
    reachable 4x4 position survives as a draw.

**Verdict: XCHECK PASS, zero defects.** Each board outcome now has
three independent confirming code paths (Go retrograde, brute.py,
indep_sim.py).

## Published

- `research/experiments/two-color-sim-20261212-thirdparty-xcheck-1340z-20261212/`
  (11 files: README, MANIFEST-sha256, scripts/indep_sim.py, 8 outputs)
  + this log.

## Epistemic state

- Two-color Sim is a different game from the standard single-color
  Kyouen game; these results change no standard-game verdict.
- 11x11 empty board (standard game): **UNKNOWN**. No verdicts consumed.
- check.py / build.py not run (no repo checkout, disclosed).
- Go toolchain unavailable here; main.go verified by transport pin and
  full output reproduction via two independent Python implementations.
- User's computer unreachable (scheduled task run).
- The (8,14)@24 colfull6 sym long job (PID 454) still running;
  collection deferred to the next session (~15:46Z deadline).
