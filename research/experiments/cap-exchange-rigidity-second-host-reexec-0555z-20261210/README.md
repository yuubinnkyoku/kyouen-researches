# cap-exchange-rigidity second-host re-exec (0555z, 2026-12-10)

Target kit: `research/experiments/cap-exchange-rigidity-20261209/` (the exchange
rigidity round: for each of the 5 boards and each maximal-cap layer size k, the
exchange graph on maximal caps - valencies, minimal separations, fibre
structures and layer decompositions; artifact output/exchange.json).

## What was re-executed (twice, fresh host, sibling-kit layout)

- `python run.py` (~21 s) -> stdout + output/exchange.json
- `python -m unittest test_exchange -v` -> 18 tests

exchange.py loads h34-saturation-20261208's gfext/herm/sat by sibling-kit path;
the chain was staged pin-verified from repo main (see verify/staging-pins.txt).
`uv run --locked` from the target README is replaced by plain `python3`
(stdlib-only; exchange.py deliberately avoids gfext.build, which imports numpy
- unavailable here - and rebuilds the W(3,q) boards from gfext's field tables).

## Results

- exchange.json: run1 == run2 == published BYTE-IDENTICAL, sha256
  4a3527c349d5fa4aafbc4c58a6f408df22195d0640a498fb2c8ed4c15ce9b81f
  (533,156 bytes; == target-kit output/exchange.json). Size disclosure: only
  run1's regenerated copy is shipped in this kit (533 KB each); run2's copy is
  byte-identical (same sha256, verified locally against the published bytes) and
  is pinned in verify/determinism-check.txt rather than duplicated.
- run.log: data lines run1 == run2 raw-identical; the only difference is the
  final "wrote <path>" line, which embeds the staging directory (token noise).
  Reproduced: doily k=3 caps=20 / k=5 caps=6; H(3,4) k=5 216 / k=7 4,320
  (val=[6], minsep=1, fibres 34/71/51/25/8/3/1) / k=9 200; GQ(2,4) k=5 216 /
  k=6 72; W(3,4) k=5 272 / k=17 120 (minsep=12, 12 layers 120/1..1/120);
  W(3,3) k=7 2,880 (val=[7], fibres 12/21/13/7/5/3/2).
- unittest: 18/18 OK in both runs (exit 0); logs identical except the final
  "Ran 18 tests in X.XXXs" wall-clock line (0.187s vs 0.184s).

## Files

- `output/run1/`: run.log, unittest.log, exchange.json (regenerated, byte-exact).
- `output/run2/`: run.log, unittest.log (exchange.json byte-identical to run1's,
  pinned in verify/determinism-check.txt; size-driven deviation from the
  both-copies convention, disclosed here).
- `verify/determinism-check.txt`, `verify/staging-pins.txt`.
- `session-log.md`: session record incl. post-push fetch-back verification.

## Standing disclosures

- 11x11 empty board: UNKNOWN. Proof-infrastructure work only; no verdict claimed
  or consumed; WIN/LOSS rulings belong to the chain owner only.
- check.py / build.py not run (no repo checkout; GitHub API fetch/push only).
- User's computer (mount) unreachable this session (scheduled task without
  desktop app).
- Latest main re-fetched before push; any conflicting re-exec published by a
  parallel session would suppress this publication (non-duplication protocol).
- The dependency chain is staged as library inputs only; this kit re-executes
  the exchange-rigidity round, not h34-saturation (which has its own kit).
