# cap-relation-algebra second-host re-exec (0620z, 2026-12-10)

Target kit: `research/experiments/cap-relation-algebra-20261209/` (round 59:
the relation algebra of a cap stratum — orbital decomposition of the
disjointness/intersection structure per cap layer, structure constants,
transporters; artifact output/algebra.json).

## What was re-executed (twice, fresh host, sibling-kit layout)

- `python run.py` (~19.5 s, 9 strata) -> stdout + output/algebra.json
- `python -m unittest test_algebra -v` -> 17 tests

algebra.py loads exchange.py and unitary.py by sibling-kit path; the
round-58 artifact exchange.json is required by
test_algebra.CrossCheckTests.test_min_separation_matches_round58. Inputs
staged pin-verified from repo main: 6/6 git blob SHA-1 exact + exchange.json
pinned by reference (see verify/staging-pins.txt; same bytes as the w33 /
cap-complex-homology / cap-exchange-rigidity / cap-layer-extension /
cap-complex-equivariant re-exec kits this session).

## Results

- algebra.json: run1 == run2 == published BYTE-IDENTICAL, sha256
  4f822d9675d703df8a1c2d90f094fb2d35da66fca66964d898303d83f64fd028
  (58,130 bytes; git blob d476310f...; README pin). NOT duplicated into this
  kit — pin by reference (exchange-rigidity-kit precedent, amendment 63493ec3);
  the byte-identity claim is checkable from the pins.
- run.log: data tokens raw-identical; only raw difference is the H(3,4):5
  wall-clock token (8.7s vs 8.5s). The "wrote <path>" line embeds the staging
  path (single staging tree, identical across runs; disclosed).
- unittest: 17/17 OK in both runs (exit 0); logs differ only in the final
  wall-clock line (20.862s vs 20.614s).
- Reproduced spot data: doily:3 20 caps / 4 orbitals; doily:5 6 / 2;
  H(3,4):5 216 / 7; H(3,4):7 4320 / 446; H(3,4):9 40+160 (3+8 orbitals);
  GQ(2,4):5 216 / 10; GQ(2,4):6 72 / 5; W(3,3):7 2880 / 392; 9 records.
- Staging-gap fact: the first unittest pass raised FileNotFoundError for
  exchange.json (not yet staged); after pin-verified staging the suite passes
  17/17. Both shipped logs are from the complete staging.

## Files

- `output/run1/`: run.log, unittest.log.
- `output/run2/`: run.log, unittest.log.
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
  the round-59 relation-algebra kit, not rounds 57-58 (each has its own kit;
  exchange-rigidity re-executed this session at 0555z).
