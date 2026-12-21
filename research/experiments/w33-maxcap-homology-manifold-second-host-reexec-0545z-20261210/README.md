# w33-maxcap-homology-manifold second-host re-exec (0545z, 2026-12-10)

Target kit: `research/experiments/w33-maxcap-homology-manifold-20261210/` (Round 68:
the local-structure round proving M(W(3,3)) is a mod 2 homology 6-manifold via the
exact link census, 0 failing links out of 39,964 faces; Delta's 1,030 failing faces
exactly the downward closure of the 90 trapped 4-caps; M = Delta minus those 90 caps
the largest 6-dimensional homology-manifold subcomplex; K2033 added the 6-dimensional
calibration S^2*S^3 = S^6, 40 facets / 11 vertices, vertex links S^1*S^3 = S^5,
0 failures, and the one-facet-removed negative control failing at every face size
1..6; 33 tests; artifact output/links.json sha256 8ba562fa...).

## What was re-executed (twice, fresh host, sibling-kit layout)

- `python run.py` (~19.1-19.3 s) -> stdout (gates, table, sha256)
- `python run.py --write` -> output/links.json
- `python -m unittest test_links -v` (~59.3-60.3 s) -> 33 tests

The kit's links.py loads round 67's cohomology.py by sibling-kit path, so the full
dependency chain was staged pin-verified from repo main (7 kits, 10 files + 1
artifact; see verify/staging-pins.txt). All 15 fetched files pass the git blob
SHA-1 gate; the four kit files and output/links.json also match the target kit's
published bytes exactly.

## Results

- run_main.log: run1 == run2 BYTE-IDENTICAL (sha256 ce9f0ea5...). Reproduced:
  M 39,964 faces 0 failing links; delta 40,054 faces 1,030 failing links; the
  printed sha256 8ba562fa13ed212ab15663cd40a472b69de4f123d599a9ffb6a1830a9c025f11;
  all eight board Betti vectors (doily/GQ(2,4)/W(3,3)/H(3,4), delta and M), with
  pd(M)=True for W(3,3) only; the full W(3,3)/M link table (40/540/3,240/9,360/
  13,824/10,080/2,880 faces by size with the two-orbit link f-vectors) and the
  W(3,3)/delta failure table.
- links.json: run1 == run2 == published BYTE-IDENTICAL
  (8ba562fa..., 9,086 bytes, == target-kit artifact).
- unittest: 33/33 OK in both runs (exit 0). The verbose logs are identical between
  runs except (a) the two ResourceWarning lines that embed the staging directory
  path (run1/... vs run2/..., environment noise from an unclosed file handle in
  the test itself, present in both runs) and (b) the final "Ran 33 tests in
  X.XXXs" wall-clock line (60.332s vs 59.266s). All 33 test-name lines, all ok
  verdicts and the OK summary are raw-identical.
- Reproduced (K2033 calibration): test_join_of_two_spheres_is_a_six_manifold
  passes - 40 facets, Betti [1,0,0,0,0,0,1], 0 failures, and the one-facet-removed
  control fails at every face size {1,2,3,4,5,6}.

## Files

- `output/run1/`, `output/run2/`: raw outputs of each run (3 files each:
  run_main.log, unittest.log, links.json).
- `verify/determinism-check.txt`: comparison protocol and reproduced-content summary.
- `verify/staging-pins.txt`: input fetch integrity (15/15 blob gate, kit+artifact
  byte-exact).
- `session-log.md`: session record incl. post-push fetch-back verification.

## Standing disclosures

- 11x11 empty board: UNKNOWN. Proof-infrastructure work only; no verdict claimed or
  consumed; WIN/LOSS rulings belong to the chain owner only.
- check.py / build.py not run (no repo checkout; GitHub API fetch/push only).
- User's computer (mount) unreachable this session (scheduled task without desktop app).
- Latest main re-fetched before push; any conflicting w33 re-exec kit published by a
  parallel session would suppress this publication (non-duplication protocol).
- The dependency chain (cohomology -> compression -> morse -> capcomplex -> extension
  -> exchange -> h34 gfext/herm/sat) is staged as *library inputs only*: this kit
  re-executes the w33 round, not the seven upstream rounds (each of which has its
  own published kit, and four of which already have their own second-host re-exec
  kits: cup-products 0315z, dual 0330z, morse 0335z, morse-compression 0330z).
- All files here are small (<10 KB); no chunked push needed.
