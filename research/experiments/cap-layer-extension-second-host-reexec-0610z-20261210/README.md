# cap-layer-extension second-host re-exec (0610z, 2026-12-10)

Target kit: `research/experiments/cap-layer-extension-20261209/` (the layer
extension round: for each of the 5 boards, per-size j layer enumeration of
j-caps with spectrum / uncovered / maximal counts; artifact
output/extension.json).

## What was re-executed (twice, fresh host, sibling-kit layout)

- `python run.py` (~26 s, W(3,4) dominates) -> stdout + output/extension.json
- `python -m unittest test_extension -v` -> 18 tests

extension.py loads the h34 gfext/herm/sat + exchange chain by sibling-kit path;
the chain was staged pin-verified from repo main (see verify/staging-pins.txt;
same bytes as the w33 / cap-complex-homology / cap-exchange-rigidity re-execs
this session). `uv run --locked` from the target README is replaced by plain
`python3` (stdlib-only on this path; no numpy exercised).

## Results

- extension.json: run1 == run2 == published BYTE-IDENTICAL, sha256
  674f237efd0d81e14ad7fd8213ba276b6eff073c97fbca598c0f19347fd51d86
  (24,533 bytes; == target-kit output/extension.json). Both runs' copies are
  shipped (24.5 KB each).
- run.log: all data tokens raw-identical between runs; the only raw difference
  is the W(3,4) header wall-clock token (24.2s vs 24.1s). After timing-token
  normalization (`([0-9.]*s)` -> `(Ts)`) the logs are byte-identical. The
  trailing "wrote extension.json sha256=674f237efd0d81e" line (artifact hash
  embedded) is identical in both runs.
- unittest: 18/18 OK in both runs (exit 0); logs identical except the final
  "Ran 18 tests in X.XXXs" wall-clock line (12.847s vs 12.824s).
- Reproduced spot data: doily v=15 alpha=5 maxcaps=6 trap=3; GQ(2,4) v=27
  alpha=6 maxcaps=72 trap=5; W(3,3) v=40 alpha=7 maxcaps=2880 trap=4; H(3,4)
  v=45 alpha=9 maxcaps=200 trap=4; W(3,4) v=85 alpha=17 maxcaps=120 trap=3
  (j=4 caps=388,960 spectrum {'0':123760,'1':244800,'2':20400}).

## Files

- `output/run1/`: run.log, unittest.log, extension.json (regenerated, byte-exact).
- `output/run2/`: run.log, unittest.log, extension.json (regenerated, byte-exact).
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
- The dependency chain is staged as library inputs only; this kit re-executes
  the layer-extension round, not h34-saturation or exchange-rigidity (each has
  / will have its own kit).
