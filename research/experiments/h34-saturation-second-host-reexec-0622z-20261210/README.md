# h34-saturation second-host re-exec (0622z, 2026-12-10)

Target kit: `research/experiments/h34-saturation-20261208/` (the h34
saturation round: Hermitean surface h34 over GF(4), cap saturation spectrum
per size with interval checks; artifact output/h34.json). This kit sits at the
root of the cap-complex dependency chain (gfext/herm/sat are the libraries
every later round loads).

## What was re-executed (twice, fresh host)

- `python herm.py` (geometry self-test at q = 2, 3)
- `python run.py` (~0.6 s) -> stdout + output/h34.json
- `python -m unittest test_h34 -v` -> 15 tests

Inputs staged pin-verified from repo main: 5/5 git blob SHA-1 exact (see
verify/staging-pins.txt; same bytes as the w33 / cap-complex-homology /
cap-exchange-rigidity / cap-layer-extension / cap-complex-equivariant /
cap-relation-algebra re-exec kits this session).

## Results

- h34.json: run1 == run2 == published BYTE-IDENTICAL, sha256
  e46a45ed785dfb0b8e07c42bac4d39907f6d26cf66965df9fb8fcf4f6fdb0c2a
  (8,170 bytes; README pin). Both runs' copies are shipped.
- run.log: run1 == run2 RAW byte-identical (no timing tokens; the
  "wrote <path>" line embeds the staging path, identical across runs).
- herm.log: exit 0 both, run1 == run2 RAW byte-identical.
- unittest: 15/15 OK in both runs (exit 0); logs differ only in the final
  wall-clock line (0.765s vs 0.746s).

## Files

- `output/run1/`: herm.log, run.log, unittest.log, h34.json (regenerated,
  byte-exact).
- `output/run2/`: herm.log, run.log, unittest.log, h34.json (regenerated,
  byte-exact).
- `verify/determinism-check.txt`, `verify/staging-pins.txt`.
- `session-log.md`: session record incl. post-push fetch-back verification.
- `MANIFEST-sha256.txt`: as-pushed sha256 of every file (MANIFEST excluded).

## Standing disclosures

- 11x11 empty board: UNKNOWN. Proof-infrastructure work only; no verdict claimed
  or consumed; WIN/LOSS rulings belong to the chain owner only.
- check.py / build.py not run (no repo checkout; GitHub API fetch/push only).
- User's computer (mount) unreachable this session (scheduled task without
  desktop app).
- Latest main re-fetched before push; any conflicting re-exec published by a
  parallel session would suppress this publication (non-duplication protocol).
