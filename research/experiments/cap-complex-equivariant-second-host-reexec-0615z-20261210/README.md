# cap-complex-equivariant second-host re-exec (0615z, 2026-12-10)

Target kit: `research/experiments/cap-complex-equivariant-20261209/` (round 63:
the cap complex as a G-module — signed Hopf-trace character psi on Delta and M
for the four boards, S_6 decomposition on the doily, nerve-with-coefficients
gate, six-set separation; artifact output/characters.json).

## What was re-executed (twice, fresh host, sibling-kit layout)

- `python run.py` (~26.5 s) -> stdout + output/characters.json
- `python verify_trace.py` (exact rational linear-algebra route)
- `python -m unittest test_capchar -v` -> 25 tests

capchar.py loads the round-59/60/62 chain (algebra.py, extension.py,
capcomplex.py) by sibling-kit path; those in turn load exchange.py and the h34
gfext/herm/sat + unitary chain. All 15 input files were staged pin-verified
from repo main (git blob SHA-1 exact, 15/15; see verify/staging-pins.txt —
same bytes as the w33 / cap-complex-homology / cap-exchange-rigidity /
cap-layer-extension re-exec kits this session). Round 62's published
complexes.json is staged because test_capchar.TestQuotedConstants re-reads it
as a gate. `python run.py` is stdlib-only on this host (no numpy exercised).

## Results

- characters.json: run1 == run2 == published BYTE-IDENTICAL, sha256
  6227f0223e20ca09c4d41de09e7df5f0f3829ccb802a42e4f52d25def618bfbc
  (32,238 bytes; == target-kit output/characters.json, README-pinned).
  Both runs' copies are shipped (32.2 KB each).
- run.log: run1 == run2 RAW byte-identical (both elapsed 26.5 s). The trailing
  "wrote <path>" line embeds the staging path, identical across the two runs
  of this kit (single staging tree); disclosed in determinism-check.txt.
- verify_trace.py: exit 0 twice; verify.log run1 == run2 byte-identical
  (agreement on 6 elements: H_1(M) 10,2,1,-2,1,0 and H_2(Delta) 10,-2,1,-2,1,0
  against the signed Hopf values).
- unittest: 25/25 OK in both runs (exit 0); logs differ only in the final
  wall-clock line (1.750s vs 1.752s).
- Reproduced spot data: doily order 720 / 11 classes / psi_D(1)=10 norm 1 /
  psi_M(1)=-10 norm 1; GQ(2,4) 51,840 / 25 / 26 norm 2 / -190 norm 4;
  W(3,3) 25,920 / 20 / -87 norm 8 / 3 norm 9 (psi_M constant => trivial
  action, Theorem 3); H(3,4) 51,840 / 25 / 364 norm 10 / -1,796 norm 84.

## Files

- `output/run1/`: run.log, verify.log, unittest.log, characters.json
  (regenerated, byte-exact).
- `output/run2/`: run.log, verify.log, unittest.log, characters.json
  (regenerated, byte-exact).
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
  the round-63 equivariant kit, not rounds 57-62 (each has / will have its own
  kit; homology / layer-extension / exchange-rigidity already re-executed this
  session).
