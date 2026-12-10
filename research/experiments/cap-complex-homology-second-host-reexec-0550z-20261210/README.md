# cap-complex-homology second-host re-exec (0550z, 2026-12-10)

Target kit: `research/experiments/cap-complex-homology-20261209/` (Round 62, K1899/K1900:
the foundational cap-complex round - Delta = the cap complex (independence complex of
the collinearity graph), M = the maximum-cap subcomplex, per-board F_2 Betti vectors,
tau trapping depths, the nerve of MAX with the doily's nerve = K6 and chi(N) = -9, the
relative complex computed directly with the trapping-skeleton theorem, the round-60
spectrum cross-check, and the F_3 torsion-free probe; artifact output/complexes.json
sha256 253eb5cc...).

## What was re-executed (twice, fresh host, sibling-kit layout)

- `python run.py doily "GQ(2,4)" "W(3,3)" "H(3,4)"` (~9.4-9.7 s)
  -> stdout + output/boards/{doily,GQ2_4,W(3,3),H(3,4)}.json
- `python run.py assemble` -> output/complexes.json (+ stdout table)
- `python -m unittest test_capcomplex -v` (~2.6 s) -> 36 tests

The kit's capcomplex.py loads cap-layer-extension-20261209/extension.py by
sibling-kit path (chain: extension -> exchange -> h34 gfext/herm/sat, terminal at
h34-saturation-20261208); the chain was staged pin-verified from repo main (see
verify/staging-pins.txt). `uv run --locked` from the target README is replaced by
plain `python3` (the scripts are stdlib-only; no third-party imports).

## Results

- run_boards.log: run1 == run2 BYTE-IDENTICAL (sha256 589728ad...). Reproduced:
  doily Delta f [15,60,80,30,6] betti [1,0,10,0,0], M betti [1,10,0,0,0], tau 3,
  nerve [1,10], chi(N) -9; GQ(2,4) Delta betti [1,0,0,0,26,0], M betti
  [1,0,0,190,0,0], tau 5, chi(N) -189; W(3,3) Delta betti [1,0,0,89,1,0,1], M
  betti [1,0,1,0,1,0,1], tau 4; H(3,4) Delta betti [1,0,0,0,387,24,1,0,0], M
  betti [1,0,0,1796,0,0,0,0,0], tau 4 - matching the Round 62/68 tables.
- output/boards/*.json: run1 == run2 == published BYTE-IDENTICAL (4/4; git blob
  SHAs 6c448501/db35ae8f/cd4cec25/4d900574 all reproduced).
- run_assemble.log: identical after staging-path token normalization (the single
  "wrote <path>" line embeds the run directory; the sha256 line and the four-row
  Betti table are raw-identical).
- complexes.json: run1 == run2 == published BYTE-IDENTICAL, sha256
  253eb5cc360005e5f6d8c5ab94e58bbb1f0daa4e2dc8a8cd5d108fcd2d7c29db
  (== the target README pin; 6,981 bytes).
- unittest: 36/36 OK in both runs (exit 0). **Count disclosure**: the target
  README says "35 tests", but the current test_capcomplex.py on main (last
  touched by b4403fdd, the K1899/K1900 audit fixes, 2026-12-08) holds 36 test
  methods; all 36 pass and the README count is stale by one. The verbose logs
  differ between runs only in the final "Ran 36 tests in X.XXXs" wall-clock line
  (2.599s vs 2.606s); every test line is raw-identical.

## Files

- `output/run1/`, `output/run2/`: raw outputs of each run (8 files each: 3 logs,
  complexes.json, 4 board JSONs).
- `verify/determinism-check.txt`: comparison protocol and reproduced-content summary.
- `verify/staging-pins.txt`: input fetch integrity (13/13 blob gate, artifacts
  byte-exact).
- `session-log.md`: session record incl. post-push fetch-back verification.

## Standing disclosures

- 11x11 empty board: UNKNOWN. Proof-infrastructure work only; no verdict claimed or
  consumed; WIN/LOSS rulings belong to the chain owner only.
- check.py / build.py not run (no repo checkout; GitHub API fetch/push only).
- User's computer (mount) unreachable this session (scheduled task without desktop app).
- Latest main re-fetched before push; any conflicting cap-complex-homology re-exec
  published by a parallel session would suppress this publication (non-duplication
  protocol).
- The dependency chain is staged as library inputs only; this kit re-executes the
  Round 62 kit, not the upstream rounds (layer-extension / exchange-rigidity /
  h34-saturation have their own kits; four later cap-complex rounds already have
  second-host re-exec kits: cup-products 0315z, dual 0330z, morse 0335z,
  morse-compression 0330z; Round 68 w33 re-exec published this session at 0545z).
- All files here are small (<10 KB); no chunked push needed.
