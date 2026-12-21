# h34-equality-class second-host re-exec (0623z, 2026-12-10)

Target kit: `research/experiments/h34-equality-class-20261208/` (round 57:
the equality class of h34 caps — unitary group orbits and stabilisers per
stratum; artifact output/h34-orbit.json). With this kit the second-host
verification of the whole cap-complex dependency chain (rounds 56-68) is
complete on this session's hosts.

## What was re-executed (twice, fresh host)

- `python run.py` (~14.6 s) -> stdout + output/h34-orbit.json
- `python -m unittest test_equality_class -v` -> 15 tests

run.py loads herm/sat from the sibling h34-saturation kit and unitary from
its own directory. Inputs staged pin-verified from repo main: 6/6 git blob
SHA-1 exact (see verify/staging-pins.txt; same staging tree as the 0622z
h34-saturation re-exec kit).

## Results

- h34-orbit.json: run1 == run2 == published BYTE-IDENTICAL, sha256
  985b9710b129d9bed6bfb52b7d478f8784a0cd23e5411c56283cd4794f687dfe
  (4,512 bytes). Both runs' copies are shipped.
- run.log: run1 == run2 RAW byte-identical. Reproduced orbit sizes:
  point 5 -> [216], 7 -> [4320], 9 -> [160, 40]; line 5 -> [216], 6 -> [72];
  stabilisers point [240]/[12]/[324, 1296], line [240]/[720].
- unittest: 15/15 OK in both runs (exit 0); logs differ only in the final
  wall-clock line (12.493s vs 12.527s).

## Files

- `output/run1/`: run.log, unittest.log, h34-orbit.json (regenerated,
  byte-exact).
- `output/run2/`: run.log, unittest.log, h34-orbit.json (regenerated,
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
