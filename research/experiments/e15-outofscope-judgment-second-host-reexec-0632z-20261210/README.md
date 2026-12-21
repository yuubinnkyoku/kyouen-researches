# e15 out-of-scope judgment second-host re-exec (0632z, 2026-12-10)

Target kit: `research/experiments/e15-outofscope-judgment-20261210/`
(published 01e159c0 + 954b8393 at 06:18Z by a parallel session; the BigInt
shared-cycle-algebra CF judgment machine for the 38 out-of-scope branches,
plus full re-validation of the 57 in-scope branches; artifact
output/run{1,2}/e15.log; neither-orbit bound 20432 -> 18060).

## What was re-executed (twice, fresh host, node v22.23.5)

    NODE_NO_WARNINGS=1 node scripts/e15_outofscope_judgment.js <inputs>

Staging: kit files 10/10 sha256 vs the published MANIFEST; provenance
re-established (make_e15.py re-verified the e11/e13 pins, asserted the
line-382 splice boundary, and regenerated e15_outofscope_judgment.js
byte-identically); the 9 input files staged from the e3/e10/e12 kits and
verified 9/9 against the canonical e13-kit MANIFEST pins (the in-run S0 /
S7pre gates re-verified them on each execution). See verify/input-pins.txt.

## Results

- e15.log: run1 == run2 == published run1 == published run2 BYTE-IDENTICAL,
  sha256 9a014fd6924a67611437f75beafc213b1efacc39fd1555b92b3771fcf93766e5
  (34,242 bytes). exit 0 x2; ~65.0 s / ~63.4 s on this host (the publishing
  session reported ~200 s per run; host speed differs, output identical).
- All gates reproduced: E11 prefix S0-S6 with E11_TOTAL_BAD=0; S1 57/57
  in-scope branches vs the pinned e12.log (exact neither 412, boundD3
  5032); S2 wave-1 13 out-of-scope branches (7560 classes, unres=0,
  diffAlg=0, boundD3 2440 -> exact neither 68, constructions 33, skip 125);
  the nine neither-point certificates with in-machine four-check
  verification; S3 neither-orbit bound 20432 -> 18060 (412 + 68 + kept
  boundD3 17580 on 25 unjudged branches); E15_TOTAL_BAD=0 x2.

## Erratum in the published e15 kit (disclosed, not fixed here)

- The published MANIFEST-sha256.txt has two malformed input-pin lines:
  e3_search-3.log (68-char garbled hash whose tail is e10.log's hash) and
  e3_search-4.log (65-char hash). The canonical 64-char pins (e13 kit
  MANIFEST) match the actual files; the executable pins and in-run gates
  are unaffected.
- The published README says "34,216 B each"; the actual run logs are
  34,242 bytes (the sha256 pin is authoritative and correct).
Details in verify/input-pins.txt. This kit does not touch the published
kit's files; the e15 owner session may fix them at its leisure.

## Files

- `output/run1/e15.log`, `output/run2/e15.log` (regenerated, byte-exact).
- `verify/input-pins.txt`, `verify/determinism-check.txt`.
- `session-log.md`: session record incl. post-push fetch-back verification.
- `MANIFEST-sha256.txt`: as-pushed sha256 of every file (MANIFEST excluded).

## Standing disclosures

- 11x11 empty board: UNKNOWN. Proof-infrastructure work only; no verdict
  claimed or consumed; WIN/LOSS rulings belong to the chain owner only.
- check.py / build.py not run (no repo checkout; GitHub API fetch/push only).
- User's computer (mount) unreachable this session (scheduled task without
  desktop app).
- Latest main re-fetched before push; any conflicting re-exec published by a
  parallel session would suppress this publication (non-duplication
  protocol). The target kit was published ~14 minutes before this re-exec;
  cross-verification, not duplication.
